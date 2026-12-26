**Verifier report, round 2: Widge et al. 2019, ds001784 v1.1.2**

Cell numbers count all cells from 0. The claims file has 39 claims and the attempt record covers the same 39: 17 reproduced, 7 partially reproduced, 8 not reproduced, 7 blocked. The Summary (cell 134) and README agree with these counts. I did not re-run the notebook.

## 1. Outcomes

**I agree with all 39 stated outcomes.** Each follows from its criterion and the printed output. These need a comment:

| Claim | Comment |
|---|---|
| `fig3d-dbs-theta-aifg-resp` (reproduced) | It passes in 3 of 5 seeds, and corrected p is 0.039 with 10,000 permutations (cell 51). It is correctly marked seed sensitive. |
| `figs1-no-eeg-dbs-interference-interaction` (reproduced) | It fails in 3 of 5 seeds. The claim's first seed (0.060) and 10,000 permutations (0.068) support the outcome (cell 109). |
| `fig4g-interference-arousal-only` (partial) | This is right under the protocol's seed rule, but it is the weakest outcome. The 10,000-permutation run gives not reproduced (cell 97), and the notes say so. |
| `figs3-dbs-theta-left-favored` (reproduced; round 1: not reproduced) | It holds under all five seeds, with a lowest left share of 50.1% (cell 57). See 2b for the stated reason for the change. |
| `figs7-interference-alpha-beta-timing` (partial) | The outcome rests on a rule this attempt added. The rule is now stated, and so is the strict reading (not reproduced). |

**Assumptions (`assumed: true`).** All three are stated and reasonable.
- **`fig3cd-task-theta-aifg`:** the sentence is taken to mean all trials together. The paper's own OFF curve dips below zero, which supports this.
- **`results-aifg-largest-theta-effects`:** the task effect is measured from 0 to 400 ms. The outcome is the same in every variant.
- **`figs4c-resting-theta-per-subject`:** a change means p < 0.05 over a subject's epochs. This decides the outcome, because the 1 dB reading gives the paper's counts. The notes say so.

**Claims file.** I found no misreading of the paper that bears on an outcome.

## 2. Sentences against the outputs

The number quoted in each "**Result:" conclusion matches its cell. The record's notes repeat the conclusions word for word, with open questions added to three. The exceptions are below.

**a. Effects of the seed are reported as effects of a variant.** The variants of the band-power tests use the first seed of `fig3c-dbs-theta-aifg-stim`. The main results of `fig3d`, `fig3ef`, `figs3` and `fig3g-theta-cluster-timing` use other seeds. Cell 37 says this, but the comparisons ignore it.
- **Cell 52 and the `fig3d` notes:** "it is not significant ... without the ratings either". The main analysis also fails under that seed (corrected p 0.056, cell 51), so this shows no effect of the ratings.
- **Cell 67 and the `fig3g-theta-cluster-timing` notes:** "leaving out the ratings does so for the second (99.5%)". Under the same seed, the main analysis has response-locked theta clusters in right dACC, right mCC, left pMFG 1 and right pIFG, and none in left aIFG (cell 39). Their masses imply about 99.5% as well. The shift comes from the seed.
- **Cell 132:** "Leaving the norms out changes `fig3d-dbs-theta-aifg-resp` and `fig3g-theta-cluster-timing`". This is unsupported for the same reasons. The outputs show no effect of the ratings on any outcome.
- **Cell 58 and the `figs3` notes:** 57.4% is set against variants of 44.0 to 50.0%. Under the variants' seed, the main clusters in cell 39 give 50.5%, so most of the gap to the 50.0% and 48.5% variants is the seed.
- **Cell 130:** "with the first seed of its test" should say the first seed of one claim per family.

**b. Two outcome changes are credited to the sub-01 registration without support.** The noise covariance changed in the same round. The first registration was run only on the coarse mesh, so `coarse` is its proper comparison.
- **`fig4g` response:** "With the registration of sub-01 corrected, interference has clusters in mCC and left SFG". On the coarse mesh, the first registration has clusters in left and right mCC (partial), and the corrected one has none (not reproduced) (cell 97).
- **`fig3g-dbs-separate-from-interference` response:** "With the corrected registration interference has midline clusters". Cell 106 shows the opposite on the coarse mesh: 2 labels with the first registration and 0 with the corrected one.
- **`figs3` response:** "With it corrected the left share is 57.4%". On the coarse mesh the correction moves the share from 48.5% to 50.0%, and both are not reproduced (cell 57).
- **Cell 58:** "as in the first version of this analysis, it is 48.5%". The first version gave 45.4%. The 48.5% comes from the coarse mesh with the new covariance.

**c. Smaller points**
- **Cell 98 and the `fig4g` notes:** "Four of the five seeds give them". Only left mCC and left SFG recur in four seeds. Right mCC appears under the first seed only (cell 97).
- **Cell 73 and the `figs2cd` notes:** "The non-phase-locked part is the larger in 7 of the 8 subjects". This holds for absolute size only. By the criterion's comparison, an increase, it is 6 of 8, because sub-02 shows a decrease of 0.65 dB (cell 72).
- **README and cell 0:** "the task EEG and MRI of eight". The snapshot has T1w images of ten subjects, sub-09 and sub-12 included (cell 2). Eight have task EEG and FreeSurfer files.
- **README:** "It takes about 40 minutes". The run printed 18.0 minutes (cell 135).
- **Finding 8:** "Most FreeSurfer label files" have zero coordinates. Cell 16 reads three labels per subject, and 22 of those 24 files are zero. The finding should say it is a sample.
- **Finding 9:** it cites only the paper's "at least 2 min". The Methods also say "1 min each of eyes-open and eyes-closed", which fits recordings of 61 to 106 s. This is an inconsistency in the paper, and `data_missing` is doubtful as the kind.
- **Finding 10:** it lists only outcomes that move toward the paper under the code's normalization. `discussion-dbs-theta-medial-lateral` moves away, to partial (cells 60 and 131).

**Not checkable from the outputs:**
- that the round-2 changes were decided before their effect on the claims was seen;
- that MNE-Python 1.13 gives results that differ between processors (cell 37 says this is not shown);
- finding 7's statement about the paper's preprocessing code.

**Round-1 reasons in the record.** They are condensed but faithful, and all 39 outcomes are mine. There are two omissions:
- Problem 6 (norms in place of ratings) is attached only to `figs1d`. I raised it for the EEG regressions too.
- The "reviewed" line leaves out that I read the behavior and participants tables and tested the helper on synthetic data.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 normalization | Resolved. Both versions are given in the conclusions and in section 9. |
| B2 head models | Resolved as far as the data allow. Skull, scalp threshold, registration and covariance are varied. |
| B3 sub-01 registration | Resolved. The 20-degree turn is shown (cell 18), a correction is made, and results without the subject are given. The correction assumes a usual cap position, which is stated. |
| B4 seeds | Resolved by the 10,000-permutation runs. `fig4g` does not survive its run. |
| B5 `figs7` rule | Resolved. |
| B6 ratings | Stated, and variants were added. The conclusion drawn from them is wrong (2a). |
| B7 resting state | Resolved. |
| B8 p-values | Resolved. |
| B9 trial counts | Mostly resolved. Also leaving out trials after a miss gives 243 excluded, against 247 in the paper. |
| B10 post-error flag, B11 weak criteria | Resolved. |

**What remains and bears on a conclusion**
1. Compare variants with the main analysis under the same seed, and correct cells 52, 58, 67, 130 and 132 and the matching notes.
2. Correct the reasons given for the changes in `fig4g`, `figs3` and `fig3g-dbs-separate-from-interference`. Crediting the registration would need a run on the main mesh that changes it alone.
3. The DBS theta result in left aIFG depends on sub-01. Without this subject there is no stimulus-locked cluster (cell 48). The notebook says this.
4. Failures on source evoked potentials still cannot be assigned to the paper. The notebook says this in its Summary and for `fig4c` and `fig3g-dbs-separate-from-interference`.

## 4. Critical findings

No finding in the attempt record is rated `critical`, and none gives `versions` or `fixed_in`. I would not raise any to `critical`: the outputs show no duplicated, mislabeled or misaligned recordings (cell 5).

Finding 3 (sub-01 fiducials) is correctly `major`. Its named cell (11) shows the 25 mm nasion and the points on the forehead. The 20-degree turn it also states is shown in cell 18, which the finding does not name.
