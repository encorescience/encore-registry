**Round 1 verifier report: Al Roumi et al. (2023), ds004483 and ds004482**

The claims file holds 54 claims. The notebook tests 34 and blocks 20. I agree with all 34 grades printed in the notebook. Several rest on one seed or one reading (section B).

## A. Outcomes

"Seeds" means the claim's seed, then +1000 to +4000.

| Claim | My outcome | Reason |
|---|---|---|
| fig6a-gfp-habituation | reproduced | Positive cluster at 116–176 ms, p 0.0046. It holds for all seeds and with the 0.1 Hz filter. |
| fig6a-gfp-standard-no-effect | reproduced | No cluster; smallest p 0.59. Mean r at 108–208 ms is 0.024. |
| fig6a-gfp-deviant | reproduced | Negative clusters at 104–328 and 360–600 ms, both p 0.0002, cover both windows. |
| fig6b-regression-habituation | reproduced | Negative cluster 80–208 ms (p 0.001), positive 96–172 ms (p 0.027). Both signs hold for all seeds. |
| fig6b-regression-standard | reproduced, fragile | Both signs at the claim's seed (p 0.010 and 0.023). Seed +1000 finds no cluster and two others find one sign. The 0.1 Hz variant finds both. |
| fig6b-regression-deviant | reproduced, fragile | Negative cluster is robust. The positive one (p 0.0098) appears in 2 of 5 seeds and with the 0.1 Hz filter. |
| fig6b-opposite-sign-deviants | reproduced | t-map correlations are −0.88 (habituation) and −0.74 (standard). Signs are opposite on the most-shared sensors; 4 of 5 seeds agree. |
| fig6b-sources-temporal-precentral | blocked: data_missing | ds004483 has no T1 images, surfaces or derivatives (checked through the API). |
| fig6s1-gfp-deviant-minus-standard | reproduced | Negative clusters with p 0.0002 under both readings and all seeds. |
| fig6s1-regression-deviant-minus-standard | reproduced | At least two clusters under both readings and all seeds; overlaps 120–352 ms. |
| fig6s2-complexity-controlled-habituation | partially_reproduced | Negative cluster only (p 0.0054). The best positive cluster has p 0.14. |
| fig6s2-complexity-controlled-standard | reproduced, very fragile | Positive p is 0.0482 and negative 0.017. Two seeds find nothing, two find one sign, and the 0.1 Hz variant finds only the negative. |
| fig6s2-complexity-controlled-deviant | reproduced, fragile | Both signs at the claim's seed (positive p 0.0046) and at 0.1 Hz. The other four seeds find only the negative cluster. |
| fig6s3-complexity-on-residuals | partially_reproduced | Both signs for standard and deviant, negative only for habituation. Three other seeds give not_reproduced. |
| fig6s4-transition-regressor-latencies | reproduced by the letter, weak evidence | Reading (b) gives 76/164 and 80/168 ms, with surprise at 116 and 108 ms. The repetition part barely discriminates (B1). |
| fig7a-decoding-by-sequence | reproduced | 7 of 7 sequences agree. Two other seeds give 6 of 7, losing Pairs&Alt.1. |
| fig7a-early-peak-simple-sequences | reproduced | Peaks at 152 and 160 ms, the highest amplitudes, and the others are later. Seed +4000 fails because Alternate peaks at 168 ms. |
| fig7a-decoding-correlates-with-complexity | reproduced | Negative cluster at 84–544 ms, p 0.0002, all seeds. |
| fig7b-habituation-projection | reproduced | Positive clusters at 80–184 and 348–428 ms cover both windows for all seeds. |
| fig7b-delay-with-complexity | partially_reproduced, at the threshold | Reading (b) gives r 0.75, p 0.052. Three other seeds reach p < 0.05 (B4). |
| fig8a-individual-deviants | not_reproduced | At best 3 of 20 cells at the claim's seed and 7 of 20 at any seed; 15 are needed for partial. |
| fig8a-alternate-two-peaks | reproduced | Both peaks are above 0 at 4 of 4 positions with cleaned epochs, for all seeds. This is descriptive, with no test. |
| fig8a-chunk-number-violations | not_reproduced | Only Pairs position 14 is significant, and no Quadruplets position. |
| fig8a-pairsalt-nested-context | not_reproduced, seed-dependent | Only position 10 is significant (p 0.031–0.035). Other seeds range up to reproduced. |
| fig8a-habituation-deviant-like | not_reproduced | At most 1 of 3 parts holds under any main reading. The 0.1 Hz run meets 2 of 3 (B3). |
| fig8b-gat-by-sequence | reproduced | 7 of 7 agree; two other seeds give 6 of 7. |
| fig8b-gat-repeat-alternate-shape | partially_reproduced | The Repeat peak is at (184, 144) ms, so its training time is out of tolerance. The other two parts hold. |
| behav-detection-above-chance | reproduced | All 40 cells are above 0. The lowest d′ is 0.556 and t is 2.92, matching the paper (B5). |
| fig2a-dprime-complexity | reproduced | R² 0.952, slope −0.0923, intercept 3.386, F 159.4 (B5). |
| fig2a-rt-complexity | reproduced | R² 0.846, slope 17.39, intercept 475.4. |
| behav-false-alarms | reproduced | Count reading: F 2.18, slope 0.0375, intercept 1.570 (B5). |
| behav-surprise-and-complexity | reproduced | χ² is 4.33 for d′ and 12.28 for response time (paper 4.35 and 12.27). Complexity stays significant. |
| behav-quadratic-term | reproduced | 4 of 4 tests agree under every reading. |
| fig2b-lot-best-model | reproduced under maximum likelihood | LoT + surprise is lowest for both measures under maximum likelihood. Under restricted likelihood it is lowest for d′ in only one false-alarm reading (B6). |
| fig2b-surprise-improves-fit | not_reproduced | No allowed reading gives 12 of 12 positive gains; the best is 9 of 12 (B7). |
| fig2c-bracketing-lot, behav-bracketing-surprise | blocked: data_missing | Neither dataset's file list holds questionnaire or bracketing data. |
| All 17 fMRI claims, fig3a-habituation-positive-network to fig5b-math-rois-deviants | blocked; the reason too_large is not shown | The raw data are all deposited (B8). |

## B. Problems

1. **[affects a conclusion] Cell 42, `local_maxima`.** Any 4 ms ripple counts as a peak, and the curves have 11–16 maxima in 250 ms.
   - In my simulation, 88% of lightly smoothed noise curves had maxima within both repetition tolerances.
   - Only the surprise latency is informative. The claim's "only one peak" for surprise is not tested, and the notebook lists 13–16 maxima for it.
   - The weakness comes from the claims file's criterion. The largest repetition peak should be reported.

2. **[affects a conclusion] Seeds, `reduce_subject`.** Every MEG claim takes its ICA start from the seed of fig6a-gfp-habituation. The notebook says a claim's own seed decides, and discloses sharing only for the decoder folds.
   - ICA starts disagree badly in some participants: `ica_seed_r` is 0.03 for sub-18, 0.13 for sub-19 and 0.45 for sub-10.
   - The grades of fig6b-regression-standard, fig6b-regression-deviant, fig6s2-standard, fig6s2-deviant and fig6s3 change with the seed. ICA and permutation seeds move together, so the cause cannot be separated.

3. **[affects a conclusion] 0.1 Hz high-pass, cells 10 and 64.** The Methods give a 0.1 Hz hardware filter and the files show 0.03 Hz. The notebook calls the filtered run a reading but never grades it.
   - For fig8a-habituation-deviant-like it gives a habituation correlation of 0.205 (p 0.043) and a difference with p 0.004. That is 2 of 3 parts, or partially_reproduced.
   - Only one of the eight reading combinations is shown for it.
   - fig6s2-standard would drop to partial under it.
   - The claims file sets "no added filter" as the main reading, so I kept the main grades.

4. **[affects a conclusion] `switch_times`, fig7b-delay.** The criterion says "following minimum". The code takes the lowest value anywhere to about 552 ms, which can fall after the next sound. With p at 0.052, a local minimum could change the grade.

5. **[affects a conclusion] False-alarm reading, `READINGS` in `behaviour.py`.** The "every" reading counts all non-hit presses, including those in habituation and deviant trials, but divides by trials without a deviant. The criterion's wording is presses per trial without a deviant.
   - Under the strict wording, behav-detection-above-chance (0.778), fig2a-dprime (intercept 3.665) and behav-false-alarms would be partial.
   - I accept "every". The Methods count any press outside the interval as a false alarm, and it matches the paper's F 159.4, F 2.18 and d′ 0.556. It should be stated as the deciding choice.

6. **[affects a conclusion] fig2b-lot-best-model, cell 84.** The reading that matches the paper's printed AICs (587.9 and 3031.2) is restricted likelihood with "every" and a rate per sequence. There, LoT alone beats LoT + surprise for d′ (587.9 against 590.8). The "reproduced" grade therefore rests on maximum likelihood. That is the sounder choice for comparing fixed effects, but it is not the fit the paper appears to have used.

7. **[does not affect a conclusion] fig2b-surprise-improves-fit, cell 86.** The paper's numbers return (mean gain 18.48, LoT + surprise 582.9) only when models on 230 and 227 rows are compared and surprise is averaged over detected deviants. The Methods specify all deviants for d′. On equal rows the gain is 3.77, positive for 2 of 6 metrics. This is strong evidence of an invalid AIC comparison in the paper, though still an inference.

8. **[affects a conclusion] fMRI block, cells 87–88.** The notebook's own estimate is 7.4 core-hours, or 1.9 h on 4 cores, for 54.6 GB. The MEG run took 48 min on 25 GB.
   - The estimate leaves out TOPUP, normalisation and model fitting, so it is a lower bound. It still does not show the data are too large.
   - The stated obstacle, SPM12 and TOPUP, is a software limit, which fits "other" better.
   - BOLD, T1, AP/PA field maps, events and localizer are all present. The ROI claims, whose sphere centres are printed, look the most testable with substitute software, as a declared deviation.

9. **[does not affect a conclusion, as far as can be shown] Epoch loss, cell 11.** 15.7% of sounds are lost against the paper's 4.6%, and 73% for sub-15. The cleaning therefore differs from the authors'.
   - `rejection` finds the optimum of autoreject's score. On synthetic data the real `autoreject` stopped at stricter, slightly worse thresholds.
   - This could matter for the fragile cluster claims.

10. **[does not affect a conclusion] fig8a claims, cell 56.** Subtracting a baseline just before each deviant raises the count to 12–17 of 20. The failure therefore looks like slow drift in long epochs, not absent responses. The authors' filter step is unknown, and the write-up should say so.

11. **[does not affect a conclusion] Restored labels, `label_runs`.** Lost habituation labels, and the sequence of six runs without tables, are inferred. This is reasonable, and the fig6a and fig6b habituation results hold without those runs.

**Checks that passed on synthetic data:**
- `Mixed` agrees with statsmodels.
- `surprise` agrees with a brute-force version.
- `smooth` and `corr_complexity` are exact.
- `clusters_1d` gave 3% false positives over 60 null runs.
- `decode` gave 0.503 accuracy on noise, so I saw no leakage. It recovered an injected response at the right time in whole-sequence epochs.

I found no misreading of the paper in the claims file that changes a tested outcome.

## C. What I could not check

- **Real cleaning quality.** I did not re-run the data. Per-participant ICA maps, or results with a fixed ICA and varied permutation seeds, would separate the two sources of instability.
- **Effect of the rejection rule.** Key clusters re-run with the real `autoreject`, or with no rejection, would show it.
- **fig7b-delay.** The seven mean projection curves, with the chosen maximum and minimum marked, would settle B4.
- **fig6s4.** The coefficient curves and the latency of the largest repetition peak would settle B1.
- **fig8a claims under 0.1 Hz.** The full table for all readings, plus the chunk test, is missing.
- **Author's code and docs/protocol.md.** Neither was in my materials. I took statements marked "code" from the claims file, and could not check any size or time limit behind "too_large".
- **Figure-read details.** Cluster signs and figure windows rest on the claims file, as I had no figures.
