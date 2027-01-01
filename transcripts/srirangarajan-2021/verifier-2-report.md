## 1. Outcomes

The claims file has 28 claims. The attempt record gives 20 reproduced, 4 partially reproduced, 3 not reproduced and 1 blocked. I agree with all 28, with conditions on `fig5-acme` and `figs5-downsampled-mediation`.

| Claim | Stated outcome | Agree | Assumption, or what decides it |
|---|---|---|---|
| fig1-nacc, fig1-mpfc, fig2-publication-bias, meta-brand-field-strength, meta-age-trend, meta-covariates, table3-ancova-band, meta-mb-factor | reproduced | yes | None assumed (cells 91 to 112). |
| meta-peak-location | blocked (other) | yes | The coordinates are not deposited. The reason for `other` over `data_missing` is stated. |
| fig3a-nacc-effect-size | not reproduced | yes | p = 0.195. It fails at every reading, seed and variant (cell 29). |
| fig3a-mpfc-effect-size | partially | yes, weakly | All three d values are negative (cell 33). |
| fig3a-control-vois | partially | yes | V1 has p = 0.0006, and 7 of 9 d values exceed 1.5 (cell 36). |
| order-effects | reproduced (assumed, seed sensitive) | yes | O5 b is stated and allowed. The effect is borderline: O5 a has p = 0.053, and one seed gives partially. |
| fig3b-single-band-responses | reproduced (assumed) | yes | O3 c is stated and allowed. The contrast as worded has p = 0.77. |
| tables2-nacc-activity | not reproduced (seed sensitive) | yes | 3 of 6 values are within tolerance (cell 45). |
| figs1-high-frequency-peak | partially (assumed) | yes | The criterion's rule is stated. |
| figs3-filtering-no-effect | reproduced | yes | It holds on the contrast and on d in the paper's model (cell 51). |
| figs3-scan-effect-persists | reproduced (assumed) | yes | Per-run d is reasonable: the Figure S3 legend says "effect size". It was chosen after the contrast failed (p = 0.151). |
| fig4-mean-and-sd-lower, fig4-tsnr-subcortical, figs4-downsampled-tsnr, fig4-residual-sd-larger | reproduced (assumed) | yes | The p < 0.01 rule is stated, as is O7 a for the first two. Both are reasonable. |
| fig4-nacc-coefficient-not-lower | reproduced | yes | Weak evidence, and the record says so. |
| fig5-mediation-paths, fig5-direct-effect | reproduced | yes | O2 a is settled by the authors' table (cell 20). |
| fig5-acme | not reproduced (assumed, seed sensitive) | yes, conditionally | See R1. O7 a is reasonable. The use of O4 a is not listed as a choice. |
| figs5-downsampled-mediation | reproduced (assumed) | yes, conditionally | See R2. The detrending assumption is stated, but evidence against it is not. |
| link-osf-subjects | partially | yes | 11 of 12 subjects match in full (cell 17). |

**Claims file, possible misreadings**
- **Figure S3 claims:** the file makes the contrast the first reading, but the legend speaks of "effect size estimates". Per-run d is the better first reading. Neither outcome changes.
- **fig3a-mpfc-effect-size:** the test is set on +$5 minus +$0, while the printed d values come from hits minus misses (cell 20). The author has raised this as a question.

## 2. Statements the outputs do not support

The numbers in the "Result" conclusions match the outputs. The problems are in wording, omissions and a few unsupported statements.

1. **Summary, cell 115:** "The effect size within a run falls with multi-band factor, and TSNR accounts for that fall." This is too strong beside `fig5-acme` not reproduced (p = 0.057, cell 82). Cell 84 itself says 12 subjects "do not establish that path".
2. **Summary, cell 115:** "With downsampled TSNR it is significant." This is true only with detrending. Without it, p = 0.17 (cell 86).
3. **Summary, cell 115, and README:** "Per-run NAcc d correlates 0.84 with the authors' values, V1 0.95, MPFC 0.71." The MPFC figure is for the anticipation contrast (`ant_d1`, cell 23). The MPFC claims concern outcome, and no agreement is printed for that.
4. **Cell 9, README and record deviations:** sub-10 was "badly misplaced" and the others "2 to 3 mm off along z", and an intermediate form was "unstable between seeds". No output shows either, and cell 9 says those forms "are not run here".
5. **Cell 9, omission:** it faults the own-affine variant for stretching two runs by 9 and 17%. Cell 8 prints a T1-to-MB1 scale of 1.097 for sub-05 at the deciding seed, and up to 1.204 over seeds. The text does not mention this.
6. **README:** "Two outcomes changed with it, both to not reproduced". This is true but incomplete. `figs3-scan-effect-persists` stayed reproduced only because the deciding reading changed. The record says so; the README and cell 55 do not.
7. **Record, finding 9:** the OSF file ends "at the largest number of rows a spreadsheet can hold", with trials missing "for some VOIs". Cell 17 prints only that sub12 at MB8 has 69 trials.
8. **Record, finding 11:** "The mediation is significant here only with detrended downsampled TSNR". The main mediator also reaches p = 0.022 with O4 b, and p < 0.05 at three of five simulation seeds (cell 82).
9. **Record, finding 8:** the notebook's own hits-minus-misses calculation gives 0.95 at MB8, not 0.88 (cell 20). Cell 21 explains the gap; the finding does not.

**My round-1 reasons:** every sentence in the record appears word for word in my report. The `agrees: true` entries for the two changed claims refer to the round-1 outcomes, and the record explains this.

## 3. Round-1 points

**Resolved**
- **B1:** no longer applies, as the test now fails.
- **B2, B3:** the MPFC contrasts are computed and disclosed.
- **B4:** the full grid is shown and the outcome changed.
- **B5:** the listed scan order now gives the same outcome.
- **B6:** the own-affine variant covers every imaging criterion.
- **B7 to B10:** all done.
- **Part C:** the registration check, the ACME grid, the mediation check on the authors' table (-0.046, share 89 to 91%) and slice times as listed at all protocols were all added.

**Partly resolved**
- **B11:** time courses and a variant without regridding were added. Mask, smoothing and filter are still not separated. NAcc +$5 at MB8 remains 0.189 against 0.118.

**Not resolvable here**
- The images of Figures 1 to 5 were not supplied.

**What remains that bears on a conclusion**

- **R1, fig5-acme.** The claims file counts a present finding as reproduced when one combination of readings holds. The notebook applies that rule to order-effects, fig3b and figs3-scan, but judges this claim on first readings only (`judge` in `midstats.py`).
  - At the deciding alignment seed, 8 of 16 O2 a combinations give "partially", all of them with O4 b (cell 83).
  - The outcome therefore needs O4 a. That is justified, because numeric order reproduces the paper's t values on the authors' table (cell 20). It should be listed as a deviation.
  - At the other four alignment seeds, some O4 a combinations also reach p < 0.05, and one at seed 4 meets the full criterion. "Alignment seeds: … all not reproduced" (cell 84) holds for the first reading only.
- **R2, figs5-downsampled-mediation.** Most values printed in Figure S5 are closer to the result without detrending, which fails (cell 86). The outcome stands under the one-reading rule, but the record should say this.

| | Paper | No detrending | Detrended |
|---|---|---|---|
| Mediated effect | -0.04 | -0.039 | -0.075 |
| Direct effect, t | -0.62 | -0.62 | 0.44 |
| Multi-band on TSNR, t | -8.73 | -8.97 | -9.95 |
| TSNR on d, t | 4.01 | 3.48 | 4.47 |

- **R3, alignment.** The change that moved two outcomes was made after results were seen. The present alignment is supported: no T1 would gain from a shift of more than 1 mm (cell 8), and the figure looks right. Printing the same check for the round-1 alignment would show the fault that justified the change.
- **R4, figs3-scan-effect-persists.** Cell 55 should say that the reading was changed after the contrast failed.

## 4. Critical findings

Only finding 1 is rated `critical`.

**Finding 1, scan order of sub-09 and sub-10 (`finding-scan-order`, cell 12)**
- **Shown in the named cell:** sub-09 is listed 148 against 814 in the authors' table, and sub-10 is listed 814 against 148. Dataset sub-08, sub-09 and sub-10 map to the authors' sub10, sub08 and sub09.
- **Shown elsewhere:** the exact response-time matches are in cell 17, and the AIns p values (0.027 and 0.033) in cell 39. That no outcome changes is in cell 27.
- **Versions:** cell 4 lists only CHANGES, README and dataset_description.json as differing between 1.0.0 and 1.0.1. So `participants.tsv`, and the error, are the same in both. No `fixed_in` is given.
- **Limit:** that the listed order is the wrong one rests on the authors' table being right. The listed values follow the authors' numbering exactly, which supports this strongly. The point about gender and age is properly hedged.
- **Rating:** `critical` is right. The values are filed under the wrong subjects, nothing in the dataset shows it, and order estimates change (NAcc t from 0.74 to -0.08, cell 39).

**Other ratings I would change**
- **Finding 2 (SliceTiming, rated major):** I would rate it `critical`. Cell 13 supports it in all 33 runs, the times are wrong by up to 0.98 s, and a user applying them as given would not notice. The MB1 evidence is thin (differences of 0.004 to 0.055).
- **Finding 3 (sub-10 labels, rated major):** I would rate it `minor`. The fault is evident from the values and easily restored (cell 11).
