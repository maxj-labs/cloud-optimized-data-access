# NASA data census deck

"Two surveys of NASA's archive": an overview of two projects that measure
whether NASA's cloud-hosted collections can be read as virtual Zarr stores,
written for people planning a census of NASA data. It is a
[Slidev](https://sli.dev) deck in the same style as `../coda-presentation/`.

- [EarthDataVirtualizabilityScore](https://github.com/alex-s-gardner/EarthDataVirtualizabilityScore)
  grades 86 collections on the layout of their bytes.
- [virtual-zarr-coverage](https://github.com/NASA-IMPACT/virtual-zarr-coverage)
  surveys every cloud-hosted collection and records which features each one
  requires.

```sh
npm ci
npm run dev        # http://localhost:3030
npm run build      # static site in dist/
npm run export     # slides.pdf, needs `npx playwright install chromium` once
```

## What is where

| File | What |
|---|---|
| `slides.md` | Every slide, with speaker notes in HTML comments. The notes say which file each number comes from. |
| `styles/index.css` | The look. The first part is a copy of `../coda-presentation/styles/index.css`; the rules for bars, tables and steps are added at the end. |
| `components/Bars.vue` | A bar chart drawn in HTML from the numbers written in the slide. |
| `package.json`, `package-lock.json` | The same dependencies as `../coda-presentation/`. Only the package name differs. |

## Where the numbers come from

Every number is typed by hand from one of the two repositories, as they were
on 4 December 2026:

| Source | Read at | Used for |
|---|---|---|
| EarthDataVirtualizabilityScore `README.md` and `results/virtualizability.csv` | commit `2ff85e8` | Grade counts, criteria counts, the F and F* rows, the recommendations to producers |
| virtual-zarr-coverage `README.md` | the Earthdata authentication change, before its merge | The five phases, the example output table |
| virtual-zarr-coverage `docs/design/cost.md` | the same | Collection counts, shares of use, hours and cost of a run |
| virtual-zarr-coverage `docs/design/taxonomy.md`, `docs/glossary.md`, `src/vzc/features.py` | the same | Failure categories, feature statuses, snapshots |

Neither project's numbers update the deck. After either one publishes new
results, search `slides.md` for the old value and change the slide text and
the speaker note together. The two bar charts take their numbers from the
`:rows` lists in `slides.md`.

The table on the slide "Each collection gets a readiness and a list of
features" is the example in the virtual-zarr-coverage README. It is from a
small test and is not a survey result. Replace it when that project
publishes results for all collections.
