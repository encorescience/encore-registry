The round-1 revision of `velasquez-2024-01` is finished. The entry passes its checks and a clean run (629 s), and the conclusions match the new numbers. I did not commit or push.

## Outcomes
No outcome changed, and the verifier agreed with all 21: 11 reproduced, 4 partially reproduced, 6 not reproduced.

**For round 2 to weigh:** the Stroop N100 mean amplitude (`n100-mean-amplitude-stroop`) is more fragile than I had reported. I kept it as reproduced because the main version meets the criterion. Across fifteen preprocessing versions, though, it is reproduced in 4, partial in 6 and not reproduced in 5. It disappears with a stricter blink correction or a stronger high-pass filter.

## Corrected
- **ICA for participant 126 (Simon):** it never settled, so Simon numbers shifted slightly between runs. It now converges, and the last two clean runs gave identical results.
- **N450 latency:** one sample reading was applied where it did not fit (three participants without a peak, not one). It now runs only where it applies.
- **Simon effect by group:** now reported as holding only when error trials are included, not as a plain absence.
- **Rejection rule:** both Stroop N100 conclusions now say they depend on the rule I changed after seeing results.
- **"No difference" claims:** the three that failed are now described as weak evidence. The condition-wave failure comes only from slope tests with missing participants.

## Added
- **Five preprocessing versions:** high-pass at 0.5 and 1 Hz, no participant 115, F7 left out of the rejection rule, and a wider blink rule.
- **Other outputs the verifier asked for:**
  - blink checks with example traces, and the channel list
  - group means with error trials included
  - zero-latency variants
  - the single-condition hemispheric analysis
- **Large late components:** slow activity explains part of the excess. At 1 Hz the mean P300 falls from 5.80 to 3.61 uV, against 3.25 in the paper.
- **N100 caveat:** the groups already differ before the N100 window, so those differences may not be specific to the N100.

## Not done
- **Main blink rule unchanged:** it leaves more than half of the largest frontal deflections in ten recordings. Changing it now would be a second change after seeing results, so the wider rule is only a variant.
- **Gold-MSI scoring:** it can't be checked, because the record has no item-level answers.
- **No question for a reader:** the verifier found no misreading of the paper in the claims file.

`git status` also lists untracked dotfiles such as `.bashrc` and `.mcp.json`. They look like sandbox placeholders and should not be committed.
