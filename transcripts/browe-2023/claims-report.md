I wrote `claims/browe-2023.yaml`, with 40 claims. The quote checker passes: 40 claims, 40 quotes, 51 statistical values, 0 problems. Nothing is committed.

**Text read:** the version of record from Europe PMC (PMC9977277, open access). It includes the Results, the figure legends, Tables 1 and 2, the Discussion and the Methods. The paper's only supplements are three figure supplements (to Figures 4, 8 and 9), and their legends are in the text. The paper links no code; it says the statistics were run in Origin and Prism. In the extracted text the I/O ratio equation is garbled, but the sentences around it fix its form.

**Claims:**
- All 40 have quotes, 33 have statistics, 35 have expected values and all 40 have criteria.
- Every claim uses the deposited dataset.
- Tolerances on means are the paper's SEM, except where a claim says otherwise.
- Two claims, HO-2 and CSE staining in ChAT-positive neurons (Figures 1A and 6A), are images only and can't be tested from numbers.

**Details the paper leaves open, and the readings named:**
- **Test named "paired" for different groups:** Table 1 (wild-type against HO-2 null) and Figure 5B/C compare separate groups of unequal size. Readings: Student's or Welch's unpaired t-test. For Figures 2C and 5B/C, the paper's p-values match Student's when worked out from its own means and SEMs.
- **Figure 9 "paired t-test with Wilcoxon Correction":** readings are the exact Wilcoxon signed-rank test or a paired t-test. The reported p-values (0.031, 0.016, 0.125, 0.375) are exact Wilcoxon values. The exception is the network panel of Figure 9, supplement 1C (n = 5), where p = 0.037 is below anything Wilcoxon can give, so it fits a t-test.
- **Figure 8E:** p = 0.0007 does not follow from the reported means and SEMs under an unpaired t-test. Readings: Student's, Welch's, or an exact Mann-Whitney test, which gives 0.0007.
- **Subnetwork burst definition:** amplitude in the Results, area in the legends, and "≥%50" in the Figure 5B legend (read as a typo). Both readings are named.
- **HO-2 null subset:** Figures 7E/F and 8B/C compare against "a subset of 7" HO-2 null slices, and the paper doesn't say which. The criterion uses the deposit's subset if it is marked, and otherwise also tests against all 11.
- **Table 2 IrS AMP row:** the HO-2 null value (0.39) matches neither the preBotC (0.419) nor the hypoglossal value (0.534). Readings: preBotC or hypoglossal for both groups.
- **Figure 6B sentence:** literally it compares the wrong groups. I read it as inferior olive against wild-type hypoglossal nucleus, which is what Dunnett's test against a control does.
- **Figure 6D/E (NaHS):** no p-values are reported. "Dose-dependent" is read as means falling in order of dose. The 100 µM n is 6 in the text and 9 in the legend.
- **Figures 1F and 2F:** the paper sets no threshold for "many" failures or "a range" of burst areas, so a reading is fixed in the criterion.
- **Smaller points:**
  - The Figure 8 supplement panel B legend looks like a copy error.
  - The L-PAG n is 5 or 6 depending on the panel.
  - The baseline SEM of preBotC IrS is printed as 0.39, taken as a misprint, so the tolerance is 10% of the mean.
  - The formula for the irregularity score is only in Garcia et al. 2016.

**Conflicts inside the paper:** the text says ChrMP459 does not change hypoglossal frequency, but Table 1 gives p = 0.044. That claim is graded so that matching Table 1 counts as partially reproduced. The tolbutamide neuron claim (n = 4) uses a Wilcoxon test that cannot reach p < 0.05, and the criterion reports this.

**Missing:** nothing a claim needed. The paper reports no baseline subnetwork percentage, so that claim rests on the ChrMP459 value alone.

Before I'd read far enough to know the rule, I saw part of the dataset's file list in the Dryad catalogue entry. None of the claims depends on it.
