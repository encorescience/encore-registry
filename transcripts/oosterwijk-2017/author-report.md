The attempt on Oosterwijk et al. (2017) with ds002547, snapshot 1.1.0, is finished. Of its 33 claims, 12 are reproduced, 13 partially reproduced, 6 not reproduced and 2 blocked. The entry's checks pass, a clean run of all three notebooks passed, and the handover package is built. Nothing is committed or pushed, and I have not verified my own work.

## 1. Outcomes

"A" means the outcome rests on an assumption. "S" means it changes with the random seed.

| Claim | Outcome | | Main numbers (paper in brackets) |
|---|---|---|---|
| fig3-self-above-chance | reproduced | | none of 500 permutations reaches the scores |
| fig3-self-precision-values | reproduced | | .576 .567 .660 (.55 .55 .67) |
| fig3-cross-above-chance | reproduced | | none of 500 permutations reaches the scores |
| fig3-cross-precision-values | not reproduced | | .559 .549 .548 (.45 .44 .44), higher than printed |
| figs5-self-recall | reproduced | A | .576 .556 .673 (.54 .55 .67) |
| figs5-cross-recall-action-situation | partial | | both significant; action .597 (.40), situation .753 (.72) |
| figs5-cross-interoception-rarely-predicted | partial | | same pattern; .208 (.14), .457 (.59) |
| figs6-self-cross-uncorrelated | not reproduced | A | r = .48, p = .033 (r = -.04) |
| figs6-cross-scores-two-groups | partial | A | 14 subjects above .45, 1 at chance or below |
| tables3-all-subjects-above-chance-self | not reproduced | A S | 19 of 20; sub-08 scores .309 |
| tables3-no-session-effect | not reproduced | A | p = .005 (.10) |
| tables3-no-optimization-set-effect | not reproduced | A | p = .022 (.35) |
| figs7-other-to-self-precision | partial | A | .456 .384 .576 (.41 .37 .49), all significant |
| figs7-other-to-self-recall | partial | A | .280 .595 .434 (.39 .41 .36) |
| figs8-condition-average-self | reproduced | A S | six of six scores significant and within tolerance |
| figs8-condition-average-cross | partial | A | interoception precision is significant too |
| figs3-optimization-self | reproduced | A | .560 .542 .656 (.53 .54 .61) |
| figs3-optimization-cross | partial | A | .505 .444 .479 (.43 .33 .44) |
| figs2-optimal-parameters | not reproduced | A S | 0 of the 3 steps run match; margins of .01 or less |
| figs1-self-success-no-difference | blocked, `data_missing` | | no success ratings |
| figs1-other-success-interoception-lower | blocked, `data_missing` | | no success ratings |
| fig4-weight-regions | partial | A | 14 of 16 regions |
| fig5-self-action-vs-interoception | partial | A | 4 of 6 regions |
| fig5-self-action-vs-situation | partial | A | 11 of 12 |
| fig5-self-interoception-vs-action | partial | A | 3 of 4, no insula |
| fig5-self-interoception-vs-situation | reproduced | A | 12 of 12 |
| fig5-self-situation-vs-others | partial | A | 12 of 13, no hippocampus |
| fig5-other-action-vs-interoception | reproduced | A | 10 of 10 |
| fig5-other-action-vs-situation | reproduced | A | 10 of 10 |
| fig5-other-interoception-vs-action | reproduced | | left frontal pole present |
| fig5-other-interoception-vs-situation | reproduced | | 7 of 7 |
| fig5-other-situation-vs-others | partial | | 10 of 11, no mPFC |
| fig5-other-interoception-no-insula | reproduced | | 0 voxels at z = 2.7; 82 at z = 2.58 |

## 2. Findings, assumptions and questions

**Dataset findings**
- **Major:** the subjects' success ratings are not in the snapshot.
- **Minor:**
  - 26 subjects are deposited and the paper has 22. Five have no age or validation session, with no reason given.
  - sub-14 has no other-focused run, and session 1 of sub-21 lacks its second self-focused run.
  - The events files do not name the sentence or image shown.
  - The optimization sessions are not marked.
- All 115 runs match their own event file best, so sub-08's low score is not a mix-up of files.

**Assumptions**
- The first-level models use a 100 s high-pass filter, no confounds and no derivatives. Eleven outcomes change under another reading. The three failed claims of absence (figs6-self-cross-uncorrelated and the two tables3 group comparisons) would each be reproduced without the filter.
- The two self-focused runs are combined with a fixed-effects average.
- sub-21's second session is the thirteenth optimization session.
- For Figure 4, weights are averaged with their sign, and the permuted average is scaled to 100 000 iterations. Unscaled, only 1 region is present and the claim would be not reproduced.

**Questions for the paper's authors** (recorded as findings)
- What were the high-pass filter, confounds and derivatives?
- How many permuted runs and iterations stand behind Figure 4, and were absolute values taken before or after averaging?
- How were runs combined, was registration linear or nonlinear, and which voxel threshold was used?
- How many tests did the Bonferroni correction cover?
- How was FIX trained, and what were the other settings in the first step of the parameter search?

**Question to a reader:** the claims file gives 14 against 6 subjects for the session comparison. Supplementary Table 3 and the dataset both give 13 against 7, which I used.

## 3. Protocol points that were unclear, and what I did

1. It does not say what to do when a claim's criterion does not ask for the other readings of an open detail. I ran the main reading only and marked the outcome as assumed.
2. The one-seed-per-claim rule does not fit several claims that share one expensive analysis. They share the seed of the first claim.
3. Repeating a costly permutation test under four more seeds was not feasible. For the within-subject tests I repeated the scores and split the permutations into quarters.
4. It does not cover p-value bounds that too few permutations can't resolve (p < 0.001 with 500). I report the count and, for the main self-analysis, the distance from chance in SDs.
5. The Figure 4 result depends systematically on the number of iterations, though the claims file calls that only Monte Carlo error. I show the map scaled and unscaled.
6. The criterion's split of 13 against 7 for the optimization set can't be formed from the dataset. I used 12 against 8, which the criterion names as a variant.
7. One step of figs2 (ICA) could not be run. I still judged the claim, because that step could not change the outcome.
8. Listing the `id` of every file read in the header is impractical for hundreds of files. The second code cell prints them.
9. The header table comes before the results and stays in the verifier's copy. It says only "tested" or "blocked".
10. The target of under ten minutes per notebook can't be met for this analysis. All three are under the limit of sixty.

## 4. Runtime and failures

- The clean run took 67 minutes: 29, 19 and 18 per notebook. Its numbers match the development run exactly.
- An early run was slowed by too many threads. A longer one, at 1300 permutations, hit a one-hour limit and saved nothing.
- I then cut the settings to 400 iterations and 500 permutations, against 100 000 and 1300 in the paper. This is recorded as a deviation.
- MELODIC/FIX was not run, and FSL's steps were rewritten in Python.

The record is `attempts/oosterwijk-2017-01.yaml`, the reader question is `questions/oosterwijk-2017.yaml`, and the entry is `entries/oosterwijk-2017/`. The verifier's package is in `executed/oosterwijk-2017/handover/`.
