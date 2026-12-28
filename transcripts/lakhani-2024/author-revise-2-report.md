Round 2 is answered. No recorded outcome changed, and 10 changes are proposed for a third round. The final clean run passed in 51.6 minutes with 0 check errors. Its printed results match the ones all conclusions, notes and measured values were written from. Nothing is committed.

## Main point: text and notebook came from different sorts
- **Cause:** the verifier suspected rounding that differs between processors, and I confirmed it. Emulating another processor on mouse 230301 changed 56 clusters to 57 with the old code.
- **Fix:** I rewrote the filter and the principal component step so that rounding no longer matters. The new code gave identical spike counts in every trial on two recordings when I emulated a 2008 processor. The notebook now shows this test for one of them.
- **Side effect:** the new sort is a third set of units, different from both the old text and the notebook the verifier read.
- **Remaining limit:** the clusters are still fragile. Adding noise of one part in a million changes the outcome of 12 of the 49 claims judged on units. Only 15 of the 49 hold under that noise and all 20 variants.

## Outcomes
The recorded counts are unchanged at 21 reproduced, 8 partially and 23 not, including the label link. With the proposals they would be 19, 11 and 22.

| Claim | Recorded | Proposed | Changed by rounding noise |
|---|---|---|---|
| fig3e-ko-spontaneous-decrease-p16 | reproduced | not | yes |
| fig4c-responsive-vrc-low-velocities-p21 | reproduced | partially | yes |
| fig5d-wt-recruitment-p21 | not | partially | yes |
| fig5g-ko-responsive-vrc-increase-p21 | not | partially | yes |
| figs2e-wt-bw-vrc-same-p21 | reproduced | partially | yes |
| table1-threshold-lower-ko-wd-p21 | not | reproduced | no |
| table1-threshold-same-p16 (verifier's outcome) | not | partially | yes |
| figs2c-ko-bw-vrc-same-p16 (verifier's outcome) | partially | reproduced | yes |
| fig6a-fs-overall-vrc-ko-p16 (verifier's outcome) | reproduced | not | no |
| fig5-ko-wd-weaker-low-velocities-p21 (verifier's outcome) | partially | not | no |

I kept two outcomes the verifier disagreed with, because the new run gives the recorded outcome. The disagreement is on record for both:
- **overlap-units-robust:** partially reproduced.
- **fig3g-ko-responsive-vrc-increase-p16:** reproduced, but the noise turns it into not reproduced.

## Other corrections
- **Text:** the conclusions, summary, README, notes, measured values and round-2 responses were all rewritten from one run.
- **Assumptions:** the record now says the outputs do not support treating these units as the paper's cells. The choice of best whisker is now a stated deviation on the figs2 claims.
- **Critical findings:** the trial-time finding now also names the cell that shows the offsets. The duplicate recording 221005 is raised from major to critical, as the verifier advised.

## Not done
- **Only one noise repeat is in the notebook:** each adds about 10 minutes. I ran three more while preparing; they also moved some outcomes, but they are not in the notebook or the record.
- **The sort is still not the paper's:** too few units and too many fast-spiking ones at P16. "Not reproduced" here is not evidence against the paper.
- **No reader question was added:** the verifier found no misreading in the claims file.
- **The repository's own tests were not run:** `pytest` is not installed here.
