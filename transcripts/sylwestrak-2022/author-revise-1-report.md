I've revised the entry for every point in the round-1 report. Two outcomes changed, both now `reproduced` and marked as resting on an assumption. I re-ran the entry with `python tools/entry.py all entries/sylwestrak-2022`: both notebooks pass and the check reports 0 errors.

**Outcome changes**
- **fig3c-th-cue-not-reward: partially reproduced → reproduced (assumed).** The notebook now prints the two-stage FDR method (Benjamini, Krieger and Yekutieli) next to Benjamini-Hochberg. With the two-stage method, all four light-on vs light-off pairs are significant and rewarded vs withheld is not. With Benjamini-Hochberg, L+NoR vs NoL+NoR still misses (q = 0.063). I adopted the two-stage method because it is Prism's default and the authors ran these statistics in Prism. Benjamini-Hochberg is still shown.
- **fig3d-tac1-withheld: partially reproduced → reproduced (assumed).** `photometry.py` now computes every repeated-measures ANOVA both uncorrected and with the Greenhouse-Geisser correction. I checked it against statsmodels and a reference formula. With the correction, ChAT has epsilon 0.50 and p = 0.098, so the claimed absence of an effect holds; uncorrected it is p = 0.045. In the z-score variant ChAT is significant either way (0.012 and 0.036).
- **fig4bc-tac1-ramping-photometry: kept as partially reproduced; the verifier gave not reproduced.** The two-stage FDR does not rescue Tac1 either. I kept the outcome because the effect is present but weaker (5 of 7 mice, uncorrected p = 0.026) and the absence parts hold. The disagreement is recorded.
- **Every other outcome is unchanged, and the verifier agreed with each of them.**

**Added or corrected**
- **fig2g (omitted trials):** omitted trials have no poke trace in any cohort, either in the stored matrices or in the nested data they were built from, and `Fig2_FPplots.m` builds none. So Table S1's correct-vs-omitted comparisons cannot be run. The notes now say the two failing parts are exactly the ones Table S1 also tests with omitted trials. A new finding about the paper (number 12) records this.
- **figs2gh:** the notebook now flags that three of the four exponential fits give a time constant longer than the stretch of trace they are fitted on, so reading (a) is not evaluated by these data.
- **fig7h:** added the bootstrap for the 25 tagged MH units (fraction at or below zero 0.82) and for each session alone (1.00, 0.02, 0.05, 1.00). No selection within the perturbation sessions integrates.
- **fig7g:** the text now leads with the start-of-window figure (0.45) and explains why the code's convention gives 0.96 by construction.
- **fig5o:** added the variant with PVT grouped into MTN. It gives the same 1221 units and the same counts.
- **fig3b and figs4:** fig3b now says the "all 28 animals" run holds the same 25 animals. figs4 now states before the result that it uses 1780 trials from stages 0 and 4, against the legend's 2860.
- **Blocked claims:** the header table gives a reason for each one. A new cell queries NeMO (identifier 9ACQ8G1 returns 404; the linked collection lists no files) and lists the photometry repository's `FP/` folder.
- **Helpers:** `habenula.py` now quotes the lines of `PSTH2_MHb.m`, `align_MHb.m` and `stim_tau_MHb.m` that set the session weighting, the half split and the recovery convention.
- **Record:** finding 11 asks the authors which sphericity correction and FDR method they used. The `verifications` block covers all 36 claims. The README counts are updated to 8 reproduced (3 assumed), 3 partially, 1 not for the photometry claims.

**Not done**
- No entry in `questions/sylwestrak-2022.yaml`, because the report found no place where the claims file misreads the paper.
- fig1-starmap-clusters stays blocked as `other`, not the verifier's `data_missing`. The protocol does not allow `data_missing` for a claim whose data are elsewhere.
- Nothing is committed, as instructed.
