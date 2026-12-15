I've worked through every point in the round-1 report. The entry re-ran cleanly with `python tools/entry.py all` (maze notebook 36 min, sleep 17 min, odor 37 min), `entry.py check` passes, and the record validates against the schema. Nothing is committed.

**The main fix (problem 1).** The verifier was right that round 1 used the wrong RSC population. The claims file fixes the code's rule for every claim: in RSC, every unit not labelled narrow interneuron, which gives the paper's 708 RSC cells. Round 1 used only the 207 units labelled pyramidal. Every analysis now uses the correct population, and that changed nine outcomes:

| Claim | Round 1 | Now | What changed |
|---|---|---|---|
| fig1f-gini-decrease | not reproduced | reproduced | Page's L p = 1.7e-05 to 0.0023 under all twelve readings, medians in the order CA3 > CA1 > RSC |
| fig1g-rotation-within-vs-across | not reproduced | reproduced | Reading (b): 61.8° within against 74.2° across, p = 0.040; readings (a) and (c) still go the other way |
| ed5c-hippocampus-rotates-more | not reproduced | reproduced | CA1 > RSC, p = 0.020, the same under all five seeds |
| fig3b-members-fire-more | partially reproduced | reproduced | RSC members now fire more too, p = 6.2e-09 |
| fig3b-members-burst-more | reproduced | not reproduced | RSC members also burst more, so the "not in RSC" part fails |
| fig5b-post-sleep-reactivation | partially reproduced | reproduced | CA1-RSC NREM increase now holds; its ripple test gives p = 0.052, close to the 0.05 line |
| fig5b-pre-sleep-near-zero | not reproduced | partially reproduced | Signs and significance pattern match under reading (a); only one t value is within tolerance |
| ed17c-weights-stable-ca1-rsc | not reproduced | reproduced | p = 0.0049 |
| ed17d-ca1-ca3-aligns-after-maze | not reproduced | reproduced, still marked as resting on an assumption | p = 0.042 |

- **ed5b-ca3-rsc-rotation** stays not reproduced, now marked as resting on an assumption. The variants with the same number of dimensions for both angles give the opposite outcome. The existing question to the authors now asks how many dimensions the half-session window fits keep.
- **fig2c-weights-across-mazes** stays reproduced, but now under reading (b) (R = 0.485). Reading (a) dropped to 0.395, below the tolerance.
- **fig3c-members-deep:** I kept partially reproduced and recorded the disagreement. The verifier said not reproduced; the claim holds in CA1 only.

**Other fixes and outputs the verifier asked for**
- **Problem 2:** `matched_angles` now leaves out a comparison where a subspace fills the subsampled space. With the larger RSC population none does.
- **Problem 3:** added variants where both angles use the same number of dimensions (min(k1, k2), or the first dimension only) for fig1g, ed5a and ed5b.
- **Problem 4:** fig2d now takes multiunit activity as summed rates, as the paper's Results define it, with the z-scored sum as a variant. Its halves are now of trials, taken from position, since the files have no trial table.
- **Problem 5:** added shuffle nulls for the pooled correlations of fig1e and fig2c, and R per region and per session for fig2c.
- **Seeds:** ed5c's subsampling is now checked under all five seeds.
- **What the verifier could not check:** the notebook now prints each file's top-level groups, and clock checks of spikes against position, the ripple table and the odor table.
- **Odor notebook:** the odor claims (fig3d, ed10) moved to a new `odor_sessions.ipynb`, because with the larger RSC population the sleep notebook would have run over 60 minutes.
- The README, the summaries, and all conclusions and notes now match the final run. The round is recorded under `verifications`.

**New findings**
- **Critical:** in sub-M05 20240731, position and speed are about 6 s off the spike clock. CA1 spatial information peaks with spikes shifted +6 s (0.543 bits per spike against 0.139 at no shift). Another session of the same mouse peaks within 1 s of no shift, and ripples line up with the spikes at no shift in both. The verifier reviews this rating in round 2.
- **Minor:** no file holds a trials table.

**Not done, and why**
- The surrogate-test seed check still covers one session only. Repeating it on every session would add about four times its cost to each notebook.
- I did not rerun the analyses with sub-M05 20240731's position corrected for the 6 s offset. The maze analyses use the timestamps as given.
- The odor-table clock could not be established: overall firing does not change with the odor stimuli.
- The 16 blocked claims were not attempted in this run. The verifier gave them no outcome, so they have no entries under `verifications`.
- No question was added to `questions/gonzalez-2026.yaml`. The verifier reported no misreading of the paper, only that the claims file's header is ambiguous about RSC.
