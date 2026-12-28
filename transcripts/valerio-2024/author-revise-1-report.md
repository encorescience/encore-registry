The round 1 revision of `valerio-2024-01` is done. Two outcomes changed, and the entry re-runs from a clean environment with 0 errors. The 46 claims now stand at 19 reproduced, 6 partially reproduced, 3 not reproduced and 18 blocked. My outcomes now match the verifier's on every claim. Nothing is committed.

## Outcomes changed
- **`fig2d-standard-flat-within-sequence`: reproduced to partially reproduced.** The response is flat across positions 1 to 9 and across ages. It is lower than the response to the first standard in 4 of 12 groups. The criterion defines no partial outcome, and the record says so.
- **`fig5d-exposure-deep-only`: reproduced to partially reproduced.** I now use the t test, which the Figure 5 legend names for exposure. It also finds an oddball effect in the superficial layers (p = 0.011).

## Outcomes kept, with more support or more caution
- **Silencing A1 (Figures 6C, 6D and 6H):** four outcomes are now marked as resting on an assumption: that suppression indices (SI) above 0 were required with light off only. I had said the other reading could not be approximated for Figure 6C, which was wrong. Under it:
  - `fig6c-a1-silencing-lowers-mgv-csi` would be partially reproduced.
  - `fig6c-delta-csi-size`, `fig6d-no-maturation-with-light` and `fig6h-l6-corticothalamic` would not be reproduced.
- **`fig6h-l6-corticothalamic`:** the two blanks lie inside the light-on column, so values were not shifted up. The first 24 and last 5 rows still may not pair the same units. The p-value is 0.047 as deposited, and 0.010 and 0.013 under the two best-correlated pairings. Over all pairings that keep the row order, it is below 0.05 in only 40%. I added this as a new finding at the end of the list.
- **`figs6d-genotypes-similar`:** at P20, filling in 15 units that lack a light-off value gives p = 0.033. The outcome therefore holds only for the units that can be rebuilt.
- **`figs4-exponential-fits`:** the 6 of 12 tests the data allow were run, and all are significant. The claim stays blocked because the criterion needs 7.
- **`figs3-bf-sampling`:** leaving out the five units with best frequency above 64 kHz changes nothing.

## Other corrections
- The round 1 handover had removed some method and assumption text, because it shared cells with my conclusions. Those cells are now split.
- I also corrected a rounding slip (0.0016 is now 0.0017) and updated the README and three existing findings.

## Not done
- **Questions for a reader:** none added, because the verifier found no misreading of the paper.
- **Dependence between units of one mouse, and how CSI, layers and cell types were assigned:** these cannot be checked, because the dataset has no animal identifiers or spikes.
- **Critical findings:** no finding is rated critical, so round 2 has none to review.
