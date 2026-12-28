I checked `claims/teng-2026.yaml` against the paper and the supplement. With the corrections below, the file is ready for an attempt (`ready: true`).

**Checker:** `claims/teng-2026.yaml: 33 claims, 33 quotes, 55 statistical values, 0 problems`. It also passed before my edits, with 32 claims.

**Changes, by claim**
- **exp7-lures-chosen-over-gaussian** and **fig5-exp8-prefers-dee-lure:** the file left open whether the printed difference is 2f − 1 or f − 0.5, where f is a participant's share of lure choices. The paper's own d, t and CI settle it as 2f − 1. Under f − 0.5 the implied spread across participants (SD 0.51 and 0.48) is larger than f − 0.5 can have (at most 0.46 and 0.41). f − 0.5 is kept only as a variant.
- **exp8-experimental-above-control:** the file assumed the difference was on the f scale without saying the paper leaves this open. I added both readings, f and 2f − 1.
- **fig5b-bias-from-first-trial:** "at most positions" was invented. The legend says participants preferred the lure "throughout the experiment", so the lure share must now exceed 0.5 at every position. The legend's n values sum to 216 × 6 = 1296, which supports the file's reading of the 13 bars.
- **figs6-crp-variants-not-better:** the statement counted DEE among the 11 CRP-based models. The 11 are the CRP plus 10 variants, and DEE is a twelfth model. I restated it. The criterion now also tests the supplement's statement that single modifications give "unreliable or insignificant" improvements.
- **fig3d-dee-best-model:** the paper does not say which models enter the protected exceedance probability (pxp). I added two readings: the 3 models of Figure 3D, or all 12.
- **fig3c-relative-prior-width-one-third:** the file left open whether σ0 is the prior SD. Supplement 1.1 and Table S1 settle that it is. I added mean or median over participants as readings.
- **fig3c-expansion-decays-weights-distorted:** I noted that r is fitted in log space (Table S1), so every fitted r is positive by construction.
- **fig3efg-dee-reproduces-behavior:** the statement includes covariation of cluster properties, but the criterion never tested it. I added a sign check on those correlations and marked the 2 SEM and 80% rule as chosen here, not from the paper.
- **fig1c-moments-track-samples** and **fig2b-numeric-overclustering:** the file named t-tests the paper does not name. They are recorded as "not named", and the criteria keep the t-tests as readings.
- **fig1g-exp2-replicates:** I removed an invented threshold (more than 1.5 clusters on Gaussian trials), which the other condition already implies.
- **fig1g-exp2-replicates** and **fig1e-clusters-barely-overlap:** both now say the outcome rests on thresholds the paper does not give.
- **figs8a-accuracy-rises-with-samples:** I added n and the open choice between fitting slopes on per-condition accuracy or on single trials.
- **New claim, exp1-four-clusters-underreported:** the abstract and Results summary say participants reported too few clusters when the true distribution had more than three. No claim covered this.

**Still open**
- **Undefined measures and invented thresholds:** the paper does not define the overlap ratio or which condition of Experiment 1 is "matched" to Experiment 3. The thresholds in fig1e, fig1g and fig3efg are invented, so those outcomes rest on assumptions. The paper's code in the deposit (`code_release_2026_June8.zip`) may settle these. I did not read it, since it is one of the dataset's files.
- **Nothing read from figures:** no PDF renderer was available, so no value was read from a figure (for example the bar colours in Figure S6 or the scale of Figure S9C).

To read the supplement I installed PyMuPDF into `$TMPDIR`. The repository has untracked files (`.bashrc`, `.idea`, `scripts` and others) that are not mine; I left them alone. Nothing is committed.
