## A. Outcomes

The claims file has 16 claims; the notebook tests 8 and treats 8 as blocked. All eight tested claims come out as not_reproduced, and I agree with all eight blocks.

| Claim | My outcome | Reason |
|---|---|---|
| table1-deceased-older-more-severe | blocked (data_missing) | I checked the archive through its API. `participants.tsv` has only `participant_id` and `survival_status`, and the README says no other clinical information is shared. No part is testable. |
| table1-deceased-lower-moca | blocked (data_missing) | Same check: no MoCA. |
| table1-no-difference-duration-ledd-sex | blocked (data_missing) | Same check: no duration, LEDD or sex. |
| fig1e-single-channel-loocv | not_reproduced | Cell 19: median lowest channel is 75.0% (needs at least 83.9%), and 0 of 59 channels reach 100% (needs more than half). All readings of O3, O4 and O5 fail both parts. The median channel (79.5%) equals the shuffled-label value (79.5%, cell 20). |
| fig1f-truncation-top5 | not_reproduced | Cell 22: no channel passes 65.4% at every length in any of the 24 readings. Main-reading medians are 48–57%. |
| fig1f-fcz-truncation | not_reproduced | Cell 24: median full-length accuracy is 47.7% against 100%, and 0 of 24 readings are within tolerance. The maximum over draws is 72.7%. The re-searched tuple gives 81.8%, which also fails. |
| fig1f-p5-truncation | not_reproduced | Cell 26: median is 50.0% against 100%, and 0 of 24 readings pass. The maximum over draws is 77.3%. The re-searched tuple gives 79.5%. |
| fig2ab-p5-truncation-auc | not_reproduced | Cell 28: median full-length AUC is 0.47 against 1.00, and at most 0.61 in any reading. The re-searched tuple gives 0.78, still short of 0.90. The groups' median indices are about equal (0.50 and 0.51). |
| oos-five-channel-accuracy | not_reproduced | Cell 30: P2 gives a median of 52.7% (51.3% over 100 splits) against 83 ± 7. Only 55–56% of splits exceed 50%, so the 95% needed for partial is not met. P1 gives 49.0%. No other reading passes. |
| fig2cd-oos-five-channel-auc | not_reproduced | Cells 30, 31 and 33: P2 AUC is 0.57 (0.53 over 100 splits) and P1 is 0.49, against 0.80 ± 0.08. 60% of P2 splits are above 0.5, not 95%. |
| corr-top5-time-to-death | blocked (data_missing) | No time or date of death is deposited. EEG dates are present, but they are not enough. |
| corr-all-channels | blocked (data_missing) | Same. |
| corr-out-of-sample | blocked (data_missing) | Same. |
| corr-channels-loocv-accuracy | not_reproduced | Cell 35: 0 of 7 channels are within tolerance under searched tuples (78–84%), the wide grid (84–85%) or correlation tuples (45–59%). The 120 s searches also give 0 of 7 (`first_120_s.ipynb`, cell 4). |
| corr-adjusted-for-covariates | blocked (data_missing) | No time to death and no covariates. |
| corr-five-channel-set | blocked (data_missing) | No time to death. |

**Chance level:** the paper states none for its channel and tuple selection. The notebook's shuffled-label search gives a mean of 79.5% against 80.7% with true labels. The best-of-search accuracies therefore carry almost no label information here.

**Helper functions tested on synthetic data:**
- **Filter and LPC:** `reflections` with `lpc` matches scipy filtering plus an independent Burg implementation, apart from problem 4.
- **Search:** `search` finds the same best count and the same set of ties as brute-force leave-one-out, for both O4 readings. Its pruning bound is mathematically valid.
- **Scoring:** `fixed_loo` (T1, T2, T3), `score`, `auc` and `out_of_sample` match independent versions.
- **Grid size:** 480 bands × 45 order and dimension pairs gives the stated 21,600 tuples.
- **Leakage:** I found none. P2 searches only the 30 training patients.

## B. Problems

I found nothing that affects a conclusion.

1. **[does not affect a conclusion] Wide-grid margin, cell 20 and `spectral_reflections`.** Reading O3 (b) uses a Welch-spectrum shortcut, not the exact filter.
   - Its lowest channel is 81.8%, one patient short of the 83.9% bound. The shortcut's per-channel error has an SD of 3.5 points.
   - The "lowest channel" half of fig1e is therefore not firmly settled under O3 (b). If it passed, that reading would be partially_reproduced.
   - The shortcut shows no mean bias (−0.13 points), and the main reading fails clearly.
   - The shuffled-label control was run only on grid (a), so a wide-grid pass could not be told from chance.

2. **[does not affect a conclusion] PO3 and PO4, cells 8–9.** In 86 of 94 recordings, "PO3" and "PO4" are really I1 and I2.
   - The assumption is stated, supported by signal correlations, and reasonable.
   - PO4 is one of the five channels in fig1f-top5 and in the out-of-sample classifier, and no run without it is shown. The other four fig1f channels fail without it, and the out-of-sample result is about 30 points short.

3. **[does not affect a conclusion] O4 (b) looks like a duplicate, cells 22–28.** The "own mean" rows equal the "group mean" rows to every printed digit, and the notebook does not explain this.
   - I checked that it is not a bug. With a 0.1 Hz low cutoff the coefficients sum to a near constant, so subtracting their mean changes nothing. In simulation the indices differed by less than 3e-5.
   - For these fixed tuples, O4 (b) is not an independent robustness check.

4. **[does not affect a conclusion] Numerical conditioning, `_burg_reflections`.** At order 10 with bands of 0.1–5 Hz, rounding error (about 0.1) is as large as the between-subject spread. At 0.1–6 Hz it is about 0.005.
   - Standard double-precision Burg has nearly the same error, so this comes from the method, not the helper.
   - It touches a few searched tuples. The reported FC5 tuple (0.1, 6, order 3) is accurate to about 1e-14.

5. **[does not affect a conclusion] P1 under O4 (b), cell 31.** FC5 is dropped because its plane fills the space, so this is a four-channel classifier. The notebook labels it as such.

6. **[does not affect a conclusion] Ties (O7), cells 24 and 26.** The claims file asks for the spread over all tied tuples. `found_again` prints only the median number of ties and uses the first. For P2, the spread is shown for accuracy but not for AUC.

7. **[does not affect a conclusion] Filter reading.** "6th-order Butterworth" is run only as `butter(6, band)`, forwards and backwards. That follows the claims file and the 2020 code. A 6th-order band-pass, `butter(3, band)`, or one-way filtering is not tried.

8. **[does not affect a conclusion] Group confounds, cell 16.** Deceased patients have longer recordings (AUC 0.65) and earlier dates (AUC 0.78). This could only inflate separation, and none was found.

9. **[does not affect a conclusion] "Nobody left out" variant, cell 20.** Its lowest channel (88.6%) falls within the paper's tolerance and its median channel is 93.2%, but 0 channels reach 100%. It is correctly labelled as not the paper's method and must not count toward the outcome.

**Claims file against the paper:** I found no misreading. Tuples, Table A1 values, quotes, tolerances and the listed inconsistencies match the text and supplements. The 65.4% bound for "strong" and the 95%-of-splits rule are the file's own and are declared as such.

## C. What I could not check

- **The paper's actual patients.** The 22 living patients and the training 30 are not marked in the archive. The draws show the reported values are far from typical, but cannot exclude one particular selection. The highest full-length accuracies seen were 72.7% (FCz) and 77.3% (P5) over 5,000 draws each.
- **Wide-grid lowest channel.** Exact filtering of the best few hundred wide-grid bands, plus a wide-grid shuffled-label run, would settle problem 1.
- **Effect of I1 and I2.** A P1 and P2 run without PO4 would have shown it directly.
- **Clinical and time-to-death claims.** No notebook output could help; the data are not deposited.
- **The 2020 code and the lab's Datasets page.** They were not in my materials, so I took the claims file's description of them as given.
- **Supplementary Data 3 equations and the figures.** The equations are images and the figures were not supplied, so I did not verify them.
- **`docs/protocol.md` and `docs/archives/`.** Neither was in the directory. I followed the instructions in the task message and queried OpenNeuro through the helper's own API call.
- **Real-data numbers.** As instructed, I did not re-run the notebook or download recordings, so these rest on the saved outputs. From the headers and marker files I did confirm that all 94 recordings share one channel order (apart from the renamed sites) and hold no segment markers beyond the start.
