## A. Outcomes

The claims file has 18 claims: 17 tested and 1 blocked. My outcomes are 12 reproduced, 1 partially reproduced, 4 not reproduced and 1 blocked. No attempt record was supplied to compare against.

"Main reading" means the -0.5 inside the product, SD over trials, dB SL, and no fixed asymptote.

| Claim | Outcome | Reason |
|---|---|---|
| fig1c-labelled-line-invariant | reproduced (weak test) | Reading (a) holds at the claims file's reference of 70 dB: rho -0.77, p = 0.103 over 10 to 70 dB with the code's token rule (cell 50). SEM at 10 dB exceeds the reference (15.9 vs 5.0 us). See B3. |
| fig1d-rate-medial-bias | partially_reproduced | (1) and (2) hold for every seed over all simulated levels (cell 54). (3) fails in all 30 rows with the bootstrap SE of the RMS difference (about 2 deg against 2 SE of about 1.1). It passes only with the SEM of the curve. See B2. |
| training-criterion | blocked (data_missing) | All 10 deposited listeners have r >= 0.9 under every reading (cell 18). There are no matching files for the two failed listeners. |
| design-trial-count | reproduced | 10 listeners, 1100 trials each, 20 per cell, in both experiments. df is 10986 under O3 a and 10985 under O3 b (cell 16). |
| fig2c-exp1-medial-bias | reproduced | Score rises with ITD at every level. Folded score rises from 0.446 to 0.503, Spearman 1, for raw means and fits and for both ITD sets (cell 21). |
| exp1-nlme-variance | reproduced | 80.58% over trials against 80.6% (cell 25). |
| exp1-itd-slope | reproduced | 2.446, t 46.08 (cell 27). |
| exp1-intensity-laterality | reproduced | 0.0458, t 7.58, p = 3.7e-14 (cell 29). |
| exp1-audibility | not_reproduced | Equation 1 gives 0.116, t 4.60; 0 of 16 readings pass (cell 31). With a fixed asymptote or centred PTA the effect is not significant (p = 0.63 and 0.85). Only the PTA x intensity model gives the printed values. |
| exp1-no-intensity-slope | reproduced | 0.018, t 1.46, p = 0.14; p >= 0.05 in 16 of 16 readings (cell 33). |
| exp1-no-response-bias | not_reproduced (split) | p <= 0.0043 in all 16 readings, main 0.102, t 2.86 (cell 35). Centred or z-scored PTA, which O1 names as variants, gives p = 0.44. PTA x intensity gives p = 0.11. |
| fig2d-exp2-medial-bias | reproduced | Folded score rises from 0.460 to 0.515, Spearman 1, under all readings. The lowest ITD Spearman is 0.991 (cell 23). |
| exp2-nlme-variance | reproduced | 80.37% against 80.4% (cell 37). |
| exp2-response-bias | not_reproduced | Equation 1 gives +0.084, the opposite sign; 0 of 16 readings pass (cell 39). Centred PTA gives -0.667, t -21.8, outside both tolerances. PTA x intensity gives -0.594, t -19.28, but see B1. |
| exp2-itd-slope | reproduced | 2.567, t 46.22 (cell 41). |
| exp2-intensity-slope | reproduced (form-dependent) | 0.065, t 5.00, p = 5.9e-07 (cell 43). With Equation 1 to the letter, p = 0.31 to 0.33. |
| exp2-intensity-laterality | reproduced | 0.0433, t 7.09 (cell 45). |
| exp2-audibility | not_reproduced | Equation 1 gives 0.117, t 4.65; 0 of 16 readings pass (cell 47). It is not significant with centred PTA (p = 0.56). PTA x intensity gives 0.0056, t 3.30. |

For the four not-reproduced claims, the printed numbers do come out of the deposited data. They come from a model the paper does not describe, so any conclusion should state both facts.

## B. Problems

1. **[affects a conclusion]** Cells 8, 12–14, 35, 39: αx0 is not a stable measure of bias in models without a fixed asymptote.
   - βy0 is assumed to have zero mean but averages about 1.3. When its correlation with βx0 nears 1, αx0 shifts and the mean of βx0 compensates.
   - Cell 14 shows this for experiment 2: correlation 0.991, mean βx0 +0.685, and αx0 plus that mean is +0.091. Listeners cross zero at +22 us on average.
   - I simulated data with a true αx0 of +0.1. The centred-PTA fit gave values down to -0.66 with t = -21, in 5 of 6 simulated sets.
   - The printed -0.60 is therefore best read as a model artefact, not a leftward bias of 142 us. The positive midpoint does itself mean slightly leftward responses at 0 us (mean -0.085).

2. **[affects a conclusion]** Cells 53–54, `rate_summary`: part (3) of fig1d depends on which standard error is used.
   - The notebook's primary choice is the SEM of the curve over units. That includes between-unit spread common to both levels, so it is lenient for a difference between levels.
   - The criterion's "two bootstrap standard errors" of the RMS difference fits the notebook's "variant" better, and that fails everywhere.
   - The failure does not show real level dependence. In the Methods version every unit is saturated by 40 dB, so the remaining 1.5 to 3 deg is the random spontaneous rate. A noise-only expected RMS, as in cell 50, is missing.

3. **[affects a conclusion]** Cells 50–51, `owl_summary`: the "no trend" test for fig1c has little power.
   - With the code's levels only four points remain, so the smallest possible two-sided p is 0.083. Reading (a) cannot fail there, including in the five-seed table.
   - With six points, one matching rule does fail (rho -0.94, p = 0.017).
   - The RMS difference roughly doubles from high levels to 10 dB. The better evidence for equal means is that it tracks the RMS expected from sampling (19.1 against 17.3) and that slopes stay at 1.01 to 1.03.
   - Reading (b) also depends on the choice of standard error.

4. **[affects a conclusion]** Cells 7–11: placing the -0.5 inside the product is the author's assumption, not the printed equation.
   - It is stated and reasonable. The deposited script uses it, the printed form cannot go below -0.5 while 28 to 30% of responses do, and its log-likelihood is about 400 to 440 lower.
   - Under the printed form, every coefficient claim with a tolerance on its value fails.

5. **[affects a conclusion]** Cells 8, 35, 39: PTA scaling is part of O1, but centred and z-scored PTA are run only with the main reading.
   - They are left out of the "x of 16" counts. The "0 of 16" line in cell 35 therefore hides the split for exp1-no-response-bias.

6. **[does not affect a conclusion]** Cells 12–13: the PTA x intensity model is assembled by the author from commented-out code plus an added fixed αx0.
   - The match is very strong evidence of the tables' origin, but "matched to rounding" is slightly overstated. αy1 in experiment 2 has t = 7.092 against a printed 7.10.
   - The notebook does not print the script's model lines, so the reader cannot see what was added.

7. **[does not affect a conclusion]** Cell 0: the comparison with R's nlme is asserted without output. The near-exact match to the tables is good indirect support.
   - On synthetic data, `nlme` recovered the slope and intensity parameters with sensible standard errors. Five starting values of αx0 gave the same optimum each time.

8. **[does not affect a conclusion]** Cell 54: for the 10 dB grid, part (2) of fig1d fails for some seeds (3 of 5 with the Methods version, 1 of 5 with the code version). The very small p values over 1 dB steps come from many non-independent levels.

9. **[does not affect a conclusion]** Cell 18: one sensation file named TCW has the ID "TCY" inside. The notebook prints this without explaining it. It could be a mislabel or an eleventh listener, but it holds no matching data either way.

I found no place where the claims file misreads the supplied text. No leakage or unit errors were found, and the trial data were checked against the raw runs (200 of 200 blocks in each experiment). The Dryad API confirms a single file with the size and MD5 the notebook states, so no other deposited file could hold the failed listeners.

## C. What I could not check

- **Equation 1 as printed.** It is missing from the supplied text, so I relied on the claims file's transcription.
- **The deposited R and Matlab code.** Only a few lines are shown. Printing the full R script and the decoder and token-selection parts of the Matlab files would allow a check of the script's form, the PTA normalization and the model ports.
- **Contents of the inner zips.** The API lists only the outer file. A full file listing would confirm that no matching file from an excluded listener exists; cell 18 shows only counts and IDs.
- **Agreement with R.** An R nlme table for the main and PTA x intensity models would settle it.
- **Whether the real-data fits are global optima.** I tested this only on synthetic data. Log-likelihoods from several `start_x0` values would settle it, as would random-effect correlations for every reading.
- **The noise floor of the rate model.** The RMS difference with the spontaneous rate removed, or between two noise draws at the same level, would settle part (3) of fig1d.
- **Protocol and archive pages.** `docs/protocol.md` and `docs/archives/` were not among the supplied files, so I followed the task text.
