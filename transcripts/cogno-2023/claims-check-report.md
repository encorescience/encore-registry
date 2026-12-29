The file is ready for an attempt. I corrected nine things, all from the paper, and nothing was committed.

**Checker result:** `claims/cogno-2023.yaml: 46 claims, 46 quotes, 29 statistical values, 1 problems`. The one problem is `VALUE NOT FOUND fig3b-locking-all 6.1e-05`. The paper prints "6.1 × 10 5" with the minus sign lost. With 15 sessions and W = 120, the exact two-sided signed-rank p is 2/2^15 = 6.1e-5, so the recorded value is right and stays.

**Changes, by claim:**
- **Header:**
  - It referred to a Fig. 2e claim needing the fluorescence traces. There is no such claim, so I removed the reference.
  - The model's code time constant is 25.8 s, not 25.6 s (200 steps × 129 ms).
- **edf12-model-template:**
  - The criterion now says the code's 25.8 s is close to the Methods' 25.6 s, not the same.
  - It now names the paper's inconsistent input lengths. The Methods' compression factors don't match the lengths they list, and the Extended Data Fig. 12c legend shows 400 s, 120 s and 30 s. The lengths the Methods list are the ones run.
- **fig1-oscillatory-cells-calcium:** the Methods give 5,695 oscillatory cells for 20 s epochs, while the Results give 5,691. The criterion now names both; the tolerance covers both.
- **fig2b-pca-sequences:** the paper shows this only as raster plots and gives no measure for shuffled data. Using the oscillation score on shuffled data is now marked as a reading not taken from the paper, and the outcome rests on it.
- **edf4a-lag-vs-correlation-sorting:** the legend doesn't say the 301 pairs include the seed cell, so the two listed readings are not the only ones the text allows. The criterion now says this.
- **fig2g-sequences:** the 10 s and 60 s bounds are now labelled as a reading of "tens of seconds to minutes", not numbers from the paper.
- **edf8bc-local-phase-similarity:**
  - Added the three neighbourhood counts that were missing: 16, 16 and 18.
  - Stated how two garbled phrases in the legend are read: "25 sequences were slightly above the cutoff" as 25 significant sequences, and "19/451" as 19 of 421.
- **edf8f-centre-of-mass:** added the 2 s bin count (23 of 421).

All other statements, sources, statistics, tolerances and methods matched the paper. Every claim comes from this paper.

**What remains open:**
- Fig. 3b: the null value of the signed-rank test is not stated. The criterion already names readings of 1% and 5%.
- Several helper functions are missing from the paper's code repository. I did not check the header's description of the code against the repository myself.
- Three findings are shown only as images and have no claim: Extended Data Fig. 7f (sequences persist after removing the most locked cells), Fig. 2c (ring-shaped manifold) and Extended Data Fig. 4d (non-linear sortings). I judged them robustness displays, not main findings.

These changes and open points are recorded in the `checks` entry at the end of the file, with `ready: true`.
