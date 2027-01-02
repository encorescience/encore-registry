# Round 3 verification, burleigh-2023-01

**I agree with all four proposed changes, and each should stay marked as assumed.** All four rest on one choice: running the 0.01 to 5 Hz SCR filter forwards only, instead of in both directions.

I read the code, printed outputs and plot of cell 148, the related cells, `scr_run` and `scr_cells` in `burleigh.py`, and the paper's SCR passages. I did not re-run the notebook or download the dataset.

## Verdicts

| Claim | Proposed | Agree? | Reason |
|---|---|---|---|
| scr-visual-acquisition | reproduced | **Agree** | Cell 148: t(21) = 3.04, p = 0.0062. The means are 0.338 and 0.204, inside 0.293–0.427 and 0.167–0.233. The test holds under S1 to S3, and both means fit under the main reading and S2 (b). The criterion needs only one such reading. |
| scr-no-imagery-to-view-generalization | reproduced | **Agree** | Cell 148: difference 0.053, t(22) = 1.85, p = 0.078, d = 0.39. The criterion is p ≥ 0.05 under the main reading. S1 to S3 are also above 0.05 (0.26, 0.078, 0.063). This is weak evidence of absence: the paper has d = 0.23, from 27 people against 23 here. |
| scr-other-pairs-not-different | reproduced | **Agree** | Cells 106 and 148: none of the nine pairs is below 0.05 (smallest p = 0.18), as the criterion requires. This is the firmest of the four, because it holds at all three starting levels and at every upper cut-off. |
| scr-bayes-generalization | partially reproduced | **Agree** | Cells 145 and 148: BF01 is 1.07 and 4.48. Both exceed 1 under the main reading, and no reading puts both within tolerance of 2.65 and 2.49. The first passes by only 0.07 and is 0.91 under S3 (b), but the criterion uses the main reading. |

## Checks behind the verdicts

**The numbers derive from the data.**
- The forwards filter is a causal run of the same first-order filter as the main reading, applied to the same trials and people.
- The outcomes are computed in code, and the rules in `judge` match the claims file for these four claims.
- I recomputed the two Bayes factors and the p values of the first two claims from the printed t values, and they agree.
- The plot in cell 148 matches the printed numbers.

**The source supports the direction.** I read the source passages through a fetch tool that returns extracts, not the full pages.
- **Burleigh et al. (2022)** gives a first-order Butterworth filter at 5 Hz and 0.01 Hz. It cites only Bush et al. (2018) for it and does not state the direction.
- **Bush et al. (2018)** used "a first-order, unidirectional Butterworth band-pass filter", "rather than the bi-directional filter used in previous work". It lists zero-centering before the band-pass.
- **The earlier paper by that group (2018, fnhum.2018.00262)** subtracts the mean of the first 10 ms to prevent distortion by the filter. That pipeline was bi-directional.

**Was the choice made to reach the result?** I cannot rule out that the results prompted the search.
- My round 2 report listed these four changes before the author read the source. The notebook and record disclose that the source was read with both results known.
- I still accept the choice. It rests on an outside source, no evidence supports two-way filtering, and it is applied to all 13 SCR claims. The other nine outcomes do not change.
- Removing the starting level is also justified. Recordings start at a median of 9.7 µS, and the first second and first 10 ms give the same outcomes.

**The claims file does not misread the paper** on these four claims. I checked them against the Results and Supplementary 2.5.5 and 2.5.6. The paper and its supplement name no SCR filter.

## Limits that should stay in the notes

1. **Starting level.** With nothing taken off, only scr-other-pairs-not-different changes. This is already disclosed.
2. **More false responses, not mentioned in the proposal.** Run forwards only, the filter scores 50% of quiet windows as responses, against 32% in both directions (cells 101 and 102). This may raise the condition means, so the match in scr-visual-acquisition is weaker evidence than it looks.
3. **The match to Bush et al. is partial.** That paper used a 0.033 Hz high-pass and a median filter first. Its direction is borrowed, but its full pipeline is not. The notebook quotes the 0.033 Hz but does not mention the median filter.
4. **Missing output.** Cell 148 does not print the nine other pairs under S1 to S3 with the forwards filter. The criterion uses only the main reading, so the outcome is unaffected.

## If the changes are accepted

- **Counts.** The record now has 37 reproduced, 5 partially reproduced, 10 not reproduced and 3 blocked. It would become **40, 4, 8 and 3**.
- **Use one main reading for all 13 SCR claims.** Forwards only should become the main reading throughout, including the measured values, notes, Result cells and plots of the nine claims whose outcomes stay the same.
- **Text to correct:**
  - Cell 122 and its note say "No reading has both means within tolerance".
  - Cells 98 and 147, the Summary, the README and the comments in `burleigh.py` describe two-way filtering as the main reading.
