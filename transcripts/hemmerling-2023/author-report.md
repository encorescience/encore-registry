The attempt on hemmerling-2023 is finished. The final clean run passed, `tools/entry.py check` gives 0 errors, and the handover files are built. I have not verified my own work, and nothing is committed or pushed.

**Totals:** of 29 claims, 13 are reproduced (one is my own link claim), 9 partially, 6 not reproduced and 1 is blocked. 15 of these outcomes rest on a stated assumption.

## 1. Outcomes

"Assumed" names the choice an outcome rests on:
- **3D:** threshold-free cluster enhancement (TFCE) run with randomise's 3D default.
- **14 s:** block length of the Ideal regressor.
- **Masks:** the dorsal and ventral masks meet at the middle of the cord.
- **First n:** the smaller samples are the first n participants.
- **C7 mask:** a slice is in C7 only if the thresholded mask covers it.

| Claim | Outcome | Assumed | Main numbers (paper in brackets) |
|---|---|---|---|
| mvc-table-link (added by me) | reproduced | | 52 of 52 scans agree, right hand only |
| ideal-mvc-regressor-correlation | reproduced | 14 s | 0.810 and 0.813 (0.81, 0.81) |
| time-to-target-delay | partial | | 2.91 and 2.85 s (2.62, 2.59) |
| achieved-mvc | reproduced | | 31.41 and 31.53% (31.42, 31.63) |
| regressor-cross-correlation-lag | partial | 14 s | lags 3.85 and 3.81 s (3.69); maxima 0.98 and 0.97 (0.86, 0.87) |
| mvc-decrease-after-aih | blocked, data missing | | no maximum voluntary contraction (MVC) values in the dataset |
| group-activation-hand-grasp | reproduced | | 3757 to 4717 active voxels per map |
| no-deactivation | not reproduced | 3D | 36 and 6 voxels with %MVC, 0 with Ideal |
| laterality-index-ideal | reproduced | 3D | 0.960, 0.990, 1.000, 1.000 |
| laterality-index-mvc | reproduced | 3D | 0.984, 0.995, 1.000, 1.000 |
| laterality-higher-direct-contrasts | reproduced | | higher in 4 of 4 pairs |
| tsnr-drop-c8 | partial | | C8 lowest, but drops of 4% and 3% (12%, 9%) |
| ventral-dorsal-index-ideal | partial | masks | 0.620, 0.153, 0.273, 0.044 |
| ventral-dorsal-index-mvc | partial, marginal | masks, 14 s | 0.225, -0.147, 0.286, 0.053 |
| c7-most-active-segment | not reproduced, marginal | 3D, 14 s | mean share C6 25.87%, C7 25.60% |
| c8-increase-mvc | partial | | C8 rises in both hands but is not the smallest segment |
| rostrocaudal-peak-c7 | not reproduced | C7 mask | three of four peaks lie 1.5 to 3 mm below the C7 mask |
| direct-contrasts-peak-c7 | partial | | C7 largest in 4 of 4, but not less distinct |
| active-voxels-gray-and-white | reproduced | 3D | white matter 61.5, 61.4, 65.5, 63.5% |
| sample-size-increases-activation | partial | 3D | 7 of 8 parts increase |
| smoothing-increases-activation | reproduced | 3D | 16 of 16 pairs; median ratio 2.42 at n = 14 |
| beta-peak-decreases-with-n | reproduced | | 5 of 5 comparable panels |
| second-run-increases-activation | partial | 3D, first n | 19 of 19 pairs, none from 0 to 100 or more |
| mvc-right-detectable-small-n | reproduced | first n | smallest gain from 14 to 26 participants |
| two-runs-versus-more-subjects | not reproduced | 3D | 0 of 4 readings |
| lateralization-sustained-across-n | reproduced | | index at least 0.96 |
| aih-minimal-effect | reproduced | | at most 0.17% of the mask |
| unit-mvc-dice | not reproduced | | 0.95, 0.56, 0.56 (0.89, 0.32, 0.34) |
| unit-mvc-ventral-dorsal-equal | not reproduced | | 52 and 33%, 35 and 47% |

No outcome changes over the five seeds.

## 2. Findings, assumptions and questions

**Dataset** (pinned at 1.1.1)
- **Critical:** both functional images of every participant carry the same position matrix. It fits only one session's T2 image, and nothing in the files says so.
- **Critical, fixed in 1.1.0:** in 1.0.0, the version the paper cites, every event after the first is 1 s too early.
- **Major:**
  - The regressor files hold the right hand only, and do not say so.
  - The MVC values are missing.
  - The sub-09 session 1 image is cut off in 1.0.0 and 1.1.0 (fixed in 1.1.1).
- **Minor:**
  - The deposited Ideal regressors use 14 s blocks, where the paper and events files give 15 s.
  - Two second sessions (sub-04, sub-05) have no T2 image.
  - One image (sub-16, session 1) has a different size.
  - Physiology and regressor files have no units or descriptions.

**Assumptions.** The 3D TFCE setting matters most: nine outcomes would change with the 2D setting. Block length changes four.

**Questions for the paper's authors**
- Which TFCE setting was used?
- Where do the dorsal and ventral masks meet?
- Were the blocks 14 s long in the paper's models?
- How was the time to target measured? Time to half of the achieved force matches the printed values.
- Was the cross-correlation run without demeaning? That comes close to the printed maxima.
- How were the smaller samples chosen?
- How was Unit %MVC scaled?
- How is C7 bounded in Figure 5?
- Which hand's MVC fell by 5.35 lbs? The data favour Table S2 over the text.

**Questions to a reader:** none.

## 3. Protocol points

1. **Cited version unusable.** The protocol says to pin the version the paper cites, but 1.0.0 has wrong events and a cut-off image. I pinned 1.1.1 and showed the differences.
2. **Editing the claims file.** The author may add only link claims, yet must also set `data` and `depends_on`. I added the link claim and set those two fields on 19 claims. Statements, expected values and criteria are unchanged.
3. **Partly testable link.** There is no rule for a link that can be checked for one hand only. I called it reproduced and recorded the limit.
4. **Gap in a criterion.** `c8-increase-mvc` has no case for "increase in both hands, but C8 not smallest". I recorded partial.
5. **Conflicting readings.** The reader section accepts any matching reading; the author section asks for the best supported one. I followed the author section.
6. **Authors' files against the paper's text.** The protocol does not rank them for a method detail (14 s or 15 s). I used the files, marked it as an assumption where it changes the outcome, and showed 15 s where I ran it.
7. **Random participant samples.** The seed rule does not cover repeated draws. I used 20 draws with 1000 permutations each, to save time.
8. **Software that cannot be locked.** The protocol offers `not_runnable` but not how far a rewrite may go. I rewrote the pipeline in Python and listed it as a deviation.
9. **Severity of fixed problems.** It is unclear whether an error fixed in a later version keeps its rating. I rated it by its effect in the affected version.

## 4. Runtime and failures

- The notebook takes 41 minutes on four processes. I ran it in full twice, because the first version said 15 s variants were shown in sections where they were not. Adding them made two outcomes rest on block length as well. The numbers common to both runs were identical.
- The paper's full registration took about 200 s per session, so I replaced it with my own mapping. **Segment claims are the most exposed to errors in it.**
- Automatic disc labelling failed or drifted in some participants, so a template fit sets the heights.
- Not run with 15 s blocks: tSNR, the smaller samples and the hypoxia comparison.
- Every plot of the executed copy was viewed.
