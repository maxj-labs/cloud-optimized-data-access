# /// script
# requires-python = ">=3.12"
# dependencies = [
#     "pyarrow==26.0.1",
#     "obstore==0.12.0",
# ]
# ///
"""Publish a ``dmrpp.scan`` result as one Parquet file, with its summary and a README.

The scan writes one gzipped CSV per collection (``sidecars/<short_name>.csv.gz``,
every value a string). This joins them into a single ``sidecars.parquet`` with
typed columns and the collection on every row, so the whole list can be queried
in one place:

    uv run dmrpp/export_scan.py scan --dest s3://nasa-eodc-public/dmrpp/int16-scan-2026-11-25/

``--dest`` may also be a local directory. Uploads use the default AWS
credentials of the machine it runs on. Run it where the scan's ``sidecars/``
files are; they are not in the repository.
"""

from __future__ import annotations

import argparse
import csv
import gzip
import sys
import urllib.parse
from pathlib import Path

import pyarrow as pa
import pyarrow.compute as pc
import pyarrow.parquet as pq

SCHEMA = pa.schema(
    [
        pa.field("concept_id", pa.dictionary(pa.int16(), pa.string()), nullable=False),
        pa.field("short_name", pa.dictionary(pa.int16(), pa.string()), nullable=False),
        pa.field("s3_url", pa.string(), nullable=False),
        pa.field("bucket", pa.dictionary(pa.int16(), pa.string()), nullable=False),
        pa.field("key", pa.string(), nullable=False),
        pa.field("size", pa.int64()),
        pa.field("last_modified", pa.timestamp("us", tz="UTC")),
        pa.field("kind", pa.dictionary(pa.int16(), pa.string()), nullable=False),
        pa.field("flagged", pa.bool_(), nullable=False),
        pa.field("dmrpp_version", pa.string()),
        pa.field("fullnamepath", pa.bool_()),
    ]
)

README = """# DMR++ sidecars of the 53 PO.DAAC collections with the Int16 fault

Context: https://github.com/OPENDAP/hyrax/issues/17

Every DMR++ sidecar under the S3 prefix of the 53 PO.DAAC collections in which
signed 8-bit variables were found declared as `Int16`, scanned in us-west-2 on
2026-11-24 and 25. Each sidecar's first 8 KB was read; sidecars were not
compared with their data files here.

## Files

- `sidecars.parquet`: one row per sidecar ({rows:,} rows).
- `summary.csv`: one row per collection, with counts.

## Columns of `sidecars.parquet`

| Column | Meaning |
|---|---|
| `concept_id`, `short_name` | the CMR collection |
| `s3_url` | the sidecar, `s3://<bucket>/<key>` |
| `bucket`, `key` | the same, split |
| `size` | the sidecar's size in bytes |
| `last_modified` | S3 last-modified time (UTC) |
| `kind` | `flagged`, `clear`, `not_a_sidecar`, or `error: ...` when the read failed |
| `flagged` | true when the sidecar has no `dmrpp:version` attribute and its variables carry `fullnamepath` attributes |
| `dmrpp_version` | the `dmrpp:version` value; empty when absent |
| `fullnamepath` | whether the variables carry `fullnamepath` attributes; null for non-sidecars and errors |

The data file is `s3_url` without the trailing `.dmrpp`.

## What "flagged" means

It is a fingerprint, not a comparison with each file. 104 granules were compared
with their data files: each of the 71 flagged ones declares every signed 8-bit
variable as `Int16`, and none of the 33 others does.

## Not covered

Other DAACs, and PO.DAAC collections marked deprecated in CMR (CMR's default
search leaves those out).

## Totals

{totals}
"""


def read_rows(path: Path):
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "rt", newline="") as f:
        yield from csv.DictReader(f)


def boolean(value: str) -> bool | None:
    return {"True": True, "False": False}.get(value)


def table_for(collection: dict[str, str], path: Path) -> pa.Table:
    parsed = urllib.parse.urlparse(collection["prefix"])
    bucket = parsed.netloc
    rows = list(read_rows(path))
    keys = [r["path"] for r in rows]
    columns = {
        "concept_id": [collection["concept_id"]] * len(rows),
        "short_name": [collection["short_name"]] * len(rows),
        "s3_url": [f"s3://{bucket}/{k}" for k in keys],
        "bucket": [bucket] * len(rows),
        "key": keys,
        "size": [int(r["size"]) if r["size"] else None for r in rows],
        "last_modified": pc.cast(
            pa.array([r["last_modified"] or None for r in rows], pa.string()), pa.timestamp("us", tz="UTC")
        ),
        "kind": [r["kind"] for r in rows],
        "flagged": [r["kind"] == "flagged" for r in rows],
        "dmrpp_version": [r.get("dmrpp_version") or None for r in rows],
        "fullnamepath": [boolean(r.get("fullnamepath", "")) for r in rows],
    }
    return pa.table(
        {name: pa.array(columns[name]) if name != "last_modified" else columns[name] for name in columns}
    ).cast(SCHEMA)


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("scan", type=Path, help="the scan's --out directory: summary.csv and sidecars/")
    p.add_argument("--dest", required=True, help="s3://bucket/prefix/ or a local directory")
    p.add_argument("--work", type=Path, default=Path("export"), help="local directory for the files before upload")
    args = p.parse_args(argv)

    with (args.scan / "summary.csv").open(newline="") as f:
        collections = [r for r in csv.DictReader(f) if not r["error"]]
    args.work.mkdir(parents=True, exist_ok=True)
    parquet = args.work / "sidecars.parquet"
    total = 0
    with pq.ParquetWriter(parquet, SCHEMA, compression="zstd") as writer:
        for collection in sorted(collections, key=lambda c: c["short_name"]):
            name = collection["short_name"]
            path = next(
                (
                    p
                    for p in (args.scan / "sidecars" / f"{name}.csv.gz", args.scan / "sidecars" / f"{name}.csv")
                    if p.exists()
                ),
                None,
            )
            if path is None:
                print(f"no sidecar list for {name}", file=sys.stderr)
                return 1
            table = table_for(collection, path)
            expected = int(collection["sidecars"])  # every row the scan wrote, non-sidecars and unreadable included
            if table.num_rows != expected:
                print(f"{name}: {table.num_rows:,} rows, summary says {expected:,}", file=sys.stderr)
                return 1
            writer.write_table(table, row_group_size=1_000_000)
            total += table.num_rows
            print(f"{name}: {table.num_rows:,}", file=sys.stderr, flush=True)

    flagged = sum(int(c["flagged"]) for c in collections)
    sidecars = sum(int(c["sidecars"]) for c in collections)
    totals = f"{len(collections)} collections, {sidecars:,} sidecars, {flagged:,} flagged."
    (args.work / "README.md").write_text(README.format(rows=total, totals=totals))
    (args.work / "summary.csv").write_bytes((args.scan / "summary.csv").read_bytes())
    print(f"{total:,} rows; {totals}", file=sys.stderr)

    files = ["sidecars.parquet", "summary.csv", "README.md"]
    if not args.dest.startswith("s3://"):
        dest = Path(args.dest)
        dest.mkdir(parents=True, exist_ok=True)
        for name in files:
            (dest / name).write_bytes((args.work / name).read_bytes())
        return 0

    import obstore
    from obstore.store import S3Store

    parsed = urllib.parse.urlparse(args.dest)
    store = S3Store(parsed.netloc, region="us-west-2")
    prefix = parsed.path.strip("/")
    for name in files:
        key = f"{prefix}/{name}" if prefix else name
        with (args.work / name).open("rb") as f:
            obstore.put(store, key, f)
        print(f"wrote s3://{parsed.netloc}/{key}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
