Round 1 is fully answered: 11 of the 52 outcomes changed, and the re-run entry and its record are ready for round 2. The final clean run passed in 49.8 minutes with 0 check errors, and every conclusion matches the executed numbers. Nothing is committed.

The verifier agreed with all 52 round-1 outcomes, so the changes come from fixing the problems it listed. Counting the label link, there are now 21 reproduced, 8 partially reproduced, 23 not reproduced and none blocked.

## Outcomes that changed

| Claim | Before | Now | Cause |
|---|---|---|---|
| fig3e-ko-spontaneous-decrease-p16 | not | reproduced | new sort |
| fig3g-ko-responsive-vrc-increase-p16 | partial | reproduced | new sort |
| fig4c-responsive-vrc-low-velocities-p21 | partial | reproduced | new sort |
| fig6a-fs-overall-vrc-ko-p16 | partial | reproduced | new sort |
| fig5-ko-wd-weaker-low-velocities-p21 | not | partial | new sort |
| figs1cf-ko-any-whisker-same | not | partial | new sort |
| fig5g-ko-responsive-vrc-increase-p21 | partial | not | new sort |
| table1-threshold-same-p16 | partial | not | new sort |
| fig5c-wt-responsive-vrc-same-p21 | reproduced | partial | Tukey form |
| figs2c-ko-bw-vrc-same-p16 | reproduced | partial | Tukey form |
| figs2f-ko-bw-vrc-increase-p21 | not | partial | Tukey form |

## What I corrected or added
- **Spontaneous rates (B2):** they now use every deflection of every block. That meant sorting the spikes again, which changed all the unit numbers.
- **Tukey's comparison (B3):** I tested each form on the means and error bars printed in the paper's figures. Using each condition's own variance at each velocity gives 70 of the 72 printed marks; the pooled error I used before gives 51. I adopted the first.
- **Cells found twice:** the new sort-quality output showed 20 single units that were the same cell detected again. They are now left out.
- **Variants (B4 to B6):** there are now 20, including five other sort settings and two other layer rules. Only 20 of the 49 claims tested this way keep their outcome under all of them.
- **Requested outputs:** I added sort quality for the six development recordings, example units with autocorrelograms, and trough-to-peak histograms. The mixture fit likelihoods and a clock check of the eight untested blocks are also there.
- **Conclusions (B1):** those not fully reproduced now say that the units are a different sample from the paper's, except the waveform-boundary claim (Figure 1C).

## Weak points for round 2
- **Fewer units:** the sort finds 99 L5/6 RS units at P16 (381 in the paper) and 265 at P21 (497).
- **One mouse dominates:** 10 of the 11 P16 KO deprived RS units in a barrel come from mouse 230823.
- **Possible merged cells:** two of the six example units may hold spikes from more than one cell.

## Not done
- **Paper's CSD radius:** no outcomes are given for it, because the layer rule then puts the boundary near the tip of the probe.
- **Order of the sort choices:** the notebook can't prove the settings were fixed before conditions were compared, and now says so.
- **Excess of FS units at P16:** it is already there before the unit criteria are applied, but I could not explain it.
- **Block 221006 step2_2:** its response is weak (ratio 2.0), so its clock is not firmly established.
- **Questions for a reader:** none, as the verifier found no misreading in the claims file.
