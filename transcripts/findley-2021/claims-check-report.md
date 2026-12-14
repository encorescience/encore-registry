I've checked and corrected `claims/findley-2021.yaml`, and it is ready for an attempt. Nothing was committed or pushed.

**Checker:** `claims/findley-2021.yaml: 41 claims, 41 quotes, 25 statistical values, 0 problems`. It reported 27 statistical values before my changes; two threshold entries were removed.

**Changes, by claim**
- **fig2b-first-session-above-chance, fig6d-mouse-identity-decoded:** removed the `statistics` entries. The p < 0.05 and p < 0.01 there are thresholds used to count mice (24 of 25, 8 of 9), not results. The counts stay under `expected`.
- **fig1e-thermistor-latency:** it is now named as open whether the reported mean and SD are from the 301 latencies before exclusion or the 287 kept.
- **fig1d-odor-gradients:** the criterion asked for a "trial-to-trial coefficient of variation within trials", which contradicts itself. It now uses the spread of the 25 ms chunk means within each trial, which is how the Methods cut up the odor-sensor (PID) recordings.
- **fig2c-omission-chance:** the file said only a one-sided test can give p near 1. That is wrong: a two-sided test gives p near 1 when performance is close to half. The one-sided reading now rests on the Methods ("above-chance performance"), and two-sided is a variant.
- **fig2f-naris-occlusion:** the "no effect" test now covers only the comparisons involving the stitch. The paper says nothing about sham against no stitch.
- **fig3a-sniff-time-course:** the spatial part is judged on the across-mouse mean map, as Figure 3G shows it. The per-mouse "8 of 11" rule went beyond the paper.
- **fig8e-motif-onsets-locked-to-sniff:** replaced the made-up "at most a third of approach motifs" with the paper's counts (one approach motif in time, two in phase). The significance threshold is now open: the legend gives p < 0.01, but the Results count p = 0.015 as significant. The 12.5 ms bin width is now credited to the Figure 8C legend, where it is given.
- **fig8d-phase-consistent-across-mice:** the phase spread is judged over all motifs, as the paper says "some motifs", not over investigation motifs only.
- **fig10c-correct-more-investigation-transition-zone:** reading (a), a per-bin 0.5 to 99.5 percentile test, was weaker than the reported p < 0.001. It is replaced with a reading that compares each bin with the largest shuffled difference over all bins. fig10g, fig10hi and fig10s1 inherit this.
- **fig10g-investigate-across-midline:** the paper does not say on which side the extra lateral investigation on incorrect trials lies. The chosen side stays the main reading, and either side is a variant.
- **fig5a-kinematics-locked-to-sniff:** how the trial shuffle is built is now named as a reading; the paper says only "trial-shuffled".
- **fig5bc, fig5s2, fig6s2, fig7a, fig7cd, fig8d:** tests, counts and bounds the paper does not give are now labelled as choices.

**Still open (recorded in the check entry)**
- Figure 2B gives n = 26 in the legend and 25 in the text.
- The Methods say all 26 mice passed 80% within 1 to 4 sessions, while the Results say 19 of 26 did within four.
- The Figure 8E legend and the Results use opposite conventions for the half-filled symbols.
- I did not re-read the paper's code. Criteria that cite it were checked only against the Methods.
- There is no PDF, so I did not see the figures.

Every main finding has a claim, and every claim comes from this paper.
