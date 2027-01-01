**Verifier report, round 2: McGuire et al. (2014), ds003772**

I did not re-run the notebook or open any data. Cell numbers are those of the notebook supplied for this round.

**Main finding.** The conclusions, the attempt record and the README were written from a different run than the notebook supplied.
- For `fig6b-residual-in-common-rois`, the text says reproduced and the notebook prints `partially_reproduced`.
- Many smaller numbers also differ. Where I compared them, the printed values match my round-1 figures (for example cerebellum p = 0.084, and fig6c z = 0.42).

## 1. Outcomes

The attempt record holds 42 claims: 25 reproduced, 10 partially reproduced, 4 not reproduced and 3 blocked. I agree with 41.

**Disagree: `fig6b-residual-in-common-rois`.** It should be partially reproduced.
- Cell 129 gives left parietal p = 0.0078 (t-test) and 0.0140 (signed-rank), against a threshold of 0.0071. No region survives in any sphere reading.
- Six of seven medians are positive, which the criterion calls partial. The cell's verdict line says so.
- Cell 132 finds the full criterion met in 0 of 7 sphere positions.
- The correct tally is 24 reproduced, 11 partially reproduced, 4 not reproduced and 3 blocked. Cell 149 prints 24, 11 and 4 for the tested claims.

**Agree, with the caveat already stated in the record:**

| Claim | Outcome | Basis |
|---|---|---|
| fig2c-reward-learning | reproduced | Rests on dropping updates that end in an invalid placement (cells 13, 25). |
| fig3-cpp-bold | reproduced | Needs GAM or double gamma (cell 67). |
| fig4b-ru-selective-positive | reproduced | Fails in 11 of 12 double-gamma readings (cell 82). |
| figs5-ppi-matched | reproduced | p = 0.0093; p = 0.071 with double gamma (cell 108). |
| figs5b-ppi-by-region | reproduced | By the count only; fourth region p = 0.0498 (cell 114). |
| fig5c-individual-differences-reward | reproduced | Holds with BLOCK only in the 6 mm spheres (cell 123). |
| fig6a-residual-update-dmfc | partially reproduced | Needs the sign-of-error residual and the same trial rule (cell 103). |
| fig6a-residual-clusters-not-model-factors | not reproduced | Uncorrected CPP p = 0.023 in the one real cluster (cell 126). |

I agree with the other 33 outcomes without further comment.

**Assumptions.** All 20 outcomes marked `assumed: true` state an assumption, and each is reasonable.
- The inferior DMFC mask (in front of y = 18, below z = 51) was set after round 1. It follows the paper's wording and does not change the outcome.
- For `figs4-common-rois-beyond-error-size`, the choice of prediction error, modulators and test is raised only as a question, or not at all, not as a deviation. All 24 readings in the 6 mm spheres agree, so nothing depends on it.

**Claims file.** I found no misreading of the paper.

## 2. Statements the printed outputs do not support

The attempt record's notes repeat the conclusion text, so each item applies to both.

**These change a conclusion**
- **Cell 130:** "**Result: Reproduced.**" Cell 129 prints `partially_reproduced`.
- **Cell 130:** "only left parietal survives correction (p = 0.0070 against 0.0071, corrected 0.049". Printed p is 0.0078, or about 0.054 corrected.
- **Cell 130:** "gives p = 0.0065 to 0.0078 for left parietal, and 5 of 7 positions meet the criterion". Cell 132 prints 0.0072 to 0.0087, and 0 of 7.
- **Cell 148:** "25 reproduced, 10 partially reproduced", and the fig6b table row "Reproduced".
- **Cell 148:** "holds at p = 0.0070 against 0.0071, by one of two tests. A shift of a tenth of a voxel can undo it." It does not hold at any position.
- **README:** the fig6b row, "Reproduced".
- **Attempt record, fig6b:** the outcome, and the response "The outcome is the one the criterion gives on the run of record". It is not, for this notebook.

**Wrong counts, outcome unchanged**
- **Cell 141:** "With LSS the other two HRFs give four significant regions each, and with LSA two and three." Cell 140 gives five (GAM) and four (double gamma) with LSS, and two and four with LSA.

**Overstated**
- **Cell 148:** "The three-way overlap in DMFC, insula, lateral PFC and PCC is present without cluster correction". In cell 94 the best minimum t is 3.09 in lateral PFC and 3.13 in PCC. Both are below the cluster-defining threshold of about 3.37. The wording holds only for DMFC and the insulae.
- **Cell 101:** "the two claims named here rest on different HRFs". This is true only of the adopted readings. The same cell correctly says GAM gives both claims their stated outcome.

**Small numerical mismatches, no outcome affected**

| Text cell | Text | Printed |
|---|---|---|
| 74 | 21 to 38 voxels, p = 0.10 to 0.24 | 21 to 37, 0.11 to 0.24 (cell 94) |
| 86 | t = -4.07 | -4.06 (cell 85) |
| 95 | smallest t 3.10 to 4.69 | 3.09 to 4.68 (cell 94) |
| 104 | p = 0.033; t = 3.80; seeds 0.027 to 0.033 | 0.032; 3.81; 0.028 to 0.033 (cell 103) |
| 109 | IQR from 0.008; p = 0.0099 | 0.007; 0.0093 (cell 108) |
| 109 | CPP by aPFC p = 0.22 and 0.031 | 0.21 and 0.029 (cell 108) |
| 109 | GAM p = 0.0093; double gamma 0.074 | 0.0083; 0.071 (cell 108) |
| 112 | cerebellum p = 0.077; double gamma 0.098 | 0.084 (cell 111); 0.102 (cell 108) |
| 115 | left parietal 0.23; PCC 0.15 | 0.224; 0.144 (cell 114) |
| 118 | r2 = 0.266; up to 0.352; 9 mm 0.201 to 0.308 | 0.265; 0.351; 0.200 to 0.307 (cell 117) |
| 124 | F = 1.90; smallest p 0.077; double gamma 0.017 | 1.91; 0.076; 0.016 (cell 123) |
| 130 | signed-rank 0.013; 9 mm t-test 0.0092; double gamma 0.0029 | 0.0140; 0.0097; 0.0036 (cell 129) |
| 135 | z = 0.41, p = 0.014; whole-label p = 0.043 | 0.42, 0.0125; 0.036 (cell 134) |
| 138 | inferior p = 0.26; other HRFs 0.065 to 0.36 | 0.29 (cell 137); 0.068 to 0.37 (cell 134) |
| 144 | left parietal 0.0018; overlap right parietal 0.0498 | 0.0021; 0.0475 (cell 143) |

The `measured` values for fig5b-individual-differences-normative (0.266) and fig6c-dmfc-bold-model-fit (0.41) carry the same mismatch. So do the responses that quote these numbers, such as fig6c p = 0.014 and 0.26.

**Not shown by any output**
- Cell 131 says the preprocessing gives the same numbers on one machine and that processors of different types round differently.
- The fig6b response says repeated runs are identical for four participants.
- The README gives a run time of "25 to 50 minutes". Only 25.5 minutes is printed.

I found no other unsupported sentence in the conclusions, Summary, README or notes.

**My round-1 reasons.**
- All 42 table reasons are carried over in my words.
- The added "(Problem N)" texts are shortened but fair. Problem 7 omits which HRF fails which claim, and Problem 3 omits the counts. Both facts are in the notes.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1, spheres replace the common regions | Resolved. Results are worded as applying to the spheres, and 9 mm spheres are added. |
| B2, figs5b on a knife edge | Resolved by disclosure. |
| B3, fig5c fallback | Resolved. Counts by HRF are printed (cell 123). |
| B4, second region is not a cluster | Resolved in the code and the text (cells 126, 127). |
| B5, unstable inferior DMFC | Largely resolved. Peaks now fall at 7 places, 26 of 32 at two of them. It may still not be the paper's region, and the text says so. |
| B6, trial-dropping rule | Resolved. Three rules are compared (cells 13, 103). |
| B7, no single HRF | Resolved (cell 100), apart from the wording in cell 101. |
| B8, added PPI readings | Resolved. |
| B9, custom preprocessing | Partly resolved. Registration measures are printed (cell 56), but there is no comparison with FSL or AFNI. |
| B10 and B11 | No action was needed. |

**What remains that bears on a conclusion**
1. Set fig6b to partially reproduced in the attempt record, cell 130, the Summary and the README. Alternatively, supply the notebook from the run that gave p = 0.0070. The text and the executed notebook must come from the same run.
2. Regenerate every quoted number from that one run, including the region counts in cell 141.
3. If two runs straddle the fig6b threshold, report both. The printed outcome of the supplied run should decide.
4. Correct the Summary sentence on the uncorrected three-way overlap.
5. Differences from FSL and AFNI remain a possible cause of the missing weak clusters in fig3, fig5a and fig6a.

## 4. Critical findings

No finding is rated `critical`. The record lists 13: two `major`, four `minor` and seven questions on methods with no severity. I saw nothing in the outputs that calls for a `critical` rating:
- Every noise label agrees with its data, and no outcome or prediction sequence is repeated between runs (cell 4).
- The events and images share a clock in 32 of 32 participants (cell 58).

The `major` and `minor` ratings are reasonable. Each finding's named cell shows its main point, with two gaps:
- **Finding 3:** cell 7 shows the outcome spread for the two participants only. The statement about every run is in cell 4.
- **Finding 6:** cell 6 shows the undescribed columns. That the onset is the bag drop is supported by cells 4 and 58, which the finding does not name.
