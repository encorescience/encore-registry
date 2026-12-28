I've completed steps 1 to 6 of the Author section for panzeri-2025, ending with `tools/entry.py handover`. Of the 45 claims, 26 were tested and 19 are blocked because their data are not in the dandiset. Nothing is committed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| fig1f-early-reward-rate-drop, fig1f-late-rehab-recovers, fig1g-late-accuracy-rehab | Reproduced (e.g. -0.0703, -0.0685, 0.0019 /s against -0.070, -0.068, 0.002) |
| fig1h-rotation-rehab, fig1h-aperture-deficit | Reproduced |
| fig1h-finger-bend-deficit | Reproduced, with the second contrast read as Rehab - Sham |
| fig1i-early-feature-correlations | Partially reproduced (rotation r = 0.19, not significant) |
| fig1i-late-only-rotation, figs1cd-support-limb-unchanged | Reproduced |
| fig2d-ipsilesional-m1-early-decrease, fig2d-contralesional-m1-late-rehab, fig2e-rehab-sensorimotor-maps (8 of 8 ROIs) | Reproduced |
| fig2d-ipsilesional-m1-late-decrease | Reproduced, with the second contrast read as Rehab - Sham |
| fig2f (both claims), figs2ab, figs3-matched-grasps | Reproduced (fig2f reward rate and figs2ab only with behaviour taken relative to pre-stroke) |
| fig3b, figs4, fig4a (both), fig4b, fig4e, fig4f | Reproduced (ridge model fit to ROI traces) |
| fig4c-task-variables-not-significant | Not reproduced (0.255%, BH p 0.032; the paper has p 0.072) |
| fig4d-task-limb-prediction-correlations | Partially reproduced |
| fig1d, figs1ef, figs2c (lesion volume) | Blocked, data_missing |
| fig3d-unique-variance-localized | Blocked, data_missing |
| fig5b to fig6i (15 tracing claims) | Blocked, data_missing |

## 2. Dataset, assumptions and questions

- **Version:** pinned `0.251111.1144`. The paper's data statement cites it, and it is the only published version.
- **Contents:** the files match the paper well: 21 mice, 163 sessions (61 before stroke) and 14115 rewarded grasps (5772 before stroke), the paper's counts. I found no duplicated recordings, and the imaging, behaviour and trial tables are consistent with one clock.
- **Findings recorded:**
  - **Major:** the paper says raw and processed data are on DANDI, but the pixel or SVD imaging, the MRI lesion volumes and all tracing counts are missing.
  - **Minor:** whole ROI traces are NaN in 11 sessions, with no description of why.
  - **Minor:** five M042 sessions have a `session_start_time` on a different date from their `session_description` date.
  - **About the paper:** Table S1 and the text disagree on one reward-rate p-value, and the data back the text. Two contrasts the text calls Rehab - Stroke are Rehab - Sham in the data.
- **Assumptions:** no outcome is marked `assumed`. Where the claims file gave two readings, the outcome says which one matched. The feature scaling before the matched-grasp distance is not in the paper, so I ran it with and without normalising; both give the same outcome.
- **Question for the paper's authors** (recorded as a `methods_unavailable` finding): please give the R model formulas, which are images missing from the text, and the feature scaling used for the matched-grasp distance.
- **Questions to a reader:** none.

## 3. Where the protocol was unclear or did not fit

1. It does not say what to do when the paper's method needs R (lme4, emmeans) and the entry is Python only. I used statsmodels with z tests and recorded this as a deviation on each outcome.
2. It does not say whether a substitute that the data force on you is a deviation or an assumption. Here the SVD components are absent, so the ridge model is fit to the 28 ROI traces. I recorded it as a deviation, not `assumed`, and fig4c's notes say this may explain the difference.
3. It has no rule for a claim that can be tested only in part. For fig3d, two of the three parts could run on ROIs but the auditory-cortex part could not, so I blocked it.
4. For `measured`, it only covers the case where several readings match. When none matched (fig4d), I recorded the first reading listed.
5. The clock-check recipe (decoding with shifted labels) fits this kind of data poorly. I used the response after real grasp onsets against onsets shifted by up to 4 s, plus the reward-after-grasp delay and the recording end times.

## 4. Runtime and failures

- The notebook takes about 21 minutes in a clean environment: 12 minutes streaming the files and 7 fitting the ridge models, with peak memory around 1.4 GB. It ran twice and passed both times with identical numbers.
- `runtime_minutes` in `entry.yaml` says 25 (I set it before the final run); the actual time was 21.
- `date -u` did not keep up with real time: a step I timed at 930 s moved the clock by about a minute. The last reading was 06:06.
- During development the helper hit a singular-matrix error in the mixed model and NaN ROI traces broke the ridge fit; both are fixed in `stroke.py`.
- Nothing failed in the final runs.

Files are in `entries/panzeri-2025/` and `attempts/`:
- `entries/panzeri-2025/reproduce_panzeri_2025.ipynb`
- `entries/panzeri-2025/stroke.py`
- `attempts/panzeri-2025-01.yaml`
