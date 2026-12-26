I wrote `claims/bonnevie-2013.yaml`. It passes `claims_check.py` with 0 problems. Nothing is committed.

**Text read**
- I read the version of record in full: main text, legends, Online Methods and Supplementary Figures 1 to 8.
- I opened PDF pages 4 to 7 and 11 for figures and equations the text garbles.
- The paper links no code. The dataset record names code for a later paper (Almog et al.), which I did not read.

**Counts**
- There are 41 claims. All have a quote and a criterion, 23 have statistics and 31 have expected values. All use `data: dataset`.

**Details the paper leaves open, with the readings named**

| Detail | Readings |
|---|---|
| T30–T160 value | mean of 10-min blocks (best supported); pooled data |
| Baseline value | first block; mean of both blocks; whole 20 min |
| Shuffle threshold | recomputed; printed 0.184 |
| Speed filter on firing rates | applied; not applied |
| 100-spike rule | baseline only; every block |
| Excluded experiments | hippocampal rate rule; deposited set as is |
| Cells passing the grid criterion | recorded cells or all cells as denominator; per cell or per block |
| "Became directional" | T30–T160 value; any block in T30–T160; any block after infusion |
| Preferred-direction drift | which block "T30" means; which comparison drift |
| Dynamic maps | divided by time spent, or counts; pair order; smoothing |
| Rate correlations and quartiles | experiments (best supported); cells |
| Downsampling | low-rate cells kept or dropped; one or both blocks |
| Chance values for coherence, stability and map correlation | data shuffled; form of the test |
| Theta | peak or mean power; band edges; normalization; which EEG |
| Border cells | those also passing the grid criterion counted or not |
| Model preferred directions | four (best supported); three as printed |

Smaller choices are named in each criterion. Where the paper gives no rule for judging a result (the outcome rule, "marginally", "~40 min", the model comparison), the file says the rule is its own.

**Missing from the paper**
- **Model:** the time constant τ is not given, so the file points to ref. 31 (Couey et al.).
- **Smoothing:** the rate-map kernel weights are left to ref. 28. The adaptive smoothing for border scores cites a "ref. 44" that is not in the reference list.
- **Not printed:** the directional threshold, cannula-tetrode distances per experiment, and P values for three of the no-difference comparisons.
- **Supplementary Videos 1 and 2:** not supplied; no claim rests on them.
- **Needed from the data:** four claims use the region of each cell or the histology.

**Inconsistencies in the paper, noted in the file**
- **Cell counts:** 273 cells are reported but the classes add to 173. 126 grid cells are reported but the tests use 143.
- **Layer II grid score:** the s.e.m. of ±0.24 is probably a misprint, so I used ±0.03 as the tolerance.
- **Figure 7e:** the legend's colours appear to be swapped.
