The claims file is ready for an attempt. I edited only `claims/zemel-2023.yaml` and did not commit or push.

**Checker result:** `claims/zemel-2023.yaml: 41 claims, 41 quotes, 48 statistical values, 2 problems`. Both problems are false alarms: the checker could not find p = 4.0e-6 (fig2-max-depolarization) and p = 6.0e-4 (fig5a-tea-evoked-rapn), but the paper prints them as "4.0 × 10 –6" in the Table 1 legend and "6.0 × 10 –4" in the Figure 5A legend. All quotes match the text.

**Changes, by claim:**
- **fig1g-sholl-aid-more-complex:** the statement said both cell types' dendrites stop at about 200 µm. The paper says this of AId neurons, adding that it was reported before for RAPNs. The statement now says that.
- **figs1c-shutu-segment-density:** the 1.5 to 2.5 range for "approximately twofold" had no stated reason. It now cites the ratios the paper itself calls about twofold: 1.73 (Supplementary file 1) and 2.25 (Figure 1H).
- **figs1d-spine-areas:** the comparison of median spine areas is now marked as a choice made here, not the paper's.
- **fig2eh-max-repolarization:** no reading of the paper's own means gives the printed 76%, so even data that matched the paper exactly could only be "partially reproduced". The 24 C percentage is now reported but not judged. Reading (a), the difference divided by the RAPN mean, is the main one because it gives the printed 37% and 29%.
- **figs4-1-paired-broadening:** the statement said 4-AP slows repolarization in AId neurons, which the paper does not say (paired t = 1.03). It now lists the t statistics without claiming that effect.
- **fig7-kcnc2-4-not-differential:** the paired t-test across birds is now marked as a chosen test, not the paper's, and the outcome as resting on that assumption.
- **fig8a-aut5-rapn-spike:** the 3 min AUT5 exposure was cited to the Figure 8 legend. It now cites Methods, Pharmacological compounds.
- **Header, open detail B:** the example meant to show that only reading (a) fits did not show that. I replaced it with the 4-AP repolarization change in RAPNs (35% printed, 41% from the means).
- **Added figs1e-spine-density-profile:** the spine density profile in Figure 1, figure supplement 1E is a Results finding that had no claim. Its threshold for what counts as unimodal is marked as chosen here.
- **Not added:** the observation that RAPN spines are mushroom-shaped while AId spines are mixed. It comes from images only, and the paper gives no measure.

**Still open:**
- **table1-shared-spike-properties:** the paper calls the after-hyperpolarization similar, but Table 1 gives p = 0.0001 and 0.006 for it. On the paper's own tests the claim can be at most partially reproduced.
- **fig7 claims:** the paper reports no test and no bird count for the in situ comparisons, so every test in those criteria is a reading chosen by the claims writer.
- **fig5a, fig5c, fig8bd, figs5-2:** the figure legends don't say which ANOVA term each p-value belongs to. The drug by current interaction, and the Geisser-Greenhouse correction, are inferred from the degrees of freedom.

**Ready:** yes. The last `checks` entry has `ready: true`.
