## Round 2 revision of cecchini-2023-01

**Outcomes:** none changed, and none is proposed for change. The verifier agreed with all 38: 32 reproduced, 3 partially reproduced, 1 not reproduced and 2 blocked. The full re-run passed on all five notebooks and gave the same results as before. The entry check reports 0 errors.

**Corrected or added, following the report's points**
- **figs5, seed +1000 with alpha tied to beta:** the notebook now prints five decimals and the exact limits. All three correlations pass by Pearson as well (beta 0.89497 against 0.89469), so "by Spearman's correlation only" is removed. The outcome under the claim's own seed is unchanged.
- **fig10:**
  - Medians in the checks notebook are printed to four decimals (0.8644 against 0.8640).
  - The inference that the paper used other RTs is removed. The notebook now lists the six lowest RT fits and whether each participant's nH 0 block has many onsets at the end of the second stimulus.
  - The note now includes the tied, centred result without the four participants who have such blocks.
- **fig7a:** the ratios of SD to band width are printed (2.7 to 3.3), and the text says "about three times".
- **fig2f-groups-differ:** the dependence on trial coding is limited to the model in seconds.
- **README:** it gives both F values for performance (59.7 recomputed, 51.0 stored) and says participant 1's initial performance is fitted less well than printed.
- **Findings:** the Supplementary Figure 2 finding now explains how 11 differing blocks become 8. Findings 2 and 3 say where their numbers are shown.
- **table1 and figs1b:** the table1 notes say the failure partly reflects a poorly determined fit. The order shown to subj_069 is added to the authors' question.
- **Record:** round 2 is recorded for all 38 claims. Round 1 now says its cell numbers are those of the old notebooks.

**Question for a reader:** I added one, on whether learning time should be the number of the episode, as the figures seem to show. The other misreading, the scale of the RT model, was already asked.

**Not done**
- **Noisy first fitting step:** I kept one simulated block per grid point, because the paper describes it that way. The instability is disclosed, not removed.
- **Critical findings:** no `findings` block is recorded for round 2, because no finding is rated critical. The verifier's view of the six data findings is in the round's description.

The first full re-run hit a one-hour command limit I had left at its default, so I ran it again from the start. Nothing is committed.
