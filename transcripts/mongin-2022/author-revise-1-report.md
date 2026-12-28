The round-1 revision is done, and no outcome changed: the verifier agreed with all 20 (18 reproduced, 2 partially reproduced). The entry passes its checks with 0 errors and runs from a clean environment in 43 s. I checked the conclusions against that run's output.

## Outcomes
- **`males-tau-correlations`** stays reproduced but is now marked `assumed: true`. It holds only if the paper's analysis by sex covered the four fitness indices named in its Methods. If it covered all of Table 3, the claim fails.

## Added or corrected
- **Body size:** with body weight held fixed, the decay constant (tau) no longer correlates significantly with any of the five fitness indices tested. For absolute VO2max, r drops from -0.598 to -0.184 (p = 0.48). The conclusions, README and a new finding now say body size may account for the association.
- **PVT2 and heart rate recovery:** the text now says these hold only when recovery windows are left out, as the authors' code does. A new finding records that the paper's text and code differ on this.
- **Participant 17:** I added results using the recorded 185 W; they barely change (tau against maximum power r = -0.613).
- **VO2 alignment:** Table 3's tau correlations are now also run on the authors' copy of the data, and they agree.
- **doremi:** the notebook now tests the Python version on series with known answers. I also ran the R package outside the notebook, and it matched for all 18 participants.
- **Sensitivity analysis:** I added counts without the fits where b hits its upper bound. Both claims still hold, but `fig4-sensitivity-order0` only just meets its criterion (20 of 26 sizes, minimum 20).
- **Data address:** physionet.org stopped responding during the run, so the entry now reads PhysioNet's public S3 bucket. The files match the published checksums.

## Not resolved
- **Published Figure 4:** my correlations differ from it by about 0.03 on average. Neither the bound on b nor R's failed fits explains this.
- **Other mismatches with the paper:** I found no cause for the third cleaning step's percentage, the R2 quartiles or the paper's PVT2 rank correlation of 0.64.
- **Dataset questions:** the true sex split and the correct VO2 alignment can't be settled from the available files.
- **Tolerances:** the verifier called two of them ill-fitting, but they belong to the claims file, so I left them. It found no misreading that changes a test, so I added no question for a reader.

Nothing was committed. The files to stage are `attempts/mongin-2022-01.yaml` and `entries/mongin-2022/`; the modified files under `tools/` were already there before this run.
