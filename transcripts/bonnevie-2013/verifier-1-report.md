## A. Outcomes

There are 41 claims in the claims file. I judge 34 as tested and 7 as blocked: 10 reproduced, 20 partially reproduced, 4 not reproduced.

| Claim | My outcome | Reason |
|---|---|---|
| cell-sample | partially_reproduced | 135 grid and 25 HD cells fit. 17 conjunctive cells (24 ± 2.4), score 0.955 (0.90 ± 0.03) and spacing 70.0 cm (64.2 ± 2.1) do not. All 4 readings give P. |
| fig1cd-ca1-silenced | blocked: data_missing | No hippocampal units. Only a per-session `hpc_silent_min` exists. |
| fig1c-ca1-recovery | blocked: data_missing | No hippocampal units. |
| suppfig4-behaviour | partially_reproduced | Speed 17.9 to 13.6 cm/s and slow time 22.1 to 32.3% fit, and baseline coverage (77.5%) just fits. Late coverage of 64.9% misses the 69.75% lower bound (see B2). |
| suppfig1-distance-no-effect | blocked: data_missing | No distances and no hippocampal rates. |
| suppfig3-muscimol-spread | blocked: data_missing | No images. |
| fig2b-grid-criterion-loss | partially_reproduced | 39.6% then 12.7% (expected 54.9 and 25.2). None of the 36 readings puts both values in tolerance. The loss itself is clear. |
| fig2c-grid-score-drop | partially_reproduced | 0.860, 0.398, 0.159. Every block has p < 0.001, but T30-T160 is outside 0.13 ± 0.02. |
| fig2c-above-chance-until-40 | not_reproduced | The first block at or below the threshold is T0-T10 (recomputed) or T50-T60 (printed), never T30-T50. Shuffled 95th and 50th percentiles are 0.416 and 0.065, against the paper's 0.184 and −0.169. |
| grid-loss-similar-across-layers | reproduced | F = 0.15, p = 0.86. All 6 readings agree. |
| grid-score-recovery | reproduced | 0.715 (first block) and 0.704 (mean of two), expected 0.71 ± 0.04. |
| fig3b-dynamic-autocorrelation | partially_reproduced | Both drops have p < 1e-25. The values miss: 0.19 to −0.17 (10 s) and 0.45 to −0.09 (60 s). |
| dynamic-autocorrelation-pass-rate | partially_reproduced | 1.5% fits. 7.5% misses 9.1 ± 0.91. |
| fig3c-crosscorrelation-coherence | partially_reproduced | 0.364 to 0.243, t(341) = 13.2. The drop holds; the values are far from 0.62 and 0.32. |
| fig3d-crosscorrelation-stability | partially_reproduced | 0.27 > 0.14 > 0.08, and 1 s is no stronger than 10 s or 60 s. All values are out. Count maps give N. |
| fig4d-cells-become-directional | partially_reproduced | 47, 53 and 62% (expected 74, 68, 82). No reading fits all three. Layer II is below half, so "most" holds only for the pooled 54%. |
| fig4b-vector-length-increase | partially_reproduced | 0.099 to 0.293, t(116) = 14.7. The late value is above 0.25 ± 0.01. |
| fig4c-directional-cells-less-affected | not_reproduced | 0.56 to 0.63, p = 0.0025, which fails the printed p < 0.001. The direction and "less affected" hold. With a 0.18 cut it is partial. |
| directional-increase-in-weakly-tuned | partially_reproduced | Bottom quartile 0.32 to 0.45, top 0.84 to 0.82. The pattern holds; three of the four means are out. |
| directional-cells-preferred-direction | partially_reproduced | Changes of 23.6, 36.4 and 32.6°. The first is outside 48.8 ± 17.6. Watson-Williams p = 0.68. |
| new-directional-preferences-less-stable | reproduced | 62.3° against 36.4°, F = 8.88, p = 0.003. 23 of 24 readings agree. |
| fig5a-grid-cell-rate-drop | reproduced | 59.1 ± 4.3%, p < 1e-14. |
| rate-and-grid-minimum-at-40-min | partially_reproduced | Rate levels off at T40, but grid score at T50, outside the T20-T50 window. |
| rate-drop-similar-across-groups | reproduced | p = 0.37, 0.33 and 0.14. Six readings (printed threshold, first-block baseline) give N. |
| fig5b-rate-predicts-grid-loss | partially_reproduced | r = 0.64, p = 1e-4 over 31 experiments. The sign and test hold; r is outside 0.49 ± 0.049. |
| fig5b-rate-predicts-directionality | reproduced | r = −0.417, p = 0.020. |
| suppfig7-grid-loss-by-rate-quartile | not_reproduced | The upper quartile (0.331) is below the recomputed 95th percentile (0.416). With the printed 0.184 it is partial. |
| hd-cell-rate-marginal-drop | reproduced | Absolute rate p = 0.035, normalized p = 0.21, n = 25. |
| fig5cd-downsampling-control | reproduced | Changes at 1.5 and 1 Hz are at most 7% in all 8 readings and all seeds. |
| fig6b-coherence-drops-above-chance | partially_reproduced | 0.480 to 0.227, chance 0.179. Both tests hold; both means are out. |
| map-correlation-with-baseline | partially_reproduced | 0.268 and 0.130 against a null near 0. Tests hold; values are too high. |
| fig6c-within-trial-stability | partially_reproduced | 0.624 fits. 0.154 misses 0.18 ± 0.01. Above chance, p < 1e-23. |
| spatial-modulation-in-lowest-grid-scores | partially_reproduced (fragile) | Coherence 0.216, p = 0.0496 against chance; stability 0.117. Two of the five seeds give N. |
| suppfig8-border-cells | reproduced (weak) | p = 0.094 with 5 cells. Mean change is −0.19 and all five fell, so power is very low. |
| fig7c-strong-theta-modulation-drops | reproduced | 88.9 to 47.0%, Z = 7.4, using the band mean and pooled spikes. Peak-power readings never reproduce it. |
| weak-theta-modulation-preserved | not_reproduced (reading-dependent) | With the measure that reproduces fig7c: 97.8 to 92.5%, one-tailed p = 0.023. Peak power gives R (see B3). |
| fig7d-eeg-theta-power-reduced | blocked: data_missing | No EEG. |
| theta-frequency-decrease | partially_reproduced | Cells only: 8.51 to 7.81 Hz, p < 1e-11, both out of tolerance. The EEG half is blocked. |
| fig7e-cells-faster-than-eeg | blocked: data_missing | No EEG. |
| cell-eeg-difference-unaltered | blocked: data_missing | No EEG. |
| fig8b-model-excitatory-drive | partially_reproduced | With head direction, as the criterion states: grid score 0.113 at I = 6 (below 0.184), vector length 0.12 to 0.69. With movement direction the grid score is 1.22 and it is reproduced (see B1). |

**Chance levels.** The recomputed grid threshold is 2.3 times the paper's, and the median has the opposite sign. The vector-length threshold is 0.242, against about 0.18 read from Fig. 4b. Coherence chance (0.179) agrees with 0.20 within the 0.02 tolerance.

**Archive check for the blocked claims.** The Dryad API lists two files in version 41436: the zip of cells and `DB_MUSC_MEC_all.pdf`.
- It lists no EEG, image or histology file.
- `hpc_silent_min` bears on fig1cd: 14 of the 16 sample sessions with a value fell silent by 20 min. It cannot give the share of cells below 1%, so the claim stays blocked.
- No blocked claim looks testable from what is listed, subject to B4.

## B. Problems

1. **[affects a conclusion]** Model notebook cells 5 and 7, `run_model`. The outcome depends entirely on the heading input, and no reading is named as the deciding one.
   - The Methods and the criterion say head direction, which gives partial.
   - The paper's Results (p. 314) say the pattern is translated "in the direction of the animal's movement", which supports the other reading.
   - The notebook must name its choice and report both.

2. **[affects a conclusion, possibly]** Cell 86, `clock_blocks`. Post-infusion clock blocks as short as 3 min count as "10-min blocks" for coverage.
   - On a synthetic path I got coverage of 62% in 3 min, 80% in 5 min and 96% in 10 min.
   - Late coverage is the only value out of tolerance in the best reading, so fragments could be the cause.
   - Unlike most other block-based claims, this one has no run on blocks cut from recording starts.

3. **[affects a conclusion]** Cells 80 and 82, `theta_shares`. The "best supported" reading (band mean, 5 ms, mean kept) is the author's own choice; the claims file names none for these.
   - It appears to have been chosen because it fits fig7c. Using one measure for both claims is reasonable.
   - The weak-theta outcome rests on it: 48 readings give R and 48 give N. No reading reproduces both theta claims, and this should be stated.

4. **[does not affect a conclusion as far as I can tell]** Cells 15 and 16, `cell_table`. The file field `A` is dropped and never described, and EEG is searched for by field name in one file only. "The files hold nothing on the hippocampus" is therefore not fully shown.

5. **[affects a conclusion]** Cells 3, 20, 26 and 64. The grid threshold does not match the paper's, and it decides suppfig7 (N or P) and shifts fig2b.
   - I do not think this is a bug. On synthetic data the Methods' largest-over-radii score gave a shuffled median of 0.08 and 95th percentile of 0.49, and Poisson spikes gave 0.06 and 0.45.
   - The notebook's fixed-radius table comes close to the paper's percentiles, which suggests the paper's score was computed differently from its text.
   - The affected outcomes should carry this caveat.

6. **[affects a conclusion]** Cell 46. fig4c is N only because p = 0.0025 misses the printed bound of 0.001. The recomputed cut (0.242) keeps 46 paired cells against the paper's 55; a 0.18 cut gives P. The N should not be described as a failure of direction.

7. **[does not affect a conclusion]** Cell 0. The SHA-256 given for the paper's PDF (`0c9bfafb…`) is Dryad's digest of `DB_MUSC_MEC_all.pdf`. The supplied paper PDF hashes to `9c761be7…`. This provenance statement is wrong and must be corrected.

8. **[does not affect a conclusion]** `judge` defaults to `tests=True`, so claims without a test (cell-sample, fig2b, dynamic pass rate, fig4d) can never come out N, whatever their direction. In fig4d, 22% under "all data" is still scored P.

9. **[does not affect a conclusion]** The 20-min baseline is used as "best supported" outside the grid scores, but the claims file names no best reading there. It is compared with 10-min blocks, which inflates baseline coherence (0.48 against 0.40) and stability (0.62 against 0.52). With the recomputed threshold and T30-T160 reading (a), outcomes do not change.

10. **[does not affect a conclusion]** Cell 26. The "printed" threshold rows still use the recomputed median (0.065) for "later above 50th", not −0.169. They stay N because the first crossing is at T50.

11. **[does not affect a conclusion]** `Path2`. LED 1 is always used without checking which LED is tracked better. A missing LED 2 sample would go silently into one direction bin. Preferred directions carry a constant 180° offset, which cancels in all the changes tested.

12. **[does not affect a conclusion]** Assumptions made from memory: kernel weights, 20-bin minimum overlap, adaptive-smoothing constant and τ = 10 ms. All are stated and reasonable, but none is varied.

13. **[does not affect a conclusion]** Model runs: I = 0 is not simulated, I = 1, 2 and 4 use two paths, and three-direction movement uses three. The "repeat seeds" only draw other neurons from the same simulations.

**Claims-file points (reported, not corrected)**
- fig7c says 5-ms bins "resolve 125 Hz"; they reach 100 Hz. The notebook handles this with 2-ms bins.
- fig8b omits the Results' "direction of the animal's movement".

**Helper checks that passed on synthetic data**
- The autocorrelogram matches brute force to 1e-15.
- Hexagonal maps score 1.2 to 1.4 and a square map −0.26.
- Watson-Williams has a false-positive rate of 4.4%.
- Theta frequency is recovered to within 0.05 Hz.
- One network step matches equations 1 and 2 to 2e-7.

I found no hard-coded results and no train/test leakage. The sample selection (173 cells, 8 rats) follows the deposit's flags and matches the paper's class total.

## C. What I could not check

- **Coverage and fragments (B2).** Needed: the distribution of block lengths, and behaviour recomputed on blocks of about 10 min.
- **Field `A` and the figure PDF (B4).** Needed: the type, shape and subfields of `A`, field names across all files, and a list of what the PDF's pages show.
- **Time zero.** The notebook assumes the files' zero is the end of the infusion. A first block at 4.0 min fits the paper's 5 to 30 min, but nothing confirms it. Needed: `time_offset` and `trial_type` per session.
- **The two LEDs.** Needed: counts of missing or identical samples for each LED.
- **Shuffle pool.** Needed: the minimum baseline spike count of the 221 pooled cells (the rule is more than 100), and how many are saline cells.
- **Clock alignment.** It is shown for 14 grid cells at baseline only. Needed: the same test per session and after infusion.
- **Real-data numbers.** As instructed, I did not download the dataset or re-run the notebook, so these rest on the printed outputs.
- **`docs/protocol.md` and `docs/archives/`.** They were not among the files supplied. I worked from your instructions and the claims file.
