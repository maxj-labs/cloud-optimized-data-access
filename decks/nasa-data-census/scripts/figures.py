"""Draw the deck's three figures from numbers the two projects publish.

    uv run python decks/nasa-data-census/scripts/figures.py

GRADES: the `grade` column of results/virtualizability.csv in EarthDataVirtualizabilityScore (commit 2ff85e8).
BLOCKERS: the "Failed" column of the table under "Where the blockers fall" in that repository's README.
USE: the table under "Axis 1: how many collections" in docs/design/cost.md of virtual-zarr-coverage.
"""

from __future__ import annotations

import logging
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

OUT = Path(__file__).resolve().parents[1] / "public" / "figures"
# The colours and style of decks/coda-presentation/scripts/case_studies.py.
STRONG, OTHER, INK, MUTED = "#952f7c", "#d97e6a", "#3f3f48", "#6b6b76"
STYLE = {"font.family": ["Inter", "DejaVu Sans", "sans-serif"], "font.size": 13, "svg.fonttype": "none"}

# (grade, collections, meaning) top to bottom; 86 collections
GRADES = (
    ("A", 8, "virtualizable as is"),
    ("B", 34, "virtualizable, but inefficient or over part of the product"),
    ("C", 1, "virtualizable, with a risk of wrong values"),
    ("D", 27, "not without rewriting bytes"),
    ("F*", 8, "unreadable: the gap is in the readers"),
    ("F", 7, "unreadable: the obstruction is in the files"),
    ("U", 1, "not measured"),
)

# (criterion, collections that fail it, requirement, whether failing it prevents a virtual store)
BLOCKERS = (
    ("G", 26, "granules share one grid", False),
    ("T", 25, "time is a dimension of the data", False),
    ("P-md", 22, "the chunk index is in one place", False),
    ("P-sz", 22, "chunks are large enough", False),
    ("H2", 18, "one chunk shape across granules", True),
    ("H0", 15, "a parser reads the file", True),
    ("H3", 8, "no partial chunk inside the array", True),
    ("S1", 3, "scale, offset, fill and time units agree", False),
    ("H5", 2, "one codec chain across granules", True),
    ("H4", 1, "one data type across granules", True),
)

# (collections, most accessed first; % of CMR's access counts; % of granules); 6,022 is every array-format
# collection. cost.md calls the access counts "recorded use".
USE = ((100, 44, 10), (500, 75, 36), (1000, 90, 48), (2000, 98, 62), (6022, 100, 100))


def _axes_style(ax) -> None:
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color(MUTED)
    ax.tick_params(axis="y", length=0, colors=INK)
    ax.tick_params(axis="x", colors=MUTED)


def _bars(rows, colors, xlabel: str, path: Path, legend=None) -> Path:
    """One bar per row, top to bottom, with "count · meaning" written at the end of each."""
    fig, ax = plt.subplots(figsize=(11, 0.52 * len(rows) + 1.3))
    rows, colors = rows[::-1], colors[::-1]
    ax.barh([r[0] for r in rows], [r[1] for r in rows], color=colors, height=0.66)
    top = max(r[1] for r in rows)
    for y, row in enumerate(rows):
        ax.text(row[1] + top * 0.015, y, f"{row[1]} · {row[2]}", va="center", color=INK)
    ax.set_xlabel(xlabel, color=MUTED)
    ax.set_xlim(0, top * 2.6)
    ax.set_xticks(range(0, top + 1, 10))
    _axes_style(ax)
    if legend:
        ax.legend(handles=legend, loc="lower right", frameon=False, labelcolor=INK)
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)
    return path


def grades(path: Path) -> Path:
    colors = [STRONG if grade == "A" else OTHER for grade, *_ in GRADES]
    return _bars(GRADES, colors, "collections, of 86", path)


def blockers(path: Path) -> Path:
    colors = [STRONG if prevents else OTHER for *_, prevents in BLOCKERS]
    legend = [
        Patch(facecolor=STRONG, label="Failing it prevents a virtual store"),
        Patch(facecolor=OTHER, label="Failing it lowers the grade"),
    ]
    return _bars(BLOCKERS, colors, "collections that fail the criterion, of 86", path, legend)


def use(path: Path) -> Path:
    fig, ax = plt.subplots(figsize=(11, 4.4))
    n = [row[0] for row in USE]
    for column, color, label in ((1, STRONG, "accesses counted by CMR"), (2, OTHER, "granules")):
        share = [row[column] for row in USE]
        ax.plot(n, share, color=color, marker="o", linewidth=2.5)
        for x, y in zip(n[:-1], share[:-1], strict=True):
            ax.annotate(f"{y}%", (x, y), textcoords="offset points", xytext=(0, 9), ha="center", color=color)
        ax.annotate(label, (n[2], share[2]), textcoords="offset points", xytext=(14, -18), color=color)
    ax.set_xscale("log")
    ax.set_xticks(n, [f"{x:,}" for x in n])
    ax.minorticks_off()
    ax.set_ylim(0, 112)
    ax.set_yticks((0, 50, 100), ("0%", "50%", "100%"))
    ax.set_xlabel("collections surveyed, most accessed first (6,022 is every array-format collection)", color=MUTED)
    ax.set_ylabel("share covered", color=MUTED)
    _axes_style(ax)
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)
    return path


def main() -> None:
    logging.getLogger("matplotlib.font_manager").setLevel(logging.ERROR)  # Inter is often not installed where this runs
    OUT.mkdir(parents=True, exist_ok=True)
    with plt.rc_context(STYLE):
        for draw, name in ((grades, "grades"), (blockers, "blockers"), (use, "use-share")):
            print(draw(OUT / f"{name}.svg"))


if __name__ == "__main__":
    main()
