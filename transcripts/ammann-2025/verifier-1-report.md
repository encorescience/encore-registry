## A. Outcomes

Tested: 15 claims. Blocked: 15 claims.

| Claim | Outcome | Reason |
|---|---|---|
| `tables2-rmt-test-amplitude-similar` | reproduced | Cell 15: BF+0 is 0.352 (RMT) and 0.580 (test MEP), both below 1. All four means are within tolerance (47.14/46.3; 1.467/1.347). |
| `fig2ab-isi-similar` | reproduced | Cell 18: the BFincl of interval is 0.24/0.162 (PD) and 0.353/0.192 (HC), below 1 under both subject-term readings. |
| `fig2-hemispheres-similar` | reproduced | Cell 20: BFincl is 0.478/0.417 (PD) and 0.81/0.667 (HC), and the paired BF+0 is 0.551. All are below 1, and the four means are within tolerance. |
| `fig2c-sici-reduced-in-pd` | reproduced | Cell 22: -39.8 against -58.6%, BF+0 = 3.57 (above 3). The margin is thin: 2.57 without the outlier, a variant the criterion does not use. |
| `fig2d-sici-updrs-no-correlation` | reproduced | Cell 24: r = 0.149 (BF 0.488) and tau = 0.128 (BF 0.727). Both BFs are at most 3, and also below 1. |
| `fig3a-sst12-lower-in-pd` | reproduced | Cell 26: 6.6 against 9.34, BF-0 = 7.98e4. |
| `fig3b-deficit-not-item-specific` | reproduced | Cell 29: BFincl is 4.09e9 (items), 8.27e3 (group) and 0.00686 (interaction). |
| `anosmia-proportions` | partially_reproduced | Cell 31: patients 23/45 = 51.1%. Controls are 2/35 = 5.7%, outside 9.3 ± 0.93. |
| `fig3c-sst12-updrs-no-correlation` | reproduced | Cell 33: r = -0.163 (BF 0.552) and tau = -0.067 (BF 0.351). |
| `fig4a-sici-sst12-all` | reproduced | Cell 35: r = -0.501 (BF 1.46e4) and tau = -0.341 (BF 5.55e3). |
| `fig4b-sici-sst12-patients` | reproduced | Cell 38: r = -0.454 (BF 38.4) and tau = -0.318 (BF 39.1). Both BFs are above 10. |
| `fig4c-sici-sst12-controls` | reproduced | Cell 40: r = -0.496 (BF 34.6) and tau = -0.304 (BF 10.6). |
| `supp-facilitation-not-increased` | reproduced | Cell 42: BF+0 is 0.217 (ICF) and 0.0954 (SICF), both below 1/3. |
| `supp-icf-sst12-correlation` | partially_reproduced | Cell 44: all six coefficients are within tolerance under reading (a), and the patient and control levels hold. The all-subject Pearson BF-0 is 3.09 to 3.10 in every reading, just above the required maximum of 3. |
| `supp-sicf-sst12-correlation` | partially_reproduced | Cell 46: both absences hold and the patients' coefficients are negative. No reading puts the patients' r within -0.27 ± 0.027: it is -0.237 in (a) and -0.318 in (b) and (c). |
| `tables1-groups-matched` | blocked (data_missing) | No age or gender. |
| `sici-lateralized-updrs-no-correlation` | blocked (data_missing) | Only the total MDS-UPDRS-III is deposited. |
| `fig4d-sici-sst12-levodopa-naive` | blocked (metadata_insufficient) | The recordings are present, but no field marks the 20 levodopa-naive patients. |
| `figs1a-sst12-age-controls` | blocked (data_missing) | No age. |
| `figs1b-sst12-age-patients` | blocked (data_missing) | No age. |
| `figs1c-sici-age-controls` | blocked (data_missing) | No age. |
| `figs1d-sici-age-patients` | blocked (data_missing) | No age. |
| `partial-age-sici-sst12-all-and-patients` | blocked (data_missing) | No age. |
| `partial-age-sici-sst12-controls` | blocked (data_missing) | No age. |
| `fig5a-pd-not-moderator-sici-predicts-sst12` | blocked (data_missing) | The criterion's model needs age. |
| `fig5b-pd-not-moderator-sst12-predicts-sici` | blocked (data_missing) | Same. |
| `fig5cd-indirect-effect-favours-model-1` | blocked (data_missing) | The mediation needs age as background confounder. |
| `fig5cd-direct-effect-equal` | blocked (data_missing) | Same. |
| `supp-pd-not-moderator-facilitation` | blocked (data_missing) | The criterion uses the fig5a model, which needs age. See B3. |
| `supp-only-sici-predicts-sst12` | blocked (data_missing) | Regressions (2) and (3) need age. Regression (1) is testable and meets its part: SICI 3040, ICF 0.346, SICF 0.537 (cell 48). ICF is barely above 1/3. |

**Archive check.** The Zenodo API lists one version and one file, `RAW data.zip`, with the size and MD5 the notebook uses. The description names only the recordings, SST-12, total UPDRS III and RMT. This agrees with the columns and file list in cell 8. No blocked claim can be fully tested from the listed contents; only regression (1) can be tested in part.

## B. Problems

I found none that affects a conclusion.

1. [does not affect a conclusion] **SICF differs from the paper without explanation (cell 46).** In controls r = +0.20 against -0.01 printed, and tau = +0.147 against -0.03. Across all subjects r = +0.042 against -0.08. SICI and ICF match closely, so something specific to SICF probably differs. The state, median and single-interval variants do not resolve it.
2. [does not affect a conclusion] **Pooling states 1 and 8 is an inference (`CONDITIONS`, cells 4 and 6).** It is reasonable: the artifacts are identical and the 14 trials match Data S1. It matters for one variant: with state 8 alone, `fig4c` has BF 8.69 and 2.69, which would be partial. The all-trials reading fits the paper best.
3. [does not affect a conclusion] **Possible over-reading in the claims file, `supp-pd-not-moderator-facilitation`.** Data S1 does not say that age was in the ICF and SICF moderation models.
   - Without age, cell 48 gives 0.858 and 0.388 for ICF with the outlier, close to the printed 0.91 and 0.39.
   - SICF does not match: 1.37 and 1.53, against 0.53 and 0.45.
   - Without the outlier, one SICF value is 3.75, above the criterion's bound of 3. The two outlier readings would therefore disagree if age were dropped.
4. [does not affect a conclusion] **Overstatement in cell 6.** It says the states are named by the artifacts "in every recording". Cell 4 shows the SICF order 1.2 < 1.4 < 1.6 ms in 155 of 160. All three intervals are pooled, so the main SICF result does not depend on this order.
5. [does not affect a conclusion] **Target muscle is inferred from the larger response (`load_recording`).** The assumption is stated and well supported: opposite hands in all 80 subjects, median ratio 42. PD41 MA is weak, at 1.8.
6. [does not affect a conclusion] **Patients' RMT labels conflict with the recordings (cells 9 and 11).** The notebook discloses this. Only the mean of the two hemispheres is used, and it matches Table S2 exactly.
7. [does not affect a conclusion] **Partly circular support for subject matching (cell 11).** Agreement of the SICI–SST-12 correlation with the paper is offered as evidence for the match. The prefix-and-number key and the complete 80-to-80 match are sufficient without it.
8. [does not affect a conclusion] **Small residual differences in SICI.** The outlier is 134.9% against 137.7%, and the control hemisphere F is 2.41 against 2.77. This suggests a small undocumented processing difference.

**Checks that passed**
- **Method choices:** the MEP window (10 to 60 ms), percent change, weighted pooling, hemisphere averaging, outlier handling and test directions follow the claims file. There is no train/test split, so no leakage, and no chance level applies.
- **t-test and correlation helpers:** they return the printed Bayes factors from the printed statistics, within rounding.
- **ANOVA helpers:** `rm_anova` and `mixed_anova` agree with an independent brute-force marginal likelihood on synthetic data, within about 3%.
- **Other helpers:** `bf_regression` matches direct integration, `mediation` is close to a bootstrap, and `change` returns the expected value.
- **Claims file:** its test statistics, p-values, intervals and Bayes factors agree with the Table S2 picture. I found no misreading that changes a tested outcome.

## C. What I could not check

- **The raw data steps.** I did not download the data, so state decoding, muscle choice and trial counts rest on the printed outputs. A per-subject table (SICI, ICF, SICF, test MEP, SST-12, UPDRS, chosen muscle) would let me recompute every test.
- **Whether levodopa-naive patients can be identified indirectly.** Codes carry prefixes such as PD, SMACR and STN. Patient counts and mean UPDRS per prefix, set against Table S1 (n = 20, 13.3 ± 7.2), would show whether a prefix is a candidate. Even a match would be an inference, not a label.
- **The cause of the SICF mismatch.** SICF per subject and interval, with the mean waveforms after the test stimulus, would help. The notebook plots waveforms only for the test stimulus and SICI.
- **PD41 MA.** The affected results with this recording's other FDI, or without the subject, would show whether it matters.
- **The archive's internal file list.** The API's container listing returned 403, so the contents of the zip rest on cell 8.
