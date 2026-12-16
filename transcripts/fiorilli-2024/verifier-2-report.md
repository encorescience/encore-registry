**Verifier report, round 2: Fiorilli et al. 2024 (bhae002) on EBRAINS AM91-2D v1**

The claims file has 36 claims and the attempt record gives an outcome for each:
- 5 reproduced: fig1d ×2, fig1e, hpc-subfields-pooled, v2l-object-auroc-control.
- 6 partially reproduced: fig2c, fig3d-v2l-hpc, fig3e, fig4c-s1bf-hpc, fig4e, fig9a.
- 8 not reproduced: unit-counts, fig2d, fig2e, fig3d-absent, fig4c-absent, fig8b, and both fig5f claims.
- 17 blocked: 6 as methods_underspecified, 1 as metadata_insufficient, 10 as too_large.

### 1. Outcomes

I agree with every outcome except fig3e-v2l-touch-suppresses-light:

- **unit-counts, fig1d ×2, fig1e, fig2d, fig2c, fig2e, fig3d-light-onset-v2l-hpc, fig4c ×2, fig4e, hpc-subfields-pooled, fig8b:** agree. The values match cells 14, 17, 20, 23, 26–32, 35–37, 48–52, 55–57, 60–61 and 64.
  - fig3d-absent and fig4c-absent: I agree for the data as filed. But both depend on area labels that remain unresolved. PER V>T is 3.1% in rat-14 against 30.4% in rat-26 (cell 37), and rat-26's PER label is the one the descriptor contradicts (2 tetrodes, cell 9).
- **fig3e-v2l-touch-suppresses-light (`assumed: true`): I disagree. I would rate it not_reproduced.** The assumption is stated, but I don't think it is reasonable.
  - The record attributes the start-of-sampling window to "the Methods and Results … Results, Tactile and visual stimulation, paragraph 3". That sentence is in the Methods (Light and touch onset modulation indices).
  - Results paragraph 3 says "Neural responses to the illumination of the object were initially quantified within the first 0.2 s after light onset". That agrees with the Fig. 3 legend.
  - The Methods sentence itself says the window is meant to include "the light and tactile onsets". In 510 of 780 VT trials the light comes after `sample_start`, by up to 0.73 s (95th percentile 0.40 s; cells 3 and 10). So the adopted window often starts before the light, which by itself lowers VT against V.
  - The apparent suppression disappears with the light-onset alignment: 6.1% and 8.1%, p×4 0.78 and 0.42 (cell 45).
- **fig5f-v2l-visual-object-cells and fig5f-no-object-cells-other-areas (`assumed: true`):** agree, conditionally. The assumption is stated and defensible, but the adopted test is neither of the claims file's two readings.
  - Its 3.3% chance level (cell 71) comes partly from discreteness. With 500 permutations the smallest p is 1/501 = 0.002, above BH's first threshold over 50 bins (0.001), so a cell needs at least 2 bins at that floor. The test is conservative.
  - V2L is 8.5% in both visual and tactile trials, so the visual-only pattern fails under either p0. For the other areas, HPC tactile (15.3%) is significant whatever HPC's own shuffled rate.
- **v2l-object-auroc-control (`assumed: true`):** agree under the criterion, but it is weak evidence.
  - The 22 cells were selected for an object effect, from a V2L population that is not above chance, so a larger object AUROC almost follows from the selection.
  - Reading (a)'s T(2198) treats 1100 correlated bins as independent. Reading (b), p = 0.0089, carries the outcome.
- **fig9a-licking-defines-iop (`assumed: true`):** agree that it is partially reproduced (cell 86). The assumption (the claims file's own choice of tests) is stated in the notes, not as a labelled "Assumption:" deviation.
- **The six NPR-aligned GLM claims, blocked:** agree. As cell 100 itself says, the empirical reading is ruled out by cost (about 26,000 permutations), not by the Methods.
- **v2l-object-a-preference, blocked:** agree.
- **The ten decoding claims, too_large:** agree, but the cost figures given are stale (section 2).

**Where the claims file misreads the paper:** the fig3d and fig3e criteria equate "200 ms after the start of sampling" with "light onset". They omit that the Results and the Fig. 3 legend put the window after the light onset, with VT trials aligned to it.

### 2. Sentences the outputs do not support

- **Cell 103, and the record's notes for fig6a and fig7b** ("about 0.17 s", "68 h in the executed run", "120 h in the executed run", "about 7.5 h", "0.9 h for V2L", "already runs for about 41/40 minutes"). Cell 102 prints 0.107 s per fit, 43 h, 75 h, 4.7 h, 0.6 h, and 28.9 min used. The same stale numbers appear in the round-1 responses for the decoding claims.
- **README:** "It takes about 41 minutes: about 3 to stream … (5.5 GB), 2 for the Poisson GLM fits, and 29 for the permutation tests". The outputs show 253 s to load (cell 1), 133 s for the GLM fits (cell 81), 329 + 343 + 438 s = 18.5 min for the permutation tests (cells 71, 72, 82), and 28.9 min in total by cell 102. The 5.5 GB is never printed; cell 1 prints 33.25 GB for all files.
- **Record, deviations for fig2d/2c/2e/3d:** "(251 of 3248 trials, all with noise epochs in rat-14 and rat-16)". Cell 3 shows 17 flagged trials in rat-26 and rat-27, all by the 5 s rule.
- **Cell 18:** "catch … corrected p > 1". Cell 17 prints p×4 = 1, capped.
- **Cell 87:** the pooled IOP of 1.92 s came "from one session whose licks at the chosen port are missing in more than 5% of trials". No output shows per-session missing licks.
- **Record, fig10g notes:** "No combination gives a significant error-up majority near 18 to 5". Cell 97 shows 14 against 5 (p = 0.0095) and 14 against 6 (p = 0.025) under spikes per 100 ms. Both are outside the claim's tolerance, but the sentence hides a significant error-up majority.
- **Record, fig10d/f/g/h:** these use IOP 1.92 s and 0.519 s from the unbounded licks (cells 84 and 93). The notebook itself replaces those with the bounded 0.906 s (cell 86). This does not change a blocked outcome.
- **Record, fig3d and fig3e deviations, and cell 36:** the source is mis-cited (see fig3e above).

Every other sentence I checked in the Result cells, the Summary (cell 104), the README and the record's notes matches the outputs.

The record states my round-1 reasons faithfully, in my words. It appends my problem numbers where they apply.

### 3. Round-1 points

**Resolved:**
- Problem 1: the GLM permutation test is now run (cells 71, 72, 82).
- Problem 2: the light-onset variant is run (cells 37 and 45; finding 9).
- Problem 4: the noise-trial variants are run (cells 3, 32, 37).
- Problem 5: licks are bounded to the trial and a per-session IOP test is added (cell 86).
- Problem 9: the other readings are added (cell 61).
- Problem 8: kept, and stated.

**Remaining, bearing on a conclusion:**
- **Problem 2 → fig3e:** the light-onset variant is run, but the outcome adopts the reading I argue against above.
- **Problem 3:** the area labels are documented (cells 3, 6, 9) but not resolved. The PER-positive results in fig3d-absent, fig4c-absent and fig2d rest on labels the descriptor contradicts for rat-26 and rat-14.
- **Problem 6:** the clock shared by the video frames and the spikes is not established. Cell 57 shows no S1BF touch response, and the significant S1BF units split 16 up, 16 down, yet fig4e counts S1BF as significant.
- **Problem 7:** the estimate is added, but its text is stale. At the re-executed rate, a reduced V2L-only run is about 0.6 h.
- **fig5f's adopted test:** its power is limited by the permutation floor (section 1).

### 4. Critical findings

No finding in the attempt record is rated `critical`. The ratings given look right to me:
- Finding 8 (tetrodes per area against the descriptor) is right at major. The mismatch shows when the files are compared with the descriptor, and which side is wrong is unknown. It would become critical only if the files' area labels were shown to be wrong.
- Finding 9 (`sample_start`) is right at major. `visual_start` is in the files, so the problem can be seen from them.
