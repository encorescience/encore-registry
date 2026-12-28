Steps 1 to 5 are done and the handover is built (step 6). `entry.py all` passes with 0 errors and the notebook runs clean in about 2 to 3.5 minutes. Nothing is committed.

**1. Outcomes** (31 claims: 13 reproduced, 9 partially reproduced, 5 not reproduced, 4 blocked)

| Claim | Outcome |
|---|---|
| supp1a-uncorrected-run-dip | reproduced |
| supp1a-uncorrected-dilation | reproduced (assumed) |
| supp1b-artifact-depth | reproduced (deepest against shallowest; not monotonic) |
| supp1c-static-fluorophores | reproduced (assumed) |
| supp1c-artifact-wavelength | reproduced |
| supp1d-ach-artifact-small | partially reproduced, tested on DANDI:001176, which has no ACh-mut scans |
| supp1e-mapple-undercorrection | not reproduced |
| fig1d-corrected-run | partially reproduced: NE rises but has not returned to baseline 20 s after offset |
| fig1e-corrected-dilation | reproduced (assumed) |
| fig2a-regions | not reproduced: no return to baseline in any region |
| fig2b-run-duration-scaling | partially reproduced (assumed) |
| supp2a-scaling-in-uncorrected | partially reproduced (assumed) |
| fig2c-dilation-scaling | not reproduced (assumed) |
| supp2b-nemut-no-dilation-scaling | not reproduced (assumed) |
| fig2d-sustained-after-offset | reproduced (assumed) |
| fig3b-hemodynamic-model-performance | blocked, metadata_insufficient |
| fig3c, fig3d (model correction) | reproduced (assumed) |
| fig4c-axon-ne-run | partially reproduced |
| fig4c-ne-lags-axons | reproduced (assumed) |
| fig4d-offset-decay | partially reproduced: NE tau 3.51 s against axon 0.82 s, both outside tolerance |
| fig4e-peak-timing | partially reproduced: axon 25.3% against NE 64.5%, p = 4e-11 |
| fig4e-peak-timing-by-duration | reproduced |
| fig4f-dilation-axon-phasic | reproduced |
| supp5b / supp5c / supp5d (deconvolution) | not reproduced / reproduced / partially reproduced (assumed) |
| fig5b, fig5cd | blocked, metadata_insufficient |
| fig5e-aged-cohort | partially reproduced: 12-month values match (r 0.323, RMSE 1.59 SD); no 20-month data |
| supp6-corrected-ne-model | blocked, other: model not deposited, retraining not attempted |

**2. The dataset, assumptions and questions**

I pinned 0.260610.2136, the only published version; the paper cites none. Findings:
- **Critical:** three legacy files of sub-22708 are single planes of multi-depth scans, deposited twice, with fluorescence timestamps 3 or 5 times too dense.
- **Critical:** the six GRAB-NE fields of the segregated-ROI files are deposited again as legacy files, with identical raw data.
- **Major:**
  - Pupil radius is in pixels, with no conversion to mm.
  - The LSTM predictions are not labelled by model variant, and held-out recordings are not marked.
  - The 20-month aged cohort is missing.
  - The axon scans' rNE labels are the reverse of the paper's (files: rNE1.0 in V1, rNE0.3 in SS/MO).
- **Minor:** treadmill timestamps start with NaN values in every file; 5 rNE + NE-mut mice where the paper has 6.

Assumptions:
- **Run detection:** speed median-filtered over 5 s and low-passed at 1 Hz before the threshold. On raw speed, runs are far shorter than the paper's duration quartiles.
- **Pupil scale:** 140 px/mm, set so the median dilation amplitude matches the paper's 29.19 µm.
- **Full model:** predicted_NEmut_model3 is the full model; it fits the recorded NE-mut best.
- **Deconvolution:** OASIS AR(1) in place of CaImAn's CNMF, and the Wiener λ spanned over two decades.

Three `methods_unavailable` questions go to the paper's authors: how speed is smoothed before runs are found, how pupil radius is filtered and converted to mm, and the deconvolution settings. One `paper_inconsistency` is recorded: Figure 2B/2C's test is named two ways, and the 2C legend contradicts its own p-values. I asked a reader nothing.

DANDI:001176 is the data of the paper's reference 23. It shares subjects 16, 18 and 24 with this paper's aged cohort and subject 25189 with the legacy cohort. Someone should check whether this paper should be listed on it.

**3. Where the protocol was unclear**
1. It gives two rules for readings: reproduced if any reading matches (reader step 3), and adopt the best-supported reading (step 1.6). Where the criterion names the readings I used "any"; for method details I adopted one reading and stated it as an assumption.
2. `measured` cannot hold null. For fig5e only two of four expected values exist, so I left `measured` out and put the values in the notes.
3. It does not say what outcome an `elsewhere` claim gets when only part of its data is public (supp1d). I gave partially reproduced and said why in the notes.
4. It does not say whether an unstated parameter (run smoothing, pupil scale) may be calibrated against a number the paper reports. I did, stated each as an assumption, and showed the variants.
5. It does not cover using the authors' deposited model outputs in place of retraining. I used them, and blocked claims needing held-out labels.
6. It is silent on caching reduced data locally while developing. I kept a pickle in $TMPDIR; the notebook itself streams.
7. Duplicates carrying two different cohort labels: I applied the severity table literally, so they are rated critical.

**4. Runtime and failures**

The run took about 1 h 20 min (01:55 to 03:14 UTC). One mistake: an import re-ran the 18-minute metadata survey, about 19 minutes lost. No step failed at the end. LSTM retraining (fig3b reading a, fig5b, supp6) was not attempted. The untracked root entries (.bashrc, .gitconfig, scripts and others) are sandbox device placeholders created before the run; I did not create or touch them.
