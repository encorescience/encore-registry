I worked through every point in the round-1 report and re-ran the entry with `python tools/entry.py all entries/masoli-2020`. The checks pass (0 errors) and the notebook runs in about 12 minutes. Nothing is committed.

**Outcomes:** none changed. The verifier agreed with all 25 outcomes: 3 reproduced, 1 partially reproduced, 6 not reproduced and 15 blocked.

For two blocked claims the verifier gives a different reason (`data_missing`). I kept mine (`other` for fig7a-cav22-ifc-correlation, `not_runnable` for fig8cd-model-sfc-sn). The claims file marks both as using data held elsewhere, and the protocol does not allow `data_missing` for those. I recorded this disagreement in the response.

**Added or corrected, by verifier point:**
- **Threshold and cell 22118 (problems 1 and 2):** −20 mV stays as the stated assumption. The notebook now shows raw traces of 22118 and 050918, zoomed on an event that only the −20 mV threshold counts. A new cell re-runs every step claim without 22118; no outcome changes.
- **Passive fit (problem 3):** I added the verifier's synthetic test. With the paper's values it gives Cm 5.00 pF and Rs 17.58 MΩ at 20 kHz, so the in-range Cm is now described as not evidence. I also added a charge-integral variant (Cm 3.98 pF, Rs 33.45 MΩ) and plots of the fit over the recorded transient at 20 and 50 kHz. Rm stays at 1.55 to 1.61 GΩ whichever way it is computed, so the outcome holds.
- **IV sweeps (problem 9):** the first step is now printed for every sweep of every IV file. All are the same.
- **EPSP files (section C):** the amplifier mode, units and resting level are now printed for each file. All 15 are current clamp, so the EPSC and PPR claims stay blocked.
- **Model provenance (problem 6):**
  - The notebook reads the live paper at commit ef2fd6a. Its four catalog IDs now return 404, and it links the four zips used here.
  - The current catalog records under the IDs we use are named "Granule cell 2019 – Regular firing", "Mild adapting", "Strong adapting" and "Accelerating", and point to those same zips. I added both sources to `inputs`.
  - The notebook now lists the `.mod` files in each zip. None is a synapse, and GRC_CA is the only Ca²⁺ channel.
- **fig7b (problem 7):** the ISI is now always a complete one between two spikes; the old window is kept as a variant. The K⁺ differences become 1.85, 0.61, −54.90 and −37.70 pA, and the upstroke difference 7.05 mV. I updated `measured` and the notes.
- **fig1c (problem 8):** reading (c) without my restriction on currents fails (accelerating R² 0.289). The notes now say the outcome rests on reading (b) and on the threshold.
- **fig3b (problem 4):** the text now says part (i) holds by construction for all four groups, so only part (ii) tests the data.
- **Record:** I updated the notes and deviations to the new numbers, and recorded round 1 under `verifications` with the verifier's reasons and my responses.
- **Questions:** I created `questions/masoli-2020.yaml` with four points the verifier flagged in the claims file:
  - the 0 mV threshold "should not change the outcome", but it does;
  - the expected 8±1 accelerating cells is not scaled to the smaller dataset;
  - the circular part (i) of fig3b;
  - the 100 ms windows of fig1-early reading (b) are too coarse to test a 20% bound.

**Not done:**
- I did not re-check the ABF parsing beyond the plausible values the verifier already cites.
- I did not update `runtime_minutes` in `entry.yaml` (still 16; actual about 12), because editing it would force another full run.
- No finding is rated `critical`, so there were no finding reviews to record.
