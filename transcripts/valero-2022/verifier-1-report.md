**A. Outcomes**

The claims file lists 22 claims. The notebook tests 20 and treats 2 as blocked.

| Claim | Outcome | Reason |
|---|---|---|
| cohort-counts | partially_reproduced | Under reading (a), with all 27 sessions, there are 4 mice and a mean of 44.4 per session, both within tolerance, but the total of 1198 is outside 822 ± 82 (cell 6). Reading (c), fCamk1 plus fCamk3, gives 822 cells and 43.26 ± 8.38 per session, but only 2 mice. |
| fig1c-pulse-protocol | reproduced | Median duration is 19.90 ms, the median gap is 33.3 ms, and per-uLED median intervals have a median of 0.40 s (cell 8). After dropping pulses under 15 ms, 3 of 219 uLEDs fall outside 0.27 to 0.66 s. All 3 are code 8 in fCamk1, about 1000 pulses each at intervals of about 4.5 s, consistent with the lab's non-stimulated shank 3 (see C). |
| fig1e-responsive-fraction | reproduced | Reading (b) gives 75.1% (807/1074), within 74.3 ± 7.4. Reading (a) gives 66.3%, outside (cell 10). |
| fig1i-swr-decrease | reproduced | In 573 high-responsive cells the response drops inside ripples: reading (a) median difference −1.13 Hz, p = 1e-43; reading (b) p = 2e-90 (cell 33). It holds in each of the 3 mice. |
| figs10-swr-gain-vs-baseline-rate | partially_reproduced | Reading (a) gives ρ = −0.497 (p = 3e-67), negative but outside −0.19 ± 0.068. Reading (b) gives ρ = −0.052, p = 0.089 (cell 35). See problem 5. |
| fig2b-theta-trough-gain | not_reproduced | Trough gain minus peak gain has a median of 0.001 Hz, p = 0.24. The 8-bin profile is flat (cell 43). |
| figs11-place-cell-fraction | not_reproduced | Place-cell fractions are 49.0% of responsive and 37.8% of non-responsive cells; the χ² test gives p = 0.0006, so it finds a difference (cell 15). The cohort alone gives p = 0.54. |
| fig2e-infield-gain | reproduced | Over 452 fields, in-field minus out-of-field gain has a median of +1.92 Hz, p = 7e-46. It holds in every mouse and variant (cell 17). |
| figs12-gain-rate-correlations | not_reproduced | Every reading gives ρ_out between −0.33 and −0.05 and ρ_home between −0.10 and −0.01, all outside tolerance and of the wrong sign (cell 19). |
| fig3a-place-cells-more-excitable | reproduced | Place-cell median response is 1.50 Hz against 1.20 Hz for non-place cells; Kruskal-Wallis p = 4e-5 (cell 21). The result rests on fCamk5 (problem 6). |
| fig3c-unmasked-fields | not_reproduced | Under the header rule, 2.4% of non-place cells (reading a) and 2.1% of directions (reading b) have a light field, against 69.3 ± 6.9 (cell 23). The verdict depends on how coherence is computed (problem 1). |
| fig3e-ghost-fields | partially_reproduced | Place group: r = 0.77, p = 1e-77. For non-place cells as the criterion specifies ("unmasked_np", n = 9): r = 0.63, p = 0.07. The notebook's "unmasked" group passes (n = 16, p = 0.001) only because it adds directions of place cells (problem 3). |
| fig3f-light-stability | not_reproduced | For place fields, light maps are less stable than control (median difference −0.12, p = 1e-28). For unmasked fields, p = 1.0 (cell 29). |
| fig3g-spatial-information | reproduced | Control and light information are correlated in both groups (ρ = 0.86 and 0.66; p ≤ 0.006). The increase is larger for unmasked fields: Kruskal-Wallis p = 4e-4, or 2e-4 for unmasked_np (cell 31). The unmasked group has only 9 to 16 directions. |
| fig4c-swr-cofiring-place-pairs | partially_reproduced | Part 1 holds: place-cell pairs ρ = 0.076, p = 1e-7. Part 2 fails: place/non-place pairs ρ = 0.027, p = 0.005 (cell 39). Under the buzcode field rule part 2 holds (p = 0.14). |
| fig4d-light-unmasked-cofiring | reproduced | ρ = 0.035, p = 0.035, which meets the criterion. The control maps of the same pairs correlate more strongly (ρ = 0.059, p = 4e-4) (cell 41; problem 7). |
| figs9-excitatory-vs-inhibitory-swr | reproduced | With 50 ms bins, fold change is 2.06 for pyramidal cells and 1.98 for interneurons; Kruskal-Wallis p = 0.028 (cell 37). The result is fragile: with 100 ms bins the order reverses. |
| fig3h-position-decoding | not_reproduced | Light raises the error (ANOVA p = 3e-22 in the wrong direction). Non-place light minus place control is +255 cm², i.e. worse. The group order is wrong (cells 45 and 46), and this holds for all 5 seeds. |
| fig4ef-assemblies | not_reproduced | Mixed assemblies also exceed chance (p = 6e-19). The interaction p is 0.91, and p_type ranges from 0.02 to 0.63 across ICA seeds (cells 48 and 49). |
| fig4gh-replay | partially_reproduced | Part 1 holds: under T1, 11.5% of events are significant against 5% chance, binomial p = 2e-25. Part 2 fails: Friedman p = 0.41, Tukey T2 vs T1 p = 0.81. The smoothed-coherence variant gives p = 0.93 (cell 51). |
| fig1j-light-intensity | blocked (data_missing) | Confirmed. The pulse table has no intensity column, and the description gives one amplitude per session. The supplement says intensity was kept constant per animal, so no part of the within-neuron comparison across three intensities can be tested. |
| fig1km-intracellular | blocked (data_missing) | Confirmed from the archive API: all 94 assets are extracellular ecephys/behavior NWB files and video, with no icephys. |

**B. Problems**

1. **[affects a conclusion]** Spatial coherence is computed on the unsmoothed map (`valero.coherence`, `find_fields`; cells 13 and 23). Light maps have about a tenth of the control occupancy (cell 23: 259 s inside any pulse against 895 s control, and fewer still for a cell's effective sites). On synthetic data, a clean 10 Hz field with 0.2 s per bin passes coherence > 0.7 only 27% of the time; at 0.5 s per bin it passes 75% of the time. Two outputs suggest the rule is distorted:
   - Light-map coherence medians are 0.15 to 0.46.
   - The place-cell fraction is 45%, while the paper has 73% (fig. S11A: 601 place cells).

   The paper leaves "coherence" undefined. The notebook ran coherence on the smoothed map only for light fields, and never for control maps, so there is no consistent alternative reading for figs11, fig3c, fig3e/f/g, fig4c/d, fig4ef or fig4gh. Fig4c flips with the field rule, and fig3c reaches 67.7% (per cell) under the smoothed variant.
2. **[affects a conclusion; claims-file misreading]** The claims header builds light maps with 2.2 cm bins. The supplement's Optogenetic light stimulation analysis says that for the place-field analysis "pulses were grouped in 5 cm bins". This compounds problem 1 for fig3c and the claims that depend on it.
3. **[affects a conclusion]** `field_groups` (cell 25): the main "unmasked" group pools directions of place cells that have no control field. The fig3e criterion says "unmasked light fields of ... non-place cells". Under that reading the second group fails (p = 0.07).
4. **[affects a conclusion; claims-file issue]** "Sessions with pulse times and laps" now includes the 5 fCamk5 sessions. The dandiset description says these are not in the paper's counts, and their responsive and place fractions are far lower (41% responsive; 34% place). On the cohort alone, figs11 shows no difference (p = 0.54) and fig3a is not significant (p = 0.07). So the session set decides both verdicts.
5. **[affects a conclusion]** figs10 reading (a) (`rho_table`): r_out is close to the baseline rate, so log2(r_in/r_out) against the baseline is mathematically coupled and biased negative. The partial verdict rests on this reading. Reading (b), which has no such coupling, gives p = 0.089. Fig. S10B correlates with waking or NREM rates; the waking variant gives (b) ρ = 0.013.
6. **[does not affect a conclusion]** fig3a, cell 21: per mouse, p is 0.41 for fCamk1, 0.08 for fCamk3 and 8e-5 for fCamk5. The pooled test does not account for mouse.
7. **[does not affect a conclusion; claims-file weakness]** The fig4d criterion does not require light overlap to exceed control overlap. In the data, control overlap is the stronger of the two, which contradicts the claim's "appears with light".
8. **[may affect fig3h; untested]** `maxcorr_mse`: a single-neuron MaxCorr decoder with random tie-breaking is at chance even for a noiseless place field. My synthetic test gives 2034 cm² against a chance level of 2017. Group differences therefore mostly reflect how many bins are at zero and noise in per-lap light rates. Random tie-breaking is the author's own choice and no other tie rule was run.
9. **[does not affect a conclusion]** fig4ef (cell 47): the supplement's 10 ms Gaussian smoothing is omitted, a departure from the cited passage. Part 1 fails robustly across seeds anyway.
10. **[does not affect a conclusion]** `response_test` skips a uLED when `n_code[k] <= min_pulses`, which excludes uLEDs with exactly 1000 pulses; the header says "at least 1000".
11. **[does not affect a conclusion]** In cell 11 all five seeds give exactly 66.29%, which implies the bootstrap criterion never binds. This was not examined.
12. **[does not affect a conclusion]** figs11 uses responsiveness reading (a) only. Fig1e passes only under reading (b), and (b) was not run for figs11.
13. **[does not affect a conclusion]** figs12: the S12C legend uses the waking rate and "all place cells"; neither variant was run. All readings run give the wrong sign.
14. **[does not affect a conclusion]** fig2b: the assumption that rel_y grows toward the brain surface is stated in a comment but not shown. The deposited `theta_phase` column of the pulse table is not used as a cross-check. The spike-phase histogram (53% of spikes in the trough half) is consistent with the channel choice.

**C. What I could not check, and the output that would settle it**

- **getuLEDResponse.m:** I could not check whether `response_test` matches the code, which is not available here. A per-unit comparison with the deposited `light_driven` flag, split by which of the three tests fails, would show where they disagree (overall agreement is 0.888; in sess16 the flag marks 11 cells against 43 by the test).
- **Field rule:** the place-cell fraction and fig3c under coherence on the smoothed map applied to both control and light maps, and with light maps at 5 cm bins.
- **fig1c exceptions:** the shank of the 3 code-8 uLEDs that fall outside the interval range.
- **Electrode orientation:** the sign of rel_y against ripple-band and sharp-wave polarity per shank, and the agreement between the computed theta phase and the deposited `theta_phase` per pulse.
- **Pulse order:** whether pulse and ripple tables are sorted by start time. `searchsorted`, `control_onsets` and `overlaps` assume they are, and no output asserts it.
- **fig3h:** the decoder's MSE under a lap-shuffle null, and under the alternative tie rule.
- **figs10:** a partial correlation, or a rate change computed against a baseline measured in a separate epoch, to remove the coupling in reading (a).
