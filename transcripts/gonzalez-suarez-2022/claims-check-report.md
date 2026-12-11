I checked the claims file and made 13 corrections. I marked it `ready: true`, with three problems left open.

**Checker:** `claims/gonzalez-suarez-2022.yaml: 45 claims, 44 quotes, 18 statistical values, 0 problems`. It gave the same result before and after my edits.

The panel letters, fly counts, quotes and the 18 expected values in `figs6-unnormalized-peaks` all match the paper. Every main finding has a claim, and none comes from another source.

**Changes, by claim**
- **fig1d-pure-delay-peak:** the Methods say the toy-model stimulus is periodic, so periodic is now the main reading and an isolated point is a variant. The velocity steps are now marked as taken from the code.
- **figs1-linear-prediction:** the "lowest fit for CT1" part had no quote. I added the Figure S1I legend sentences on CT1's low r2 to the quote and source.
- **fig3b-mi1-slo-rnai-slower:** the only place the paper calls this effect significant is the Figure S2 title, so I added Figure S2M-N to the source.
- **figs3-axons-and-dendrites:** the Methods list the layers recorded but don't say which are axons. Treating M9/10 as axon terminals is now named as a reading.
- **fig5e-mi1-slo-t4-faster:** the paper doesn't say which velocities count as "high speeds". Using 128 to 512 deg/s is now named as a reading. Both measures stay required because the statement has two parts.
- **fig5q-tm3-slo-rnai-t4-faster, fig6-mi4-cac-t4-slower, fig6-ct1-cac-t4-slower:** each states one finding but required both the center of mass and the fast-velocity responses. Following the protocol, these are now alternative readings and either one is enough.
- **figs5-nd-near-zero:** the second part (no strong change in null-direction responses for Mi4 and CT1) had no criterion. I added one.
- **figs5m-tnt-blocks-t4t5-behavior:** comparing at each control's peak frequency was not the paper's choice. That and the mean over all frequencies are now both readings.
- **figs5-tnt-no-change:** noted that the rule of using the larger p of the two control comparisons comes from the Figure 5 and 6 legends, not the Figure S5 legend.
- **figs7-mi4-cac-direction-kept:** the paper shows this only at 16 deg/s, so the claim is judged there. Other velocities are reported but no longer required.
- **figs7-bl-inhibitory-rise:** the paper describes a shift in the velocity of the peak, not the center of mass. Both are now readings.
- **fig7d-model-wildtype:** its criterion uses a measured ratio from `figs5-nd-near-zero`, so I added that claim to `depends_on`.
- **fig7-model-shifts-smaller:** the criterion counts six manipulations but `depends_on` listed five. I added `fig5i-mi1-slo-rnai-t4-not-significant`.

**Open**
- **Significance stars not seen:** the main-text figures weren't supplied, and no PDF renderer is installed to view the supplement's figure pages. So I couldn't see which panels carry stars. The p < 0.05 entries for fig3d, fig3h, figs2-nachbac-opposite, figs3-voltage-kernels, figs4-cac-speeds-mi1-tm3, fig4cd (lobula), fig5e and fig5m rest on the legends' test and the wording of the text.
- **figs4-mi1-tm3-nonlinearity-amplitude:** the paper says the manipulations "did not strongly affect" amplitudes, and the criterion reads that as no significant difference. If Figure S4A-F shows a star on an amplitude, the claim's wording is stricter than the paper's, and the author should say so.
- **Statistical test:** the legends name "Wilcoxon signed-rank tests across flies", but the groups are different flies, so a paired test can't be run as written. The file's main reading is a rank-sum test, with the signed-rank reading kept as the alternative. The author should show both.

**Ready:** yes. None of the open points stops an attempt, and each is recorded in the file's `checks` entry. Nothing was committed.
