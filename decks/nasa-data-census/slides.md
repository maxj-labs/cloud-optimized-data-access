---
theme: default
title: Two surveys of NASA's archive
info: An overview of EarthDataVirtualizabilityScore and virtual-zarr-coverage for a census of NASA data. Every number is copied from one of the two repositories; the speaker notes say which file. See README.md for the commits they were read at.
colorSchema: light
transition: fade
mdc: true
routerMode: hash
fonts:
  sans: Inter
layout: cover
class: gradient text-center
---

<span class="eyebrow">A census of NASA data</span>

# Two surveys of <span class="accent">NASA's archive</span>

<p class="text-xl opacity-90">What EarthDataVirtualizabilityScore and virtual-zarr-coverage measure, and what a census can take from each</p>

<p class="opacity-80">Max Jones · NASA ODSI</p>

---

<span class="eyebrow">The question</span>

# What a census has to <span class="accent">find out</span>

<div class="cards">
  <div class="card"><b>1 · What is there</b>Which collections, in which formats, at which DAAC, and how much they are used.</div>
  <div class="card"><b>2 · What state it is in</b>Whether each collection's files can be read as one array as they are, and what stops the ones that cannot.</div>
  <div class="card"><b>3 · What would help</b>Which change, to the software or to the files, would improve access to the most data.</div>
</div>

<p class="mt-6">Two projects already answer the second question by opening files, and each points at the third. This deck describes both.</p>

<!--
The first question is the catalog's: CMR answers it. The second cannot be answered from the catalog (next slide). The third needs the second, plus a measure of how much each change is worth, which neither project supplies (Part 3).
-->

---

<span class="eyebrow">Why open the files</span>

# The catalog does not say how the <span class="accent">bytes are laid out</span>

<div class="cards">
  <div class="card"><b>Not in CMR</b>Chunk shapes, codecs, fill values and grid origins are chosen when a file is written. CMR records none of them.</div>
  <div class="card"><b>Decided at write time</b>A virtual store can only describe an array that the bytes already form. Metadata added later cannot change that.</div>
  <div class="card"><b>So both surveys read granules</b>Each takes a sample of granules from a collection, opens them with VirtualiZarr's parsers, and compares them.</div>
</div>

<!--
EarthDataVirtualizabilityScore README, "Method": "CMR publishes no chunk shapes, and its gridded-resolution field is absent for most of these collections, so the deciding columns cannot come from metadata." and "Why virtualization matters": "virtualizability is decided at write time".
A virtual store maps each chunk of one array to a (url, offset, length) inside an existing file. Nothing is copied.
-->

---

<span class="eyebrow">The two surveys</span>

# The same question, from <span class="accent">opposite ends</span>

<div class="cards">
  <div class="card">
    <span class="eyebrow">Depth · the archives</span>
    <b>EarthDataVirtualizabilityScore</b>
    86 well-known collections, up to 8 granules each, chosen to span the record. Grades each archive A to F on the properties of its bytes.
    <p class="text-sm mt-2">Answers: <i>what would a cube over the whole record require?</i></p>
    <p class="text-xs mt-2"><a href="https://github.com/alex-s-gardner/EarthDataVirtualizabilityScore">github.com/alex-s-gardner/EarthDataVirtualizabilityScore</a></p>
  </div>
  <div class="card">
    <span class="eyebrow">Breadth · the readers</span>
    <b>virtual-zarr-coverage</b>
    Every cloud-hosted CMR collection in an array format, most used first. Records how far each granule gets through VirtualiZarr and xarray, and which feature is missing.
    <p class="text-sm mt-2">Answers: <i>what does the tooling read today?</i></p>
    <p class="text-xs mt-2"><a href="https://github.com/NASA-IMPACT/virtual-zarr-coverage">github.com/NASA-IMPACT/virtual-zarr-coverage</a></p>
  </div>
</div>

<!--
The framing is EarthDataVirtualizabilityScore's own (README, "Method", last paragraph): "It covers breadth and the readers; this benchmark covers depth and the archives... theirs is closest to 'what does the tooling read today', this one to 'what would a cube over the record require'."
86 collections, 619 granules: README, "Coverage". 69 of the 86 were sampled at 8 granules.
-->

---
layout: section
class: gradient
---

<span class="eyebrow">Part 1 · EarthDataVirtualizabilityScore</span>

# Grading the archives on <span class="accent">their bytes</span>

<p class="opacity-80">Alex Gardner · 86 collections, 619 granules</p>

---

<span class="eyebrow">Method</span>

# Eight granules, chosen to <span class="accent">find a disagreement</span>

<div class="cards">
  <div class="card"><b>The sample</b>The two earliest granules, the two latest, and four spread between them, all from one series a single cube would hold.</div>
  <div class="card"><b>The criteria, in order</b>Does a parser read it? Would bytes need rewriting? Could it read without error and return wrong values? What does a read cost?</div>
  <div class="card"><b>What a grade means</b>A grade of D or F rests on a counterexample. A grade of A or B means that no blocker appeared in at most 8 granules.</div>
</div>

<p class="text-sm mt-6">35 collections are split by tile, band, track or version. For those the sample is narrowed to one value first, so the grade describes a cube per tile, not one over the collection.</p>

<!--
README, "How each column was measured" (sampling) and "Method" (order of criteria). "A sample can refute stability but cannot establish it."
35 narrowed collections: README, "Sample comparability". Example: HLSL30 is narrowed to MGRS tile T59WNT.
The grade describes the whole record. A collection graded D because its 2002 granules differ from its 2026 granules may virtualize cleanly over a recent span.
-->

---

<span class="eyebrow">Results</span>

# Eight of 86 are virtualizable <span class="accent">as they stand</span>

<Bars
  :max="40"
  :strong="['A']"
  :rows="[
    ['A', 8, 'Virtualizable as is'],
    ['B', 34, 'Virtualizable, but inefficient or over part of the product'],
    ['C', 1, 'Virtualizable, with a risk of wrong values'],
    ['D', 27, 'Not without rewriting bytes'],
    ['F*', 8, 'Could not be read: the gap is in the readers'],
    ['F', 7, 'Could not be read: the obstruction is in the files'],
    ['U', 1, 'Not measured: the probe ran out of time'],
  ]"
/>

<p class="text-sm mt-4">All eight A grades are gridded Level 3 or Level 4 products. 18 of the 27 D grades are below Level 3.</p>

<!--
Counts from results/virtualizability.csv, column `grade` (86 rows). Grade definitions: README, "Grades".
The eight A: AVHRR_OI-NCEI-L4-GLOB-v2.1, GLDAS_NOAH025_3H, GPM_3IMERGDF, GPM_3IMERGHH, TELLUS_GRAC_L3_JPL_RL06_LND_v04, TELLUS_GRFO_L3_JPL_RL06.3_LND_v04, NLDAS_FORA0125_H, OSTIA-UKMO-L4-GLOB-REP-v2.0. Four are at PO.DAAC and four at GES DISC.
D by level, same file: L2 12, L2A 3, L2B 1, L1 1, L1B 1 (18 below Level 3), L3 6, L4 3.
-->

---

<span class="eyebrow">Results</span>

# Which property stops <span class="accent">the most archives</span>

<Bars
  style="--bar-label: 3.2rem"
  :max="40"
  :strong="['H2', 'H0']"
  :rows="[
    ['G', 26, 'Granules do not share one grid'],
    ['T', 25, 'Time is not a dimension the data arrays share'],
    ['P-md', 22, 'The chunk index is scattered through the file'],
    ['P-sz', 22, 'Chunks are too small: a read costs many requests'],
    ['H2', 18, 'Chunk shape differs between granules'],
    ['H0', 15, 'No parser accepts the file'],
    ['H3', 8, 'A partial chunk would land inside the array'],
    ['S1', 3, 'Scale, offset, fill value or time units disagree'],
  ]"
/>

<p class="text-sm mt-3">Collections that fail each criterion, of 86. A collection is counted once for each criterion it fails. H2 and H0 are highlighted because they are the ones that prevent a store: H2 decides 18 of the 27 D grades.</p>

<!--
README, "Where the blockers fall", column Failed. Not shown: H5 (codec chain) 2, H4 (data type) 1, V (same arrays in every granule) 1. 17 to 26 collections are "unsettled" on each criterion below H0, mostly because no granule opened.
G, T, P-md and P-sz lower a grade to B; they do not prevent a virtual store. H2, H3, H4, H5 make a D. S1 makes a C: the cube reads without error and returns wrong values.
D grades by deciding criterion (results/virtualizability.csv, column `blocker`): H2 18, H3 7, H5 2.
H3 is the swath failure: granule length is not a multiple of chunk length, so a short chunk lands mid-array.
-->

---

<span class="eyebrow">Results</span>

# Fifteen unreadable, and for eight <span class="accent">the files are fine</span>

<div class="cards">
  <div class="card">
    <span class="big">8 × F*</span>
    <b>The gap is in the readers</b>
    HDF4 and HDF-EOS2 products such as MOD09GA, AIRS3STD and CERES SYN1deg. The files already hold the byte ranges a manifest needs. Nothing is asked of the producer.
  </div>
  <div class="card">
    <span class="big">7 × F</span>
    <b>The obstruction is in the files</b>
    A text <code>_FillValue</code> on a numeric array (VNP09GA), several dimension scales on one axis (ATL11), a data type Zarr cannot express (GEDI L4A), or a format with no chunks to point at (SRTMGL1).
  </div>
</div>

<p class="text-sm mt-6">An F* is the cheapest grade to move: one fix to the HDF4 reader can move several collections. An F asks the producer for one named change.</p>

<!--
README, "The rows nothing could be read from". F*: AIRS2RET, AIRS3STD, MYD04_L2, CER_SSF1deg-Day_Aqua-MODIS, CER_SYN1deg-1Hour_Terra-Aqua-NOAA20, MIL2TCST, MOD09GA, MOD35_L2. F: CAL_LID_L1-Standard-V4-51, GRACEFO_L2_JPL_MONTHLY_0063 (ASCII), ATL11, GEDI_L4A_AGB_Density_V3_2508, SRTMGL1 (HGT), VNP09GA, VNP13A1.
F or F* is settled by reopening the file (the repository's stage 6), not by reading the exception.
A container fix alone does not make a cube: a readable archive still has to pass H2 and H3.
Four failures cover the eight F* rows: KeyError 'data' (AIRS2RET, AIRS3STD, MOD09GA), a dimension-name count that does not match the rank (MOD35_L2, MYD04_L2), a vgroup name that is not UTF-8 (the two CERES products; README "Coverage"), and a store that opens with no arrays (MIL2TCST; results/virtualizability.csv).
CAL_LID_L1-Standard-V4-51 is graded F with the diagnosis "undetermined": the probe could not tell whether its blocks are addressable.
-->

---

<span class="eyebrow">What it asks of producers</span>

# Writing an archive <span class="accent">that virtualizes</span>

<div class="cards">
  <div class="card"><b>Keep it fixed for the life of the product</b>One chunk shape, data type and codec chain per variable. One set of variable names. One scale, offset, fill value and time epoch.</div>
  <div class="card"><b>Make granules tile one array</b>One grid for every granule. A granule length that is a multiple of the chunk length. Time as a dimension of the data.</div>
  <div class="card"><b>Make a read cheap</b>The chunk index in one place near the front of the file. Chunks of a few MB, so a full read is tens of requests.</div>
</div>

<p class="text-sm mt-6">The third card helps every reader of the files, not only a virtual store. In 44 of the 86 collections the chunk index is scattered, in every sampled granule or in some.</p>

<!--
README, "Writing an archive that virtualizes": ten recommendations, grouped here into three. First card: H2, H4, H5, V, S1. Second: G, H3, T. Third: P-md, P-sz.
"An archive that meets these is a datacube over its whole record at the cost of a manifest, without changing a byte of what it already distributes."
P-md and P-sz: 22 failed and 22 partial on P-md; 22 failed and 16 partial on P-sz ("Where the blockers fall"). The slide's 44 is P-md failed plus partial.
-->

---
layout: section
class: gradient
---

<span class="eyebrow">Part 2 · virtual-zarr-coverage</span>

# Surveying what the <span class="accent">readers</span> can open

<p class="opacity-80">NASA IMPACT · every cloud-hosted collection in an array format</p>

---

<span class="eyebrow">Method</span>

# Five phases, from the catalog to <span class="accent">one store</span>

<div class="steps">
  <div class="card"><b>1 · Discover</b>Get the cloud-hosted collections from CMR, most used first.</div>
  <div class="card"><b>2 · Sample</b>Pick granules from each, spread across its revisions.</div>
  <div class="card"><b>3 · Parse</b>Can VirtualiZarr build a manifest from the granule?</div>
  <div class="card"><b>4 · Open</b>Does the manifest load as an xarray Dataset or DataTree?</div>
  <div class="card"><b>5 · Combine</b>Are the granules consistent enough to be one store? If not, how do they differ?</div>
</div>

<p class="mt-6">Every failure is assigned to a named category, and every difference between granules to a feature that the collection requires.</p>

<p class="text-sm">By default the survey builds references and compares structure. It reads data values only with <code>--read-check</code>, which compares each variable with the source file.</p>

<!--
virtual-zarr-coverage README, "How it works". The README's names for phases 3 to 5 are Parsability, Datasetability and Datatreeability, and Cubability.
The failure categories are in docs/design/taxonomy.md: 26 buckets besides SUCCESS, among them UNSUPPORTED_CODEC, CONFLICTING_DIM_SIZES, MISSING_DATA_REFERENCES. New ones are added when an error recurs under OTHER.
`discover --top N` ranks by CMR's usage score. `sample --n-bins N` takes N granules evenly spaced in revision-date order, oldest and newest included (docs/design/cost.md).
-->

---

<span class="eyebrow">Output</span>

# Each collection gets a readiness and <span class="accent">a list of features</span>

| Collection | Readiness | Features required |
|---|---|---|
| `GPM_3IMERGDF` | Ready as is | None |
| `M2TMNXAER` | Ready with released settings | Time units that are set in each granule |
| `SWOT_L2_LR_SSH_EXPERT_D` | Ready with released settings | A reader setting for this collection. A new dimension to join the granules along. |
| `Daymet_Daily_V4R1_2129` | Blocked on a feature | A codec chain that changes between granules. A chunk length that changes along the join axis. |
| `MOD09GA` | Blocked on a feature | An HDF4 file layout that the HDF4 parser cannot read |

<p class="credits">An example of the output, from a test on a small number of collections. It is not a survey result.</p>

<!--
The table and its caveat are copied from the virtual-zarr-coverage README. The published results are from a pilot run on a small number of collections; results for all array-like collections are not published.
"Ready" means the survey found no problem in the sample.
Readiness values (src/vzc/features.py): ready as is, ready with released settings, needs a review, blocked on a feature, not assessed.
-->

---

<span class="eyebrow">Output</span>

# The count that matters: collections <span class="accent">per feature</span>

<div class="cards">
  <div class="card"><b>A status for every feature</b>Released. Needs a review by someone who knows the product. Prototype only. A reader fix. No parser. No known route without rewriting the data.</div>
  <div class="card"><b>Three counts for every feature</b>The collections that require it, the granules in them, and the collections for which it is the only thing missing.</div>
  <div class="card"><b>Tracked over time</b>The same locked sample is rerun against each release, and against unreleased branches, to show what a change unlocks.</div>
</div>

<p class="mt-6">The third count is the one a census can rank work by: the collections that become readable when that single feature ships.</p>

<!--
README: "For each feature, the report also gives the number of collections and granules that require it. It gives the number of collections for which it is the only missing feature."
Feature statuses (src/vzc/features.py, FeatureStatus): RELEASED, NEEDS_REVIEW, PROTOTYPE, MISSING, READER_GAP, NONE_KNOWN, NOT_ASSESSED. Features are grouped by where they bite: reading a granule, opening it in xarray, joining granules into one array, keeping values right.
Snapshots: docs/glossary.md, "Snapshots". A release snapshot pins every dependency to a date; a preview snapshot adds a git revision of unreleased work. No snapshot history is published yet.
-->

---

<span class="eyebrow">Scale</span>

# A full run is <span class="accent">a day and a few dollars</span>

<div class="cards">
  <div class="card"><span class="big">6,022</span>collections in an array format with at least one granule, of 9,577 that are cloud-hosted.</div>
  <div class="card"><span class="big">90%</span>of recorded use is in the 1,000 most-used collections. They hold 48% of the granules.</div>
  <div class="card"><span class="big">26 h</span>for all of them at 5 granules each on one machine in us-west-2, for about $2.65. About 15 minutes as Lambda functions.</div>
</div>

<p class="text-sm mt-6">Outside AWS the same run downloads about 8 TB and costs the data provider about $740 in data transfer, so a full run belongs in us-west-2.</p>

<p class="credits">Estimates at public list prices, made on 4 December 2026 from a CMR inventory of 5 November 2026.</p>

<!--
virtual-zarr-coverage docs/design/cost.md, "The short version" and "Axis 1". In us-west-2 the run costs the data provider about $0.40. Outside AWS it takes about three weeks and costs the executor about $510, mostly storage. Lambda: about $3.50; three collections have granules too large for a function.
"Recorded use" is CMR's usage score, the order `discover --top N` follows. Top 100: 44% of use, 10% of granules. Top 500: 75% and 36%.
More granules per collection: two already show a change that persists. Rare odd granules need many: at 1 in 20, five granules find one 23% of the time.
8 TB: README, "Quick start".
-->

---
layout: section
class: gradient
---

<span class="eyebrow">Part 3</span>

# What a census can take <span class="accent">from each</span>

---

<span class="eyebrow">Side by side</span>

# The same collection, <span class="accent">two readings</span>

| Collection | Grade | What the grade rests on | Coverage survey (example output) |
|---|---|---|---|
| `GPM_3IMERGDF` | A | No blocker | Ready as is |
| `Daymet_Daily_V4R1_2129` | D | Some granules add a shuffle filter before compression | Blocked: a codec chain that changes between granules |
| `MOD09GA` | F* | The HDF4 reader cannot follow the HDF-EOS2 layout | Blocked: an HDF4 layout the parser cannot read |
| MERRA-2 (`M2T1NXSLV`, `M2TMNXAER`) | C | Each granule counts time from its own start | Ready with released settings: time units set in each granule |

<p class="text-sm mt-4">Three agree. The fourth shows the difference in the question. The score marks a risk in the files: combined carelessly, the dates decode wrongly and nothing fails. The survey records that released software handles it when the store is built the right way.</p>

<!--
Grades and reasons: EarthDataVirtualizabilityScore results/virtualizability.csv, columns `grade` and `blocker`. Daymet: "H5: codec chain differs across granules (tmin: BytesCodec+Zlib vs BytesCodec+Shuffle+Zlib)". SWOT: "H2: chunk shape differs across granules (geoid: [9865, 69] vs [9866, 69])"; each granule is stored as one chunk, so its length is its chunk shape.
Right-hand column: the example table in the virtual-zarr-coverage README, which is from a small test and is not a survey result.
The MERRA-2 row is two collections with the same property: the grade is for M2T1NXSLV ("S1: time.units: 4 distinct epochs, minutes since 1980-01-01 00:30:00 through minutes since 2017-05-19 00:30:00"), the example row for M2TMNXAER. Say so if asked.
SWOT is left off the table on purpose. The score grades SWOT_L2_LR_SSH_2.0 a D because one sampled granule is 9,865 lines long and the others 9,866. The survey's example lists SWOT_L2_LR_SSH_EXPERT_D as ready when joined along a new dimension, but it is a different collection and a different sample, and by default the survey leaves products below Level 3 out of its cubability totals (docs/design/architecture.md).
The two also sample differently: the score takes eight granules by observation time, ends and interior; the survey takes N evenly spaced by revision date. docs/design/cost.md notes that when one granule in seven is odd, a five-granule sample finds one 54% of the time, and cites the SWOT case.
-->

---

<span class="eyebrow">For the census</span>

# Each survey names a <span class="accent">different lever</span>

<div class="cards">
  <div class="card">
    <span class="eyebrow">Score</span>
    <b>What to ask of producers</b>
    Which archives are ready now, which byte-level property stops each of the others, and what to write differently in the next version.
  </div>
  <div class="card">
    <span class="eyebrow">Coverage</span>
    <b>What to build in the readers</b>
    Which missing feature holds back the most collections, across the whole catalog and weighted by use.
  </div>
  <div class="card">
    <span class="eyebrow">Both</span>
    <b>Where they meet</b>
    The score classifies its reader failures with the coverage survey's taxonomy. That taxonomy now has categories for the HDF4 failures behind the F* grades.
  </div>
</div>

<!--
EarthDataVirtualizabilityScore README, "Cross-referenced against the companion survey": it vendors the survey's classifier and reports which refusals had no bucket. At the time, the survey had 22 buckets and the HDF4 failures classified as OTHER.
virtual-zarr-coverage docs/design/taxonomy.md now has MISSING_DATA_REFERENCES (KeyError 'data'), DIMENSION_NAMES_MISMATCH and NON_UTF8_TEXT, each marked "seen with the HDF4 parser". These are the three messages behind the F* grades.
-->

---

<span class="eyebrow">For the census</span>

# What neither survey <span class="accent">measures</span>

<div class="cards">
  <div class="card"><b>How much faster</b>Both say whether a collection can be virtualized. Neither times a read before and after. That is the trade-study benchmark in this repository.</div>
  <div class="card"><b>Whether values are right</b>The score verifies values on top-graded collections. The survey reads values only with <code>--read-check</code>. Neither does so for every collection.</div>
  <div class="card"><b>The whole catalog, in depth</b>The score covers 86 collections. The survey's results for all 6,022 are not published yet: what is public is a pilot.</div>
</div>

<p class="mt-6">A census of how much virtualization would help needs all three: breadth from the survey, depth from the score, and a measured gain to multiply by.</p>

<!--
Trade-study benchmark: benchmarks/trade_study/ in this repository, and the deck in decks/coda-presentation/.
Score verification: EarthDataVirtualizabilityScore README, "Verification", and results/verification.md. It combines granules of a top-graded collection, reads slices through the virtual dataset and compares them with h5py.
Other access improvements the score already measures per collection, apart from virtualization: metadata locality (P-md), chunk size (P-sz), and whether DMR++ sidecars exist (45 of 86 yes, 41 no; column `dmrpp`).
-->

---
layout: cover
class: gradient text-center
---

# Thank you

<p class="opacity-90"><a href="https://github.com/alex-s-gardner/EarthDataVirtualizabilityScore">github.com/alex-s-gardner/EarthDataVirtualizabilityScore</a></p>

<p class="opacity-90"><a href="https://github.com/NASA-IMPACT/virtual-zarr-coverage">github.com/NASA-IMPACT/virtual-zarr-coverage</a> · <a href="https://nasa-impact.github.io/virtual-zarr-coverage/">nasa-impact.github.io/virtual-zarr-coverage</a></p>
