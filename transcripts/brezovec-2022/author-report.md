The attempt on `brezovec-2022` is complete: of 54 claims, 33 are reproduced, 15 partially reproduced, 6 not reproduced and none blocked. The final clean run passed in 35 minutes, `check` gives 0 errors and the handover is written. I did not verify my own work, and nothing was committed or pushed. I saw no earlier attempt.

- **Entry:** `entries/brezovec-2022/`
- **Record:** `attempts/brezovec-2022-02.yaml`
- **Handover:** `executed/brezovec-2022/handover/`

## 1. Outcomes

**Not reproduced (6)**

| claim | found |
|---|---|
| `fig1d-tuning-preference` | 17 to 18%, paper 10% |
| `fig2e-fsb-layers` | layer pattern not found |
| `fig3-peak-time-range` | earliest peaks fit (-320 to -420 ms); latest is at most 880 ms, not over 1 s |
| `fig5a-state-not-unique` | 4.5% with the code's walking definition, 0.4% with the Figure 5B threshold |
| `fig6d-network-sizes` | 64 and 45 cells; exactly half of Table S1's turning cells recovered, where more than half is needed |
| `fig6d-networks-distinct` | the two networks share 3 cells |

**Partially reproduced (15)**

| claim | found |
|---|---|
| `fig1d-tuning-category-volumes` | 13.3 / 21.7 / 3.3%, paper 15 / 20 / 4% |
| `figs2a-smp-sip-forward-only` | in part |
| `fig2c-lobula-bands` | in part |
| `fig2f-protocerebral-bridge` | in part |
| `fig2g-nodulus` | in part |
| `fig2h-lal-compartments` | in part |
| `figs3d-acceleration-same-pattern` | in part |
| `figs3b-velocity-above-acceleration` | 0.0373 and 0.0196 |
| `fig4-uniform-forward-ipsi-first-turning` | in part |
| `fig5c-one-component-when-moving` | in part |
| `figs6a-turning-voxels-connected` | at most one cluster per fly exceeds r = 0.2; the effect is present in every fly at r > 0.1, but not in every fly at r > 0.15 |
| `fig6ab-dna02-overlap` | Dice 0.0735 against a mean of 0.0036; rank 18 of 25,144 |
| `fig6b-other-dns-high-rank` | ranks 141, 33 and 105 |
| `fig6d-networks-interconnected` | in part |
| `fig6e-forward-network-composition` | 10, 4, 5, 3, 4 |

**Reproduced (33)**

| group | claims |
|---|---|
| Behaviour and Figure 1 | `figs1e-walking-bouts`, `fig3-movement-threshold-sd`, `fig1c-39-percent-correlated` (37.3% by voxel; 53 to 62% by supervoxel), `fig1-forward-mirror-symmetric`, `fig1-turning-ipsilateral` |
| Figure 2 | `figs2-almost-all-neuropils`, `figs2b-turning-only-regions`, `figs2c-mb-lal-forward-and-turning`, `fig2-contralateral-subregions`, `fig2a-plp-column`, `fig2b-ips-compartments`, `fig2d-lateral-horn-split` |
| Figure 3 | `figs3c-width-grows-with-lag`, `fig3b-forward-early-regions`, `fig3b-forward-sequence`, `fig3cd-angular-motor-regions-lead`, `fig3cd-navigation-and-optic-lag`, `fig3cd-ipsilateral-first`, `fig3cd-turning-input-regions-lead`, `fig3-threshold-little-effect` |
| Figure 4 | `fig4a-lh-dorsal-before-ventral`, `fig4a-lh-angular-gradient`, `fig4-temporal-gradients-widespread`, `fig4ij-optic-lobe-order` |
| Figure 5 | `fig5a-unique-maps-sparser`, `fig5a-forward-state-similar`, `fig5c-correlated-when-stopped` |
| Figures 6 and S7 | `figs6b-forward-voxels-connected`, `figs6c-dns-enriched`, `fig6d-two-turning-subnetworks` (on Table S1's cells), `fig6e-forward-network-no-dns`, `fig6f-three-dns-receive-network-input`, `figs7-candidates-not-replaceable` |

## 2. Dataset, assumptions and questions

**Dataset problems**
- **Slice times (major):** there are none, and no map from the registered movie to the raw one. I recovered each voxel's imaging plane by matching activity.
- **Turn sign (major):** it is undocumented and contradictory. The camera videos of all nine flies disagree with the paper's convention.
- **FicTrac (minor):** units and conversion are wrong.
- **Voxel size (minor):** it is not given for the registered movie.
- **Atlas (minor):** no atlas, mean brain or warp is deposited.

**Main assumptions and limits**
- **Turn direction:** positive `dRotLabZ` is a right turn, as in the paper's Figure 1B and code. Under the opposite sign, ipsilateral and contralateral results swap. The notebook shows both.
- **Substitutes:** I used a whole-brain version of the atlas labels, affine-only alignment and 25,144 hemibrain neurons (paper: 24,691).
- **Sampling:** I read every second plane of the registered movie.
- **Fragile result:** `fig6d-network-sizes` changed from 78 to 64 turning cells when the atlas alignment changed only by rounding.

**Questions for the paper's authors**
1. What notch filter width was used, and which filters were used for Figure S3C?
2. How was the latest peak time measured?
3. Which turn sign corresponds to which side of the brain?
4. Which variable defines walking?
5. Which contours were used in the four connectome searches?
6. Which fly gave the 5000 clusters, and what are the connectivity units?
7. How was the movement threshold applied?

The record also lists two mismatches between code and paper (a square root and the connectivity normalisation). It lists one inconsistency within the paper: 48 against 59 cells, with LHCENT3_R in both lists.

**Questions asked of a reader:** none.

## 3. Protocol points

1. **Seeds inside a long pass:** five seeds are impractical for the supervoxel projection. I used the claim's seed only and disclosed it.
2. **Outside data matched by space:** it is unclear whether an atlas or connectome needs a link claim. I added none and showed a check of the label fit.
3. **Empty selection at the main threshold (`figs6a`):** no rule covers this. I judged it at the lower thresholds the criterion names and gave partially reproduced.
4. **Open method details beyond the criterion's readings:** no rule covers differing results. I counted a match under any of them and marked it assumed.
5. **Criteria with no partial outcome (`fig2c-lobula-bands`):** I used the protocol's general definition.
6. **Fragility to tiny numerical changes:** `seed_sensitive` does not cover it. I described it in the notes.
7. **Table S1 cell IDs against "no embedded numbers":** I kept them under the 200-number limit and cited the source.
8. **Design document:** the README places `docs/design.md` in another repository, so I did not read it.

## 4. Runtime and failures

- **Final run:** 2122 s, peak memory 10.4 GB. The previous complete run took 1941 s; the depth-matching step was slower this time, probably because of the network.
- **First full run:** it failed after 194 s because the code read the wrong connectome table. That is fixed.
- **Repeatability:** the two complete runs differ slightly in the 5000-cluster analysis (one fly has 668 clusters, not 669). No outcome changes.
- **Edit after the final run:** I added the r > 0.15 result for `figs6a` to the record. The notebook prints those values, but its result sentence does not mention them.
