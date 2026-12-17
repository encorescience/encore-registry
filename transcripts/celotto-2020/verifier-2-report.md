**Verifier report, round 2: Celotto et al. 2020 (doi:10.3390/mps3010014) on EBRAINS:QFZK-FXS v2**

The claims file has 18 claims. The attempt record has 18 outcomes: 10 reproduced, 7 not_reproduced and 1 partially_reproduced. Five of them are marked `assumed: true`. Cell numbers below are 0-based notebook indices.

### 1. Outcomes

| Claim | Agree? | Assumption (if `assumed: true`) |
|---|---|---|
| fig5-mask-counts | Yes. Cell 16: 9/16 sets pass under O4 (a) and 5/16 under O4 (b); Keta2 t6 is 5564/1441/1338. | Otsu level and top-20-row crop. Both are stated and reasonable; cell 17 shows the sensitivity. |
| fig12a-keta1-peak | Yes. Cell 22: one set (t8, 1.725 Hz); the averages are out of tolerance. | – |
| fig12b-keta2-peak | Yes. Cell 22: no set and no average in tolerance. | – |
| fig12-spectra-similar | Yes. Cell 25. | – |
| sec31-low-frequency-band | Yes. Cell 28. | – |
| fig10-collective-waves | Yes. Cell 31: 0.642–1.754 s, at least 86 waves per mouse. | – |
| fig13-origin-frontal | Yes, under the mirrored orientation. Cell 36: reading (b) 12/12, reading (a) 6/12. One reading (a) pass is a knife edge (Keta1 0.501). | Anterior to the left. Stated and reasonable; it decides the outcome (0/12 the other way). The posterior-spot test does not separate the mice; this is a claims-file weakness and is already asked of a reader. |
| fig14a-keta1-speed | Yes. Cell 41: main reading 28.20; 56/72 readings pass. | – |
| fig14b-keta2-speed | Yes. 72/72. | – |
| fig14-speeds-consistent | Yes. 72/72. | – |
| fig15-excitability-means | Yes. Cells 45–46: 0/24 under both normalizations. | – |
| fig15-excitability-skewed | Yes. Cell 49. The absolute-maximum variant passes one reading (cell 46). That pass is fragile, and "absolute maximum value in the pixel" (Section 3.1) reads naturally as the maximum, so step 5 of the claims file is not a misreading. | – |
| fig16-excitability-map-central | Yes. Cell 52. | – |
| fig17-simulated-spectrum | Yes. Cell 57: reading (a) holds in 6/8 sets under every seed and rate. The criterion ("holds for the set or sets run") is ambiguous when all eight sets are run. The record's "holds in most sets" is reasonable and matches my round 1. | – |
| fig18-simulated-signal | Yes. Cell 61: 0 runs in tolerance. | – |
| fig19b-simulated-speed | Yes, under O9. Cells 64–65: 0/24 readings pass under every seed. | The Down rate. Stated, but the outcome depends on it: the cell 66 sweep meets the criterion at 50 and 100 spikes/s. In my judgement, Up rates of 250–500 spikes per neuron per second are implausible, so the sweep does not show that the paper's value lies there. |
| fig19a-simulated-excitability-gaussian | Yes, under reading (a). Cell 69. | Reading (a) against O2 a with all minima. Stated and reasonable. Against other fig15 distributions it passes in up to 7/8 sets (cell 69), so the choice matters. |
| sim-excitability-map-random | Yes, partial. Cell 72: 4–6/8 sets at Down rate 1, 1/8 at Down rate 5. This is consistent with the "most sets" rule used for fig17. | The Down rate. Stated and reasonable. |

### 2. Text against printed outputs

Sentences the numbers do not support:

- **Cell 70, record fig19a notes and record round-1 response.** "in 4 to 7 of 8 under the two readings with N = 6 and normalization before the filter (O2 b)". Cell 69 shows that N = 6, O2 b, all minima passes 0 of 8 at Down rate 1 and 4 at Down rate 5. The response's "and in 0 to 2 of 8 elsewhere" has the same problem.
- **Cell 38 and record fig13 notes.** "per set 0.410 to 0.811". In cell 37 the per-set mirrored anterior-third values run from 0.449 to 0.811. The value 0.410 is an edge share.
- **Cell 67 and record fig19b notes.** The sweep is described as "claim seed". Cell 66 uses `seed_of(CL) + 5000`, and its Down rate 1 value (4.79) differs from the claim-seed 4.75 in cell 64.
- **Cell 34 and record fig10 notes.** "0 to 60 per set" with one lag for all waves. Cell 31 shows 62 (Keta1, 6zp, lag 2.0).
- **Record fig10 notes.** "422 to 487 waves per mouse" for the 5 ms run. This notebook prints only 459–487 (cell 32); 422 comes from round 1.
- **Cell 35 and record fig13 deviation.** "mean images of the sets of a mouse correlate at 0.67 to 1.0". Cell 8 prints only the top 8 pairs (0.9985–1.0).
- **README.** "It takes about six minutes". Cell 75 shows 7.8 min.

Everything else I checked agrees with the outputs: every Result cell, the Summary (cell 74), the README table and the record's notes. That includes the fig13 ranges, the fig14 counts (56/72, 72/72), the fig15 ranges, the 1.5–2.0 ratio of the 95th percentile to the mean, the fig18 edge shares and the fig19b sweep conditions.

The record states my round-1 reasons faithfully, in my own words, for all 18 claims. The fig17 entry (`agrees: false`) is right: the round-1 record had it partial and I had it reproduced.

### 3. Round-1 points

**Resolved:**
- Problem 3: the absolute-maximum variant is now run (cell 46).
- Problem 4: window-edge lags are counted and excluded in a variant (cell 61).
- Problem 5: Keta2 kurtosis and all fig15 distributions are now shown (cells 49, 69), apart from the misstatement listed in section 2.
- Problem 6: the metadata are discussed (cell 7) and recorded as findings.
- Final lag: now printed (cell 32). It exposed a 5 ms floor that left 79 and 61 waves holding a pixel twice. The reduction now runs to unicity, and outcomes are unchanged.
- Problem 7: acknowledged in the notes.

**Remaining, and bearing on conclusions:**
- fig13 depends on orientation. Neither the files nor the descriptor can settle it; this is correctly an assumption and a question for the authors. Reading (a) passes only 6/12 (4/12 without the edge), and the Keta1 posterior-spot test does not discriminate.
- fig19b, fig19a and sim-excitability-map-random depend on the Down rate. The sweep (cell 66) shows that no single rate gives all three: rates that match the speed give structured maps and no set closer to Gaussian. The question is with a reader.
- The fig19a outcome depends on which Keta2 distribution is the reference (cell 69).
- fig15-excitability-skewed passes under one absolute-maximum reading (cell 46). That is a variant, pending a reader.
- The main WaveHunt lag rule changed after round 1. The change is justified from Section 2.2, and both rules are reported. Under one lag for all waves, 16 of the 72 Keta1 speed readings fall out of tolerance (cell 41).

### 4. Critical findings

None. The four data findings are rated major (descriptor orientation) or minor (Keta1 t4 frames, folder listing and metadata, pixel size), and the other four are paper questions with no severity. The orientation contradiction is visible in the descriptor's own text (cell 11), so major is correct, not critical.
