BC = `liu2024_behaviour_cells.ipynb`, RS = `rslds.ipynb`, CV = `rslds_cv.ipynb`, CY = `rslds_cycle.ipynb`, ES = `rslds_estrogen.ipynb`. Numbers are cell indices from 0. I did not open the dataset or re-run the notebooks.

## 1. Outcomes and assumptions

The claims file has 24 claims, and the attempt record has 24 outcomes: 7 reproduced, 10 partially reproduced, 6 not reproduced and 1 blocked. I agree with 23 and disagree with one, fig3a.

| Claim | Recorded | Agree | Reason |
|---|---|---|---|
| fig1b | reproduced | yes | Both parts hold on both trial sets (BC 18). |
| fig1c | reproduced | yes | All four readings are within tolerance (BC 21). |
| fig1d | reproduced | yes | One reading of six matches, 11.75 (BC 24). |
| fig1e | reproduced | yes | 14.00 s; four of nine readings match (BC 27). |
| fig1g | reproduced | yes | One reading of four matches both numbers (BC 30). |
| fig2c | not reproduced | yes | 7.4 to 34.2%, median 22.7% (BC 35). |
| fig2e | partially | yes | Assumption (penalty) stated and reasonable. The ordering fails at five of the eight fixed penalties (BC 39). |
| fig2f | reproduced | yes | 0.492 and 0.470 (BC 42). Assumption stated and reasonable. |
| fig2i | not reproduced | yes | At best 0.200 and 15.5 s (BC 45). |
| ed3b | partially | yes, weakly | Assumption stated and reasonable. The direction reverses against the last equal-length stretch (BC 48). |
| fig3a | partially | **no: not reproduced** | See below. |
| fig3c | partially | yes, weakly | See below. The choice of state is stated. |
| ed3s | not reproduced | yes | The time constant is above 200 s in 4 of 15 mice (RS 13). Assumptions stated and reasonable. |
| ed4b | not reproduced | yes | 0.035 against 0.56 (RS 16). Assumption stated and reasonable. |
| fig3k | blocked, data missing | yes | The `laser_on` intervals last 301 to 313 s (RS 2). |
| fig4b | partially | yes | The decoder part holds and the level part fails, p 0.0043 (RS 22). Assumptions stated and reasonable. |
| fig4d | partially | yes, on the assumption only | See below. |
| fig4h | not reproduced | yes | 3 of 11 sessions (RS 28). Assumption stated and reasonable. |
| fig5c | not reproduced | yes | Receptive above unreceptive in 0 of 5 mice (a) and 3 of 5 (b) (CY 8). Assumption stated and reasonable. |
| ed6e | partially | yes | `assumed: true` is missing; see below. |
| ed7 | partially | yes | The partial rule is met with either factor on whole recordings (BC 54). |
| ed9j | partially | yes, weakly | The reference model does almost as well (CY 11). Assumptions stated and reasonable. |
| fig5k | partially | yes, weakly | It depends on fitting the most receptive day (ES 5). Assumption stated; its circularity is disclosed. |
| ed10c | reproduced | yes | p 0.44, 0.73 and 0.30 (BC 57). |

- **fig3a.**
  - The rule is "partially if it is positive but outside". A squared correlation cannot be negative, so the main reading can practically never give "not reproduced".
  - At the interval fixed beforehand, the result is 26.13% against 64.08%. No interval that was run falls in the range.
  - The 10-s interval is an assumption and is stated.
- **fig3c.**
  - "Most mice" is 9 of 15 under reading (a).
  - For m551 the chosen state holds 4 of 11,506 frames, and for m857 it holds 161 of 8,362 (RS 6 and 10). Both count towards the 9. Without them it is 7 of 15, and the rule would give "not reproduced".
  - The notebook does not mention this. The outcome is partial under each seed alone, so I keep my agreement.
- **fig4d.**
  - The assumption that the paper's mice are the `mating_inhibition` four was adopted after the result was seen. This is disclosed.
  - The duration argument for it is weak. Two of those four have intervals of 351 and 346 s, further beyond the paper's 1 to 5 min than any `laser_on` interval.
  - Over all eight mice the rule gives "not reproduced" (3 of 8).
- **ed6e.** The m541 tie is broken by assumption, and the other factor passes in both mice (BC 51), which would give "reproduced". The outcome therefore rests on an assumption, and the record should carry `assumed: true`.

**Claims file against the paper**
- fig2c tests one behaviour against all other bins. The Methods define choice probability for a pair of behaviours.
- fig2i uses 15 mice. The legend gives n = 4.
- fig3a calls ± 6.8 an SD. The paper does not say what it is.
- The header still refers to the rSLDS claims as blocked.

## 2. Sentences the outputs do not support

**Bearing on a conclusion**
- Attempt record, response on fig3a: "so the earlier in-sample match at 10 s is gone". CV 7 prints an in-sample squared correlation at 10 s of 0.64 for K = 3, which equals the paper's 64%. What is gone is a held-out match. No conclusion or note mentions the 0.64.
- Attempt record, finding 3: "but different cells (176 and 129; median best correlation 0.747)" and "The annotations of one mouse's session are filed under the other". See section 4.
- BC 28 and the fig1e notes: "all 92 male-annotated sessions (15.14 to 17.18 s) fall outside".
  - The criterion excludes the male-inhibition experiment. BC 27 drops only the `mating_inhibition` files and keeps the m764, m774 and m775 `laser_on` sessions, which RS 3 now identifies as male inhibition.
  - By my estimate, removing one interval of about 300 s from each would bring the no-merging reading to about 14.7 s, within tolerance.
  - The set also counts m541's primed recording and m438's receptive recording twice, because their annotations differ (BC 7).
  - The outcome does not change.

**Incomplete or overstated**
- BC 40: "With a fixed penalty of 1000 the ordering fails". It fails at 0.1, 1, 10, 100 and 1000 (BC 39). The fig2e notes have the same omission.
- RS 14: "so an interval between 2 and 5 s matches 0.88". The 2-s (0.935) and 5-s (0.821) means are both within the 10% rule, so at those intervals the notebook's own rule would give "partially". This is not said.
- RS 20: "no seed shows the push". RS 19 prints only the verdict "not" for each seed, which combines the push and the return.
- CY 12 and the ed9j notes omit a printed result. The rise after entry is largest on the primed day in 2 of 3 mice, and on the fitted day in 3 of 3 for both unprimed references (CY 11). The record also gives two reasons for recording partial where CY 12 gives three.
- CY 14: "The fits share a plane with the authors' own". For m541 the second canonical correlation is 0.53 (CY 6). The last sentence of that paragraph concedes this.
- fig5k deviations: "models of the days ranked third to seventh by accepting behaviour give no correlation (p at least 0.41)". This is true of reading E only. Reading F goes down to p 0.29 (ES 5).
- ES 8: "The projection of Fig. 5h ... brings the correlation out". It does so only for the most receptive day's model. The second-ranked day gives p 0.035 and 0.338, which fail the notebook's bound.
- README: "three sessions' traces do not align with their annotations at zero lag". Most sessions peak at 1 to 3 s. The three peak outside 0 to 3 s (BC 5).
- README and BC 60 say m764's cycle day 1 "is" the primed session. Finding 1 says the files do not show which label is wrong.

**No printed support**
- Selection finding: "35 against 43 male sniffs" for m438. No cell prints these counts, and the finding names no cell.
- Finding on raw traces: the minimum of -5476.8 is in RS 2, not in the BC 15 cell it names.
- "The paper cites version 0.240814.1849" (README, BC 0, RS 0, finding 5). The paper text I was given has only the accession code 001097.

All other numbers I compared in the conclusions, summaries, README and notes match the outputs.

**My round-1 reasons.** 23 of 24 are copied word for word, and all 24 of my outcomes are recorded correctly. The fig3k reason is condensed from my text and is fair. Its last sentence is the author's, and it leaves out my remark that the archive files would be testable if the intervals were about 10 s.

## 3. Round-1 points

| Status | Points |
|---|---|
| Resolved | 4 (seeds), 5 (automatic test), 6 (metric and held-out scoring), 7 (fit window), 8 (ed9j projection), 9 (fig5k readings), 12 (ed3s intervals), 13 (ejaculation sessions), 14 (decoder splits), 15 (ACHW length), 16 (other factor for ed7) |
| Resolved as far as the claims file allows | 1 (pairwise choice probability shown as a variant), 17 (wider penalty grid; the penalty choice is still not nested, and this is stated) |
| Partly resolved | 2 (4-mouse subsets shown; claims-file wording unchanged), 3 (rules are now stated as the author's own), 10 (slow mode added in RS and for fig5k A to D, but not for the projections in ed9j and fig5k E and F), 11 (K = 1 to 4 compared in sample with one seed, not by cross-validation), 18 (m776 removed; see fig1e above) |
| fig3k | Resolved |

**What remains that bears on a conclusion**
1. The fig3a rule cannot fail, and the in-sample 0.64 is not disclosed.
2. The fig3c majority depends on two states that are almost never visited. Reading (a) of fig5c selects states the same way, and state occupancy is not printed there.
3. fig4d depends on a choice of sessions made after the result was seen.
4. ed6e lacks its assumption flag.
5. ed9j and fig5k rest on projections that favour the day of the fit. For ed9j, the unprimed reference wins in 2 of 3 mice against 3 of 3. For fig5k, one seed gives p 0.40 once the models' own trials are left out.
6. K = 3 is still assumed for every rSLDS claim.
7. The fig2c criterion and the fig2i sample size need a decision on the claims file.

## 4. Critical findings

Findings 1 to 4 are rated `critical`. Each names a cell that exists.

| No. | Shown by the outputs? | Rating |
|---|---|---|
| 1, m764 | Yes. BC 11 shows 9077 x 138 in both files and a minimum cell correlation of 1.000000. The shared male annotations are in BC 7, not in the named cell. | Critical is right: one recording is deposited as two experiments. |
| 2, m776 | Yes. BC 12 shows identical arrays and different annotations. The -5 s shift is in BC 5. The opto file is not among the BC 5 outliers, which suggests the traces belong to the opto session. The finding could say so. | Critical is right. |
| 3, m541 and m542 | In part. BC 13 shows the same frame count, 17 mounts each and the same first four mounts. BC 7 shows that all male annotations match. The interpretation is not shown. | Critical is right under either reading. |
| 4, m542 weights file | Yes for the content. BC 14 shows 10527 x 72, median correlation 0.802 with 543 day 1, and the annotation counts of m542 day 2. The weights are 72 x 2, not 72. | Critical is right. |

**Finding 3.** The outputs point to one recording filed under two mice, not to swapped annotations:
- The median best correlation of 0.747 is close to the 0.781 of m438's day 1 and receptive session, which the record treats as the same recording extracted twice. Unrelated pairs of equal length give 0.558 and 0.539 (BC 7).
- Neither session is among the BC 5 outliers, so both sets of traces fit the shared annotations.

The statement should allow for both explanations. The two days are used as unreceptive days in fig5c, and m541 day 2 also in ed6e and ed7. The record does not mention this. In ed6e and ed7, m541's result also holds against day 1 alone.

**Versions.** Only finding 4 gives `versions`, and none of the four gives `fixed_in`.
- The outputs show the problem in 0.260624.0330.
- For 0.240814.1849, BC 3 prints only that a file with that path exists. It does not compare the file's contents.
- BC 3 also shows that 0.260531.0005 holds the same files as 0.260624.0330, so that version is affected too and should be listed.
