**A. Outcomes (22 claims, all from the claims file)**

| Claim | Outcome | Reason |
|---|---|---|
| sample-inclusion | reproduced | Cell 16: from the flag, 36/39/21 included and 7/15/14 failing. A recount from trials C1A–C4A agrees for every subject. |
| sample-demographics | reproduced | Cell 18: 13/18/9 females; children's mean age is 30.39 months (SD 3.6). Dog and pig ages are not in the table (cell 10), so they are not testable, as the criterion allows. |
| follow-full-null | reproduced | Cell 22: χ²(11) = 59.72, p = 1e-8. The full model's logLik equals the script's (−1408.377). |
| follow-no-informant-effect | reproduced | Cell 24: the four informant tests give p = 0.509, 0.122, 0.718 and 0.674. None is below 0.05. |
| follow-species-action-interaction | reproduced | Cell 24: χ² = 14.76 and 14.64, both inside tolerance, p < 0.001. |
| follow-decline-per-species | reproduced | Cell 26 (full model): slopes −1.215 (p < 0.001), −0.297 (p = 0.032) and −0.269 (p = 0.053), all inside tolerance. |
| follow-decline-species-contrasts | reproduced | Cell 26: 0.919, −0.947 and −0.028. Tukey p is < 0.001, < 0.001 and 0.988. |
| follow-dogs-pigs-level | reproduced | Cell 28: 0.909 for dogs and 0.576 for pigs. |
| follow-sound-chance | reproduced | Cell 29, action 1: the 95% intervals are 0.385–0.582 for children and 0.395–0.603 for pigs, both containing 0.5. Dogs' interval is 0.827–0.914. Dogs exceed 0.75 under both readings (model 0.877, raw 0.810). The chance level is 0.5, the same in the paper and the notebook. |
| first-follow-full-null | reproduced | Cell 33: χ²(11) = 33.44, p = 4e-4. All four first-trial logLiks equal the script's (cell 31). |
| first-follow-no-informant-effect | reproduced | Cell 35: the five tests give p from 0.067 to 0.864. None is below 0.05. |
| first-follow-action-decline | reproduced | Cell 35: b = −0.438 and χ²(1) = 7.85, p = 0.005. |
| first-follow-species | reproduced | Cells 35 and 36: χ² = 16.67. Contrasts are 0.79, 1.83 and 1.04, with Tukey p of 0.019, < 0.001 and 0.023. The order is dogs > children > pigs. |
| latency-full-null | reproduced | Cell 40, reading (a): χ²(11) = 17.50, p = 0.094. The full logLik equals the script's (−2468.059 vs −2468.060), which identifies the trials. Reading (b) gives p = 0.037, but its data do not match the script's. χ² is 0.03 outside tolerance; the criterion only reports χ². |
| latency-peeking | reproduced | Cell 42, reading (a): b = 0.801 (SE 0.102) and F(1, 4.08) = 50.77, p = 0.002. |
| peeking-counts | reproduced | Cell 44, reading (a): 111 trials (27/39 dogs), 25 trials (13/21 pigs), 1 child trial, 43.8% with the Unreliable informant. |
| first-latency-full-null | reproduced | Cell 48: χ² = 38.87, inside 36.90 ± 3.69, p < 0.001. With the script's null logLik (−503.446), χ² would be exactly 36.90. |
| first-latency-no-informant-effect | reproduced | Cell 50: every p is ≥ 0.134. |
| first-latency-species | partially_reproduced | Cells 50 and 51 match on the species F (36.3) and the three estimates (−0.465, −0.870, −0.405), and both dogs contrasts are significant. The children vs pigs contrast gives p = 0.040 where the criterion needs ≥ 0.05. That p comes from a faulty `kenward_roger` (problem 1), so this part is unresolved, not refuted. |
| transfer-no-preference | reproduced | Cell 53: χ²(5) = 0.77, inside 0.78 ± 0.078, p = 0.979. |
| transfer-reliable-rate | reproduced | Cell 55: 343/689 = 0.4978 of trials and 88 subjects. Reliable > 80%: 1 dog, 2 children, 1 pig. Unreliable > 80%: 1 dog, 3 children. |
| coding-reliability | blocked (data_missing) | I listed the archive through the OSF API: 10 files, no components, no wiki. There is no second-rater coding file, and the trial table has one row per subject and trial (cell 57). No part can be tested from the readable files. |

**B. Problems**

1. **[affects a conclusion]** `mixed.kenward_roger`: the line `Qij = SiX.T @ G[i] @ H[j] @ X` computes X′Σ⁻¹GᵢΣ⁻¹GⱼX. The comment says X′Σ⁻¹GᵢΣ⁻¹GⱼΣ⁻¹X; it should end `@ SiX`.
   - I tested it on a synthetic random-intercept model (8 groups × 5).
   - **As written:** the result changes with the scale of σ². At σ² = 1 and 4 it gives NaN SEs and negative df. At σ² = 0.25 the SEs are 4% off.
   - **With the fix:** it is scale-invariant and gives the expected df (≈ 6 between groups, ≈ 31.6 within).
   - **Effect:** the Kenward-Roger SEs, df and Tukey p in cell 51 are invalid. This is the component of first-latency-species that fails.
2. **[does not affect a conclusion]** `mixed.fit_lmm`, cell 46: the first-trial latency null reaches logLik −504.433, below the script's −503.446, so the optimiser stopped short. This inflates χ² (38.87 instead of 36.90); it is still inside tolerance.
3. **[does not affect a conclusion]** Cell 50: the REML fits of the reduced models disagree with the script in places.
   - informant × action: denominator df 180.6 vs 92.2.
   - Main-effects model, informant: F 0.236 vs 0.077.
   - Main-effects model, species: denominator df 95 vs 24.
   - No REML logLiks are printed, so it is unknown which fit is the better optimum. All p-values stay on the same side of 0.05.
4. **[does not affect a conclusion]** Cell 40: the notebook says lme4's null "stopped short". That holds only because the full logLik matches exactly. It still makes the χ² 0.03 out of tolerance; the criterion does not use χ² for the outcome.
5. **[does not affect a conclusion]** Cell 18 / `ared.subjects`: only age_y, age_m and age_d were checked for dog and pig ages. The other 109 columns are not listed, so an age stored under another name cannot be ruled out.
6. **[does not affect a conclusion]** Claims file: I found no misreading of the paper. Using 0.5 as chance in follow-sound-chance matches the two-choice design and the Figure 3 legend.

**C. What I could not check**

- **The fixed Kenward-Roger function on the real model.** I could not run it: there is no JAX or R here, and I may not re-run the notebook. To decide first-latency-species, the notebook would need cell 51 re-run with `kenward_roger` fixed, printing SE, df and Tukey p for children vs pigs.
- **Which REML optimum is better (problem 3).** I would need the REML logLik of `r_full`, `r_red1` and `r_red2` printed next to the script's values.
- **The R workspace (.RData, 72 MB).** The notebook could not parse it, and I did not download it. It might hold `ared.c1`, `first_exposures`, ages or rater data. A printed list of its object names, for example from a raw parse of the object table, would settle whether coding-reliability and the dog and pig ages are blocked.
- **Whether the data's columns hold dog or pig ages under another name.** The full column list (`df.columns`) would settle this.
- **Whether the GLMM covariance matches lme4's.** I could not test it directly (the Hessian with variances at 0 excluded, in `fit_glmm`). The SEs printed in cells 26 and 36 match the paper to within 0.01, which suggests it does.
