## 1. Outcomes

SW = `single_words.ipynb`, ROI = `region_of_interest.ipynb`, CS = `continuous_speech.ipynb`; numbers in brackets are cell indices. The claims file and the attempt record both hold 30 claims: 16 reproduced, 6 partially reproduced, 6 not reproduced and 2 blocked. I agree with 29 outcomes and disagree with one.

**Main problem: the conclusions and the record's notes were not written from the outputs now in the notebooks.** Most quoted p, d and t values differ from the printed ones. Usually the difference is small, but several statements are false and one outcome no longer follows. I found no misreading of the paper in the claims file that changes a test.

| Claim | Stated | Agree? | Basis in the printed output |
|---|---|---|---|
| behavior-probe-accuracy-all | blocked | yes | 18 participants archived (SW [12]) |
| behavior-probe-accuracy-included | reproduced | yes | 69.1%, 82.9% (SW [8]) |
| methods-full-model-performance | partial | yes | r = 0.249; 3.71% and 6.78% (SW [25]) |
| methods-first-phoneme-not-separate | reproduced | yes | p ≥ 0.996 one-tailed (SW [28]) |
| fig3a-surprisal-improves-model | reproduced | yes | p ≤ 0.0008 everywhere (SW [31]) |
| **fig3a-surprisal-in-stg** | partial | **no: reproduced, assumed** | The main reading peaks in Heschl's gyrus, 0 mm away, so both (a) and (b) hold (SW [35]). They hold in 4 of 6 readings. They fail for power/l1 norm (precentral) and stress/squares (middle temporal). |
| fig3a-entropy-no-improvement | reproduced | yes | p = 0.176 to 0.181; no reading ≤ 0.05, closest 0.054 (SW [38]) |
| fig3-surprisal-greater-than-entropy | reproduced | yes | p = 0.0185 one-tailed, 0.037 two-tailed (SW [41]) |
| results-exclusions-do-not-matter | blocked | yes | Excluded participants absent |
| results-predictor-correlation-single-words | reproduced | yes | 0.389, 0.399 (SW [14]) |
| results-predictor-correlation-continuous | not reproduced | yes | 0.476, 0.474 (CS [7]) |
| fig3b-effect-size-surprisal-single | reproduced | yes, but rests on an unmarked assumption | See below |
| fig3b-effect-size-entropy-single | partial | yes | d = 0.54 to 0.69 (ROI [11]) |
| fig3-roi-hemispheres-single | reproduced | yes | Smallest p = 0.170 (ROI [14]) |
| fig3-roi-hemispheres-continuous | reproduced | yes | Smallest p = 0.086 (ROI [17]) |
| fig3b-ratio-single-words | not reproduced | yes, on the squared error only | See below |
| results-syllables-surprisal-greater | partial | yes | Multisyllabic p ≤ 0.0054; monosyllabic 0.095 to 0.309 (SW [47]) |
| fig3d-continuous-surprisal | reproduced | yes | p = 0.0002 (CS [16]) |
| fig3d-continuous-entropy | reproduced | yes | p = 0.0002 (CS [19]) |
| fig3-continuous-surprisal-entropy-equal | not reproduced | yes, now firmer | p = 0.028 linear, 0.049 power, both l1 norm (CS [22]) |
| fig3c-effect-sizes-continuous | reproduced | yes, but rests on an unmarked assumption | 2.02 and 1.83 (ROI [23]) |
| fig3bc-ratio-higher-continuous | not reproduced | yes | t(28) = 0.67, p = 0.51; smallest p 0.101 (ROI [26]) |
| fig4-effect-sizes-matched | partial | yes | 1.31 and 1.58 (ROI [29]) |
| fig4-ratio-higher-matched | reproduced | yes, but rests on an unmarked assumption | M = 1.11, p = 0.008 (ROI [32]) |
| fig5a-two-peaks | reproduced | yes | 90 and 360 ms (SW [52]) |
| fig5b-peaks-in-stg | not reproduced | yes | 0 or 1 of 4 in every version (SW [55]) |
| fig5c-current-directions | reproduced | yes | +0.0160/−0.0110 left, +0.0037/−0.0060 right (SW [58]) |
| fig5c-early-peak-not-significant-right | reproduced | yes | p = 0.077 (SW [61]) |
| fig5c-no-hemisphere-difference | not reproduced | yes | p = 0.025 (SW [64]) |
| fig5d-dipole-auditory-cortex | partial | yes | Heschl's gyrus right, supramarginal left (SW [67]) |

**Assumptions marked `assumed: true` (10 outcomes).** All are stated, and stress stripped, linear scale, l1-norm metric, normalized units and place of the maximum are reasonable choices. Two need rewording because the outputs changed:
- **fig3a-entropy-no-improvement:** no printed reading reverses it, so the stated reason for the assumption is gone.
- **fig3-continuous-surprisal-entropy-equal:** the scale alone no longer decides. Only power scale with squares (p = 0.0527) gives the other outcome.

**Assumptions that should be marked but are not.** Three outcomes depend on letting the squared error decide instead of the paper's l1 error, or on another open detail:
- **fig3b-effect-size-surprisal-single:**
  - The tolerance starts at 1.458. The deciding value prints as 1.46, and I get 1.4555 from the rounded values in ROI [6], so it is at or just below the edge. The outcome therefore rests on squares (1.51, 1.50).
  - All four l1-error values (1.36 to 1.43) and all four power-scale values (1.34 to 1.39) are below tolerance, which would be partially reproduced.
- **fig3c-effect-sizes-continuous:** the l1 error puts entropy above tolerance (1.96 to 2.13), and stress kept puts surprisal below it (1.82 to 1.89). Either would be partially reproduced.
- **fig4-ratio-higher-matched:**
  - The power scale gives means of 1.36 to 1.55, outside 1.01 ± 0.21, which would be partially reproduced.
  - On the l1 error, two of four readings are not significant.

fig3b-ratio-single-words is already marked, but for vowel stress only. It also rests on the squared error: the l1 error with the paper's own label and metric gives M = 0.12, SD = 1.24, which would be partially reproduced.

## 2. Sentences the numbers do not support

**These change what a reader concludes**

| Where | Statement | Printed |
|---|---|---|
| SW [36]; record note and response for fig3a-surprisal-in-stg | "The peak of the map (reading b) lies in the right precentral gyrus in the main reading, 34 mm from…"; "It lies in Heschl's gyrus only when vowel stress is kept." | Heschl's gyrus, 0 mm, in the main reading with both metrics (SW [35]) |
| SW [39]; record note, deviation and response | "One other reading does give an improvement… p = 0.017 at three sources" | p = 0.0541, no significant source (SW [38]) |
| CS [23]; record note, deviation | "The spectrogram scale decides this"; "p = 0.050 (just above the threshold)" (record: 0.0503) | 0.0493, below the threshold (CS [22]) |
| ROI [33]; record note for fig4-ratio | "The l1 error, stress kept and the power scale are all significant too"; record: "p of 0.005 to 0.027" | l1 error p = 0.013, 0.190, 0.037, 0.429; power scale up to 0.037 (ROI [32]) |
| ROI [9]; record note | "The l1 error at the coarser grid gives 1.41 to 1.51" | 1.36 to 1.43, all below tolerance (ROI [8]) |
| ROI [21]; record note, response | l1 error "means of 0.22 to 0.40, one of them within tolerance"; stress kept "0.24 and 0.63"; "from -0.69 to 1.82" | l1 means 0.12, 0.65, 0.01, 61.39, two within tolerance; stress kept 0.36 and 0.66; largest mean 61.39 (ROI [20]) |
| SW [42]; record note | "One reading… gives 0.09; all others are below 0.05" | Two exceed 0.05 two-tailed: power/l1 norm 0.0586 and power/squares 0.0844 (SW [41]) |
| Record notes for the four CS claims | "These numbers are from the first executed run… The second run was stopped during this notebook" | CS is complete, includes the new round-2 checks, and prints different numbers |

**Other false or unsupported statements**
- **SW [32]:** "positive in all 18 participants, with and without ICA". Without ICA it is 17 of 18 (SW [31]). The record says "and without ICA too".
- **ROI [33], SW [45], record:** "a ratio of 27.67". It is printed nowhere. The largest ratio at the squared-error subset is 10.98 (ROI [20]).
- **ROI [15], record:** smallest p "0.106". Printed 0.170.
- **ROI [27], record:** smallest p "0.096". Printed 0.1013. The development result of p = 0.03 to 0.06 is not in any output and cannot be checked.
- **SW [48]:** monosyllabic "p = 0.18 to 0.35". Printed 0.095 to 0.309. The record's l1 values (0.0015 and 0.275) print as 0.0008 and 0.128.
- **SW [53], record:** average midpoints "90 and 355 ms". Printed 110 and 355.
- **SW [45], record deviations:** differences between runs are "in the second decimal". For the same reading (power, STG, l1 norm) the mean ratio is 0.34 in SW [44] and 0.11 in ROI [20].
- **SW [22], record:** the noise correlation of 0.99 is described as a median over the region. The code takes that median over all sources, and only the lowest value over the region.
- **ROI [30]:** calls the longer interval "unexplained", while CS [13] concludes that the extra time follows the speech.
- **Record, fig5d:** region share "25% and 23%". Printed 24% and 22%.
- **Record, fig3-continuous:** ROI p "0.002 to 0.004 under every reading". CS [25] reaches 0.006.
- **README run times:**

| Notebook | README | Printed |
|---|---|---|
| ROI | 45 min | 57.9 |
| SW | 58 min | at least 71.7 |
| CS | 30 min | 40.1 |

**Smaller mismatches, same outcome**

| Quantity | Text | Printed |
|---|---|---|
| Entropy p, SW [39] | 0.21 | 0.176 |
| ROI entropy, SW [39] | d = 0.55, p = 0.032 | 0.53, 0.037 |
| Surprisal > entropy, SW [42] | 0.015 / 0.033 | 0.0185 / 0.037 |
| Largest t, surprisal (record) | 6.35 | 5.71 |
| Surprisal d, ROI [9] | 1.49 | 1.46 |
| Entropy d, ROI [12] | 0.56 to 0.70; stress kept 0.40, 0.38 | 0.54 to 0.69; 0.43, 0.40 |
| Single-word ratio | 0.29, SD 0.61 | 0.30, SD 0.65 |
| fig3bc t test | 0.77, p = 0.449 | 0.67, p = 0.507 |
| fig4 t test | 2.98, p = 0.006 | 2.86, p = 0.008 |
| fig4 without 04 to 06 | p = 0.004 | 0.0058 |
| Right early peak: main, l1, source units | 0.082, 0.071, 0.078 | 0.077, 0.085, 0.070 |
| Same, squared error at subset | 0.036 | 0.042 |
| Hemisphere difference: main, l1, source units, subset | 0.022, 0.016, 0.020, 0.053 | 0.025, 0.018, 0.026, 0.064 |

**Summaries and README table.** They match the record's outcomes. The fig3a-surprisal-in-stg row needs changing in SW [69] and in the README.

**Round-1 reasons.** All 30 are reproduced in my own words, apart from dropped emphasis marks. Some author responses repeat the stale numbers above.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Stress kept on the l1 error | Resolved in the analysis; text stale |
| 2. Ratio test for other readings | Resolved for the squared error. Power scale on the l1 error is reported only from development. |
| 3. Squared error instead of l1 | Partly resolved. The l1 solver now matches the reference (SW [17], [21]), and l1 fits exist for the ROI, syllables and TRFs. The maps still have none, which is stated. |
| 4. Scale conflict for the continuous comparison | Addressed, but the printed result has changed (section 2) |
| 5. Segments 6 and 7, listeners 04 to 06 | Resolved. Best shifts cluster at 0 and none is at 1.2 to 1.32 s in those segments (CS [12]). Listener 04 is noisier. fig4 holds without the three. |
| 6. TRF units | Resolved. fig5b is unchanged, and the dependence of fig5d is stated. |
| 7. Edge detector, C = 0 | Resolved for the single-word ROI (SW [44]) |
| 8. ICA selection | Resolved. Components are tabled and drawn. |
| 9. Empty-room noise | Resolved |
| 10. Depth weighting | Resolved, stated |
| 11. Identity of the 18 | Resolved, stated |

**What remains that bears on a conclusion**
1. Rewrite every conclusion, note, `measured` value and response from the printed outputs, and remove the statement that the second CS run was stopped.
2. Change fig3a-surprisal-in-stg to reproduced, resting on an assumption, or justify another rule for conflicting readings.
3. Mark the three outcomes in section 1 as assumed, and add the error to the ratio's assumption.
4. State that ratio results are unstable between runs. ICA is not exactly repeatable here, and small denominators dominate.
5. Whole-area maps on the l1 error remain untested. This matters most for fig3-continuous-surprisal-entropy-equal and the peak location.
6. Print the l1, power-scale ratio test or drop the claim about it.

## 4. Critical findings

No finding is rated `critical`: of the eight, two are `major`, two `minor`, and four about the paper have no severity. I see no evidence in the outputs that would justify `critical`. The version finding is supported by SW [5]: the 1.0.0 event table lacks the word, probe and response columns, 1.1.0 has them, and all 18 recordings differ. The columns were printed for sub-001 only. What was corrupted in the 1.0.0 MEG files was not examined, as the finding says, so whether that fault would be critical for 1.0.0 is unknown.
