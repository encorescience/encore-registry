**Verifier report, round 1: Tiroshi & Goldberg 2019 on CRCNS snr-1**

The claims file has 17 claims. I checked the notebook's outputs against each criterion, read `snr.py`, and ran the helpers on synthetic inputs in `$TMPDIR`. The CCF lag, the Fourier coefficients of Eq 6/7, the PSTH peak at (1−θ)·T0, PRC recovery from a simulated pacemaker, the model fixed point (0.536), Eq 2 against a direct complex computation, and the null calibration of the bootstrap all behave correctly. I also listed the archive's S3 bucket.

### A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| soma-diameter | blocked (data_missing) | The bucket's `filelist.txt` lists only `data.tar.gz` and the docs. The archive holds four .mat files of electrophysiology (cell 15) and no images, so no part can be tested. |
| fig2e-phase-shift-full-field-larger | reproduced | Every ANCOVA reading gives p ≤ 4e-7 (paper 1.2e-6). Full-field phase is above proximal at 20 of 21 frequencies, and both slopes are positive (0.0080 and 0.0095 cycles/Hz) (cell 19). |
| fig2f-amplitude-comparable | partially_reproduced | Per-cell RST finds no difference (p = 0.34 and 0.26, n = 6), but full-field medians are about 1.7× proximal (7.8 vs 4.5 pA) and the per-cell-frequency RST gives p = 5e-8. Spearman amplitude–phase is significant at 1.5 Hz (p = 0.005, one of 19 testable frequencies). That is about what chance predicts, but it breaks "no significant correlation" as the criterion is written (cell 21). |
| figs1-voltage-independence | reproduced | At −60 and −50 mV every ANCOVA reading gives p < 1e-6 with full-field larger, and per-cell amplitude RSTs are not significant (cell 23). The variant ANCOVA, which the criterion does not require, finds a holding-potential effect at p = 8e-20. That contradicts the claim's clause "do not depend on voltage". |
| table1-cable-fit | not_reproduced | Both τ are within tolerance (8.94 and 11.51 ms), but ρ_proximal is about 0 (6e-11) and ρ_full-field is 0.315 (target 0.44 ± 0.044). So λ and the extent are undefined. Proximal ρ is not identifiable: the error barely changes between ρ = 0 and 0.05 (cell 25). The partial outcome needs both ρ in tolerance, so it does not apply. |
| figs1-rho-minus60 | not_reproduced | Full-field ρ is 0.321 at −60 mV (target 0.22 ± 0.022) and 0.720 at −50 mV (range 0.396–0.484). No reading lands in range (cell 27). |
| fig3c-rise-time-larger-full-field | reproduced | τ rise is 1.48 vs 3.64 ms, both within tolerance, with RST p = 7e-5. All four method × window readings agree (cell 31). |
| figs2-decay-not-different | reproduced | τ decay is 4.95 vs 4.85 ms, RST p = 0.49, and the other readings give p = 0.53–0.87 (cell 33). Caveat: problem 3. |
| fig3d-prc-distinct-earlier-peak | reproduced | Under reading a (triangle fitted to the mean PRC), θ is 0.818 vs 0.733, both within tolerance, and the full-field peak is earlier. The rise-stage ANCOVA gives p ≤ 2e-15 (cell 37). This rests on one reading: the per-cell fits reverse the order (0.650 vs 0.691), and A and C are far from the paper's values (problem 1). |
| fig3d-prc-type-one | not_reproduced | By the criterion, the mean PRC sits below zero by more than its SEM at 40 of 40 proximal and 25 of 40 full-field bins in 0.1–0.9 (cell 39). The "after removing C" variant is not in the criterion. See problem 8 on the criterion itself. |
| fig4b-barrage-raises-rate | partially_reproduced | Both signed-rank tests give p = 3.8e-6, with all 19 cells increasing in each condition. The increases are 42.3% and 30.1% under reading a, and no reading reaches 33 ± 3.3 or 19 ± 1.9 (cell 43). |
| fig4b-rates-similar-across-conditions | reproduced | RST p is 0.919 for baseline and 0.965 / 0.919 for the two steady-state windows (cell 45). |
| fig4c-psth-peak-delayed | reproduced | With onset at 3.0 s, the empirical delay is 12 ms and the fitted θ are 0.920 and 0.765, both within tolerance, with a gap of 0.155 (> 0.068) (cell 47). Aligning on the first pulse instead gives a delay of 8 ms and a full-field θ out of tolerance. σ is pinned at its bound in all 8 fits (problem 4). |
| fig5-current-entrainment | partially_reproduced | The mean locking phase of locked trials is 0.559 / 0.563, inside 0.45–0.66. But all 17 current-injection trials pass the 0.175 threshold, including f/f0 = 1.4–2.4, so the locked-vs-unlocked detuning test cannot run. The "unlocked away from f0" half is not supported (cell 51). |
| fig6-model-locking-phases | reproduced | Stable fixed points are 0.5363 (θ 0.9) and 0.5986 (θ 0.75), and the Euler variants agree (cell 53). I independently got 0.5359. |
| fig6i-full-field-locks-later | reproduced | Under the amplitude-weighted circular mean (both vector readings), the means are 0.557, 0.577 and 0.668, all within tolerance. The shifts are 0.090 and 0.111, inside 0.0648–0.1144. One-sided p is about 1e-4 for full-field vs proximal and about 1e-5 for full-field vs current. The result is stable across 5 seeds and holds with only 2.5–21 Hz trials (cell 55). Under the other two averaging readings the shifts fall out of range. |
| fig6i-entrainment-efficacy | reproduced | Fraction locked is 1.00 for current, 0.97 for full-field and 0.53 for proximal. RST on amplitudes gives p = 4e-7 (current vs proximal) and 2e-8 (full-field vs proximal). The ordering holds when restricted to detuning < 0.3 (cell 57). |

### B. Problems

1. **[affects a conclusion]** Spike detection is never validated (`spikes_from_candidates`; cells 34–35).
   - The docstring says "the notebook shows the threshold's effect", but no cell does.
   - Several barrage cells have 18% of ISIs longer than 1.5× the median and CV up to 1.19, which points to missed spikes.
   - In my simulation, dropping 5% of spikes turns a clean triangle (C ≈ 0, A = 0.02) into one with C ≈ −0.03, A about halved and θ shifted. That matches the notebook's C = −0.023 and A = 0.005.
   - This bears on fig3d θ, fig3d-prc-type-one (the uniform negative offset) and the fig4b percentages.
2. **[affects a conclusion]** fig3d-prc-distinct-earlier-peak passes only when the triangle is fitted to the mean PRC; the per-cell fits reverse the peak order (cell 37). Together with problem 1, the in-tolerance θ is fragile.
3. **[affects a conclusion]** In `fit_double_exp` (cell 29), 26 of 96 fits have τ rise within 5% of τ decay. In the main reading this covers 7 of 11 full-field cells (e.g. Cell10 4.61/4.64, Cell2 2.70/2.71). For those cells the fit has collapsed to an alpha function, so the full-field "decay" constants that figs2 compares are not separable from rise. The rise-time result still holds via peak times (full-field 2.2–5.1 ms vs proximal 1.7–3.4 ms).
4. **[does not affect a conclusion]** `fit_psth` puts σ at its lower bound (0.05) in all 8 fits (cell 47), so θ reduces to 1 − t_peak·F_base, read from one noisy 4 ms bin. The σ unit in the paper (ms^-1/2) is unresolved; σ is not required.
5. **[affects a conclusion]** For fig5, f0 reading (b) is the median rate over the stimulated trials, which entrainment pulls toward f, so the estimate is circular (cell 49). Cells 4 and 5 get f0 = 1.5 and 1.9 Hz. Locking at integer multiples, which the paper allows, is not separated, so "unlocked away from f0" cannot be judged.
6. **[does not affect a conclusion]** The ANCOVAs in cells 19, 23 and 37 and the amplitude tests in cell 21 treat cell-frequency or cell-bin values as independent, which inflates p (e.g. 1e-14 against the paper's 1.2e-6). The means layouts agree in direction. The voltage variant also pools the same cells across −60 and −50 mV (cell 13 shows they are the same cells).
7. **[does not affect a conclusion]** `bootstrap_mean_phase` builds its null from arithmetic means of resampled phases, centred on the weighted arithmetic mean, but compares it with whichever statistic the reading uses (e.g. the weighted circular mean). p reaches the floor of 1e-5. Phases are far from the wrap, so the effect is small.
8. **[affects a conclusion; claims file]** The fig3d-prc-type-one criterion is stricter than the paper. The paper's own fit (A = 0.0103, C = −0.0041, θ = 0.831) is below zero for phases under about 0.33, inside the 0.1–0.9 band the criterion tests. The paper also says negative values are "inconsequential". The not_reproduced outcome partly reflects this reading.
9. **[does not affect a conclusion]** In fig2f, the Spearman correlation pools both conditions within each frequency, so condition confounds amplitude with phase. ρ is NaN at 0.5 and 1.25 Hz because of missing phases (cell 21).
10. **[does not affect a conclusion]** The main fig6i analysis includes 6 trials below 2.5 Hz; the 2.5–21 Hz variant gives the same outcome.

**Chance level.** The paper's 0.175 matches √(3/N) for N = 100 uniform phases. The notebook applies it to trials with 68 to several hundred spikes (median 457). For N = 68 the 95% chance level is about 0.21, so trials near the threshold could be at chance. It cannot change the efficacy ordering, but no per-trial check is shown.

### C. What I could not check, and what would settle it

- **Spike detection:** example raw traces with detected spikes, ISI histograms for the high-CV cells, and the PRC fit, rates and percentages under 2–3 thresholds.
- **ChR2 fits:** the fitted A values and whether they hit the ±1e4 bound, plus a fit with τ rise constrained below τ decay, or the peak and half-decay times as model-free alternatives.
- **Equation forms:** I could not see Eq 2, 3, 8 or 9 in the version of record. I verified only that `cable_phase` matches a semi-infinite cable illuminated over a band from the soma, and that Eq 8 behaves as described. Printing the MathML-derived equations in the notebook would allow a check.
- **PSTH fit:** the θ fit with σ fixed at plausible converted values, and θ uncertainty from resampling cells.
- **Entrainment thresholds:** spike counts and amplitudes for each locked trial against a chance threshold for that trial's N.
- **Harmonic locking:** spikes per stimulus cycle for each current-injection trial.
- **Cell grouping:** whether the time-gap grouping of entrainment trials into 6 cells is right; the files carry no cell identifier.
