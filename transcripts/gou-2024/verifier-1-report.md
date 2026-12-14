**A. Outcomes**

The claims file has 42 claims. The notebook tests 2 (the LN and LNL model simulations) and treats 40 as blocked: 39 need the dandiset and one, fig1b, needs the natural scene database.

| Claim | My outcome | Reason |
|---|---|---|
| figs1e-ln-model-no-change | reproduced | Cell 20: the largest pairwise distance between unit-norm filters is 0.014–0.021 at N = 360,000 for all 5 seeds, under the 5% bound. It is 0.16–0.19 at N = 3600 and 0.055–0.092 at N = 36,000. Cell 22 shows the spread × √N staying constant (0.165–0.185), so the spread is sampling noise. The expected filter is also exactly f/2 at every fill fraction, because ternary noise is sign-symmetric and the even part of the rectifier cannot correlate with s. The paper gives no stimulus length, and the criterion's 5% was set to allow for finite length. |
| figs3-lnl-model | reproduced | Cells 24, 25 and 27. At N = 36,000, all 5 seeds pass under all three time-scale readings. Shape index goes from about −0.45 to −0.84 at 1/30 up to +0.25 to +1.0 at 30/30 (Spearman 1.0). Mean output rises (Spearman 1.0). At 1/30, the light response is positive then negative and the dark response negative then positive. The sparse−dense shape index gap is smaller at contrast 0.1 than at 1 (e.g. 0.144 vs 0.61 under continuous_s). Some parts pass only narrowly (problem 3). |
| fig1b-natural-sparsity-varies | blocked (data_missing) | The data are outside the dandiset, the paper names no archive for the Meyer et al. database, and the 44 images it used are not listed. The notebook gives no evidence of an access attempt (problem 2). |
| stim-sparsity-index-values | blocked (data_missing) | No stimulus in any file (cell 7: stimulus, intervals, processing and analysis groups are empty in all 282 files). Applying the Methods formula to the helper's ternary generator gives 0.818 and 0.711, so the claims file's 1 − √F reading holds. That is a check of the formula, not of the data. |
| The other 37 claims on recordings (all fig1g through fig7gh) | blocked (data_missing) | Each file holds only a TwoPhotonSeries (cell 7). The API's `variableMeasured` for the dandiset and for an asset I queried lists only TwoPhotonSeries, OpticalChannel and ImagingPlane. There is no stimulus, epoch times, laser times or ROIs. Filters, impulse responses, epoch baselines and laser contrasts all need the stimulus per frame. |
| disc-sparse-recruits-on-and-off | blocked (data_missing) | All the claims it depends on are blocked. |

**B. Problems**

1. **[does not affect a conclusion]** `sparsity.shape_index`, first-lobe rule. The first sample above 5% of max|k| is taken as the start of the first lobe, so a small opposite-sign value at lag 0 becomes the "first lobe". I re-ran seed 0 at N = 3600:
   - discrete_30hz: k[0]/max = −0.06 at 2/30 and −0.12 at 4/30, giving SI(a) = −0.973 and −0.946 and SI(b) = +0.517 and +0.565 (sign flipped).
   - continuous_s: k[0]/max = −0.09 at 4/30, giving SI(a) −0.964 and SI(b) +0.448.
   - On a synthetic monophasic filter, a −6% value at lag 0 gives SI = −0.99.
   The 1/30 and 30/30 endpoints and all N = 36,000 runs are unaffected, but this rule causes the si_b failures in cell 27 and the odd intermediate values in cell 25. On real data it would bias the dataset claims.
2. **[does not affect a conclusion]** Cell 0, fig1b. "the database host could not be reached" has no cell behind it. No URL is tried and no error is shown. From this sandbox I got pub.uni-bielefeld.de only as far as a bot-check page, so I could not confirm access either. Even with access, the image selection could not be matched exactly.
3. **[does not affect a conclusion]** Cells 24 and 27. The figs3 sub-tests have no magnitude floor:
   - Light "then negative" passes with an undershoot of 4% of the peak (continuous_s, N = 36,000) or 7% (discrete), with no noise estimate.
   - "Convergence" passes with sparse SI −0.62 vs dense +0.34 at contrast 0.1 under the ms reading (gap 0.964 vs 1.139 at contrast 1).
   - At N = 3600, conv_a fails for 2 of 5 seeds under continuous_s and continuous_ms.
   The criterion is met as written, but some passes are weak.
4. **[does not affect a conclusion]** Cell 20. The LN pass depends on a stimulus 100× longer than the only length the paper gives (3600 frames, for the experiments). The claims file allows this, and the analytic argument in the table supports it, but the notebook does not state why the longer run is the right reading.
5. **[does not affect a conclusion]** Claims file, figs3 criterion. It says the extracted text garbles f1 and f2. Paper line 397 gives both forms legibly, and they match the helper. I also checked that both have unit L2 norm in seconds, and that the ms rescaling by √1000 in `linear_stage` is correct.
6. **[does not affect a conclusion]** Cells 10–15 contain data findings: the series unit is labelled dF/F but the values are integer raw fluorescence, and `starting_time` rate is 3 Hz while the imaging plane says 13 Hz. The 27-frame flash periodicity (2.08 s at 13 Hz) supports 13 Hz. These are sound and do not bear on the outcomes.

Checked and found correct: OLS recovers a known kernel (error 4e-15), the timing of the impulse-response window, and the burn-in indexing. Version pinning also holds: the archive has only draft and 0.250602.0251, both with 282 assets and 138,946,618,210 bytes.

**C. What I could not check**

- **LNL statement, "does not capture the ordering of filter peak amplitudes".** The criterion does not require it and the notebook only prints the peaks (they fall with fill fraction under every reading). A cell setting these against the Figure 1G ordering would settle that part of the statement.
- **Noise on the LNL impulse shapes.** A per-seed spread (or SEM) of the 1/30 light undershoot and of the contrast-convergence gap would show whether the small passes are above noise.
- **Shape index robustness.** Shape-index outputs with a first-lobe rule based on the largest peak would show how much of cell 25 comes from problem 1.
- **fig1b access.** I could not confirm that the natural scene database cannot be reached. A cell showing the attempted URL and the response would have settled it.
