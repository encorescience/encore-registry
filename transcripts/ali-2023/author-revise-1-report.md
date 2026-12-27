The round-1 revision of `ali-2023-01` is finished. The entry runs from a clean environment in 109 s with 0 check errors, and nothing was committed or pushed.

## Outcomes
**No outcome changed.** The verifier agreed with all 25: 10 reproduced, 8 partially reproduced, 6 not reproduced and 1 blocked. Two are now marked as resting on an assumption, because combining readings gives another outcome:
- **`visit1-sdnn-index-decrease`:** 12 of 96 combinations give reproduced.
- **`baseline-percent-variation`:** 8 of 48 give partially reproduced. The verifier suspected this.

## Added in reply to the report
- **Noisy recording:** the three signs of trouble all come from `010-D-2.wav`. The notebook now shows interval losses for every recording, and traces with detected R peaks for four. `average-sdnn-decrease` is described as sensitive to artifact handling, with leave-one-out results.
- **Combined readings:** each HRV claim is judged under every combination of readings and without each patient. RR intervals with no limits are now a reading of their own.
- **Fragile outcomes:** the text now says so for `response-habituates`, `si-change-exceeds-parasympathetic`, `visit1-si-increase` and `visit2-sd2-and-ratio-decrease`. For the last, only 16 of 96 combinations agree with the main reading.
- **Recording length:** this matters more than the verifier's estimate of 12%. With the baseline cut to the length of the distension, the rise in SI is much smaller:

| | Full baseline | Equal length |
|---|---|---|
| Visit 1 | 88% | 34 to 56% |
| Visit 2 | 63% | 31 to 32%, not significant |
| Five-visit average | 37% | 6 to 17%, not significant |

- **Order of recordings:** a case report form shows that file 2 was recorded before any stimulation.
- **Pain scores:** 21 misread rows are listed and corrected by eye, and the test was rerun. The claim stays blocked.
- **Smaller points:** the HF and LF offset from the paper, differences between adjacent beats only, and the relevant lines of the authors' script are now shown.

## Record
Round 1 is recorded under `verifications`. Findings 16 to 18 are new: the noisy recording, the effect of recording length on SI, and the 67.52 ms printed for two parameters in the paper's Table 3. Findings 1, 3, 4 and 5 are more precise.

## Not done, and why
- **No question for a reader:** the verifier found no misreading in the claims file.
- **`010-D-2.wav` stays in the main reading:** the paper gives no rule for dropping a recording, so leaving it out is only a variant.
- **Pain sheets of patients 1004, 1008 and 1017 were not rechecked:** they are not in the analysis.
- **Two pain corrections are judgement calls:** 1016-A step 8 and 1016-D step 7. The notebook says so.
