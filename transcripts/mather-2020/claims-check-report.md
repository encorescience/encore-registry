**The claims file is ready for an attempt** (`ready: true`).

**Checker result:** `claims/mather-2020.yaml: 36 claims, 36 quotes, 51 statistical values, 0 problems`. It was 52 values before I removed one entry. All expected values, tolerances and recorded statistics match the text. Every main finding has a claim, and no claim comes from another paper.

**Changes to claims**
- **`fig2-handgrip-pupil-divergence`:** I removed the `statistics` entry. Its p < .05 is the threshold that marks samples in Figure 2, not a test result, and it stays in the criterion.
- **`fig3b-lc-contrast-group`:** "do not differ" is now "do not differ significantly", as the paper says.

**Changes to the shared methods in the opening comment**
- **S1:** the p-values the paper calls trends or marginal start at .051, not .057. The p < .10 cutoff is now named as this file's own grading rule.
- **B1:** it now points to the open response window in O3, which also affects response times.
- **P1:** I checked this against the linked tool's code at 98c907e. The resampling to 120 Hz and the limit on artifact length were missing. The app's limit is 2 s. The bare algorithm's default is 0 s, which interpolates nothing.
- **P3:** two exclusions from the Methods were missing. They are missing calibration, oddball or timing data, and one subject with poor behavioral performance.
- **L1:** I added the rule for an odd number of voxels between the two locus coeruleus (LC) regions. I also noted that two 2.5 mm slices do not make the printed 7 mm.
- **O7:** averaging the left and right LC is now named as an assumption, because the paper does not say how the sides are combined.
- **Left-out findings:** the list now includes three absent interactions and a remark in the Figure 6 legend.

**Still open**
- **Progesterone:** the paper contradicts itself on luteal women against women on contraception (p = .003, then p = .38). The text does not show which is wrong.
- **Pupil data location:** the OSF project 2y47s is named by the archive's README, as quoted in the registry's match record, and not by the paper. I did not open it.
- **Network claims:** the paper gives no BOLD preprocessing, no list of the 12 regressors and no source for the Laird maps. Those outcomes will rest on assumptions.
- **Figures:** no PDF or figure images were supplied, so nothing was checked against a figure.

Nothing was committed or pushed.
