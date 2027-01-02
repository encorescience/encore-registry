The attempt on Epp et al. 2025 is finished: **36 claims reproduced, 19 partially reproduced, 8 not reproduced, none blocked**. `check` gives 0 errors, both notebooks ran through, and the handover is built. Nothing is committed.

**Before you commit:**
- **Two Result texts are newer than the executed copy.** After the last run I corrected rounded numbers in `figs6-replication-discordant` and `figs6-replication-pls`, plus the matching text in the record. Code cells are identical and no outcome changed. The local executed copy still shows the old wording, and the next `run` will execute everything again.
- **Stage by name:** only `entries/epp-2025/` and `attempts/epp-2025-01.yaml` are mine. `git status` also listed `.bashrc`, `.mcp.json`, `.vscode`, `scripts` and similar. I didn't create these; most look like sandbox placeholders.

## 1. Outcome per claim

| Outcome | Claims |
|---|---|
| **Reproduced (36)** | table1-gm-baseline-values, fig2b-calc-positive-canonical, fig2b-calc-negative-near-zero, fig2c-native-calc-positive, tables1-oef-falls-calc-positive, figs2c-calc-rest-negative-none, figs2-pls-other-contrasts, figs2g-mem-positive, figs2g-mem-negative-none, figs2f-mem-positive-in-dmn, figs3a-cbf-peak-range, figs3b-negative-cbf-pattern-pet, figs3b-cbf-decreases-more-localized, figs3e-cbf-stable-6min, fig3c-discordant-share-dmn, fig3c-no-spatial-preference, abstract-forty-percent-discordant, fig3d-discordant-small-cbf, figs6-replication-small-cbf, figs6-replication-pls, figs7-davis-parameters, figs7-davis-discordant, fig3b-positive-voxels-above-unity, fig4b-concordant-only-canonical, fig4b-discordant-only-not-canonical, fig4b-mixed-voxels-cbf, fig4c-baseline-oef-order, fig5a-baseline-correlations, fig5-baseline-regression-concordant, fig5-baseline-regression-discordant, fig5-baseline-oef-dominates, fig5-discordant-lower-baseline-cmro2, fig5c-external-venous-density, fig5d-cmro2-cbf-correlation, fig5d-cmro2-oef-correlation, fig5d-cmro2-cbv-correlation |
| **Partially reproduced (19)** | fig2a-pls-first-latent-variable, fig2c-native-calc-negative-none, fig2d-cmro2-in-clusters (seed-sensitive), fig2d-auditory-clusters-opposed (seed-sensitive), figs2c-calc-rest-positive, figs5-semiquantitative-calc-negative, figs2h-conjunction-voxels, figs3c-oef-homogeneity-pet, figs3d-bold-stable-3min, fig3c-discordant-shares-calc, fig3c-no-amplitude-preference, figs4-discordant-shares-other-contrasts, fig3d-concordant-n-ratios, figs6-replication-n-ratios, figs8-control-masks, fig4b-mixed-voxels-cmro2-rises, fig5b-baseline-differences, fig5-task-regression-concordant, fig5-task-regression-discordant |
| **Not reproduced (8)** | fig2c-no-negative-cbv-t2star, fig2d-cluster-counts, figs1-glm-masks-confirm, figs6-replication-discordant, fig4a-voxel-classes, fig4b-voxel-class-location, fig5a-task-involved-shares, fig5c-external-qsm |

- **Headline claim:** it holds. 37.4% of voxels are discordant overall (paper: about 40%). By sign, the shares are 23.9% of positive and 61.6% of negative voxels (paper: 31% and 66%).
- **Replication study:** 34% of positive and 52% of negative voxels are discordant (paper: 40% and 40%).
- **Closest call:** `figs6-replication-n-ratios`. With the code's baseline, the negative ratio is 1.31 by voxels, inside the 1.32 limit. It is 1.46 by medians, which is outside. I recorded partial; the by-voxel reading alone would give reproduced.

## 2. Dataset, assumptions and questions

**Dataset problems (25 findings are recorded in total, including the paper questions below):**
- **Critical:**
  - The replication R2' files hold the CALC blood-flow map.
  - Two OEF files (sub-r074 control, sub-r073 calc) hold another map.
  - sub-p029's uncorrected CALC CMRO2 is the CTRL map.
- **Major:**
  - The sub-p051 MNI BOLD is truncated, and the sub-r076 BOLD and sub-r079 T1w cannot be read.
  - Stored first-level maps have no negative values, and four do not match their subject.
  - Files are missing: the sub-p067 BOLD, sub-p028 events, 17 grey-matter maps and all confounds.
  - Three control-study runs are half length, and sub-dp021 has no localizer.
  - sub-p031 has the same M0 for control and rest.
- **Minor:** the pCASL volume order, and events files that omit CTRL and share one block order although the paper says "random".

**Assumptions:** eight claims rest on a stated assumption: figs3b-negative-cbf-pattern-pet, figs3c, figs3e, fig4a, fig4b-voxel-class-location, fig4b-concordant-only, fig4b-mixed-voxels-cbf and fig4c.

**Questions for the paper's authors:**
- How can CBV reach P < 0.001 with 10 subjects? The smallest possible P is 0.002.
- Is the CBF correction 25%, or division by 0.75?
- How were the Fig. 4 voxels selected, and why do the 87% and 16% sum to more than 100%?
- How were clusters joined by eye, and are the size limits voxels or mm³?
- What family-wise error level was used for Fig. S1?
- How were the PET comparisons and Figs. S3d and S3e made?
- Why are the Fig. 5 limits and the 60% limit in the code but not in the text?
- Is it T2' or T2*? Which is right where S5 and S1 differ, and what does the CBF mark in Table S1 mean?

**Questions to a reader:** none.

## 3. Protocol and tool points

1. **`check` can hang.** Its `LONG_LITERAL` pattern backtracks exponentially on a list of about 40 two-digit integers. This cost about 2.5 hours. I wrote the list as ranges and left the tool alone.
2. **There is no rule for randomness that cannot be seeded.** The ANTs registration differs between runs, even with a fixed seed and one thread. I gave rounded values and stated this as a deviation.
3. **Results are written before the run that prints them.** With point 2, the text can miss the executed values, and correcting it makes the run stale. I corrected the text and disclosed it above.
4. **Some criteria leave cases open.** Examples are only OEF failing in `fig2c-native-calc-negative-none`, and the positive part holding while the comparison fails in `figs2c-calc-rest-positive`. I recorded partial.
5. **"Under one reading" is unclear.** It does not say whether it covers partial outcomes, or the choice of PLS baseline for clusters. I ran every reading and reported the spread.

## 4. Runtime and failures

- **Final run:** 22 min 50 s in total, with 1,110 s for the main notebook and 252 s for the control study.
- **Failures:** apart from the `check` hang, a scratch-folder `rm` was denied. I did not retry it and did not need it.
- **Plots:** I viewed them all after the 01:10 run, and again as small contact sheets after the final one. I saw no problems.
