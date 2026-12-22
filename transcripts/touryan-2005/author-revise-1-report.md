The round-1 revision is done, and no outcome changed. The 29 claims stand at 13 reproduced, 3 partially reproduced, 1 not reproduced and 12 blocked. `entry.py all` passes with 0 errors (about 8 minutes), and every earlier number came out the same. Nothing is committed.

## Outcomes
- **One disagreement, recorded:** the verifier would call `methods-spatiotemporal-same-profile` partially reproduced. I kept it as reproduced because the criterion is met at the claim's own seed (0.913 against a limit of 0.9) and has no partial rule.
    - The evidence is weak. The other four seeds give about 0.86.
    - I added a version where the spatiotemporal analysis has its own significance test. It also gives 0.913 at the claim's seed, and 0.83 to 0.84 at the others.
- **One new flag:** `fig8e-no-suppressive-eigenvectors` stays not reproduced but is now marked as resting on an assumption. The one failing cell fails only when the second criterion's interval is taken over all ranks. Its 40 smallest eigenvalues give no usable interval.

## Added in reply to the report
- **Rank window (Figure 2E):**
    - Windows of 30 to 50 ranks give the same outcome.
    - At 60 ranks only 8 cells are left, and the fraction (0.75) would be within tolerance.
- **Other data for the same count:**
    - Using one ensemble per cell, or at most four repeats, changes nothing. Pooling two ensembles is now a stated assumption.
    - With the image on screen at the spike (delay 0) the fraction is 0.47, which would be not reproduced. The claims file fixes the paper's delay, so this is only a variant.
- **Chance level for fig2c:** random spike trains on the real images meet the criterion 98% of the time, so the conclusion now says the measure shows little. Three other measures do separate the cells from random trains. All significant eigenvectors are now drawn.
- **Chance level for fig3a:** the explained-variance part is weak (0.81 for random trains). None of 20 random samples met the whole criterion.
- **Figure 6:** taking the number of eigenvectors from the training images alone gives the same result.
- **Figure 8E:** I added the eigenvalue plot, the eigenvector image and a comparison between halves of the images. They do not settle whether the suppression is real.
- **Simulations:** no setting both recovers the suppressive subunits at 15 spikes/s and has none significant at 2. For figs1, no analysis passes if "the two significant eigenvectors" is read strictly.
- **Recording logs:** an undocumented setting, `CRFDirection`, follows the derived orientation (p = 0.0015). It is not measured tuning, so Figure 4 stays blocked. I recorded it as a new minor finding.
- **Question for a reader:** the fig8bc criterion never checks that the subunits are recovered, although its statement says so. This is in `questions/touryan-2005.yaml`.

## Not done, and why
- **Rank window as a reader question:** I did not ask one. The paper leaves the window open, so it stays a question for the paper's authors.
- **Simple cells, and the paper's 25 cells:** neither can be identified, because the files do not mark them.
- **Figures S1 and S2:** they were not supplied, so those two claims still rest on the claims file's model.
