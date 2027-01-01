# Verifier report, round 2: Kim et al. 2022

I recomputed some tests from the rounded per-dish tables in cell 11, and those results are marked "my check". I did not download the data or re-run the notebook.

## 1. Outcomes and assumptions

The claims file and the attempt record both list 25 claims, in the same order. The record gives 6 reproduced, 4 partially reproduced, 14 not reproduced and 1 blocked. I agree with all 25 under the criteria as written. The README and Summary tables match the record.

| Claim | Agree | Comment |
|---|---|---|
| fig2a-uptake-rises-with-field | yes | 4 of 5 amplitudes, unpaired and paired (cell 13). |
| fig2a-vertical-scales | yes | 265 against 250, and over 250 under every reading (cell 16). |
| fig2b-exponential-same-slope | yes, close call | A tie at 50% (RSS 3333 against 3332) decides it (cell 19). Assumption stated and reasonable. |
| fig2c-max-inhibition-50-75 | yes | Percent and test both fail (cell 22). |
| fig2c-inhibition-flat-above-8-7 | yes, close call | p = 0.041 for 100% (cell 25). Assumption stated and reasonable. |
| fig2c-weaker-at-6-7 | yes, weak | Holds only by the pooled reading. At dish level 50% gives p = 0.045 against 0.01 (cell 28). Stated. |
| fig3-uptake-linear-in-pulse-number | yes | All readings fail (cell 31). |
| fig3d-cancellation-independent-of-number | yes | Rests on one 10-pulse bipolar dish (cell 34). Stated. |
| fig4ac-ns-bipolar-20-25pct | yes | 29.6 to 32.7% (cell 37). |
| fig4d-1200ns-tenfold | yes, close call | 11.10% against a limit of 11% (cell 40). Assumption stated and reasonable. |
| fig4eg-us-bipolar-30-50pct | yes | p < 0.01 fails for all three durations (cell 43). See 3a on the percentages. |
| fig4h-us-stronger-at-low-field | yes | Assumption stated, but its weakness is not. See 3a and 3b. |
| fig5-ns-symmetric-along-aa | yes | Should be `assumed: true`. The only p < 0.05 comes from 600 ns dishes borrowed from other datasets, and it depends on keeping a damaged dish. |
| fig5-us-anode-stronger | yes | See 3d on the bipolar result. |
| fig6ad-unipolar-833khz-enhanced | yes | Assumptions and session confound stated (cell 55). |
| fig6be-bipolar-khz-less-than-1hz | yes | The grade is the attempt's own, and this is stated. It should be `assumed: true`, since it rests on borrowed 1 Hz dishes. |
| fig6cf-833khz-thirtyfold | yes | 4.8%, and level with 100 kHz (cell 61). Assumption stated and reasonable. |
| fig6cf-cancellation-stronger-at-high-field | yes | Holds for 833 kHz alone (cell 64). Stated. |
| fig7-unipolar-pole-polarization | yes | Polarity assumed and stated (cell 70). |
| fig7-charging-time-constant | yes | Pole assumption stated, now with a reason that does not use the response (cell 67). |
| fig7-later-pulses-same-tau-difference | yes | Partial under the criterion's form (cell 76). |
| fig7-bipolar-overshoot | yes | Cell 79. |
| fig7-bipolar-alternation | yes | Cell 82. |
| fig7-summation-without-buildup | yes | Cell 85. |
| fig1e-heating | yes, blocked | No file holds the photographs (cell 94). |

The background rule is the mean of both footprints for nanosecond pulses and the lower one for microsecond pulses. It is stated, and the notebook says it was adopted after review with both results known. It is reasonable for nanosecond dishes (median footprint ratio 1.05, cell 11). For microsecond dishes it is the better of the two rules, but it has the problem described in 3a.

**Claims file, reported and not corrected.** The charging claim reads 425 points as close to 18 × 24 = 432, but 425 is exactly 17 × 25. The notebook now runs 25 points, and the outcome does not change (183 and 455 ns, cell 73). I found no new misreading.

## 2. Sentences checked against the outputs

The numbers in the "Result" conclusions match the printed outputs. The record's notes repeat those conclusions, with small additions that are also correct. These sentences are not supported, or need a qualifier:

1. **Cell 101 (Summary):** "The strobe imaging gives the paper's kinetics closely. Only the discharge constant of the first pulse is just out of tolerance".
   - The later-pulse ratios of 3.78 to 4.42 are also out of tolerance (cell 76).
   - The fit correlations are 0.71 and 0.62 against 0.93 and 0.85 (cell 73).
2. **Cell 101:** "1200 ns pulses cancel more than shorter ones". This holds at moderate field only. At 15.4 kV/cm the ratio is 28.3% for 1200 ns (cell 40) and 22.5% for 300 ns (cell 37).
3. **Cell 101:** "The amount of cancellation is smaller here". This is not general. With exponential fits, 50 and 500 us give 18.1 and 19.0% (cell 43), which is more cancellation than the paper's 30 to 50%.
4. **Cell 101:** "`fig5-ns-symmetric-along-aa` fails on one damaged dish", and **cell 50 and the record:** "It also rests on `Fig3-Uni5-03`".
   - The other two dishes lean the same way at 1.2 mm: 583 against 1046, and 842 against 1061 (cell 49).
   - Without the damaged dish the ratio is 0.68 against 0.63, and p = 0.12 with n = 2 (my check). Significance is lost mainly because a dish is lost.
5. **Cell 101:** "`fig6cf-833khz-thirtyfold` would be partially reproduced". The criterion has no partial grade. The code comment in cell 61 says so, but the Summary does not.
6. **Cell 56 and the record:** the fold "rises to 6.55 at low field, where the other rates give little uptake". This is true of 1 and 10 kHz... only at 1 Hz and 10 kHz, to be exact. Against 100 kHz the fold is in range at all 11 ROI (1.94 to 3.22, cell 55), so all ten misses are against 1 Hz and 10 kHz.
7. **Cell 44 and the record:** "The polynomial fit for 100 us crosses zero within the range, so its mean ratio has no meaning." The same is true of the polynomial for 500 us (range −977 to 28492) and of the adopted reading (c) for 100 us (−49286 to 12636), both in cell 43.
8. **Cell 80 and the record:** "All four fields ... agree". Cell 79 prints only the second-phase minimum by field, not the other two parts of the criterion.
9. **README:** "each file's description against its name". Cell 96 prints this for five files only.
10. **Findings 5, 7 and 11:** some statements are not shown by the cells they name.
    - The 500 kHz entry in the dataset description (cell 94) and the 144 tiles in every file (cell 98) are fixed text in the print statements.
    - Missing pixel size and voltage are tested on one file (cell 100).

**Round-1 reasons.** All 25 are quoted in my own words and match my report. My qualifiers "(fragile)", "(weak)" and "(borderline)" were dropped from the outcomes of fig2b, fig2c-flat, fig2c-weaker and fig4d. The reasons still carry the content for each.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1, footprint choice | Resolved for nanosecond pulses. Three outcomes changed, and the readings that reverse them are named. See 3a for microsecond pulses. |
| 2, pole region | Resolved. The dependence is stated and the authors are asked. See 3c. |
| 3, onset | Resolved. Shifted and per-field onsets were run (cell 73). |
| 4, pooled test | Resolved. A dish-level test was added (cell 28). |
| 5, cathodic pole | Resolved. |
| 6, ROI inclusion | Resolved. All 21 ROI are shown (cell 43). |
| 7, fig6be grading | Resolved. |
| 8, shared dishes and session | Resolved. |
| 9, damaged dishes | Resolved, apart from the wording in section 2, item 4. |
| 10, low n | Resolved. |
| 11, cell count | Resolved as far as the files allow. |
| 12, extra fit form | Resolved. |

**What remains and bears on a conclusion**

- **3a. The microsecond background is still too high (fig4eg, fig4h).**
  - Unipolar YP at 50 us settles at −94 to −102 far from the centre, with an s.e.m. of 5 to 17 (cell 43). Even the lower footprint is therefore well above the least exposed monolayer. The notebook does not mention this.
  - In my check I set zero at each dish's outer six ROI and took ratios of means. This is not the paper's method.
  - The 50 us ratio then becomes 27 to 35%, against 11 to 27% as reported, and its trend with field largely disappears (35% at the highest field, 33% at the lowest).
  - The sum test still gives p = 0.055, 0.033 and 0.124, so fig4eg stays not reproduced.
  - The 50 us support for fig4h depends on this background. The conclusion should say so.
- **3b. fig4h at 100 us.** The reversal (63.0 to 51.0%, cell 46) comes from a fitted ratio that passes through a pole within the range (cell 43). It is not evidence against the trend.
- **3c. fig7-charging-time-constant.** The 4-pixel rim passes only at the onset as found, which is 2 of its 8 fits with the background off (cell 73). The conclusion gives the pass without this.
- **3d. fig5-us-anode-stronger.** Bipolar 50 us pulses at 0.8 mm print p = 0.01 in cell 52, and my check gives 0.0087, with the left side higher. The criterion asks for bipolar results to be reported, and the conclusion omits this one. The outcome does not change.

None of these changes an outcome.

## 4. Critical findings

One finding is rated `critical`, number 1 in the list: the YO-PRO-1 channel of `Fig2-0-03` in 000489.

- **Cell named:** `finding-wrong-yopro-channel`, which is cell 88.
- **Shown there:**
  - The YO-PRO-1 of `Fig2-0-03` is identical to that of `Fig2-25-04`.
  - Its MemBrite is identical to that of `Fig3-Uni5-03`, and its YO-PRO-1 is not.
  - The channel correlations are −0.01 and 0.54.
  - Unipolar uptake at the centre is 385 as deposited and 734 with the right image.
- **Not shown there:**
  - The change from 31 to 67% is in cell 22 (31.0 and 67.2), which the finding should also name.
  - "Exact copy" is tested on a 700 × 700 pixel piece. Cell 5 supports it for the whole image, with the same footprint values (262, 255) and maximum (35629).
- **Versions:** the finding gives no `versions` or `fixed_in`, so there is nothing to check.
- **Rating:** `critical` is right. The file gives no sign of the error, and an analysis that takes it as given comes out wrong.

**Other ratings**

- **Finding 3** (`Fig4-5-Uni50us-03` deposited twice) resembles the protocol's example of one recording deposited as two. The two files share a subject and start time (cells 5 and 92), so a user can see it. I would keep `major`.
- **Finding 4** (eight dishes in both 000489 and 000548 under other identifiers) is also `major`. Matching start times reveal it, and each dataset is correct on its own for seven of the eight.
- **Finding 2** (`Fig1F` with the same channel twice) I would rate `minor`. It is evident from the values (correlation 1.00, cell 5), and no analysis uses the image.
