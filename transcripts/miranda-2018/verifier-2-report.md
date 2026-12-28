**Verifier report, round 2: Miranda et al. 2018 on PhysioNet culm 1.0.0**

The claims file has 19 claims. The attempt record has 19 outcomes: 7 reproduced, 11 partially reproduced and 1 not reproduced. Five rest on an assumption: purefreq-shape, threed-shape, fig6a-friedman, fig6a-tables1-conover and figs1-noise-robustness. Cell indices below are for the re-executed notebook; they differ from my round-1 numbering.

### 1. Outcomes

I agree with all 19 outcomes.

- **fig1b-one-third-power-law, not reproduced:** agree (cell 20). All four readings give it, and no subject has 4 of its 5 ellipses in range.
- **fig1c-two-elements-per-repetition, reproduced:** agree (cell 23). The median is 2.0 under every reading, and the files'-X variant (2.2) is now correctly inside.
- **ellipse-group, partially reproduced:** agree (cell 26).
- **purefreq-scaling, handwriting-shape, handwriting-scaling, threed-scaling, oned-with-targets, oned-without-targets, partially reproduced:** agree (cells 32, 35, 38, 44, 47, 50). K is now judged in m only, which is right.
- **purefreq-shape and threed-shape, reproduced (assumed: per-subject mean, O6a):** agree. The assumption is stated, and the medians are shown as a variant that gives a different outcome. It is reasonable, since the paper reports every group value as a mean.
- **fig6a-friedman, partially reproduced (assumed: main reading):** agree (cell 53). p < 0.05 under all 10 readings. χ² is 64.30, 0.20 below the bound. The assumption is stated and reasonable. Order 2 with the peak rule and per-subject means misses by only 0.006.
- **fig6a-tables1-conover, reproduced (assumed: main reading):** agree (cell 56). The assumption is reasonable, but see 2(a).
- **fig6bc-scaling-range, tables4-exponent-ttests, tables3-xyz-profiles, reproduced:** agree (cells 59, 62, 71).
- **table1-k-varies-across-subjects, partially reproduced:** agree (cell 65).
- **tables2-x-y-profiles, partially reproduced:** agree (cell 68). With the normal approximation, all four readings give {ellipse, ν = 4/3, Boston capitals}.
- **figs1-noise-robustness, partially reproduced (assumed simulation details):** agree. The assumption (0.5 and 1 s elements, every local maximum counted as a peak, after MATLAB's findpeaks default) is stated with a reason. The sweep in cell 75 shows the outcome depends on it: 0.25 s elements with any prominence rule reproduce every part. The assumption is acceptable because it is disclosed, but the outcome is weakly founded and depends on simulation details the supplement does not give.

### 2. Text against the printed outputs

Every "**Result:**" sentence, the Summary, the README and the notes check out against the outputs, except the following:

- **(a) Conover notes (record) and cell 57.**
  - The record says "Nine of ten readings give 12 of 12; order 2 with the peak rule and per-subject medians, and the forward-difference variant with medians, give 11." Cell 56 shows two readings at 11, so eight give 12.
  - Cell 57 says "One named reading (order 2, peak rule, per-subject medians) gives 11 of 12". That leaves out the forward-difference variant with medians, which also gives 11. O2 is named in the claims file. The record's deviation ("one named reading gives partially reproduced") has the same omission.
- **(b) Finding 10.** It says "Comparing mean profiles at 20 points finds five or four significant tasks, not two." That is the exact test, now only a variant. Under the adopted normal approximation, cell 68 gives three.
- **(c) figs1-noise-robustness notes.** They say "The element count holds in all 24 combinations." Cell 75 judges 6 duration × gap combinations (18 with Dmax), so 24 appears nowhere in the output. The claim itself holds, since n_ok is True everywhere.
- **(d) Finding 9, question (2).** It attributes the χ² range 58.9 to 64.6 to the velocity rule and the filter. The 58.9 comes from the forward-difference variant with medians (O2 and O6), per cell 53.

The record restates my round-1 reasons for all 19 claims accurately, and in my terms. My round-1 problem 10 (fragile matches) is carried only partly, through the ellipse and 1D-with-targets reasons, which is acceptable.

### 3. Round-1 points

- **Resolved:**
  - B1: the Wilcoxon test is now the normal approximation (cell 68).
  - B2: cell 75 sweeps the open simulation details, and the peak rule is now a stated assumption.
  - B3: there is now a 1E-9 margin in `judge` and in cell 23.
  - B4: K is judged in m only.
  - B5: the ruler check in cell 7 finds clustering at multiples of 2.5 cm at scale 1.01 to 1.02 and none at 1.3, so the positions are in true metres.
  - B6: the notebook header now says the O6 mean governs.
  - B7: both gaps are now stated.
  - B8: the disagreement is referred to a reader.
  - B9: the sternum variant is now mentioned.
  - B10: stated where it matters.
- **Remaining that bears on a conclusion:**
  - The figs1-noise-robustness outcome is fixed by the assumed element duration and peak rule (cell 75). It is disclosed and marked assumed; nothing more can be done without the authors' code.
  - The text errors in 2(a) and 2(b) do not change any outcome but should be fixed.
- **Remaining, not bearing on a conclusion:**
  - Cell 68 prints sums of positive ranks of about 210 minus the paper's W, so the paper's x − y differences have the opposite sign. That fits the paper's x being the files' X. Finding 1 rests on the ruler and handwriting extents (cell 9), which are strong evidence. The tension should be mentioned in finding 1.

### 4. Critical findings

None of the 10 findings is rated `critical`.

**Finding 2 (S07 Boston labels): rated `major`; I would rate it `critical`.** Cell 11 shows what it states. Bostonca04 to 06 have 2, 1 and 2 pen lifts, below every capitals file in the other subjects (5 to 11). Bostonca01 to 03 have 8, 6 and 6. These are cursive trials filed under the capitals label, and nothing in the files marks which ones. The other subjects number their cursive files 04 to 06, which supports this. An analysis that takes the file names as given puts three cursive trials into S07's Boston capitals. The missing cursive files are visible in the listing, but the mislabelled capitals are not. The effect on the results here is small: without S07, Boston capitals is 0.792 against 0.796 (cell 35).

The other ratings are right. Finding 1 (axes) is `major`: the swap is plain from the extents in cell 9 and blocks the 1D analysis if missed. Findings 3, 4 and 5 are `minor`, shown in cells 13, 15, and 5 and 7. Findings 6 and 7 are `minor` and name no cell, which is appropriate for metadata gaps.
