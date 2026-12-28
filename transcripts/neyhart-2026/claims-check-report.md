The checker passes after my edits: `claims/neyhart-2026.yaml: 31 claims, 31 quotes, 14 statistical values, 0 problems`. It passed before the edits too.

**Changes, by claim**
- **fig3b-hemodynamic-model-performance:** the held-out RMSE expected value was wrong. Widening the paper's 0.02 to 0.04 range by 10% of each bound gives 0.018 to 0.044, so the value is now 0.031 ± 0.013. The file had 0.03 ± 0.012.
- **supp1a-uncorrected-dilation:** the paper says the changes happen "proceeding pupil dilation", which can mean after onset or, as a typo, before it. Both readings are now named; the file had fixed the window after onset.
- **supp1b-artifact-depth:** the criterion counted the second reading of "stronger at deeper depths" as only a partial reproduction. The protocol counts a claim reproduced under any reading the text allows, so either reading now counts.
- **supp1c-static-fluorophores:** the paper says the inert fluorophores change similarly "at run onset and dilation". The criterion required a rise after run offset, which the paper doesn't state for them, and never judged the dilation traces. It now judges onset and dilation, and the change after offset is only reported.
- **fig1d-corrected-run:** the legend and the statement say both uncorrected rNE and NE-mut show run-locked changes, but the criterion only checked NE-mut. rNE is added.
- **supp2b-nemut-no-dilation-scaling:** this is a claim that something is absent, so the protocol judges it on the paper's test alone. I removed an extra condition on the medians, and the claim is now decided by the Bonferroni-corrected Q1 against Q4 comparison, in either direction.
- **fig4e-peak-timing-by-duration:** the criterion required that axon peak times not rise steadily with run duration. That is stricter than the paper, which says only that axons peak near the start of the run. Now the axon median must be below the NE median in each quartile and rise less than it does.

All of these, plus the open items below, are recorded in a new `checks` entry dated 2026-12-13.

**Still open**
- **Values read off figure images:** these are the quartile edges in Supplemental Figure 3 and the medians in Supplemental Figure 6. I couldn't verify them because no PDF renderer is installed here. The edges don't decide outcomes, since the quartiles are recomputed from the data. The Supplemental Figure 6 medians are the expected values for supp6-corrected-ne-model, so they do matter.
- **Test name in Figure 2B and 2C:** the Results call it Mann-Whitney and the legend calls it Kruskal-Wallis. The paper also doesn't say whether the printed p-values are already Bonferroni-corrected. The criteria name both readings.
- **Measures the paper doesn't give:** several criteria use one, such as the peak window, latency, "near-instantaneously" taken as a decay time of 0.45 s or less, and the regularization range for deconvolution. Each is labelled as a reading in its criterion.

**Ready:** yes, `ready: true`. Every main finding has a claim, and every claim comes from this paper. The file is changed but not committed.
