## A. Outcomes

My tally over the 25 claims in `ali-2023.yaml` is 10 reproduced, 8 partially reproduced, 6 not reproduced and 1 blocked. Outcomes rest on the notebook's "main" reading. n is 16, not 17, in visits 1 and 5.

| Claim | My outcome | Reason |
|---|---|---|
| rd-pressure-and-duration | reproduced | Cell 21: 47.76 mmHg and 9.40 min (ECG) or 9.02 min (log). All are within tolerance for 17 and 19 patients. The pressure SD is 9.8, against 12.60 in the paper. |
| visit1-si-increase | reproduced | Cell 23: 27.78 to 52.24, +88.0% (limit 89.08), p 3e-5. Only partial with artifacts removed or inflations only. Patient 1016 drives the size: +46.7% without them. |
| visit1-sdnn-decrease | partially_reproduced | Cell 25: p 0.0004 and both means fit, but the change is -22.2% and the limit is -21.54%. |
| visit1-sdnn-index-decrease | partially_reproduced | Cell 27: p 0.009 and both means fit. The change is -18.2%, outside -14.94 ± 1.49. |
| visit1-sd2-and-ratio-decrease | partially_reproduced | Cell 29: SD2 meets test and values (-22.3%, p 0.0005). SD2/SD1 does not (-7.5%, p 0.23). |
| visit1-si-largest-change | reproduced | Cell 31: SI +88.0%; next is pNN50 at -22.6%. It holds in every reading. |
| visit2-si-increase | partially_reproduced | Cell 33: p 0.003 and smaller than visit 1. The change is +63.4%, not 43.51%, and the RD mean fits. |
| visit2-sd2-and-ratio-decrease | not_reproduced | Cell 35: SD2 p 0.0527; SD2/SD1 rises 2.8%, p 0.67. Two readings give partial through SD2 alone. |
| visits3to5-si-not-significant | reproduced | Cell 37: p 0.23, 0.24 and 0.30. The changes (+18.6, +15.3, +21.7%) all miss the expected values. "Inflations only" fails (visit 5, p 0.018). |
| parasympathetic-only-sdnn-visit1 | partially_reproduced | Cell 39: SDNN and SDNN Index hold in visit 1, but RMSSD, SDSD, SD1 and HF are also significant there. |
| visits3to5-sd2-sd1-ratio | not_reproduced | Cell 41: visit 3 p 0.35, visit 5 p 0.31. No reading differs. |
| si-increase-every-visit | reproduced | Cell 43: SI is up in 5 of 5 visits, with 28 of 45 parasympathetic decreases. Visits 3 and 4 have only 1 and 2 of 9. |
| si-change-exceeds-parasympathetic | reproduced, fragile | Cell 45: visit 4 is 15.3% against 15.1% for SDNN Index. Two of six readings give partial. |
| response-habituates | reproduced, fragile | Cell 47: holds in all readings, but not without patient 1016 (SI +46.7% in visit 1, +52.2% in visit 2). |
| average-si-increase | partially_reproduced | Cell 49: p 0.0008 and both means fit. The change is +37.2%, outside 47.24 ± 4.72. |
| average-sdnn-decrease | not_reproduced | Cell 51: -7.5%, p 0.136. With artifacts removed it is partial (-10.1%, p 0.041); see B1. |
| average-other-parasympathetic-unchanged | reproduced | Cell 53: smallest p is 0.104. It holds in every reading. |
| average-sd2-and-ratio-decrease | not_reproduced | Cell 55: SD2 p 0.071; SD2/SD1 -2.2%, p 0.85. |
| frequency-domain-unchanged | not_reproduced | Cell 57: 2 of 36 tests are below 0.05 (HF visit 1, p 0.031; LF visit 4, p 0.049). About 1.8 are expected by chance. "Inflations only" gives 0 of 36. |
| baseline-no-difference-among-visits | reproduced | Cell 59: smallest p is 0.203. As a variant, Friedman gives RSA p 0.041. |
| rd-no-difference-among-visits | reproduced | Cell 61: smallest p is 0.589. |
| visit-means-within-two-sd | partially_reproduced | Cell 63: the SI pattern holds (1.60, then all ≤ 0.88 SD). The SDs are 4.96 and 4.88, not 4.08 and 1.91. |
| baseline-percent-variation | not_reproduced | Cell 65: SI 10.59%, above 10%. SD1 fits (4.08%); SDNN (6.35%) and SDNN Index (4.79%) do not. See B2. |
| baseline-visit1-farthest-from-mean | partially_reproduced | Cell 67: visit 1 is farthest for 11 of 15, exactly the cut-off. |
| pain-correlates-frequency-domain-only | blocked (methods_underspecified) | Cell 71: 7 of 24 combinations match, so the literal criterion could be met. At least one match arises in 61 to 65% of permutations, and at least 7 in 13 to 16%. The claims file allows the block, and I agree with it. |

**Blocked claim, archive check.** The version 1 file list has the worksheet scans, ECGs and barostat logs, so the data exist and every listed combination was run. What is missing is the paper's method.

**Missing recordings, archive check.** `1003-E`, `1008-E` and `1020-A` have no distension ECG under any name. The helper misses no ECG file. n = 17 therefore cannot be reached in visits 1 and 5 from this deposit.

## B. Problems

1. **[affects a conclusion] One poor recording is kept without inspection (cells 3, 15, 16, 51).**
   - `010-D-2.wav` (visit 4, distension) has 14.4% of RR intervals outside 400 to 1400 ms. One unnamed recording loses 26.3% of its intervals at the 30% rule.
   - The cell 16 figure shows one visit 4 distension SDNN near 219 ms. That these are all the same file is my inference.
   - The visit 4 RD mean of SDNN is 79.4, against 70.04 in the paper. Artifact removal moves average-sdnn-decrease from not to partially reproduced.
   - No leave-one-out was run for this claim. It should be called sensitive to artifact handling.

2. **[affects a conclusion] Readings are varied one at a time and never combined (cell 15, `READINGS`).**
   - For baseline-percent-variation, artifact removal brings SI to 8.11%. The remainder segment brings SDNN Index to 5.69%, on target.
   - Together they could give partially reproduced, so "6 of 6 readings agree" overstates robustness.
   - Inflations only with artifacts removed is also untested. It matters for frequency-domain-unchanged and visits3to5-si-not-significant.

3. **[affects a conclusion] Two reproduced outcomes need caveats (cells 45, 47).** response-habituates depends on patient 1016. si-change-exceeds-parasympathetic rests on a 0.2-point margin in visit 4. Neither should be reported as robust.

4. **[does not affect a conclusion] Reading O3(a) was not run as written (`intervals`, cell 13).** The claims file says "all detected RR intervals", but the main reading already drops those outside 400 to 1400 ms. The notebook cites the authors' script for this. A run with `limits=False` is missing.

5. **[does not affect a conclusion] The HF and LF mismatch is not reported (cells 16, 17).** Baseline HF is 30.4 dB and LF 30.8 dB, against 45.85 and 48.16 in the paper.
   - Cell 16 compares only SI, SDNN, SDNN Index, SD2 and SD2/SD1.
   - An offset leaves the dB tests of HF and LF unchanged. It does change their percentages and also HFn, LFn and LF/HF.
   - The two significant results in cell 57 are HF and LF, so that outcome stands.

6. **[does not affect a conclusion] Successive differences cross removed intervals (`measures`, after `clean` or `inflations`).** RMSSD, SD1, SD2 and pNN50 then pair beats that were not adjacent. On a synthetic series RMSSD moved only from 42.2 to 42.9.

7. **[does not affect a conclusion] SI depends on recording length, and this is not mentioned (`sympathetic_index`).** On synthetic intervals with no effect, mean SI was 52 for 1100 beats and 58 for 680. A 15 min baseline against about 9 min of distension therefore inflates the rise by roughly 12%. The paper's design has the same bias.

8. **[does not affect a conclusion] R peak detection is never shown (`peaks`, cell 1).** The half-height threshold replaces the script's fixed 0.2. That is stated and reasonable, since 41 of 203 files have peaks below 0.2. No trace with detected peaks is plotted. On synthetic ECG it recovered every beat, except with very narrow QRS and large baseline wander.

9. **[does not affect a conclusion] The pain reading check is not in the notebook (cell 68).** The comparison by eye is described as "not run here", and known misreads are left uncorrected and unlisted. Nine of 102 visits lack at least one answer, which biases the "sum" score.

10. **[does not affect a conclusion] The paper's 8.56% for SDNN may rest on a table error.** It depends on the visit 2 baseline SDNN of 67.52, which Table 3 also prints for the SDNN Index. The notebook finds 75.3. The claims file notes the duplicate but does not link it to this claim.

I found no misreading of the paper in the claims file. The choice of excluded patients (1004 and 1008) is well supported by cell 14: 357.6 against 355.82, and 306.9 and 270.9 against 294.82 and 271.95. The numbers derive from the loaded data, and hard-coded values are the paper's own. The claims involve no training or test split.

## C. What I could not check

- **The authors' script.** I did not open `HRV_Heal_Study.m`, because only file lists and metadata were allowed. Its RR limits, SI bins, filter, RSA and spectrum are taken on the helper's word. Printing the relevant lines would settle this.
- **The noisy recordings.** Needed: per-recording percentages of removed intervals, ECG traces with detected peaks for the worst files, and leave-one-out results for average-sdnn-decrease and average-sd2-and-ratio-decrease.
- **Combined readings.** Needed: the outcome of each claim under all combinations of the O2, O3 and O5 readings.
- **Whether the "-2" files precede any stimulation.** The dataset includes TEA treatments, and the ECG files carry no start time. The close match to the paper's means suggests the right files. A quoted case report form entry would confirm it.
- **Pain values.** Needed: the list of misread rows with corrected scores, and cell 71 rerun on them.
