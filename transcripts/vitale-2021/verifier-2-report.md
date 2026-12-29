# Round 2 verification: vitale-2021-01 (Vitale et al. 2021, EBRAINS YJFW-HPY v1)

Counts are taken from the claims file and the attempt record. There are 29 claims and 29 outcomes: 10 reproduced, 4 partially reproduced, 4 not reproduced and 11 blocked (data missing).

## 1. Outcomes and assumptions

I agree with all 29 outcomes. Each one follows its criterion in the claims file when applied to the printed outputs.

- **Blocked (11 claims).** I agree with all of them. The dataset has no 1-month recordings, no resting potentials or holding currents, and no biochemistry (cells 3, 4, 7 and 10).
- **fig2e-tau-4m, reproduced.** The direct fit gives AD faster at all four currents and slower at none (cells 21 and 22).
- **fig2e-tau-10m-faster, partially reproduced.** The eFEL fit is significant at -200 pA (p_b 0.040), and AD is faster in mean at all four currents.
- **fig2e-tau-falls-with-hyperpolarization and fig3a-sag-present, reproduced.** I agree, with one note: the criterion asks for all six groups, and these were tested on the four present. That is stated as a deviation in each case.
- **fig3a-sag-1m-4m-unchanged, not reproduced.** At 4m, three of four currents are significant (cell 31).
- **fig3a-sag-10m-smaller, partially reproduced.** Only -50 pA is significant (p_b 0.048).
- **table2-ih-model-10m, not reproduced.** Part 1 fails under RMSE, MAE and MSE (one trace has MSE 0.365; cell 34). That alone rules out a partial outcome. The refits also reverse the direction of the effect (cell 36).
- **AP width at 4m, reproduced; dV/dt, reproduced.** I agree (cells 40 and 48).
- **fig4a-apwidth-10m-narrower, partially reproduced; discussion-apwidth-narrowing-size, reproduced.** Both are marked `assumed: true`. The assumption is that the -10 mV threshold applies to traces shifted by -15 mV. It is stated in the deviations and is reasonable:
  - the ModelDB traces are dataset sweeps offset by exactly 15.0 mV (residual standard deviation at most 0.0002 mV; cell 17);
  - Table S2's voltage_base is about 15 mV below the files (cell 16).

  Other outcomes that use the shift come out the same without it, so they rightly carry no flag.
- **Spike count, instantaneous frequency and first-ISI claims.** I agree with all of them (cells 51, 54 and 59).
- **supp-other-features-mostly-unchanged, reproduced.** 4 of 112 comparisons are significant (cell 62).
- **table3-classify-genotype-by-age, partially reproduced.** Every reading is above chance, but no reading puts both ages within tolerance (cell 65).

## 2. Text against the printed outputs

Almost every sentence checks against the outputs. Five small mismatches remain. None of them changes an outcome.

1. **AP width at 4m, half-width p-values.** The attempt record says: "The half-width reading gives no significant current from 100 to 350 pA (p 0.086 to 0.127)". In cell 39, half-width at shift 15 over 100 to 350 pA gives p 0.094 to 0.127. The 0.086 is the 400 pA value.
2. **Spikes that barely cross the threshold.** Cell 43 and the attempt record both say: "first spikes that peak less than 1 mV above the -10 mV threshold … at 100 to 250 pA". In cell 42, 191122001_rita_S77 at 150 pA peaks at -8.96 mV, which is 1.04 mV above the threshold.
3. **README.** The README says: "while the 4-month outcomes stay as they are". In cell 73, the 4m sag claim comes out reproduced on 74 of the 1768 subsets.
4. **Cell 75.** It says the three 10m outcomes are "not reproduced on 50% to 62% of the subsets". For the AP width claim, the figure is 2294 of 4620, which is 49.7% (cell 73).
5. **Cell 52.** It says: "smallest p at 350 or 400 pA: 0.089, unshifted p_t". The within-step variant gives 0.087 at 350 pA unshifted (cell 51). As a minor rounding point, the record gives the MSE range as "0.11 to 0.36"; the printed maximum is 0.365 (cell 34).

Everything else checks against cells 4 to 77, including all p-values, means, tolerance flags, subset counts, refit values and classification accuracies. That covers every other "**Result:" sentence, the Summary, the rest of the README, and the attempt record's notes and findings.

The attempt record's `results` give my round-1 reasons faithfully and in my wording. For fig3a-sag-10m-smaller, my round-1 reason said the means were within tolerance. That was wrong: cell 77 shows two of the four just outside. The record keeps my reason as written and corrects it in the response, which is the right way to handle it.

## 3. Round-1 points

**Resolved:**
- **Point 1, cell selection.** Cell 10 adds a per-cell table, and cells 72 to 75 re-run every borderline claim on every possible subset of the size the paper used. The results are disclosed in the notes.
- **Point 2, refit convergence.** Cell 36 shows status, number of evaluations and number of Jacobian evaluations, from two starts, all stopping on a tolerance. The author's correction is right: nfev does not include the Jacobian evaluations, so my estimate of about 6 iterations was wrong.
- **Point 3, NEURON setup.** Cell 35 shows that the morphology lengths equal the SWC file's, the unparsed lines are empty comment lines, the settings are printed, and the unmodified Figure3D.hoc gives the same traces to within 5e-7 mV.
- **Point 4, the untested 4m half of the model claim.** I accept the reply: ModelDB has no 4m traces, and the claim stays blocked on its 1m half either way.
- **Point 5.** The closest-pair difference is corrected to 0.14 mV (cell 11).
- **Point 6.** The file suffix is now confirmed against the Knowledge Graph subjects (cell 10).
- **Points 9 and 10.** Both are now stated as deviations.
- **Point 8.** No change was needed.
- **Section C items.** Package versions are printed (cell 1), and there is a consolidated table of expected against measured values (cell 77). I accept on the author's word that the data descriptor holds no resting potentials or exclusion lists, and that the `taul` formula matches h.mod. I cannot check either from these files.

**Point 7 is resolved but opened a new issue.** The width screen (cell 42) shows that AP_width is affected too, not only the half-width.

**What remains that bears on a conclusion** (all disclosed):
- **fig4a-apwidth-10m-narrower.** The partial outcome rests on three things:
  - the -15 mV shift;
  - one comparison at p_b 0.049 that includes a 0.1 ms width from a spike that barely crosses the threshold (without the four implausible widths, nothing is significant);
  - using all 43 neurons (not reproduced on 2294 of 4620 subsets).

  I accept the partial outcome because the claims file takes eFEL AP_width as it comes. Not reproduced would also be a defensible reading.
- **fig2e-tau-10m-faster and fig3a-sag-10m-smaller.** Each partial outcome rests on a single comparison near 0.05. They come out not reproduced on 2379 and 2854 of the 4620 subsets respectively.
- **table2-ih-model-10m.** The paper does not say which error measure its 0.3 mV threshold uses. The outcome is the same under all three measures, so this does not change it.

## 4. Critical findings

No finding is rated `critical`.

I checked the other ratings:
- **Finding 1 (data missing), rated major.** Correct: main analyses are blocked and a user would notice. Cell 7 shows no 1m recordings and a holding command of 0.
- **Finding 3 (the unstated -15 mV offset), rated minor.** Acceptable. The files hold the recorded voltages, which are not wrong. Cells 16 and 17 show the offset, and it changes only the 10m AP width outcome.
- **Finding 4 (descriptor errors, rated minor).** It names no cell. The file side is shown in cell 4.
- **Findings 2 and 5, rated minor.** Supported by cells 6, 8 and 10.
