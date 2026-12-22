**Verifier report, round 2: Touryan, Felsen & Dan (2005) on CRCNS:pvc-2**

I did not re-run the notebook. Cell indices count from 0 in the current notebook. The claims file has 29 claims and the attempt record 29 outcomes, with matching ids: 13 reproduced, 3 partially reproduced, 1 not reproduced, 12 blocked.

## 1. Outcomes and assumptions

I agree with 28 of the 29 outcomes. "Stated" below means the assumption appears in the record.

| Claim | Recorded | Agree | Assumption and comment |
|---|---|---|---|
| fig2e-two-significant-eigenvectors | partially_reproduced | yes | The 40-rank window and pooling are stated. The window is reasonable but post hoc. The outcome holds for 30 to 50 ranks; 60 ranks gives 6/8, in tolerance (cell 20). `seed_sensitive` is right: one seed gives 0.650. |
| fig2e-one-or-more-than-two | partially_reproduced | yes | Same assumptions, stated. One of the two values is in tolerance. The criterion has no partial rule. |
| fig2c-oriented-on-off-subregions | reproduced | yes | The criterion says little: 98% of random trains pass. The added measures and the images carry the claim (cells 28, 29). |
| fig2d-linear-rf-no-structure | reproduced | yes | – |
| fig3a-gabor-profiles | reproduced | yes | Better supported than in round 1: none of 20 random samples passes (cell 36). |
| fig3a-quadrature-phase | reproduced | yes | The sign and window assumptions are stated and reasonable. The dependence on O2 is not stated (section 2, item 3). |
| fig3b-polarity-invariant-response, fig3b-exponent | reproduced | yes | Stated and reasonable. |
| fig4 claims (3) | blocked, data_missing | yes | `CRFDirection` is not measured tuning (cell 48). |
| fig5b, fig5c, fig5d | reproduced | yes | fig5c passes by a small margin (3.42 against 3.6). |
| fig6a-prediction-below-upper-bound | reproduced | yes | Also holds with selection from the training images alone (cell 61). |
| fig6b-eigenvectors-beat-linear-rf | reproduced | yes | Stated and reasonable. Also holds with training-only selection (cell 65). |
| fig7 claims (7) | blocked, data_missing | yes | – |
| fig8e-no-suppressive-eigenvectors | not_reproduced | yes | Stated and reasonable. Taking the interval over all ranks is the paper's literal wording, and it gives this outcome under all five seeds. |
| fig8bc, fig8d | blocked, methods_underspecified | yes | One count in the fig8bc notes is wrong (section 2, item 1). |
| methods-spatiotemporal-same-profile | reproduced | **no** | I would still give partially_reproduced. "Reproduced" is defensible by the letter: 0.913 at the claim's seed, and no partial rule. The new test weakens the claim: 0.828 to 0.843 under the other four seeds, and 3 of 24 eigenvectors lost (cell 86). The assumptions and my disagreement are recorded correctly. |
| figs1-normalization-needed | partially_reproduced | yes | The 100% cutoff is stated and reasonable. |
| figs2-second-criterion-reduces-false-positives | reproduced | yes | – |

I found no misreading of the paper in the claims file. Two gaps remain, both raised in round 1:
- It does not name the rank window of the second criterion as open.
- The fig8bc criterion does not ask for recovery, although its statement does.

## 2. Sentences the outputs do not support

**Wrong, should be corrected**
1. **Cell 74**: "At 2 spikes/s there are none in 8 settings, all with sigma at 1 or 3 times the mean suppressive drive, and some in the 16 others".
   - The table in cell 73 has **9** settings with none (3 at sigma 1, 6 at sigma 3) and **15** others.
   - The record's fig8bc notes repeat it: "At 2 spikes/s there are none in 8, all with sigma 1 or 3, and two in the other 16."
   - The 7 of 24 and the outcome are unaffected.
2. **Cell 80**: "In every normalized analysis more than two eigenvectors are significant (4 to 11)".
   - This holds only at the claim's seed. Cell 79 prints a normalized simulation with exactly two (seed step 1000, 2 spikes/s, 100%), and the next paragraph of cell 80 says so.
   - The record's "With normalization 4 to 11 eigenvectors are significant" needs the same limit.

**Incomplete in a way that bears on a conclusion**

3. **Cell 40 and the record's fig3a-quadrature-phase notes**: neither says that some readings with the unit scale (O2 `one`) leave the tolerance (cell 39).
   - With 40 ranks, all cells, summed profile and shared center, the mean is 83.6.
   - With all ranks and the summed profile it is 98.7 and 99.3, from two cells.
   - Cell 40 also omits the seed that gives 82.8 and 82.9 for the cuts. The record gives it as 82.8.

**Small**

4. **Cell 24**: "with the interval over all ranks and that reading of O2 neither is." The record says the same. For the cells with correlated repeats, 2/10 = 0.200 lies exactly on the limit 0.16 + 0.04. Cell 23 prints False only through floating-point rounding. "No reading has both" still holds.
5. **Cell 33**: "at least 0.95 of the cells do under every reading and seed", and the record's "at least 95% under every reading". 18/19 is 0.947.
6. **Cell 70**: "with either interval". For 030702.A.a03 the 40-rank reading falls back to all ranks, so the two are one computation, not two confirmations. The same cell explains this later.
7. **Cell 43**: "and under all five seeds". Cell 42 prints the seeds for equal-width bins only. The record has the same wording.
8. **Cell 83**: "no simulation gave exactly two". Cell 82 prints this only for the claim's seed, not for the four other seeds. The record has the same wording.
9. **Cell 21**: "Taking the 40 without the step to all ranks changes nothing under any seed." For the other seeds, cell 20 prints only the number of cells with two.
10. **README**: "that the spikes follow the images at the paper's delay". Cell 6 shows this for 31 of 40 cells, and 14 cells peak at delay 0.

The Summary (cell 88) and all other conclusion sentences, README lines and record notes agree with the outputs. I could not check the contents of `questions/touryan-2005.yaml`.

**My round-1 reasons in the record:** all 29 are stated fairly, close to my wording, with the matching points from my section B added. The disagreement is recorded as one. The cell numbers quoted there belong to the round-1 notebook (commit 30ba36c7) and no longer match the current one.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 rank window | Resolved as disclosure (cells 16, 20, 21). The dependence remains. |
| B2 weak fig2c measure | Resolved (cell 29). |
| B3 spatiotemporal match | Own significance test added and rotation discussed. The outcome disagreement remains. |
| B4 fig8bc recovery | Resolved in the notebook (cells 73, 74). The claims-file gap is said to be passed on as a question. |
| B5 "the two significant eigenvectors" | Resolved: strict count shown and stated. |
| B6 fallback to all ranks | Resolved for the main count (cell 20). |
| B7 weak r² threshold | Resolved (cell 36). |
| B8 pooling, five repeats | Resolved: stated and varied (cell 20). |
| B9 held-out images used in selection | Resolved (cells 61, 65). |
| B10 simple cells | Cannot be resolved from the deposit; disclosed. |
| B11 delay 0 | Resolved: 7/15, shown as a variant. |
| B12 eigenvectors not drawn | Resolved: 41 of 41 drawn. |
| C: is the suppressive eigenvector real? | Examined (cell 69), not settled; stated as such. |
| C: orientation in the logs | Resolved (cell 48). |
| C: the paper's sample; Figures S1 and S2 | Still open; disclosed. |

**What remains that bears on a conclusion**
- The Figure 2E counts, and the sample of most later claims, rest on a rank window chosen after seeing the data.
- methods-spatiotemporal-same-profile is met at one seed of five.
- fig8e rests on one 87 spikes/s cell whose lowest eigenvector does not come back between halves of the images.
- The O2 dependence of fig3a-quadrature-phase should be stated.
- The 8/16 count for fig8bc should be corrected to 9/15. No outcome changes.

**New, minor:** `spatiotemporal_test` is called with the seed index (0 to 4), while the table in cell 86 labels the rows 1000 to 4000. The seeds are still distinct, so the conclusion stands.

## 4. Critical findings

No finding is rated `critical`. Of the ten, three are `major`, three `minor`, and four are questions on methods without a rating. None gives `versions` or `fixed_in`.

I would not raise any to `critical`:
- **Finding 5 (names disagree, cell 13):** `minor` is right, as the mismatch is visible in the file names and logs.
- **Possible shared neurons (cells 14, 15), not in the findings:** runs of 040909.A.c06 and c07 correlate at up to 0.193, against 0.245 between repeats of c06 itself. 030704.A.g01 and g02 reach 0.107. One unit deposited as two would be `critical`, but the outputs do not show it, and similar tuning at neighboring sites could explain it. I suggest adding it as an unrated question to the data's authors.
