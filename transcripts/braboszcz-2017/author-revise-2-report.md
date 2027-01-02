The round-2 revision is finished. The final full run passed in 734 s, and `entry.py check` gives 0 errors. Nothing is committed or pushed.

## Outcomes
- **No outcome changed:** there are still 30 reproduced, 10 partially reproduced, 2 not reproduced and 2 blocked. The verifier agreed with all 44.
- **One change is proposed for a third round:** `fig4d-gamma-correlates-with-experience` from partially reproduced to **reproduced**.
    - **Why it is in doubt:** the verifier was right that the outcome rests on my own rule of dropping 1 s epochs over 2 mV. The paper states no such rule.
    - **Evidence:** the authors' power for VIP7 matches only when those epochs are kept (0.22 dB against 1.27).
    - **Result without the rule in meditators:** r is 0.31, CI 0.04 to 0.53 (paper 0.33, CI 0.06 to 0.53), in all five seeds.
    - **Weak points:** the lower bound is close to 0, and with electrode set (c) the CI includes 0.

## Corrected
- **Choice of main reading:** one rule now applies throughout. The paper's text decides, and the match to the authors' deposited power decides only where the text is silent.
- **Order of the logarithm:** the text puts the log last, so I kept that order, although the deposited power fits the other order better. With the other order, `no-med-imw-difference-within-groups` would be reproduced and `eye-components-control-imw-higher` partially reproduced. Both records now say so.
- **Wording:** all six sentences the verifier listed are fixed, including the Summary's "both conditions" and sub-054 statements.
- **Findings 12 and 19:** they now point to the cells that show their evidence.

## Added
- **Plots:** every plot the verifier criticised is redrawn or labelled, and I looked at each one.
- **Finding 1 (critical, kept):** the cell now prints the item headers, shows that no note mentions a reversal, and plots the wrong drowsiness column.
- **Missing subject HYT26:** a test without HYT26 shows that this gap may add to the extra frontal electrodes in the Himalayan group.
- **80 Hz peak in the eye components:** it is now described, and leaving it out changes no outcome.
- **New minor finding (21):** one relaxation rating of 5 on a 0 to 4 scale.
- **Verification round 2:** recorded for all 44 claims and finding 1.

## Not done
- **80 Hz peak:** I did not find its source.
- **Sub-054:** neither keeping nor dropping its saturated seconds matches the authors' combined power, so that stays a question for them.
- **Questions file:** I did not add one, because the verifier found no misreading of the paper that changes an outcome.
