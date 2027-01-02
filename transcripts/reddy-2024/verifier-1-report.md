## A. Outcomes

30 claims are in the claims file: 29 tested, 1 blocked. My outcomes are 21 reproduced, 6 partially reproduced, 2 not reproduced and 1 blocked. "Six readings" means the O4 cluster readings on functional-space residuals.

| Claim | My outcome | Reason |
|---|---|---|
| s1-contralateral | reproduced | Contralateral S1 voxels: RH 1580, LH 2910, RF 1163, under all readings (cell 12). |
| s1-somatotopy | reproduced | Distance from the midline: foot 7.4 / 1.0 mm, hand 44.8 / 56.0 mm (center / peak, cell 14). |
| s2-activation | reproduced, fragile | RH 522/62, LH 102/293, RF 59/0 (left/right). Fails with MNI-space ACF smoothness (B1). |
| s2-somatotopy | reproduced, fragile | Foot \|x\| 33, hand 48–49. Same dependence (B1). |
| right-hand-fissure-cluster | reproduced, fragile | A separate 140-voxel cluster has 95 voxels within 10 mm of the midline. Lost at k = 170–177 (B1). |
| m1-contralateral | reproduced | RH 197, LH 1285, RF 1045 (cell 22). |
| m1-somatotopy | partially_reproduced | Foot is medial to hand. The RH M1 peak (y = -23) is behind the S1 peak (y = -14), so the anterior part fails. |
| thalamus-hands | reproduced | Pulvinar against VPL: RH 358 > 159, LH 247 > 204. See B8. |
| thalamus-foot-subthreshold | partially_reproduced | 113 of 401 left VPL voxels pass p < 0.005, but 80 thalamic voxels lie in a significant cluster. |
| thalamus-hand-medial-to-foot | reproduced | Hand \|x\| 14.5 / 14, foot 16.4 / 23. The center differs by only 2 mm. |
| cerebellum-hands | reproduced | All four hand and lobule combinations are active under both O6 readings. |
| cerebellum-foot | reproduced | Right I–IV 1725/845, VIIIb 390/300 (O6 a/b). |
| cerebellum-right-hand-contralateral | not_reproduced | 0 significant voxels under every reading. 54 pass p < 0.001 before clustering. |
| putamen-contralateral | reproduced, fragile | 128, 526 and 87 voxels. Partial with MNI-space ACF (B1). |
| putamen-somatotopy | reproduced, fragile | Foot z 9.5 / 11, hand z -1.9 / -2. Fails with MNI-space ACF (B1). |
| insula-foot-only | partially_reproduced | Foot has 53 posterior voxels, but RH has 52. The foot cluster is the same one as in S2. |
| whole-brain-medulla-hands | reproduced, weak | Ipsilateral 234 and 68 voxels. "Outside the cuneate nuclei" rests on 12 and 4 voxels of a proxy region (B5). |
| whole-brain-no-foot-brainstem | not_reproduced | 449 significant brainstem voxels; the criterion says any voxel fails. See B4. |
| brainstem-ipsilateral-clusters | partially_reproduced | RH 98% and LH 95% ipsilateral. Foot has 5 of 24 voxels ipsilateral, with center and peak on the left. |
| brainstem-nuclei | blocked (data_missing) | No nuclei labels in the archive. See B6. |
| brainstem-clusters-distinct | reproduced | RH and RF share 2 voxels (tolerance 0–2); the other pairs share 0. |
| brainstem-hand-foot-position | reproduced | Hand is lateral and inferior under both O7 readings. The foot cluster is on the wrong side, so this does not support the gracile interpretation. |
| paired-hands-whole-brain | reproduced, fragile | All seven regions in both directions. Partial with MNI-space ACF (B1). |
| paired-hands-brainstem | partially_reproduced | R-L: 113 voxels, all on the right. L-R also has 8 (lowest p 0.0029), so the absence fails. |
| tsnr-improvement | reproduced | All six differences are positive in 60 of 60 scans, corrected p ≤ 1e-96. |
| me-ica-degrees-of-freedom | reproduced | 213; 181, 170.75 and 190.5; median 32 rejected components. |
| optimal-echo-time | partially_reproduced | 5 of 6 regions in 45–66 ms; putamen is 39.7. Thalamus (45.4) and medulla (65.2) are close to the bounds. |
| subject-level-hand-lateralization | reproduced | sub-06 7/0 and 5/0, sub-10 5/0 and 5/4 (ipsi/contra, FDR a). FDR b agrees. sub-10 LH is marginal. |
| subject-level-no-foot-brainstem | reproduced, subject to B7 | Only one significant voxel in the right half of the mask, in sub-10. |
| subject-level-overlap | reproduced | Median shares 0.04 and 0.21, against 0 and 0 in the group. sub-10 has no overlap. |

## B. Problems

1. **[affects a conclusion] Smoothness space, cell 10 and `judge`.**
   - Neither the paper nor O4 says in which space the residuals were measured. The notebook runs both spaces but declares that MNI space "does not decide".
   - The cluster simulation runs on the 1 mm MNI grid, where resampling has already smoothed the maps. MNI-space residuals are therefore at least as defensible. They give k = 170–177 (ACF) or 86 (FWHM), against 46–64.
   - Outcomes that change under MNI ACF:
     - s2-activation, s2-somatotopy, right-hand-fissure-cluster and putamen-somatotopy become not reproduced.
     - putamen-contralateral, whole-brain-medulla-hands and paired-hands-whole-brain become partial.
     - insula-foot-only becomes not reproduced.
   - Under MNI FWHM, insula-foot-only becomes reproduced, and whole-brain-medulla-hands becomes partial with face neighbours.
   - If this counts as an open detail, these outcomes are not settled. They should at least be stated as conditional.

2. **[affects a conclusion] Undisclosed departure from M3, `bbr` and `subject`.**
   - The paper and M3 use `epi_reg` *with field map unwarping*. `bbr` is rigid only, and the notebook never says this step was dropped.
   - Cell 7 finds that the deposited images fit the anatomy best after a further -1 to -2 times the field-map shift (99th percentile about 3 voxels, 5 mm). Unwarping in the metadata direction (`j-`, which I confirmed in one sub-06 json) might supply part of that.
   - "As the paper did" (cell 8) is therefore not established for registration. Small-region results are most exposed: medulla, foot side, insula, thalamus.

3. **[affects a conclusion] T1-to-MNI registration is never checked in the output.** `subject` computes `t1_corr` and `t1_mni`, but no cell prints or plots them. ANTs replaces FNIRT (disclosed), and the paper inspected its registrations by eye.

4. **[affects a conclusion] Brainstem and cerebellum labels overlap, cell 46.**
   - I checked the atlases: 2715 voxels of the 50% brainstem also carry one of the tested SUIT lobule labels.
   - In cluster 6, 428 brainstem voxels plus 1311 lobule voxels exceed its size of 1463, so at least 276 are in both. All 428 could be.
   - All three clusters are centered in the cerebellum, which the criterion says to report apart. The literal outcome stands, but it may be cerebellar lobule I–IV activity. The "2 mm inside the edge" variant does not resolve this.

5. **[affects a conclusion] Proxy for "outside the cuneate nuclei", cell 44.** The front half of each mask slice is the author's own stand-in. It is anatomically reasonable but not labelled as an assumption. The left hand passes on 4 voxels.

6. **[does not affect a conclusion] brainstem-nuclei is blocked without explanation, cells 49–50.**
   - I checked the archive (1121 files). The only mask is the lower-medulla mask, with no nuclei, so the block is right as far as the dataset goes.
   - The notebook does not say which atlases were sought. The [Adil et al. atlas](https://scholars.duke.edu/publication/1481996) exists, but I could not confirm an openly downloadable MNI version.
   - Some evidence was available. The cell 48 figure puts most foot voxels at the front edge of the medulla (y about -35), whereas the gracile nucleus is at the back. The few right-sided foot voxels visible there lie beside the hand cluster.

7. **[affects a conclusion] Clusters are clipped to the mask, cell 67.** Significant voxels are intersected with the right half of the medulla mask before clustering. The sub-10 voxel (x = 2.1, t = 5.3) could belong to a larger cluster that leaves the mask under FDR reading (a). "No cluster" is therefore not fully shown.

8. **[does not affect a conclusion] thalamus-hands compares raw counts.** The pulvinar is almost six times larger than the VPL (4501 against 786 mm³). By share, the VPL is more active: about 40% against 15% for RH, and 53% against 12% for LH. The LH peak is also in the VPL. The criterion is met, but "more closely with the pulvinar" is weakly supported.

9. **[does not affect a conclusion] Few noise simulations.** There are 200 per seed, so k varies from 51 to 57. Five seeds agree on every claim judged with them.

10. **[does not affect a conclusion] `_mema1` is not validated against AFNI.** In my null simulation its false positive rate at p < 0.001 was 0.0013 without between-subject variance and 0.0022 with it. I cannot say whether 3dMEMA does the same.

11. **[does not affect a conclusion] Unsupported statement in cell 0.** The two "earlier full analyses", with counts moving up to 70% and m1-somatotopy changing outcome, are not in any output. That outcome should be treated as unstable.

12. **[does not affect a conclusion] subject-level-overlap uses only FDR reading (a).** The criterion names both, although (b) has no meaning outside the medulla. Because the group overlap is exactly 0, any overlap in the median subject passes.

**Checks that passed**
- `gls` gives 213 degrees of freedom, with null t SD 1.03.
- `randomise` had a family-wise error of 6 in 100 null runs.
- The Juelich OP1–OP4 and THOMAS VPL and pulvinar indices match their label files.
- The SPM and FSL response functions are equivalent.
- The task and motion regressors follow M2.
- I found no hard-coded results and no leakage. The clock check uses separate halves of each run.

**Claims file:** I found no misreading of the paper that changes an outcome. O4 omits the residual space (B1).

## C. What I could not check

- **Registration quality:** print `t1_corr` per subject and show T1 and functional overlays at the medulla.
- **Effect of the missing unwarping:** rerun the group maps with field map unwarping in the functional-to-T1 step.
- **Foot brainstem clusters:** count significant voxels in the brainstem that carry no SUIT label.
- **Right-sided foot voxels:** list MNI coordinates and t for all 24 significant voxels.
- **sub-10 foot voxel:** give the size of its cluster before masking.
- **Contralateral VIIIa/b:** give the largest cluster size among the 54 voxels above threshold.
- **Fragile claims:** list the size of each deciding cluster, to compare with k directly.
- **Agreement with AFNI, FSL and tedana:** no reference output was available. I did not rerun the notebook or download the dataset.
- **`docs/protocol.md` and `docs/archives/`:** neither was in the supplied materials, so I worked from your instructions.
