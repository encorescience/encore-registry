**Verifier report, round 2: obermayer-2018-01 (doi:10.1038/s41467-018-06628-w, EBRAINS AXTS-EN0 v1)**

**1. Outcomes**

The claims file has 24 claims and the attempt record has 24 outcomes: 1 partially_reproduced and 23 blocked (data_missing). The 23 blocked are 4 human claims and 19 mouse claims.

- **fig8-human-putative-mc, partially_reproduced (assumed: true): I disagree. I would rate it not_reproduced.**
  - In round 1 my "partial (weak)" rested on one lenient-setting candidate with a facilitating input, H114_cell1 ch1. With sag now measured at −250 pA, that cell drops out (sag 0.03, cell 21).
  - Under every setting, no candidate receives any detected connection, let alone a facilitating one (cell 24: "receiving a connection 0" under main and strict; under lenient, 1 cell with depressing inputs).
  - The one facilitating input to a firing cell goes to H115_cell2 ch1, which has no step recording (cell 31).
  - So no recorded cell is shown to be "such an interneuron". The criterion's partial clause ("the interneuron features are found without a complete loop") most naturally refers back to that interneuron.
  - The record's reading (features scattered across different cells count) is stated in the notes and in cell 33. It is not listed among the deviations, though it is the assumption the outcome turns on.
  - The other assumptions (feature thresholds, "no excitatory output" as the interneuron proxy, channel matching across files) are stated and reasonable as disclosed choices.
  - The claims file does not misread the paper here. The partial clause is ambiguous, and I report that without correcting it.
- **fig7-human-lateral-inhibition, blocked: I agree.** All 1884 pulse epochs have a 10 ms period and 15 pulses, and no file sets an increment or a user list (cell 6).
- **fig9-human-ach-lateral-inhibition, fig10e-human-mc-depolarized, fig10e-human-mc-firing, blocked: I agree.** Cell 4 shows no tags, and the longest file is 12.5 min. Cell 38 shows unlabelled drift.
- **The 19 mouse claims, blocked: I agree.** Cell 1 lists only human ABF files.

**2. Text against the printed outputs**

- **Cell 40 (Summary) and the README:** "18 mouse claims" and "Mouse findings (18 claims)". The claims file has 19 mouse claims, and cell 0's own list also adds up to 19.
- **Cell 33, the README and the Summary: "a facilitating input that drives it to fire" and "0.82 … against 0.11 spontaneously" (also in the fig8 notes).**
  - The 0.11 is taken from the 0 to 190 ms baseline only.
  - Cell 32 shows that H115_cell2 ch1 fires often after the counting window ends (window 200 to 845 ms):
    - in ch0-drive sweeps: 9 APs between about 939 and 1976 ms, about 0.46 per 645 ms;
    - in ch3-drive sweeps: 7 more.
  - Cell 38 shows its baseline rising by 5.46 mV across the file.
  - The excess firing tied to the train is therefore much smaller than 0.82 against 0.11 suggests.
- **Cell 33: "not grouped in the train".** In cell 32, 7 of ch1's 9 in-window APs fall 38 to 150 ms after train onset. The statement holds only for the full set of 18 triggers.
- **Cell 33: "The average already falls before the AP".** This shows only in the figure. The printed trend control (−0.138, SD 0.677) does not show it.
- **Cell 36: "Clear delayed hyperpolarizations after the train … H115_cell1 … ch1 to ch0, 1.492 mV"** (the record's fig7 notes repeat "clear delayed").
  - Cell 35 gives that response's onset as 35.2 ms after train start, which is during the 150 ms train, not after it.
  - ch0 to ch1 is flagged truncated (still above 20% at 845 ms, duration 507.5 ms), so it may be slow drift.
- **README: "per cluster a current-step recording".** H116_cell1 has none (cell 17).
- **Everything else checks.** Candidate counts 4/6/1, patients, the 13 of 80 connected pairs and 2 facilitating, the H114_cell2 ch2 values, 351/3/124/101 in cell 6, 14 of 40 and 25 cells and the per-cluster shifts in cell 38, 7 of 10 sweeps as the most, the H116_cell1 channels, and 44 of 80 pairs with 0.40 mV / 253.9 ms / 198.5 ms.
- **My round-1 reasons** are stated faithfully in the verifications block, in my own words.

**3. Round-1 points**

- **Resolved:**
  - 1: postsynaptic AP windows are now excluded (cell 28).
  - 2: the trend control is now judged by its own SD, and no loop is claimed (cell 30, z_vs_control −0.87).
  - 4: H115_cell2 is not matched across files (cells 12 and 24).
  - 5: every sweep's pulse period is printed (cell 6).
  - 6: epoch 2 is confirmed as the step, and sag is measured at −250 pA (cell 21).
  - 7: slow_psp stops at 845 ms and flags truncated responses.
  - 8: the context pairs are no longer compared with Fig. 7.
  - All items in my section C were added (cells 6, 21, 22, 28, 32 and 38).
- **Point 3 (interneuron proxy):** it is now disclosed, but it is inherent to the data and still limits fig8.
- **Remaining points that bear on a conclusion:**
  - (a) The fig8 outcome reading, from section 1.
  - (b) The ch1 firing claim overstates train-driven firing, from section 2.
  - (c) `spike_triggered` averages every AP of the firing cell across the whole 2 s sweep. About half of the 18 triggers are not "interneuron APs evoked by the presynaptic train", as the criterion requires (cell 32). This dilutes the loop test, so it weakens the "no loop" result as a test. It does not create a false loop.
  - (d) The "18 mouse claims" count in the Summary and README.

**4. Critical findings**

No finding in the attempt record is rated `critical`, and I would not raise any. The ratings look right:
- the missing frequency series, ACh conditions and mouse data, and the missing cell-type labels are major;
- H116_cell1_0001 not being a step file, the channel mismatch in H115_cell2, the pulse amplitude and the unlabelled baseline drift are minor. Each is evident from the protocol name or the values.
