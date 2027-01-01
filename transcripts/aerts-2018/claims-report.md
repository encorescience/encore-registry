I wrote `claims/aerts-2018.yaml` with 31 claims. The checker finds every quote and printed p-value or CI bound, with 0 problems. I did not open any dataset files or listings.

**Text read**
- **Paper:** PubMed Central full text (PMC6001263), including Methods, Table 1, legends and the review synthesis. There was no PDF, so I saw no figures.
- **Extended data not supplied:** Table 1-1 is an image that no result is computed from. Extended Data 1 is the code, which I read on GitHub instead:
  - `haerts/The-Virtual-Brain-Tumor-Patient` at `0e720ab`
  - `BrainModes/The-Hybrid-Virtual-Brain` at `84c2b84`

**Counts**

| Item | Claims |
|---|---|
| Total | 31 (30 findings, 1 link to Table 1) |
| With a quote | 31 |
| With statistics | 23 |
| With expected values | 8 |
| With a criterion | 31 |

**Details left open, with the readings named**
- **Simulator:** the binary they ran is not public, and the linked C code is a different (hybrid) version. Readings: another published implementation of the same model, or the linked code with its NMDA terms restored.
- **Region size:** voxel count or volume, or cortical surface area.
- **Tumor against non-tumor regions:** patient regions pooled, all subjects' regions pooled, or one mean per patient and kind of region.
- **Average control parameters (Figure 2A):** one J for all regions, a mean J per region, or J tuned again.
- **TR for average-matrix simulations (Figure 2C):** each subject's own, 2.1 s or 2.4 s.
- **fMRI motion covariate:** mean relative or mean absolute displacement.
- **Single-claim details:** what r = 0.80 is computed over (three readings), how modular stability is defined (three), and the simulated duration when TR is swapped (two).

The code settled several other points, including region size regression without an intercept, median-centred Levene's tests, and the last 180 simulated volumes.

**Missing from the paper**
- **No statistic printed:** three claims of absence have none. They are J tumor with global efficiency, modularity and participation coefficient, and working memory.
- **No significance level stated:** I took 0.05 from how the paper uses its p-values.
- **Not repeatable from the text:** the manual FreeSurfer edits and hand-drawn tumor masks.
- **Left without a claim:** three remarks with no number or method, listed in the file's header.

**Inconsistencies in the paper, noted in the criteria**
- The Discussion's reading of the reaction time result has the opposite sign to the Results. I followed the Results and the code.
- Figure 6 leaves out PAT31 for reaction time, but the regression keeps that patient.
- The working memory sentence names the same measure twice.
