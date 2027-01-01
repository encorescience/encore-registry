The attempt on Duncan et al. (2009) is finished: 17 claims reproduced, 13 partially reproduced, 1 not reproduced and 1 blocked. `entry.py check` gives 0 errors, the final clean run passed, and the handover files are built. Nothing is committed, and I did not verify my own work.

## 1. Outcomes
(A) means the outcome rests on a stated assumption.

| Claim | Outcome | Main numbers (paper in brackets) |
|---|---|---|
| behav-accuracy | reproduced | hits 0.833 (0.791), false alarms 0.0110 (0.011) |
| behav-dprime-category | reproduced (A) | F(3,132) = 156.9; words against objects p = 0.756 |
| behav-dprime-no-run-effect | reproduced (A) | p = 0.841; interaction p = 0.813 |
| behav-rt-category | reproduced | F(3,123) = 6.50, p = 0.0004 |
| behav-rt-no-run-effect | reproduced (A) | p = 0.870; interaction p = 0.364 |
| group-words-ventral-peak | reproduced | (-43, -51, -15), Z 8.41 (-42, -50, -20; 7.7) |
| group-objects-ventral-peak | partial | (-39, -48, -19), Z 9.54 (-40, -58, -20; 7.9) |
| group-ventral-objects-words-equal | reproduced (A) | Z 2.67; 3.50 to 3.62 without a high-pass filter, which would fail |
| group-objects-lateral-peak | partial | place matches, Z 8.67 (7.5) |
| group-words-lateral-peak | partial | place matches, Z 8.56 (6.9) |
| group-lateral-objects-over-words | partial | Z 7.93 (5.9) |
| words-over-consonants-group-only | reproduced (A) | group Z 5.23; 20 of 49 subjects have no active voxel |
| inter-words-all-have-peak | reproduced | lowest Z 3.24 (3.5) |
| inter-words-rostrocaudal-spread | partial (A) | SD 5.2, 6.5, 5.7 mm (5, 7, 5) |
| inter-words-peak-anatomy | blocked, `not_runnable` | needs labels by eye or from FreeSurfer |
| inter-words-distance-to-group | not reproduced (A) | 12.17 and 13.695 mm (15.2, lower limit 13.7); 22 of 24 readings reproduce it |
| inter-objects-all-have-peak | reproduced (A) | lowest Z 3.20 (2.7) |
| inter-objects-peak-anatomy | partial (A) | 42 lateral occipital and 3 fusiform per 45 (26 and 19) |
| inter-objects-distance-to-group | partial (A) | 10.8 and 10.5 mm (9.2) |
| intra-peak-distance | partial (A) | 8.7 and 7.5 mm (7.4 and 8.3) |
| intra-peaks-same-place | partial (A) | 15.6 and 16.5 per 45 (17 and 11) |
| intra-peaks-far-apart | partial (A) | 12.9 and 8.3 per 45 (12 and 12) |
| fig3a-overlap-lowest-threshold | partial | 0.699 and 0.741 (0.64 and 0.60) |
| fig3a-overlap-falls-with-threshold | reproduced (A) | falls at every step in both regions |
| fig3a-overlap-highest-thresholds | reproduced (A) | 0.396 and 0.278 (0.30 and 0.21); fails under the other exclusion rule |
| froi-missing-at-highest-threshold | partial | 2.8 and 12.9, or 13.8 and 20.2, per 45 (8 and 18) |
| fig4-fewer-and-separate-voxels | reproduced | active voxels fall to 12% and 15% |
| fig3b-contiguous-lowest-threshold | reproduced | 0.434 and 0.518 (0.50 and 0.45) |
| fig3b-contiguous-highest-threshold | reproduced (A) | 0.172 and 0.231 (0.27 and 0.21); words at the tolerance limit |
| fig3b-similar-to-fig3a | partial | methods differ by up to 0.265 (limit 0.165) |
| active-voxels-threshold-effect | reproduced | F(4,192) = 459 and 293 |
| active-voxels-no-run-effect | reproduced (A) | p = 0.196 and 0.832 |

## 2. Findings, assumptions and questions

**Dataset problems**
- **Critical:**
  - Three of the four `trial_type` labels are on the wrong condition in every events file with stimulus names.
  - The events of runs 1 and 2 are exchanged in sub-42 and sub-49.
  - sub-21 has sub-16's T1 scan.
- **Major:**
  - sub-43's events files hold two overlapping passes and no responses, and sub-41's run 2 events file is cut off.
  - The BOLD files of sub-13 run 1 and sub-18 run 2 are damaged.
  - Every run 1 has the same stimulus list, so the order of acquisition is unknown.
- **Minor:**
  - There are 49 subjects against the paper's 45, with no participants file, and some responses are missing.
  - The response columns are undescribed, and run lengths differ from the paper's.

**Assumptions**
- A 100 s high-pass filter, 1 mm voxels, a mask made of the named gyri, and grey matter from the template. I chose these before scoring and ran all 24 combinations.
- A subject lacks activation only when neither run has an active voxel.
- Contiguous regions are clustered first and then cut at 9 mm.
- Hit and false alarm rates of 0 and 1 are replaced by 1/(2N) and 1 - 1/(2N).
- Run 1 was acquired first.
- The threshold for words over consonants is p < 0.001.
- The Harvard-Oxford atlas stands in for FreeSurfer labels.

**Main limitation:** FSL 4.0 is replaced by my own Python version plus ANTs. First-level Z values on simulated noise are 6 to 15% too spread, and group Z values are 0.7 to 2.0 above the printed ones.

**Questions for the paper's authors**
1. What were the filter, voxel size, mask outline and segmented image?
2. How were rates of 0 and 1 treated?
3. When was a subject excluded for lack of activation?
4. How was the contiguous region built?
5. What test, and where, showed no difference between objects and words?
6. How were peaks given anatomical labels?
7. Were the lists counterbalanced, and which run came first?

There are no questions for a reader.

## 3. Protocol points
1. **Software that cannot be installed:** the protocol does not say what to do when the paper's software (FSL) cannot be locked. I rewrote its steps and recorded that as a deviation.
2. **Many crossed readings:** four open details gave 24 combinations, or 48 with the exclusion rule. The protocol does not say how to weigh them, so one adopted reading decides, even when 22 of 24 disagree with it.
3. **Results at a tolerance limit:** three outcomes turn on differences of about 0.005 or less. There is no flag for this, so the notes say it.
4. **No partial grade:** the words distance criterion goes straight from reproduced to not reproduced.
5. **Different number of subjects:** it does not say which subjects to use when the dataset has more than the paper. I used all 49 and checked the 45 with responses in both runs.
6. **Randomness inside tools:** the seed rule covers generators, not registration software. I fixed ANTs' seed and wrote a deterministic segmentation.
7. **Blocked claims:** `not_runnable` does not clearly cover labelling by eye. I used it and explained why.

## 4. Runtime and failures
- **Runtime:** the final run took 35 minutes on four cores, about 32 of them loading and preprocessing. That is over the ten-minute aim but under the 60-minute limit.
- **Runs:** I ran the full entry twice. The first also passed; I repeated it after fixing a warning, the stated runtime and the rounding of one result. The results were identical.
- **Failures during development:** some registrations were off by up to 13 mm, and the two damaged BOLD files would not load. Both are handled, and the two runs now align to within 0.5 mm in every subject.
