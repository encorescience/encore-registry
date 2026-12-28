## A. Outcomes per claim

The claims file has 29 claims. My outcomes: 10 reproduced, 4 partially reproduced, 4 not reproduced, 11 blocked.

| Claim | Outcome | Reason |
|---|---|---|
| fig1b-abeta-load-rises | blocked (data_missing) | The archive listing has 73 ABF files and 2 PDFs, with no ELISA data. |
| fig1a-immunoblot | blocked (data_missing) | No immunoblot data in the archive. |
| fig2a-input-resistance-unchanged | blocked (data_missing) | The holding command is 0 in every header, and the KG subject and sample records have no RMP or holding-current attributes. The method-2 variant (cell 52) shows no difference: p 0.066, 0.907, 0.124, 0.752. |
| fig2b-rmp-unchanged | blocked (data_missing) | The RMP is not stored. The pre-step baseline is the held potential, not the RMP. |
| fig2e-tau-1m-slower | blocked (data_missing) | There are no 1-month recordings. KG subject ages are only "3 - 4 month" and "9 - 10 month". |
| fig2e-tau-4m | reproduced | With the direct fit (cell 20), AD is significantly faster at all four currents (−50 pA p 0.002) and slower at none. The eFEL reading misses at −50 pA (p_b 0.066) only because of one failed 244 ms fit; without it p = 0.014 (cell 21). The means are off: WT 19.6 ms against 17.4±0.8. |
| fig2e-tau-10m-faster | partially_reproduced | Only eFEL with the reading (b) test (Mann-Whitney) reaches significance, at −200 pA (p 0.040). AD is faster in mean at all four currents (cells 19 and 20). |
| fig2e-tau-falls-with-hyperpolarization | reproduced (4m and 10m only; 1m blocked) | With the direct fit, all four groups present decline monotonically, with reductions of 20.4 to 28.7%, inside 18.9 to 35.2% (cell 23). |
| fig3a-sag-present | reproduced (4 groups) | All mean sags are above 0 and grow from −50 to −200 pA (cell 25). |
| fig3a-sag-1m-4m-unchanged | not_reproduced | At 4m, AD sag is significantly smaller at −200, −100 and −50 pA (p_b 0.024, 0.014, 0.035; cell 26). Every AD mouse sits below every WT mouse at −200 pA. The 1m part is blocked. |
| fig3a-sag-10m-smaller | partially_reproduced | Significant only at −50 pA (p_b 0.048). At −200 pA p is 0.192. The means at both currents are within tolerance (cell 26). |
| table2-ih-model-10m | not_reproduced | Part 1 fails. With the Table 2 parameters, RMSE is 0.34 to 0.60 mV and MAE 0.26 to 0.37 mV, above 0.3; MSE is above 0.3 only for AD at −150 pA (0.365). Part 2's refit has a lower error than Table 2, with AD/WT ratios of 0.29 (conductance) and 0.18 (kl), against about 1.5 in the paper (cells 28 and 29). See problems 2 and 3. |
| table2-ih-model-1m-4m | blocked (data_missing) | The 1m data are missing. The 4m half could have been run (problem 4). |
| fig4a-apwidth-1m-wider | blocked (data_missing) | No 1-month recordings. |
| fig4a-apwidth-4m-narrower | reproduced | With AP_width, AD is significantly narrower at 6 of 6 currents and wider at none, under both shifts and both tests (cell 32). At 300 pA, AD is 0.88 against 0.93±0.03. |
| fig4a-apwidth-10m-narrower | partially_reproduced | With shift 15, AP_width is significant at one current only (250 pA, p_b 0.049). With shift 0, none is (cell 32). |
| discussion-apwidth-narrowing-size | reproduced | With shift 15 and AP_width, narrowing is 13.8% and 14.7% at 4m and 9.9% and 9.2% at 10m, all inside 9 to 16.5% (cell 34). The 10m values sit at the edge, and with shift 0 the 10m value is 3.5%. |
| fig4c-dvdt-unchanged | reproduced (4m and 10m; 1m blocked) | Peak dV/dt: p_t 0.433 and 0.835. Mean dV/dt: 0.865 and 0.202 (cell 36). |
| fig5b-spikecount-1m-lower | blocked (data_missing) | No 1-month recordings. |
| fig5b-spikecount-4m-normal | reproduced | At 350 and 400 pA, p_b is 0.426 and 1.000. The 50 pA deficit in Table S4 also appears here (1.8 against 4.2, p_b 0.033; cell 38). |
| fig5b-spikecount-10m-higher | not_reproduced | AD is higher in mean, but p is 0.094 to 0.156 at 350 and 400 pA under every reading and shift. Both groups' means are about 2.3 spikes below the paper's, outside tolerance (cell 38). |
| fig6b-instfreq-1m-lower | blocked (data_missing) | No 1-month recordings. |
| fig6b-instfreq-4m-normal | reproduced | No ISI is significant under any reading, shift or test (cell 40). |
| fig6b-instfreq-10m-lower | not_reproduced | AD is higher in mean at all 10 ISIs under every reading, and significantly higher at ISI 1 under readings a and b. Under reading c, WT-10m matches Table S4 to within 1%, while AD-10m is 34% above it (cells 40 and 42). |
| tables3-first-isi-10m-higher | reproduced | With shift 15 and the t-test, p is 0.026, 0.013 and 0.022 at 300, 350 and 400 pA. Means are within tolerance except AD at 400 pA (164.4 against 172.1±5.7; cell 44). |
| supp-other-features-mostly-unchanged | reproduced (4m and 10m; 1m blocked) | 4 of 112 comparisons are significant (3.6%), all 4 among the table's 6 (cell 46). |
| table3-classify-genotype-by-age | partially_reproduced | No sample reading puts both ages in tolerance: (a) 82.6 and 78.1, (b) 82.9 and 75.7, (c) 72.7 and 62.6. All are above chance (56.7% and 51.2%; cell 48). The 1m data are missing. |
| table3-classify-genotype-pooled | blocked (data_missing) | Pooling needs the 1m traces. The 4m and 10m variant gives 75.6% against 53.4% chance. |
| table3-classify-age | blocked (data_missing) | A three-age classification needs 1m. The two-age variants are not the paper's test. |

Three cross-checks support the −15 mV shift the notebook applies. The ModelDB traces are dataset sweeps offset by exactly 15.000 mV (residual SD under 0.001 mV; cell 15). voltage_base sits 15 mV above Table S2 (cell 14). With the shift, first-ISI and WT instantaneous frequencies match Tables S3 and S4. The one outcome that depends on the shift is fig4a-apwidth-10m-narrower, and the narrowing-size claim at 10m.

## B. Problems

1. **[affects a conclusion]** Cell 8, `load_cells`: cell selection. The dataset has 73 neurons where the paper has 67 at these ages: 1, 2, 2 and 1 extra in WT-4m, AD-4m, WT-10m and AD-10m. The notebook uses all 73. It does not try to identify the paper's exclusions, and it runs no sensitivity analysis, such as leaving out each candidate extra cell. That leaves several outcomes resting on single comparisons near 0.05 open:
   - tau-10m, p_b 0.040
   - sag-10m, p_b 0.048
   - apwidth-10m, p_b 0.049
   - spike count 10m, p about 0.09 to 0.15
   - sag at 4m

   The spike-count means at 10m are about 2.3 below the paper's in both groups, which is consistent with a different cell set.
2. **[does not affect a conclusion]** Cell 29, `refit`: the refit was called with `max_nfev=60`, although the helper's default is 400. With 9 parameters and finite differences, that is about 6 iterations. There is no convergence status and no multi-start, so the 0.29 and 0.18 ratios do not show where a full fit lands. It does show that a lower-error parameter set exists far from Table 2. The outcome is set by part 1 anyway.
3. **[affects a conclusion]** Cell 28, `IhModel`: NEURON printed "could not parse" for lines 5 to 15 of `fx_CA1_8.CNG.swc`. The notebook never checks that the morphology loaded fully, or that dt, v_init, celsius and the holding current match the ModelDB run. Part 1's errors (RMSE 0.34 to 0.60) are close to the 0.3 threshold, the error measure is unstated, and MSE passes 5 of 6 traces. So the table2-ih-model-10m outcome depends on this unverified setup.
4. **[does not affect a conclusion]** table2-ih-model-1m-4m: the 4m half (WT-4m against AD-4m refits) was testable with these data and was not run. The claim stays blocked because the 1m half is missing.
5. **[does not affect a conclusion]** Cell 9: the text says the closest pair differs by 0.36 mV, but the output of cell 6 shows 0.138 mV.
6. **[does not affect a conclusion]** `load_cells`: the notebook treats "suffix = mouse" as an assumption. The KG specimen metadata confirms it: there are 13 subjects (S22 to S96), samples are named `sub-S22_sample-191202004R` and so on, and control subjects are labelled. The notebook could have confirmed this instead of assuming it.
7. **[does not affect a conclusion]** `features`, `spike_half_width`: failed detections are not screened (maximum 60.5 ms; AD-10m mean at 150 pA is 3.85 ms). Only the half-width reading is affected, and it is not the deciding reading.
8. **[does not affect a conclusion]** fig4c reading (b): the claims file defines it as mean dV/dt from spike onset to the AHP minimum. That reduces to (V_AHP − V_onset)/duration and does not measure the sodium-driven upstroke. The notebook implements it faithfully. This is a weakness in the claims file, not a misreading of the paper, and reading (a) decides the outcome.
9. **[does not affect a conclusion]** `features`: `min_v_between` averages over intervals within a trace. This is an author choice not stated as an assumption.
10. **[does not affect a conclusion]** `cv_accuracy`: it uses sklearn's native NaN handling in place of MATLAB's surrogate splits, and the difference is unstated. Random folds by trace let a neuron's traces fall in both training and test sets, as the claim's reading allows. Grouping folds by neuron drops accuracy to 60 to 69%. The outcome is partial either way.

I tested the helpers on synthetic inputs:
- `tau_fit` recovers the true tau on a pure exponential. With a sag added it underestimates tau by about 10%, which comes from fitting from onset to the voltage minimum.
- `dvdt_first_spike` and `compare` give correct values.
- With eFEL 5.7, `AP_width` is measured at the Threshold setting, which is why it depends on the shift. `ISI_values` drops the first ISI.

## C. What I could not check

- Which cells the paper excluded. A per-cell table (group, mouse, investigator, baseline) plus a leave-one-out or drop-the-extras re-run of the borderline comparisons would settle problem 1.
- Whether the NEURON model matches the ModelDB run. Printing the number of sections and total dendritic length after loading, h.dt, v_init and celsius, and comparing with a run of the unmodified Figure3D.hoc, would settle problem 3.
- Refit convergence. `least_squares` status, cost and nfev at the default budget, from several starts, would settle problem 2.
- The `taul` formula in cell 29 against h.mod. I did not fetch ModelDB to compare.
- Package versions (eFEL, sklearn, NEURON, pyabf). The notebook does not print them.
- The data-descriptor PDF. I did not download it, so I could not confirm whether it holds RMP values or exclusion lists.
- A consolidated table of every expected value in the claims file against the notebook's mean, with an in-tolerance flag, would have made the tolerance checks direct. I computed them by hand from the per-claim outputs.
