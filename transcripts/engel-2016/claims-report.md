I stopped without writing any claims: the paper's supplement, which holds all of its Methods, is missing from `paper/`. `claims/engel-2016.yaml` does not exist, so there are 0 claims, quotes, statistics and criteria.

**Text read:** the accepted author manuscript from UCL Discovery, stored 2026-12-20. It has the main text, references, and Figures 1 to 4 with legends. The PDF has the same 14 pages as the text and no embedded files, so the supplement is not hidden there. I could not render PDF pages here, but nothing depended on that.

**What is missing:** the Supplementary Materials for doi:10.1126/science.aag1420. The manuscript has no Methods section of its own and cites these parts:
- **Supplementary methods 1:** cited for the recordings and receptive fields.
- **Supplementary methods 2:** the Hidden Markov Model (HMM) that segments On and Off phases.
- **Supplementary methods 2.2:** cited for the attention modulation of firing rates and for detection probability in On and Off phases.
- **Supplementary information 3.1 to 3.8:**
  - single-unit and multi-unit activity
  - phase-locking to the local field potential
  - explained variance
  - the second laminar dataset
  - control analyses
  - microsaccades
  - spike-count correlations
- **Figures S1 to S13:** these include model selection (S5), episode durations (S6), pupil size (S8) and transition frequency (S9A).

**Why the main results need it:** the manuscript leaves these details open. I name no readings for them, because the supplement probably settles them.
- **HMM:** how it was fitted and initialised, how it was cross-validated, and the rule that kept 31 of 46 sessions as two-phase.
- **Episode durations:** how episodes cut off by the analysis window were treated, and the window for spontaneous activity.
- **Modulation index (Fig. 3C):** its formula, and how single units were selected.
- **Duration and frequency changes (Fig. 3D, S9A):** whether the HMM was fitted per condition or across conditions.
- **Detection probability (Fig. 4):** which time bin sets the phase at the change, which trials count, and the correction across time bins.

**Code:** the manuscript links no analysis code, so I read none.

**To continue:** add the supplement's text, and its PDF if possible, to the stored full text for this paper, then rerun the `claims` role. The publisher's page for the DOI is the place to look; I did not check whether it is openly available there.
