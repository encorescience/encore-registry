**Round 2 verification: Pimentel et al. (2017) on `bidmc` 1.0.0**

I did not re-run the notebook or download data. Cell indices are those of the current notebook, counted from 0. The claims file and the attempt record each hold the same 33 claims: 13 reproduced, 7 partially reproduced and 13 not reproduced, with 24 marked `assumed: true`. The summary table (cell 118) and the README table match the record on every outcome and flag.

## 1. Outcomes and assumptions

**I agree with all 33 stated outcomes under the adopted readings.** The outcomes that differ from my round-1 ones, or that I consider fragile:

| Claim | View |
|---|---|
| `bidmc-karlen-retention` (reproduced) | Agree; I withdraw my round-1 outcome. Cutting the range out before seeking peaks made 5.6 per minute unfindable at 32 s, so judging a point against its real neighbours is a correct fix. The result is 36.4 / 35.8% under denominator c only, which the criterion accepts (cell 27). It fails with SD divisor 3 under every FFT form. |
| `bidmc-comparators-mae-64s` (not reproduced) | Agree; this was my round-1 outcome. Padding Karlen alone gives partial (cell 40). |
| `capnobase-proposed-posthoc-32s` (partially reproduced) | Agree, given an unpadded Shelley spectrum. Fragile: 1697 of 2880 combinations give not reproduced (cell 95), and the Nilsson result is reversed in direction. |
| `capnobase-larger-window-trend` (not reproduced) | Agree. My round-1 outcome assumed a padded Shelley. This is close to undetermined: 1280 / 1240 / 360 combinations, and Karlen's change is only 0.008 (cell 104). |
| `bidmc-larger-window-trend` (not reproduced) | Agree. More combinations give partial (1725) than this outcome (975), and the record says so (cell 55). |
| `bidmc-methods-no-difference-32s` (not reproduced) | Agree. 252 of 2880 combinations reverse it (cell 43). |

**Assumptions.** Each `assumed: true` outcome states its assumption, and I find them reasonable. Three points:
- **K2, unpadded FFT for Karlen.** Well supported. At 4 Hz the windows are 128 and 256 samples.
- **L1, unpadded FFT for Shelley.** Defensible, but less well supported than the record suggests. The spectrum is taken on the raw PPG, where 32 s is 4000 samples at 125 Hz and 9600 at 300 Hz. Neither is a power of two, so "did not need zero padding" may refer only to the 4 Hz series. The record should say this, because the post-hoc outcome rests on it and the CapnoBase trend partly does.
- **S2 and S3, the signal quality index.** Reasonable, and now openly described as lenient and nearly inactive.

**Claims file against the paper.** Listing the padded FFT first in K2 misreads Section IV-B, which the file itself quotes. The attempt departs from it openly and has put the question to a reader. I found no other misreading.

## 2. Statements the outputs do not support

None of these changes an outcome.

1. **Cell 50:** "No reading or combination of readings changes this". The outcome never changes, but the facts before this sentence do (cell 49).
   - Against Fleming, corrected p is 0.98 with the RIIV series and 0.22 with the Kaiser filter.
   - Against Nilsson, corrected p reaches 0.184 in some combinations.
2. **Cell 118:** "as the other two variations add wrong low rates". Cell 35 prints only the size of each signal's error, not its direction.
3. **Cell 118:** underestimation is "more strongly than its Table I implies". Table I gives absolute errors, so it implies nothing about direction. Only the larger error is shown.
4. **Cell 118:** the paper has Nilsson "among the worst". This is loose for BIDMC at 64 s, where 4.6 is third of the five methods.
5. **Cell 118:** "The comparison of the methods does not hold". Too broad, since three of the four CapnoBase comparisons at 32 s match (cell 95).
6. **Cell 105:** "It rests on the unpadded spectra". Incomplete. With the spectra unpadded, 7 other SQI readings also change the outcome (cell 104). The record says this; the conclusion does not.
7. **Cell 118, README and record notes:** the comparisons were run under "every combination" of the readings. The combinations leave out RIIV from troughs (A2), which is a claims-file reading and affects both the proposed method and Karlen. It was run only on its own.
8. **README:** "It takes about 14 minutes". Cell 119 prints 571 s, about 9.5 minutes.
9. **Record, response on `bidmc-karlen-retention`:** denominator a is "outside at 32 s". It is also outside at 64 s (37.7 against a limit of 37.4).
10. **Record, `bidmc-karlen-larger-error` and `bidmc-comparators-mae-32s`:** "all with the FFT padded and the largest value taken", and "All of them take…". The outputs list only the combinations with the fewest changes. The counts are consistent with both statements but do not print them.

The Octave comparison of the detector ports is not in the notebook, which the notebook, README and record all disclose. All other numbers I checked in the conclusions, README and notes match the outputs.

**My round-1 reasons.** They are given substantially in my words, and the three `agrees: false` entries are correct. Two gaps:
- The cell numbers in the reasons refer to the round-1 notebook and no longer match. The record should say so.
- My problem 7 (recordings are not independent) appears in no reason, although it was acted on. My note that problem 5 also bears on the post-hoc claim is missing too.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. FFT padding | Resolved for Karlen. Extending it to Shelley raises the L1 caveat above. |
| 2. Joint readings | Resolved, except that A2 is left out. |
| 3. Flat-line rule | Resolved by disclosure (cell 16). The assumption itself remains. |
| 4. Lenient peak matching | Resolved by disclosure: beat counts alone give the same decision in 98.5% and 98.7% of windows (cell 16). |
| 5. Shelley at the band edge | Resolved. It is counted, and local-peak variants were run (cell 86). |
| 6. Skipped readings | Resolved (cells 67, 70, 113). S4 does change the BIDMC order-11 outcome, and this is reported. |
| 7. Non-independent subjects | Resolved for the BIDMC tests. |
| 8. Weak low-frequency test | Resolved. A chance level of 43.3% was added (cell 64). |
| 9. Fleming's 30 per minute limit | Disclosed. |
| 10. Nilsson unlike the paper's | Disclosed, but not resolvable from the paper. |

**What still bears on a conclusion:**
- How Nilsson was automated: `bidmc-methods-no-difference-32s`, `capnobase-window-size-no-difference` and the BIDMC trend.
- Whether Shelley's spectrum was padded: the CapnoBase post-hoc and trend claims.
- The divisor of Karlen's SD: both Karlen retention claims.
- The flat-line threshold and matched points: the retention claims.
- The noise term and the RIIV definition: `bidmc-proposed-mae-32s`, which is inside the paper's range by only 0.07.
- I could not check the detector ports against their sources, references 18, 19, 25 and 34, the supplement, or the figures.

## 4. Critical findings

One finding is rated `critical`: **number 1**, the `.breath` files lacking marks. It names output `finding-breath-files-lack-marks`, which is cell 8.

**Does the cell show it?** Yes, with two qualifications.
- **Shown directly:** 216 annotator-1 marks are missing, in 50 of 53 recordings. In all 53, the number missing equals the number of samples both annotators marked, and annotator 2 is complete. Agreement is 79.3% against 92.9%, and annotator 1's rate changes by more than 1 per minute in 18.7% of windows.
- **Inferred, not shown:** that each missing mark is at a shared sample. The cell compares counts, not positions. The 79.3% and 18.7% come from the CSV marks with the shared samples removed, not from marks read out of the `.breath` files. The match in every recording makes the inference strong, but the statement should say so, or the cell should decode the positions.
- **Not tested by the cell:** "Nothing in the files says that marks are missing".

**Is `critical` right?** Yes. The loss is silent, and an analysis that takes the `.breath` files as given gets wrong annotator-1 rates and wrong agreement. The complete CSV and MATLAB copies in the same deposit make it easy to fix, but only for someone who already knows to compare them.

The finding gives no `versions` or `fixed_in`, so there is nothing to check there.
