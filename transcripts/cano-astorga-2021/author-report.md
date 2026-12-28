The attempt on cano-astorga-2021 is finished through step 6. The entry is locked, its checks give 0 errors, the notebook runs clean, and the handover is built. I have not verified my own work, and nothing is committed.

## 1. Outcomes

There are 32 claims: 1 reproduced, 7 partially reproduced, 3 not reproduced and 21 blocked. AS and SS are asymmetric and symmetric synapses. "Assumed" means the outcome rests on a choice the paper leaves open.

| Claim | Outcome | Main numbers |
|---|---|---|
| table2-density-overall | reproduced (assumed) | 0.509 per µm³ (paper 0.60 ± 0.11) |
| supptable1-density-by-case | not reproduced (assumed) | 2 of 5 cases within tolerance |
| supptable1-counts-by-case | not reproduced (assumed) | 1 of the 3 cases with all stacks |
| table2-as-ss-ratio | partial | P = 0.56, but 96.5 and 96.9% AS (paper 93) |
| supptable1-as-percentage-by-case | partial | 3 of 5 cases |
| suppfig4-random-spatial-distribution | not reproduced | 0 of 10 stacks (paper 21 of 22) |
| supptable1-nearest-neighbor-by-case | partial (assumed) | 4 of 5 cases |
| table3-as-larger-than-ss | partial | autopsy P = 2.4e-12, biopsy P = 0.055 |
| supptable2-sas-area-by-case | partial | AS larger in 5 of 5 cases, most means outside tolerance |
| fig8ab-sas-distribution-as-vs-ss | partial (assumed) | autopsy P = 7e-11, biopsy P = 0.19 with 15 SS |
| fig8c-as-size-same-autopsy-biopsy | partial (assumed) | case means P = 0.80, distributions P = 0.0013, driven by H38 |
| sample-stacks-and-synapses | blocked, data missing | 10 of 22 stacks |
| table2-density-autopsy-lower, table2-nearest-neighbor-distance | blocked, data missing | with 3 against 2 cases, P cannot go below 0.2 |
| suppfig3-disector-matches-direct, disector-as-ss-ratio, size-frequency-higher-density | blocked, data missing | case H47 is absent |
| Seven shape claims | blocked, data missing | no shape labels |
| Eight postsynaptic target claims | blocked, data missing | no target labels or images |

The random-placement outcome is not evidence against the paper. The envelope rule in the criterion also rejects about 60% of truly random patterns. A variant with a fixed 5% error rate does not reject 9 of 10 stacks for counted synapses, or 8 of 10 for all synapses.

## 2. The dataset

**Findings**
- **Not the final segmentations:** the two H38 files still hold 25 annotator notes in Spanish, 13 of them asking for a review. The tables leave out 35 "doubtful" objects without saying so.
- **Unfinished stack:** AB1-T2-L3-S2 is segmented only to 3.13 of 5.82 µm. AB1 has 500 segmented synapses, where the paper counted 605.
- **Few symmetric synapses:** AB1 has 2, where the paper counted 29. AB3, H18 and H38 are also low.
- **Missing data:** SAS (synaptic apposition surface) areas, shapes, targets, counting frames, images, and cases H60, H47 and H94.
- **Minor:** EBRAINS says 9 stacks but there are 10, and the table columns have no units or descriptions.

**Assumptions**
- **Counting frame:** margins of 520 nm in x and y and 200 nm in z. This fits the printed frame area to 1% and the autopsy volumes to 4%. Alternatives are shown.
- **Unfinished stack:** it is left out of the density and neighbour claims. With it, overall density is 0.486 and falls outside tolerance.
- **Mann-Whitney test in fig8c:** run on case means.
- **SAS areas (a substitution):** recomputed from the voxels with the algorithm the paper cites. AS means are 0.81 to 1.08 times the paper's.

**Questions for the paper's authors**
1. Where were the counting frame's planes, and which three excluded?
2. By what rule did a stack "fit" randomness, and on which points and volume?
3. Was the fig8c Mann-Whitney test run on cases, stacks or synapses?
4. Can a nearest neighbour lie outside the frame?
5. How much volume was removed per stack for the fixation artifact?

I asked a reader nothing.

## 3. Protocol points

1. **Partial samples:** it does not say how to judge "every case" or "most cases" when only some cases are in the dataset. I judged the cases present and recorded this as a deviation.
2. **Tests that cannot succeed:** it does not cover a test that cannot reach significance with the cases available. I blocked those as `data_missing` and showed the values.
3. **Criteria that random data fail:** the false-positive rule applies only when the paper states a chance level. I followed the criterion and recorded the caveat.
4. **Unfinished data:** there is no rule for excluding it. I excluded the stack as an assumption and showed both results.
5. **Working files:** no finding kind fits. I used `other`, about the data.
6. **Missing derived measures:** it does not say whether to recompute one with a cited algorithm. I did, with a second measure as a check.
7. **`measured`:** it needs one value per expected value, which fails when cases are absent. I left it out there and put the values in the notes.
8. **Identifier case:** `5F04-N97` and `5f04-n97` both appear. I used lower case in the entry id.

## 4. Runtime and failures

The notebook takes about 2 minutes, and the last clock check was 20:46 UTC. No registry run failed. One exploratory script crashed on a column name and was fixed. The image position is poorly fixed in parts of three stacks (AB1-S2, AB2-S1, H38-S1), and 41 of 2255 synapses fall outside the recovered image.
