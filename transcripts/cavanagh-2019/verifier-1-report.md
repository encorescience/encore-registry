**Counts, from the claims file:** 50 claims. The notebook tests 28 and blocks 22: 19 that need the depression score and 3 that need only sLORETA.

## A. Outcomes

"Main" is the Methods-order variant: both candidate component lists removed, baseline -200 to 0 ms, first seed.

### Tested claims

| Claim | My outcome | Reason |
|---|---|---|
| table1-symptom-scores | reproduced | All four means match the paper to two decimals. t = 33.32 and 21.49, both p < 0.01 (cell 13). |
| table1-sex-differs-age-does-not | reproduced | Counts match exactly. Chi-square 5.08, p = 0.024; age p = 0.30 (cell 15). Age df is 118, because one CTL age is missing. |
| table1-performance-no-group-difference | reproduced | None of the six measures is significant under either reading; the smallest p is 0.20 (cell 17). |
| fig2a-anxiety-learning-bias | reproduced | rho = -0.377 (p = 0.0098) and -0.381 (p = 0.009), both within tolerance (cell 19). |
| fig2a-anxiety-nogo-learning | reproduced | rho = 0.347 (p = 0.018) and 0.339 (p = 0.021) (cell 21). |
| fig2a-anxiety-go-learning-null | reproduced | rho = -0.173, p = 0.25, and -0.170, p = 0.26 (cell 23). |
| fig2b-anxiety-rt-bias | reproduced | The criterion needs one reading. Median RT over better choices gives -0.249, p = 0.095, in the right direction. The other readings give two partials and one failure (mean over better choices, p = 0.020) (cell 25). |
| fig2b-anxiety-nogo-rt | reproduced | Two readings are within tolerance: -0.350 (p = 0.017) and -0.385 (p = 0.008). The two all-trials readings are partial (cell 27). |
| fig2b-anxiety-go-rt-null | reproduced | All four readings have p ≥ 0.218 (cell 29). |
| model-comparison | reproduced | R² 18.69 and 15.69%, AIC 281.3 and 288.0, LR 8.69, p = 0.0032. All within tolerance for every seed (cell 33). |
| table1-gain-learning-rate | not_reproduced | DEP is lower (0.097 against 0.227), but p = 0.052 under the main seed and 0.072 in the 100-start fit. Three of the six fits reach p < 0.05, so this is borderline. Both medians are outside tolerance (cell 35). |
| table1-other-parameters-null | reproduced | Loss p ≥ 0.134 and softmax gain p ≥ 0.220 in every fit (cell 37). |
| erp-amplitudes-no-group-difference | reproduced | Main p = 0.26 and 0.17, and no variant is significant. Main t values (1.13 and 1.39) exceed the paper's bound of 1, which the criterion only asks to report (cell 46). |
| fig3a-frn-anxiety-null | reproduced | Main rho = 0.283, p = 0.0565. Fragile: the code-order variant with both lists gives p = 0.046 (cell 48). |
| eeg-pe-coupling-no-group-difference | reproduced | Main p = 0.104 and 0.306. FRN-PE t is 1.64 against the paper's bound of 1.24, and the template-only variants give p = 0.032 and 0.045 (cell 50). |
| fig3cd-pe-coupling-robust | reproduced | Holds only under reading (b): punishment p = 0.031, reward p < 0.0001. Reading (a) fails, with 59% of the punishment samples significant. Three other fits give punishment p = 0.051 to 0.074 (cell 52). |
| fig3c-frn-pe-anxiety | partially_reproduced | Main rho = 0.303, p = 0.041: right sign, outside 0.43 ± 0.043. The authors' component list also gives a partial (0.313). The code's baseline gives 0.365 to 0.434, but the Methods baseline decides (cell 54). |
| frn-pe-learning-bias | reproduced | rho = -0.350, p = 0.017. Every variant is significant and negative (cell 56). |
| frn-pe-go-not-nogo | partially_reproduced | Go rho = -0.484 (p = 0.0007) is outside -0.37 ± 0.037. NoGo rho = 0.060, p = 0.69 (cell 58). |
| fig5ab-ctl-pe-split-erps | reproduced | P3-N2 +2.69 µV (p = 0.0003) and Rew-P +2.50 µV (p < 0.0001), in all variants (cell 60). |
| fig4ab-theta-and-delta | reproduced | Peaks at 5.42 and 2.26 Hz, and the region contrasts have the right order, in both groups (cell 63). |
| fig4c-theta-anxiety | reproduced | A positive cluster of 2,736 pixels covers all 808 region pixels. Region mean rho = 0.439, p = 0.002 (cell 65). |
| fig4e-theta-learning-bias | reproduced | rho = -0.355, p = 0.015, within ± 0.038. The authors' list variant is only partial (-0.310) (cell 67). |
| fig4e-theta-nogo-not-go | not_reproduced | NoGo rho = 0.224, p = 0.13, while Go is significant (-0.327, p = 0.027). That is the reverse of the claim. NoGo is not significant in any variant (cell 69). |
| delta-learning-null | reproduced | All p ≥ 0.065 across variants; main p ≥ 0.14 (cell 71). |
| ctl-power-learning-null | reproduced | All p ≥ 0.08 across variants; main p ≥ 0.12 (cell 73). |
| sobel-mediation-null | reproduced | z = 1.61 by the code's formula (paper 1.65). The usual form is also below 1.96 (cell 75). |
| power-pe-coupling-weaker | reproduced | TAI 0.130 against 0.303, bias -0.096 against -0.350. Signs match and sizes are smaller, though neither power correlation is significant (cell 77). |

That is 24 reproduced, 2 partially_reproduced and 2 not_reproduced.

### Blocked claims

I checked the 1.1.0 file list, `participants.tsv` and `.json`, `Data_4_BIDS.xlsx` and the deposited code. Only BDI and STAI totals exist. `Convert2BIDS_PLCortDepression.m` exports only those two columns of `Data_4_Import.xlsx`, which is not in the snapshot.

| Claim | My outcome | Reason |
|---|---|---|
| anxiety-depression-correlated, depression-learning-null, learning-bias-specific-to-anxiety, depression-rt-null, rt-specific-to-anxiety | blocked: data_missing | Every test needs the cognitive and affective BDI subscales. |
| ctl-behaviour-null | blocked: data_missing | The six TAI correlations are testable and all null (p ≥ 0.39, cell 79). The six depression ones are not testable. |
| model-parameters-symptoms-null | blocked: data_missing | The TAI half is null: absolute rho ≤ 0.107, p ≥ 0.48. |
| fig3b-rewp-depression, fig3b-rewp-depression-specific, fig4d-delta-depression | blocked: data_missing | The depression score is one side of every test. |
| fig3-other-erp-symptom-null | blocked: data_missing | Rew-P with TAI (p = 0.50) and FRN with TAI (p = 0.0565) are testable and null. |
| fig3cd-other-coupling-symptom-null | blocked: data_missing | Reward coupling with TAI is testable and null (p = 0.69). |
| fig3c-frn-pe-anxiety-specific | blocked: data_missing | One of the three comparisons was testable in the criterion's variant form (problem 4). |
| fig4-cross-correlations-null | blocked: data_missing | Reward power with TAI has no cluster above 500 pixels. The depression half is untestable. |
| fig5cd-quartile-erps, fig5e-topography-over-time, unique-variance-unchanged, unique-variance-exceptions | blocked: data_missing | Quartiles, topography and residuals all need the score. |
| fig5be-dep-depression-source | blocked: data_missing | It also needs sLORETA. |
| fig5a-ctl-punishment-pe-source, fig5a-dep-anxiety-source, fig5b-ctl-reward-pe-source | blocked: other | The EEG and TAI needed are in the archive. What is missing is the sLORETA package and head model. Its site (www.uzh.ch/keyinst) also timed out for me. |

No testable half contradicts its claim, and none is enough to decide one.

## B. Problems

1. **[does not affect a conclusion] `bad_channels`.** The docstring says this is FASTER's variance correction, but it uses straight-line 3D distance from FCz. FASTER's `channel_properties.m` uses 2D polar distance (`distancematrix.m`). The change is not stated, and it could alter which channels are interpolated and so shift every EEG value slightly. I saw no sign that it flips an outcome, but this is untested.
2. **[does not affect a conclusion] Model fits, cells 31 and 35.** Ten starts miss the 100-start optimum in 6 to 11 participants. The gain learning rate p then ranges from 0.017 to 0.072. The main seed and the 100-start fit both give "not reproduced", but the write-up should call it borderline.
3. **[does not affect a conclusion] Eye channel, cells 42-43 and `blink_components`.** HEOG is flat or nearly flat in 15 recordings, so the eye rule picks an arbitrary component there. The main variant removes it. The notebook discloses this, and the template-only and list variants bound the effect. For fig3c-frn-pe-anxiety, template-only at the Methods baseline loses significance (p = 0.107).
4. **[does not affect a conclusion] Cell 79.** For fig3c-frn-pe-anxiety-specific, the criterion's variant uses the correlation of the pair that differs. FRN-PE with TAI against reward coupling with TAI could therefore have been run without the depression score. It was neither run nor mentioned.
5. **[does not affect a conclusion] Cell 39.** A missing entry in the authors' component list is silently replaced by component 1, where the authors' code would remove nothing. The only case is sub-038 (participant 544), who is excluded from the main tests.
6. **[does not affect a conclusion] Cell 60.** The code-baseline variants are computed but left out of the table. P3-N2 does not depend on baseline. The Rew-P split could change, though p is below 0.003 in every row shown.
7. **[does not affect a conclusion] Cell 10.** It says the code differs from the Methods in "two places that matter". The claims file also lists the mastoid order and the frequency bins. Both are run as variants, so only the text is incomplete.
8. **[does not affect a conclusion] Pre-interpolated channels.** The README says some files already had channels interpolated. The notebook does not mention this, and `process` counts only its own interpolations when setting the number of ICA components.
9. **[does not affect a conclusion] Cell 17.** The DEP trial count is 247 against the paper's 256 (t = 1.28 against 1.61). The gap is not discussed.
10. **[does not affect a conclusion] Cell 80.** The sLORETA block rests on prose only; no output shows the failed download.

**Checks that passed:**
- Reported numbers derive from the loaded data. The paper's values are typed in only for comparison.
- Units are right: electrode positions are in mm, so the 30 mm blink template is valid.
- The keypad reversal is correct, supported by the feedback rates and `STEP1_PREPROC.m`.
- Meng's test, the Sobel formula, tertiles, regions and time windows match the deposited code.
- Synthetic tests behaved as expected for the RL fit, Spearman map, wavelet power, ERP filter, clustering and trial parsing.
- There is no train/test leakage: the regions are fixed from the paper.
- I found no place where the claims file misreads the paper.

## C. What I could not check

- **Effect of the FASTER distance formula.** The flagged channels per participant under polar distance, with the main correlations recomputed, would settle problem 1.
- **ICA quality.** Picard replaces runica, and component choice matters for FRN-PE coupling. Component maps, or a runica comparison on a few recordings, would help.
- **Rank after earlier interpolation.** The data rank per recording beside the number of components would settle problem 8.
- **Meng comparison in problem 4.** It needs the Spearman rho between FRN-PE and reward coupling in DEP, which is not printed.
- **RL model against the authors' scripts.** `MODEL_RL.m`, `SETUP_RLMEM.m` and `Vanilla*.m` are not in the snapshot, so I checked only against the claims file and the paper's equations.
- **The rule excluding PRED+CT d006.** The paper names that deposit as holding all its data. `docs/protocol.md` was not among my files, so I could not confirm that the protocol bars it.
- **EEG numbers end to end.** I did not download recordings or re-run the notebook, as instructed.
