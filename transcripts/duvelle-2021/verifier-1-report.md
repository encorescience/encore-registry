**Verifier report, round 1: Duvelle et al. 2021 (doi:10.1016/j.cub.2021.01.005), EBRAINS 7NJQ-ANH v1**

The claims file has 35 claims. The notebook tests all 35 and marks none as blocked. My outcomes: 23 reproduced, 9 partially reproduced, 2 not reproduced, plus fig1m (counted with the partials).

### A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| sample-counts | partially_reproduced | The counts are exact (cell 18: 19/11 sequences, 261/325 and 161/232 cells). The chi-square gives χ²(1)=8.78, p=0.003, and the criterion needs p≥0.05. As the claims file notes, the paper's χ²=0.021 cannot come from these counts. |
| fig1d-closed-door-pushes | partially_reproduced | The interaction F(4,72)=27.9 matches the paper. C1 and C2 are lower (p=1e-5, 1e-12) and O1/O2 show no difference. O3 is not significant by Tukey-Kramer (p=0.156) although a paired t gives p=0.005 (cell 20). The criterion calls this partial. |
| fig1e-one-way-pushes | reproduced | Interaction F(4,40)=21.4. C1, C2 and O3 are lower (O3 p=0.007), O1/O2 are not significant, and the code's criterion check prints True (cell 22). |
| fig1de-one-way-learned-better | not_reproduced | The C1 Tukey p is 0.44 against the paper's 0.0016. The sequence-type main effect is F(1,140)=0.26 against the paper's 7.9 (cell 24). Only Welch p=1.5e-5 is significant, and that is not the criterion's test. |
| fig1fg-first-quarter | partially_reproduced | Three of four C sessions have a significant Q1 difference. Closed-Door C1 Q1 gives p=0.144 against the paper's 0.044. The group effect is not significant in any O1/O2 session (cell 26). |
| fig1i-time-per-box | reproduced | Every term has p≥0.05 under both readings: (a) box p=0.34, session p=0.10, interaction p=0.99; (b) each box p≥0.29 and duration p=0.53. Mean session length is 22.8 min (cell 28). |
| fig1j-speed-after-bell | partially_reproduced | The period effect holds (p<1e-4, faster after the bell). The criterion needs all five sessions, and C1 has Tukey p=0.149 (cell 30). |
| fig1k-door-push-after-bell | reproduced | Actual times are shorter than shuffled times in all five sessions (p≤6e-8), stable across 4 extra seeds (cell 32). |
| fig1l-optimal-first-door | reproduced | 9/9 conditions are above 0.5; 6 are significant and 3 are not. This matches the Figure 1L marks in 8/9 conditions (C2 d2 differs) (cell 35). |
| fig1m-correct-first-foraging | partially_reproduced | Distance 1 is significant in every session, but O2 distance 2 is also significant (Holm p=0.029). The criterion requires it not to be (cell 37). |
| figs3-goal-directed-faster | reproduced | Phase F(1,18)=156.2 and F(1,10)=47.5, close to the paper's 156.2 and 47.5. Every per-session post hoc is significant (cell 39). |
| figs3-no-task-remapping | reproduced | All 10 medians exceed the shuffle's 95th percentile. In O2, 60.9% (Closed-Door) and 71.6% (One-Way) of cells exceed it, but the Closed-Door figure ranges 57.4–64.0% across seeds (cell 41). |
| fig2c-session-correlations-closed-door | reproduced | F(1,509)=5.98, p=0.0148, with O2-C1 higher (0.707 vs 0.657). This matches Table 2 exactly (cell 43). |
| fig2i-session-correlations-one-way | reproduced | F(1,298)=2.34, p=0.127, with O2-C1 higher (cell 45). |
| fig2dj-correlations-decline-with-time | reproduced | Reading (a) gives F(3,1017)=30.4 and F(3,602)=13.8, both identical to the paper. The correlation falls monotonically with lag (cell 47). |
| fig2ek-doorway-correlations | reproduced | Interactions p=0.40 and p=0.85. All O1-O2 vs O2-C1 Tukey p≥0.41. The degrees of freedom (1238, 774) and F values match Table 2 (cell 49). |
| fig2fl-rate-remapping | reproduced | Closed-Door O2-C1 is lower than O1-O2 (Tukey p<0.001). One-Way O2-C1 is not higher (0.313 vs 0.351, p=0.058) (cell 54). |
| fig2n-individual-remapping | partially_reproduced | Within tolerance: stable cells 192 (target 203±20.3), 73.6% (77.8±7.8), 55 cells near the locked door with 3 remapping (O2-fields reading). Out of tolerance: connectivity-remapping cells 9 (target 13±1.3), and 6 under the other seeds. 9 ≤ 16 with pattern 1000 (cells 51–52). |
| fig3bf-field-counts | reproduced | Deposited fields give totals 4898/2811 and χ²=1.58/3.24, exact matches to the paper. Recomputed 8- and 4-connected fields also give p≥0.43 (cell 58). |
| fig3cg-fields-near-locked-doors | reproduced | Every Holm-corrected p is 1.0 (cell 60). |
| fig3dh-no-door-overrepresentation | reproduced | No region has significantly more fields than expected. Doors are significantly *under*-represented in Closed-Door O2 and One-Way O2. N differs from the paper (cell 62). |
| fig3jkmn-field-area-rate | reproduced | All p≥0.23. The one-way F values match Table 3 exactly (cell 64). |
| fig3rt-bridge-index | reproduced | Zero share is 0.72 and 0.77. Kruskal-Wallis p=0.81 and 0.52; z-test p=0.51 and 0.11 (cell 66). |
| figs5-field-shift | partially_reproduced | O1-O2 shift exceeds O2-C1 in both types. The Closed-Door C1 distance-to-door test gives t(320)=-2.23, p=0.027; the paper has t(196)=-1.9, p=0.056 (cell 68). |
| figs4mn-box-entry | reproduced | No bin exceeds 1.96 under either z-score reading; the difference stays within ±0.1. The test can barely fail (problem 8) (cell 70). |
| figs4-non-place-cells | reproduced | The criterion holds under both readings. Reading (b) matches the paper's F(1,54), F(3,115)=1.7 p=0.16, F(1,51) and F(3,118) (cell 56). |
| fig4a-few-fields | reproduced | Every session of both types has 0.53–0.63 of cells with ≤3 fields, for all three field sources (cell 72). |
| fig4b-box-self-similarity | reproduced | Self vs other: t=65.0 and 64.4, p<1e-100 under reading (a); reading (b) is also significant (cell 75). |
| fig4c-adjacent-vs-diagonal | reproduced | All four p≥0.46. Degrees of freedom and F values match the paper (cell 77). |
| fig4d-limited-repetition | not_reproduced | The O2 median is 0.075 (target 0.10±0.01). The 2-repeat shuffle differs significantly (Holm p=6e-4, all seeds ≤8e-7…8e-4). It stays significant under the foraging-map variant and the deposited-code variant (p=0.0034, 0.0075). The criterion's partial outcome needs the KS pattern to hold, so it does not apply (cell 79). |
| fig4e-repetition-subpopulation | reproduced | Every group with 2 or more fields has 2–7 cells above 0.5, and ≥86% of cells are below 0.5 (cell 81). |
| figs6cd-repetition-independent-of-connectivity | reproduced | All 20 KS p≥0.10 uncorrected (cell 83). |
| fig4gh-decoding-global | reproduced | Sequence counts are 9/3, exact. The Closed-Door diagonal is 0.232 (Holm p=0.008). Off-box categories have p=0.58. Chance is 1/16, as in the paper (cell 85). |
| fig4h-decoding-unchanged | reproduced | Paired t(8)=-0.51, p=0.62, and the difference goes the other way (+0.007) (cell 87). |
| tables2-cluster-quality | partially_reproduced | Isolation distance 23.6/20.2, width 483/482 µs and mean rate 0.73/0.66 Hz (reading b) are within tolerance. Waveform height is 85.0/73.7 µV against 48.4/45.5. Reading (a) for rate gives 0.98/0.94 (cell 89). |

### B. Problems

1. **[affects a conclusion]** Cells 5, 20, 24 and 26 (fig1d, fig1de, fig1fg): push-rate normalisation.
   - The claims file names this as an open detail. The notebook runs one normalisation (per door side) and says readings (a) and (b) coincide, but never computes (b).
   - fig1de's sequence-type main effect (F=0.26 against the paper's 7.9) suggests the paper used a different unit, for example per door in Closed-Door versus per side in One-Way.
   - The deposited code that could settle this (`fig_behaviour_performance.m`, `runANOVAN.m`) was not read.

2. **[affects a conclusion]** `fourroom.tukey_model` and `rm_anova` (cells 20, 26, 30, 39): the paper's design is not reproduced.
   - The paper ran MATLAB anovan with a random term followed by multcompare. The notebook uses AnovaRM and an OLS model with sequence blocking.
   - The paper's error degrees of freedom are not matched: period F(1,116) vs notebook (1,29) in fig1j; F(1,54) vs (1,18) in fig1fg.
   - Each partial outcome rests on a borderline post hoc p under this approximation: fig1d O3 0.156, fig1fg Closed-Door C1 Q1 0.144, fig1j C1 0.149. Paired t tests disagree, for example fig1d O3 p=0.005.
   - The helper's docstring says it is an approximation, but these outcomes depend on it.

3. **[affects a conclusion]** `remap_patterns`, cell 51 (fig2n, and fig2fl through the stable-cell set):
   - It finds 8 One-Way sequences with more than 10 place cells; the claims file says 9. The notebook does not reconcile this.
   - The connectivity-remapping count moves between 6 and 9 with the seed, and depends on how NaN steps are handled.
   - The deposited `Data/connectivity_shuffle.mat`, probably the paper's own shuffle, is not used.

4. **[affects a conclusion]** Cell 68 (figs5):
   - The distance-to-door test uses one cell selection (all C1 fields within 25 cm of any door, n=322). The paper's df of 196 implies a different selection, and the failing p=0.027 may come from that choice.
   - Fields are tracked with the deposited `all_fields` column 8, not the k-means/gap procedure the criterion specifies. The notebook does not check that this column is that procedure's result.

5. **[affects a conclusion]** Cell 89 (tables2): waveform height is about 1.75 times the paper's value. Only the largest-channel peak and the peak-to-trough readings are tried. A mean over channels or a gain or unit difference was not explored and could change the outcome.

6. **[does not affect a conclusion]** Cell 62 (fig3dh):
   - N is 1180/1208/684/697 against the paper's 951 (Closed-Door) and 560 (One-Way). The paper's N is the same in O2 and C1, so its counting unit is probably different.
   - The Closed-Door O2 omnibus is significant here (p=0.007) but not in the paper (p=0.17). Doors are significantly under-represented here, where the paper reports no difference.
   - The dummy-door coordinates are the notebook's own assumption.

7. **[does not affect a conclusion]** `decode`, cell 85: the bins allowed in decoding are limited to bins that are finite in the test session's dwell map. This uses test-session information in the prior, a mild leakage. The 1e-3 Hz rate floor is a stated assumption.

8. **[does not affect a conclusion]** Cell 70 (figs4mn): the ±1.96 rule is applied to a difference of cell-averaged z-scored rates. That difference is about 0.1, so the test is nearly incapable of rejecting. The claims file follows the Figure S4 legend faithfully (paper text lines 1296–1298), so this is not a misreading, but the "reproduced" outcome carries little information.

9. **[does not affect a conclusion]** Several claims rest on derived columns the authors deposited, not on recomputation:
   - place-cell class (`cell_type_itgr`), checked only against the deposited `cell_type_info` with no spatial-information shuffle recomputed;
   - `push_ok`, `forage_ok`, `behaviour_index`, `control_over_time4`, `all_fields`.
   These tests confirm the authors' processed outputs, not the pipeline itself.

10. **[does not affect a conclusion]** Cell 30 (fig1j):
    - There are 1806 bell flags. 30×5×12 trials gives 1800, and `correct_bell_index` has 1719 trials. The notebook does not reconcile these.
    - The per-session test was not run on the deposited `bell_speeds_min1_to_plus1`, which could decide C1.

11. **[does not affect a conclusion]** Cell 41 (figs3-no-task):
    - The Closed-Door below-shuffle fraction in O2 is 39.1%, above the legend's bound of under 37%. The criterion asks for this comparison to be reported, and the notebook does not report it.
    - The 60% threshold passes or fails depending on the seed.

12. **[does not affect a conclusion]** `fourroom.fuhs`: its values differ from the deposited `session_fuhs_mat_forage` by up to 0.45. `fig_ephys_fuhs.m` was not read to settle the formula. Both versions give the same fig2fl outcome.

13. **[does not affect a conclusion]** fig1i: the error df is 580 against the paper's 216, so the paper's design differs. Both readings still pass.

Other checks:
- **Helpers:** I tested the helpers on synthetic maps. `detect_fields` follows the 8- vs 4-connectivity setting and requires more than 9 bins. `corr_maps` applies the 1 Hz rule. `fuhs` returns 0 for identical maps and 1 for inverted ones. `tukey_model` without a subject term equals statsmodels Tukey HSD. All behaved as documented.
- **Claims file misreadings:** I found none.

### C. What I could not check

- **Archive:** no claim is blocked. The archive does hold `Data/connectivity_shuffle.mat`, `Data/foraging_shuffle.mat` and the full `Code/` tree (`runANOVAN.m`, `fig_behaviour_performance.m`, `fig_ephys_fuhs.m`, `fig_ephys_fields_doors.m`, `fig_ephys_entry_frates.m`). I did not open them, so I cannot confirm the notebook's quotation from `fig_ephys_field_repetition.m`, and I cannot settle problems 1–4 or 12.
- **Outputs that would have let me check more:**
  - The paper's anovan or multcompare design reproduced from `runANOVAN.m`, with its degrees of freedom, for fig1d, fig1fg and fig1j.
  - fig1de under a per-door normalisation.
  - fig2n thresholds compared with `connectivity_shuffle.mat`, plus a list of One-Way sequence cell counts.
  - figs5 with a selection that yields df 196.
  - Per-session tests on the deposited bell speeds.
  - Waveform height as the mean over channels.
  - The 20×20 matrices for fig4b printed separately per sequence type. The Closed-Door and One-Way means are identical to three decimals (self 0.591, other 0.156), which needs checking for a coincidence or a bug.
