I wrote `claims/solyga-2021.yaml` with 52 claims. It passes `tools/claims_check.py` with 0 problems. Nothing is committed.

**Text read**
- I read the version of record (JATS text from PMC8673837): main text, Methods and all figure-supplement legends. No separate supplement carries results.
- No PDF was stored, so I saw no figures, and values shown only in a figure are not recorded.
- The ODI formula had lost its fraction bar. I restored it from the same XML at NCBI.

**Code read**
- I read the paper's code from Zenodo doi:10.5281/zenodo.5773734, which is separate from the Dryad data file. It has no k-means, no ODI computation, no code for the figure supplements, and no tests except the Figure 6g/h correlations.
- I opened no data file and skipped the notebook, which stores computed outputs. The code's README does describe the dataset's variables, and I read it; the file's header says so.

**Counts**

| | Claims |
|---|---|
| Total | 52 |
| With quotes | 52 |
| With statistics | 28 |
| With expected values | 17 |
| With criteria | 52 |

**Details left open, with the readings named in each criterion**
- **ODI and hit rate:** how infinite ODI values are handled, which tone durations enter the hit rate, and the chance window.
- **Laser effects on firing:** 6 to 56 ms or 0 to 200 ms after termination. The code defines PV+ cells by the laser effect itself, so their activation is true by construction.
- **Reaction times:** which ramp the single p-value belongs to, and mean or median per session.
- **Start of session (2d):** trial 10 or trial 20. The paper gives no test.
- **Decoder:** trial subsampling (Methods) or reshuffled trial order (code). The session-selection test is commented out in the code.
- **Clustering:** PSTH scaling, and the authors' cluster labels or a new k-means run.
- **Duration correlations:** 2000 ms interval only, or all intervals. The printed p-value in 6b fits the first.
- **Layer border:** 300 µm (text) or 350 µm (code).
- **Slow ramp in the 0.71 correlation:** 1 ms (legend) or 10 ms (Results).
- **Other choices:** which cells enter some supplement panels, the latency interval, sustained-activity scaling and bandwidth measure.

**Missing from or inconsistent in the paper**
- **Single-cell encoding (Figure 8):** there is no rule for when one neuron "encodes" a removal. The criterion borrows a 2 SD rule from the Figure 5 code, marked as an assumption.
- **Onset suppression (Figure 2 supplement 2g):** no stimulus details, measure or test are given, so this claim may end up blocked.
- **Offset cell counts:** the Figure 4 shares imply 257 MGB and 288 AAF cells, but Figures 6 and 7 use 307 and 285, and Figure 8 uses 275 and 284.
- **White noise in AAF:** rho = 0.01 is printed with p < 0.0001, which does not fit the sample size. I recorded it as printed.
- **Antidromic cells:** the number of cells behind the 82%, 9% and 9% is not given.
- **Figure 8 supplement 1:** the latency and decay comparisons have no claims, because the text never gives their direction.
