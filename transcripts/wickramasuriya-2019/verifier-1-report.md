**A. Outcomes**

The claims file has 13 claims. The notebook tests 4 and records 9 as blocked (too_large).

| claim | my outcome | reason |
|---|---|---|
| table1-participants | reproduced | Cell 13: age, sex and BMI match for all six subjects (BMI within 0.01). I checked this against the live `subjectinfo.csv` on PhysioNet and it agrees (for example subject 12 is 53 kg and 162 cm, BMI 20.195). |
| table2-time-constants | not_reproduced | Cells 17 and 18: at most 2 of 12 values are within tolerance, under resampling readings (a) and (b) with p = 1, and 1 and 0 of 12 with p = 0.5. The criterion needs 6 for partial. τd settles near 2.0 to 2.3 s for most participants. The result is probably an artifact of the implementation (problem 1). |
| table2-impulse-counts | partially_reproduced (by the letter of the criterion) | Cell 21: no count is within tolerance under any reading. Under (a), p = 1 the counts are [121, 113, 73, 64, 314, 167] against the paper's [20, 17, 14, 8, 35, 28], 4 to 9 times too many. The ranking (P4 lowest, P5 highest) holds only under that one reading, and the criterion grants partial for the ranking alone. As evidence this is weak. |
| table2-goodness-of-fit | reproduced (by the letter of the criterion) | Cell 23: R2 is above 0.93 for all six under every reading (0.996 to 1.0). The values are well above the paper's 0.94 to 0.99 because the fits use 4 to 9 times more impulses, so the match says little about the paper's fit. |
| table3-simulated-recovery | blocked (other: not run; data available) | Not run. The claim needs nothing beyond the τ and u already in `FIT`, and it costs about as much as cell 16. "too_large" does not hold: the data are small and the cost is runtime. |
| fig4-participant1 | blocked (other: not run; data available) | The EM, HAI and measures exist in `scr.py` but were never executed. The archive has everything needed: 8 Hz EDA and the period annotations for all six subjects (cells 3 and 10). |
| fig4-participant2 | blocked (same) | Same as participant 1. |
| fig4-participant3 | blocked (same) | Same as participant 1. |
| fig4-participant4 | blocked (same) | Same as participant 1. |
| fig4-participant5 | blocked (same) | Same as participant 1. |
| fig4-participant6 | blocked (same) | Same as participant 1. |
| fig4-cognitive-above-emotional | blocked (same) | Same as participant 1. |
| fig4-state-follows-hai | blocked (same) | Same as participant 1. |

**B. Problems**

1. [affects a conclusion] `scr.deconvolve`, `gcv_focuss_plus` and `_gcv_lambda`: the sparse recovery over-detects impulses. I ran it (p = 1, 4 starts) on synthetic data from the paper's own model at the paper's 25 dB SNR, with known ground truth:

   | true τ (r, d) | true impulses | recovered τ | recovered impulses | R2 |
   |---|---|---|---|---|
   | 0.68, 2.59 | 20 | 0.47, 1.89 | 103 | 0.997 |
   | 0.60, 3.00 | 35 | 0.54, 1.60 | 144 | 0.997 |
   | 0.96, 1.88 | 8 | 0.54, 1.89 | 31 | 0.997 |

   Near noise-free, the first two cases are recovered exactly. So the GCV λ fits noise and biases τ. The paper's Table 3 shows its own pipeline recovering counts within 1 to 3 and τ within 10% at 25 dB. This implementation fails that check, so the Table 2 misses (problem-free reading of cells 17 to 23) cannot be attributed to the paper or the data. The table3 run the notebook skipped would have exposed this.

2. [affects a conclusion] `phasic_2hz` and `cvxeda`: cvxEDA runs on raw µS values. Greco et al. recommend z-scoring the input. The defaults alpha = 8e-4 and gamma, and the paper's fixed 0.01 impulse-amplitude threshold, all depend on scale; Discussion 3.1 says the parameter "depends on how the data is scaled". The paper leaves input scaling open, and it can change the impulse counts, but it was run under only one reading. The claims file does not name this detail either (a gap in the claims file, reported here and not corrected).

3. [affects a conclusion] Header cell 0: the 9 blocked claims are recorded as `too_large`, but the dataset is small and the limit was the author's runtime. Table 3 under the adopted reading needs about 6 deconvolutions per noise draw (about 1 to 2 min with 4 workers by my timing). The Figure 4 claims could have run under the adopted reading alone (a, p = 1) without the full grid.

4. [does not affect a conclusion] `scr.periods`: the backward-counting window is taken as the first 180 s of `CognitiveStress`. That annotation lasts 346 to 364 s (cell 10), not 300 s, and nothing checks where the extra 46 to 64 s falls. If it comes before the counting starts, the τ segment is shifted. Given the size of the misses in problem 1, this cannot change the outcomes.

5. [does not affect a conclusion] Cells 16, 18 and 21: only one seed was run (`OFFS = [0]`), where the protocol asks for five. The notebook says so. The spread of SSE across starts is large for P5 and P6 (up to 111 and 2.6), and P5 under (a), p = 1 converged in only 1 of 10 starts. The τ estimates are therefore unstable.

6. [does not affect a conclusion] Reading p = 0.5 is the author's addition, stated as such. It is not one of the claims-file readings and does not change any outcome.

7. [does not affect a conclusion] Checked and correct: `design` matches `kernel_matrix` and the paper's b_k and a_k (largest difference 1e-9). The cvxEDA transcription matches Greco's QP form, with gamma = 1e-3. The R2 readings, the `within` tolerance, and the Newton step and HAI formula in `_estep` and `arousal` match Methods 1.3. Every number in cells 13 to 23 comes from the loaded data.

**C. What I could not check, and the output that would have let me**

- Whether the over-detection also occurs on the real phasic signals for a known reason. A per-participant histogram of impulse amplitudes and the GCV-selected λ at convergence would show this.
- Any Table 3 or Figure 4 outcome, and how the paper's chance level p0 compares with the notebook's. This needed the table3 run (`sim_job` on `FIT[0, "a", 1.0, s]`, with the true and recovered counts and the τ errors), plus the p0 values, EM convergence flags, HAI traces and `fig4_parts` output under at least the adopted reading.
- The cvxEDA input-scaling question. Impulse counts from z-scored cvxEDA input under (a), p = 1 would have settled it.
- Whether the extra length of the cognitive period comes before or after the counting task. An EDA or accelerometer plot of the whole `CognitiveStress` period per subject would have shown where it falls.
