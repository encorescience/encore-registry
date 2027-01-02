**Checker result:** `claims/kamps-2025.yaml: 53 claims, 53 quotes, 102 statistical values, 14 problems` against the article text.

All 14 are supplement quotes and values, and the supplement exists only as a PDF. I read those passages in the PDF and ran the checker again with my transcription of them added. That gave **0 problems**.

I also checked the criteria against the supplement, Figures 2 to 6, and the paper's linked R scripts, stimulus script, data dictionary and preregistration. I did not open any data. All of the paper's main findings have a claim, and none comes from outside the paper. No statement, quote, statistic or id changed.

**Changes**
- **Scene regions (header, O1):** one listed reading contradicted the Methods ("a contiguous cluster") and had no source. It is now only a variant, and the rule for picking clusters is marked as the author's assumption.
- **Participants (header, O10 and DATASET):** the preregistration gives different exclusions (N = 14), and the archive holds only participants who consented to share. Both are now noted.
- **All 27 claims that test EVC:** marked `data: with_inputs`, because the search space comes from the Wang et al. (2015) atlas.
- **`fig6c-ipsilateral-opa-absent`, `figs3b-generalize-distractor`:** the printed p-values mean that t is negative, which the criteria now say.
- **`fig6c-contralateral-evc-reversed`:** Figure 6C marks no significance although the text gives p = 0.04. The text is followed.
- **`figs3b-other-layout`:** corrected a wrong remark about the EVC degrees of freedom, also noted in `figs4-forward-backward-patterns`.
- **Six supplement claims** (`figs2b-affordance-forward-only-absent`, `figs3b-inverted-door-direction`, `figs3b-generalize-distractor`, `figs4-forward-backward-patterns`, `figs4-left-right-patterns`, `supp-consistent-overall-regions`): added the region comparisons the paper reports as not significant. They are to be shown and do not decide the outcome.

**Still open**
- The hand-drawn regions cannot be rebuilt from the paper, so every outcome rests on an assumption about them.
- Voxel ranking, smoothing, motion regressors, event duration, one-back repeats, EVC areas and the room-texture model are not fixed. The header lists the possible readings.
- The degrees of freedom are inconsistent across tests, and two p-values are misprinted.
- The paper does not show which condition pairs enter the conflict analysis (Figure 6B). Both readings are in the criteria.
- The paper cites the wrong dataset (ds005374), and its condition numbering differs between the text and Figure 2. The author must establish which numbering the event codes follow.

**Ready:** yes, the file is fit for an attempt (`ready: true`).
