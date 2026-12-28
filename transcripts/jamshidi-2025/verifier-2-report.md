## 1. Outcomes and assumptions

I took the counts from the claims file and the attempt record: 16 claims, 8 `not_reproduced` and 8 `blocked`. I agree with all 16.

| Claim | Agree | Basis |
|---|---|---|
| table1-deceased-older-more-severe, table1-deceased-lower-moca, table1-no-difference-duration-ledd-sex | yes, blocked | Cell 14: `participants.tsv` holds only the ID and the survival label. |
| corr-top5-time-to-death, corr-all-channels, corr-out-of-sample, corr-adjusted-for-covariates, corr-five-channel-set | yes, blocked | Cell 14: no time to death and no covariates. |
| fig1e-single-channel-loocv | yes, not_reproduced | Cell 19: lowest channel 75.0%, 0 of 59 channels at 100%. The other readings also fail both parts (cell 20; `wide_grid.ipynb` cell 4; `first_120_s.ipynb` cell 4). |
| fig1f-truncation-top5 | yes, not_reproduced | Cell 23: 0 channels pass in all 24 readings and all five seeds. |
| fig1f-fcz-truncation | yes, not_reproduced | Cell 26: 47.7% at full length, 0 of 24 readings within tolerance. |
| fig1f-p5-truncation | yes, not_reproduced | Cell 29: 50.0% at full length, 0 of 24 readings within tolerance. |
| fig2ab-p5-truncation-auc | yes, not_reproduced | Cell 32: 0.47 at full length, at most 0.61 in any reading. |
| oos-five-channel-accuracy | yes, not_reproduced | Cell 35: P2 gives 52.7%, and 35–70% of splits exceed 50% where 95% is needed. |
| fig2cd-oos-five-channel-auc | yes, not_reproduced | Cells 35 and 39: P2 gives 0.57, and 45–70% of splits exceed 0.5. |
| corr-channels-loocv-accuracy | yes, not_reproduced | Cell 42: 0 of 7 channels within tolerance under every seed. The companion notebooks agree. |

**Assumption (`assumed: true` on three claims).** The assumption is that PO4 is the electrode at PO4's place in the file, which is I2 in 86 recordings.
- It is stated in all three records and is reasonable. Only 5 of the 22 deceased have an electrode named PO4 (cell 13), and the names fit the signals (cell 8).
- None of the three outcomes depends on it. The other four channels fail in cell 23. Without PO4, P2 gives 49.4% and 0.57, and P1 gives 48.7% and 0.48 (cell 35).
- The flag is rightly absent elsewhere. The other claims do not use PO3 or PO4, except fig1e, where they are 2 of 59 channels.

**Claims file.** I found no misreading of the paper.

## 2. Sentences against the outputs

The numbers in all eight "**Result:" cells of the main notebook, the three in the companion notebooks, and the README match the outputs. These sentences are not supported, or go further than the outputs:

1. **Cell 44 (Summary), not supported:** "none of the draws came near the paper's values." This is false for the out-of-sample claims.
   - Cell 39 prints an AUC of 0.80 or more in 5.0% of P2 splits under seeds +1000 and +4000. That is one split of 20 in each, and 0.1% of P1 splits.
   - Cell 35 prints 1.0% of the 100 P2 splits without PO4 at 83% or more. Cell 36 prints 0.1% for P1 with own means on the first 120 s.
   - The sentence should be limited to the full-length single-channel results. Cell 40 and the fig2cd notes should also report the splits that reach 0.80. The outcome does not change, because it is judged on the median and on the 95% rule.

2. **Attempt record, deviations of fig1e, oos-accuracy, fig2cd and corr-channels, imprecise:** "On 821 bands and 16 channels the two ways give the same lowest channel (77.3%), and a channel's best accuracy is on average 0.6 points higher with the shortcut."
   - In `wide_grid.ipynb` cell 7 the 0.62 comes from the 521 best bands only. On the other 300 bands the means are 80.25% and 80.18%.
   - The 521 bands were chosen by the shortcut, so part of the 0.6 may be selection.
   - The shortcut's lowest channel is printed for each subset, not for the 821 together.

3. **Cell 44, overstated:** "A filter of order 6 in all, or run forwards only, does not change the outcomes checked in `wide_grid.ipynb`."
   - For FCz and P5, `wide_grid.ipynb` cell 10 prints only the lowest of the four lengths (at most 59.1%). That rules out "reproduced", but not "partially reproduced", which depends on the full-length value.
   - The FCz and P5 deviations quote the same minimum. Printing the full-length medians would close this.
   - P2 was not run with the other filters. The fig2ab and corr-channels records do not mention the filter reading at all.

4. **Finding 6 and the last Summary bullet (cell 44), broader than shown:** "Channels with large artefacts are marked good" and "the files do not mark any." Cell 17 prints the status of four channels in one recording. It does not show sub-PD1861 or the rest of the dataset.

**My round-1 reasons.** They are stated faithfully, close to my own wording, with the relevant problems merged into the claims they touch. Three things are left out:
- For fig1e, my remarks that the shortcut showed no mean bias (−0.13 points) and that the main reading fails clearly.
- Problem 7 (filter reading). The fig1e response answers it, but the reason does not mention it.
- Problems 5 (four-channel P1) and 8 (group confounds). Both are covered elsewhere in the record.

None of these omissions misrepresents my position. The oos-accuracy response mentions an earlier value of 55.1%, which I cannot check. The current text matches the current outputs.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Wide-grid margin | **Mostly resolved.** The chance run on the wide grid also gives a lowest channel of 81.8% (means 85.06% against 85.38%). Exact filtering of 821 bands gives 77.3%. The exact lowest channel of the whole wide grid is still not computed, and the record says so. |
| 2. PO3 and PO4 | **Resolved.** Runs without PO4 were added. |
| 3. O4 (b) duplicates O4 (a) | **Resolved.** It is explained, the sums are printed, and the readings are said to amount to 12. |
| 4. Rounding | **Resolved.** There is a table (`wide_grid.ipynb` cell 13), a P2 search on bands ending at 10 Hz or above (49.8%), and a fixed processor type. |
| 5. Four-channel P1 | **Resolved.** It is stated in cell 37 and in the deviations. |
| 6. Ties | **Resolved.** The spread is shown for FCz, P5, the P5 AUC, and P2 accuracy and AUC. |
| 7. Filter reading | **Mostly resolved.** See section 2, item 3. |
| 8. Group confounds | **Resolved.** They are in the Summary and in finding 4. |
| 9. "Nobody left out" variant | **Resolved.** It is said not to count. |

**What remains that bears on a conclusion:** nothing that changes an outcome. Three limits stand:
- **Unnamed patients.** The paper's own 22 living and 30 training patients are unknown, so one particular selection cannot be excluded. Section 2, item 1 matters here, because a few random splits do reach the paper's out-of-sample AUC.
- **Wide grid.** If exact filtering put the lowest channel at 83.9% or more, that reading of fig1e would become partial. The chance run suggests such a pass would carry no label information.
- **FCz and P5 under other filters.** The full-length values are not printed.

I would correct section 2, item 1 before publication. Items 2 to 4 are wording or small additions.

## 4. Critical findings

No finding is rated `critical`, and I would not raise any to it. The electrode-layout finding (number 2) comes closest, but the files themselves name I1, I2 and Iz, so `major` is right.

Two findings name a cell that shows only part of what they state:
- **Finding 2** names cell 13, which shows the counts. The correlations (0.91 and 0.23) are in cell 8.
- **Finding 3** names cell 14, which shows that no selection is marked. The lengths of 121 to 343 s are in cell 16.
