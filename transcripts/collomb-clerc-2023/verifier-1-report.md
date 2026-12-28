## A. Outcomes

The claims file has 27 claims. The notebook tests 8 and blocks 19. There was no attempt record in my materials.

| Claim | My outcome | Reason |
|---|---|---|
| fig1d-slower-punishment | partially_reproduced | Cell 18: the test holds, with reward shorter (t(7) = -3.06, p = 0.018). Means of 1679 and 2180 ms fall outside 1173 ± 164 and 1726 ± 291 under both allowed readings. Per-patient medians match the paper almost exactly (1172 ± 164, 1726 ± 292, t = -3.09), but the criterion does not allow them (B1). |
| fig1e-above-chance | reproduced | Cell 20: 0.654 (t = 4.23, p = 0.0039) and 0.603 (t = 5.13, p = 0.0014). Both are within tolerance. |
| fig1e-accuracy-no-difference | reproduced | Cell 21: difference 0.051, t = 1.68, p = 0.137. |
| fig1g-last-four-trials | reproduced | Cell 23, last four of each pair: 0.709 (p = 0.0069) and 0.680 (p = 0.0016), both with the paper's t-values. The per-condition reading also passes (0.711 and 0.706). |
| fig1h-ql-better-than-random | reproduced | Cell 25: Q-learning 636.6 against random 732.0, t = -3.23, p = 0.014. Both are within tolerance with the labels swapped (reading a). |
| fig2c-qp-after-cue | partially_reproduced | Cell 29: a positive cluster overlaps the window (pc < 0.001), but the mean is 0.054 against 0.39 ± 0.039. The cluster spans the whole epoch, including before the cue, so it does not show an effect "early after the cue" (B2). The signed reading reverses the sign. |
| fig2c-no-qr-after-cue | not_reproduced | Cell 31: a positive Qr cluster overlaps 0.85 to 1.56 s (-0.42 to 1.22 s, pc 0.0010 to 0.0013). A cluster with pc < 0.05 overlaps in all four readings. In the condition-scope readings it does so only at the window's last sample (from 1.53 s, pc 0.0038). Mean 0.026. |
| fig2c-qp-above-qr-after-cue | not_reproduced | Cell 33: the only overlapping cluster has pc 0.137 to 0.139, and the mean difference is 0.033 against 0.41. With condition scope, pc is 0.22. The signed readings give a significant difference in the opposite direction. |
| figs2-s3-no-nucleus-side | blocked: data_missing | The criterion needs three epochs and a dipole map. The cue-locked part was run on assumed groupings, with 0 of 40 tests at pc < 0.05. |
| fig2ab-expected-value-lfo | blocked: data_missing | There is no power by frequency, and choice-locked data cover one trial per patient. A band-averaged version of the cue half is possible (B6). |
| fig2d-qr-before-choice, fig2d-qp-before-choice, fig2d-qp-above-qr-before-choice | blocked: data_missing | The choice-locked file holds trial 1 only. Cell 38 is an exploratory substitute on 49% of trials. |
| fig3ab-opposite-components | blocked: data_missing | No power by frequency, and outcome-locked data cover trial 1 only. |
| fig3c-qr-after-outcome, fig3c-no-qp-after-outcome, fig3c-no-condition-difference | blocked: data_missing | Outcome-locked data cover trial 1 only. |
| fig3d-reward-outcome, fig3d-punishment-outcome, fig3d-similar-outcome-encoding | blocked: data_missing | Same. |
| figs5-outcome-against-neutral, figs6-seven-of-eight, fig4-lfo-prediction-errors | blocked: data_missing | Same. |
| fig4-other-bands-none, fig4-delta-punishment, bms-lfo-only | blocked: data_missing | No delta, beta or gamma power is deposited. |
| figs4-cortex-similar | blocked: data_missing | Neither the cortical recordings nor the full outcome-locked thalamic data are in the archive. The notebook labels this "other". |

**Archive check.** The Figshare API lists one version with four files, and their IDs and MD5s match the helper module.
- The outcome-locked file is 35,667 bytes and the choice-locked file 37,482 bytes, against 20,711,322 for the cue-locked file. This fits one trial per patient.
- The item describes only behaviour and 4–12 Hz LFP, so no other bands exist there.
- I found no blocked claim that could be tested in full.

## B. Problems

1. **[affects a conclusion] Reaction-time summary, cell 18 and the fig1d criterion.** The paper says only "Average±SEM reaction times across patients". It never says how trials are summarised within a patient.
   - The claims file narrows this to means, and the notebook labels the median "decides nothing".
   - The median reproduces both means, both SEMs and t almost to the digit, so it is very probably what the authors used.
   - The strict outcome is "partially reproduced", but the cause is an unstated summary statistic, not a discrepancy in the data. If the criterion admitted medians, the claim would be reproduced.

2. **[affects a conclusion] The expected-value effect is present before the cue, cells 29 and 31.**
   - Before the cue, the main-reading Qp estimate is +0.042 (t 2.0 to 2.9), against 0.054 in the window. For Qr it is +0.029 (t 2.7 to 3.3), against 0.026 in the window.
   - Patients cannot know the pair's value before it appears. Slow drift, time within session or carry-over from the previous trial are likely contributors, because Q grows with learning. Smearing by the multitaper window could also add to it near time 0.
   - No control for trial number or previous outcome was run. The Qp result should not be described as a cue-evoked effect.

3. **[affects a conclusion] The permutation test treats correlated sites as independent, `estimates` and `null_distribution`.**
   - Trials are shuffled separately per site. This is the paper's stated method, so it is not a deviation.
   - Cell 10 shows strong correlation between sites within patients (0.89 to 0.99 in patient 3).
   - I simulated null data with smooth noise, 8 patients × 6 sites and 2,000 combinations. Family-wise false positives were 8/100 with independent sites, 17/50 at a between-site correlation of 0.3, and 31/50 at 0.6.
   - The very small pc values are therefore not reliable evidence. With patients as the unit, Qp gives p = 0.23, Qr p = 0.28 and the difference p = 0.45.
   - This weakens both the Qp cluster and the Qr cluster that contradicts the paper. The criterion-based outcomes stand, but the text must carry this caveat.

4. **[affects a conclusion] The size of the estimates cannot be compared fairly, cell 12.** The deposited LFO is z-scored across trials at each time point, unlike the Methods. The notebook says so. Missing the 0.39 and 0.41 targets is therefore not clear evidence against the paper. For fig2c-qp, this mismatch alone separates "partially reproduced" from "reproduced".

5. **[does not affect a conclusion] Q-learning fits at or near a degenerate limit, cell 25 and `fit_q_learning`.**
   - Patients 3 and 6 sit at the lower temperature bound (0.0010) with learning rates of 0.0001 and 0.0002. Patient 1 is close (0.0020 and 0.0104).
   - There, Q is nearly a running sum of outcomes, which strengthens the drift concern in B2.
   - The notebook lists the low learning rates but does not say that two fits hit a bound, or test other bounds.
   - The AIC claim is safe. The effect on the fig2c estimates is untested.

6. **[does not affect a conclusion] fig2ab partial evidence is not mentioned, cell 35.** The notebook says its partial analyses bear on four claims. The cue-locked 4–12 Hz results also bear on the cue half of fig2ab, and the pooled-conditions reading could have been run on them. The claim stays blocked because it needs the time-frequency plane and the choice-locked half.

7. **[does not affect a conclusion] Artifact exclusion, cells 14, 29 and 31.**
   - The paper's exclusion (6.1% of trials) cannot be repeated. The 5 SD variant removes only about 0.7%.
   - It still changes the Qp cluster from the whole epoch to 0.36–1.22 s and 1.45–2.47 s. Dropping patient 3 does much the same.
   - The outcomes do not change, but the timing of the Qp cluster is fragile.

8. **[does not affect a conclusion] Exploratory realignment, cell 38 and `realign_to_choice`.**
   - "All trials" z-scoring is applied to the retained 49% of trials, not to all of a patient's trials.
   - Trials are selected by reaction time, and only the magnitude sign was run.
   - The Qp-minus-Qr result depends on scope (pc 0.017–0.018 against 0.060–0.063). It should not be presented as support for fig2d.

9. **[does not affect a conclusion] Nucleus and side test, cell 36.** It uses assumed dipole groupings, one seed, the magnitude sign only and no paired variant. "Agrees with the paper for one of the three epochs" is too strong when the true mapping is unknown.

**Checks that passed**
- Tested on synthetic inputs: the cluster sums, the unpaired t-test, recovery of an injected Q effect (0.301 for 0.300), and recovery of learning parameters.
- By reading: Q is taken before each update, sessions are independent, windows follow the claims file, and the O2 and O4 readings were all run.
- Trial alignment is well supported by the reaction-time link in cell 5 (0.0274 against at most 0.0040 when shifted).

## C. What I could not check

- **Loaded values:** I did not download the data or re-run the notebook, so all data-based numbers come from its outputs.
- **Source of the pre-cue effect:** an fig2c run with trial-within-session and previous outcome as covariates would have shown whether it is drift.
- **Sensitivity to the degenerate fits:** fig2c results with wider temperature bounds, or without patients 1, 3 and 6, would have shown this.
- **Valid group inference:** a permutation that shuffles trials jointly across a patient's six sites, with its pc values, would have addressed B3.
- **Supplement and Source Data file:** neither was supplied. The tests behind Figures S2 to S6 are unknown. The Source Data file might allow a check of some blocked figures or confirm the median in fig1d, but I have not seen it.
- **Archive documentation and protocol:** `docs/` is absent from my directory, so I could not check the seed rule or other protocol details against it.
