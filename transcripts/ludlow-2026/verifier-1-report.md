**Verifier report, round 1: Ludlow et al. 2026 (eLife 112125), DANDI:001851 version 0.260521.0237**

The claims file has 20 claims. The notebook tests 18 of them and treats 2 (Figure 5) as blocked.

### A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| fig1ij-stroke-amplitude-asymmetry | partially_reproduced | The upper-wing decrease holds: mean −35.3°, Wilcoxon p = 3.1e-05, CI −40.6 to −30.7 (cell 18). The lower-wing increase is not significant under any reading: p = 0.25 / 0.23, and both CIs include 0. |
| fig1lm-wing-pitch-changes | reproduced | Upper-wing peak pitch falls by a mean of −9.0°, Wilcoxon p = 0.044, CI −16.7 to −2.2, in 10 of 16 movies. Lower-wing pitch amplitude change has mean −15.6° (cell 20). The p-value is close to 0.05. |
| fig1n-upper-stroke-unchanged-by-inhibition | partially_reproduced | No group differs under O3(a): every p_bonf ≥ 0.23. The O3(b) omnibus is not significant: p ≥ 0.51 (cell 22). There are no b1/b2 data, which caps the claim at partial. The i1 group is identical to part of i2 (cell 5). |
| fig1o-lower-stroke-unchanged-by-inhibition | partially_reproduced | Nothing is significant under any variant: p_bonf ≥ 0.275, omnibus ×4 ≥ 0.558 (cell 22). Capped by the missing b1/b2. |
| fig1pq-wing-pitch-unchanged-by-inhibition | partially_reproduced | Neither panel 1P nor 1Q shows a difference: p_bonf ≥ 0.399 (cell 22). Capped by the missing b1/b2. |
| figs1-2-controller-gains-unchanged | partially_reproduced | No significant difference in K_i, K_p or dT under either O3 reading or either model form (cell 25). Capped by the missing b1/b2. |
| fig2abc-i1-activation | reproduced | Against control, stroke amplitude, peak wing pitch and body pitch all fall significantly (p_bonf ≤ 0.0041) under every control reading (cell 29). Mean wing-pitch amplitude change is −9.1°. Mean roll and yaw changes (3.3, 0.3) are smaller than the mean pitch change (−7.7). n = 58 against the paper's 119. |
| fig2def-i2-activation | partially_reproduced | Stroke amplitude falls significantly, peak wing pitch falls significantly (p_bonf 0.030 / 0.0015, reading B), and mean wing-pitch amplitude change is negative (−1.2°). Body pitch does not fall significantly under any reading: p_bonf ≥ 0.32 (cell 31). |
| fig2ghi-b3-inhibition | reproduced | Stroke amplitude rises against both controls (p_bonf < 1e-4). Median peak-pitch change \|0.47\| is smaller than i1's \|5.86\|. Body pitch rises significantly only at the endpoint reading: p_bonf 0.028 against the GtACR1 control, 1e-4 against CsChrimson. The stim-period reading gives p_bonf 1.0 (cell 33). |
| fig2s1-no-effect-other-manipulations | not_reproduced | i2 inhibition increases stroke amplitude against the GtACR1 control under every reading: O3(a) p_bonf 0.014 to 0.046, and the O3(b) omnibus ×2 panels gives 0.037 (cell 35). The ×2 matches the supplement's two statistics panels, J and K. There are no b3 activation files. |
| fig2jk-two-functional-groups | partially_reproduced | i1 is reproduced, i2 is partial and b3 is reproduced; the omnibus p is 4e-42 (cell 37). There are no b1/b2 data, which caps it at partial. |
| fig3de-stroke-amplitude-little-roll-torque | reproduced | With averaged wingbeats (O5(b)), every O6 reading and both wing areas give y-contrast < x-contrast: for example 3.08 vs 12.79 and 5.56 vs 10.39 (×1e-10 N m). Over individual movies (O5(a)), 0.56 to 0.69 of movies meet it (cells 39–40). |
| fig3f-upper-wing-pitch-drives-roll-torque | reproduced | Upper-wing pitch y-contrast is 7.96, in the corrective direction and larger than every other variable (the next is 5.56). This holds for O5(b) under all readings with the ellipse area. With the code's area it fails at reading c; over movies (O5(a)), 0.56 meet it at readings a and b (cell 40). |
| fig3hj-stroke-amplitude-drives-z-torque | not_reproduced | Upper-wing pitch z y-contrast is 6.76, not "little" by either rule (i) or (ii). It fails under every O5 × O6 × area combination; at most 0.50 of movies meet it, which is not a majority (cell 40). |
| fig3s2-other-variables-small-torque | reproduced | Holds only for O5(b) with rule (i) and the ellipse area (all contrasts below 5e-10 N m; the lower-wing pitch z contrast is 4.36), or the code's area at c/ii. Over movies (O5(a)), at most 0.31 meet it (cell 40). This result is fragile. |
| fig4cf-i1-unilateral-torques | not_reproduced | The stroke-amplitude roll y-contrast is larger than the wing-pitch one at every reading: 9.56 vs 7.74, 11.49 vs 10.79, 7.17 vs 4.86. It is false under all O5(b) readings and both areas; at most 0.15 of movies meet it (cell 44). |
| fig4gj-i2-unilateral-torques | reproduced | O5(b) with the ellipse area meets every condition under all O6 readings: stroke roll 9.60 > pitch 5.48, stroke z −13.0 corrective, pitch z −0.45 little (cells 43–44). Over movies (O5(a)), the fraction is below 0.5. |
| fig4kp-stroke-increase-torques | partially_reproduced | Capped because b1/b2 are missing. With O5(b), O6(c), rule (i) and the ellipse area, the roll ratio is 4.30, inside 1.8–4.4, and the b3 pattern holds (cells 44–45). All other O5(b) ratios (5.5–8.4) are outside the range. |
| fig5c-two-input-clusters | blocked (data_missing) | Checked against the archive API: the dandiset holds 866 NWB and 797 MP4 behavioural files, and no connectome data. BANC is outside the archive and has no version named. |
| fig5d-midline-pathways-cluster | blocked (data_missing) | Same as fig5c. |

### B. Problems

1. **[affects a conclusion] fig3s2, cells 39–40.** The reproduced outcome rests on one combination: averaged wingbeats (O5(b)), the absolute 5e-10 N m threshold (rule i) and the ellipse area. That model gives only 0.50 of body weight (cell 39), so absolute torques are small and rule (i) is easy to meet. Judged movie by movie (O5(a)), no reading reaches a majority.
2. **[affects a conclusion] fig4kp, cell 45.**
   - The in-range ratio depends on one reading (roll torque, O6(c)), and 4.30 is close to the 4.4 limit.
   - Under O5(a) the ratio is a ratio of per-movie medians, not the per-movie majority the claims file specifies for O5(a).
   - Only 2 of the 6 pairs exist.
3. **[affects a conclusion] fig2ghi, cell 33.** Body pitch rises significantly only at the onset-to-40 ms endpoint reading. The Methods' stim-minus-pre-stim reading gives p_bonf 1.0. The GtACR1 control also pitches up (+2.3°).
4. **[affects a conclusion, possibly] cells 8, 16 and 26; `roll_correction`, `free_flight_changes`.** The files cover −10 to 40 ms only, which has three effects:
   - Pre-stim has 1–2 wingbeats, not 4.
   - The corrective window is 22–40 ms, not 22–50 ms.
   - The Methods' selection criterion 1 (in view from −20 to 50 ms) cannot be applied.

   The fig1ij failure on the lower wing may come from the shortened corrective window rather than from the data. The notebook states these limits.
5. **[does not affect a conclusion] cells 5 and 22; figs1-2.** All 21 i1 GtACR1 perturbation movies are identical copies of i2 movies, so i1 inhibition cannot be separated from i2. The notebook ran three filing variants; outcomes are already capped by the missing b1/b2.
6. **[does not affect a conclusion] `compare` (cell 27).** Figure 2 tests use Bonferroni k = 3, the groups present in the dataset. Panels 2J/K have 5 comparisons, and panels A/D/G have 1. With k = 5, the i2 peak-pitch test at O4(a) becomes 0.051, but O4(b) stays significant (0.0025). b3 endpoint body pitch becomes 0.047. No outcome changes.
7. **[does not affect a conclusion] `upper_wing`, cell 11.** The roll sign was inferred from the quasi-steady model and is opposite to the code's convention. It has independent support:
   - With the negated roll, the controller fits give positive K_i and K_p (cell 25), as the Methods require.
   - My synthetic test of `controller_fit` (K_i 0.7, K_p 0.006, dT 5 ms) returned positive gains: K_i 0.74–0.84, K_p 0.0056.
8. **[does not affect a conclusion] `controller_fit`.** In the same synthetic test, dT came back at 3.6–4.0 ms against a true 5 ms. The bias is shared by all groups, so the group comparisons are unaffected.
9. **[does not affect a conclusion] `flips`, `wing_torque`.** The notebook assumes \|stroke\| is measured from the front, so the rearmost position is the maximum. Under that assumption the wing-pitch maximum (about 130°) falls on the front-to-back sweep. The paper ties the peak-pitch decrease to the back-to-front sweep.
   - My synthetic test shows that the mapping gives upward lift and zero roll and z torque for symmetric wings.
   - A front–back mirror would leave roll torque unchanged and flip only the z sign, which the corrective-sign rule cancels.
10. **[does not affect a conclusion] `PERTURBATION_EXTRA`.** One recording (Expr_213) was classed as a perturbation movie so that the counts match the paper's. This is tuned to the target, but it is one movie.
11. **[does not affect a conclusion] `free_flight_changes`.**
    - The body-angle endpoint `x[-1]` falls before 40 ms in the 73 files that end early.
    - Stim wingbeats are counted after excluding the onset wingbeat. The other reading shifts them by one, and the paper says results are not sensitive to the choice.
    - Roll is not unwrapped (range −372 to 138°).
12. **[does not affect a conclusion] Control reading B for the CsChrimson control.** Dropping the 47 recordings that are filed as both control and i2 activation is supported by reading C: experiments Expr_46 and Expr_83 hold exactly 195 files, the paper's control count.

No misreadings of the paper by the claims file were found.

### C. What I could not check, and the output that would have allowed it

- **Area model and the absolute threshold:** whether the quasi-steady model's scale is right. Neither wing area gives about 1× body weight (0.50 and 1.89). A print of the signed mean force vector per wing, and a comparison with Table 2 (not in the extracted text), would settle it.
- **Stroke and wing-pitch conventions:** these depend on the MATLAB code (`quasiSteadyForceAll.m` mirroring), which is not available to me. A cell printing \|stroke\| at the 90° wing-pitch crossings, split by whether \|stroke\| is at a maximum or minimum, together with the files' NWB descriptions of the angles, would have fixed the direction.
- **Whether the MP4s cover a longer window than the kinematics** (−20 to 50 ms). A print of frame counts or durations from the video asset metadata would show this.
- **fig4 by movie:** per-movie contrast tables and the per-movie ratio distribution for fig4kp under O5(a), and the fraction of movies with each ratio in range.
- **Lower-wing result in fig1ij:** the lower-wing change at each wingbeat from 22 to 40 ms, to see whether the shortened window drives the non-significant result.
- **Roll-sign check:** the per-movie fraction of positive K_i and K_p, to confirm the sign convention movie by movie.
