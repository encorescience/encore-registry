**Basis.** I read all three notebooks with their outputs, `sharedstates.py`, the claims file (33 claims), the paper and its supplement. I queried the OpenNeuro API for the file list, README and small metadata files. I also read the authors' linked code and FSL's `smoothest.cc`.

I ran these helper functions on synthetic data, and all behaved as intended:
- `shift_time`, `glm`, `flame1`, `smoothness`/`clusters` and `ovo_weights`.
- `mvpa` on pure noise: recall was about 0.35 (SE 0.01), so there is no sign of leakage.

Chance is 1/3 in both the paper and the notebook; the permuted means are 0.329–0.337.

"Reading (a)" means a 100 s high-pass filter with no confounds. Where the readings disagree I adopt (a), as the notebook does. The paper does not settle this choice.

Cell prefixes: W = `within_subject_decoding`, M = `standard_space_maps`, O = `optimization_set`.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| fig3-self-above-chance | reproduced | W19: no permuted mean reaches the observed one in any class, reading or variant. The observed values are 16–23 SD above the null. |
| fig3-self-precision-values | reproduced | W21: 0.576/0.567/0.660. All three are within tolerance under every seed and reading. |
| fig3-cross-above-chance | reproduced | W23: observed 0.559/0.549/0.548 against permuted maxima of 0.400/0.374/0.389. This holds under every reading. No subject has a class that is never predicted. |
| fig3-cross-precision-values | not_reproduced | W25: all three values are about 0.11 too high and outside tolerance under every seed and reading. |
| figs5-self-recall | reproduced | W27: all classes are significant and within tolerance under (a), motion and derivatives. Without a high-pass filter, action is 0.601 (limit 0.594), which gives partial. |
| figs5-cross-recall-action-situation | partially_reproduced | W29: both classes are significant. Situation matches, but action is 0.54–0.60 against 0.40 under every reading. |
| figs5-cross-interoception-rarely-predicted | partially_reproduced | W31: the order of predicted counts and recall below 1/3 hold. Recall (0.20–0.24 against 0.14) and the share called situation (0.41–0.48 against 0.59) miss. |
| figs6-self-cross-uncorrelated | not_reproduced | W33: under (a), r is 0.47–0.61 with p 0.004–0.038 in five seeds, but p = 0.071 in the 300-iteration run. Without a high-pass filter p = 0.138. Fragile. |
| figs6-cross-scores-two-groups | partially_reproduced | W35: 14–17 subjects are above 0.45, but only 1–2 are at or below 0.333 (at least 3 needed). With motion regressors there are none, which gives not reproduced. |
| tables3-all-subjects-above-chance-self | not_reproduced | W37: sub-08 scores 0.286–0.335 under (a), at or below 1/3 in four of six runs. Without a high-pass filter the lowest score is 0.425, which would reproduce it. |
| tables3-no-session-effect | not_reproduced | W39: difference +0.15 to +0.18, p 0.002–0.007 under (a). It is not significant without a high-pass filter (0.116) or with motion regressors (0.365). |
| tables3-no-optimization-set-effect | not_reproduced, low confidence | W41: p 0.019–0.035 under (a), but on the 12/8 split, which is not the criterion's (B1). The other three readings give p above 0.08. |
| figs7-other-to-self-precision | partially_reproduced | W43: all classes are significant. Situation (0.55–0.58 against 0.49) is always out of tolerance. |
| figs7-other-to-self-recall | partially_reproduced | W45: interoception is significant. Action is below chance (0.28, p = 0.9975), situation is significant when it should not be, and no value is within tolerance. |
| figs8-condition-average-self | reproduced | M34: with 1000 permutations all six scores are below 0.05/3 under both scorings, and 6 of 6 values match. One 160-permutation seed gives p = 0.0187 for action recall. |
| figs8-condition-average-cross | partially_reproduced | M36: action and situation are significant in both metrics. Interoception precision is also significant, and only 1 of 6 values matches. |
| figs3-optimization-self | reproduced | O9: 0.560/0.542/0.656, all p < 0.0001 and within tolerance. Only reading (a) was run (B4). |
| figs3-optimization-cross | partially_reproduced | O11: action and situation are significant and interoception is not. Action (0.505) and interoception (0.444) are outside tolerance. |
| figs2-optimal-parameters | not_reproduced, low confidence | O13: the run with most iterations matches 0 of 3 steps, so it fails whatever the untested ICA step gives. Margins are within Monte Carlo noise (B5). |
| figs1-self-success-no-difference | blocked (data_missing) | There are no success ratings in the snapshot. |
| figs1-other-success-interoception-lower | blocked (data_missing) | Same reason. |
| fig4-weight-regions | partially_reproduced, low confidence | M38: 11–14 of 16 regions, but only with a null extrapolated to 100 000 iterations. As computed it is 1/16, and the second reading gives 0/16 (B2). |
| fig5-self-action-vs-interoception | partially_reproduced | M9: 4/6; MFG and SFG are missing. Without a high-pass filter it is 0/6. |
| fig5-self-action-vs-situation | partially_reproduced | M11: 11/12. MFG has 11 voxels where 20 are needed. With motion regressors it is 12/12. |
| fig5-self-interoception-vs-action | partially_reproduced | M13: 3/4; the insula is missing under every reading. |
| fig5-self-interoception-vs-situation | reproduced | M15: 12/12 in 9 of 10 readings. ACC is missing once. |
| fig5-self-situation-vs-others | partially_reproduced | M17: 12/13; the hippocampus is missing under every reading. |
| fig5-other-action-vs-interoception | reproduced | M19: 10/10 in 9 of 10 readings. |
| fig5-other-action-vs-situation | reproduced | M21: 10/10 in 8 of 10 readings. The frontal pole is missing without a high-pass filter. |
| fig5-other-interoception-vs-action | reproduced | M23: left frontal pole has 934 voxels, and is present under every reading. There is an extra PCC/precuneus cluster that the paper does not list. |
| fig5-other-interoception-vs-situation | reproduced | M25: 7/7 under every reading. |
| fig5-other-situation-vs-others | partially_reproduced | M27: 10/11 under (a); mPFC is missing under every reading. |
| fig5-other-interoception-no-insula | reproduced, fragile | M29: no significant insula voxels at z > 2.7. At z > 2.58 the left insula has 82 (see B6). |

**Blocked claims, checked in the archive.** The snapshot has 13,343 files.
- `participants.tsv` has only sex, age and validation session.
- The events files have only onset, duration and trial type.
- There are no behavioural, phenotype, log or spreadsheet files, including under `derivatives/`, which holds fMRIPrep, FreeSurfer, MRIQC and physiology output.
- No part of either claim can be tested.

## B. Problems

1. **[affects a conclusion] W41, `tables3-no-optimization-set-effect`.** The criterion asks for 13 against 7, with 12 against 8 as a variant.
   - Only the variant is run. The text notes the mismatch but does not say that the criterion's test was skipped.
   - I used the rounded seed +0 scores in W37 and moved each of the eight possible subjects into the set in turn. p ranges from 0.003 to 0.17, and is below 0.05 for five of the eight.
   - The outcome therefore depends on which subject is the thirteenth.
   - The authors' repository prints age and sex per subject, which might settle it. I did not pursue that link, because the dataset README says identifiers were shuffled for anonymity.

2. **[affects a conclusion] M38 and `job_group`, `fig4-weight-regions`.** The partial outcome rests only on `perm_100k`, a formula that extrapolates the null to 100 000 iterations. The true weights stay at 400–1000 iterations.
   - Finite-iteration noise therefore remains in the true map but is removed from the null, which favours positive t-values.
   - The control "one permuted run in place of the true one, scaled null" compares `perm_100k` with itself. It gives t = 0.00 by construction and checks nothing.
   - The useful control is `perm2_signed` against `perm_100k`.
   - The occipital pole, the paper's second-largest region (1714 voxels), has 0 voxels.

3. **[affects a conclusion] `Warp`, `to_mni`, `atlas`; fig5 and fig4.** Maps are moved to MNI152NLin2009cAsym, fMRIPrep's template. They are then read with Harvard-Oxford, gray-matter and brain masks in FSL's MNI152 space.
   - These templates differ locally by up to a few millimetres.
   - The notebooks call both "MNI" and never state the mismatch.
   - Several outcomes turn on one region, for example MFG at 11 of 20 voxels (M11), the hippocampus (M17) and mPFC (M27).

4. **[affects a conclusion] O6, `job_optimization`, W43/W45, M34/M36.** The claims file says each reading of O1 and O2 is run.
   - For figs3, figs2 and figs7 only reading (a) is run. For figs8 the other readings have scores but no p-values.
   - O6 says the criteria do not ask for them, but the file's opening comment does.
   - It could matter for `figs3-optimization-self`. Dropping the high-pass filter raised situation precision by about 0.05 in the validation set (W15). Here situation is 0.656 with an upper limit of 0.671.

5. **[affects a conclusion] O3/O13, `figs2-optimal-parameters`.** The grid uses 120 iterations, and 25 for the other seeds, where the paper used 1000 or 5000.
   - The winning margins are 0.0001–0.010, and the best option changes with every seed.
   - Seeds give both "not" and "partially" reproduced, so the optimum is not resolved.
   - The ICA step was not run. This is disclosed.

6. **[affects a conclusion] `smoothness`, used by `clusters`.** The docstring says it follows FSL's `smoothest`, but it omits the degrees-of-freedom correction there, `dLh *= interpolate(dof)`, a factor of 1.067 at 19 df.
   - Critical cluster sizes are therefore about 5–6% too large.
   - This could flip `fig5-other-interoception-no-insula`. At z > 2.7 the left insula has 114 voxels before correction, the critical size is 213, and the cluster survives at 2.58.
   - It could also affect the 0/6 result in M9.

7. **[affects a conclusion] W15, W33, W37.** With 300–400 iterations instead of 100 000, runs of the same reading fall on both sides of the cut-off. This happens for `figs6-self-cross-uncorrelated` (p 0.004–0.071) and `tables3-all-subjects-above-chance-self` (sub-08, 0.286–0.335). The reduction is disclosed, but no run settles either claim.

8. **[does not affect a conclusion] W19, W23, W43.** p-values are printed as 0.0000 with 500, 400, 60 or 40 permutations. They should read as below 1/N. The printed "P < 0.001" cannot be checked with 500 or fewer. The distances from the null are large enough for the significance calls.

9. **[does not affect a conclusion] W19, V1.** The V1 scores are tested against the null of the main pipeline, not a V1 null.

10. **[does not affect a conclusion] `to_mni` with the gray-matter mask.** The mask (269,412 voxels) is larger than the MNI brain (228,453), so many features are constant zeros.
    - They enter the z-scoring across voxels and increase the number selected.
    - The authors' condition-average code also keeps zeros. In figs3 the T1w variant gives the same outcomes.
    - The notebooks do not mention it.

11. **[does not affect a conclusion] M32.** Folds follow file order to match the authors' code, but the README says subject identifiers were shuffled. These are not the authors' folds. The 20 random foldings do not change the picture.

12. **[does not affect a conclusion, as far as the outputs show] `load_run`.** fMRIPrep's fieldmap-less distortion correction is an addition to the paper's pipeline. It is stated only in the helper's docstring, not in the notebooks. Its effect on the high cross-analysis precision is unknown.

13. **[does not affect a conclusion] Claims file, opening comment.** It infers that both excluded subjects were tested once. In the dataset, the subject with an incomplete protocol (sub-21) has two sessions, and only 12 validation subjects have a second one. This is a conflict between Supplementary Table 3 and the archive. I found no misreading of the paper that changes a criterion.

## C. What I could not check

- **Thirteenth optimization-set subject.** Needed: the t-test for all eight possible 13/7 splits, under each seed and reading.
- **Whether the Figure 4 map reflects iteration mismatch.** Needed: the map of `perm2_signed` against `perm_100k`, or true and permuted weights both run at several larger iteration counts.
- **Effect of the template mismatch.** Needed: region counts after a 2009cAsym-to-FSL MNI152 transform, or with an atlas in 2009cAsym space.
- **Effect of the smoothness correction.** Needed: the size and p of the largest non-significant clusters, especially the one reaching the left insula in M29.
- **Convergence of the borderline claims.** Needed: runs with several thousand iterations for sub-08 and for the self/cross correlation, under each reading.
- **O1/O2 for figs3 and figs7.** Needed: the same tables under the other three readings, and permutation p-values for them in figs8.
- **Slice timing and normalization quality by subject.** I saw only summary correlations (0.934–0.973) and coverage counts. Overlays or per-subject values would allow a check.
- **Real data.** As instructed, I did not download the images or re-run the notebooks. The numbers above are the notebooks' own, except for the 13/7 sweep and the synthetic tests.
