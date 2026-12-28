I wrote `claims/bressan-2026.yaml`, and the quote checker passes it: 21 claims, 21 quotes, 20 statistical values, 0 problems. Nothing was committed.

**Text read.** The file under `paper/` has the version of record's abstract followed by the full text of the bioRxiv preprint posted June 3, 2026 (doi:10.64898/2026.05.31.729102). That full text covers the Methods, Results, Discussion and figure legends. All claims come from the preprint, none from the abstract. There was no PDF, and the paper links no code, so none was read.

**Missing.**
- **Supplement:** Supplementary Tables ST1 to ST8 and Figures S1 to S11 are not under `paper/`. The main results and their numbers are in the Results text, so I went ahead. Three claims rest on supplementary figures: VOP across the stimulation hour (S6), whisking (S7) and isoflurane (S11). For those, the test and n are not known, and I named readings in their criteria. The model-selection and coefficient tables (ST2 to ST8) were not seen.
- **Garbled equations:** the BFI formula, the definitions of ΔBFI and ΔVOP, the model operators and the confidence interval formula are garbled in the text. I read them as BFI = 1/K², natural log ratios to Baseline (the paper's own conversion of 0.26 to 30% fixes the natural log), and a full Treatment × Timepoint interaction.

**Claims.** All 21 claims are findings with quotes; none is `inferred`. 12 have `statistics`, 12 have `expected` values and all 21 have a criterion. Three are `data: with_inputs` (the parcel claims, which need the Allen Atlas, CCFv3); the rest are `dataset`. Five are claims of absence, judged on the paper's test: BFI unchanged, sex effect on VOP not significant, VOP stable across the stimulation hour, whisking no different between groups, and an Fig 3C sub-condition that VOP at 0 min no longer differs from Baseline.

**Details the paper leaves open, and the readings named:**
- **Which 200 s segment:** (a) the segment the dataset marks, or (b) the window with the least whisking. For the stimulation hour also (c) the first, middle and last 20 minutes, averaged.
- **CWT normalization:** the Methods divide each recording by its own mean (main reading); the Results divide by the Baseline mean (variant). Excluding the cone of influence is a variant.
- **R fitting and the Tukey family:** I named lme4/lmerTest with emmeans as the standard choice. The Tukey family is either all six treatment-by-timepoint cells or contrasts within each treatment or timepoint. Tests against zero are unadjusted.
- **Range searched for the spectral peak:** all frequencies, or only above 0.1 Hz.
- **"Slight trend" in BFI:** per group, or pooled over all datasets.
- **What the "21%" at 24 h is:** the GENUS estimated mean, the GENUS minus Control contrast, or the raw percent change.
- **SD in the 6-mouse follow-up:** sample SD (main) or population SD (variant).
- **Whisking threshold:** a fixed SD, or a moving SD as a variant.
- **Supplementary tests:** a substitute test is named for each of S6, S7 and S11.

**Inconsistencies in the paper:**
- The CI printed for the 0.32 GENUS against Control difference repeats the previous sentence's interval. I set the tolerance from the percent CI instead.
- Control datasets with a 24 h recording: 24 in the Methods, 23 in the Results and legend.
- Follow-up timepoints: the Methods list 48 to 120 h, while the Results list "24, 72, 96, and 120h".
- The GENUS against Control difference at 30 min is 33% in the Results but 30% in the abstract.
