**A. Outcomes**

The claims file holds 32 claims: 18 tested, 14 blocked. "Two-sided p" below is twice the per-tail cluster p. The Methods set a critical alpha of 0.05 two-sided, and the deposited FieldTrip cfg has alpha 0.025 per tail with `correcttail` "no" (cell 40).

| Claim | My outcome | Reason |
|---|---|---|
| sample | reproduced | The counts are 17/11 adolescents and 25/16 adults, 28 and 41 in total. Coupling data exist for 28 adolescents and the 25 sleep-first adults (cell 12). |
| fig2a-adolescents-improve | reproduced | Block F(3.957, 94.962) = 6.948, p_GG = 0.00006, eta² 0.225. Group p = 0.327 and interaction p = 0.339 (cell 14). |
| fig2b-adults-improve | reproduced | Block F(4.673, 182.241) = 11.967, p < 0.001, eta² 0.235. Group p = 0.244 and interaction p = 0.742 (cell 16). |
| proficiency-matches-first-block | reproduced | Rho is 0.982 and 0.969, both p < 0.001. This uses n = 67, not the 69 the criterion names (cell 18). |
| fig2d-learning-curve-steeper-after-sleep | reproduced | F(1, 65) = 4.868, p = 0.031 (type III), and p = 0.032 (type II). The direction holds under both readings (cell 20). |
| fig2d-no-other-effects | reproduced | All six other effects have p ≥ 0.05 under both types. The smallest is 0.068, performance test, type II (cell 22). |
| fig2e-proficiency-condition-by-age | reproduced | Interaction F = 5.210, p = 0.026, with the stated directions (24.16 > 16.86 and 12.16 < 19.23). Test by condition has p = 0.175 or 0.158 (cell 24). |
| table5-morning-steeper-learning-curve | reproduced | The evening coefficient is -1.129 (p = 0.0043) over all tests and -1.294 (p = 0.028) on the first test (cell 26). |
| table6-time-of-day-and-sleep | reproduced | Proficiency: evening 5.751, p = 0.011; sleep 3.795, p = 0.096. Learning curve: p = 0.106 and 0.789 (cell 28). |
| fig2f-proficiency-vs-learning-curve | reproduced | Rho = -0.708, p = 1e-11, n = 69. It stays near -0.70 under all three outlier rules (cell 30). See B5 on interpretation. |
| fig3b-spindle-locked-amplitude | reproduced | No cluster covers 0 s. Clusters at -1.41 to -0.77 s (d = -0.83, two-sided p = 0.040) and 0.41 to 1.62 s (d = 1.13, p = 0.002) overlap both windows with the right signs (cell 32). The early d is outside its tolerance, but the criterion only asks for d to be reported. |
| fig3c-coupling-stronger-adults | reproduced | The cluster C3, C4, P3, Pz, P4, O1, O2 has two-sided p = 0.0001 with 20,000 permutations. C4 means are 0.071 and 0.133 (cell 35). The cluster d of 1.158 misses 0.88 ± 0.088, but the criterion does not make d decisive. |
| fig3d-coupling-predicts-proficiency | reproduced, borderline | The Cz+C4 cluster has mean rho 0.368 and two-sided p = 0.034, or 0.041 with 20,000 permutations (cell 37). Three of the five 1,000-permutation seeds exceed 0.05 two-sided. |
| fig3e-coupling-predicts-flatter-curve | partially_reproduced | Rho at C4 is -0.449, within tolerance. With the authors' neighbourhood, the cluster p is 0.108 two-sided, or 0.095 with 20,000 permutations (cell 39). |
| fig3s2cd-effects-in-each-age-group | partially_reproduced | All four signs match (0.662, 0.392, -0.566, -0.435), which is reading (a). Reading (b) fails: adults have no C4 cluster for proficiency, and the learning-curve clusters have per-tail p of about 0.08 or more (cell 43). |
| fig3s2fg-outlier-removal | partially_reproduced | Mean rho 0.348 and C4 rho -0.436 are within tolerance. With 20,000 permutations the two-sided p values are 0.052 and 0.106 (cell 45). |
| fig3s2a-adolescent-wake-first-proficiency | reproduced | Student t(26) = -2.239, p = 0.034; Welch p = 0.04999. Wake-first is higher, 20.52 against 11.50 (cell 47). This rests on the amended criterion, see B3. |
| fig3s2b-adolescent-groups-same-coupling | reproduced | There is no cluster under either neighbourhood. At C4, p = 0.515, with means 0.067 and 0.077 (cell 49). |
| partial-age-and-pvt | blocked (data_missing) | There are no PVT times or ages. Only the age-group half can be tested (cell 51, see below). |
| fig3s1ef-so-modulates-spindles | blocked (data_missing) | There are no SO-locked epochs. The spindle-locked half shows an SO cycle in both groups (cell 53). |
| pvt-no-circadian-effect | blocked (data_missing) | No PVT data. |
| fig3s1a-power-higher-adolescents, fig3a-topography, fig3s1b-spindle-frequency-faster-adults | blocked (data_missing) | No EEG or spectra. |
| fig3s1c-cooccurrence, table2-age-architecture, fig3s3-s4a-other-covariates | blocked (data_missing) | No event counts or sleep scores. |
| fig3s2e-nrem2-included | blocked (data_missing) | No NREM2 coupling. |
| fig3s4b-coupling-not-event-number | blocked (data_missing) | No event-level phases. |
| fig3s2h-coupling-trait, fig3s2i-no-state-effect, table1-learning-night-architecture | blocked (data_missing) | No adaptation-night data. |

**Archive check for the blocked claims.** Dryad's API lists one version (164296) holding one file, a 2,169,704-byte zip. Its SHA-256 matches the helper's. The variable listing in cells 3 and 10 shows nothing that would test the blocked claims beyond the two halves already shown.

For partial-age-and-pvt, the age-group half gives:
- **Proficiency:** mean rho 0.410, two-sided p = 0.014, which meets the criterion.
- **Learning curve:** rho -0.513, within tolerance, but two-sided p = 0.074.

**B. Problems**

1. **[affects a conclusion] P-value convention (cells 37, 39, 45, 51).** The criteria say "p < 0.05" without saying per tail or two-sided.
   - The paper's printed p values are per tail, so its 0.039 for Figure 3E does not pass its own two-sided 0.05. The deposited `stat.mask` for 3E is empty (cell 40).
   - Read per tail with 20,000 permutations, fig3e would pass (0.047). The fig3s2fg learning curve still would not (0.053).
   - The conclusions must say which convention decides.

2. **[affects a conclusion] Neighbourhood reading (cell 39).** With no neighbours, which the claims file lists as an open reading, fig3e has two-sided p = 0.024 and would be reproduced. Under that same reading fig3d fails (0.094). I used the authors' neighbourhood because their deposited cfg settles it. The conclusion should disclose this sensitivity.

3. **[affects a conclusion] Criterion amended after a result was seen (cells 0, 46, 47).** The fig3s2a criterion was changed on 2026-12-28, after a first run had judged the claim on 26 adolescents.
   - That sample gives p = 0.074 (Student) and 0.091 (Welch), so the amendment changes the outcome.
   - It looks justified: n = 28 gives the printed t = -2.24 and p = 0.034, and the paper describes no exclusion here. The printed df of 23 stays unexplained.
   - The claims file's `checks` list has no entry for the amendment.

4. **[does not affect a conclusion] Seed dependence (cells 37, 39, 45).** Results near the threshold change side with the seed at 1,000 permutations. The 20,000-permutation values are the better basis, and the notebook gives them for fig3d, fig3e and fig3s2fg.

5. **[does not affect a conclusion] Built-in correlation (cell 30).** Pure-noise blocks give a median rho of -0.76 (central 95% about -0.85 to -0.62). The observed -0.71 is therefore what shared fitting error alone would produce, and is not evidence of a learning process. The conclusion should say so.

6. **[does not affect a conclusion] Figure 3B electrode (cells 8, 31).** The Readme says Cz, but the deposited statistic's label and cfg say Fz, and that statistic is computed from exactly these data (gap 1.4e-14, cell 6). The electrode is unconfirmed, and Fz is not a reading the criterion allows. The markdown in cell 31 cites only the Readme.

7. **[does not affect a conclusion] Mislabelled deposited test (cells 6, 7).** The authors' Figure 3B statistic groups 25 adults plus 3 adolescents against 25 adolescents. The notebook demonstrates this and reruns the test with correct groups.

8. **[does not affect a conclusion] Sample of 67 (cell 18).** Two sleep-first adolescents have no block counts, so the criterion's n of 69 cannot be met. The conclusion should state the deviation.

9. **[does not affect a conclusion] Readings not run (cells 45, 51).** The no-neighbour variant is missing for fig3s2fg and for the age-group partial correlation, though it is run for fig3c, fig3d, fig3e, fig3s2cd and fig3s2b.

10. **[does not affect a conclusion] Outlier variables (cell 44).** Applying the rules to C4 coupling and the behavioural change is the author's choice, and it is stated. All three rules, with or without Cz, remove the same two subjects.

**Helper checks.** I found no errors in the functions I tested on synthetic data:
- `mixed_anova` F values match statsmodels for types II and III on a four-group, two-test design.
- `random_intercept_ml` coefficients match statsmodels, with t values agreeing to about 0.003.
- `rank_corr_test` matches scipy's Spearman and the partial-correlation formula.
- `t_ind` matches scipy, and `line_fits` is correct on a hand-checked example.
- **Cluster-test false positives:** a first run of 300 simulations gave 0.163 for either tail at p < 0.05, against an expected 0.10. Four larger runs of 500 gave 0.046 to 0.066 per tail and 0.032 to 0.054 two-sided, so I treat the first value as chance.

I found no hard-coded results and no misreading of the paper that changes an outcome. There is no train/test split, so leakage does not arise.

**C. What I could not check**

- **Protocol and archive page:** `docs/` is not in my directory, so I followed your instructions without reading `docs/protocol.md` or `docs/archives/`. I also could not see `questions/hahn-2022.yaml`, so the reason for the amendment is unverified.
- **Raw values and joins:** I did not download the data. Printing the deposited neighbour list and the 11 `chans` labels would let me confirm the electrode order and adjacency that `CHANNELS` and `neighbours()` assume.
- **Figure 3B electrode:** the files may not settle this. Printing every channel reference in `PlotFigure3.m` and the full Readme entry for Figure 3B might.
- **Coupling strength itself:** event detection and phase extraction cannot be checked. The coupling claims test only the authors' computed values.
- **Two adolescents without block counts:** printing their slope and proficiency for tests 1 and 2 would let me bound their first-block counts and test the n = 69 reading.
