**Verifier report, round 2: Chen et al. 2013 (doi:10.1038/nature12354) on CRCNS cai-1**

Counts from the claims file and the attempt record: the claims file has 29 claims and the attempt record has an outcome for each of them, with no extra or missing ids. The outcomes are 2 reproduced, 3 partially reproduced, 3 not reproduced and 21 blocked (data_missing). Five outcomes carry `assumed: true`.

### 1. Outcomes

| Claim | Agree? | Assumption stated and reasonable? |
|---|---|---|
| fig3-single-ap-amplitude: not_reproduced, assumed | Yes. Under isolation (a), at most 1 of 3 values is within tolerance (cell 20: 27.4 / 19.0 / 6.9). | Yes. The assumption is isolation (a), the Methods' 1 s rule, which the criterion fixes. F0 (b) could not be run, and the record says so. |
| fig3-6s-six-fold-5k: not_reproduced | Yes. The ratio is at most 3.97 under isolation (a) and 5.38 under (b) (cell 25). | Not flagged as assumed, and it needs no flag. |
| fig3-detection-6s: partially_reproduced, assumed | Yes. Efficiency is 98.44 / 98.66%, and the count is 309 against 250 ± 25 under every reading (cell 29). | Yes. The sensor template under per-cell thresholds follows the Methods' "average of all 1 AP traces". |
| fig3-detection-6f-5k: reproduced, assumed | Yes. With the sensor template and per-cell thresholds, GCaMP6f is 84.86 / 81.76% and GCaMP5K 10.14 to 16.34%, both in, and the order holds in 24 of 24 readings (cell 31). It also holds with noise (b), where 1% false positives are resolved (1.00 to 1.13%). | Yes. This is the reading I asked for in round 1. Caveat: GCaMP5K is 5 cells at 0%, two at 42.9% and one at 5.6% (cell 31). The mean passes on a wide tolerance. |
| fig3-kinetics-6s-6f-5k: not_reproduced | Yes. The best reading has 4 of 6 values in, but the decay order fails. No reading has 4 or more values in with both orders holding (cell 34). | Not flagged as assumed. The interpolation and frame-offset choices are stated as deviations and do not change the outcome. |
| fig3e-peak-vs-ap-count: partially_reproduced | Yes. Peak dF/F0 rises from 1 to 3 APs under every bin mode, peak reading and summary, and no 1 AP count is within 10% (cells 38, 39). | Not flagged as assumed. |
| supfig10-burst-resolution: partially_reproduced, assumed | Yes. GCaMP6s 75-100 ms, GCaMP6f 50-75 ms (cell 42), which agrees with my by-eye reading. | Yes. The step rule is stated, varied over three thresholds, and agrees with the figure. |
| supfig15-neuropil-needed: reproduced, assumed | Yes. 17 of 20 cells on the proxy and 15 of 20 on the correlation (cell 45). By eye in the cell 46 figure, raw-trace transients that follow the neuropil are reduced after subtraction in the GCaMP6s cells where they occur (for example 20120416_cell1, 20120417_cell3, 20120515_cell1). Most GCaMP6f cells have little neuropil-driven signal to judge. | Yes, both measures are flagged. |
| fig3-6m-values and the 20 other blocked claims: blocked, data_missing | Yes. Cell 49 lists only three folders. | Not applicable. |

### 2. Sentences the printed numbers do not support

- **Cell 26 and the record's fig3-6s-six-fold-5k notes:** "so the shortfall rests on the noise in the small GCaMP5K averages." The floor-subtracted ratio is 6.02 / 6.10, barely above 6, and cell 23 itself says "The floor over-corrects somewhat". That makes the subtracted ratio an upper bound, not evidence that the shortfall is noise. "May rest on" is what the numbers support.
- **Cell 23 and the record's amplitude notes:** "The floor over-corrects somewhat, since a response fixes where the maximum falls." No printed output measures this. It is reasonable, but it is argument, not result.
- **README:** "When the detection template is the average of all of a sensor's single-spike traces, as the Methods say, the GCaMP6f and GCaMP5K detection efficiencies match the paper's". This is true only with per-cell thresholds. With the same sensor template and pooled thresholds, GCaMP6f is 77.3 / 77.7%, outside tolerance (cell 31).
- **Cell 50, Summary:** "GCaMP6s detection is 98.4 to 99.1%". Under the Methods' isolation, pooled thresholds give 97.4 / 97.7% (cell 29), and isolation (b) gives 98.26 to 99.17%. The range holds only for per-cell thresholds under isolation (a).
- **Record, fig3-detection-6s notes, and cell 30:** "98.44 +/- 0.81%". Cell 28 prints the s.e.m. as 0.8. This is minor.
- **README:** "It takes about five to six minutes". Cell 49 prints a run time of 4.8 min. This is minor.

Every other numeric sentence I checked matches cells 6 to 49. That covers the counts, ranges, per-cell values, the 64 of 66 lag result, the 0.66 maximum correlation, the 120 s of imaging without ephys, and the noise floors.

The verifications section restates my round-1 reasons almost verbatim, which is faithful, and folds problems 1, 3, 4, 5, 6 and 7 into the matching claims. Two small issues:
- The cell numbers it cites (18, 21, 24, 25, 27, 29, 31, 33) refer to the round-1 notebook. They now point at different cells, and the record does not say so.
- For problem 2 the reason cites "(problem 2)" without its content: isolation (b) admits spikes 0.17 to 1 s after another AP and gives 488 against 250.

### 3. Round-1 points

**Resolved:**
- Problem 1: sensor-template reading run; the outcome changed correctly.
- Problem 3: noise-floor control added (cell 22).
- Problem 4: per-cell GCaMP5K kinetics printed (cell 35). Noise crossings are confirmed, and the outcome is correctly left as the criterion gives it.
- Problem 5: per-cell summary and b-1s-pre added (cell 39).
- Problem 7: by-eye agreement stated.
- Problem 8: realised false-positive rates printed (cell 31).
- C, raw data: the GCaMP5K raw archive was listed and two ScanImage headers searched, with no stimulus times found (cell 12).
- C, the 309 against 250 count: per-recording counts printed (cell 18), and the gap is recorded as `selection_undocumented`.

**Partly resolved:**
- Problem 6: the figure of all 20 cells was added (cell 46), but the conclusion states no by-eye judgement. My reading above supports the outcome.

**Remaining, bearing on a conclusion:**
- The claims-file misreading of isolation (problem 2) still stands. The criterion takes the Methods' 1 s isolation, so isolation (b) does not count as a reading, and under (b) the amplitude claim would be reproduced (3 of 3, cell 20). The record refers it to a reader.
- F0 reading (b) cannot be run, so whether it would change the amplitude and kinetics outcomes is unknown.
- The amplitude outcome is borderline: less the noise floor, GCaMP6s is 0.3 above its bound.
- The overstated "rests on the noise" wording and the missing per-cell qualifier in the README, both in section 2.
- Not resolved and not bearing on a conclusion: problem 9 (frame timing) and ref. 16 (Akerboom et al. 2012) for the GCaMP5K definitions.

### 4. Critical findings

No finding in the attempt record is rated `critical`.

The rated findings are 1 (major), 2 (minor), 3 (minor) and 6 (minor); findings 4 and 5 carry no severity. Their cells show what they state:
- Finding 1, no stimulus times: cells 6, 10 and 12. `major` fits, since it blocks the paper's F0.
- Finding 2, ephys shorter than imaging: cell 8. `minor` fits, since the ephys end time is in the files.
- Finding 3, the 50 Hz GCaMP5K rate against the script's 60 Hz: cells 9 and 12. `minor` fits, since the timestamps show it.

None should be rated `critical`. Cell 14 finds no recording deposited twice, and cell 16 shows fluorescence and spikes on a shared clock.
