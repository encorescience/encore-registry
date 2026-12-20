I checked and corrected the claims file, and it is ready for an attempt. Nothing is committed or pushed.

**Checker result:** `claims/crandall-2026.yaml: 23 claims, 23 quotes, 18 statistical values, 0 problems`. Before my edits it read 20 claims, 20 quotes, 14 statistical values, 0 problems.

**Changes, by claim**
- **fig4-nominal-bp-prediction:** the tolerances on the Bland-Altman mean errors were 0.003 and 0.045 mm Hg, but the criterion judges them within 0.5 mm Hg and gives a reason. The tolerances are now 0.5 so the two agree.
- **fig4-nominal-velocity-prediction:** the criterion took the 1.75 cm/s profile error as a maximum over all test periods. Supplementary Discussion 8.3.2.4 says it is a maximum over time snapshots of one period, and the Fig. 4 legend places the profiles at the inlet. The criterion now says this. It names which period as open, with two readings (every period, or the median period), and states the remaining choices as assumptions.
- **fig3e-resistance-parameters:** the statement said "arterial radius"; the paper says "arterial radius to length ratio". I corrected it and noted that the correlation test is an adaptation the outcome rests on.
- **fig2-hematocrit-mean-conductivity:** the criterion now says the outcome rests on the correlation adaptation.
- **fig4-biovar-aggregate:** the "partially reproduced" rule required SBP r2 to beat DBP r2 by at least 0.2, a margin the paper never gives. It now uses the paper's own comparison: DBP r2 below the nominal model's 0.974 (Table 3).
- **biovar-per-parameter:** the "reproduced" rule accepted 12 of the 14 r2 values within tolerance, a count the paper does not give. It now requires all 14.
- **Added group1-bp-prediction:** the Group 1 healthy-cohort results (Table 3 and Supplementary Discussion 8.3.2.2) are a main finding and had no claim.
- **Added gsa-conductivity and gsa-resistance:** the global sensitivity analyses (Fig. 2d and 3d) are main Results findings and had no claim. Neither can be tested on this dataset.
- **Checked and unchanged:** the remaining quotes, sources, numbers and p-values match the paper, Table 3 and Supplementary Tables 1, 9, 10 and 12.

**Still open**
- **fig2 and fig3e** test a correlation across the single-parameter test sets. The paper used a local sensitivity analysis instead, which needs its forward model, and that code is not public.
- **Model settings:** the sPINN architecture and training settings (O3) and the baseline-model settings (O8) are not fully given, and the code is under patent. Every claim that trains a model therefore rests on assumptions.
- **Smaller findings without claims:** the longitudinal pilot, the ablation, the failure-mode analysis, the Wasserstein and noise comparison, and the FEM depth and tissue results. All rest on data that are not public.
