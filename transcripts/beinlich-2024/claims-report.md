I wrote `claims/beinlich-2024.yaml` with 54 claims. Against the paper text alone the checker passes the schema and all 54 quotes but flags 41 p-values. All 41 come from the Data S1 spreadsheet, not the text; with a text dump of Data S1 added to the check, it reports 0 problems.

**Text read**
- **Main text:** the PubMed Central author manuscript (PMC11251491), with the figure legends of Figures 1 to 4.
- **Supplement:** the Supplementary Materials PDF (Methods, Figs. S1 to S16, Tables S1 and S2) and Data S1, the source data and statistics spreadsheet.
- **Code:** github.com/Temp2Spec/OxygenDynamics_Public, tag Science_2024, commit a3f4bee (the release on Zenodo 10.5281/zenodo.10629901).
- **Not available:** the main-text PDF, so the figures of Figures 1 to 4 were not seen. The legends give only asterisks, so p-values come from Data S1, and each claim names its sheet.

**Claims**
- 54 claims; all have quotes, none uses `inferred`.
- 44 claims carry a `statistics` field, with 78 p-values in all.
- 50 have expected values, all 54 have criteria, and 9 are claims of absence.
- Data sources: one claim uses data elsewhere (the electrode traces are only in Data S1), and five use the dataset plus those traces. The rest use the dataset.

**Details left open, with the readings named**
- **Detection percentile:** 98th (Methods) or 99th (code).
- **Active tissue area:** the Methods' 25% rule or the code's 30th-percentile rule.
- **Input:** motion-corrected recordings (Methods) or the denoised stacks the code uses when present.
- **z-scoring:** Methods Eq. 1, or the code's two-step z-score plus temporal smoothing.
- **Steps only in the code:** a 20 s gap rule, merging by trace correlation, noise filters, and a manual yes/no curation. Readings are no code-only filters, or the code's automatic filters. The curation decisions are not published, so the manual step cannot be repeated and every pocket metric rests on this.
- **Amplitude:** dB/B against the 20 s before, taken at the minimum or the mean during the event, on the raw trace. The detrended trace has a mean near zero and cannot be the denominator.
- **Duration:** detected frames, or the code's return-to-trend start and end.
- **Normalizing to 1 mm²:** by active area, by kappa squared, or by kappa as printed.
- **Per-claim open details:**
  - which region the calibration BLI comes from;
  - where the 5-minute hypercapnia windows sit;
  - the onset threshold and the slope and peak definitions;
  - the follow-up test for pH;
  - the bar for "no events" in mNeonGreen;
  - how microsphere stall events were detected (no method or code is given);
  - Fig. 4K, number of ROIs (text) or pockets per ROI (legend and Data S1);
  - fig. S13E and Fig. 4I, percentage points or relative percent;
  - the stimulation time bin behind the 35% in fig. S15.

**Missing from the paper or in conflict with it**
- **Non-significant tests behind stated effects:** Data S1 shows the paper's own test is not significant for several of them. These include the 52% lower hypoxic burden in running mice (p = 0.197) and the hypercapnia changes in duration and size (p = 0.60 and 0.89). They also include the running-mouse duration, amplitude and size differences, and the microsphere duration change.
- **Text numbers that disagree with Data S1:** the SEM printed for Fig. 2N; the 13% in figs. S13D and S13G; the 10.4% and 26% in Figs. 4I and 4J; and the 13% in fig. S14H.
- **Duplicated statistics:** the Data S1 sheets for Figures 3F and 3O repeat the statistics of other sheets, so they are not recorded.
- **Panel letters:** the text cites Fig. 3Q and 3R the opposite way from the legend.
- **Hypercapnia pH:** the legend says the mice were under KX, the Methods say awake.
- **Mobile group in Fig. 4:** Data S1 lists 7 mice, not the 10 in the legend, and three IDs are labelled "Geriatric".
- **Elsewhere:**
  - The vessel annotations for fig. S10 are manual and not described as deposited.
  - The Beer-Lambert coefficients for fig. S11 must come from Turner et al. 2020.
  - The [HbT] change is printed in mmHg.
  - No mouse count is given for Fig. 1G to I.
