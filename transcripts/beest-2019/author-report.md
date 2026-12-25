I finished steps 1 to 5 and ran the handover (step 6). The handover files are in `executed/beest-2019/handover/`. The entry passes `tools/entry.py check` with 0 errors, and its last `all` run passed in 11.7 min. Nothing is committed.

## 1. Outcomes (30 claims)

| Claim | Outcome |
|---|---|
| fig1b-prf-model-fit | reproduced: r = 0.9888 on the one deposited session |
| fig1d-prf-size-range | reproduced: 1st to 99th percentile 44 to 119 deg, one session |
| fig1fg-smallest-at-focea | reproduced: minimum at azimuth +5, elevation +20, from the deposited bins |
| fig1hi-prf-size-linear-in-r-eccentricity | partially reproduced: mean slope 0.781, but per-pixel r2 is 0.782 and 0.838 by side, so one side is below 0.81 |
| fig1jk-cmf-vertical-meridian | reproduced |
| fig2c-ephys-weak-slope | reproduced: 1794 sites, slope 0.0380, r2 0.0088 |
| fig2c-rf-size-below-30 | reproduced |
| fig2d-layers-similar-slopes | not reproduced under the criterion's sites (r2 > 0.33); see the question below |
| figs5a-2p-cell-rf-size-flat | reproduced |
| fig4c-cmf-azimuth-elevation | partially reproduced: peripheral CMF is 0.013, outside 0.009 to 0.011 |
| fig4e-scatter-increases-with-eccentricity | reproduced under reading (b) |
| binocular-scatter-no-difference | reproduced |
| fig4h-scatter-analysis-slope | reproduced under reading (b): 0.2735; the code's hull-centroid reading gives 0.217 |
| fig4i-cell-number-not-related | not reproduced: p < 0.05 in M1 and M3 |
| fig5c-raw-image-slope-approaches-widefield | reproduced |
| fig5d-raw-intercept-matches-widefield | partially reproduced: the 100 um intercept is 36.9, not below 36 |
| figs6-neuropil-scatter-steeper | reproduced |
| fig6c-higher-area-rf-size | reproduced: LM 0.182, AL 0.244 |
| fig1d-small-prf-region, fig1-minimum-fit-location, figs3a, figs3b, figs4 | blocked: data_missing |
| fig7 (2 claims), fig8b, fig8d (2), figs8, fig8e | blocked: data_missing |

## 2. Dataset

- **Version:** v1 is the only one published (EBRAINS lists a single version), so it is both the newest and the one the paper's DOI points to.
- **Contents:** derived data plus the authors' figure code. Inputs: none; the deposited `Code/` was read in place of the GitHub copy.
- **Findings:**
  - Major: the behaviour and eye-tracking data of Figs. 7 and 8 are not in the dataset, although the paper says all data are at this DOI.
  - Major: wide-field data are bins and stored regressions only, with pixels for one session and one hemisphere. The pooled pixel arrays the figure code loads (`MegaA`, `MegaE`, `MegaP`) are missing, and there are no area maps.
  - Minor: the elevation-bin counts `eN` are copies of the azimuth counts `aN` in all 22 hemispheres.
  - Minor: in the ephys table, five MouseIDs carry two animal names and two names carry two IDs.
  - Minor: the higher-area table has no mouse column, and the cell file has no r2 or BVI.
- **Paper-side findings:**
  - The Fig. 2d code uses r2 > 0.3 where the Methods say 0.33.
  - The Fig. 2c code drops sites with eccentricity above 50 deg, a step the Methods do not state. The slope depends on it (0.038 with it, 0.006 without).
  - The Fig. 4e code's null distribution has only 3 draws.
- **Assumptions:** none recorded. Every outcome either holds under all readings or names the reading it holds under.
- **Questions for the paper's authors:** none filed.
- **Question to a reader** (`questions/beest-2019.yaml`, fig2d): should the claim use the Fig. 2d selection (r2 > 0.3)? With it, the paper's counts (1003, 337, 452), slopes and ANCOVA (F(2,1786) = 3.00, p = 0.0502) come out exactly, and both parts of the criterion hold.

## 3. Where the protocol was unclear or did not fit

1. **Results that exist only as the authors' stored outputs** (21 of 22 hemisphere regressions, the binned CMF). "Compute every result from the data" does not say whether reading these from the dataset is allowed. I used them, recomputed the one hemisphere that has pixels (it matches exactly), and recorded it as a deviation.
2. **The clock check (step 2) does not apply:** no file holds time series. I said so in the notebook and the README.
3. **V1 is not delineated in the dataset.** I approximated it from field sign without the Garrett et al. steps and stated this. The result is the same pixel over all pixels.
4. **No partial rule in several criteria** (fig2d, fig5d). Where part of a criterion held, I used `partially_reproduced` from the protocol's general definition.
5. **Readings that cannot be run here** (rotation, 5 deg bins, binned-surface r2, every-pixel windows). The protocol does not say how to record a reading that cannot be run. I listed each as a deviation; for windows at every pixel I used a denser grid as a stand-in.
6. **The data proxy answers no HEAD requests and the KG listing sometimes returns 500**, so `fsspec.open` cannot list files. The listing uses `requests` with retries; the files stream through `fsspec`.
7. **MATLAB tables (MCOS) need mat-io, which only opens paths.** I gave it an in-memory `open`, so nothing goes to disk.

## 4. Runtime and failures

- The notebook takes 11.6 min with a peak of 3.4 GB; the wide-field refit is 3.5 min of that.
- I ran the entry three times in all: once in a dev environment and twice with `entry.py all`. The session ran from 18:44 to about 20:07 UTC.
- The only failures were transient proxy 500s, handled by retries.
- Untracked files I did not create (`.bashrc`, `.idea`, `scripts` and others) appeared in the working tree; I left them alone.
