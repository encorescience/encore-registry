The attempt on bender-2026 is recorded and handed over. Of 20 claims, 9 are reproduced, 5 partially reproduced and 6 blocked. The entry's checks give 0 errors, the notebook runs from a clean environment, and nothing was committed.

## 1. Outcomes

| Claim | Outcome | Result (paper's value in brackets) |
|---|---|---|
| fig5b-gain2-too-slow | reproduced | 298.5 s under 40%, mean 50.75%, SD 16.98% (same) |
| fig5c-gain5-near-setpoint | reproduced | mean 51.05%, SD 9.53% (51.05, 9.52); peak at 722.5 s |
| fig5d-gain10-near-setpoint-ringing | reproduced | mean 50.60%, SD 8.02% (same); 3 trials oscillate |
| fig7-time-to-setpoint | reproduced | all six values match |
| fig7-two-gain2-trials-after-perturbation | reproduced | 2 (2) |
| fig7-gain2-slower-than-5-and-10 | reproduced | p = 0.0040 and 0.0011 (same) |
| fig7-gain5-gain10-similar | reproduced | p = 0.0631 (same) |
| fig8-time-in-zone | reproduced | all six values match |
| fig8-no-significant-differences | reproduced | p = 0.0273, 0.0521 and 0.7239 (same) |
| fig6-gain2-slow | partial, assumed | 6 slow, 3 stable (8, 1) |
| fig6-gain5-stable | partial | 5 to 7 stable (9) |
| fig6-gain10-oscillations | partial, assumed | 5 stable, 3 oscillating, 1 slow (6, 3, 0) |
| fig4-block-starting-amplitude | partial | mean 1.86 mA, SD 0.994 (1.8, 0.9; SD limit 0.99), on 8 of 9 sets |
| fig3-bidirectional-single-electrode | partial | all 27 trials switch to block; only 5 return to stimulation by 720 s |
| fig4-stimulation-sensitivity, fig4-block-sensitivity, calibration-linear-fits | blocked, `data_missing` | no calibration recordings |
| fig5a-no-control-trajectory | blocked, `data_missing` | no trials without control |
| discussion-slow-block-to-stimulation, discussion-onset-no-impact | blocked, `methods_underspecified` | the paper gives no measure |

The reported Figure 5, 7 and 8 values come from the authors' deposited normalized traces. I recomputed them from the raw beat times with the authors' smoothing and their saved 0% and 100% levels, and they stay within tolerance. They do not if 0% is the lowest heart rate of the test stimulation, as the Methods say.

## 2. Dataset, assumptions and questions

**Major problems in the dataset**
- The calibration recordings, the calibration slopes and the four trials without control are missing.
- `performances.xlsx` gives 12 of 27 trials the start time and internal number of another trial.
- The gain 5 classification file holds a gain 10 trial in place of a gain 5 one.
- The 0% levels used are more than 10 bpm above the lowest heart rate of the test stimulation in 10 of 26 trials, with no explanation.
- One rat's control amplitude is in volts, with no conversion to current.

**Minor problems in the dataset**
- Two saved 100% levels differ from the ones used.
- The CSV exports leave out the frequency envelopes.
- The rats' ages, and one weight, differ from the paper.

**Problems in the paper**
- The Figure 6 counts do not fit the times behind Figure 8.
- The deposited classification code uses limits of 35 and 66%, not 40 and 60%, and does not give the Figure 6 counts either.
- The test stimulation was on the perturbation electrode for 44 to 314 s, not on the control electrode for under 30 s.

**Assumptions**
- For fig6-gain2-slow, I assumed the deposited code shows how the categories were meant.
- For fig6-gain10-oscillations, I assumed the Discussion's wording of the oscillation rule.

**Questions for the paper's authors**
- How was the 0% level chosen?
- Which traces, thresholds and rule order gave the Figure 6 counts?
- What counts as a slow transition, and in how many trials was it seen?
- What measures of onset response and efficacy support the onset statement?

I asked a reader no questions.

## 3. Protocol points

1. A claim that depends on a blocked claim is to be blocked. In fig3, a testable part already fails, which settles the outcome, so I recorded it as partially reproduced and stated the deviation.
2. The protocol does not say whether authors' processed data in the dataset can decide an outcome. I used the deposited traces for the reported values and showed the raw recomputation beside them.
3. It does not cover paper code found only inside the dataset, which the reader never saw. I ran it as a variant and used it to support one assumption.
4. "Reproduced under any reading" (reader, step 3) and "adopt one reading as an assumption" (author, step 1.6) pull apart when readings split between partial and not reproduced. I marked those outcomes `assumed`.
5. It does not say what to do with a deposited results table, here the R2 values, when the data behind it are missing. The values match the paper, but I kept the claim blocked.
6. The file checksums are asked for in the notebook header. With this many files, the first code cell prints them from the manifest.
7. The Spike2 library opens only file paths, and downloads to disk are not allowed. I opened the files from memory.

## 4. Runtime and failures

The notebook runs in 24 s, and the full check and run took 38 s. The work ended at 20:09 UTC, well inside the limit. Early helper errors in finding when the controller was turned on were fixed before the final run, and nothing is left failing.

The entry is in `entries/bender-2026/`, the record is `attempts/bender-2026-01.yaml`, and the verifier's package is in `executed/bender-2026/handover/`.
