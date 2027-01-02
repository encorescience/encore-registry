The round-1 revision of `epp-2025-01` is finished and recorded under `verifications`. The final `python tools/entry.py all entries/epp-2025` passed both notebooks (42 and 11 minutes) with no check errors. The results are the same as in the run before it. Nothing is committed or pushed.

## Outcomes
The count went from 36 reproduced, 19 partial and 8 not reproduced to **38, 20 and 5**.

| Claim | Before | Now |
|---|---|---|
| `fig3c-discordant-shares-calc` | partial | reproduced |
| `fig3c-no-amplitude-preference` | partial | reproduced |
| `figs4-discordant-shares-other-contrasts` | partial | reproduced |
| `figs8-control-masks` | partial | reproduced |
| `fig4a-voxel-classes` | not | reproduced |
| `fig5a-task-involved-shares` | not | reproduced |
| `fig4b-voxel-class-location` | not | partial |
| `fig5c-external-qsm` | not | partial |
| `fig4b-mixed-voxels-cbf` | reproduced | partial |
| `fig5d-cmro2-cbf-correlation` | reproduced | partial |
| `fig5d-cmro2-cbv-correlation` | reproduced | partial |
| `fig5d-cmro2-oef-correlation` | reproduced | not |

- **Main cause:** in 38 of 39 main-study subjects, the stored semi-quantitative maps do not follow from the deposited BOLD. I now compute these maps from the deposited BOLD with the paper's equations.
- **How firm this is:** the choice decides 11 outcomes, all marked `assumed`. I made it with both sets of results in view, and the record says so. The paper's printed voxel counts fit the computed maps, but its three Fig. 5d correlations fit only the stored ones. Both versions are shown.
- **Verifier's view:** the verifier agreed with 60 of the 63 reviewed outcomes. I changed two of the other three (`fig4a-voxel-classes`, `fig4b-voxel-class-location`). I kept `fig2d-auditory-clusters-opposed` as partial and recorded the disagreement.
- **Seed:** `figs6-replication-n-ratios` and `fig5b-baseline-differences` are now marked `seed_sensitive`.

## Added or corrected
- **First-level model:** it is now compared with nilearn's, and variants add sub-p067 from its raw data.
- **Control study:** it now has a grey matter mask, CSF and white matter regressors, and the paper's 100 s filter. The CALC-positive amplitude reaches at most 0.53%, still below tolerance, so that claim stays partial.
- **Registrations:** seeds are fixed, so they repeat exactly.
- **Findings:** two are new, at the end of the list: the stored-map mismatch, and a question to the authors about it. Four existing ones were updated.
- **Plots:** I looked at every plot I added or changed, and fixed two legends and one histogram's bins.

## Not done
- **Distortion correction** was not added to the control study.
- **Outside inputs:** only the vein atlas (VENAT) is checked against a checksum. The Shulman, Hyder and Glasser inputs and the code repository were not independently re-checked.
- **Question file:** none was written, because the verifier found no misreading in the claims file.
- **Denied command:** one command to read a saved tool log was denied, and I did not retry it. No result depends on it.

`git status` also lists untracked names such as `.bashrc`, `.mcp.json` and `scripts`. The ones I checked are sandbox placeholders, not files of mine, so the workflow should stage only the six modified files by name.
