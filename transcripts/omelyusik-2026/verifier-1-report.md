# Verifier report, round 1: omelyusik-2026

**Basis**
- The claims file has 56 claims. The notebook tests 52 and blocks 4, and its ids match the claims file.
- My outcomes are 26 reproduced, 16 partially reproduced, 10 not reproduced and 4 blocked.
- Main test means order 5 filter, null N-a, quantile 0.95.
- Where the five seeds disagree, I take the majority and say so.
- `docs/protocol.md` and `docs/archives/` were not among my materials, so I worked from the instructions given to me.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| fig1b-performance | reproduced | 61.3, 28.2, 8.5 and 2.0% are all within tolerance. This is reading (b), kept trials. |
| behaviour-no-learning | reproduced | F(1, 4243) = 1.42, p = 0.23; logit p = 0.235. It uses 1415 trials, against the paper's 1469. |
| behaviour-no-position-effect | blocked (data_missing) | The archive has no item position or identity (section 4). |
| figs1-broadband-modulated | not_reproduced | At 2 SD, readings (a) and (c) give 0%. Reading (b) gives 90.3 and 94.4%, and MTG is outside 83 ± 8.3. The deposited flags match the paper, but they are not a test. |
| fig2a-lmfg-power | partially_reproduced | Beta falls in 2100-3400 ms. High gamma has no cluster (47.8 against a threshold of 76.2). |
| fig2b-single-trial-bursts | reproduced | The lowest mean rate in any cell is 0.03 bursts/s. Median durations are about 35 and 175 ms. |
| figs3-lmfg-delay-rate | reproduced | 1.74 and 0.038 bursts/s; all readings are within tolerance. |
| fig2c-lmfg-burst-rate | partially_reproduced | Beta falls in the delay only (4500-5400 ms). High gamma has no cluster. |
| figs4a-rmfg-power | partially_reproduced | Beta falls in encoding, but the cluster runs to 2700 ms. Its only window wholly in the delay is 2500-2700 ms. |
| figs4c-rmfg-burst-rate | reproduced | No cluster under any variant. |
| fig2d-lmfg-anticorrelation | partially_reproduced | r = -0.047 (T-a) and -0.057 (T-b), with 9 of 12 channels negative. The paper's own burst code matches (B2). |
| figs4d-rmfg-anticorrelation | partially_reproduced | r = -0.016, with 8 of 14 channels negative. The paper's own burst code matches (B2). |
| figs5-short-window-correlations | reproduced | 88% of windows have both a positive and a negative channel. |
| fig3a-rmtg-power | partially_reproduced | High gamma falls in 1500-2700 ms, which spills 200 ms into the delay. Beta has none. |
| fig3c-rmtg-beta-burst-rate | reproduced, borderline | The delay cluster is robust. The encoding cluster (17.1 against 17.4) passes in 3 of 5 seeds; the main seed alone gives partial. |
| figs3-rmtg-delay-rate | reproduced | 0.72 and 0.19 bursts/s. |
| figs6c-lmtg-beta-late-delay | not_reproduced | The 5600-6300 ms cluster (13.8) is below threshold (17.7) in all seeds. It appears only under N-b. |
| figs6a-lmtg-power | reproduced | No cluster under any variant. |
| fig3d-rmtg-anticorrelation | reproduced | T-a gives -0.040 with 24 of 30 channels. Time shifts reach this r in 0 to 2% of cases. |
| figs6d-lmtg-anticorrelation | reproduced (values only) | r = -0.008 with 12 of 15 channels. Only 7 are negative, and 30 to 43% of time shifts do as well. |
| fig4a-lmfg-gamma-performance | not_reproduced | Largest cluster 13.4 against 32.6; none in any seed. |
| fig4a-lmfg-beta-performance | not_reproduced | Largest cluster 9.0 against 28.9. |
| fig4a-rmtg-beta-performance | not_reproduced | Largest cluster 16.1 against 22.8. |
| fig4b-lmfg-period-averages | not_reproduced | Every coding gives at least one p < 0.05 (adopted coding: beta period p = 0.036). |
| fig4b-rmtg-beta-period | partially_reproduced | The period effect holds. G-a (F, incorrect) gives reproduced and G-b adds a performance effect (p = 0.038). The criterion asks for the outcome both give (B1). |
| figs7a-raw-rate-performance | partially_reproduced | Both RMTG performance effects hold with the right signs. LMFG is not quiet under any coding. |
| figs7a-rmfg-lmtg-raw-rate | partially_reproduced | RMFG beta performance and LMTG gamma period hold. LMTG beta period does not (p = 0.09). |
| figs7bc-lmtg-gamma-incorrect | partially_reproduced | One cluster, 750-1400 ms, in 4 of 5 seeds. None in the delay. |
| figs3-trial-by-trial-glme | partially_reproduced | A main effect and an RMTG post-hoc test hold. The LMFG gamma F to D test has p ≥ 0.06 in all four readings. |
| figs16-scales-with-number-correct | reproduced (weak) | Both differences are positive and shrink. The shrinkage has p = 0.21 and 0.08. |
| figs8b-parallel-dynamics | reproduced | r = +0.63 and +0.23, and no time shift reaches either. It rests on the claims file's assumed measure. |
| fig5a-dpli-correct | not_reproduced | No cluster with the wrapped phase difference. The raw difference gives one (B3). |
| fig5a-dpli-incorrect | not_reproduced | As above. |
| fig5b-pbc-delay-raw | reproduced | 0.0109 rises to 0.0235, Tukey p = 9e-5 (see B4). |
| fig5c-pbc-top-down | reproduced | Positive clusters in encoding and delay in all variants (see B4). |
| fig5c-pbc-bottom-up | not_reproduced | A negative cluster, 4600-5400 ms, in all seeds. It is absent only with order 6 and toolbox edges. |
| figs18-pbc-by-patient | partially_reproduced | P6 holds. MU7 is absent, so partial is the ceiling. |
| fig5d-nonuniform-pairs | reproduced | 12.88% under reading (b). The plain Bonferroni reading (a) gives 40%. |
| fig5d-preferred-phase | reproduced (weak) | Under (b) the modes are 40/20 and -20/80. Under (a) neither direction matches. The first-mode excess (0.0045) is about one SEM (0.0044, 7 pairs). |
| figs9-pbc-performance | reproduced | Delay clusters under both baselines, in all seeds, and with one value per pair. |
| figs9-pbc-bottom-up-performance | reproduced, fragile | It holds in 4 of 5 seeds under (a) and 3 of 5 under (b), but not with the main seed. It never holds with one value per pair. |
| figs10-pbc-other-rois | partially_reproduced | LMFG-LMTG holds. Within LMTG passes with the main seed only (9.0 against 8.1) and fails in the other four. |
| figs11-top-pbc-performance | partially_reproduced | Three of the four ranking and baseline combinations are partial. Only (a) with 200-800 ms gives all three (see B5). |
| figs12-mutual-information | reproduced (weak) | Both estimators show no effect under the adopted coding. Under G-b, performance has p = 0.0009 and 0.0001 (B6). |
| figs13-ppl-frontotemporal | reproduced | Both parts hold in all variants. The effect against fixation comes mainly from P1. |
| figs13-plv-rmtg | reproduced | Holds for 166 ordered and 83 distinct pairs. |
| figs14a-missouri-performance | reproduced | 76.5, 20.1, 3.2 and 0.2%; chi-squared p = 8e-15. |
| figs14c-missouri-burst-rates | reproduced | No cluster under any variant. |
| figs14c-rmtg-beta-rate-cohorts | reproduced | 0.043 and 0.039 in the delay. |
| figs15c-missouri-lmfg-anticorrelation | not_reproduced | r = -0.013, and only 4 of 11 channels are negative. Toolbox edges give 6 of 11, which would be partial (B2). |
| figs15c-missouri-mtg-anticorrelation | partially_reproduced | Both averages are negative, but the LMTG value does not match (-0.013 and -0.018 against -0.03). |
| figs15c-missouri-rmfg-positive | partially_reproduced | r = +0.046, with 4 of 6 channels positive. |
| figs14e-missouri-pbc | reproduced | No cluster in either direction. |
| figs17b-mu7-rmtg-beta | blocked (data_missing) | MU7 is not in the archive. |
| figs17c-mu7-pbc | blocked (data_missing) | Same. |
| mu7-performance | blocked (data_missing) | Same. |

**Blocked claims, checked in the archive (part 4)**
- I listed snapshots 1.0.0 (103 files) and 1.0.1 (117 files) through the API. These are the only two snapshots.
- Neither has an MU7 file, and the README says 13 subjects. No part of the three MU7 claims can be tested.
- The performance tables hold only `channel, perf1, perf2, perf3`. The README says these mark whether each presented stimulus was selected, and it gives neither position nor identity. There are no events files.
- The position claim therefore cannot be tested. An effect of column number would test something else, because no file says what the column order means.

## B. Problems

1. **[affects a conclusion]** Cell 93, `by_coding`. The fig4b-rmtg-beta-period criterion says "Run under G-a and G-b; the outcome is the one both give". The notebook prints the outcome of one adopted coding ("reproduced") although G-b gives "partially reproduced".

2. **[affects a conclusion]** `detect_bursts(edge=False)`, cells 57 to 71.
   - The paper's toolbox never applies the duration test to runs cut by the trial's edge. I confirmed this in `bursts.py` at bc43e00. The notebook tests those runs, following the Methods, and discloses it.
   - The notebook prints the toolbox variants but does not count them in the outcome. This detail decides three claims.
   - With the paper's own order 6 code, reading T-a K-a V-b matches all four Utah ROIs: -0.080 (9), -0.025 (11), -0.041 (24) and -0.009 (13).
   - fig2d and figs4d would then be reproduced, and figs15c-missouri-lmfg partial. The conclusion should say these depend on edge handling.

3. **[affects a conclusion]** Cells 102 to 107. The dPLI outcome depends entirely on the wrapping assumption.
   - I find the assumption reasonable. It is the definition the paper cites, and the paper's code carries the comment "phase = without unwrapping", so the unwrapping looks unintended.
   - The conclusion must say that the paper's code does reproduce both claims.
   - The notebook handles the GLMEs the opposite way, choosing the coding that best fits the paper's printed values. That difference should be explained.

4. **[affects a conclusion]** Cell 112. PBC against fixation is confounded with burst count.
   - Phases paired with bursts from *other* trials give the same rise (0.0107 to 0.0241, observed 0.0109 to 0.0235). Observed less mismatched has no cluster in any seed.
   - Burst samples per ms fall from 3.28 to 2.26. In my synthetic test, PBC of random phases rises as counts fall.
   - The numerical claims fig5b and fig5c-top-down reproduce, but they are not evidence of trial-specific coupling.
   - The same control was not run for figs18, figs10 or the correct-against-incorrect PBC claims.

5. **[affects a conclusion]** Cell 130, figs11.
   - Channels are chosen by their correct-trial PBC and then tested for correct above incorrect, which is circular. No selection control was run.
   - The rows are pseudo-replicated. Within LMTG, 30 rows come from 3 channels, and 3 channels allow only 8 sign flips. The one-value-per-pair variant is switched off here.
   - The selected sets differ from Figure S11: RMTG has 3 subjects (figure: 2) and LMTG has 2 (figure: 1). The notebook prints its counts but does not compare them.
   - The cell prints four combinations and no single outcome.

6. **[affects a conclusion]** Cell 132, figs12. "Reproduced" holds only for some codings: 6 of 9 under estimator (a) and 2 of 9 under (b). Mean values are about 0.004 and 0.2 bits, against about 0.3 to 0.5 in Figure S12, so neither estimator is the paper's.

7. **[affects a conclusion]** `cluster_runs` and `judge`. Outcomes are taken from one seed with 1000 permutations.
   - Seeds differ for fig3c, figs7bc, figs10 and figs9-pbc-bottom-up-performance.
   - For figs10 and figs9-bottom-up the main seed is in a 1 of 5 minority; for fig3c it is in a 2 of 5 minority.
   - For n = 12 to 15, all 4096 to 32768 sign flips could be enumerated, which would remove the question for the fixation tests.

8. **[does not affect a conclusion]** Cell 19. The GLME coding is chosen by fit to 16 printed F values, some of which are claims under test. The notebook admits this. The gap from the correct-reference codings is large (0.23 against at least 1.12), and the runner-up (E, incorrect) gives the same outcomes.

9. **[does not affect a conclusion]** Cell 103 says scipy's mode "phase" unwraps "over time". It unwraps over frequency, which I confirmed numerically. The notebook calls scipy directly, so its results stand.

10. **[does not affect a conclusion]** Cells 57 to 71. The count of channels with p < 0.05 carries little information, since 73 to 84% of time-shifted channels also pass. Only RMTG (fig3d) has a mean r beyond its shift reference. This should accompany every correlation outcome.

11. **[does not affect a conclusion]** Cell 124. Trial counts (80.3 and 29.3) match the supplement (80.35 and 29.3), but the notebook gets 2.36 partitions per pair and the supplement says "~5". Neither the notebook nor the claims file notes this.

12. **[does not affect a conclusion]** Cell 9. Seven channels have coordinates in the hemisphere opposite to their label. The exclusion check was run only for fig5c-top-down, not for the RMTG or Missouri claims.

13. **[does not affect a conclusion]** Cells 23 and 27. Reading (a), all trials performed, cannot be run from this deposit, and the cells do not say so. Cell 27 also lacks the criterion's "partially reproduced" branch.

**Claims file against the paper.** I found no misreading that changes an outcome. Two gaps: it does not address bursts cut by the trial's edge (B2), and it gives no rule for when G-a and G-b disagree (B1).

**Helper checks on synthetic data**
- These agree with scipy or statsmodels: `spearman_rows`, `tukey`, `t_flipped` and `glme` (both codings).
- `largest_1d` equals `largest`.
- `detect_bursts`, `bursts_per_s`, `pbc`, `dpli` (wrapped) and `mi_bits` recover known inputs.
- No units error found.

## C. What I could not check

- **Loading and numerical results on the real data.** I did not download the recordings or re-run the notebook. Cells 3 to 5 support the loading.
- **Borderline cluster tests (B7).** Exact enumeration, or at least 10,000 permutations with p-values per cluster, for fig3c, figs7bc, figs10 and figs9-bottom-up would settle them.
- **Whether the other PBC claims exceed the count bias.** The mismatched-trial reference for figs18, figs10, figs9 and figs11 would show it.
- **Whether figs11 survives its selection.** This needs selection on half of the correct trials with testing on the other half, plus one value per channel.
- **Why figs1 fails.** The per-channel ratio of stimulus change to SD, with the first and last 50 ms of fixation excluded, would show whether filter edge transients inflate the SD.
- **Main Figures 1 to 5.** Their images are not in `paper/`, so I could not compare cluster positions there.
