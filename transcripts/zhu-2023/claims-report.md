I wrote `claims/zhu-2023.yaml`. The quote checker reports two problems, and neither is a wrong quote. It could not find two Extended Data Fig. 2i p-values, 6.3769 × 10⁻⁶ and 6.6871 × 10⁻⁸, because the text prints them with a space before the minus sign. I confirmed both by reading the legend. Nothing was committed.

**Text read.** The version of record, as the open-access full text from Europe PMC (PMC10620095). It includes the main text, Methods, and the legends of Figures 1 to 8 and Extended Data Figures 1 to 10. The only supplement is a Reporting Summary. The Source Data spreadsheets were not read. There was no PDF, so every value shown only in a figure is named as such. The paper has no code to read: it says code is "available from the corresponding authors upon request."

**Claims.** There are 41, and all 41 have a quote, so none needed an "inferred" note.
- 15 claims record statistics (39 p-values in total).
- 27 claims have expected values with tolerances.
- All 41 have a criterion.
- 5 are claims of absence, judged on the paper's own test: Extended Data Fig. 7d, the sample-epoch photostimulation, the complex-spike selectivity, the complex-spike types by region, and complex spikes in correct versus error trials.
- One claim needs outside data: the MouseLight neuron reconstructions (`data: with_inputs`).

**Details the paper leaves open, with the readings named:**
- **Response epoch length:** 1.3 s, or the 1.5 s answer window.
- **Trials in the selectivity test:** all correct trials, or only those left after the 15 + 15 used to set preference. How those 30 are chosen is also unstated.
- **Early-lick trials:** excluded, as in the performance calculation, or included.
- **Group sizes printed two ways:**
  - Figure 3c gives 73/20/41 delay-selective neurons by region; Extended Data Fig. 6a gives 71/22/40.
  - Extended Data Fig. 7: the Results print H = 1.61, P = 0.447; the legend prints H = 2.84, P = 0.2416, with 63/30/3 or 55/38/3 neurons.
  - The posterior vermis experiment used 6 mice (Results, Methods) or 7 (legends).
- **Chi-squared test:** with or without the Yates correction. Mann–Whitney tests: exact or asymptotic.
- **Photostimulation effect per spot:** trials pooled, or the mean over mice. The spot-to-region grouping appears only in Figure 4d and Extended Data Fig. 8f.
- **Voxel analysis:** mossy fiber terminals from the left hemisphere only, or both hemispheres mirrored onto the left.
- **Extended Data Fig. 2:** the photostimulation window, the laser power used, and the per-neuron test (the paper's t-test at P < 0.01, or its Mann–Whitney at P < 0.05).
- **Ramping test:** the Mann–Whitney form (delay rates against baseline rates, or per-trial differences against 0), and the neuron population it covers.
- **Figures 5c, 6b and 6c have no reported test.** I named a window and a test for each. They are the paper's own t-test against 0 and a paired t-test named here.
- **Video model:** layer sizes, camera view, penalty weights and link function are not given.
- **Complex-spike clustering:** the PSTH time span and how it was reduced to 102 bins are not given.
- **Error-trial minimum** for the Figure 7b analysis: at least 1 per type, or more than 3.
- **Wording thresholds I set myself:** "many", "few", "dissipated" and "just before" have no number in the paper. Each criterion says where I chose the threshold.

**Missing from the paper.**
- **No code**, so nothing could settle the open details above.
- **Figure-only values.** The per-lobule densities, the voxel correlations, the fractions in Extended Data Fig. 9b, and the spot numbering and grouping appear only in figures, and I had no PDF to read them. The criteria that rest on them say so.
- **Which data the dandiset holds.** Its description covers the cerebellar activity map. Whether it also holds the tracing, ALM, video or photostimulation data is for the author to check.
