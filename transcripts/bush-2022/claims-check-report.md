The claims file for `bush-2022` is **ready for an attempt**: `ready: true`, dated 2026-12-29. I made corrections to nine claims' criteria or statistics and to the header.

**Checker result:** `37 claims, 37 quotes, 73 statistical values, 4 problems`. The four problems are the p-values 0.014, 0.011, 0.012 and 0.57 from Figure 6B. They are printed only inside the plots, and I confirmed them on eLife's published image. I also viewed Figures 1 to 6 and the supplements to Figures 3, 4 and 5 there, and recomputed most of the printed p-values from their F and t values.

**Substantive changes**
- **`fig5b-faster-recovery-resilient`**: the order of the two ANOVA readings is reversed. The printed 136 and 187 error degrees of freedom imply day as a factor between sets of recordings, not within mouse as the file had it.
- **`fig3e-resilient-swa-theta`**: the criterion cited Figure 3C's degrees of freedom. It now uses those of Figure 3E, and the theta values fit an ordinary ANOVA.
- **Both `fig3e` claims**: the test was recorded as repeated measures ANOVA, but the legend for E names no type.
- **`fig4f-swa-after-defeat`**: added an ordinary ANOVA as a second reading, which 8 and 63 degrees of freedom fit. The printed p of 0.028 after restriction should be 0.046.
- **`fig4s1b-more-fragmentation-after-defeat`**: the ANOVA is now stated as ordinary, with the repeated form as a variant. Two printed p-values do not follow from their F.

**Smaller changes**
- **`fig4d-recovery-after-defeat`**: noted a second printed p that does not follow from its F (0.23 printed, 0.085 computed), and that the test implies 9 mice.
- **`fig6a-infralimbic-coherence-higher-resilient`**: noted that its F gives p = 0.0012, not the printed 0.0024.
- **`fig4c-susceptible-more-recovery-before-defeat` and `fig4d-recovery-after-defeat`**: the 60 to 130 min range now applies to total and NREM sleep only.
- **`fig2c-cno-nrem-six-hours`**: the one-bin margin is marked as chosen here, and the reason for the preferred reading is given.
- **`fig1d-corticosterone-unchanged`**: noted that the Methods' sample groups differ from the panel's five groups.
- **Header**: lists updated to match.

**Still open**
- **Figure 2B:** by eye, the bars give group differences near 95 min NREM and -39 min REM, against 114.6 and -31.6 in the Results. The paper does not explain its numbers, so `fig2b-sleep-amount-change` may fail for that reason.
- **Figure 3 supplement:** the legend says n=10, but fewer than ten pairs can be told apart in the panel.
- **Figure 4G and H:** the legend claims higher slow-wave activity in susceptible mice, but the panels mark all but one comparison not significant. Only that one has a claim.
- **Undefined in the paper:** NREM bout, brief arousal, the EEG lead in 3E, the normalizing baseline in 4F and the source of the wave threshold. The criteria name readings for each.

Every main finding has a claim, and none comes from outside this paper. Only `claims/bush-2022.yaml` changed; nothing was committed or pushed.
