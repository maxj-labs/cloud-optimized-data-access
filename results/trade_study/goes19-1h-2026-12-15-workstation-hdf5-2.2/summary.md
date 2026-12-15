# Trade-study run `goes19-1h-2026-12-15-workstation-hdf5-2.2`

180 trials, 0 failed. Medians of cold runs, one fresh process each.

Transport: s3. Client: **out of region** (client region: unknown, not AWS; host: other). Virtual-store index read from: local-disk. Discovery (s3-list): 0.15 s, measured when the granules were pinned; not in first byte.

## goes19: time to first byte, in parts (seconds)

| Case | Granules | Arm | n | Auth | Manifest | Chunk id | Bytes | **First byte** | min–max | Warm | Requests | MB on wire |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| `batch:0:1h` | 6 | `virtual_icechunk` | 3 | 0.00 | 0.41 | — | 0.05 | **0.45** | 0.45–0.46 | 0.053 | ≥ 8 | 0.1 |
| `batch:0:1h` | 6 | `tuned_h5py` | 3 | 0.00 | 0.55 | 0.00 | 0.29 | **0.85** | 0.74–0.88 | 0.003 | 3 | 16.7 |
| `batch:0:1h` | 6 | `download` | 3 | 0.01 | 0.00 | — | 1.13 | **1.14** | 1.10–1.16 | 1.021 | 3 | 25.6 |
| `batch:0:1h` | 6 | `ros3` | 3 | 0.00 | 0.95 | 0.00 | 0.26 | **1.22** | 1.15–3.20 | 0.002 | — | 25.4 |
| `batch:0:1h` | 6 | `user_stack` | 3 | 0.00 | 6.86 | — | 0.03 | **6.89** | 6.62–7.06 | 0.045 | 12 | 153.7 |
| `box:100:1h` | 6 | `virtual_icechunk` | 3 | 0.00 | 0.41 | — | 0.09 | **0.50** | 0.48–0.52 | 0.053 | ≥ 8 | 0.2 |
| `box:100:1h` | 6 | `tuned_h5py` | 3 | 0.00 | 0.54 | 0.00 | 0.30 | **0.85** | 0.79–0.96 | 0.004 | 3 | 16.7 |
| `box:100:1h` | 6 | `download` | 3 | 0.01 | 0.00 | — | 1.12 | **1.13** | 1.08–1.30 | 0.978 | 3 | 25.6 |
| `box:100:1h` | 6 | `ros3` | 3 | 0.00 | 0.95 | 0.00 | 0.27 | **1.23** | 1.22–1.73 | 0.006 | — | 25.6 |
| `box:100:1h` | 6 | `user_stack` | 3 | 0.00 | 9.12 | — | 0.03 | **9.13** | 7.29–12.01 | 0.078 | 12 | 152.5 |
| `churro:10:1h` | 6 | `tuned_h5py` | 3 | 0.00 | 0.57 | 0.00 | 0.29 | **0.86** | 0.85–1.04 | 0.003 | 3 | 16.7 |
| `churro:10:1h` | 6 | `virtual_icechunk` | 3 | 0.00 | 0.41 | — | 0.45 | **0.86** | 0.85–0.88 | 0.056 | ≥ 8 | 0.2 |
| `churro:10:1h` | 6 | `download` | 3 | 0.01 | 0.00 | — | 1.08 | **1.10** | 1.04–1.21 | 1.112 | 3 | 25.5 |
| `churro:10:1h` | 6 | `ros3` | 3 | 0.00 | 0.96 | 0.00 | 0.30 | **1.24** | 1.23–1.83 | 0.006 | — | 25.4 |
| `churro:10:1h` | 6 | `user_stack` | 3 | 0.00 | 6.92 | — | 0.12 | **7.05** | 6.64–7.13 | 0.046 | 12 | 152.4 |
| `churro:250:1h` | 6 | `tuned_h5py` | 3 | 0.00 | 0.56 | 0.00 | 0.30 | **0.85** | 0.81–1.03 | 0.004 | 3 | 16.8 |
| `churro:250:1h` | 6 | `virtual_icechunk` | 3 | 0.00 | 0.41 | — | 0.46 | **0.88** | 0.86–0.90 | 0.055 | ≥ 8 | 0.2 |
| `churro:250:1h` | 6 | `ros3` | 3 | 0.00 | 0.91 | 0.00 | 0.28 | **1.19** | 1.16–1.51 | 0.004 | — | 25.4 |
| `churro:250:1h` | 6 | `download` | 3 | 0.01 | 0.00 | — | 1.24 | **1.25** | 1.04–1.29 | 1.012 | 3 | 25.5 |
| `churro:250:1h` | 6 | `user_stack` | 3 | 0.00 | 7.38 | — | 0.04 | **7.42** | 6.92–8.22 | 0.026 | 12 | 152.5 |
| `pancake:1:1h` | 1 | `virtual_icechunk` | 3 | 0.00 | 0.41 | — | 0.06 | **0.46** | 0.45–0.48 | 0.051 | ≥ 8 | 0.1 |
| `pancake:1:1h` | 1 | `tuned_h5py` | 3 | 0.00 | 0.61 | 0.00 | 0.33 | **0.93** | 0.88–1.05 | 0.003 | 3 | 16.8 |
| `pancake:1:1h` | 1 | `download` | 3 | 0.01 | 0.00 | — | 1.12 | **1.14** | 1.06–1.30 | 0.909 | 3 | 25.6 |
| `pancake:1:1h` | 1 | `ros3` | 3 | 0.00 | 0.90 | 0.00 | 0.27 | **1.18** | 1.09–1.33 | 0.002 | — | 25.4 |
| `pancake:1:1h` | 1 | `user_stack` | 3 | 0.00 | 1.75 | — | 0.01 | **1.76** | 1.67–1.79 | 0.007 | 2 | 25.6 |
| `pancake:15:1h` | 6 | `virtual_icechunk` | 3 | 0.00 | 0.40 | — | 0.05 | **0.45** | 0.45–0.47 | 0.049 | ≥ 8 | 0.1 |
| `pancake:15:1h` | 6 | `tuned_h5py` | 3 | 0.00 | 0.57 | 0.00 | 0.30 | **0.87** | 0.73–1.15 | 0.003 | 3 | 16.7 |
| `pancake:15:1h` | 6 | `ros3` | 3 | 0.00 | 0.93 | 0.00 | 0.26 | **1.23** | 1.19–1.24 | 0.002 | — | 25.6 |
| `pancake:15:1h` | 6 | `download` | 3 | 0.01 | 0.00 | — | 1.24 | **1.26** | 1.24–1.33 | 1.000 | 3 | 25.4 |
| `pancake:15:1h` | 6 | `user_stack` | 3 | 0.00 | 7.10 | — | 0.02 | **7.20** | 6.80–7.21 | 0.016 | 12 | 152.5 |

## goes19: the whole question (seconds)

| Case | Granules | Arm | n | **End to end** | min–max | Last byte | Warm | Floor | × floor | Requests | MB on wire | Peak RSS MB | $ per question |
|---|---:|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `batch:0:1h` | 6 | `download` | 3 | **8.83** | 8.12–11.45 | 8.22 | 8.31 | 5.81 | 1.5 | 18 | 153.0 | 3,371.7 | 0.014242 |
| `batch:0:1h` | 6 | `tuned_h5py` | 3 | **9.31** | 9.03–9.46 | 8.69 | 6.97 | 5.65 | 1.6 | 24 | 153.2 | 3,386.6 | 0.014282 |
| `batch:0:1h` | 6 | `ros3` | 3 | **9.68** | 9.07–9.98 | 9.02 | 6.63 | — | — | — | 153.7 | 3,377.6 | 0.014330 |
| `batch:0:1h` | 6 | `virtual_icechunk` | 3 | **10.36** | 10.30–11.10 | 9.76 | 9.28 | 6.08 | 1.7 | ≥ 1,363 | 157.3 | 3,374.1 | 0.015259 |
| `batch:0:1h` | 6 | `user_stack` | 3 | **12.20** | 11.84–12.73 | 11.60 | 4.82 | 5.61 | 2.2 | 12 | 153.7 | 4,067.4 | 0.014487 |
| `box:100:1h` | 6 | `virtual_icechunk` | 3 | **0.61** | 0.57–0.81 | 0.61 | 0.13 | 0.20 | 3.1 | ≥ 25 | 2.5 | 169.0 | 0.000267 |
| `box:100:1h` | 6 | `tuned_h5py` | 3 | **5.34** | 4.75–5.49 | 5.34 | 3.49 | 3.72 | 1.4 | 18 | 100.8 | 143.0 | 0.009363 |
| `box:100:1h` | 6 | `download` | 3 | **6.20** | 5.44–8.11 | 6.20 | 5.75 | 5.81 | 1.1 | 18 | 153.4 | 292.3 | 0.014145 |
| `box:100:1h` | 6 | `ros3` | 3 | **6.51** | 6.18–6.88 | 6.51 | 5.02 | — | — | — | 153.6 | 151.6 | 0.014156 |
| `box:100:1h` | 6 | `user_stack` | 3 | **7.50** | 6.80–8.18 | 7.50 | 0.06 | 5.61 | 1.3 | 12 | 153.7 | 373.0 | 0.014236 |
| `churro:10:1h` | 6 | `virtual_icechunk` | 3 | **1.05** | 1.03–1.14 | 1.05 | 0.26 | 0.28 | 3.8 | ≥ 43 | 4.6 | 202.2 | 0.000485 |
| `churro:10:1h` | 6 | `tuned_h5py` | 3 | **5.20** | 5.15–5.32 | 5.20 | 3.48 | 3.72 | 1.4 | 18 | 100.7 | 144.0 | 0.009343 |
| `churro:10:1h` | 6 | `download` | 3 | **6.68** | 5.97–7.98 | 6.68 | 6.38 | 5.81 | 1.1 | 18 | 153.3 | 275.1 | 0.014162 |
| `churro:10:1h` | 6 | `user_stack` | 3 | **7.17** | 7.06–7.47 | 7.17 | 0.12 | 5.61 | 1.3 | 12 | 153.7 | 375.7 | 0.014219 |
| `churro:10:1h` | 6 | `ros3` | 3 | **7.26** | 6.93–7.43 | 7.26 | 5.19 | — | — | — | 153.8 | 152.3 | 0.014209 |
| `churro:250:1h` | 6 | `virtual_icechunk` | 3 | **1.17** | 1.14–1.18 | 1.17 | 0.36 | 0.35 | 3.3 | ≥ 61 | 6.5 | 205.3 | 0.000676 |
| `churro:250:1h` | 6 | `tuned_h5py` | 3 | **5.24** | 4.72–6.11 | 5.24 | 3.98 | 3.72 | 1.4 | 18 | 100.7 | 144.7 | 0.009346 |
| `churro:250:1h` | 6 | `download` | 3 | **6.12** | 5.68–6.25 | 6.12 | 5.84 | 5.81 | 1.1 | 18 | 153.3 | 282.7 | 0.014132 |
| `churro:250:1h` | 6 | `ros3` | 3 | **6.55** | 6.31–7.33 | 6.55 | 5.10 | — | — | — | 153.5 | 153.3 | 0.014184 |
| `churro:250:1h` | 6 | `user_stack` | 3 | **6.89** | 6.69–7.10 | 6.89 | 0.18 | 5.61 | 1.2 | 12 | 153.7 | 377.1 | 0.014207 |
| `pancake:1:1h` | 1 | `tuned_h5py` | 3 | **1.54** | 1.45–1.65 | 1.43 | 0.35 | 1.01 | 1.5 | 4 | 25.6 | 711.3 | 0.002387 |
| `pancake:1:1h` | 1 | `ros3` | 3 | **1.71** | 1.60–2.02 | 1.60 | 0.35 | — | — | — | 25.6 | 719.0 | 0.002393 |
| `pancake:1:1h` | 1 | `download` | 3 | **2.05** | 1.58–2.17 | 1.94 | 1.65 | 0.97 | 2.1 | 3 | 25.6 | 736.6 | 0.002414 |
| `pancake:1:1h` | 1 | `virtual_icechunk` | 3 | **2.17** | 2.10–2.17 | 2.05 | 1.54 | 1.11 | 2.0 | ≥ 233 | 26.5 | 715.4 | 0.002591 |
| `pancake:1:1h` | 1 | `user_stack` | 3 | **2.73** | 2.60–2.86 | 2.62 | 0.89 | 0.97 | 2.8 | 2 | 25.6 | 791.9 | 0.002448 |
| `pancake:15:1h` | 6 | `ros3` | 3 | **9.60** | 9.30–11.73 | 8.96 | 6.78 | — | — | — | 153.7 | 3,377.5 | 0.014325 |
| `pancake:15:1h` | 6 | `tuned_h5py` | 3 | **9.91** | 9.15–10.10 | 9.28 | 6.64 | 5.65 | 1.8 | 24 | 153.3 | 3,386.8 | 0.014293 |
| `pancake:15:1h` | 6 | `virtual_icechunk` | 3 | **10.43** | 10.31–10.77 | 9.82 | 9.57 | 6.08 | 1.7 | ≥ 1,363 | 157.5 | 3,374.2 | 0.015268 |
| `pancake:15:1h` | 6 | `download` | 3 | **10.57** | 8.21–10.91 | 9.96 | 7.52 | 5.81 | 1.8 | 18 | 153.5 | 3,388.7 | 0.014408 |
| `pancake:15:1h` | 6 | `user_stack` | 3 | **11.83** | 11.51–12.33 | 11.22 | 4.71 | 5.61 | 2.1 | 12 | 153.7 | 4,089.3 | 0.014449 |

## goes19: paired speedups

| Case | Measure | From | To | **Speedup** | 95% interval | Pairs |  |
|---|---|---|---|---:|---|---:|---|
| `batch:0:1h` | first_byte | `download` | `virtual_icechunk` | **2.57×** | 2.40–2.57 | 3 |  |
| `batch:0:1h` | first_byte | `ros3` | `virtual_icechunk` | **2.73×** | 2.55–6.97 | 3 |  |
| `batch:0:1h` | first_byte | `tuned_h5py` | `virtual_icechunk` | **1.90×** | 1.64–1.91 | 3 |  |
| `batch:0:1h` | first_byte | `user_stack` | `virtual_icechunk` | **14.99×** | 14.86–15.60 | 3 |  |
| `box:100:1h` | first_byte | `download` | `virtual_icechunk` | **2.24×** | 2.20–2.58 | 3 |  |
| `box:100:1h` | first_byte | `ros3` | `virtual_icechunk` | **2.43×** | 2.38–3.56 | 3 |  |
| `box:100:1h` | first_byte | `tuned_h5py` | `virtual_icechunk` | **1.68×** | 1.53–1.99 | 3 |  |
| `box:100:1h` | first_byte | `user_stack` | `virtual_icechunk` | **17.73×** | 15.06–23.91 | 3 |  |
| `churro:10:1h` | first_byte | `download` | `virtual_icechunk` | **1.30×** | 1.19–1.40 | 3 |  |
| `churro:10:1h` | first_byte | `ros3` | `virtual_icechunk` | **1.46×** | 1.40–2.12 | 3 |  |
| `churro:10:1h` | first_byte | `tuned_h5py` | `virtual_icechunk` | **1.00×** | 0.97–1.23 | 3 |  |
| `churro:10:1h` | first_byte | `user_stack` | `virtual_icechunk` | **8.15×** | 7.84–8.17 | 3 |  |
| `churro:250:1h` | first_byte | `download` | `virtual_icechunk` | **1.39×** | 1.18–1.49 | 3 |  |
| `churro:250:1h` | first_byte | `ros3` | `virtual_icechunk` | **1.37×** | 1.32–1.68 | 3 |  |
| `churro:250:1h` | first_byte | `tuned_h5py` | `virtual_icechunk` | **0.98×** | 0.92–1.15 | 3 |  |
| `churro:250:1h` | first_byte | `user_stack` | `virtual_icechunk` | **8.25×** | 8.01–9.35 | 3 |  |
| `pancake:1:1h` | first_byte | `download` | `virtual_icechunk` | **2.54×** | 2.32–2.72 | 3 |  |
| `pancake:1:1h` | first_byte | `ros3` | `virtual_icechunk` | **2.58×** | 2.29–2.96 | 3 |  |
| `pancake:1:1h` | first_byte | `tuned_h5py` | `virtual_icechunk` | **1.97×** | 1.96–2.28 | 3 |  |
| `pancake:1:1h` | first_byte | `user_stack` | `virtual_icechunk` | **3.69×** | 3.65–3.99 | 3 |  |
| `pancake:15:1h` | first_byte | `download` | `virtual_icechunk` | **2.78×** | 2.64–2.93 | 3 |  |
| `pancake:15:1h` | first_byte | `ros3` | `virtual_icechunk` | **2.63×** | 2.63–2.73 | 3 |  |
| `pancake:15:1h` | first_byte | `tuned_h5py` | `virtual_icechunk` | **1.93×** | 1.62–2.45 | 3 |  |
| `pancake:15:1h` | first_byte | `user_stack` | `virtual_icechunk` | **15.91×** | 14.53–15.92 | 3 |  |
| `batch:0:1h` | full | `download` | `virtual_icechunk` | **0.86×** | 0.78–1.03 | 3 |  |
| `batch:0:1h` | full | `ros3` | `virtual_icechunk` | **0.87×** | 0.87–0.97 | 3 |  |
| `batch:0:1h` | full | `tuned_h5py` | `virtual_icechunk` | **0.88×** | 0.85–0.90 | 3 |  |
| `batch:0:1h` | full | `user_stack` | `virtual_icechunk` | **1.15×** | 1.15–1.18 | 3 |  |
| `box:100:1h` | full | `download` | `virtual_icechunk` | **9.96×** | 9.49–10.09 | 3 |  |
| `box:100:1h` | full | `ros3` | `virtual_icechunk` | **10.60×** | 8.45–10.79 | 3 |  |
| `box:100:1h` | full | `tuned_h5py` | `virtual_icechunk` | **8.29×** | 6.56–8.93 | 3 |  |
| `box:100:1h` | full | `user_stack` | `virtual_icechunk` | **12.21×** | 8.35–14.27 | 3 |  |
| `churro:10:1h` | full | `download` | `virtual_icechunk` | **6.35×** | 5.23–7.77 | 3 |  |
| `churro:10:1h` | full | `ros3` | `virtual_icechunk` | **7.06×** | 6.07–7.07 | 3 |  |
| `churro:10:1h` | full | `tuned_h5py` | `virtual_icechunk` | **5.02×** | 4.56–5.06 | 3 |  |
| `churro:10:1h` | full | `user_stack` | `virtual_icechunk` | **6.87×** | 6.28–7.10 | 3 |  |
| `churro:250:1h` | full | `download` | `virtual_icechunk` | **5.32×** | 4.83–5.36 | 3 |  |
| `churro:250:1h` | full | `ros3` | `virtual_icechunk` | **5.73×** | 5.38–6.23 | 3 |  |
| `churro:250:1h` | full | `tuned_h5py` | `virtual_icechunk` | **4.46×** | 4.01–5.35 | 3 |  |
| `churro:250:1h` | full | `user_stack` | `virtual_icechunk` | **5.86×** | 5.86–6.05 | 3 |  |
| `pancake:1:1h` | full | `download` | `virtual_icechunk` | **0.94×** | 0.73–1.04 | 3 |  |
| `pancake:1:1h` | full | `ros3` | `virtual_icechunk` | **0.81×** | 0.74–0.93 | 3 |  |
| `pancake:1:1h` | full | `tuned_h5py` | `virtual_icechunk` | **0.73×** | 0.67–0.76 | 3 |  |
| `pancake:1:1h` | full | `user_stack` | `virtual_icechunk` | **1.26×** | 1.24–1.32 | 3 |  |
| `pancake:15:1h` | full | `download` | `virtual_icechunk` | **0.98×** | 0.80–1.05 | 3 |  |
| `pancake:15:1h` | full | `ros3` | `virtual_icechunk` | **0.93×** | 0.89–1.09 | 3 |  |
| `pancake:15:1h` | full | `tuned_h5py` | `virtual_icechunk` | **0.94×** | 0.89–0.95 | 3 |  |
| `pancake:15:1h` | full | `user_stack` | `virtual_icechunk` | **1.15×** | 1.07–1.18 | 3 |  |

Speedups measured in one session have no spread between sessions to be judged against: whether they are a detectable difference is not known until a second session is run.

## Reading the tables

- A dash under a part means the arm does not expose that step; its time is inside Bytes:
  - `download`: no chunk selection: the whole file is fetched.
  - `download`: no index: the whole file is fetched.
  - `ros3`: inside the read: each process looks up its own granule's chunks.
  - `tuned_h5py`: inside the read: each process looks up its own granule's chunks.
  - `user_stack`: inside the read: h5netcdf resolves chunks as it reads.
  - `virtual_icechunk`: inside the read: Icechunk fetches the chunk manifest on the first chunk request.
- Requests marked ≥ are a static minimum from the chunk grid, not a count. Other counts are byte ranges the client asked for.
- MB on wire is the host's receive counter over the trial, so it includes other traffic on a shared host.
- Floor = dependent round trips × median round-trip time + bytes ÷ measured bandwidth, from the session's probe.
- $ per question = S3 requests + transfer + compute at list price. Transfer is zero in region and internet egress otherwise.
- A speedup is the median, over trials paired by session and repetition, of one arm's seconds over another's. Its interval is a bootstrap of that median.
- Arms marked † are not gated: their values were not checked against the reference arm.
