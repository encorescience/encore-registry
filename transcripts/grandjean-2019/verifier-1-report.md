## A. Outcomes

Where the criterion lists open readings, I count a claim as reproduced if one allowed reading meets it, and I name that reading. Where the claim depends on the registration, I also checked the five registration seeds in cell 67.

| Claim | My outcome | Reason |
|---|---|---|
| fig1c-targeting-specificity | blocked (data_missing) | The archive has no histology (see the note below the table). |
| fig1de-axons-in-projection-areas | blocked (data_missing) | Same. |
| fig1h-slice-fidelity | blocked (data_missing) | No slice recordings. |
| fig1k-drn-firing-increases | blocked (data_missing) | No in vivo electrophysiology. |
| figs8-waveform-types-recruited-alike | blocked (data_missing) | Same. |
| figs8-waveform-types-differ | blocked (data_missing) | Same. |
| figs8c-no-20hz-in-vivo | blocked (data_missing) | Same. |
| fmri-minimal-motion | not_reproduced | Cell 17 gives means of 0.0078 and 0.0084 mm (a), and 0.0026 and 0.0028 mm (b). The range is 0.013 to 0.029. Motion is smaller than the paper states, so "minimal" holds but the number does not. |
| figs9g-cbv-larger-than-bold | partially_reproduced | CBV is larger than BOLD in both measures, but every ratio in cell 27 is 3.25 to 3.80. None falls in 6.3 to 7.7 or 9 to 11. |
| figs9f-bold-same-pattern | partially_reproduced | Cell 31 finds about 5,300 significant negative isocortex voxels (7 mice). It finds no positive DRN voxel under either reading, and the mean DRN COPE is negative (-0.073). |
| fig2a-opposite-responses | reproduced | Cell 21, short M8a: DRN +0.105, mPFC -1.138. Long: +0.491 and -1.716. Traces move the right way in both. The short DRN COPE is weak: it is no larger than in eYFP mice (+0.101), and under M8b it is negative for 4 of 5 seeds. |
| fig2a-rebound-overshoot | reproduced, on the long protocol only | Long: back at baseline at 42 s, then a mean of +0.114%, positive under all five seeds. The short result (+0.048%) is close to guaranteed by the baseline window (problem 2). |
| fig2a-adaptation | reproduced, narrowly | Long, mPFC, reference (y): 2.52 to 1.76%, with the DRN kept. This is 2 of 24 rows, which are one reading under two baselines. The short protocol, which the claims file favours, misses. The decrease itself appears in all 24. |
| fig2b-cope-by-region | reproduced | Cell 33: median DRN +0.084 (scans) and +0.052 (mice), with 37 or 38 of 38 other regions negative. The DRN sign is fragile under M8b (-0.052 to +0.022 across seeds). |
| fig2c-voxelwise-map | partially_reproduced | Cell 35: the negative part holds in all four areas under every reading. No significant positive cluster exists anywhere. |
| figs9e-no-response-without-chr2 | partially_reproduced | On the notebook's own first seed, Str has adjusted p = 0.021, so the criterion fails. The other four seeds give 0.095 to 0.276, and leaving out sessions 573-1 and 573-3 gives 0.177. The effect is +0.044%. The criterion has no partial level, so this is my judgement; read strictly on seed 1 it is not_reproduced. |
| figs9e-laser-power | reproduced | Smallest adjusted p is 0.974 (one-way) and 0.459 (repeated measures). There are 5 mice, not 6. The response is more negative at 100% than at 33% in 29 of 39 regions, so this is weak evidence of absence. |
| fig2d-no-correlation-with-projections | reproduced | Density r = -0.116, p = 0.49. Energy r = 0.015, p = 0.93. |
| figs12f-htr1f-correlation | partially_reproduced | r = -0.556 and -0.586, both significant. Variance is 30.9% and 34.3%, against 47.3 to 57.9. |
| fig2e-htr2a-correlation | partially_reproduced | r = -0.703 and -0.717, both significant. Variance is 49.5% and 51.4%, more than twice the paper's 21.2%. |
| figs12e-htr2c-correlation | reproduced | r = +0.539, variance 29.1%, against 27.7 to 33.9. One of five seeds falls just outside (27.2 and 27.3%). |
| figs12bc-htr1a-htr1b-no-correlation | reproduced | Energy and density give p of 0.087 to 0.19. Intensity gives p = 0.015 for 5-HT1A, but the criterion lets the measure adopted for the other receptors decide. |
| receptors-better-than-projections | reproduced | Energy and density: all three receptors have absolute r of 0.54 to 0.72, against 0.116 or less for projections. The 1F > 2C > 2A order in the paper is not recovered; 2A is strongest here. |
| fig3b-cortical-suppression | blocked (data_missing) | No electrophysiology. |
| fig3cd-delta-most-affected | blocked (data_missing) | Same. |
| fig3e-delta-power-correlates-cope | blocked (data_missing) | Only the COPE half exists. |
| fig3f-burst-frequency-correlates-cope | blocked (data_missing) | Same. |
| figs10-delta-tracks-cbv | blocked (data_missing) | Only the CBV half exists. |
| fig4b-restraint-blunts-voxelwise | reproduced | Cell 55: one cluster of 9,328 voxels, p = 0.006, in isocortex (4,110) and subcortex (3,465). COPE there is -0.29 after restraint and -0.83 in controls. It holds under both readings, all variants and all seeds. |
| fig4c-restraint-blunts-regions | partially_reproduced | A majority shrink: 21 (a), 26 (b) and 33 (c) of 39. The DRN never does (adjusted p 0.33 to 0.70). Reading (a) is fragile: 0 of 39 under one seed and 0 of 39 without session 620-5. |
| fig4d-blunting-persists | partially_reproduced | mPFC is less negative after restraint in all three scans. The DRN is lower only in scan 1, under every mask and seed. |
| figs14-normalised-no-difference | blocked (other) | The control DRN divisor is -0.002 (p = 0.98), so the ratio has no meaning. Applied literally, the criterion gives not_reproduced (37 of 38 significant). See problem 4. |
| fig5b-fluoxetine-voxelwise | reproduced, reading (a) | One cluster, p = 0.004, with voxels in mPFC 48, Cg 186, Amy 31, Cpu 383 and Ect/Ent/PRh 62. It holds in all five seeds. Reading (b) finds nothing, but it drops the within-session correction (problem 5). |
| fig5c-fluoxetine-regions | reproduced, reading (c) only | (c): mPFC 0.005, Cg 0.003, Amy 0.020, Cpu 0.005. (a) and (b) give no significant region of 39. Reading (c) treats two differences that share one scan 1 as independent, so the support is weak. |

**Archive check for the blocked claims.** I queried snapshot 1.1.3 directly. It has 597 files: CBV, BOLD and T2w images with sidecars, events files and top-level metadata. There is no histology, electrophysiology or ROI mask, so no part of the 12 data_missing claims can be tested. The notebook's group selections agree with `participants.tsv`.

## B. Problems

1. **[affects a conclusion] The DRN mask is probably about one slice too far forward** (`register_ccf`, cells 11, 15, 21).
   - The template shows a dark midline track in slice 0, which looks like the fibre. Supplementary Figure 9a and 9b put the fibre tip at the DRN. The atlas puts the DRN in slices 1 and 2.
   - The long-protocol map has its clearest midline positive focus in slice 0.
   - Mutual information barely separates the starts (0.358 against 0.351 and 0.349), which place the DRN from slice 1.2 to 1.8.
   - The notebook tests a shift of one slice each way but not slice 0 alone, and it never uses the fibre track as a landmark.
   - This bears on every DRN statement: fig2a, fig2b, fig4c, fig4d and figs14. The one-slice-back mask does not change fig4c or fig4d. Fig2c is less exposed, as no positive voxel cluster reached t > 2.5 in the smoothed maps.

2. **[affects a conclusion] The short-protocol rebound test is nearly circular** (cell 23, and the criterion in the claims file).
   - Blocks are 60 s apart. The 20 s baseline before blocks 2 to 6 is therefore 40 to 60 s after the previous onset, the same window in which the "overshoot" is measured (46 to 60 s).
   - I ran the same calculation on a synthetic response that only decreases and recovers, with no overshoot. It "returned to baseline" at 48 to 52 s with a positive mean of +0.007 to +0.037%.
   - Only the long protocol tests this claim. No variability is given for either value.

3. **[affects a conclusion] The model misses the timing of the DRN response** (cell 21).
   - The DRN trace peaks 26 s after light onset, while the model is at 90% or more of its peak from 8 to 18 s. A clear trace rise (+1.54% short, +2.26% long) therefore becomes a COPE of only +0.105 or +0.491.
   - The model follows M3, so this is not an error. It does mean the null DRN results in fig4c, fig4d and figs14 are partly about the model. The control trace peaks at +1.18% and restraint at +0.83%, which is the paper's direction, and this is not tested.

4. **[affects a conclusion] figs14 was marked blocked after its result was seen** (cells 0, 61).
   - The criterion can be computed and fails. I agree the ratio is uninterpretable, but the literal result should be stated beside the status.
   - The test also treats the group divisor as a known constant, so its p-values ignore the divisor's error.
   - Dividing by each animal's own DRN COPE gives 0 of 38, with divisors of mixed sign. That is not support for the claim.

5. **[affects a conclusion] Reading (b) of M6 does not fit the paper for fluoxetine** (claims file; `scan_rows`, cell 63).
   - The Methods say fluoxetine was tested "using a within-session correction to account for the inter-animal variability". Reading (b) has no session term, so differences between animals stay in the error.
   - In my synthetic null with strong session effects, this contrast gave 0 of 60 false positives, so it is conservative. The restraint contrast gave 11 of 60 at a nominal 5%, so it is too liberal.
   - For fig5b, reading (a) should carry the weight. For fig4b, reading (a) and the whole-session permutation agree with (b), so nothing changes there.

6. **[affects a conclusion] The eYFP result depends on the registration seed** (cells 37, 67). One region passes under the first seed and none under the other four. A rule for combining seeds was needed in advance.

7. **[affects a conclusion] fig4c reading (a) is unstable** (cells 57, 67). Many adjusted p-values sit at exactly 0.045, so small changes move about 20 regions together. Reading (b) is steadier (20 to 33 of 39 across seeds).

8. **[does not affect a conclusion] Sessions are counted as subjects.** M8a is 9 sessions from 5 mice, and fluoxetine is 9 sessions from 6 mice. The notebook says so and shows by-mouse variants. Fig2c and fig5b hold by mouse. Fig5c reading (a) weakens further (0.164 to 0.211).

9. **[does not affect a conclusion] The motion radius is open and only bracketed** (cell 17). With 10 mm the mean is 0.012, and with 50 mm it is 0.045. A radius of about 20 mm would match 0.021, but nothing in the paper supports one.

10. **[does not affect a conclusion] A DRN-only cluster could not have passed the cluster test** (cell 35). Critical sizes for the increase are 159 to 3,317 voxels, and the DRN has 19. This is moot here, as the largest positive cluster was 0 or 1 voxel.

11. **[does not affect a conclusion] The 5-HT2A and 5-HT1B correlations use 36 regions, not 38, for energy and density** (cell 41). The two missing regions are not named.

12. **[does not affect a conclusion] ANTs replaces FLIRT and FNIRT, and a Gaussian replaces 3dBlurToFWHM.** Both are stated. The unsmoothed variant of fig2c agrees.

**Helper checks.** On synthetic input these behaved correctly: `realign`, `framewise`, `smooth`, `resampler`, `fit_glm`, `_t_maker` (matches explicit least squares to 2e-7), `group_orders` and `fdr`. I found no hard-coded results and no unit errors. No analysis involves a training and test split.

**Claims file.** Apart from problems 2 and 5, I found no misreading of the article text or supplement. Its note that the Supplementary Figure 9g traces peak near -1.35% and -0.3% is right. That implies a ratio of about 4.5, closer to the notebook's 3.3 to 3.8 than to seven.

## C. What I could not check

- **DRN position.** A per-session overlay of the fibre track on the atlas DRN, and DRN results for slice 0 alone, would settle problem 1.
- **DRN voxels in the group tests.** `usable` drops any voxel without signal in any scan. Printing how many of the 19 DRN voxels remain would show whether "DRN: 0" means tested and null, or not tested.
- **DRN blunting without the model.** Per-animal DRN trace peaks for restraint and control, with a test, would show whether the fig4c DRN result comes from the response model.
- **Rebound size.** A per-mouse value for the long protocol, with its spread and a baseline taken before the first block, is needed.
- **Seed stability of the readings that decide.** Cell 67 repeats fig5c under (a) and (b) but not (c), the only reading that passes. It also leaves out reading (b) of fig4b and fig5b.
- **Figures 2 to 5.** The article PDF is not under `paper/`. I could not confirm the starred regions in Figures 4c and 5c, or the scale-bar reading of Figure 2a.
- **BROCCOLI defaults.** I did not check the t > 2.5 threshold, the one-sided tests or the response function against its source code.
- **`docs/protocol.md` and `docs/archives/`.** Neither is in the directory. I applied the rules in your message and the claims file, so the "one reading suffices" rule above is my assumption.
