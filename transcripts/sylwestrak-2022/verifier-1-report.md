**A. Outcomes**

The claims file has 36 claims. The two notebooks test 22 of them and treat 14 as blocked. I did not have the attempt record, so these counts come from the claims file and the notebooks' claim tables.

| Claim | Outcome | Reason |
|---|---|---|
| ccf-region-link | reproduced | Cell 18: all 10548 unit ids are in the tree, and the tree acronym equals the electrode location for 100% of units. |
| fig5jk-ephys-yield | reproduced | Cell 20: 18 sessions, 7 mice, 6099 units passing Q under reading (a), 29 tagged in MH and 25 in LH. Re-computed SALT gives the same tags. |
| figs5b-septum-yield | reproduced | Cell 22: 10 sessions, 10 mice, 2181 units under reading (a). |
| fig5n-tac1-mhb-ramping | reproduced | Cell 26: slope +0.0035, p_code 4.5e-16 (paper 4.6e-16); 11 tagged units ramp up. The spikes/s, all-trials variant is flat (p 0.80), so the result depends on the z-score, last-71-trials reading the claims file specifies. |
| fig5n-tac1-lhb-no-ramping | reproduced | Cell 28: p_code 0.102 (paper 0.10). All variants have p ≥ 0.05. |
| fig5o-tac1-mhb-ramp-up-dominates | reproduced | Cell 30: all seven populations have both up and down units. Tagged MHb has 11 up against 2 down, so both readings hold. |
| fig7g-perturbation-recovery | reproduced | Cell 40: 23 of 25 tagged units rise in 0 to 0.5 s; untagged units have 58 increases and 131 decreases. Recovery ≥ 1 s holds in 0.96 of modulated untagged units by the code convention and 0.45 by the start-of-window convention, so the 25% reading passes either way. |
| fig7h-rewarded-trials-integrate | not_reproduced | Cell 34: reading (b) gives exactly 1078 units, but the bootstrap mean is about −0.003 and the fraction ≤ 0 is 0.55 to 0.61 over 5 seeds. MH units and spikes/s also fail. Only the MHb-targeted cohort, which is not the claim's selection, integrates. |
| fig7h-no-integration-unrewarded-perturbation | not_reproduced | Cell 36: on unrewarded trials (1078 units, z-score) the fraction ≤ 0 is 0.02 to 0.03 in all 5 seeds, a significant positive integration. Perturbation trials do show no change. |
| fig7i-baseline-ramps-despite-perturbation | reproduced | Cell 38: late minus early pre-cue baseline is 0.195 to 0.216, above the margin of 0.13 to 0.15, in every seed. Post > pre fractions lie between 0.45 and 0.69. MH units give the same result. |
| fig2f-th-cue | reproduced | Cell 10: epoch effect p 0.022, and post-cue exceeds pre-cue for every outcome. |
| fig2f-chat-precue | not_reproduced | Cell 12: ChAT pre-cue correct vs incorrect p is 0.059 uncorrected and 0.22 with Holm-Sidak. Uncorrected, TH (0.033) and Tac1 (0.039) correct vs omitted are also below 0.05. |
| fig2g-post-poke-outcome | partially_reproduced | Cell 14: the pre-poke part (only Tac1) and the TH and Tac1 interactions hold. The ChAT interaction (p 0.16) and the LHb post-poke comparison (0.072) fail, so the criterion's all-parts rule is not met. See problem 2. |
| fig2h-reward-modulation | reproduced | Cell 16: TH p 0.001, Tac1 0.008, ChAT 0.007; Calb1 0.55 and LHb 0.16. The signs match the text: TH peaks at −0.37 s, Tac1 rises, ChAT falls. |
| fig2jk-approach-consumption | reproduced | Cell 18: TH approach +0.72 (FDR 0.045) and Tac1 consumption +1.78 (FDR 0.013). The other legend entries also agree. |
| figs2gh-tac1-head-entry-kinetics | partially_reproduced | Cell 20: no value is within tolerance under either reading (closest: 0.247 against 0.22 ± 0.022). Under reading (b), unrewarded entries are faster than rewarded for both onset and offset. |
| fig3b-cue-shortens-latency | reproduced | Cell 24: light effect p 0.0013 with 25 animals, and latency is shorter with the light on. |
| fig3c-th-cue-not-reward | reproduced (under one FDR reading) | Cell 26 uses BH, and the L+NoR vs NoL+NoR pair misses (q 0.063), so the notebook's two readings fail. The paper does not name the FDR method. Using the two-stage Benjamini-Krieger-Yekutieli method, which is Prism's default, on the cell's printed raw p-values, all four light-on vs light-off pairs have q ≤ 0.033 and rewarded vs withheld stays n.s. (q 0.18 and 0.26). See problem 3. |
| fig3d-tac1-withheld | partially_reproduced | Cell 28: Tac1 L+NoR is positive and the largest of the four types in 7 of 7 mice. The ChAT trial-type ANOVA has p 0.0449, which fails the absence part, but that ANOVA has no sphericity correction (problem 1). |
| fig3jk-tac1-lhb-withheld | reproduced | Cell 30: 7 of 7 animals meet the withheld conditions. The rewarded change is not above zero: two-sided p 0.10, one-sided 0.052. |
| fig4bc-tac1-ramping-photometry | not_reproduced | Cell 32: Tac1 late > early has p 0.026 uncorrected but 0.065 or 0.078 after FDR. A two-stage FDR does not rescue it (my check). The absence parts hold. |
| figs4-tac1-trial-history | reproduced | Cell 34: for both current outcomes, previous-rewarded exceeds previous-withheld (p 0.0006 to 0.018) under both previous-trial readings and both tests. The notebook uses 1780 trials against the legend's 2860. |
| fig1-starmap-clusters | blocked (data_missing) | Not in DANDI:000302. The claim is `data: elsewhere` at NeMO, and the notebook never attempted NeMO; I did not check NeMO. |
| fig1i-ish-overlap, figs2j-chat-epm, fig3h-serotype-tropism, figs3-th-learned-cue, figs3b-tac1-reward-size, fig4j-tac1-inhibition-behavior, fig5-imaging-task-modulated, fig5eg-imaging-population-ramp, fig5fh-imaging-responsive-fraction, fig6c-line-vs-point-attractor, figs6e-reward-input-shifts, fig7j-in-silico-reward-probability, fig7k-photometry-reward-probability | blocked (data_missing) | The DANDI REST API returned 503. The version's S3 manifest lists 32 assets, all ecephys NWB files whose only variables are Units, BehavioralEvents, ElectrodeGroup, OptogeneticSeries and ProcessingModule. There is no photometry, imaging, histology, ISH or model output, so no part of these claims can be tested from the archive. |

**B. Problems**

1. [affects a conclusion] `rm_anova` and `type_stats` (cells 8 and 22) use statsmodels AnovaRM, which has no sphericity correction. The legends say "with repeated measures correction". This changes nothing for tests with 1 degree of freedom, but fig3d's ChAT test has 3 levels and p 0.0449. Its F of 3.64 on (3, 12) degrees of freedom gives p > 0.05 for any Greenhouse-Geisser epsilon below about 0.9, which could flip fig3d to reproduced.
2. [affects a conclusion] Cell 14 drops omitted trials from the poke analysis because their poke traces are empty. Table S1 still reports correct vs omitted at pre-poke and post-poke (TH < 0.001, LHb < 0.01), so the authors must have had some poke-aligned omitted data. The criterion's LHb post-poke part, and the 3-outcome interaction, were never run as Table S1 defines them. The premature-trials variant is not a substitute: it changes the interaction p values a lot (LHb 0.13 to 0.03).
3. [affects a conclusion] Cells 22 and 26 use BH for the FDR the paper leaves unnamed. The notebook itself says the statistics were exported for Prism. The two-stage method that is Prism's default changes the fig3c outcome, and it was not run.
4. [does not affect a conclusion] Cell 40: under the code convention, a unit significant only in window 0 gets a recovery time of 1.0 s by construction. That is why 96% of modulated units pass "≥ 1 s"; the 0.45 from the start-of-window convention is the informative figure. Both pass the 25% reading.
5. [does not affect a conclusion] Cell 20, reading (a): the exponential fits are degenerate (tau 4714 s and 8377 s). The unrewarded rise has about 8 samples, and the rewarded decay never reaches its end within the trace. The notebook reports these numbers without flagging that the reading was not really evaluated.
6. [does not affect a conclusion] Cell 34 uses 1780 trials from stages 0 and 4 against the legend's 2860, and this is not stated. The trial-level tests treat trials as independent, which is the criterion's own reading.
7. [does not affect a conclusion] Cell 24: the "all 28 animals" variant is the same 25 animals, because m1200 to m1202 have no latency values. It is printed as a separate variant without saying so.
8. [does not affect a conclusion] Cell 30 takes PVT as CCF id 149 only, while the claims header says the code groups PVT into MTN. The mixture part holds by a wide margin either way.
9. [does not affect a conclusion] The ephys notebook marks 14 claims blocked "see the attempt record" with no per-claim reason. Its scope table also misses that fig1-starmap-clusters, like the photometry claims, is `data: elsewhere`.

Helper checks I ran on synthetic inputs all passed. `fdr_bh`, `bh` and `holm_sidak` match statsmodels. `window_counts` and `nbins` give 201 bins. `zstats` recovers a 5 Hz Poisson rate. `signrank` matches scipy. `code_p` is close to the normal two-sided p. `hier_boot` is unbiased on constant input. `salt_test` gives p 0 for spikes locked to the trains and p 0.28 for unlocked ones. Units and windows follow the claims header, and there is no train/test split anywhere, so leakage does not arise.

**C. Not checked, and the output that would settle it**

- **Prism-default FDR for fig3c:** the notebook should print two-stage FDR q-values (statsmodels `fdr_tsbky`) next to BH. My check used rounded p-values printed in cell 26.
- **Sphericity correction for fig3d ChAT:** a Greenhouse-Geisser corrected p and its epsilon (for example from pingouin `rm_anova(correction=True)`) would settle the ChAT part.
- **Omitted trials at the poke (fig2g):** the notebook should show how Fig2_FPplots.m builds omitted-trial poke values and what the .mat fields hold for omitted trials. Then the correct vs omitted comparisons and the 3-outcome ANOVA can be run.
- **Code details I could not confirm:** the session weighting in PSTH2_MHb.m, the half split in align_MHb.m, and the recovery convention in stim_tau_MHb.m. I did not have the MATLAB code. Quoting the relevant lines in the helper would let a reader confirm them.
- **fig7h:** per-session bootstrap results for rewarded trials on tagged MH units, and on any trial subset S7 may have used, would show whether a different selection integrates. Only the pooled result and per-session raw means are printed.
- **Blocked claims outside DANDI:** whether repository P holds the free-reward, reward-size or reversal photometry, and whether NeMO holds a labelled STARmap cell table. A listing of the repository's FP/ folder, and an attempt on NeMO, would answer this.
