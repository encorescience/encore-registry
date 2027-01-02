# Round 2 verification report

**Main finding.** The conclusion text does not describe the run saved in the notebook. The printed outputs match my round-1 numbers (75 edges, p = 0.044; CV of GCP in state 3, p = 0.015). Most signal-level conclusions, the record's notes and some responses quote another run (92 edges, p = 0.038). All 44 outcome labels survive on the printed outputs. Several stated reasons, two `assumed` marks and one `seed_sensitive` mark do not.

## 1. Outcomes and assumptions

The claims file and the attempt record both have 44 claims, in the same order. The record gives 16 reproduced, 2 partially reproduced, 11 not reproduced and 15 blocked. **I agree with all 44 outcomes.** The README and Summary tables agree with the record in outcome and assumption mark.

**Claims file.** I found no misreading. Every quote in it is in the paper's text, and the main Figures 2 to 8 still cannot be checked.

**Outcomes marked `assumed: true`**

| Claim | Stated and reasonable? |
|---|---|
| `figs1-nbs-lower-connectivity`, `fig2-static-edgeni-lower` | Yes. The plain mean gives p = 0.052 (cell 41). |
| `figs11-five-states` | Reversal is reasonable, but the stated reason is wrong here. "Without the reversal the main reading gives k = 3" fails for 11 criteria as ranks, which gives k = 5 (cell 86). Five of eight combinations pick 5. |
| `dynamic-no-other-group-difference` | Yes, but the readings and metrics named are wrong (section 2). |
| `dynamic-no-other-correlation-whole-group` | **Not supported.** No reading or seed has a hit in cell 108. The mark needs the other run to be shown. |
| `fig6-medicated-total-ev-lower` | Yes. Pearson with flags and deletion gives p = 0.045 (cell 98). |
| `dynamic-medicated-unmedicated-no-difference` | The assumption is right. **`seed_sensitive: true` is not supported**: all five seeds give a difference (cell 95). |
| `figs8-gcp-ana-unmedicated` | Yes. `windows_deleted` (2 of 6) also falls below half and is not named. |
| `figs9-gcp-ava-unmedicated` | Yes, but flags with deletion gives 2 of 6, not 3. |
| `figs2-pca-dimensionality` | Yes. |

- The uncentred explained variance is now stated as an assumption (cell 82), with its reason and the fact that it was chosen after seeing both totals. That is reasonable.
- `tables2-symptoms-not-different` depends on counting two people as zero. This is stated and well supported by the paper's own counts.

## 2. Text against printed outputs

Conclusions in cells 22, 25, 28 and 31 are correct. The sentences below are not supported.

**Errors that change what a reader concludes**

| Cell | Text | Printed |
|---|---|---|
| 87 | "at k = 3 in the four that do not" | One of those four picks 5 (cell 86). |
| 87 | "with ranks by 11.1 against 3.6 and 12.0 against 4.5" | Both are infinite at k = 5. |
| 87 | "one to three of eight", "the others pick 3 or 4" | One to six of eight; some pick 6. |
| 87 | "two to five of the eight pick 5" in the other readings | `plain_mean` has one. |
| 93 | "Coverage (p of 0.40 or more) and occurrence (0.45 or more)" | Smallest p are 0.247 and 0.197 (cell 92). |
| 93 | "ICLabel's flags (CV of GCP in one state, p = 0.031)" | That reading has none. `windows_deleted` has occurrence p = 0.040. |
| 93 | Flags with deletion: "occurrence of one state, p = 0.009, and two SDs near 0.05" | EV p = 0.040, **coverage p = 0.038**, occurrence p = 0.048. |
| 93 | Pearson total "p = 0.049 and 0.045 in those same two readings"; mean form "p = 0.026" under a seed | One reading only (0.042). No seed has a hit; the smallest for the mean form is 0.074. |
| 96 | "three values are lower": CV of strength, CV of clustering, SD of CPL | One value: CV of GCP in state 3, t = −2.79, p = 0.015 (cell 95). |
| 96 | "Three of the other four seeds give such differences and one gives none, so the result depends on the seed" | All four do. |
| 109 | "gives one: duration of one state with speed of processing in CTR, r = -0.51" | No hit. The largest \|r\| in CTR in that reading is 0.41 (cell 108). |
| 113 | "Four of the six", "GCP in three states", Pearson "leaves the count at four" | Five of six, GCP in four states, count five (cell 112). |
| 116 | "under the other seeds two, one, one and one" | One in each (cell 115). |
| 116 | "ICLabel's flags four, bad windows deleted four, both together three" | 3, 4 and 2. The variant `second_sessions` also has 3. |
| 122 | CV of GCP and hallucinations, "which one state meets"; CPL and BIZB, "which three meet" | 0 and 2 states (cell 121). The first belongs under "would fail in every state". |
| 79 | "only with the plain mean in the main reading of the other two details" | Also above 0.05 with flags, kept, plain mean (0.052, cell 78). |
| 123 | "as one of five seeds gives none" | False (cell 95). |
| 123 | "75 edges in an earlier run on another machine and has 92 in this one" | This notebook prints 75 (cell 41). |

**Numbers from the other run, same conclusion**

| Cell | Text | Printed |
|---|---|---|
| 8 | gradients "at most 1.8e-4"; "ten clean recordings" | 6.5e-4; 11 (cell 7) |
| 36 | F = 0.47, p = 0.49; 0.41 to 0.89 | 0.51, 0.476; 0.398 to 0.876 |
| 39 | F = 4.36, p = 0.039; 0.021 to 0.039 | 4.42, 0.037; 0.020 to 0.037 |
| 42 | 92 edges, 48 nodes, p = 0.038 and 0.041; 97% | 75, 44, 0.044 and 0.044; 96% |
| 42 | plain mean 0.051 and 0.056; "ten people", 6 edges | 0.052 and 0.063; 11 people, largest network 5 edges |
| 42 | 8 to 322 edges; 1054 at threshold 1.5 | 6 to 328; 1033 |
| 45 | p = 0.084; range to 0.104; datasets 0.029 and 0.96; variants 0.085 and 0.24 | 0.087; to 0.108; 0.027 and 0.91; 0.089 and 0.23 |
| 48 | p = 0.080; 0.067 to 0.101; 0.081 | 0.083; 0.067 to 0.106; 0.084 |
| 51 | 92 edges; 0.573 against 0.591; p = 0.0016 | 75; 0.575 against 0.593; 0.0015 |
| 54 | CTR 1.729; p = 0.090; 0.075 to 0.117; t = 1.67, −1.75, −1.75 | 1.728; 0.093; 0.077 to 0.124; 1.65, −1.73, −1.74 |
| 57 | smallest p 0.104, main 0.111; 55 edges, p = 0.053; 0.0503 with deletion | 0.107, 0.117; 48 edges, 0.057; 0.0588 |
| 61 | largest 0.30, "0.31 in any"; "Eight correlations" | 0.29, 0.30 in any reading (0.34 in `no_asr_message`); nine |
| 64 | largest 0.32 | 0.31 |
| 67 | p = 0.097 to 0.108 | 0.099 to 0.109 |
| 70 | r = −0.469, −0.468, +0.456 | −0.468, −0.467, +0.455 |
| 73 | r = −0.656, −0.655, +0.666; p ≤ 0.0008; seeds ≤ 0.0017 | −0.643, −0.642, +0.652; ≤ 0.0011; ≤ 0.0021 |
| 76 | r = −0.696, −0.696, +0.678; p ≤ 0.0005; seeds ≤ 0.0013 | −0.675, −0.674, +0.655; ≤ 0.0010; ≤ 0.0016 |
| 79 | 60 to 123 edges; "3 to 4%"; "Seven of the ten are controls" | 57 to 114; 5.5% and 3.7%; 8 of 11 |
| 87 | 1.34 against 1.23; 1.85 against 1.06 | 1.51 against 1.27; 2.01 against 1.17 |
| 90 | laterality −0.005, +0.029 | −0.007, +0.028 |
| 93 | smallest p 0.069; other EV forms 0.077 | 0.068; 0.141 |
| 99 | 0.7798 against 0.7842, p = 0.082; Pearson 0.039 | 0.7799 against 0.7843, 0.085; 0.045 |
| 103 | p = 0.070, smallest 0.059; Pearson r = −0.18, p = 0.28 | 0.072, smallest 0.056; −0.11, 0.50 |
| 106 | p = 0.083 | 0.085 |
| 109 | seeds to 0.48; EV forms to 0.48 | 0.46; 0.46 |
| 113 | total r = −0.63, p = 0.002; Pearson r = −0.65 | −0.613, 0.0029; −0.607 |
| 116 | total r = −0.68, p = 0.0005; GCP −0.34 to −0.52; Pearson r = −0.46 | −0.654, 0.0013; −0.41 to −0.51; −0.39 |
| 119 | 81.6%, 92.8%; 76.9%, 89.4%, 5.2 | 82.5%, 92.7%; 78.0%, 89.3%, 5.2 |
| 123 | 33 recordings | 34 (cell 7) |

**README.** "It takes about 56 minutes" is not supported; cell 124 prints 48. "Convergence of every ICA" was checked, but a few runs did not reach tolerance (cell 7).

**Attempt record**
- The notes repeat all the conclusion errors above. Other fields are stale too:
  - `measured`: `figs1` [92, 48] should be [75, 44]; `figs2` [81.6, 92.8, 4.32] should be [82.5, 92.7, 4.31].
  - The deviations say 33 recordings; cell 7 prints 34.
  - The Figure S1B finding gives 92, 408 and 1054 edges; cell 41 prints 75, 416 and 1033.
  - The first `methods_unavailable` finding lists correlations in the state metrics as changing between readings; cell 108 does not show this.
- `dynamic-medicated-unmedicated-no-difference`: "3, 5, 4, 0 and 7 of 76, so the seed +3000 would give the outcome reproduced" is false. Cell 95 gives 1, 1, 3, 1 and 1.
- Blocked-claim notes that cell 121 contradicts:

| Claim | Note | Printed |
|---|---|---|
| `figs5-gcp-cv-bns5-hallucinations` | "one state meets the criterion (r = -0.53, p = 0.023), so the outcome would depend on the numbering" | None does, in any reading |
| `fig7b-occurrence-bns5-social-cognition` | "No state meets it in any reading (the largest r in the main reading is 0.28)" | One does in `plain_mean`; the largest r is 0.34 |
| `figs6-graph-bizb-unmedicated` | CPL in "three states" | Two |
| `fig8b-temporal-bns4-attention` | largest r 0.38, p = 0.079 | 0.14, p = 0.884 |
| `fig6-medicated-cpl-cv-bns2-lower` | lower "in two states", and "in one" with deletion | Three, and two |

- Smaller stale values: `fig4` 0.66 (0.689), `fig5a` 0.17 (0.08), `fig6-medicated-cpl` 0.36 (0.449), `fig6-unmedicated` 0.063 (0.093), `unmedicated-lacks` p = 0.33 and 0.067 (0.314 and 0.096), `fig7a` r = −0.20 (−0.23).

**My round-1 reasons** are stated faithfully, close to my own words, with section B points correctly attached. The responses are less reliable: several "in the new run" statements are not what this notebook shows. These are the 92 edges, the finite ranks combinations, the seed with no difference, r = −0.51, four of six for ANA, and one state for hallucinations.

**Not shown by any output:** the 20-restart test, the same-residual test at k of 3, 5 and 7, and the four-recording comparison. The record or Summary presents the first and last as done outside the notebook. The residual test is described only as "in tests".

## 3. Round-1 points

**Resolved**
- B1: all forms of explained variance are tested.
- B2: the assumption is stated and Pearson's correlation is shown.
- B3: the nearest-state assignment is shown and discussed.
- B5: the near miss is stated.
- B6: the sign is fixed and the variant excluded as evidence.
- B7: a noise reference is added.
- B8: a variant without the zero windows is added.
- B9: the warning is explained and convergence is printed, though cell 8 misquotes both.
- B10: the restarts are stated as a deviation.
- B11: deletion now comes before the ICA where more than 10% is lost; the rest is a stated deviation.
- B13: the paper's threshold discrepancy is recorded.
- Section C: source simulation and combined static readings are added.

**Partly resolved**
- B4: the notes are added, but those for hallucinations, `fig7b` and `figs6` are wrong for this run.
- B12: the scan covers all readings, but the text says the ranks are finite and they are not.

**What remains that bears on a conclusion**
1. Text, notes, `measured` and responses must be matched to the saved outputs, or both runs reported with their ranges.
2. Remove or justify `seed_sensitive` on the medication comparison and `assumed` on `dynamic-no-other-correlation-whole-group`.
3. Correct the basis of `figs11-five-states`.
4. State that coverage differs in one reading (p = 0.038), because the claim's quote names coverage.

## 4. Critical findings

**No finding is rated `critical`**, so there are no `versions` or `fixed_in` fields to check for one.

The only `major` finding is number 1, the five repeated people. Cell 13 shows it: 67 of 67 scores are identical in each pair, with ages 1 to 23 days apart. Cell 7 shows that no two recordings are copies.

It is close to `critical`, because one person is filed as two participants and no file says so. I would keep `major`. The recordings are real and distinct, the shared id stem and identical rows reveal the repeat, and the paper's 138 implies its authors noticed.

The cells named for the five `minor` data findings (14 to 18) show what they state, and `minor` is right. The one exception is the remark about EEGLAB's flat-channel rule, which is not printed.

## 5. Plots

I opened all 36 images. None contradicts the printed numbers, but several contradict the text beside them:
- **Cell 95:** one ring, on the CV of GCP. Cell 96 describes three other values.
- **Cell 86:** stars mark infinite values at k = 5. Cell 87 gives finite ones. The plot also omits the "as is" combinations, where three of four pick 3.
- **Cell 41:** the main bar is 75 edges, not 92.

**Hard to read or incomplete**
- **Cell 24:** the IQ values stretch the axis, so the error bars and the small IQ difference cannot be seen.
- **Cell 83:** the grey noise curve is hidden under the orange one.
- **Cell 10:** only ds003944 is shown for the simulated sources.
- **Cell 98:** the axis runs from about 0.755 to 0.825. This is acceptable for a box plot, but the group difference is only 0.004.

**Missing plots**
- **Cell 89:** laterality, which is part of the `fig3-bns-topography` claim, is printed but not plotted.
- **Cell 121:** only the CV of CPL for all FEP against CTR is plotted. There is no plot for the medicated or unmedicated comparisons, nor for any blocked correlation claim (`fig5a`, `fig7a`, `fig7b`, `figs3`, both `figs5` claims, `figs6`, `figs10`, `fig8a`, both `fig8b`).

The `major` finding has a clear plot (cell 13).
