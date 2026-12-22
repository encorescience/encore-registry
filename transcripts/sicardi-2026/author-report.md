I've done steps 1 to 5 of the Author section, locked, checked and run the entry, and built the verifier's handover (step 6). The `all` run passed with 0 check errors and no errors in the notebook, which took 37.3 minutes. The conclusions match the executed copy. Nothing is committed.

## 1. Outcomes

| claim | outcome |
|---|---|
| fmri-dataset-link | partially reproduced: 12 mice, not 13; runs, frames, TR and atlas alignment all hold |
| atlas-24-nuclei | partially reproduced: all 24 Table 1 nuclei are there, plus the zona incerta (25 structures); the ME, MnPO, SuM and VOLT have one midline label each |
| fig8b-excluded-nuclei | partially reproduced: 5 of the 6 excluded nuclei have fewer than 6 voxels (the ME has 6), but the SO, PMv, PMd and MnPO, which the paper keeps, are also below 6 |
| fc-no-sex-difference | reproduced: smallest corrected p 0.675 |
| fig8cd-significant-connections | reproduced under reading (b); under reading (a) Figure 8d has no significant pair, because the smallest p possible with 12 mice is too large |
| fc-arh-vmh | reproduced |
| fc-subiculum-mpoa | not reproduced: smallest corrected p 0.026, against the 0.01 threshold |
| fc-lha-dmh | not reproduced: mean z 0.027 |
| fli-no-lateralization | reproduced |
| figs3-known-networks | reproduced; seed sensitive (one seed finds 3 networks, not 4) |
| fig8a-novel-hypothalamic-components | reproduced, but the matching components hold only 1 to 3 LPO voxels |
| ica-no-sex-difference | not reproduced: 4 of 60 component-directions pass (TFCE, corrected within each component); the same outcome under all five seeds |
| fig4-7-wdsc and 21 volume, diffusion, tractography and MRS claims | blocked, `data_missing` (the paper says these data are available on request) |

All the fMRI outcomes are marked `assumed: true`. The ICA claims use a Python stand-in for FSL Melodic and dual regression, because FSL can't be installed in the pip-locked environment.

## 2. Dataset, assumptions and questions

**Dataset findings:**
- **Mouse count (major):** the files hold 12 mice, 7 named female and 5 male. The archive says 13 (6 male, 7 female) and Table S5 says 12 (6 and 6).
- **Motion tables (minor):** their 24 columns have no stated units or definitions.
- **Missing preprocessing (minor):** the series are RABIES outputs before confound correction. The masks and framewise displacement the paper used are not deposited, so I redid the cleaning.
- **Strain (minor):** the data descriptor says C57BL/6N; the paper says C57BL/6J.

**Checks that passed:** no recording is deposited twice; the motion tables share the clock of the series (motion and signal change peak together at lag 0 in all 24 runs); the atlas aligns within one functional voxel.

**Finding about the paper:** the deposited segmentation (EBRAINS:2SN7-JH7) adds the zona incerta and names the LA labels "lateral_amygdlaloid". The DSURQE atlas lacks the VTA, substantia nigra and olfactory peduncle that Table 1 lists.

**The paper should be listed on EBRAINS:2SN7-JH7 and EBRAINS:BCZD-T18.** Both were deposited by its authors for this paper. I used 2SN7-JH7 and listed it under `inputs`.

**Assumptions:**
- HypoAtlas labels replace DSURQE labels where they overlap.
- The CSF regressor is the mean over the DSURQE ventricles.
- Framewise displacement is computed from the rigid motion parameters. Censoring at 0.05 mm, taken from the Reporting Summary's "Volume censoring" entry, removed 2 frames.
- In the ICA stand-in, maps are scaled to z by their spatial spread, and a Gaussian mixture stands in for Melodic's mixture model.

**Questions for the paper's authors** (one `methods_unavailable` finding):
1. How was the atlas resampled to the fMRI grid?
2. How were the HypoAtlas and DSURQE labels merged?
3. Which CSF mask and which framewise displacement were used?
4. What were the z values compared with in the one-group tests of Figure 8c and 8d?
5. Was dual regression corrected across the 30 components?

I asked a reader nothing.

## 3. Where the protocol was unclear or didn't fit
1. **Outside data without a DOI:** step 1.4 asks for a DOI or a repository at a commit. DSURQE has neither, so I pinned its two files by SHA-256 and the helper refuses any other content.
2. **The authors' atlas deposits:** they are the paper's own datasets but the claims file treats them as outside inputs, and the protocol doesn't say whether they go under `datasets` or `inputs`. I put them under `inputs` and named them in this report.
3. **Seeds for a shared computation:** the protocol gives each claim its own seed, but one group ICA serves three claims. I used the seed of fig8a-novel-hypothalamic-components and recorded it as a deviation.
4. **Required software that can't be installed:** for FSL, `not_runnable` would apply to the exact method, but a substitute was feasible. I tested with the substitute and recorded it as a deviation.
5. **Clock check for resting-state data:** the protocol's examples need a task. I used framewise displacement against DVARS at shifted lags.
6. **Runtime:** "aim for under ten minutes" can't be met. Streaming the 3.3 GB takes about 7 minutes and the exhaustive permutation tests most of the rest, giving 37 minutes, within the 60-minute limit.
7. **Partial clause:** fig8b's partial clause covers only the excluded half. I applied it as written and said in the notes that the retained half fails.

## 4. Runtime and failures
The run took about 2 h 20 min (18:48 to 21:08 UTC). Each full notebook run took 37 minutes, with peak memory 7.2 GB. Nothing failed. The only fetch that failed was an early attempt at DSURQE paths that turned out to be wrong; I found the correct ones and used those.
