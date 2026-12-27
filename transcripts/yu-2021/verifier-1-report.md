# Verifier report, round 1: Yu et al. 2021, FIGSHARE:14150336 v2

The claims file has 48 claims. The notebook lists the same 48, with 13 tested and 35 blocked. `docs/protocol.md` and `docs/archives/` are not in my materials, so I worked from the task brief and the claims file.

## A. Outcomes

### Tested claims

| Claim | My outcome | Reason |
|---|---|---|
| fig5ab-unit-classes | reproduced | Deposited labels give 245/347. Unscaled k-means gives 244/348 and z-scored gives 255/337, all within tolerance (cell 19). |
| fig5a-rsu-prf-effect | reproduced | χ² = 42.00, p = 1.67e-08, against 42.02 and 1.65e-08 printed. p < 0.05 in all 15 readings and with any one animal left out (cell 21). |
| fig5a-rsu-posthoc | reproduced | All six listed pairs have p < 0.005 in the stated direction (cell 23). The uncorrected p-values nearly match the printed ones (0.000835 against 0.000842), so the printed values are uncorrected and reading p1 applies. Ratio-per-trial readings give only 1 of 6 pairs, but the deposited code rules them out (M2). |
| fig5b-fsu-no-prf-effect | reproduced | χ² = 6.01, p = 0.199. No reading falls below 0.05 (cell 25). With one animal left out, p goes as low as 0.034. |
| fig5c-interaction | reproduced | F = 9.37, p = 2.4e-07 (cell 27). The ratio-per-trial readings give p = 0.084 to 0.17, but they are not the code's formula. |
| fig5eg-sshk-unit-classes | reproduced | Labels give 192/194 and 225/300. Unscaled k-means gives 191/195 and 228/297 (cell 29). Z-scored k-means fails: 83/442 at 43%, and 212/174 at 100%, just outside tolerance. M4 makes the labels decisive. 76 of the 525 units at 43% are not independent recordings. |
| fig5e-sshk100-rsu-no-effect | reproduced | χ² = 2.01, p = 0.733, and every reading is ≥ 0.05 (cell 31). With one animal left out, p goes as low as 0.0026. |
| fig5f-sshk100-fsu-no-effect | reproduced | χ² = 8.41, p = 0.078, against 8.39 and 0.078 printed (cell 33). This is borderline: with one animal left out, p goes as low as 0.040. |
| fig5gh-sshk43-no-effect | partially_reproduced | On each unit's own trials, RSUs give p = 0.0215 and FSUs p = 0.731 (cell 35). The outcome depends on problem 1: the script as written gives RSU p = 0.382, which would be "reproduced". Without the 76 copies, p is 0.14 and 0.119. |
| supp6ad-firing-only-with-tfus | not_reproduced | Under deciding reading (b), tFUS RSUs do not rise in the first 50 ms (60.7 ± 6.4 against 64.2), while SSHK_100 RSUs do (108.4 ± 9.4 against 88.1). Over 67 ms tFUS rises, but so does SSHK_100, so the claim fails there too (cell 37). |
| fig3a-mua-time-locked | not_reproduced (SSHK part only) | In the criterion's bin no tFUS recording rises at 1500 Hz and only animal 2 does at 3000 Hz. SSHK_100 rises in several animals (cell 39). This depends on the bin: over 67 ms, animal 2 shows the pattern at both PRFs. SFLP and SSKF are untestable. |
| arf-range | not_reproduced | Eq. 6 gives 1.12 nN and 169 nN, against 10.9 nN and 1.65 µN, about 9.7 times lower (cell 41). The ratio of highest to lowest agrees (150.7 against 151.4), which suggests a scale error. Supplementary Table 1 was not available. |
| safety-low-mi-and-heating | reproduced | The temperature rise is 1.7e-4 °C in brain and 2.4e-3 °C in skull. The mechanical index is 0.112 at 79 kPa and 0.141 at the paper's 100 kPa bound (cell 43). |

### Blocked claims

I queried the Figshare API. Version 2 has one file, the zip (id 26670974), with the MD5 the notebook read. The description covers 10 rats under isoflurane in three conditions: tFUS, SSHK 100% and SSHK 43%.

| Claims | My outcome | Can any part be tested? |
|---|---|---|
| fig2-pressure-field, fig2de-simulated-field | blocked, data_missing | There are no hydrophone scans or simulations. 20·log10(79/148) = −5.45 dB agrees with the printed −5.5 dB, but that only checks the paper against itself. |
| fig3cd-example-rsu, fig3fg-example-fsu, supp4-rsu-bursting-peak, supp5-fsu-spiking-pattern | blocked, data_missing | No. The Figure 3 units are from ketamine rats, and no deposited unit has 478 trials (cell 3). For supp4, the SFLP and SSKF shams are absent. |
| fig4a-unit-classes, fig4b-rsu-prf-effect, fig4b-rsu-posthoc, fig4b-rsu-rate-rises-with-prf, fig4c-fsu-no-prf-effect, fig4c-fsu-higher-rate, fsu-no-decrease-30-to-300, ketamine-two-way-anova, fig4de-sflp-no-prf-effect, fig4fg-sskf-no-prf-effect, fig4h-tfus-above-sham | blocked, data_missing | No. There are no ketamine/xylazine recordings. |
| three-way-anova-anesthesia, supp6i-rsu-prf-and-anesthesia | blocked, data_missing | No. Only the isoflurane half exists, and the test needs both. |
| supp6eh-sshk28-13-no-effect | blocked, data_missing | No. The 28% and 13% levels are absent. |
| fig6b-rsu-prf-effect-constant-dc, fig6b-rsu-posthoc-constant-dc, fig6c-fsu-no-prf-effect-constant-dc, fig6d-interaction-constant-dc, fig6ef-sskf-no-effect-constant-dc | blocked, data_missing | No. There are no constant duty cycle recordings. |
| tbd-comparison-rsu, tbd-comparison-fsu | blocked, data_missing | No. Only the Figure 5 half exists. |
| fig7c-pv-camkii-waveforms, fig7d-pv-prefer-30hz, fig7e-camkii-prefer-300hz | blocked, data_missing | No. There are no mouse data. |
| supp2-a1-not-activated, supp2d-supp3-lfp-is-neural, supp8-faster-recovery, supp9-10-deafened-animals, supp12-no-tissue-damage | blocked, data_missing | No. There are no A1, LFP, recovery, deafened-animal or histology data. |

The paper also has a journal Source Data file, which is outside this archive and was not supplied. It might allow partial tests of some blocked figure claims.

## B. Problems

1. **[affects a conclusion]** Cells 13, 14 and 35; `load_units`, `code_as_written`. M2 makes the deposited code the main reading, but the notebook uses the script's closing comment instead.
   - The two differ only because the script carries over trials from earlier units. Using each unit's own trials is the sounder measure, and the choice is disclosed.
   - It is still the author's choice, and it alone moves fig5gh from reproduced to partially reproduced.
   - The paper probably used the script as written: SSHK_100 FSU gives 8.39 as printed, and `tFUS.csv` gives FSU 6.16 as printed. The conclusion should state both results.

2. **[affects a conclusion]** Cells 9, 12 and 35. 76 SSHK_43 units have the same pre-onset spikes, IP and AHP as SSHK_100 units, with post-onset times multiplied by exactly 1.125.
   - The finding is well supported, and `compare_trains` recovered a synthetic 1.125 rescaling correctly.
   - Dropping the copies moves RSU p from 0.0215 to 0.14. Fig5gh should therefore not be read as good evidence for or against a PRF effect at 43%.

3. **[affects a conclusion]** Cells 5, 37 and 39. The fig3a outcome depends on the 50 ms bin.
   - The tFUS response starts at about 45 ms, so the 0–50 ms bin misses most of it.
   - The criterion fixes this bin and the notebook shows the 67 ms variant, so the test is valid. The conclusion must state the dependence.
   - The late onset under tFUS (45 ms, against 5–15 ms under SSHK) is reported but not explained.

4. **[does not affect a conclusion]** Cell 3. The deposit contains `Stat_for_Normalized_Spike_Rate.R`, which the notebook lists but never prints, cites or compares with its own tests.
   - It is the likeliest source for the open points in M6 and M7: tail, correction and ANOVA type.
   - The close match to the printed statistics makes a changed outcome unlikely.

5. **[does not affect a conclusion]** Cells 37 and 39. The supp6ad and fig3a results are not repeated without the 76 copies. SSHK_43 rises occur only in animals 1, 5, 9 and 10, all of which contain copies. SSHK_100 and tFUS already decide both outcomes.

6. **[does not affect a conclusion]** Cells 19 and 29. Matching counts from the deposited labels is circular, because the labels are the authors' own result. The independent evidence is the unscaled k-means, which agrees. The z-scored failure at 43% should be stated.

7. **[does not affect a conclusion]** Cells 21 to 35. Units are treated as independent, though they are nested in 10 animals that contribute unevenly across PRFs. This follows the paper and M5. The leave-one-animal-out ranges show that the absence results for fig5b, fig5e and fig5f are fragile, and the conclusions should say so.

8. **[does not affect a conclusion]** Cell 11. In 1502 of 1503 units more than 1% of intervals are below 1 ms, and the median baseline rate is 73 spikes/s. The "single units" are doubtful, which limits what the RSU/FSU results mean even where the numbers reproduce.

9. **[does not affect a conclusion]** Cell 8; `shared_spikes`. The duplicate search covers only units of the same animal, so copies filed under another animal would be missed. Six within-recording pairs sharing more than 20% of spikes are counted but not discussed.

10. **[does not affect a conclusion]** Claims file, M6 and fig5gh. The Figure 5 legend says the Kruskal-Wallis tests for panels e–h were "with Bonferroni correction", which the claims file does not mention.
    - Correcting RSU p = 0.0215 for two tests gives 0.043, and for four gives 0.086.
    - The printed p-values for 5e and 5f are uncorrected (χ² of 1.99 and 8.39 with 4 df give 0.74 and 0.078), so I kept the uncorrected reading.

**Checks that passed:**
- `interaction` matches statsmodels.
- `kmeans_types`, `code_as_written`, `bin_counts`, `shared_spikes` and `compare_trains` behave as described on synthetic data.
- The ARF and temperature constants and units match the Methods.
- There is no train/test step, so leakage does not apply. The paper states no chance level for a selection.

## C. What I could not check

- **The deposited script and README.** The notebook relies on both but prints neither. Printing `Determine_Normalized_Spike_Rate.m`, `README.txt` and the R script would let me confirm the formula, the 67 ms window, the uncleared arrays and the test settings. The match to `tFUS.csv` (median 0.08%) supports the first three only indirectly.
- **Whether other spike times were rescaled.** Printing, per condition, the fraction of pre- and post-onset times that fall on the 24,414 Hz sample grid would test this. It would show whether the late tFUS response, or more SSHK_43 units, come from altered times.
- **Which animal drives each leave-one-out extreme.** Only the minimum and maximum p are printed. One p per omitted animal would show it.
- **The 30 against 3000 Hz post hoc p** (2.25e-05 against 4.84e-05 printed). Printing both the exact and the asymptotic value would show whether the test method explains the gap.
- **Supplementary Information and figures.** They were not supplied, so I could not check the ARF table, the supp6a–d panels or the Figure 3a traces.
