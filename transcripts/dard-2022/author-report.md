Steps 1 to 6 of the Author section are done for dard-2022. The entry is locked, `entry.py all` passes, the record is in `attempts/dard-2022-01.yaml`, and the handover package is built. Nothing is committed.

**1. Outcomes per claim** (28 claims)

| Claim | Outcome |
|---|---|
| session-table-link | reproduced (all 62 sessions, 35 pups, 33,412 cells match exactly) |
| fig1b-sce-fraction-decreases | partially reproduced (P5 48.8, P6 49.2, P12 29.1%, each just below its tolerance; r2 0.737 is within it) |
| fig1c-transient-frequency-minimum-p10 | reproduced (minimum at P10.3, r2 0.295 / 0.302) |
| fig1s1a-cell-count-no-age-effect | reproduced (KW 11.45, p 0.12, same as the paper) |
| fig1s1e-activity-stable | partially reproduced (0.066 transients/min against 0.08) |
| fig1s1b-active-sleep-74 | reproduced (75.9%, but from 2 of the legend's 4 sessions) |
| fig1s1c, three claims (silicon probe LFP) | blocked, data_missing |
| fig1s1f-limb-movements-both-sides | blocked, metadata_insufficient |
| fig2a-pmth-switch-at-p9 | partially reproduced, rests on an assumption |
| fig2s1a-dff-pmth-switch | not reproduced, rests on an assumption |
| fig2s1b-twitches-complex-no-difference | not reproduced, rests on an assumption (the test is the claims file's own) |
| fig2s1c-rem-and-wake-movements | reproduced |
| fig2b-post-movement-activity | partially reproduced (P10 34.3% just outside; the P9→P10 drop and mean decrease are outside) |
| fig2c-inhibiting-movements-sigmoid | partially reproduced (V50 9.020 and r2 0.775 match; only 1 of 7 age medians does) |
| fig2d-immobility-cells-sigmoid | partially reproduced (V50 8.59 within tolerance, r2 0.32 outside) |
| fig3a-p5-8-both-types-activated, fig3b-p10-12-pyramidal-inhibited-interneurons-activated | reproduced (all 8 values within tolerance) |
| fig3s1e-labeled-and-inferred-interneurons, fig4d-gabaergic-axons-active-after-movement | reproduced |
| fig5c-crosscorrelogram-asymmetry | partially reproduced (the P9-12 drop holds; the P5-8 peak is at +0.167 s, so it is not centred) |
| fig5s1a-movement-durations-lognormal | reproduced (with all sessions) |
| fig3s3, fig4b, fig4s1 | blocked, data_missing |
| fig5b-model-strong-inhibition-undershoot, fig5c-model-correlogram-undershoot | blocked, too_large (the LIF model is not run; the rate-model half holds under all 5 seeds) |

**2. Dataset, assumptions, questions**

- **Version:** pinned 0.260826.1155, the only published version; the paper cites none.
- **What matches:** all sessions, subjects, ages and cell counts match Supplementary file 1. The cell types are stored in the `control_description` field.
- **Findings about the data:**
  - Movement labels use 36 names that differ between files, most with no description and no mapping to the paper's three classes (major).
  - The imaged hemisphere is not recorded (major).
  - The electrophysiology, histology, tracing and pre-P9 axon images are not deposited, and only 2 sessions have a hypnogram (major).
  - There is no DF/F series and no noise class (minor).
  - One file has more timestamps than raster frames (minor).
  - Two epochs stop before they start (minor).
- **Findings about the paper:**
  - The Methods and the CICADA code differ in three places that change results: the SCE peak rule, the immobility test, and the post-movement measure. The code's versions match the paper's numbers better (with the code's peak rule, fig1b would be reproduced).
  - Several legend counts disagree with the supplementary tables.
  - The Figure 5 code uses every session, not the 5C column.
- **Assumptions:**
  - Significance is judged on the mean over 0 to 2 s (affects fig2a and fig2s1a). The criterion's other plausible reading, "any bin beyond the bound", flags every age group as both above and below chance, so it cannot tell an increase from a decrease.
  - Movement epochs of different labels that overlap are merged into one movement.
  - Movement labels are mapped to twitch, complex and unclassified by their names.
  - The axon ROIs are taken to be the pyAMNESIA branches.
- **Questions for the paper's authors** (recorded as `methods_unavailable` findings): how PMTH significance was read; which test supports the twitch versus complex claim; and how the labels were mapped and overlaps counted.
- **Questions to a reader:** none.

**3. Protocol points**

1. Step 1.6 does not say which side wins when the claims file's criterion follows the Methods and the code reproduces the paper (fig1b). I applied the criterion as written and showed the code's rule as a variant.
2. Nothing covers a criterion whose literal reading cannot fail (any-bin significance). I treated the bin rule as an open detail under step 1.6, ran both readings, and adopted one as an assumption.
3. The protocol says nothing on how to classify a claim that needs two models when only one can be run. I blocked both model claims as `too_large` and gave the rate-model result in the notes.
4. The Methods call for 500 surrogates, and for the DF/F PMTHs that does not fit the time limit. I used 20 per session, recorded it as a deviation, and showed the five-seed spread of the surrogate median.
5. Any edit to the entry, even the README or entry.yaml, forces a full re-run. That cost me an extra 23-minute run; it could be stated more prominently.
6. Using supplementary tables as inputs means pasting them into the helper; I listed them under `inputs` with their DOIs.

**4. Runtime and failures**

- The notebook takes about 23 minutes (1,342 to 1,403 s in each of three clean runs, with identical outputs), with peak memory about 2.8 GB.
- The work finished at about 01:52 UTC.
- Nothing failed in the final runs.
- Not run:
  - the LIF model;
  - the PMTH variant in the fig2s1b criterion (twitch-only and complex-only PMTHs), for time.
- The untracked dotfiles at the repo root (`.bashrc`, `scripts` and others) are sandbox device files created before the run. I left them alone.
