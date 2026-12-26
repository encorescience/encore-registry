The attempt on miltiadous-2021 is finished: of 15 claims, 3 are reproduced, 9 partially reproduced, 2 not reproduced and 1 blocked. The entry's check passes with 0 errors, all three notebooks ran from a clean environment, and the handover package is built. I did not verify my own work, and nothing is committed.

## 1. Outcomes

The paper's 28 participants cannot be identified in the dataset. Every accuracy below tests the method on all 88 people it holds (36 AD, 23 FTD, 29 controls). "LOPO" is leave one patient of each class out.

| Claim | Outcome | Measured (paper) |
|---|---|---|
| `table1-cohort` | blocked, `data_missing` | no FTD group matches Table 1 |
| `epoch-length-5s` | partially reproduced | 5 s best for one of the two proposed results |
| `lopo-adcn-decision-trees` | reproduced | 76.0% (78.5) |
| `lopo-ftdcn-random-forests` | partially reproduced | 77.7% (86.3, at least 79.2 needed) |
| `lopo-adcn-ranking` | partially reproduced | forests first, trees second |
| `lopo-ftdcn-ranking` | partially reproduced, assumed | forests, SVM, then trees |
| `lopo-adftd-low-accuracy` | partially reproduced | trees 56.2% (73) |
| `lopo-adftd-ftd-called-ad` | partially reproduced | five of six classifiers |
| `table4-adcn-decision-trees` | reproduced, assumed | 77.7 / 74.2 (82.4 / 74) |
| `table4-ftdcn-random-forests` | not reproduced, assumed | 61.6 / 92.0 (87 / 83) |
| `table4-other-pairs` | partially reproduced | three of four values |
| `kfold-mostly-above-90` | partially reproduced, assumed | 29 of 54 (44) |
| `table2-kfold-accuracies` | not reproduced, assumed, seed sensitive | kNN first, not forests |
| `kfold-exceeds-lopo` | partially reproduced | 16 of 18 higher, mean gap 16.5 points (23.3) |
| `knn-adcn-kfold-inflation` | reproduced, assumed | 97.7% and 67.8% (96 and 60) |

"Assumed" means another reading of a detail the paper leaves open would change the outcome.

## 2. Dataset, assumptions and questions

**Dataset findings**
- **Paper's sample (major):** none of the 378,378 possible FTD groups with the paper's sexes has its ages and MMSE scores. No control recording exceeds 17.0 min, against 20 to 23 min in the paper.
- **Artifact marks (major):** the device's artifact marks are not in the raw files, so the paper's cleaning cannot be repeated. On the dataset's own cleaned files, 42 of 54 ten-fold scores exceed 90% (one fold), so artifacts explain most of that shortfall.
- **Minor problems:**
  - The README gives a wrong MMSE SD for FTD.
  - The README's recording lengths are those of the cleaned files.
  - The README names Cz as the reference, which the files contradict.
  - `sub-083` carries two different original identifiers.
  - Every file comes from a `*_reduced.edf`, and what was reduced is not explained.

**Assumptions that decide an outcome**
- The 17th derivation is Fz-Cz.
- Band energy is the mean FFT amplitude.
- "maxFolds = 8" is the forest's maximum depth.

**Questions for the paper's authors**
- Which 17 derivations were used, how was band energy computed, and what was the maxFolds option?
- How were held-out patients paired, and by what rule were artifacts removed?
- What were the SVM, ANN and kNN settings, and which class was positive for AD/FTD?
- Which `ds004504` participants, if any, are the 28?

I asked a reader nothing.

## 3. Protocol points

1. **Different participants:** the protocol does not say what to do when a dataset holds the same kind of data from other people. I tested the method on all 88 and recorded it as a deviation; only the cohort claim is blocked.
2. **First reading not affordable:** holding out every pair needs about 2,539 iterations, over 5 hours. I used one iteration per patient, and ran every pair on one cohort of the paper's size.
3. **Seeds and readings against the time limit:** the full set does not fit, so many ran on six pairs or two folds. The ANN ran under one seed, on half the pairs and three of ten folds. The record states each case.
4. **No rule for "partially reproduced":** the random forest claim's criterion gives only a tolerance. I used the protocol's general definition, "present but weaker".
5. **Conflicting readings:** choosing one as an assumption is weakly supported for the 17th derivation. I kept the claims file's first reading and flagged the outcome.
6. **Software from outside the package index:** the protocol does not cover it. Weka 3.8.5 comes from Maven Central, pinned by checksum and listed under `inputs`.
7. **`relation: primary`:** the dataset's README cites a 2023 data descriptor and calls another paper its first study. I kept the listed value, but it deserves a review.
8. **Seeds above Java's integer range:** Weka cannot take them, so I dropped the top bit.

## 4. Runtime and failures

- **Runtime:** the notebooks took 28, 46 and 20 min. `entry.yaml` lists 30, 42 and 22 as estimates; I left them because an edit would force a full re-run.
- **Weka 3.9.7:** the version bundled in the Python package fails on J48 with reduced error pruning, so I used 3.8.5.
- **Perceptron:** Weka's own takes about 20 min per fit. I used a compiled port that matches it to about 1e-11 in double precision; the runs use single precision.
- **Failed edit:** one of my edits did not apply, so a development run used the older notebook. I fixed it and ran the missing parts.
- **Denied command:** one command was refused because it deleted a cache folder. I went on without deleting it; the folder is ignored by git.
