The round 2 revision is done. The verifier agreed with all 22 outcomes, so none changed and I proposed no changes. The record stands at 11 claims reproduced, 4 partially reproduced, 4 not reproduced and 3 blocked. `python tools/entry.py all entries/jankowski-2014` gives 0 errors, and the notebook ran cleanly in 364 s. Nothing is committed.

**Corrected, because the numbers did not support the text**
- **`fig1-light-dark`:** each p value is now tied to its measure and comparison.
  - Only the turn back from dark to light 2 survives correction. For peak direction it is 13.5°, with corrected p = 0.001 for 5 tests or 0.004 for 15.
  - The 18° turn into the dark is not significant after correction.
  - The claim that the cells stay directional in the dark was too strong: one of the ten, Rat_1_11 HD cell 7, loses most of its tuning.
- **`theta-skipping-prevalence`:** "most with few spikes" was wrong. Units with a positive index have a median of 950 spikes; it is their autocorrelogram counts that are low.
- **Angle treatment (`fig1-light-dark`, `cw-ccw-mean-direction`):** the record now says that a strict reading of the test as written would give reproduced for both claims, and why I kept the short way round. The README now separates circular means from the authors' printed linear means.

**Added**
- **Tuning in the dark:** width and directionality for the ten light/dark cells in all three sessions.
- **Authors' tables:** their mean head directions (the muHD columns) equal the printed linear means in every row compared.
- **`fig3a-skipping-cells-no-hd`:** unsmoothed ratios for all 114 sessions; the highest is 1.77, still under 2.
- **Across-days test:** a re-run without the one under-explored session gives the same result.
- **Smaller points:** the README now has the caveat on how the arena is inferred, and the measured run time.

**Findings**
- The verifier agreed with both `critical` ratings, so I kept them.
- The 13 polar plots the loader skipped are now accounted for: eight show the right session, and five are firing maps misnamed as polar plots. Those five are a new minor finding, number 21.

**Not done**
- There is no question for a reader, because the verifier found no place where the claims file misreads the paper.
- Some points only the paper's authors can settle: how they subtracted angles, their bounds for a separation angle and for spatial modulation, and where Figure 2D's sessions come from.
