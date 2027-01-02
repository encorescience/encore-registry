# Attempt on aubonnet-2026: final report

The attempt is finished: of 44 claims, 16 are reproduced, 2 partially reproduced, 11 not reproduced and 15 blocked. The final run passed from a clean environment with no cell errors, the entry check gives 0 errors, and the handover package is built. Nothing is committed.

## 1. Outcomes

An asterisk marks an outcome that rests on a stated assumption. No outcome changes between the five seeds.

| Claim | Outcome | Key result |
|---|---|---|
| `cohort` | Reproduced | 78 FEP, 60 CTR, 51 medicated, 27 unmedicated |
| `tables1-cognition-lower` | Reproduced | All four means match |
| `tables2-symptoms-not-different` | Reproduced | Smallest p = 0.055 |
| `tables2-gas-higher-medicated` | Reproduced | 51.1 against 43.5, p = 0.015 |
| `tables3-array-no-effect` | Reproduced | p = 0.48 |
| `tables3-alpha-power-group` | Reproduced | p = 0.037 |
| `figs1-nbs-lower-connectivity` | Partially* | p = 0.044, but 75 edges against the paper's 1694 |
| `fig2-static-strength-lower` | Not reproduced | p = 0.087, paper's direction |
| `fig2-static-clustering-lower` | Not reproduced | p = 0.083, paper's direction |
| `fig2-static-edgeni-lower` | Reproduced* | p = 0.0015, but the test is circular |
| `static-cpl-no-difference` | Reproduced | p = 0.093 |
| `static-no-subgroup-difference` | Reproduced | Smallest p = 0.117; no network |
| `static-no-correlation-whole-group` | Reproduced | No \|r\| above 0.5 |
| `static-no-cognition-correlation-subgroups` | Reproduced | No \|r\| above 0.5 |
| `figs4-static-pftd-medicated` | Not reproduced | r about 0.3, p about 0.1 |
| `figs4-static-bizb-unmedicated` | Not reproduced | r about 0.47, a near miss of the 0.5 rule |
| `figs7-static-ana-unmedicated` | Reproduced | r about 0.65, in every reading |
| `figs7-static-ava-unmedicated` | Reproduced | r about 0.67, in every reading |
| `figs11-five-states` | Reproduced* | k = 5, but fragile (3 to 6 under other seeds) |
| `fig3-bns-topography` | Not reproduced | No default mode state in any reading |
| `dynamic-no-other-group-difference` | Reproduced* | Smallest corrected p = 0.068 |
| `dynamic-medicated-unmedicated-no-difference` | Not reproduced* | The CV of GCP differs in one state, p = 0.015 |
| `dynamic-no-other-correlation-whole-group` | Reproduced | No \|r\| above 0.5 |
| `fig6-medicated-total-ev-lower` | Not reproduced | p = 0.085 |
| `fig5b-total-ev-pftd` | Not reproduced* | r = -0.29, p = 0.072 |
| `figs5-total-ev-pftd-medicated` | Not reproduced | r = -0.33, p = 0.085 |
| `figs8-gcp-ana-unmedicated` | Partially* | 5 of 6 correlations hold |
| `figs9-gcp-ava-unmedicated` | Not reproduced* | 2 of 6 correlations hold |
| `figs2-pca-dimensionality` | Not reproduced* | 82.5%, 92.7% and 4.3 against 62%, 79% and 9.6 |
| 15 claims on numbered states | Blocked (`other`) | No state found fits the paper's descriptions |

The 15 blocked claims are:
- **Figures 4 and 5A:** `fig4-cpl-cv-bns1-lower`, `fig5a-occurrence-bns1-social-cognition`
- **Figure 6:** `fig6-medicated-cpl-cv-bns2-lower`, `fig6-unmedicated-cpl-cv-bns1-lower`, `unmedicated-lacks-medicated-differences`
- **Figure 7:** `fig7a-coverage-bns2-social-cognition`, `fig7b-occurrence-bns5-social-cognition`
- **Figure 8:** `fig8a-graph-bns5-alogia`, `fig8b-graph-bns5-attention`, `fig8b-temporal-bns4-attention`
- **Supplement:** `figs3-gcp-ev-cognition`, `figs5-gcp-bizb-unmedicated`, `figs5-gcp-cv-bns5-hallucinations`, `figs6-graph-bizb-unmedicated`, `figs10-graph-ava-unmedicated`

The notebook shows these tests in all five states. Some would come out the same under any numbering, and their notes say so.

## 2. Dataset, assumptions and questions

**Found about the data**
- **Repeated people (major):** five people in ds003944 appear under two ids, such as sub-2174 and sub-2174A. Their scores are identical but the recordings differ. Counting each person once gives the paper's 138.
- **Minor problems:**
  - Three recordings have 11 to 21 s of zeros on every channel.
  - 55 recordings are at 3000 Hz, not the paper's 1000 Hz.
  - SANS item 8 is labelled under the wrong section.
  - TP9 is named as the reference but holds a signal in ds003944, and there are no electrode positions.
  - Some doses and scores are missing without a note.

**Main assumptions**
- A component is non-brain when its most probable ICLabel class is not Brain.
- ASR runs at a threshold of 20 and bad windows are kept.
- Each region is the sign-aligned mean of its constrained sources.
- Phase comes from a band-pass filter and Hilbert transform over the whole recording.
- The k-means input is raw vectors.
- Explained variance uses the uncentred correlation.

**Questions for the paper's authors** (five `methods_unavailable` findings)
- The preprocessing and source choices.
- The phase method.
- The k-means, explained variance and meta-criterion details, plus the state centroids.
- The list of 91 metrics and their scaling.
- The tails of the tests and which variables were residualised.

The record also lists four inconsistencies within the paper. I asked a reader no questions.

## 3. Points where the protocol was unclear

1. **Blocking reason:** no `blocked_by` value fits a claim that can't be judged because a parent claim was not reproduced. I used `other`.
2. **Any numbering gives the same answer:** the protocol doesn't say whether such a claim can be judged. I followed the criterion, blocked it, and put the results in the notes.
3. **Claims of absence:** step 3 says several readings don't apply to them, but step 1.6 says to run every reading. I ran them all, judged on the main one, and marked the outcome as assumed where they differed.
4. **Seeds and costly shared steps:** repeating a 27-minute preprocessing five times doesn't fit the time limit. I repeated only the clustering and permutations, and recorded that.
5. **Shared preprocessing seed:** seeds are defined per claim, not for steps that many claims share. I used the seed of `fig2-static-strength-lower`.
6. **Repeated people:** the severity table covers one recording stored as two, not one person under two ids with different recordings. I rated it `major`, because the A suffix is a hint.
7. **Result text needs a full re-run:** conclusions sit in the notebook, so correcting one number cost another 48 minutes.

## 4. Runtime and failures

- **Runtime:** the final notebook took 48 minutes: about 27 for cleaning the recordings, 3 for the head model, and 15 for clustering and the scan over k.
- **Two full runs:** the first also passed, but one sentence quoted p = 0.041 where the run gave 0.047. I corrected it and ran again; all 33 plots came out identical.
- **Small instability:** k-means in one variant (the cross-spectrum within windows) shifts slightly between environments. No outcome changes.
- **Not done:**
  - The variants without outliers for three blocked claims were not run.
  - The scan over k used only the main reading.
  - To save time, the k-means restarts ran on every tenth window and the best solutions were refined on all windows.
