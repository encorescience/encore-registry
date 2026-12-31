**Checker result:** `claims/nwakamma-2024.yaml: 25 claims, 22 quotes, 137 statistical values, 47 problems`. The result was the same before and after my edits. All 22 quotes match. The 47 problems are values printed only in the supplement PDF, which the text file lacks. I confirmed them there by eye. I also confirmed the cited HAPPE and FOOOF defaults in the code at the named commits.

**Changes**
- **Header B:** the file called the power "untransformed", but the Methods say "transformed (non-corrected)". The wording is now quoted and named as open, with its reading.
- **Header D:** the group coding was justified by a sign pattern that three non-significant rows of Table 2 break. This is now stated.
- **Header F:** added the Cook's distance check, which the Methods apply to all models.
- **Header, several readings:** added the protocol's rule for combining open details that have no main reading.
- **`supptable1-preprocessing-quality`:** added the six means as expected values, which do not decide the outcome. The source for file length now points to the right HAPPE file.
- **`peak-counts`:** a match under any single reading of B no longer suffices, because these are open method details.
- **`table2-whole-brain-periodic-no-difference`:** the printed p of beta bandwidth (0.869) does not fit its own interval and equals the supplement's gamma row. This is now noted.
- **`fig2-fp-alpha-frequency-slower`:** the n is now marked as the study's, not the test's. A reference to a main reading that the header does not define was removed.
- **`fig4-alpha-by-time-composite`:** Discussion paragraph 1 agrees with the Results on direction. Only the abstract and paragraph 7 contradict them. Corrected.
- **`fig4-simple-slopes`:** patterns that had no outcome now count as not reproduced.

Every main finding has a claim, and all claims come from this paper.

**Still open**
- The paper does not say how eyes closed and eyes open data are placed in the first and last 2 minutes.
- Several Table 2 entries look like copying errors, and the true values cannot be recovered.
- The printed simple slopes (0.10, 0.12, 0.20) cannot come from one linear interaction.
- Supplementary Figure 3 names neither its electrodes nor its test, and its legend ("may be driven") is weaker than the Discussion.
- Figures 1 to 4 could be checked only from their legends.

**Ready:** yes, `ready: true`. I did not commit or push anything.
