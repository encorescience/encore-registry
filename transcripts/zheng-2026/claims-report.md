I wrote `claims/zheng-2026.yaml` with 30 claims. The quote checker reports 0 problems, and nothing was committed.

**Text read**
- I read the version of record from Europe PMC (PMC13500481), including Methods and legends, and the Supplementary Information PDF (Figs S1 to S7, Tables S1 to S5).
- The paper links no code. The figshare record it cites lists only source-data spreadsheets, which I did not open.
- For the dataset, I read the title and the README on its archive page. The registry's target list also showed me file counts by type. No data, event or metadata file was opened.

**Counts:** 29 claims have quotes and 1 is inferred (Fig S4, whose significance marks no sentence states). 14 have statistics, 7 have expected values, and all 30 have criteria.

**Details the paper leaves open, with the readings named**

| Detail | Readings |
|---|---|
| "Strongest" LFP channels | single best channel; mean of several |
| Z-score | run average on its baseline; single trials before averaging |
| Valley and peak search, 0 to 500 ms | peak after the valley; minimum and maximum in either order |
| Which 41 runs were kept | all thalamus runs; the paper's 41 if identifiable |
| Power normalisation | total at each time step; total over the whole period; percentage change from baseline |
| Frequency grid | 4 Hz; padded to 1 Hz |
| Fig 3 test | Mann-Whitney (legend, main reading); t-test (Results) |
| Fig 3 FUS against tactile, time span tested | 0 to 500 ms; 0 to 1000 ms |
| Spike sorting | stored unit labels; new Valley Seeking sort |
| Rate compared for a responsive unit | mean over 500 ms; any 20-ms bin |
| 95% bound for a responsive unit | SD; SEM; Poisson |
| Units counted among the 1233 | thalamus runs only; all FUS runs |
| Baseline for spike bin tests | 250 ms; 500 ms |
| Observations in Fig 6j | responsive units; all units; trials |
| BOLD test unit | runs; epochs |
| BOLD amplitude and time to peak | averaged time course; fitted curve |

Five criteria rest on a cut-off or measure the paper does not give, and each says so:
- tactile onset and offset windows
- "nearly all" channels
- pulse locking
- the 100 ms latency
- the 100-ms blocks for sustained against phasic spiking

**Inconsistencies in the paper, recorded in the file**
- **Fig 2e:** the Results print p < 0.001 and the legend p = 0.0198. The legend's value fits the printed U.
- **Fig 2f:** the printed p is exact for 5 tactile runs, not the 6 stated.
- **Fig 5d and 5e:** the superiority probabilities do not follow from the printed U values and unit counts.
- **Fig 1d:** the printed p does not fit an n of 7 runs.

**Missing**
- **Main-figure images:** no PDF was supplied and the publisher's site returned 503. I could not see which bins are marked in Figs 3 and 6j, or which target has the longer time to valley in Fig 6c. A second reader with the figures should check these.
- **Archive for the images:** the paper names none for the fMRI, MR-ARFI or CT data. The README describes electrophysiology only, so the fMRI, targeting, simulation and cross-modality claims probably cannot be tested on this dataset.
- **No-FUS control runs:** the README does not mention them, and five claims compare against them.
