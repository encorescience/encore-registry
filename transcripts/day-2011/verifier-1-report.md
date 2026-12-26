## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| results-antidromic-yield | blocked (data_missing) | The archive listing has 29 session zips from 21 birds, 12 of them adults. All have an identified unit, so the 41 and 35 denominators cannot be obtained. Only a lower bound on the "11 animals" could be counted. |
| results-final-sample | partially_reproduced | On the paper's 12 features: 13 units, 6 HVCX, 7 HVCRA, 9 animals (cell 17). HVCRA and animals match; the total and HVCX do not, at zero tolerance. The exact 12/5/7/9 needs the notebook's 8-feature variant, which drops 6293 T3C1 at L-ratio 0.1026. |
| results-units-and-sessions | partially_reproduced | 127 units, 12 sessions and a maximum of 21 match. The minimum is 4 against 5 ± 0.5, on both feature sets (cell 18). All four values match only for the clusters as deposited (132; 5 to 21), which is not the criterion's count. |
| fig2-hvcx-ensemble | not_reproduced | O-365 has an identified HVCX, but 21 units pass, not 15 (tolerance 0, cell 19). |
| fig3-hvcra-ensemble | not_reproduced | O-236 has an identified HVCRA, but 17 units pass (16 on 8 features), not 15 (cell 19). |
| fig4-hvcra-burst-captured | reproduced | All 4 bursts of at least four spikes are complete at both thresholds (1 of 1 under the 5 ms limit). The burst at 554.65 s has intervals of 3.85, 4.04 and 4.90 ms, like those of Fig. 4 (cell 20). |
| results-hvcra-burst-rate | blocked (methods_underspecified) | None of the 8 named combinations matches (cell 21). Without sub-1-ms intervals, some pooled readings match at limits of 7 to 9 ms but none at 5 or 10 ms. The outcome therefore depends on a burst limit the paper never gives. |
| fig5a-example-latency | reproduced | 8.09 ms and 120 us over 49 trials. Each epoch alone gives 109 to 111 us, also within tolerance (cell 22). |
| fig5b-collision | reproduced | Antidromic spike in 0 of 31 collision trials and 49 of 52 others, under both windows (cell 23). |
| results-latency-hvcx | reproduced | Six units: 3.38 to 9.92 ms, mean 5.34, SD 2.32, under readings (a) and (b) (cell 24). This is reading (ii). A five-unit sample also matches unless 6293 or 6091 is the unit dropped. |
| results-latency-hvcra | reproduced | 3.52 to 8.09 ms, mean 5.40, SD 1.80; all within tolerance, and the mean is within 10% (cell 24). |
| results-latency-variability | reproduced, resting on an assumption | The `listed` reading, both epochs, gives 0.0810 ± 0.0323 and 0.0730 ± 0.0271 ms; all four match (cell 25). The HVCX SD fails under `band`, `3 SD`, `artefact` and each epoch alone. |
| fig6ab-hvcra-cluster-isolated | partially_reproduced | On 12 features: (a) L-ratio 0.00006, isolation distance 57.6; (b) 0.00004 and 176.2. Neither matches, but both pass the cut-offs (cell 26). The 8-feature variant gives 0.00097 and 120.87, but the claims file says a variant does not decide. |
| fig6c-waveforms-similar | reproduced | The medians have the same shape and channel order (1, 3, 2, 4). The antidromic median has a pre-trough deflection, clearest on channels 3 and 4 (about −11 to −12 mV against −2 to 0) (cell 27). |
| fig6d-coclustering | partially_reproduced (borderline) | The cluster passes all quantitative criteria and lies far from the noise. However, only 34 of 49 antidromic spikes are within the spontaneous maximum distance, and 49% are within its range on all three axes (cell 28). They sit at the edge of the cloud, not inside it. |
| fig7-three-hvcx-simultaneous | reproduced | Latencies are 9.47, 10.85 and 6.68 ms. Nine 1.2-s windows have all three units active with at least 12 units in total (cell 29). T3C4 has 1.16% violations, above the paper's own limit. |
| fig8-unit-prefers-bos | blocked (data_missing) | No R-493 file is in the archive listing, and the README says no auditory stimuli were presented in these sessions. No part is testable. |
| fig8-hvcx-precise-to-bos | blocked (data_missing) | Same reason. |
| fig9ab-active-in-population-bursts | reproduced, resting on an assumption | Such windows exist for HVCX in 5 birds and HVCRA in 4 (cell 30). For several units the count barely exceeds the shuffle (6399: 29 against 29; 9306: 189 against 171 to 190). |
| fig9c-hvcx-conditional-probability | reproduced | P < 0.05 with the recorded median higher in all 8 readings and all 5 seeds. 83 pairs is within tolerance (cell 32). P is usually above the paper's 1.5e-6, and recorded is higher in only 46 to 51 of 83 pairs. |
| fig9d-hvcra-conditional-probability | reproduced | All 8 readings hold for all 5 seeds (cell 33). 53 pairs against 43 ± 4.3 is a sample deviation, which by the criterion does not decide. |
| fig9cd-probability-values | not_reproduced | Recorded medians are 0.0069 and 0.0172 against 0.034 and 0.027 (cell 34). As means, HVCX matches under reading (b) (0.0340 and about 0.0076), but HVCRA does not (0.0337 and about 0.011). |

## B. Problems

1. **[affects a conclusion]** Cells 13, 17: the paper lists 12 features, and the 8-feature set is the author's variant.
   - Only that variant yields 12 units with 5 HVCX, so it cannot carry a "reproduced" for results-final-sample.
   - It also contradicts the paper elsewhere. Dropping 6293 T3C1 leaves a longest HVCX latency of 4.89 ms, not 9.9 ms (cell 24).
   - Its near-exact match to Fig. 6 (0.00097 and 120.87) suggests the authors may have used it, but that is an inference.

2. **[affects a conclusion]** Cells 14, 15, 25: `listed` is an assumption, and results-latency-variability depends on it.
   - It is reasonable, because it uses the authors' own trials and equals `band` for nearly every unit.
   - 6741 T4C4 has no list and silently takes the 3 SD window. It gives 4.19 ms and 51 us against the README's 3.67 ms and 37 us, so this unit is not recovered.

3. **[affects a conclusion]** Cell 28: the "within the cloud" test for fig6d has no stated threshold. The notebook's own numbers (69% and 49% of antidromic spikes) do not support an unqualified "reproduced".

4. **[does not affect a conclusion]** Cell 25: no five-unit HVCX variability is shown, although the criterion names the five-unit final sample as a reading.
   - From the printed per-unit values, I find the match holds when 6399, 6741, 6838 or 9306 is dropped.
   - It fails on the SD (0.0273 ms) when 6293 or 6091 is dropped.

5. **[does not affect a conclusion]** Cells 30 to 34 use six HVCX, not the paper's five. Only "without 6293" is run as a leave-one-out for fig9c, and it holds in 8 of 8 readings. Any five of these units give 63 to 73 pairs, outside 86 ± 8.6, so the paper's 5 units and 86 pairs do not fit this data together.

6. **[does not affect a conclusion]** Cell 32: the HVCX effect is uneven across sessions.
   - 6741 has a recorded median of 0.168, while 6399 and 9306 show recorded below shuffled.
   - Pairs sharing one projection neuron are treated as independent. This follows the paper, but it overstates the evidence.

7. **[does not affect a conclusion]** Cell 4: "final sample" is restricted to sessions recorded before acceptance. This is sound, but the claims file does not state it. The 12-session and 9-animal matches rest on it, and without it the count is 19 units from 12 animals (cell 17).

8. **[does not affect a conclusion]** Cell 17 says reading (b), the collision test, "changes nothing". That was not tested. Under `band`, 6741 T4C4 is excluded for variability yet has one collision trial, so reading (b) could restore it.

9. **[does not affect a conclusion]** Cell 23: only 1 trial is within 1.5 ms of the deposited stimulus time, and the 31 come from measuring to the artefact onset. That choice is justified by cell 6. Four collision trials have a spike of the unit at 5.44 to 6.30 ms, just below the window's lower edge of 6.49 ms. They are printed but not explained.

10. **[does not affect a conclusion]** Cell 21: intervals of 0.05 ms (one sample) are double detections. They inflate the named readings (for example 469 ± 1670 Hz) and are removed only in the variant. They also stay in the trains used for Fig. 9.

11. **[does not affect a conclusion]** Cell 20: a missed spike counts only if r ≥ 0.73 and size ≥ 0.65 of the median. A strongly attenuated burst spike would not be flagged. The other R-757 session (7626) was not examined.

12. **[does not affect a conclusion]** `summary`: in reading (b), an epoch with fewer than ten trials falls back on all trials. This is the author's rule. It is in the docstring but not in the printed output, so several "epoch" values are really pooled values.

13. **[does not affect a conclusion]** `hvc.py` docstring: the `listed`, `three_sd` entry appears four times. It also says the stored waveforms are "sign inverted", which cell 7 contradicts.

14. **[does not affect a conclusion]** Claims file: I found no misreading that changes a test. Its reading of the Fig. 9C and D bars as medians is an inference. The HVCX values fit mean and mean + SD better (0.0340 to 0.115 against 0.034 to 0.118), but the HVCRA values fit neither.

**Helper checks.** On synthetic inputs, `conditional`, `shuffle_isi`, `quality`, `violations`, `bursts`, `latencies`, `collided`, `stim_free` and `population_windows` behaved as documented. With independent trains, the single-shuffle Wilcoxon test rejected in about 7% of 60 simulations. With the mean of 20 shuffles it rejected in about 13%. That excess is too small to explain the P values in cells 32 and 33. There is no train/test split, so leakage does not arise.

## C. What I could not check

- **Fig. 9C without 6741.** Whether it holds without this most influential session. A leave-one-session-out table of P and medians in cell 32 would show it.
- **Five-unit variability in the notebook itself.** I recomputed it from rounded values. Leave-one-out lines in cell 25 would settle it.
- **Feature set used by the authors.** I did not open `Toolbox.zip`, as it is part of the dataset. Printing the lines of its cluster-quality code that choose the features would show whether 8 or 12 were used.
- **Fig. 4 channel choice.** `TRIODE = [15, 14, 11]` is hard-coded. Printing tetrode 4's `channels` beside it would confirm the mapping, though the template matches imply it is right.
- **Rejected crossings in Fig. 4.** Printing r and size for crossings judged unlike the unit would show whether any was a near miss.
- **The four early spikes in collision trials.** Overlaying their waveforms on the unit's median would show whether they belong to it.
- **The raw-data steps.** I did not re-run the notebook, so file parsing and artefact onsets rest on its printed checks (sample counts equal, r = 1.0).
