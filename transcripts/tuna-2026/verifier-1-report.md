**A. Outcomes**

The claims file holds 24 claims. 12 are behaviour or grooming claims, all blocked; 12 are LFP claims, all tested.

| Claim | My outcome | Reason |
|---|---|---|
| fig1d-conditioning-similar | blocked (data_missing) | I checked the archive API: 16 NWB files, the baseline and extinction sessions of the 8 recorded rats only. There is no conditioning session, no freezing scores and none of the 24 behaviour-only rats. |
| fig1d-context-exposure-reduction | blocked (data_missing) | Same reason. There is no context-exposure session. |
| context-exposure-sex-difference | blocked (data_missing) | Same reason. |
| fig1d-extinction-chr2-lower | blocked (data_missing) | There are no freezing scores and no ChR2-NoExt rats. FP64, the undecoded "freezing-related" voltage channel (cell 10), exists for 2 rats only, so no part of this claim can be tested. |
| fig1d-extinction-chr2-like-noext | blocked (data_missing) | Same reason. |
| extinction-no-sex-difference | blocked (data_missing) | Same reason. |
| fig1e-extinction-average | blocked (data_missing) | Same reason. |
| fig1d-retrieval-chr2-lower | blocked (data_missing) | There is no retrieval session. |
| fig1f-retrieval-average | blocked (data_missing) | There is no retrieval session. |
| grooming-increased-by-stimulation | blocked (data_missing) | There is no video and no grooming annotation (intervals hold only `stimulation_bouts`, cell 10). |
| grooming-not-fear-related | blocked (data_missing) | Same reason. |
| grooming-late-extinction-dissociation | blocked (data_missing) | Same reason, and there is no retrieval freezing. |
| fig2gi-baseline-power-above-null | reproduced | Reading (a), group median z: ChR2 is above 1.68 in 7/7 IL, 8/8 PL and 16/16 dHPC channels, and mCherry is at or below 1.68 in all. This holds for all 5 seeds (cell 29). Reading (b) fails only because one mCherry rat (TTFM8) has a dHPC z of about 2.2. |
| fig3gi-extinction-power-above-null | reproduced | First block, reading (a): IL 7/7, PL 8/8, dHPC 15/16 (cell 30). Under the "every block" reading dHPC fails (1/16), and the ChR2 dHPC median z is below 1.68 in blocks 2, 6 and 9. The criterion accepts one pair of readings. |
| fig2jl-baseline-power-chr2-higher | partially_reproduced | IL shows complete separation (r = 0.8165) on 6/7 channels. PL has p < 0.05 on 7/8 channels but r is in tolerance on only 2/8. dHPC has p < 0.05 on 0/16 channels, so no choice of channel gives dHPC (cells 18–19). The per-animal region averages agree: IL and PL separate, dHPC overlaps (mCherry TTFM8 at 0.00706). |
| fig2jl-baseline-power-no-difference-off | reproduced (fragile) | No region has p < 0.05 on a majority of channels. However, IL laser-off is significant on 3/7 channels (ChR2 lower), including channel 3, the code's IL row (p = 0.021). With the paper's single, unknown channel, the outcome depends on which channel (cell 21). |
| fig3jl-extinction-power-group-effect | reproduced | Only ART reading (a) holds (IL 7/7, PL 8/8, dHPC 15/16). Readings (b) and (c) fail in dHPC (cell 26). The F values (about 12–28 on df 1,136) are far from the paper's 48–208 on df 1,62. |
| psd-8hz-peak | not_reproduced | As the criterion is written: the maximum of the ChR2 group-median spectrum over 2–12 Hz is at 2.01 Hz on every channel (0/7, 0/8, 0/16; cell 23). The plot in cell 23, however, shows a clear local 8-Hz peak in ChR2 in IL, PL and dHPC (see B2). |
| fig4kl-baseline-plv-chr2-higher | reproduced | Under PLV reading (b), r is in tolerance on 94/112 IL-dHPC and 102/128 PL-dHPC pairs. Reading (a) fails (cell 33); the criterion accepts one reading. |
| fig4kl-baseline-plv-no-difference-off | reproduced (fragile) | Under reading (b), pre-stimulation p < 0.05 on 0/112 and 0/128 pairs. Laser-off IL-dHPC has p < 0.05 on 49/112 pairs, just under a majority (cell 35). |
| fig5kl-extinction-plv-group-effect | reproduced | The group effect holds on a majority of pairs under every PLV reading with ART (a) and (c), and with ART (b) under PLV reading (b) (96/112 and 109/128). ChR2 is above at laser on in 240/240 pairs (cell 38). |
| fig4ij-baseline-plv-above-null | reproduced | Under both shuffle readings, both groups are above 1.68 with ChR2 higher. Circular shift: 87/112 and 126/128 pairs. This is stable across 5 seeds (cell 41). |
| fig5ij-extinction-plv-above-null | reproduced (one shuffle reading only) | Segment permutation gives 112/112 and 128/128. Circular shift fails for IL-dHPC (48/112), with the mCherry median z near threshold at 1.77 (cell 42). See B4. |
| figs4-sustained-synchrony | partially_reproduced | PL-dHPC holds on a majority of pairs (80/128 and 88/128). IL-dHPC does not (40/112 and 25/112), and mCherry is sustained on 0 pairs (cell 44). The criterion defines no partial outcome; I read the two pair types as separable parts of the claim. |

**B. Problems**

1. [affects a conclusion] Cells 0, 16, 21, 35, 44: the majority-of-channels rule is the author's own assumption; the claims file only says to report counts. It decides the fragile outcomes above: fig2jl-off (IL laser-off 3/7 significant, including the code's channel), fig4kl-off (IL-dHPC laser-off 49/112), figs4 (IL 40/112) and fig5ij under circular shift (48/112). Neither an "any channel" reading nor a channel-averaged reading was run, except the per-animal region averages printed for fig2jl.
2. [affects a conclusion] Claims file, psd-8hz-peak: the criterion requires the global maximum over 2–12 Hz to fall at 8 Hz. The paper says "a clear 8-Hz power peak", which on a 1/f background is a local peak. The notebook's own plot (cell 23) shows that local peak in ChR2 in all regions in both sessions. This is a possible misreading of the paper by the claims file. The notebook applied the criterion correctly.
3. [may affect a conclusion] Cell 44, figs4 reading (a): the group-median time course is compared with the group median of the animals' pre-stimulation PLV, not with each animal's own pre-stimulation PLV as the criterion says. TTFM7's pre-stimulation IL-dHPC PLV (0.65) is above its laser-on PLV (0.38). The ChR2 minimum within the light (0.479) misses the group pre-stimulation value (0.482) by 0.003, so this choice can flip IL-dHPC.
4. [affects a conclusion] Cells 40–42, fig5ij: under reading (b), 200 segments of a 10-s trial are 50 ms each, shorter than one 8-Hz cycle. This null removes almost all phase structure, so mCherry z is about 11. The claim is reproduced only under this weak null. The fig4ij/fig5ij criteria, unlike the others, do not say "under one reading", and the notebook took the better of the two without stating that as an assumption.
5. [does not affect a conclusion] Cells 19, 26, 33, 38: the "code rows" variant uses FP01 as PL, but FP01 is the reference channel and FP15 is a PL channel. The variant has no meaning. It is reported only as a variant.
6. [does not affect a conclusion] Cell 28, `z_table`: the observed value comes from the 1-kHz Welch estimate, while the null mean and SD come from the 100-Hz `fast_welch_band`. On synthetic data the two estimators differ by 0.4%. The unshuffled-concatenation variant, which keeps both on one estimator, gives the same reading-(a) outcomes for fig2gi and fig3gi.
7. [does not affect a conclusion] fig3jl: reading (a) treats 142 block rows from 8 animals as independent (df 136). That reading comes from the claims file, but the claim stands on it alone, and the F values do not approach the paper's.
8. [does not affect a conclusion] `null_power`: on synthetic 1/f^1.5 noise with no 8-Hz component, the 200-segment shuffle gave z ≈ 20. The null can be biased upward by steep spectra. In the real data, mCherry z is about 0 (cell 29), so this is not visible here. It is part of the claims file's method.
9. [does not affect a conclusion] Cell 13: the shared clock (signal sample 0 at event time 0, despite negative `starting_time`) is shown for ChR2 sessions only. For mCherry it is assumed.
10. [does not affect a conclusion] Cells 45–47: a summary table and conclusions are still in the notebook. I did not use them.

Synthetic checks that passed:
- `plv_null`: both shuffles match brute force exactly.
- `plv_timecourse` matches a direct computation.
- `mann_whitney`: complete separation gives U = 16, p = 0.0209, r = 0.8165.
- `null_power` with the identity order returns the observed value with SD 0.
- The fast Welch agrees with the full one within 0.4%.
- The eegfilt-style FIR has 401 taps and gain 0.84 at 8 Hz, 0.22 at 6 Hz and 0.29 at 10 Hz, as expected for an order-399 firls design.

**C. What I could not check**

- I could not render the paper's figures (no PDF renderer). So I could not see whether Fig. 2G–I and 3G–I show the 8-Hz peak as a global maximum. Supplement Figs. S4 and S5 are not available at all.
- These outputs would have let me check more:
  - Every claim run on the per-animal channel average per region, and under an "any channel" reading.
  - For psd-8hz-peak, a local-peak measure: the 7.8–8.2 Hz power against the flanking bands.
  - For figs4, the animal-relative comparison (each animal's time course minus its own pre-stimulation PLV, then the group median).
  - For both power nulls, a calibration: z computed on laser-off or pre-stimulation segments of the same animals, to show the shuffle null gives z ≈ 0 without stimulation.
  - For the mCherry clock, a stimulation-locked laser or TTL artefact in the wideband or event channels.
