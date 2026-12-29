The claims file is ready for an attempt (`ready: true`). I made nine corrections and recorded four problems I could not settle.

**Checker result** after my edits: `claims/beest-2019.yaml: 30 claims, 30 quotes, 19 statistical values, 0 problems`. Before the edits it read 20 statistical values; one fewer now because I removed the fig5c entry.

**Changes, by claim** (each is also logged under `checks` with its reason):
- **fig1hi-prf-size-linear-in-r-eccentricity:** added a plain least-squares slope as a second reading. The Fig. 1h and 1i legends call the slope a linear regression, while the Methods fit it with a weighted minimisation.
- **figs4-not-due-to-morphing:** the criterion stated two things the paper does not: that both sets of sessions come from the same mice, and that the slope is on r-eccentricity. The Supplementary Fig. 4 legend talks about azimuth against pRF size, so azimuth and r-eccentricity are now both readings, and which sessions are compared is marked as not stated.
- **fig2c-rf-size-below-30:** the 30 deg cut and the 10-site minimum are now marked as choices of this file.
- **figs5a-2p-cell-rf-size-flat:** the statement covers azimuth, elevation and r-eccentricity, but only r-eccentricity was judged; all three are now judged. I removed the claim that the paper calls a slope of 0.2 "small", which it does not say.
- **fig4c-cmf-azimuth-elevation:** "periphery beyond 30 deg" was not the paper's definition. Beyond 15 deg and beyond 30 deg are now both readings, and "most evaluation points" is defined as more than half, a choice of this file.
- **fig4i-cell-number-not-related:** the paper does not give Fig. 4i's window size. 400 um and each of the window sizes are now readings.
- **fig5c-raw-image-slope-approaches-widefield:** removed the statistics entry. The text never says which raw-image slopes were significant, and no test is reported for the comparison itself.
- **fig5d-raw-intercept-matches-widefield:** the expected value was 45 ± 9.5, which gives 35.5 to 54.5, not the 36 to 55 the criterion states; I set it to 45.5. The Results place the match at 400 um, so 400 um is now required and 200 um is only reported.
- **figs8-torsion-gain:** the response to reviewers (in the supplied text) shows 0.325 is the average of the two mice's gains, 0.30 and 0.35, which settles a question the criterion had left open. How the "10% change" is summarised across contexts and gains is now named as open, with two readings.

**Still open:**
- **fig1b:** the paper prints p ≤ 0.001, but the schema only allows "<", so it is recorded as "<".
- **Equations 7 and 13:** they are garbled in the text, and no PDF renderer was available in this run. The author has to check their form in the PDF.
- **fig1d-small-prf-region:** the paper says the region was seen in all imaged mice. The criterion's thresholds (90% of hemispheres, lowest decile, 0.5 mm) are choices of this file, not the paper's.
- **fig2d:** which layer goes with which n, slope and p can't be read from the text.

**Coverage:** every main finding in the abstract and Results has a claim, and every claim comes from this paper. The text supplied is the Nature Communications version of record, not the SSRN preprint; the file's header already says so.

Only `claims/beest-2019.yaml` was changed. Nothing is committed or pushed.
