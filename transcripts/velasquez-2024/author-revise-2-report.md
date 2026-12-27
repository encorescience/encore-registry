The round-2 revision of `velasquez-2024-01` is finished. The entry passes its checks and a clean run (752 s), and two full runs gave identical numbers. I did not commit or push.

## Outcomes
No outcome changed and nothing is under `proposed`. The verifier agreed with all 21: 11 reproduced, 4 partially reproduced, 6 not reproduced.

## Simon ICA instability
- **Cause:** the verifier suspected that participant 126's Simon ICA still depended on the machine, and that was right. Participant 121 (Simon) had the same problem, more strongly, and nobody had noticed.
- **Fix:** both fits now take damped steps from the start. The notebook prints a stability check for every recording. I chose the fix on that check alone, before seeing any results under it. The other 50 recordings are computed as before.
- **Effect:** the Simon ERP numbers differ slightly from those the verifier read. I updated every affected conclusion, note and measured value, then checked them against the printed outputs with a script.

## Corrected
- **`f7-f8-no-interactions`:** it now says the claim fails under the wider ICA rule (Holm 0.041) and labels the outcome fragile. My round-1 reply saying otherwise is corrected.
- **`p200-p300-mean-amplitude`:** it now says the outcome depends on the changed rejection rule. Three outcomes depend on that change, not two.
- **Finding 10:** eight outcomes change with the preprocessing, not seven.
- **Participant 102:** added to finding 3 and the summary.
- **Smaller points:** I corrected the text on the offset after the N100. Two conclusions now mention the extra tests that survive under the S2 and A2 readings.

## Added
- A table of every ERP outcome under all fifteen versions.
- Two cells showing what the README promises and the dates and response codes of the short Simon files. Findings 5 and 6 now point to them.

## Not done
- **Main blink rule:** unchanged. The verifier accepted it as disclosed, and the wider rule stays a variant.
- **Damping for all recordings:** tried and rejected, because it made a few stable recordings depend on rounding.
- **Question for a reader:** none added, as the verifier found no misreading in the claims file.
- **Review of critical findings:** none recorded, because no finding is rated `critical`.

`git status` also lists untracked sandbox placeholders (`scripts` and dotfiles such as `.bashrc`), which should not be committed.
