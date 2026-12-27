The round-1 revision of `ofner-2019-01` is finished: 16 claims are now reproduced and 10 partially reproduced, with none failed or blocked. Before, it was 17, 8 and 1. The clean run passed in 56 minutes, the entry checks report 0 errors, and the conclusions match the new numbers. Nothing is committed.

## Outcomes that changed
- **`fig6-test-topoplots`: not reproduced → partially reproduced.** The paper processes the online data like the offline data, so noisy channels should have been removed there too. With them removed, both references give partial. The central negativity in session 1 is only -0.02 uV, and its sign depends on which channels are removed.
- **`online-training-latency`: reproduced → partially reproduced.** With the same channel rule, session 2 peaks at 1.375 s, outside tolerance, under the adopted placement of the rest epochs. The other placement still passes, as do both when only AFz is removed. The verifier had agreed with "reproduced", so round 2 should look at this one.

## Disagreements kept and recorded
- **`fig2c-only-negative-peak-significant`** stays reproduced (verifier: not reproduced), because the protocol goes by the claim's own seed. The support is weak: 2 of 5 seeds pass, and 47 of 100 further shuffles.
- **`figs1cd-classifier-sequence`** stays reproduced (verifier: partial). Supplementary Figure 1c,d, which the verifier did not have, shows peaks of about 0.94 and 0.92. These fit the reading that passes.

## Added
- **Components and rejections:** every ICA component with its class, probability and map, plus trial rejections by channel.
- **Online channels and codes:** a noise table for the online channels, and the source of the detected-class codes (Table 6 of the dataset description).
- **Chance and significance levels:** chance rates for the training latency, and the computed significance levels.
- **Two other cleaning choices for every offline claim:** removing only eye components would change five outcomes; the notes on each claim say so.
- **A new finding:** it asks the authors which online channels they removed and how they cut the rest epochs.

## Corrected
- The record said the ICA stopped at its 500-iteration cap. Every fit had converged, after 120 to 132 iterations.
- The variant that removes only AFz (P-c) now does that, and its remaining departure is stated: it rejects no trials.
- I made the classifier code faster; it gives the same results as the old code.

## Not done
- **Questions for a reader:** none added, as the verifier found no misreading in the claims file.
- **Repetitions:** the variants still use 1 or 2 cross-validation repetitions, to stay under the 60-minute limit.
- **Stated runtime:** the README and `entry.yaml` say about 50 minutes. Correcting that would have meant another full run.
