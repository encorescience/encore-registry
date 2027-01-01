The attempt on Eichert et al. (2020) is finished, locked and handed over for verification. Of its 41 claims, 28 are reproduced, 7 partially reproduced, 4 not reproduced and 2 blocked. `entry.py all` passes with 0 errors, the attempt record is valid against its schema, and nothing is committed or pushed.

## 1. Outcomes
"Assumed" means the outcome depends on a choice the paper leaves open.

| Claim | Outcome | Key result |
|---|---|---|
| audio-compliance | blocked, data missing | no audio deposited |
| fig1c-four-breathing-cycles | reproduced | 4 peaks in all 8 conditions |
| fig1c-breathing-shape | not reproduced | vowel is not the most gradual under either reading |
| fig2a-vocalization-two-regions | reproduced (assumed) | separate clusters in both hemispheres |
| tables1-vocalization-peaks | reproduced (assumed) | 4 of 4 peaks within 5 mm |
| fig2a-vocalization-auditory | reproduced | 589 and 958 voxels |
| fig2a-articulation-midportion | reproduced | printed coordinates matched exactly |
| fig2b-articulation-overlap | reproduced | 19 subjects |
| fig2b-vocalization-count-map | reproduced | separate clusters, smaller areas |
| fig3a-lip-tongue-somatotopy | reproduced | tongue below lip in both hemispheres |
| tables1-lip-tongue-peaks | reproduced | 4 of 4 peaks |
| tables1-hand-peak | blocked, data missing | hand task not deposited |
| fig3a-tongue-overlaps-articulation | reproduced | Dice 0.74 and 0.73 |
| fig3a-vowel-regions | reproduced | all regions active in both hemispheres |
| fig3a-vowel-connected | reproduced | one cluster in both hemispheres |
| tables1-vowel-peaks | partial (assumed) | 3 of 4; left ventral peak is 9.4 mm away |
| fig3b-tongue-lip-overlap | reproduced | 20 and 15 subjects |
| fig3b-vowel-count-map | reproduced | 10 subjects (paper 11) |
| figs1-breathing-dorsal-gyral | partial | both active, but the peak is outside tolerance |
| figs1-vowel-gyral-is-breathing | not reproduced (assumed) | gyral activity stays against breathing only |
| figs2-sma-larynx | partial | fails on one stray voxel in the authors' map |
| figs2-cerebellum-larynx | reproduced (assumed) | two maxima within one cluster |
| fig4a-ventral-larynx-variable | partial | largest spread under one of two readings |
| maxima-below-threshold | reproduced | 6, 5, 4, 3 (paper 6, 5, 5, 4) |
| reliability-across-tasks | partial | 3 of 6 medians below 10 mm |
| fig4c-myelin-maps | reproduced | all four maps, both hemispheres |
| fig4c-boundary-more-ventral-right | partial | 4 of 5 maps under one reading, 2 under the other |
| fig4b-thickness-pattern | reproduced | about 2.0 against 2.75 mm |
| fig5a-ventral-larynx-lower-myelin | reproduced | F 53.4 (paper 60.69) |
| fig5a-dorsal-larynx-like-articulators | not reproduced | dorsal larynx above lip, p = 0.0006 |
| fig5a-right-hemisphere-higher | reproduced | F 37.9 (43.54) |
| fig5a-roi-hemisphere-interaction | reproduced | F 5.28 (3.93) |
| fig5b-thickness-variability | reproduced | SD lower on the right for all three ROIs |
| fig5b-ventral-larynx-thinner | reproduced | F 2.53, p 0.061, as printed |
| fig5b-thickness-no-hemisphere-effect | reproduced | F 0.81 |
| clean-ventral-larynx-lower-myelin | reproduced | F 64.6 (73.62) |
| clean-right-hemisphere-higher | reproduced | F 17.1 (20.81) |
| clean-no-interaction | not reproduced | p = 0.023; fragile, the authors' own values give 0.083 |
| fig5c-ventral-larynx-most-dissimilar | reproduced | most distant from every other ROI |
| lda-larynx-accuracy | reproduced | 0.851 (paper 0.94), on fitted data only |
| lda-larynx-weights | partial | MT largest, R1 not second |

## 2. What I found
**Dataset**
- **Event timing:** onsets count from the 26th volume, not the start of the file. Software that follows BIDS would model every block 20 s early.
- **Missing data:** the hand task, the audio, the raw multi-parameter mapping (MPM) images and `participants.tsv`.
- **Excluded MPM subject:** the paper does not name it. It is sub-16, whose maps are deposited with no flag; the authors' code says 19.
- **Figure 5 tables:** they have no subject column. I recovered the order by matching values (r = 0.99).
- **Minor:** the deposited breathing traces cover only one task, several README paths don't exist, and the field map echo times are stored as text.

**Paper and code**
- The authors' own values also show the dorsal larynx above the lip (p = 0.0008), which contradicts the text.
- The Discussion and Results disagree on gyral activity for vowels.
- The authors' breathing script uses one block order for everyone, but sub-06 had a different one.

**Assumptions**
- Printed peaks are the local maxima nearest the printed coordinates.
- FEAT's default gamma response was used. Only figs1-vowel-gyral-is-breathing depends on this; a double gamma would make it partial.
- Two maxima in one cluster count as two representations.

**Questions for the paper's authors**
1. Which haemodynamic response function was used?
2. How were the Table S1 peaks chosen, and what bounds the somatomotor strip?
3. Which map and threshold gave the peak at (55, 0, 43)?
4. What made the cerebellar activity two representations and the supplementary motor area (SMA) activity one?
5. On which data was the 0.94 accuracy measured?

I have no questions for a reader.

## 3. Protocol points
1. **Deposited results against raw data:** the protocol doesn't say which decides. I let the authors' deposited maps decide where they exist and showed the raw re-analysis beside them.
2. **Two deposited sources that disagree** (clean-no-interaction): there is no rule for this. I used values computed from the maps and reported the authors' table as a second source.
3. **Criteria that list readings without saying how they combine** (cerebellum, group peaks): I adopted one and marked it assumed.
4. **Failure on a technicality** (the single SMA voxel): I applied the criterion literally and said so.
5. **Software that can't be installed (FSL):** the protocol covers blocking, not substitution. I substituted Python and ANTs and recorded it as a deviation.
6. **"Compute every result from the data":** it is unclear whether deposited derivatives count as data. I treated them as data.

## 4. Runtime and failures
- **Runtime:** the notebook takes 33 minutes. Memory on the machine peaked at 10 GB in the first full run.
- **Registration failure, fixed:** my first repeatable registration misaligned several runs and crashed on one. I rewrote it, and all 40 runs now match the earlier good alignment within 0.02 mm.
- **Repeatability:** two full runs gave the same outcomes, but some raw-data values differ in the last digit (for example 5211 against 5212 voxels). It is not bit-identical, and I did not trace the cause.
