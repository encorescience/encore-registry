The attempt on Willmore, Prenger & Gallant (2010) is recorded and handed over. Of 33 claims, 8 are reproduced, 7 partially reproduced, 5 not reproduced and 13 blocked. All 13 are blocked because the data set has no V1 neurons. The entry passes its checks and ran cleanly, and I committed nothing.

## 1. Outcomes

All tests use the 96 V2 neurons alone. "Varies" means the outcome changes with which tenths of the data are held back from fitting, over five random draws.

| Claim | Outcome | Main number |
|---|---|---|
| strf-prediction-accuracy | partial | V2 median r 0.324 (paper 0.30); as squared correlation only 0.12 to 0.16 |
| prediction-correlation | reproduced | median r 0.324 |
| prediction-no-cluster-difference | not reproduced, varies | p = 0.005, with 6 scored neurons in cluster A |
| table1-bwt-predicts-best | partial | holds in V2; best alternative 1.07 times the main model |
| table1-linear-model | partial | worst model in V2 |
| fig4-two-clusters | reproduced | 0 of 1000 reshuffles as large |
| fig4-subclusters | reproduced | A p = 0.001, B 0 of 1000; A fails under other reshuffles |
| fig4-a2-broad-orientation | not reproduced, varies | p = 0.33, 7 against 6 neurons |
| fig7-suppression-by-subcluster | reproduced, varies | 0.000, 0.020, 0.419, 0.427 (A1, A2, B1, B2) |
| fig7-excitation-similar | partial, varies | 3 of 4 subclusters peak at 0 degrees |
| fig6bc-bimodal | partial, varies | V2 p = 0.003; combined sample untestable |
| fig6c-cluster-b-more-suppressed | reproduced, varies | median E 1.00 in A, 0.31 in B |
| fig6de-no-animal-difference | partial | V2 p = 0.30 |
| fig6f-suppression-in-crf | not reproduced | 18 of 74 neurons |
| cluster-a-single-channel | partial, varies | 8 of 13 neurons under one reading, 6 of 13 under the other |
| fig5b-v2-example | reproduced, varies | one neuron (z0109) |
| cluster-b-few-excitatory-many-suppressive | not reproduced | 26 of 83; the other reading gives 52 of 83 |
| suppression-diverse | not reproduced | one class strongest in 61 of 80 |
| fig8b-no-fit-quality-bias | reproduced | r2 = 0.08, though p = 0.049 |
| fig10-frequency-pooling | reproduced | 65 of 83 neurons, by a lenient rule |

**Blocked, `data_missing`:**
- prediction-no-area-difference
- jackknife-excitation-index
- fig4-area-distribution
- fig5a-v1-example
- fig6a-v1-unimodal
- fig6ab-excitation-index
- table1-spatial-structure
- table1-output-nonlinearity
- table1-logistic-threshold
- table1-contrast-normalization
- fig8a-no-strength-bias
- fig9-suppression-increases-selectivity
- fig9b-suppressive-channel-twice

## 2. What was found

**Data set**
- **V1 missing:** all 326 natural image runs are from V2. The lab's V1 set, pvc-4, holds different recordings (23 cells at 72 Hz).
- **Sample not marked:** two rules from the Methods give exactly 96 neurons from three animals, the paper's count.
- **Validation data short:** 23 of the 96 neurons have no 60 Hz validation run, and 23 more have images shown fewer than 10 times.
- **Training data short:** 73 neurons have responses to fewer than 8000 images, the paper's minimum.
- **Minor:** one unused movie is cut off at 2 GB, one run has a receptive field ratio of 0, and one validation image also appears in training for 10 neurons.

**Cautions and assumptions**
- **Cluster A:** without V1 it is named by its higher excitation index, so the direction in Figure 6c is built in. Here it is mostly neurons for which the fit found little, and may not be the paper's cluster A.
- **Reserved tenths:** I first held back the last two tenths, then switched to a seeded random draw after seeing results, because the protocol asks for one. The old choice is shown as a variant, and the change is disclosed in the notebook and record.
- **Bimodality:** the effect comes from 12 neurons with no suppressive weight. Without them p = 0.907.

**Questions for the paper's authors**
- Which data were reserved, how did fitting stop, and is each STRF one fit or a jackknife mean?
- Is "explainable variance" a squared correlation or a correlation, and a mean or a median?
- What was reshuffled in the cluster tests?
- Does the 45 degree bar in Figure 7 sum or average two orientations?
- Which scales and lags enter Figure 6f, and which cells are shown in Figures 5, 9 and 10?

**Questions for a reader:** none.

## 3. Protocol points

1. **One area missing:** the protocol does not say how to judge a criterion that covers two areas when one is absent. I used partial when the V2 half held, and blocked claims that compare the areas.
2. **Shared fits:** seeds are set per claim, but all claims use the same fits. The draw uses the seed of `strf-prediction-accuracy`.
3. **Five seeds against the time limit:** refitting every alternative model five times would not fit in 60 minutes, so the two Table 1 claims rest on one draw, as the record says.
4. **Unversioned archive:** CRCNS has no versions. I recorded `unversioned`, and the notebook prints the archive's MD5 checksums.
5. **`measured` with half the expected values:** there is no way to mark a missing value, so I left the field out and put the numbers in the notes.
6. **Conflicting readings:** "adopt the best supported reading" is hard to apply neutrally once results are known. Each such outcome is marked `assumed`, with all readings shown.

## 4. Runtime and failures

- The notebook takes about 44 minutes, mostly fitting. I ran it in full twice, since the conclusions had to be rewritten after the first run. The numbers were identical.
- Several borderline outcomes differed between my development fits and the final code. The recorded ones come from the final code.
- The paper's source for the explainable variance formula (David and Gallant 2005) could not be obtained, so I used two standard forms, which agree to within 0.01.

The record is `attempts/willmore-2010-01.yaml`, the entry is `entries/willmore-2010/`, and the verifier's package is in `executed/willmore-2010/handover/`.
