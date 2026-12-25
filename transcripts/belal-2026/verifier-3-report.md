## Round 3 verifier report: Belal et al. (2026) on DANDI:001832

The claims file has 44 claims and the attempt record has 44 outcomes. Only one outcome carries a `proposed` change, `figs3-gaba-synapse-threshold` (record line 485), so it is the only claim reviewed.

| claim id | proposed outcome | agree | my outcome if different | reason |
|---|---|---|---|---|
| figs3-gaba-synapse-threshold | not_reproduced (from blocked: too_large) | yes | — | See below. |

### Reason (simulations_belal_2026.ipynb, cells 16–19)

**Where the numbers come from.** Cell 17 runs the paper's own notebook `sim241x downsample.ipynb` from msNEURON_Belal2026 at 003dbfe8, using the paper's grid and settings:
- `N_GABA_dict` = 0, 4, 8, 12, 16, 20, 24, 32, 40, 48
- glutamate onset 150 ms, GABA onset 170 ms
- GABA sites placed with `random_state=1`
- the M1 run halves the kcnq, kir and kaf conductances; cell 18 prints these scale factors

Cell 18 counts spikes with the paper's `count_spikes` and asserts the synapse count and glutamate flag of every run.

**Results (cell 18):**
- **Control (sim2411):** 3 somatic spikes at N_GABA 0 to 20 and 2 spikes at 24 to 48. The first N with fewer spikes is 24.
- **M1 (sim2419):** 3 spikes at every N from 0 to 48.
- **GABA-alone PSP (sim2410):** rises at every step, from 2.84 mV to 16.91 mV.
- **Run length:** the latest spike falls at 251.5 ms, well before the 450 ms cut. The runs also end at rest (about −85 mV), so shortening them does not affect the counts.

The model is deterministic, so there are no seeds to vary.

**How the criterion is applied.** The claims file defines the threshold as "number of fast GABAergic synapses at which somatic spiking is first reduced", 20 ± 2. The run gives 24, which is outside the tolerance.

The claims file set that definition before the run, and the grid comes from the paper's code. So the threshold choice was not made to reach the result, and the notebook also reports the other reading. The criterion requires every part to hold. The threshold part fails, so the outcome is not_reproduced whatever the untested impedance part would show. This is a valid reason to move the claim off blocked.

**Smaller issues, none of which changes the outcome:**
- The record's notes put the extended impedance computation at about 91 s each and the full impedance part at 79 h. Cell 18 prints about 75 s and 66 h. The notes should quote the printed values.
- On the PSP baseline, the record's deviation says the paper's sim2410 analysis notebook uses "start time 40 ms". Cell 16 says that notebook "uses a 40 ms baseline too". These two descriptions should be made consistent. The PSP rises at every step either way, so the PSP part is unaffected.

**Possible misreading in the claims file (reported, not corrected).** This is the same issue as figs2 in round 2.
- The paper says the threshold "was about 20 synapses". The paper's grid steps from 20 to 24, and the model changes between exactly those two values. So "20" fits the reading "largest N without a reduction" exactly.
- The tolerance of ±2 is smaller than the grid step of 4. Under the claims file's definition, the claim passes only if the first reduction falls exactly at 20.
- The 3rd spike is already delayed at 16 and 20 synapses (243 and 251.5 ms, against 231 ms with glutamate alone). Results for Fig. 5c count increased spike latency as inhibition ("the number of somatic spikes dropped or spike latency was increased"). Under that broader sense of inhibition, it begins at or before 20.

Under the alternative reading, the threshold part and the M1 part both hold, and the claim would turn on the untested impedance part. Two further caveats:
- The result sits one grid step from the expected value.
- It was run under NEURON 9.0.1. The paper used 8.2.6, and 8.2.7 (closer to 8.2.6) was not tried.

The outcome follows the criterion as written, so I agree with not_reproduced.
