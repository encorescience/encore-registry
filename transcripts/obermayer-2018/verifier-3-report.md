**Verifier report, round 3: obermayer-2018-01 (doi:10.1038/s41467-018-06628-w, EBRAINS AXTS-EN0 v1)**

The claims file has 24 claims, and the attempt record has 24 outcomes. Only one outcome has a `proposed` entry: fig8-human-putative-mc, which would move from partially_reproduced to not_reproduced. The other 23 outcomes are not covered by this round.

| Claim id | Proposed outcome | Agree? | My outcome if different | Reason |
|---|---|---|---|---|
| fig8-human-putative-mc | not_reproduced | Yes | — | See below. |

**1. What the criterion requires**

- In the claims file, "the interneuron features" in the partial clause refers back to "such an interneuron". That means one cell with a sag, a rebound spike, accommodation and facilitating EPSPs from a pyramidal cell. The claim statement lists the same four features.
- Read as written, a partial outcome therefore needs at least one cell that carries all four features. The loop is the only part that may be missing.
- The proposal applies the criterion this way.

**2. No candidate carries the four features**

- Cell 24: under the main and strict settings, no candidate receives any detected connection. Under lenient, one candidate does: H114_cell2 ch2, whose inputs depress (1.101 → 0.645 mV and 1.006 → −0.099 mV).
- Cell 34, last three lines: under main, lenient and strict, 0 candidates have a facilitating input, 0 are driven to fire, and 0 have all of these.
- The unmatched candidate, H115_cell2 ch0, does not change this. In cell 28 it receives no detected connection in the connectivity file, so it would not have a facilitating input even if it were matched.

**3. The only near-miss does not have the intrinsic features**

- The two facilitating pairs both go to cells without the intrinsic features (cell 28).
- H114_cell1 ch1 has a sag ratio of 0.03, below every setting. Its "facilitation" is also weak: the first response is −0.051 mV and responses 6 to 15 average −0.071 mV.
- H115_cell2 ch1 has no step recording (cell 31).
- Sag is now measured at −250 pA, which I asked for in round 1 (point 6). That choice was not made to reach this result.

**4. The new numbers derive from the data**

- I recounted H115_cell2 ch1 under ch0's drive from the AP times printed in cell 32. The counts match cell 34:
  - 200 to 845 ms: 9 APs in 6 of 11 sweeps, 0.82 per sweep.
  - 200 to 350 ms: 7 APs, 0.64 per sweep.
  - 1200 to 1845 ms: 3 APs, 0.27 per sweep.
  - After 845 ms: 9 APs.
  - Excess over the late window: 0.55 per sweep.
- With only the APs from the train window, the spike-triggered averages in ch3 are −0.037 mV (z −0.17) and −0.102 mV (z −0.41). Neither is below the shift predictors.
- None of the 8 window-restricted averages shows a time-locked IPSP (cell 34).
- This addresses my round-2 points (b) and (c).

**5. Minor text issue (does not change the outcome)**

- Cell 34 gives 0.31 per 645 ms as the 0 to 190 ms baseline of ch1 within ch0's own drive sweeps.
- Cell 35 and the record's notes still compare 0.82 with 0.11, which is the baseline taken from other sweeps (cell 30).
- The excess over the late window is the measure that holds, and both texts already state it.

**6. Claims file**

The claims file does not misread the paper here. It tests physiology only and says so, because morphology (the L1 axon) is not in the dataset.
