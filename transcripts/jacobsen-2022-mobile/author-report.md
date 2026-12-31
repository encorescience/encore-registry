The attempt is finished and ready for verification. Of 30 claims, 17 reproduced, 10 partially reproduced, 2 did not reproduce and 1 is blocked. The clean run passed, `entry.py check` gives 0 errors, and the handover package is in `executed/jacobsen-2022-mobile/handover/`. I haven't committed anything.

The paper's central result, a stronger beta decrease after heel strike on uneven terrain, reproduces with the gait events as deposited. **It is no longer significant once the gait clocks of two recordings are corrected** (smallest p 0.087).

## 1. Outcomes

| Claim | Outcome | Main numbers (paper in brackets) |
|---|---|---|
| terrain-difficulty-rating | reproduced | medians 2 and 1, T = 171 (same) |
| stride-time-terrain | reproduced | eta² 0.830, d −2.14 (0.85, −2.32) |
| stride-time-task | partial | eta² 0.532, d −1.03 (0.60, −1.19) |
| stride-time-no-interaction | reproduced | p = 0.25 |
| stride-variability-terrain | partial | eta² 0.374, d −0.75 (0.47, −0.95) |
| stride-variability-no-task-effect | reproduced | p = 0.17 |
| stride-variability-no-interaction | reproduced | p = 0.77 |
| gait-detection-accuracy | blocked, `data_missing` | no motion capture is shared |
| gait-cycles-detected | reproduced | 211 per condition (209) |
| eeg-preprocessing-yield | partial | 6 of 7 values fit; 4.3 channels removed (2) |
| gpm-cz-pattern-all-conditions | reproduced | all signs hold in all four conditions |
| gpm-terrain-effect | reproduced | p = 0.008 |
| gpm-terrain-cluster | reproduced, seed-sensitive | d = 1.31 (1.22) |
| gpm-no-task-effect | reproduced | p = 0.15 |
| gpm-no-interaction | reproduced | p = 0.26 |
| gpm-modulation-greater-uneven | reproduced | alpha and beta both larger |
| terrain-cluster-topography | not reproduced | largest at I1, Cz second |
| terrain-cluster-sources | partial, assumed | lingual gyrus yes, sensorimotor no |
| footprint-features-decrease | reproduced | all five fall |
| footprint-distance | partial | 2.11 (2.94) |
| ersp-cz-power-decreases | not reproduced | 2 of 6 values below 0 dB |
| ersp-double-support-broadband-reduced | reproduced | 2.02 to 0.43 dB |
| ersp-beta-topography | partial | 3 of 4 parts; lowest at Cz, not parietal |
| ersp-beta-sources | partial, assumed | temporal and occipital fall; parietal not highest |
| gpm-cz-artifact-attenuation-pattern | reproduced | beta reverses |
| gpm-cz-spectra-high-frequency-reduction | partial, assumed | low-band reduction is 16% of the high-band one (limit 10%) |
| gpm-beta-topography | partial, assumed | largest at Oz outside the neck |
| gpm-beta-sources | reproduced | occipital 82 to 19 |
| supp-pipeline-comparison | partial, seed-sensitive | order holds, 4 of 10 values fit |
| supp-dipolar-clustering-similar | reproduced, seed-sensitive | +0.071 and +0.006 dB |

## 2. Dataset, assumptions and questions

**Dataset findings**
- **Repeated recordings (critical):** in 1.0.2, sub-005 = sub-007, sub-006 = sub-008 and sub-009 = sub-013, so it holds 16 people, not 19. The authors' own stride-time file has the same repeats.
- **Wrong gait clock (critical):** gait events are 0.6 to 0.9 s late in sub-011, and drift from 4.7 to 1.1 s late in sub-017.
- **Major:**
  - The EEG file of sub-019 stops at 810 of 3555 s.
  - sub-018 has 73 channels where 67 are described, and its gait event names are undocumented.
  - Many strides in sub-006 and sub-008 have missing or misordered events.
- **Minor:** the ratings and shoe-sensor signals are not in the dataset, and the `trial_type` column is empty.

**Paper and code findings**
- **Task effect:** with the released code's settings, the task effect the paper reports as absent is significant (p = 0.02 on the main sample, 0.017 on the paper's 19 folders).
- **Averaging:** the code averages rejected strides as zeros, which lowers the power values.

**Assumptions**
- **Sample:** main results use distinct recordings only, 16 for behaviour and 15 for EEG. Variants use 19 different people (four recordings from snapshot 1.0.0) and the paper's 19 folders.
- **Undefined terms:** four outcomes rest on the claims file's own rules for terms the paper leaves undefined, and are marked `assumed`.
- **Software:** Python substitutes replace the MATLAB tools, for example Picard for AMICA.

**Questions for the paper's authors** (in the record)
- Which gait clocks were used for sub-011 and sub-017?
- Did the printed cluster come from 19 means or 38 pairs?
- Do the published spectra include the zero rows?
- Did the released code find the task cluster on the published snapshot?
- What measures lie behind "negligible", sensorimotor activity, persisting parietal activity and "not fully diminished"?
- How do the footprint features combine, and what were the clustering settings?

I asked a reader no questions.

## 3. Where the protocol was unclear

1. **Duplicates the paper itself counted.** It doesn't say which sample is the main one. I used distinct recordings and showed the paper's 19 folders as a variant.
2. **Restoring recordings from an earlier snapshot.** Not covered. I used 1.0.0 for variants only and listed it under `inputs`.
3. **Two versions in `entry.yaml`.** The check fails if `related` also lists 1.0.0, so I left it out.
4. **Who sets a claim's `data` field.** I set four: `elsewhere` for the ratings, `with_inputs` for the three source claims. Nothing else in the claims file changed.
5. **GitHub as "another public archive".** Not stated. I treated the tagged repository as one.
6. **A criterion tied to stored events that are on the wrong clock.** I kept the stored events as the main result and showed the correction as a variant.
7. **Seeds for a step many claims share.** Channel rejection uses the seed of `gpm-cz-pattern-all-conditions` for all EEG claims. For the two pipeline claims, only the clustering was repeated under five seeds.
8. **Header table and blind verification.** The handover strips conclusions but not the header. My first header listed outcomes, so I changed it to tested or blocked and ran again.

## 4. Runtime and failures

- The final run took 52 minutes (the limit is 60), and the first took 53. Their results were identical. A slower machine could come close to the limit.
- No claim was blocked for time, and no run failed. The attempt record failed the check twice while I was writing it (invalid YAML, then the version mismatch in point 3); both are fixed.
- `git status` also lists empty placeholders such as `.bashrc`, `.mcp.json` and `scripts`. The sandbox creates these, so the workflow should not commit them.
