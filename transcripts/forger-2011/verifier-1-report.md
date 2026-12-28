## A. Outcomes

"Elicited" is the notebook's main spike rule. "All" and "relaxed" are its two variants.

| Claim | My outcome | Reason |
|---|---|---|
| fig2b-depolarizing-rms | not_reproduced | Cell 31 gives a reduction of 11.5% (phi 1.5) and 11.2% (phi 1) over 20 msec, and 60.4% and 60.3% over own durations. The accepted range is 36 to 44%. The printed end state (E1) was only solved 43 to 52% of the way, where the reduction is already negative. My SLSQP solution of the phi 1 case agrees (RMS 1.04 on a coarse grid, against 1.026). |
| fig2b-oscillatory-component | reproduced | Cell 33, phi 1: current +0.58, then -0.65, then +2.57, and V +0.93, then -1.30, before the final depolarization. Phi 1.5 shows the same. |
| fig2c-rebound-rms | not_reproduced | Cell 35 gives 4.5 and 5.9% over 20 msec, and 32.5 and 33.4% over own durations. The range is 19.8 to 24.2%. I varied the pulse from 0.1 to 20% above threshold and each figure moved by 0.1 points at most. |
| figs1-endogenous-similar | reproduced | Cell 37, phi 1: cosines are 0.988 and 0.999 to the same end state, and 0.874 and 0.973 to Figure 2. Phi 1.5 did not converge, but one reading is enough. |
| fig3b-twenty-one-spikes | blocked (data_missing) | The longest noise stimulus is 38.1 sec. The only setting that pools to 90 sec or more has 9,503 spikes at 83 Hz (cell 45), so it is not a rare-spike trial. |
| fig3c-optimal-elicits-spike | blocked (data_missing) | No trial replays an average. The non-noise trials are seven square-pulse records (cell 9). |
| fig3c-rectangular-pulses-fail | blocked (data_missing) | There is no optimal-stimulus trial to match RMS against. The recorded pulses are 5 or 10 uA/cm2, and all evoke spikes. |
| fig3d-index-gaussian | reproduced | Cell 17: 67.5 to 69.5% within 1 SD and 94.8 to 95.9% within 2 SD, under every rule, window and trial reading. |
| fig3d-spikes-above-2sd | reproduced, weak | Elicited: 4 of 4 spikes in axon 2 and 2 of 2 in axon 6 (cell 19). Only axon 2 is evidence, since random times pass 49 to 58% of the time in axon 6 and about 1% in axon 2. It fails under "all" (axons 1, 3 and 6) and "relaxed" (7 of 8 axons). |
| seven-axons-confirmed | partially_reproduced | The index parts hold in the two testable axons (cell 21). The replay and pulse parts cannot be tested in any axon. |
| fig4-two-phases | reproduced, weak | Elicited: 2 of 2 axons, with n = 4 and n = 2. Random times pass 18 to 33% of the time (cell 23). "All" gives 2 of 4 and "relaxed" 7 of 8. |
| fig4-peak-few-msec | reproduced, weak | Elicited: maxima at 2.2 and 1.7 msec, 2 of 2 axons (cell 25). "Relaxed" supports it with 7 or 8 of 8. "All" gives 2 of 4. |
| fig4-early-depolarization-varies | reproduced by the letter, very weak | Elicited, reading (b): present in axon 2 (0.48) and absent in axon 6 (-0.07). Reading (a) finds it in neither. The absence in axon 6 depends on where its minimum falls (problem 2). |
| results-model-waveforms-fail | blocked (data_missing) | No trial applies a model waveform. |
| fig5a-two-minima-rms | partially_reproduced | Cell 39 finds two distinct minima. The depolarizing one is lower by 55.2% (phi 1.5) or 51.2% (phi 1), outside 34.2 to 41.8%. |
| fig5b-model-matches-noise | not_reproduced | Elicited: at most 1 of 2 axons passes (cell 41), which is not more than half. "Relaxed" passes in 5 to 8 of 8 axons with maxima aligned and 0 of 8 with ends aligned. |
| fig5c-revised-model-matches | partially_reproduced | Axon 2 reaches 0.84 to 0.93, above the original model (cell 43). The early to late ratio is 0.107, not below 0.1, and is higher than the original model's 0.058, opposite to the paper. |
| fig6a-inhibitory-ratio | blocked (data_missing) | Every noise trial is balanced: the largest mean is 0.125 of the RMS and skewness is within 0.19 of zero (cell 3). |
| fig4-balanced-ratio | partially_reproduced | The notebook blocks this, but the criterion gives partial credit when one half holds. The median balanced ratio is 0.71 (cell 45), inside 0.4 to 1.1. The comparison with inhibitory currents is missing. |
| fig6b-inhibitory-matches-second-optimum | blocked (data_missing) | There are no inhibitory-only trials. |
| fig7a-short-excite-long-inhibit | blocked (data_missing) | The archive has 10 msec currents, not 20, in axon 6 only. |
| fig7b-correlations | blocked (data_missing) | Same reason as fig7a. |
| fig7c-high-ph-shapes | blocked (data_missing) | No pH condition is recorded, and there are no 20 msec currents. |
| fig7c-difference-more-pronounced | blocked (data_missing) | Same reason as fig7c-high-ph-shapes. |

Archive check: I read the PhysioNet page, the file list and `Recording-Info.ods`. The table has only trial, decay, Poisson rate and Vrms columns. Decay is 1 or 10 msec, or the entry is a pulse. Nothing mentions pH, inhibitory-only input, replayed averages or model waveforms. The page says the data come from a 2006 paper and were "also used" in this one. Of the blocked claims, only fig4-balanced-ratio can be tested in part.

## B. Problems

1. [affects a conclusion] Cells 6 and 7, `triggers`. The 50 msec silence rule is the author's own, and it is stated as an assumption. I find it reasonable, because the excluded spikes mostly continue a train that began before the noise. It still decides fig3d-spikes-above-2sd, fig4-two-phases and fig4-peak-few-msec, which fail or drop to half of the axons under "all". The conclusions should say so.

2. [affects a conclusion] Cells 15 and 27, `phases` and `early`, axon 6 elicited (n = 2). The global minimum is at -12.4 msec, so the search for an early phase covers only 14 to 12.4 msec. The plot in cell 15 shows a positive lobe of about 0.8 of the maximum near -8 msec, then a second trough near -4 msec almost as deep as the first. Measured from that later trough, axon 6 would probably have an early phase under reading (b), and no axon would lack it. This average is also not a clean two-phase shape.

3. [affects a conclusion] Cells 15 to 27 and 41. All main results on recordings rest on six spikes in two of eight axons. An SEM from two spikes means little (axon 6 has z = -10.1 at its minimum). One axon 6 spike, in a6t11, comes 80 msec into the noise after a running train, and axon 6 drops out at 100 msec of silence. The fig5b failure also rests on this axon.

4. [affects a conclusion] Cells 0, 44 and 47. fig4-balanced-ratio is labelled blocked, although its criterion allows a partial outcome and cell 45 computes the testable half.

5. [does not affect a conclusion] `squid.upstroke`. The search drops the last three samples, so it cannot return less than 0.32 msec before the peak. On synthetic spikes with a true value of 0.12 to 0.24 msec it returned 0.32. Nearly every W1 to W2 shift in cell 15 is exactly 0.32 msec, which suggests the limit is being hit. W2 is then almost the same as W1 and hardly tests the second reading.

6. [does not affect a conclusion] Cell 39. The perturbed hyperpolarizing searches end 1.9% (phi 1.5) and 1.2% (phi 1) above the minimum, not at it, although the printout says "returns to". The error is far too small to bring 51 to 55% down to 38%.

7. [does not affect a conclusion] Cell 43. The early ratio of 0.107 is close to the 0.1 bound. At phi 1, I moved the spike threshold from 50 to 80 mV and the ratio stayed at 0.106 to 0.107, so the partial outcome is stable to that choice.

8. [does not affect a conclusion] Cell 37. Phi 1.5 is reported only as "solved False". The printed end states do not spike at phi 1.5 (peaks of 8 and 3 mV), so that reading is not meaningful. The text "end state spikes (peak 8 mV above rest)" is misleading.

9. [does not affect a conclusion] Cells 7 and 23. T1 is said to be axon 2 alone, which is true only for "elicited". Under "all", several trials have two or more spikes, and T1 is shown only for the Gaussian test.

10. [does not affect a conclusion] Cells 10 and 15. Much of the noise is the same sequence replayed, so "relaxed" spikes in one axon are not all independent and their SEMs are probably too small. This concerns the variant only.

11. [does not affect a conclusion] Cell 31. E1 was never solved to the printed state. The text should call it unsolved with a worsening trend, not a tested reading.

Checks that passed:
- Units match the archive page, and the hash of the checksum list matches.
- All trial labels map to the right file names.
- `index`, `scores` and `null` behave correctly on synthetic noise.
- An independent integration of the two phi 1 pulse optima reaches the target end states.
- I found no place where the claims file misreads the paper.

## C. What I could not check

- Spike detection on the raw voltage. The 0 mV height, 30 mV prominence and 3 msec distance were never varied. A missed small spike in a fast train would create a false silence and a false elicited spike. A table of elicited counts at several thresholds, with voltage traces around the six deciding spikes, would settle this.
- Whether the upstroke limit is reached in the real spikes. A histogram of peak minus upstroke time, with the search allowed up to the peak, would show it.
- The depth and z of axon 6's second trough near -4 msec, and the height of the lobe before it. I read these from the plot. Printed local extrema with their SEMs would let the early-phase claim be decided properly.
- Whether the noise onset and offset are correct in the nine rare-spike trials. A plot of the current with the detected limits would show it.
- Whether any of these recordings are the seven axons of the paper. The archive does not say, and no notebook output could establish it.
