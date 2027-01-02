# Verifier report, round 2

`docs/protocol.md` was again not in my materials, so I worked from your instructions. I did not rerun the notebook or download the data. Cell numbers count from 0.

**Main problem:** the conclusions and the attempt record were written from a different execution than the one in the notebook. Most voxel counts are off by a few, and several statements are wrong (section 2). No stated outcome label contradicts the printed `OUTCOME` lines.

## 1. Outcomes and assumptions

The claims file has 30 claims. The attempt record gives 18 reproduced, 9 partially reproduced, 2 not reproduced and 1 blocked.

**I agree with 29 as stated, with these qualifications:**
- **right-hand-fissure-cluster (reproduced):** the criterion is met, but only through the precentral gyrus. Cell 17 finds 0 voxels of this cluster in the left postcentral gyrus near the midline, and cell 26 shows it at the lower edge of the M1 outline. The claim's "foot part of S1" is therefore not shown, and the conclusion does not say so.
- **whole-brain-medulla-hands (partially reproduced):** I agree for the new maps. Both registration variants give reproduced (cell 62).
- **brainstem-clusters-distinct (partially reproduced):** I agree for the new maps. It is reproduced with rigid registration (cell 73).
- **cerebellum-right-hand-contralateral (not reproduced):** I agree, but coverage needs checking. The cell 50 histogram has about 7000 voxels in the bin at t = 0, against about 2000 in its neighbours. `mema` appears to give 0 to voxels missing in too many subjects, so a sizeable part of these lobules may be untested.
- **whole-brain-no-foot-brainstem (not reproduced):** I agree on the literal criterion.

**s2-activation (partially reproduced): correct only under the adopted neighbour rule.**
- The claims file says the outcome is the one all readings give. Here they disagree: 4 of the 6 functional-space readings give reproduced (cell 20).
- The deciding cluster has 49 voxels. The thresholds for ACF with faces are 51 to 57. For FWHM with faces they are 51, 47, 48, 46 and 49 by seed, and 48 when pooled (cell 12), so even "faces" is not stable.
- "Faces is the first the claims file lists" is a weak basis. The outcome should be called unsettled, leaning towards reproduced.

**Assumptions**

| Assumption | Stated | Reasonable |
|---|---|---|
| O3, run 2 registered to run 1 | yes | yes |
| O4, functional-space residuals | yes, with a basis in the paper | yes |
| O4, neighbours by faces | yes | arbitrary; decides s2-activation |
| Stand-in for "outside the cuneate nuclei" | yes | yes, but conservative: it can miss voxels outside the nuclei |
| FDR families, T2* summary and regions | yes | yes |
| Medulla mask in place of the gracile nucleus | yes | yes, for a claim of absence |

- **MNI-space thresholds:** the conditional statements quote 166 to 174 voxels, which is one seed. Over five seeds the ACF thresholds run from 139 to 200 (cell 12). At 139 with faces, the fissure (148), thalamus (154), right-hand putamen (153) and paired S2 (154) clusters would pass.
- **Registration variants:** the records for optimal-echo-time, subject-level-hand-lateralization and subject-level-no-foot-brainstem say variants "are shown". Cells 91, 94 and 97 show none.

**Claims file:** I found no misreading of the paper that changes an outcome.

## 2. Sentences the outputs do not support

**Wrong in substance (each is also in the attempt record)**

| Cell | Quote | Output |
|---|---|---|
| 33 | "it is reproduced in two of the twelve cluster settings … and in the rigid-only registration" | Partially reproduced in all twelve settings and both variants (cells 32, 103). The record's "the same in ten of the twelve" is also wrong. |
| 42 | "the foot activity at -16.6 and -16"; "The difference is only about 2 mm" | Foot is at -16.7 (center) and **-23** (peak), so the peaks differ by 9 mm (cell 41). The record's response "By peak the foot is now at 16" is wrong too. |
| 54 | "the clusters of the right hand (151 voxels) and the foot (165) just fail" | 153 and 169. The foot passes 166. One of three neighbour rules gives reproduced (cell 53). |
| 57 | "both clusters just fail … (not reproduced)" | Same error. One of three rules gives reproduced (cell 56). |
| 21 | "groups of at most 32 voxels" | The largest has 49 voxels, 29 of them in S2 (cell 20). This hides how close it is to the threshold. |
| 69, 71 | "58 for the right foot (36% on the right)", "37 voxels", "21 voxels" | 49 voxels (39%), in groups of 30 and 19 (cell 68). |
| 66 | "only 23 carry no cerebellar label, so most of this may be activity of lobules I to IV" | 22 with the maximum-probability labels. With the 50% regions (O6 b), **273 of 289** carry none (cell 65). The conclusion leaves this out, and it weakens the cerebellar explanation. |

**Stale numbers that do not change the meaning**

| Cell | Stated | Printed |
|---|---|---|
| 15 | 1594, 2963, 1285 | 1585, 2956, 1286 |
| 21 | 117, 299, 60, 549; foot cluster 138 | 116, 305, 58, 550; 135 |
| 24 | foot cluster 138 | 135 |
| 27 | 146, 97, 22 | 148, 98, 23 |
| 30 | 222, 1375 | 220, 1383 |
| 33 | hand 35 mm; S1 peak t 13.0; next 9.1, y to -31 | 34; 12.55; 9.83, y to -30 |
| 36 | 369, 162, 251, 208 | 368, 161, 254, 206 |
| 39 | 32%, 81 | 33%, 80 |
| 45 | 3381, 4372, 1776 | 3382, 4353, 1767 |
| 48 | 1774, 450, 994, 401 | 1769, 454, 988, 403 |
| 51 | at most 16 | 13 |
| 54 | 146, 515 | 148, 513 |
| 60 | 47, 61, 138 | 46, 62, 135 |
| 63 | 330, 175, 18 | 331, 171, 17 |
| 66 | 58 | 59 |
| 69 | 404, 218, center -0.7 | 405, 217, -0.5 |
| 77 | 0.7 mm | 0.5 |
| 80 | 151 | 154 |
| 83 | 147 | 144 |

- The attempt record's notes and responses repeat these numbers.
- **README:** "about 50 minutes" should be 63.5 (last cell). Its other statements hold.
- **Cell 0:** "about 13 minutes" per extra registration seed is not in any output.
- **Supported:** the Summary (cell 104), and cells 6, 8, 10, 18, 74, 86, 89, 92, 95, 98 and 101. The `j-` direction in cell 8 is not printed anywhere.

**My round-1 reasons:** the record states them faithfully. One omission: for whole-brain-medulla-hands it leaves out that the outcome also changed with MNI-space smoothness (B1).

## 3. Round-1 points

| Point | Status |
|---|---|
| B1, smoothness space | Resolved as disclosure. The conditional text needs correcting (cells 54, 57) and should give the seed range. |
| B2, missing unwarping | Resolved. It was added, and two variants are shown for the group claims. |
| B3, registration unchecked | Resolved (cell 9). |
| B4, atlas overlap | Mostly resolved. The 273-voxel result is missing from the conclusion. |
| B5, cuneate proxy | Resolved; labelled as an assumption. |
| B6, blocked claim | Resolved. |
| B7, clusters clipped to the mask | Resolved (cell 97). |
| B8, raw counts in the thalamus | Resolved. |
| B9, few simulations | Resolved; the pooled sizes are printed. |
| B10, port not compared with 3dMEMA | Disclosed, not resolvable here. |
| B11, earlier analyses | The old statement is gone, but cell 33 again describes results that no output shows. |
| B12, FDR family for overlap | Resolved. |

**What remains that bears on a conclusion**
1. Rewrite all conclusions, notes and responses from the final execution.
2. Explain why two executions differ despite a fixed seed. The foot went from 58 to 49 medulla voxels, its thalamic peak from -16 to -23 mm, and m1-somatotopy changed under some settings. Either the code changed or the seed does not make runs repeatable.
3. State s2-activation as unsettled.
4. Say that the fissure cluster has no voxels in the postcentral gyrus near the midline.
5. Report how many voxels of left VIIIa/b were tested.
6. Add the 273-voxel result to whole-brain-no-foot-brainstem.

## 4. Critical findings

No finding is rated `critical`, and no finding gives `versions` or `fixed_in`.

- **Finding 1 (distortion direction, `major`):** cell 7 shows what it states: 60 of 60 scans, 30 of 30 sessions, and 25 and 5 sessions for the best shift. The effect in the medulla is in cell 68, not in the named cell. This is the closest to `critical`, because nothing in the dataset flags it. I would keep `major`: the evidence is indirect, and comparing the series with the T1 reveals it.
- **Finding 2 (runs in different spaces, `major`):** cell 5 shows it. The rating is right.
- **Findings 3 and 4 (`minor`):** the ratings are right. Finding 3 names no cell. Cell 5 shows finding 4.

## 5. Plots

I opened all 33 images. None contradicts the printed numbers.

**Misleading or hard to read**
- **Cell 41:** the VPL is in the legend but practically invisible, so the plot does not show which voxels match it.
- **Cell 20:** the panels are tiny and the overlapping outlines cover the voxels.
- **Cell 23:** the title says S2, but the plot uses the wider "S2sum" region.
- **Cell 94:** no threshold is drawn and significant voxels are not marked. The legend covers the highest right-hand points of sub-06 (t up to 6.84).
- **Cell 50:** the spike at t = 0 is not explained.
- **Cell 79:** the left-over-right S2 cluster, which decides the MNI-space result, can hardly be seen.
- **Cell 97:** no significance threshold is drawn.

**Missing where a plot would show the result**
- **Cell 59 (insula-foot-only):** no slice clearly shows the 45 right-hand voxels that make the claim partial.
- **Cell 65 (whole-brain-no-foot-brainstem):** only a histogram. The 288 voxels lie at z = -34 to -19, and the slices in cell 62 do not cover them.
- **Cell 47 (cerebellum-foot):** only a bar chart, and the cell 44 maps do not outline lobules I to IV.
- **Cell 9:** the "shift twice" variant, which fits best, is not shown.

The plots for findings 1 and 2 (cells 7 and 5) show the problems clearly.
