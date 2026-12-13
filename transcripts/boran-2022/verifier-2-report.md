**Verifier report, round 2: Boran et al. (2022) on DANDI:000575 (0.231010.1811)**

The claims file has 17 claims and the attempt record has 17 outcomes, one per claim. Cell indices below refer to the re-executed notebook, whose numbering has changed since round 1.

### 1. Outcomes

| Claim | Outcome in record | Agree? |
|---|---|---|
| behavior-accuracy-by-set-size | reproduced | Yes (cell 21) |
| behavior-capacity | reproduced | Yes (cell 24) |
| table1-capacity-and-neurons | reproduced | Yes (cell 27) |
| behavior-rt-set-size | partially_reproduced | Yes, under the claims file as written (cell 30) |
| neurons-recorded | partially_reproduced | Yes (cells 18, 33) |
| spike-sorting-quality | not_reproduced | Yes; the outcome rests on the ISI SD, 1.77 against 1.39–1.69 (cell 36) |
| firing-rates-by-period | reproduced | Yes (cell 39) |
| fig2c-maintenance-neurons | partially_reproduced | Yes (cell 42) |
| fig2d-workload-modulated-maintenance-neurons | not_reproduced | Yes (cell 45) |
| maintenance-neurons-correct-vs-incorrect | not_reproduced | Yes (cell 48) |
| fig3b-test-neurons | partially_reproduced | Yes (cell 51) |
| fig4a-dpca-separates-set-sizes (assumed) | not_reproduced | Yes (cells 54–55) |
| fig4b-speed-lowest-in-maintenance (assumed) | reproduced | Yes (cells 58–60) |
| fig4c-distance-largest-in-maintenance (assumed, seed sensitive) | reproduced | Yes, with reservations (cells 63–64) |
| fig4d-decode-workload-all | not_reproduced | Yes (cells 67–68) |
| fig4d-decode-workload-regions | not_reproduced | Yes (cell 71) |
| decode-performance-not-significant | reproduced | Yes (cell 74) |

**Assumptions behind the three `assumed: true` outcomes.** All are stated in the record's deviations.
- **fig4a.** The assumption is the edge-corrected smoothing. It is reasonable, and the outcome does not depend on it in any way the outputs contradict. The set-size variance is at chance under the main reading (p = .41), although the null was run for that reading only.
- **fig4b.** The assumptions are the edge-free time points and the 167 ms kernel. They are reasonable: the edge-free analysis removes the edge artefact I raised in round 1.
  - "Maintenance is the slowest period" is robust (p = .001 in every combination).
  - "Encoding is the highest period" holds on the edge-free points only with neurons subsampled and the 167 ms kernel. There it beats test by 22.8 against 21.0, p = .031, from 200 runs, and this combination was not repeated over seeds.
  - With the 200 ms kernel, test is equal to encoding or higher.
  - It qualifies under the claims file's "under one reading", but it is fragile.
- **fig4c.** The assumption is the edge-free points, and it is reasonable.
  - With neurons subsampled and the 200 ms kernel, maintenance is the largest period: 5.39 against fixation 5.26, p = .003.
  - The margin is about 2.5 %. Maintenance is largest in only 47 % of runs, and fixation is larger at seed +3000 (5.46 against 5.34).
  - With the 167 ms kernel, maintenance and fixation do not differ (p = .79 corrected, p = .54 truncated).
  - With trials subsampled, fixation is larger every time.
  - On the other hand, truncated whole-trial rates also give "maintenance largest" at p = .001 under both kernels (cells 63–64).
  - So "reproduced" under "one reading" can be defended, and `seed_sensitive` is warranted. I would accept it only as weak support. As the record says, the distances reflect noise, not set size.

### 2. Sentences the outputs do not support

- **Cell 76 (Summary)** says: "The behaviour, neuron counts and capacities match the paper exactly." The **README** says: "The behaviour, the neuron counts per participant and the capacities match the paper exactly."
  - Behaviour does not match exactly. Accuracy is 97.9 against 99 and 84.3 against 88 (cell 21), F is 89.78 against 89.79, and the RT slope is 69–76 against 118 ms/item (cell 30).
  - The neuron counts and capacities do match exactly.
- **Cell 46** says: "Reading (b), the cluster test, finds 1, 0 and 1 (p 0.5 to 1.0)." By atlas, Hipp− has p = 0.43 (cell 45). The record gives the correct range, 0.43 to 1.0.
- **Record, fig4b notes:** "on the edge-free points with the 200 ms kernel, encoding and test are within 0.2 of each other under all five seeds". At the claim's seed the values are 18.2 against 18.5, a gap of 0.3 (cell 60). Cell 61's "within 0.4" is correct.
- **Record, fig4a notes:** "set-size components … p = 0.408 (0.26 to 0.44 over seeds)". The seed range for the set-size components is 0.30–0.44; 0.26 is the seed range of the dPC 2–4 test (cell 55). Cell 56 words this correctly.
- **README:** "It takes about 52 minutes". The last code cell prints "total time so far 43.9 min" (cell 74). This is minor, as start-up time may not be counted.
- **Record finding 7 (minor):** "the second session's trials start about 23 minutes after the first's". No output prints this. Its cell (cell 5) shows only the shared start time.
- **Record, fig3b:** the measured values [88, 30, 30, 18] are for reading (a), the Methods reading. The partial outcome rests on reading (b), where the total is 44. This is consistent with the notes but is a misleading choice of measured values.

All other "**Result:**" sentences, the rest of the Summary and README, and the record's notes agree with the printed outputs. I checked each number against cells 3–74.

**My round-1 reasons in the record.** The `verifications` reasons reproduce my round-1 reasons faithfully, merging in the relevant problems (1, 2, 4, 5, 6, 7, 8, 9). Round-1 problem 3 (trial alignment) appears in no reason. It is addressed in the notebook (cells 14–16) and in finding 4, but the record's verification entries do not carry it.

### 3. Round-1 points

**Resolved**
- **1 (RT slope on the set-size step).** The variant is printed: 118.1 ms with medians (cell 30). The question is referred to a reader, and the outcome is left to the claims file, which is correct.
- **2 (region mixed reading).** Variants (c) and (d) are run (cells 18, 19, 33), and the regions table is printed. The record's reason for rejecting (c) is borne out by cell 19: participants 1 and 3 have the same AR→rHipp pattern as participant 8 (3 and 46 units).
- **4 (SNR).** It is stated as possibly not the paper's quantity, and the outcome rests on the ISI SD.
- **5 (edge treatment).** Edge-free analyses are run and the 167 ms kernel is run (cells 60, 64).
- **6 (own-mode decoding).** The docstring is corrected, and a per-session unbalanced reading (d) is run (cell 68).
- **7 (null too wide).** A null of medians is added (cells 67, 74).
- **8 (dPCs 2–4 are time components).** Stated in cell 56.
- **9 and 10.** Stated, or needed no action.
- **C, RT offsets and per-shaft table.** Per-session RT offset percentiles are printed (cell 7), and the per-shaft table is printed (cell 19).

**Remaining, bearing on conclusions**
- **Trial alignment (problem 3) is only partly settled.** Two checks were added:
  - The 10 ms modulation latency is 360 ms after memory onset.
  - Circular shifts of 1–173 trials show no hidden offset.

  These rule out a timing misalignment and a shift of the labels. Three gaps remain:
  - A reordering of the labels that is not a shift is not excluded, and no comparison with GIN was made.
  - In encoding, the true labels give fewer workload units (26) than 98 % of the shifts (cell 15).
  - The summed population rate shows no evoked rise.

  Every workload conclusion (fig2d, fig4a, fig4d all, fig4d regions) is "not reproduced" either because the effect is absent or because of an undetected label problem.
- **The step reading of the RT slope stays a claims-file issue.** Under it, behavior-rt-set-size would be reproduced: 118.1 ms, F = 48.47 and 2678 trials (cell 30).
- **The paper's region assignment is still unknown.** Every per-region count depends on it. Variant (d) would put all fig2c counts in tolerance (cell 42).
- **fig4b's "encoding highest" and fig4c's "maintenance largest"** each rest on one fragile combination (section 1).
- **New, minor and unreported:** cell 3 prints "epoch Probe … duration 2.000 to 245.865 s". At least one Probe epoch is far longer than 2 s, and neither the notebook nor the record mentions it.

### 4. Critical findings

**Finding 1** (participant 12's sessions each deposited twice). The output shows it:
- Cell 5 (`finding-duplicate-files`) prints identical spike trains and identical trials for obj-1h9ryn9/obj-p4v231 (29 units, 33,670 spikes) and for obj-16z48k1/obj-cpvbt2 (28 units, 35,008 spikes).
- Cell 3 shows 18 files holding 16 distinct identifiers.

`critical` is right: one session deposited as two is exactly the critical case. The shared `identifier` is the only trace in the files, and a user who loads every file counts 57 neurons twice. A small correction: "nothing in the … metadata marks the copies" overstates it, because the identical identifiers do. No versions or `fixed_in` are given.

**Finding 2** (each unit's electrode row is a macro contact along the shaft, not the microwire tip). The output shows it:
- Cell 8 (`finding-unit-electrodes`) prints ECR contacts spaced 4.1–6.3 mm apart, about 36 mm over seven gaps.
- Units sit on rows ECR1–ECR8, and ECR3–8 are labelled superior temporal gyrus.
- 614 of 809 units get a non-MTL region.

That these row numbers are microwire numbers is an inference, but it fits the units' spread over rows 1–8 and the paper's statement that the microwires protrude 4 mm from the tip. `critical` is right: units are filed under the wrong area, nothing in the files flags it, and region analyses that take `location` as given come out wrong. No versions or `fixed_in` are given.

No other finding is rated `critical`. The ratings of the major findings are reasonable. Finding 4 (no set-size signal) would become critical if a reordering of the labels were confirmed.
