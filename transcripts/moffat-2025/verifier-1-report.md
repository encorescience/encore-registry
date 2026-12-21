# Verifier report, round 1: Moffat & Cross (2025), OSF:wh2m3

The claims file lists 16 claims and the notebook marks all 16 as tested; none is blocked. I find 15 reproduced and 1 partially reproduced. Three of the 15 rest on readings that sit at the edge of the criterion: body-competence-empathy-negative, recognition-none and brain-aggregated-ipl-trends (see B1–B3).

I could not run the helper's model fits myself because numpy isn't installed here. I checked the HPD function and the Table 1 trend rule with a plain-Python copy of the code, and checked the rest against the notebook's outputs.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| sample-descriptives | reproduced | Cell 16: 43 participants. Means 67.9, 58.8, 85.0 (on trials or on videos), 0.0601 and 17.09; SD of estimation error 19.53. All are within tolerance. |
| underestimation-both-conditions | reproduced | Cells 20–21: performed 14.36 [12.05, 16.75], unknown 19.06 [16.74, 21.41], with the deposited fit's priors. It holds under every prior and row reading that converged. |
| less-underestimation-performed | reproduced | Cell 23: contrast −4.70 [−5.90, −3.53] against the paper's −4.72 [−5.93, −3.55]. The HPD is below 0 under every reading. |
| body-competence-empathy-negative | reproduced | Cell 25: −2.25 [−4.44, −0.10] and −2.26 [−4.39, −0.03] with the deposited fit's priors. It also holds with the script's behavioural priors (−4.23 and −4.09, HPDs well below 0). It fails under the claims file's own prior readings (brms defaults; normal(0, SD of the outcome)). With the deposited priors, empathy's upper bound sits at 0, and one seed of five gives +0.01. |
| self-esteem-autistic-trends | reproduced | Cell 27: 1.75 [−0.54, 3.94] and 1.63 [−0.69, 4.13]. It holds under the deposited, default and SD-of-outcome priors. The trend rule behaves as the claims file predicts (O2). |
| extraversion-body-perception-none | reproduced | Cell 29: with default priors, −4.60 to 4.66 and −2.71 to 5.87. Both HPDs include 0 under every reading. |
| trait-slopes-no-condition-difference | reproduced | Cell 31: with default priors on trials, all six contrast HPDs include 0 on every seed. The one exception is SD-of-outcome priors on means rows (−1.27 [−2.74, −0.00]), which is not the criterion's prior. |
| enjoyment-negative | reproduced | Cell 34: reading (a), the script's model: slope −0.404 [−0.445, −0.363], contrast 0.052 [−0.012, 0.113]. Under reading (b) the contrast excludes 0 (0.065 [0.004, 0.130]), so the result depends on the model reading. |
| complexity-negative | reproduced | Cell 36: script reading −35.70 [−54.65, −16.48], contrast 12.70 [−5.95, 31.02]. With raw entropy under the O1 priors the slope is −145 or −81, outside tolerance (partial). Every z-scored reading is reproduced. |
| recognition-none | reproduced (contested) | Cell 39: the script's test (per-condition rate, `sigma ~ Condition`, script priors) gives −2.89 [−10.45, 4.82] against −2.96 [−10.60, 4.77]. With default priors the same predictor gives −1.12 [−9.6, 7.7], also including 0. Under the criterion's literal rule the outcome would be not reproduced (see B1). |
| brain-aggregated-ipl-trends | reproduced | Cell 44: LIPL −0.085 [−0.189, 0.017], RIPL −0.104 [−0.210, 0.006], no ROI substantial; both are trends under readings a, b and c. The RIPL upper bound is 0.000 to 0.006 across seeds and exactly 0 at 4×1000 draws (cell 43 gives not_reproduced there). |
| brain-performed-negative | reproduced | Cell 46: LIFG, LSTG, RMC and RIPL HPDs are below 0 on all 5 seeds. The trend ROIs under rule a are exactly LPMC, LMC, LIPL and RMFG, as the paper says. |
| brain-unknown-none | reproduced | Cell 48: all 12 HPDs include 0 on all seeds, and in 47 of the 48 reading combinations. |
| brain-contrast-performed-unknown | reproduced | Cell 50: −0.212, −0.167, −0.210 and −0.145, all HPDs below 0 and the other eight including 0. This matches Table 1 to two decimals. |
| brain-inverted-responses | reproduced | Cell 52: predictions at the largest error are −4.2 to −4.9, all with HPDs below 0. At zero error they are −0.33 to 2.49, all with intervals including 0, in all four ROIs. The anchor points are the reader's choice, as the claims file says. |
| body-competence-moderation | partially_reproduced | Cells 54–55, script reading: +1 SD slopes are below 0 for LIFG, LSTG and RIPL, but RMC's +1 SD upper bound is +0.014 to 0.018. LIFG's slope at the mean also excludes 0 ([−0.28, −0.01]), so the pattern holds in only 2 of 4 ROIs. The other readings also give partial or not reproduced. |

## B. Problems

1. **[affects a conclusion]** Cell 38, the "nearest −2.96" selection for recognition-none. The criterion fixes brms default priors and picks the reading nearest −2.96. The notebook also searches over priors, and so picks the script priors.
   - Under default priors, the nearest reading is "said performed" per trial in model 2, at −3.96 [−6.80, −1.17] (distance 1.00). The script's rate predictor with default priors is further away, at −1.12 (distance 1.84). The nearest reading's HPD excludes 0, so the literal criterion gives not reproduced.
   - I report reproduced because the script settles the predictor, and that predictor includes 0 under both priors.
   - The absence holds only when recognition is aggregated to a per-participant rate; at the trial level, "said performed" is substantially associated with estimation error.
   - The 8000-draw seed check was run only with the script priors, not with the default priors the criterion names.

2. **[does not affect a conclusion]** Cells 13, 18 and 25: the trait results rest on the deposited fit's priors.
   - The deposited trait model used the fNIRS priors: normal(0, 2) on slopes, normal(0, 7) on the intercept and normal(0, 0.5) on sigma, for an outcome whose SD is about 20.
   - The refit agrees with the deposited fit: sigma 12.91 and performed-condition slopes −2.66, −2.12, 1.68, 1.70 in both.
   - The paper's slope sizes and its near-zero HPD bounds therefore come from the prior. With the script's intended behavioural priors the slopes roughly double, and self-esteem's HPD excludes 0 (0.63 to 6.22).
   - Outcomes stand under the "a reading" rule, but the notebook should say plainly that body-competence-empathy-negative fails under both of the claims file's O1 readings.

3. **[does not affect a conclusion]** Cells 25, 43 and 44: results sit on Monte Carlo boundaries.
   - Empathy's upper bound (main reading) is between −0.09 and +0.01 across the five seeds.
   - RIPL's aggregated upper bound is between −0.001 and 0.006 depending on the number of draws.
   - Outcomes on these claims can flip with the seed. The notebook prints each seed but never states how many of the five agree.

4. **[does not affect a conclusion]** Cell 41, `BRAIN_FORMULA`: the brain model formula.
   - The notebook uses only the script's formula, which interacts recognition and enjoyment with condition. The criterion's formula, from the paper's Results, has them as main effects, and the notebook never fits it.
   - The Table 1 contrasts are matched to two decimals, so the script formula is evidently what the paper used. The criterion's formula is still untested, and the body-competence readings (a) and (b) are built on the script formula too.

5. **[does not affect a conclusion]** Cell 36: the complexity slope.
   - The paper's −35.6 is a prior-shrunk value: a normal(0, 10) prior on a raw-entropy slope that is about −145 when unpenalised. The notebook shows this but never says it.
   - The claims file's argument that −35.6 must be in raw units is right. The value itself is prior-driven.

6. **[does not affect a conclusion]** Cells 10 and 12: two dataset findings are left unconnected.
   - The 11 participants with missing trials are probably the 11 whose `performed_rate` disagrees with the trial `Accuracy` column; the rates are multiples of 1/20, so they look as if they were computed over 20 trials. The notebook does not cross-check the two lists.
   - The data have no recorded reason for the missing trials.

7. **[does not affect a conclusion]** `synchrony.rds_priors`: it pulls prior strings out of the whole `.rds` file by regex, so it cannot tell which parameter each prior belongs to. The sigma and slope agreement in cell 14 confirms the assignment for the trait model only.

8. **[does not affect a conclusion]** `trait_fit`: the variable `kind` is assigned and never used.

On the helper itself:
- My plain-Python copy of `hpd` gives [−1.93, 1.99] for N(0,1) and [0, 2.98] for Exp(1), as coda's method should.
- The overlap rule (`summary.trend_a`) classifies the paper's Table 1 intervals as expected: LIPL and RIPL aggregated and LMC contrast are trends, and autistic traits (17%) is not.
- The emmeans reference grid, centred intercept, brms default priors and pairs order all match brms/emmeans conventions on reading.

## C. What I could not check

- **Analysis.Rmd.** It is not in my materials, so I cannot confirm the formulas, priors, the bcq z-scoring and four-ROI subset in `dif_bcq`, or the recognition variable in `rec_m1`.
  - Output that would settle it: print the script's model calls and prior blocks verbatim in the notebook.
- **Brain-model refits against the authors' fits.** The deposited-draw comparison in cell 14 covers only `beh_m1`.
  - Output that would settle it: the same comparison of posterior means for `dif_m1`, `dif_bcq`, `rec_m1`, `enj_m1` and `pred_m1`.
- **The brain model under the paper's printed formula.** This is the main-effects covariate version (B4).
  - Output that would settle it: one 8000-draw fit with that formula, with the aggregated, performed, unknown and contrast slopes.
- **recognition-none under the criterion's default priors.** There is no 8000-draw multi-seed run with default priors for the rate predictor or the "said performed" predictor.
  - Output that would settle it: the five-seed check for both.
- **Seed agreement on the boundary claims** (B3).
  - Output that would settle it: the share of seeds meeting the criterion for empathy and RIPL.
- **Blocked claims.** There are none, so I did not need to query the archive myself. Cell 3 shows the live OSF listing: 27 files, all at version 1, with SHA-256 hashes matching for every file read.
- **Chance levels.** The paper states none for any selection, so there was nothing to compare.
