**Checker:** `claims/ramirez-haro-2026.yaml: 14 claims, 14 quotes, 0 statistical values, 0 problems`. The result was the same before and after my edits.

I read the file against the full paper text and the authors' repository at the cited commit (6749109). The quotes, sources, expected values and tolerances match the paper and are unchanged. The main findings each have a claim, and none comes from outside this paper. No `statistics` field is needed, because the paper reports only Bayes factors.

**Changes, by claim**
- **Opening comment (S):** I defined the standard error. The authors' notebook miscounts participants for category and object, so its bands are about 1.7 times (aligned) and 2 times (misaligned) too narrow. Those bands are now a variant.
- **Opening comment (T):** the 50 ms limit for an onset is now marked as this file's assumption.
- **All four behavioral claims:** the notebook's accuracy limit alone gives the paper's 112 participants in Experiment 1. Adding its reaction time limit would leave 111. Whether that limit was applied is now named as open, and both sets are run.
- **`fig2b-exp2-accuracy`, `fig2b-exp2-rt`:** the statements now say partial images, as the Methods do.
- **`fig4a-category-above-chance`, `fig4a-object-above-chance`:** there was no outcome when only one condition is above chance and its onset is out of tolerance. That case is now partially reproduced.
- **`fig4a-object-time-course`:** a condition with no run above chance now fails reading (a).
- **`fig4c-category-no-alignment-effect`, `fig4c-object-no-sustained-effect`:** the times with a Bayes factor above 1 are now reported beside the times the paper names.
- **`fig4c-object-brief-misaligned-advantage`:** the 300 ms bound is now marked as an assumption, since it is in neither the paper nor the code.

I also checked the file's remark that the printed behavioral Bayes factors come from the code's unpaired test, not the paired test in the Methods. My calculation for a zero effect supports it: 0.37 and 0.51 at the two sample sizes, against near 0 for the test as the Methods state it.

**Still open**
- The published figures were not available, only their legends and the notebook's drafts.
- The paper gives no Bayes factor threshold, minimum duration, or measure for the time courses and peaks. Outcomes that turn on these rest on assumptions.
- The paper's overall accuracy of 0.50 in Experiment 2 does not fit its 60% exclusion rule, and it does not explain this.

**Ready:** yes, the file is fit for an attempt (`ready: true`). Nothing was committed or pushed.
