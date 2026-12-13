**A. Outcomes** (50 claims in `long-2026.yaml`; the notebook tests 49 and treats 1 as blocked)

| Claim | My outcome | Reason |
|---|---|---|
| dataset-groups-link | reproduced | All Fig. 1f animals are present (cell 16). AG sniff traces are 268/160/259/219 against 269/160/257/219, each within 1%. |
| fig1f-social-time-sex-by-genotype | reproduced | Interaction F(1,33)=37.85 raw and 32.89 log, both p<1e-5. MU<WT in females and MU>WT in males, Sidak p≤0.01 under every reading (cell 18). |
| fig1g-i-behaviors-sex-by-genotype | reproduced | All three interactions p≤0.0011 under every transform, with MU females below WT females. The AG rank F of 28.05 equals the paper's (cell 20). |
| fig1j-contact-breakdown | reproduced | Three-way p=0.0044 raw (paper 0.0045) and 0.0012 Box-Cox (cell 22). |
| fig1k-bout-initiation-no-interaction | reproduced | Three-way p=0.637 (paper 0.65). |
| fig1m-markov-ag-to-side-by-side | reproduced | F=14.20, Sidak-corrected permutation p 0.0096 to 0.0155 over five seeds. Female post hoc Sidak p=0.0043 with MU lower (cell 26). |
| fig1n-p-ag-sniff-female-activity-lower | partially_reproduced | AUC passes every condition. Peak has interaction p=0.017, but FWT vs FMU Sidak p=0.081 (cell 28). |
| fig1q-s-non-ag-sniff-no-difference | reproduced | Interaction p=0.64 for peak and for AUC (cell 30). |
| fig1-side-by-side-bouts-no-difference | reproduced | Interaction p≥0.80 and every post hoc ≥0.74 (cell 32). Counts 92/33/172/173 match Supp. Fig. 4q (94/33/172/172). |
| supp4e-k-mutant-males-no-strikes | reproduced | 0 of 9 MU males strike, against 6 of 11 WT. Binomial p=0.0008, Fisher p=0.014. The generalized Poisson GLM is degenerate (problem 7). |
| survival-auc-predicts-latency-wt-males | blocked (other: mixed-effects Cox not run) | The data are complete; only the model was not available. The notebook's vole-stratified Cox gives three-way p=0.46 to 0.80 under all four readings, against the paper's z=−3.03, p=0.0024 (Supplementary File 1, "Text Results Section"). |
| supp5-female-reunion-ag-investigation | reproduced | WT intro > reunion, Sidak p=0.0006. MU p=1.0. WT vs MU at reunion p=1.0 (cell 40). |
| supp5d-female-side-by-side-reunion | reproduced | Reunion is higher in WT (p=0.0075) and in MU (p=0.0039). |
| supp5c-female-stranger-ag-investigation | reproduced | WT lower at stranger, Sidak p=0.030; MU p=1.0. |
| supp5e-g-female-non-ag-activity-reunion | partially_reproduced | MU reunion > intro holds in both models. WT fails in both: AUC Sidak p=0.12 in the two-assay model and 0.21 in the three-assay model. |
| supp5h-q-female-activity-similar-after-bonding | reproduced | No WT vs MU comparison at reunion or stranger has corrected p<0.05 in either reading's model. The single p=0.048 comes from an extra two-assay variant that is outside the criterion. |
| supp6-female-mating-no-genotype-difference | not_reproduced | Under the criterion, side-by-side count GLM p=0.040 (cell 50). This is fragile: the paper did not test that count, and the GLM appears anti-conservative (problems 5 and 7). |
| supp6g-l-mounting-activity-decrease | partially_reproduced | Mean z is below 0 for both kinds of mount. The "deeper for intromission" result rests on a split that yields 245 intromission traces against the paper's 42 (problem 4). |
| supp6m-x-female-mating-side-by-side-activity | reproduced | Side-by-side: MU higher, p=0.044 for peak and 0.015 for AUC. The other behaviors have p>0.5. Counts 224/180 equal the paper's. |
| fig2b-female-partner-preference | reproduced | Stimulus F(1,16)=107.1. Partner > stranger in each genotype, Sidak p<0.001. |
| fig2c-female-side-by-side-index-no-difference | partially_reproduced | p=0.44 and medians above 0, but EMD=0.095 is outside 0.079±0.0079. |
| fig2d-e-female-stranger-chamber-entries | not_reproduced | Genotype x chamber p=0.64, and EMD p=0.54 (EMD 0.094 against the paper's 0.14). |
| supp7c-female-stranger-side-by-side-avoidance | reproduced | All 8 WT females have ≥2 bouts (minimum 2). MU counts are lower, generalized Poisson p=0.0055. |
| fig2f-h-female-stranger-activity-lower | partially_reproduced | Interactions p=0.030 and 0.011, and MU stranger < MU partner. MU stranger vs WT stranger is not significant (Sidak 0.37 and 0.56). |
| fig2i-k-partner-chamber-entry-auc | not_reproduced (main reading) | Under the Methods filter the stimulus effect holds (p=0.005) but the genotype x stimulus term is p=0.015. The code variant passes (stimulus p<1e-4, interaction p=0.12), and its trace counts match the legend (problem 1). |
| fig2l-n-mutant-female-stranger-exit-activity | partially_reproduced | Peak interaction p=0.022 (Methods filter) and 0.012 (code filter). MU stranger vs WT stranger Sidak p≥0.48. |
| supp8-male-mating-no-difference | not_reproduced | AG sniff count GLM p=0.016 and side-by-side count GLM p=0.047. All neural tests have p>0.15. Same caveat as supp6. |
| fig3b-male-partner-preference-disrupted | reproduced | Interaction F(1,17)=4.74, p=0.044. WT partner > stranger (p<1e-6); MU not (Sidak p=0.42). |
| fig3c-male-preference-index-distribution | reproduced | EMD p is about 0.013 for the social index and 0.014 to 0.019 for the side-by-side index, over all seeds. |
| fig3c-male-preference-subgroups | reproduced | 5 of 9 MU males above 0.5 and 3 below −0.5. All WT males are above 0.5 (minimum 0.83). |
| supp9c-f-male-chamber-transitions | reproduced | The AUC stimulus effects run in the stated directions with no interaction, under both filters and both groupings (cell 80). |
| fig3f-h-partner-activity-greater-wt-ppref | partially_reproduced | Interactions p≤0.0003, and partner > stranger in WT and in PPref. PPref partner > WT partner on AUC has Sidak p=0.17. |
| fig3f-h-spref-minimal-difference | reproduced | SPref partner vs stranger p≥0.89. PPref > SPref partner, p=0.0045 for peak and 0.013 for AUC. |
| fig3i-spref-smaller-difference-trend | reproduced | SPref has the smallest difference. Peak permutation p=0.046 to 0.053, below 0.07. |
| fig3j-k-mutant-auc-difference-predicts-interaction | reproduced | With 9 MU males, r=0.854 and −0.915, both within tolerance and p<0.004. WT p=0.49 and 0.87. |
| supp11-male-chemoinvestigation-trajectories | not_reproduced | Non-AG sniff genotype x assay p=0.0055, and MU non-AG activity is not higher at reunion. Only the side-by-side part holds. |
| fig4b-mutant-males-more-social-at-intro | reproduced | t(15)=3.89, p=0.0015 with V3975 included (Supp. Fig. 11o confirms 10 vs 7). PPref vs SPref p=1. |
| fig4c-intro-behavior-breakdown | reproduced | Behavior effect F(1.175,15.28)=11.48, p=0.003. SPref has the larger side-by-side share (73 vs 40) and PPref the larger AG share (34 vs 10). |
| fig4e-intro-behavior-predicts-ppt | reproduced | With all 7 males: AG share R²=0.84 (positive slope, p=0.003) and side-by-side share R²=0.76 (negative slope, p=0.011). |
| fig4f-h-intro-non-ag-no-difference | reproduced | Group p=0.34 for peak and AUC. Counts 339/137/123 against 338/138/123. |
| fig4i-k-intro-ag-activity-spref-higher | not_reproduced | AUC group F=2.57, p=0.078 (paper 3.40, p=0.035), with trace counts identical to the legend. |
| fig4l-m-intro-ag-activity-predicts-ppt-huddling | reproduced | MU: R²=0.90 (negative slope) and 0.69 (positive slope), both p<0.05 and within tolerance. WT p=0.69 and 0.19. |
| fig4n-o-intro-activity-predicts-ppt-activity | partially_reproduced | MU slope is negative with p=0.023, but R²=0.76 is outside 0.88±0.088. WT p=0.085. |
| side-by-side-preceded-by-sniffs | not_reproduced | Every one of the six readings gives 32 to 61%, against 66.4 to 81.2%. |
| fig4p-q-spref-more-side-by-side-at-intro | partially_reproduced | Omnibus p≈0.006 with SPref highest. SPref > PPref has Sidak p≈0.27. |
| fig4r-t-transition-activity-spref-higher | reproduced | Peak group p=0.0077, and SPref > PPref with Sidak p=0.005 (SPref highest median). Counts 96/98/82 against 97/98/82. |
| supp11y-bb-transition-activity-predicts-preference | not_reproduced | The MU regressions are significant, but WT stranger regressions are also significant (peak p=0.034, AUC p=0.0098). The criterion requires that no WT regression is; it has no partial clause. The notebook's own table calls this partial. |
| supp12a-e-rest-activity-decrease | blocked (other: wrong event tested) | The claims file's rest reading ("No interaction" ≥30 s) contradicts Supp. Fig. 12a, which uses side-by-side bouts ≥30 s (560 traces, 37 animals; F(1,1118) and t(36) in Supplementary File 1). The notebook's null does not test the claim. It can be tested from the data. |
| supp12f-m-assay-start-increase | reproduced (fragile) | The last significant second is 100 with the constant taken from the data (0.0229), but 87, outside tolerance, with the paper's 0.0237. Significance first lapses at 59 s. |
| supp12o-r-tdtomato-no-motion-artifact | partially_reproduced | tdTomato/GCaMP peak ratio is 0.59 for AG sniffs, 0.59 for non-AG sniffs and 0.36 for strikes. The strike part uses introduction strikes; the paper uses stranger-rejection strikes (problem 3). |

**B. Problems**

1. [affects a conclusion] **Claims file, chamber-transition filter (fig2i-k, fig2l-n, supp9c-f).** The claims file makes the Methods' baseline exclusion the main reading. The paper's own trace counts match the code's filter instead:
   - Fig. 2i-k female entries: the code filter gives 185/197/159/120 against the legend's 184/182/160/115; the Methods filter gives 112/147/102/76.
   - Supp. Fig. 9c male entries: legend WT 485/542; code filter 506/553; Methods filter 284/327.
   
   This decides fig2i-k (cell 68).
2. [affects a conclusion] **Claims file, supp12a-e misreads the paper (cell 116).** Supp. Fig. 12a (in `paper/…txt`, page 24) defines rest as side-by-side contact lasting ≥30 s. The claims file says the supplement was not read, but its legends are in the text file.
3. [affects a conclusion] **Claims file, supp12o-r event set (cell 120).** Supp. Fig. 12q-r takes strikes from the stranger-rejection assay, and non-AG sniffs are not among its panels. The only behavior that passed (strikes) was tested in the wrong assay.
4. [affects a conclusion] **`mount_onsets`, cell 52.** "Followed by intromission" is defined as the next scored behavior at any later time. Without the 2 s rule this gives 245 intromission traces from 6 voles, against the paper's 26+16=42 (Supp. Fig. 6g); the no-intromission count, 484 against 477, matches. The split rule is the author's own and was never checked against those counts.
5. [affects a conclusion] **`V.genpoisson`.** On synthetic overdispersed null counts (negative binomial, mean 100, n 8 vs 10 and 12 vs 11) it rejected at 10% and 8% at α=0.05. The supp6 and supp8 failures rest on single count p values of 0.016 to 0.047. Also, Supp. File 1 sheet S6 shows the paper tested only the number of social bouts and of mating bouts, not per-behavior counts.
6. [affects a conclusion] **supp12f-m, cell 118.** The PETH is subsampled to one point per second, and Benjamini-Yekutieli is applied over 191 tests, the 10 pre-start seconds included. The paper tests every time point. The last significant second sits right at the tolerance edge, so the family size could move the outcome.
7. [does not affect a conclusion] **Strike GLM, cell 34.** The generalized Poisson GLM reports z=−0.00, p=1, "converged" under complete separation (every MU count is zero). That output is meaningless, but the binomial and Fisher tests carry the claim.
8. [does not affect a conclusion] **`rm_2x2`.** The Sidak post hocs use separate paired and unpaired t tests, not the pooled RM-ANOVA error that Prism uses. On synthetic data, `rm_anova_2x2`'s between and interaction F matched pingouin; its within effect differs because it uses unweighted (type III) means.
9. [does not affect a conclusion] **`V.markov`.** It drops the Intervention label but not the states scored during intervention. Its F values match Supp. File 1 (14.20, 6.73), so the effect is nil here.
10. [does not affect a conclusion] **Helper checks on synthetic data.** `V.lme` and `_ri_fit` reproduce the statsmodels MixedLM ML coefficients and SEs exactly. `mad_outlier` and `media_to_clock` behave as described. The denominator df (N−p) matches the paper's 901/1454.
11. [does not affect a conclusion] **Cell 0 still holds the author's outcome table**, although it should have been removed. My outcomes were formed from the outputs; I disagree with it on supp6g-l, supp11y-bb, supp12a-e and supp12f-m.
12. [does not affect a conclusion] **Cell 88** computes `pa_all` and never uses it.

**C. What I could not check, and the output that would settle it**

- **Survival claim.** I could not run a mixed-effects Cox model. A coxme fit (R via rpy2), or a gamma-frailty Cox, on the cell 36 tables would settle it. The archive holds everything needed: 41 introduction files with dFF and annotations, 37 after exclusion.
- **Mount split.** Per-session counts of mounts directly followed by Intromission (adjacent events), set against 26/16 (WT/MU), would show which rule the paper used.
- **Rest claim.** The cell 116 analysis rerun on Huddle bouts ≥30 s in the introduction, with the trace count printed against 560.
- **tdTomato demodulation.** `load_red`'s quadrature lock-in was never validated; carrier peaks at 314 to 360 Hz were found where 320 Hz is expected. Running it on the GCaMP raw channel at 217 Hz and correlating the result with `processing/ophys/dFF` would validate it. Strike traces from the stranger-rejection assay should also be added.
- **Count tests.** A permutation or negative-binomial version of each count test in supp6 and supp8.
- **supp12f-m.** Benjamini-Yekutieli over every sample after assay start.
- **Clock conversion.** I could not compare the frame-time conversion against `getInterpTimes.m` (no repository access). The close trace-count agreement across Figures 1 to 4 supports it.
- **Archive check.** The archive matches the notebook's description: 494 assets (250 NWB, 244 AVI). From asset metadata: 41 introduction, 44 PPT, 41 mating, 41 reunion, 40 aggression and 43 TCT sessions. The introduction exclusions present in the archive are exactly B1669, V3974, V4064 and V8546.
