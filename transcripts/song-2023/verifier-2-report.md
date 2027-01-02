# Verifier report, round 2: Song et al. (2023), ds004562 v1.0.4

Numbers in brackets are cell indices of the current notebook. The attempt record has 30 outcomes: 26 reproduced, 1 partially reproduced, 3 not reproduced. 12 are marked `assumed: true`. All 30 match the claims file, the notebook labels, the Summary and the README.

## 1. Outcomes and assumptions

**I agree with all 30 stated outcomes.** Two of them differ from my round-1 view:

- **`rotation-structure-regions`, not reproduced: I now agree.**
  - The paper says areas "lacked significance" and names whole regions. Here each region has 2636 to 5172 FDR-significant voxels in the second map, for example 5172 of 5511 in SFG.
  - Only 1.1% of the first map is absent from the second [97]. The 15 to 55 leftover voxels per region are not a fair basis for "reproduced".
- **`context-regions-overlap-visual-movement`, not reproduced: I now agree.**
  - The voxel share of 0.257 is close to the 0.240 expected of an unrelated map. The region count could not have failed [118].

The author justifies both by a protocol rule. `docs/protocol.md` was not among my materials, so I agree on the merits and have not checked the rule. The sentences "The verifier would call this partially reproduced" [98, 119, matching record notes] and the Summary bullet on two differing outcomes [123] should be updated.

**Assumptions.** All 12 are stated in both the record and the conclusion, and all are reasonable:

| Assumption | Claims | Comment |
|---|---|---|
| CONN atlas, at least one significant voxel | 8 | The claims file's best-supported reading. It is lenient for "found" claims and strict for `ppa-distinguishes-angle-without-correlation`, where 63 of 5613 precuneus voxels count against the paper. The notes say so. |
| Smoothed map for the cerebellar region | 1 | Reasonable. The unsmoothed reading alone would be not reproduced, and this is stated. |
| Whole regions | 1 | Reasonable, as above. |
| Share counted in regions | 1 | Named best supported by the claims file. This count also could not fail, and the notes say it is a weak test. |
| Overlap counted in voxels | 1 | Reasonable, as above. |

No unmarked outcome needs the flag.

**Claims file.** Every quote is in the paper's text. I found no misreading.

## 2. Sentences against printed outputs

**The conclusions were not written from this execution.** Many numbers in the conclusions and record notes differ slightly from the printed outputs. No outcome changes. The Summary says "Counts of voxels can differ by a few from one type of processor to another" [123], but some differences are in the tens, and t and p values differ too.

| Conclusion | Written | Printed |
|---|---|---|
| [40] | mirror 73414 | 73416 [37] |
| [46] | 36897 | 36898 [37] |
| [56] | 17751 voxels; LOC 2333; t 12.37; seeds 17681 to 17965 | 17743; 2329; 12.38; 17679 to 17967 [51, 55] |
| [59] | 38698; SMG 17; seeds 35788 to 40187 | 38761; 16; 35815 to 40247 [51, 58] |
| [62] | 53955; t 7.06; seeds 53955 to 56170 | 53970; 7.07; 53970 to 56237 [51, 61] |
| [65] | 0.0862 with E = 1 | 0.0860 [64] |
| [68] | 3622; OP from 2593 | 3620; from 2595 [67] |
| [71] | 3457 (twice), 3622 | 3459, 3620 [67, 70] |
| [74] | t 2.92; 0.751 | 2.93; 0.752 [73] |
| [82] | unsmoothed p 0.077; t 0.84 | 0.0764; 0.8455 [81] |
| [86] | 87686; t 6.06; seeds from 79129; 131221 | 87705; 6.07; from 79154; 131183 [51, 85, 93] |
| [89] | 188772; 190332; seeds 186700 to 192840; 183165 | 188774; 190323; 186698 to 192848; 183171 [51, 88, 93] |
| [98] | 5171; 87686 | 5172; 87705 [97] |
| [101] | 1491; seeds from 831 and 23; AAL 159 | 1492; 832 and 24; 158 [100] |
| [109] | 87686 | 87705 [106] |
| [112] | 0.265 | 0.266 [111] |
| [115] | 188772; 165092; 0.791 | 188774; 165089; 0.786 [114] |
| [119] | 20.8%; 23.9% | 20.7%; 24.0% [118] |
| [122] | 25.6% | 25.5% [121] |
| [123] | 188772; 165092 | 188774; 165089 |

The record also contradicts itself on `mirror-alternative-explanations-absent`: 165092 in the notes, 165089 in the deviations.

**Statements that go beyond the outputs**

- **Record finding on the 168-pixel rule: "No outcome depends on it here."** The cited cell [5] shows only the trial counts.
  - No result under the code's outlier rule is printed for both preparation-activation claims, both region-of-interest claims, four-direction decoding, BOLD, the mirror alternatives, the overlap, or the movement match.
  - Either print these or limit the sentence to the claims that were run.
- **[65] "None of the choices the paper leaves open changes the outcome."** This is true of the variants run, each changed one at a time. "None of the variants run" would be exact.
- **[11] and the screen finding: "implies a 1000 x 750 screen … and 800 x 600".** The same cell prints largest y values of 876 and 700, beyond both screens. This is not mentioned.
- **Response on `fig9-preparation-cerebellum-fdr`: "18 cerebellar voxels remain, all in the occipital cluster".** 18 is the count before removing voxels near the occipital lobe. 8 remain beyond 2 mm and 2 beyond 4 mm. The output shows only that their clusters touch occipital voxels [70].

**README.** The numbers and the table are supported. "Most of the effect is gone" with held-out blocks omits the Summary's own caution that those maps are noisier and do not show the correlation is absent.

**My round-1 reasons.** They are stated faithfully, condensed but in my wording, and attached to the right claims. Two details were dropped without changing the sense: my own simulation figures, and the 2 to 3 cerebellar voxels that also pass pFWE. The notes do state the latter.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 cerebellar FDR region | Resolved. 50,000 permutations and distances to the occipital lobe are shown, and "met to the letter" is stated [70, 71, 81]. |
| B2 shared blocks in Figure 10 | Resolved. The simulation and held-out comparison are shown [95], and the caveat is in every dependent conclusion. |
| B3 near-threshold null | Resolved. The variants give 0.056 to 0.176, none significant [64]. |
| B4 weak region rule | Resolved. There is a coverage table [53] and the caveat is in the text. It is missing only from [122], which calls the match loose instead. |
| B5 FDR under the code's rule | Resolved. Now 5000 permutations and 47 voxels [70]. |
| B6 single region | Resolved. The cluster is cut up by atlas region, and none has p < 0.05 [108, 111]. |
| B7 preprocessing differences | Resolved. Listed in the record and Summary. |
| B8 smaller BOLD mask | Resolved for the mirror test, apart from the wrong count. See below for the rotation test. |
| B9 dead code | Resolved. Removed from `song.py`. |
| Motion, registration, high-motion subjects, equal outlier counts | Resolved [7, 15, 64, 93]. |
| Region labels against the paper's figures | Open. The figures are not available. |

**What remains that bears on a conclusion**

1. The written numbers should be regenerated from the delivered execution.
2. **`bold-not-correlated-rotation` [111]:** the region mean uses all 87,705 voxels and is not limited to the group activation mask, unlike the mirror test [114].
   - `warp` sets values outside a subject's image to zero, so incomplete coverage can dilute the mean. This is not stated.
   - I do not expect a change of outcome, but the restricted value should be printed.
3. The meaning of Figure 10 and its dependent claims stays limited by the shared blocks. This is now said clearly.

## 4. Critical findings

No finding is rated `critical`, and none is rated `major`. The five data findings are all `minor`, and I agree with each:

| Finding | Cell | Shown? |
|---|---|---|
| Raw files without subject | [9] | Yes, 23 of 23 matched on both days. |
| sub-16, last block | [10] | Yes, 0 dots and 17 samples. |
| Day 1 screen | [11] | Start positions yes. See section 2 on the y range. |
| Slice spacing | [12] | Yes, but the cell reads the metadata of sub-01 only. |
| Six trials over 3.6 s | [5] | Yes. |

The other findings are about the paper and carry no severity. None gives `versions` or `fixed_in`. I saw no sign in the outputs of a data error that should be critical: no duplicate images (largest correlation 0.766), and events and images share a clock [5].

## 5. Plots

I opened all 36 images. None contradicts the printed numbers, and there are no `critical` or `major` findings to check. Problems:

- **[97] misleads.**
  - It shows voxels in the first map only and in both maps, but not voxels in the second map alone. The outlined regions look largely empty, although most of their voxels are FDR-significant in the second map, which is the reason for the outcome.
  - The title says "yellow", but the colour is orange.
  - The 15 to 55 voxels per region cannot be made out.
- **[114], right panel.** It averages BOLD over the full Figure 10B mask, while the test uses the 165,089-voxel mask. The title does not say so.
- **[70] is hard to read.** The 7 voxels are tiny, and the pFWE colour covers voxels that also pass FDR.
- **[100].** "Green" is teal, and the 63 precuneus voxels that decide that region are barely visible.
- **[91].** The y axis has no label.
- **[81].** Only the smoothed reading is plotted. The unsmoothed one, which fails, is not.
- **[108, 111].** "Largest cluster" should read "the only cluster".

**Missing plots**

- `fig4a-performance-above-zero` [31] has none of its own but points to the intervals in [19], which is adequate.
- The findings in [10], [11] and [12], and the long trials in [5], have none. Dots per block for sub-16 and the cursor range against the implied screen would be useful.
- The simulation in [95] is only a table.
- The direction shares judged in [34] are only a table. The trajectories drawn there are a third of the valid trials, as labelled.
