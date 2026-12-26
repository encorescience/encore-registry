# Round 1 verifier report: Blackwell et al. 2020, DRYAD:1t61c80 v78699

"Code reading" is the reading the notebook says the deposited code uses. It is treated as decisive because the claims-file header says the author follows the code where it settles an open detail. `docs/` is not in my directory, so I could not read `docs/protocol.md` or the archive page.

## A. Outcomes

Of the 49 claims: 36 reproduced, 6 partially reproduced, 6 not reproduced, 1 blocked.

| Claim | Outcome | Reason |
|---|---|---|
| fig1d-opsin-expression-ic | blocked (data_missing) | Needs histology. The API lists only `Blackwell2019.zip` and `README.txt`; the usage note describes spike times and code. |
| fig2c-chr2-laser-alone-increase | partially_reproduced | 1, 5 and 250 ms are significant (p=0.00053, 0.0027, 0.005). The 1 ms ON mean is 6.29 against 5.6±0.6, and 25 ms fails (p=0.36). No shown window passes everything. |
| fig2c-chr2-change-not-normal | reproduced | Cell 23: KS p ≤ 2.8e-12 at all durations. All eight means and medians are within tolerance. |
| fig2d-archt-laser-alone-little-change | reproduced | The largest mean change is 0.39 Hz, below the 0.7 Hz bound. The 25 and 250 ms means are within tolerance. |
| fig2d-archt-change-normal | reproduced | Code reading: p=0.52, 0.89, 1, 0.82. This depends on the reading: raw changes in Hz give p=0.044 at 5 ms. |
| fig2e-chr2-click-response-decrease | reproduced | 10.38 against 10.72 Hz, p=0.001. |
| fig2e-chr2-click-spontaneous-increase | reproduced | 5.01 against 4.29 Hz, p=0.0033 in the 250 ms window. The last 50 ms alone gives p=0.2. |
| fig2f-archt-clicks-no-effect | reproduced | Reading (a)(i) p=0.42; spontaneous p=0.77. |
| fig3a-chr2-spontaneous-increase | reproduced | p=0.022 and 8.6e-6, means match. At -100 ms, readings (a), (b), (c) and `indep` give p=0.35, 0.23, 0.054 and 0.12. |
| fig3a-chr2-magnitude-decrease | reproduced | p=3.2e-5, 1.4e-6 and 0.0034, all means within tolerance. |
| fig3b-archt-tones-no-effect | reproduced | Code reading: every judged p ≥ 0.077. Literal reading (a) gives p=0.0013 for magnitude at -20 ms (problem 6). |
| fig3s1-chr2-noise-correlations | not_reproduced | Main reading at -100 ms: tone p=5.4e-5, spontaneous p=0.013. The authors' own correlations give 6.5e-5 and 0.0022. The means match the paper. |
| fig3s2-ac-example-units | reproduced | One deposited unit per opsin. Both rates rise (ChR2) or fall (ArchT) at -100 and -20 ms. |
| fig4a-chr2-sparseness-decrease | reproduced | Code window (50 ms): five p-values as printed, 10/10 means within tolerance. At the claims file's 75 ms, 3 of 10 means miss, which would be partial. |
| fig4a-chr2-sparseness-other-units | reproduced | No significant decrease in either window. |
| fig4b-archt-sparseness-little-effect | partially_reproduced | Changes are 2.1 to 2.8% of OFF, below 4%, but 3 of 6 means miss. The printed means of the two magnitude subsets appear exchanged. |
| fig5a-dcic-spontaneous-increase | reproduced | p=0.02 and 2.8e-7, means within tolerance. |
| fig5a-dcic-magnitude-decrease | reproduced | p=3.4e-6 and 6.3e-7, means within tolerance. |
| fig5b-cnic-little-change | partially_reproduced | Absence part holds (p ≥ 0.25) and +8 ms gives p=0.0027. ON is 11.74 against 13±1.2, out of tolerance. The printed 13 and 13.6 equal the notebook's -100 ms means (13.04, 13.58). |
| fig5c-dcic-sparseness-decrease | reproduced | Code window: five p-values and 10/10 means match. At 75 ms, 2 of 10 miss. |
| fig5d-cnic-sparseness-no-effect | reproduced | All p ≥ 0.1 in both windows. |
| fig5-matched-rates-below-40hz | reproduced | All five p<0.05. The filter drops no DCIC unit and one CNIC unit, so it hardly tests anything beyond Figure 5A. |
| fig6b-linear-fits | reproduced | Sorted, scaled, 84 ms: 12/12 within tolerance. At the claims file's 75 ms it is 10/12, which would be partial. |
| fig6c-top7-tone-evoked-response | reproduced | Direction is a decrease: 18.50 against 19.01 (p=0.018) and 16.91 against 17.32 (p=0.007). The paper's words are right and its ON and OFF values are exchanged. |
| fig6d-best-frequency-little-effect | not_reproduced | Magnitude decrease at +8 ms gives p=0.022, 0.020 and 0.005 in the three variants. The paper's spontaneous increase at -100 ms gives p=0.29. The printed 0.022 seems to belong to the other subset. |
| fig7-drc-rate-subsets | reproduced | 56 decreased, 47 increased by sign; 55 and 47 by test. Restricted to tone-responsive units: 44 and 40. |
| fig7b-lobe-persistence | partially_reproduced | Main seed: 59.6, 69.2, 73.5, 70.9%. Both are lower in increased units, but two values miss. The negative-lobe ordering reverses in 2 of 5 seeds. |
| fig7c-increased-units-positive-lobes-shrink | partially_reproduced | Three positive decreases are significant (p=0.0054, 0.0036, 0.00083) and negatives are unchanged. Means miss, e.g. ON width 36.6 against 30.3±1.8 ms. |
| fig7c-decreased-units-temporal-width | not_reproduced | Temporal width p=0.66 and 0.43, and not significant for any seed. Only the authors' deposited lobes give 0.026 and 0.02. |
| fig8b-pv-activation-ic-no-effect | reproduced | Authors' PSTHs, n=223: p=0.33 and 0.35. |
| fig8c-pv-activation-ic-sparseness | not_reproduced | 75 ms, 3 loudest: magnitude decrease p=0.0031, increase p=1.8e-5. All units together p=0.26 (problems 2 to 4). |
| fig8d-pv-suppression-ic-no-effect | reproduced | n=46: p=0.074 and 0.81. |
| fig8e-pv-suppression-ic-sparseness | not_reproduced | Sparseness falls, 0.258 against 0.293, p=0.094, with only 6 of 11 units. The printed values appear only with the authors' list at 0 dB SPL, and that list does not hold magnitude-decrease units. Weak evidence. |
| fig8f-pv-activation-ac-suppression | reproduced | p=2.2e-9 and 8e-7, means match. Raw spikes agree. |
| fig8g-pv-activation-ac-sparseness | reproduced | 0.593 against 0.421, p=3.3e-12 at 50 ms. At 75 ms the test holds but the means miss. |
| fig8hk-pv-all-layers | reproduced | All six groups have the right direction. Granular ArchT is not significant (p=0.1). |
| fig8i-pv-suppression-ac-spontaneous | reproduced | Spontaneous p=5.2e-5, means match. Magnitude p=0.066. |
| fig8j-pv-suppression-ac-sparseness | reproduced | 0.338 against 0.408, p=3.8e-5. |
| fig8s1-pv-activation-ic-by-state | reproduced | 57-unit awake set p=0.78, all 85 awake p=0.88, anesthetized p=0.28. Means within tolerance. |
| fig8s1-pv-activation-ac-by-state | reproduced | p=0.00085 and 2.2e-7, means match. |
| fig9b-sst-activation-ic-no-effect | reproduced | Authors' PSTHs, n=105: p=0.28 and 0.29. The 64 units with raw spikes show a spontaneous decrease (p=0.031). |
| fig9c-sst-activation-ic-sparseness | reproduced | All subsets p ≥ 0.37, but on 64 of 105 units. |
| fig9d-sst-suppression-ic-spontaneous | reproduced | p=0.029, means match, magnitude p=0.85. This rests on the authors' PSTHs; the 92 raw units give p=0.14. |
| fig9e-sst-suppression-ic-sparseness | not_reproduced | Magnitude decrease p=0.0042, increase p=0.045. All units p=0.98 (problems 2 to 4). |
| fig9f-sst-activation-ac-suppression | reproduced | p=1.4e-12 and 1.3e-15, means match. |
| fig9g-sst-activation-ac-sparseness | reproduced | 0.694 against 0.467, p=1.6e-13 at 50 ms, with 12 units undefined. At 75 ms the OFF mean misses. |
| fig9hk-sst-all-layers | reproduced | All six groups have the right direction. The ArchT granular change is only +0.026 Hz (p=0.56). |
| fig9i-sst-suppression-ac-spontaneous | partially_reproduced | Spontaneous p=0.00081 and magnitude p=0.43. OFF is 3.26 against 2.2±0.38, out of tolerance. |
| fig9j-sst-suppression-ac-sparseness | reproduced | p=0.47 (50 ms) and 0.89 (75 ms). |

No claim states a chance level for a selection.

## B. Problems

1. **[affects a conclusion] STRF history is not taken from the concatenated chunks** (`drc_design`, cells 77 to 84).
   - The Methods and the criterion say the 250 ms chunks are concatenated, then the spectrogram before each spike is averaged.
   - The helper instead uses the true preceding stimulus, reaching up to 100 ms before the chunk. The notebook does not say so or run the other version.
   - In a synthetic test, the two versions correlated at 0.89 to 0.98. The notebook's STRFs correlate with the deposited ones at a median of only 0.92, unexplained. This could be the cause, but I did not confirm it.

2. **[affects a conclusion] Subset SD readings were not run** (`subsets`, cells 10, 90, 94, 113, 117).
   - The claims file gives SD over the unit's OFF trials (a) or over units (b). The notebook uses a third rule, SD over 1 ms bins of the smoothed PSTH.
   - That rule is well supported for the feedback cohorts (95 to 99% agreement). It is not validated by membership for PV and SST, where it decides 8c, 8e, 9c and 9e.

3. **[affects a conclusion] Subset sparseness tests are circular** (cells 49, 62, 90, 117).
   - Units are chosen by their magnitude change and then tested for sparseness on the same -100 ms trials.
   - In 8c and 9e the effect has opposite signs in the decrease and increase subsets and vanishes over all units, as selection on noise would produce. The criterion requires this test, but the notebook does not state the caveat.

4. **[affects a conclusion] PV and SST IC results are incomplete or not independent** (cells 85 to 94, 111 to 117).
   - Rates for 8b, 8d, 9b and 9d come from the authors' processed PSTHs. Raw spikes exist for only 209/223, 21/46, 64/105 and 92/177 units.
   - The notebook never tests whether raw spikes rebuild those PSTHs. There is a sign they do not: 52 magnitude-decrease units among 209 raw units, against 49 among all 223.

5. **[affects a conclusion] TOP7 for PV and SST ranks all 50 frequencies, 1 to 80 kHz** (`Interneuron.top3`, `psths`).
   - The Methods give 35 frequencies from 3 to 70 kHz. `in_sparse` applies that band but the ranking does not, and this is not disclosed.
   - It could change subset membership in 8c, 8e, 9c and 9e. The AC rate claims are safe, since the deposited PSTHs agree.

6. **[affects a conclusion] Some outcomes turn on code taking priority over the criterion's stated reading.**
   - Fig 3b: literal reading (a) gives not reproduced.
   - Figs 4a, 5c, 6b, 8g and 9g: the 75 ms window gives partial.
   - Fig 2d-normal: changes in Hz give not reproduced.
   - The notebook justifies the code choice and shows the alternatives. The conclusions should name this dependence.

7. **[affects a conclusion] Only one scrambling scheme was run** (`strfs`, cell 78).
   - The random-time scramble is stated as an assumption. Z-scoring over the pixels of the scrambled STRF is stated only in the helper docstring.
   - Neither was varied, yet the lobes differ from the authors' (OFF lobes 57/39/68/55 against 48/30/60/38, and larger). This bears on 7b and both 7c claims.

8. **[does not affect a conclusion] The authors' deposited lobes reproduce Figure 7B and 7C.** They are the paper's own output, so agreement only confirms the printed numbers. They should not decide an outcome.

9. **[does not affect a conclusion] The UNITS comparison uses the wrong window** (cell 8). Reading (a) takes the SD of 20 ms counts, where the Methods use 50 ms. This inflates the SD and lowers its 83 and 91 pass counts. The deposited selection is used regardless.

10. **[does not affect a conclusion] TOP7 rebuild is incomplete** (cells 6 and 7). About 16 to 20% of ChR2 units are not rebuilt exactly. "Probably ties" is not checked, but group means and p-values match the paper.

11. **[does not affect a conclusion] UNITS is not checked for the laser-alone and click recordings** (cells 19 and 28). Unit counts vary from 165 to 201, with no test of overlap with the tone-responsive units.

12. **[does not affect a conclusion] Units are treated as independent.** Mouse M3222 drives much of the ChR2 effect, e.g. +7.6 Hz at 5 ms against +0.3 to +1.2 Hz in the others. For noise correlations, sessions give p=0.18 (tone) and 0.044 (spontaneous). Near-duplicate units (cell 15) are reported but kept.

13. **[does not affect a conclusion] The mean comparison for fig5-matched-rates is missing** (cell 66). The criterion asks which means match. DCIC OFF at -20 ms does not: magnitude 14.71 against 12.6, spontaneous 2.33 against 4.9.

14. **[affects a conclusion] Claims file: inferences presented as method.** I found no misquotation; every quote is verbatim in the paper.
    - SPARSENESS fixes a 75 ms window without calling it open. The Methods give no window in that paragraph.
    - The four-subset test for 8c, 9c and 9e is inferred from the Figure 8E legend. Testing all units would make 8c and 9e reproduced.

**Helper checks that passed:** on synthetic inputs, `signrank` matched SciPy (exact and approximate), `smooth_gaus` kept a constant flat, `sparseness` gave its limits, and `tone_trials` placed spikes in the right bins. I found no training/test leakage, no unit error, and no result number typed in rather than computed.

## C. What I could not check

- **The authors' code.** The notebook cites `Figure2.m`, `Figure6.m`, `Sparseness.m`, `calcPreferredFreqsTC.m` and `amps = 1`, but prints none of it. Printing the relevant lines would settle problem 6.
- **The contents of the zip.** The API shows only the two top-level files. A printed file listing would confirm that there is no histology and no putative-excitatory label.
- **The cause of the 0.92 STRF correlation.** Needed: the same correlation and lobe tables with concatenated-chunk history, and with at least one other scramble.
- **Whether raw spikes rebuild the PV and SST PSTHs.** Needed: the cell 6 table for these cohorts, with ranking over 35 and over 50 frequencies.
- **Subset robustness.** Needed: 8c, 8e, 9c and 9e with SD readings (a) and (b), and with subsets defined on half the trials and tested on the other half.
- **Units lacking raw spikes.** Needed: a statement of whether the deposit holds tuning curves for them, which would allow full-cohort sparseness in 8c, 8e, 9c and 9e.
- **Fig 2 unit identity and laser trials.** Needed: the overlap with the 191 and 205 tone units, and evidence that every laser-alone trial had the laser (cell 20).
- **Stimulus table.** `Interneuron` assigns counts rather than adding them, so it assumes that each frequency, level and laser combination occurs once per repeat. A printed check would confirm it.
