The claims file is fit for an attempt (`ready: true`). I made eight corrections, recorded three problems I could not settle, and changed nothing outside `claims/karlsson-2009.yaml`. Nothing is committed or pushed.

**Checker result** (after my edits): `claims/karlsson-2009.yaml: 44 claims, 44 quotes, 37 statistical values, 0 problems`

**Changes, by claim:**
- **physically-possible-trajectories**: the criterion counted only significant replay events. That can't be right: the paper's 521 relevant events are more than the 256 significant awake events in Rests 2 and 3 (or 307 if Rest 4 is added). The two readings are now awake candidate events in Rests 2 and 3 (580), or in all rests.
- **ca3-gt-ca1-pairwise**: the supplement doesn't say which cells were used, so two readings are now named: E1 cells with no E2 field (as in Fig. 4m), or all E1 place cells.
- **fig5-first-cell-rest4-awake-not-quiescent**: the paper names no test for the rest-box comparison. The file had recorded it as a rank-sum test; it now says "not named", with rank-sum taken from the E2 comparison in the same paragraph.
- **supp12-e2-replay-first-cell-rest4**: added the main text's statement that quiescent E2 replays showed no first-cell effect, to the statement, quote and criterion.
- **rest4-independence**: added the supplement's finding that E1 p-values were not related to the number of active E2 cells. Also named as open whether the p-value difference is taken on raw p or -log10 p.
- **instability-control**: the paper prints a positive R for "stability" but defines an instability measure, so the sign of R is unclear. The criterion now matches the direction the paper states: more stable events go with more significant replay.
- **supp11-five-spike-local-rate**: the paper contradicts itself about Rest 2. The criterion now reports Rest 2 without letting it decide the claim.
- **Header note O6** (which test produced the Z values): added that a Fisher z test also reproduces the printed Z = 7.00 in decay-control. Also noted that 182/442 gives Z = 15.45, close to the 15.48 the paper prints for 256/580.

**What remains open** (recorded in `checks`):
- **rest1-minimal-replay**: the paper prints "all p's > 10−10". The file treats this as a misprint for "<"; the Z values support that, but the paper doesn't confirm it.
- **Unmatched Z values**: several printed Z values can't be reproduced from the paper's counts with any standard test (6.01, 9.34, 8.57, 0.50, 0.68). Claims are judged on direction and p, not on Z.
- **Rest 2 contradiction**: the main text says Rest 2 showed a similar trend; the Supplementary Fig. 11 legend says the effect was not seen in Rest 2.
- **behavior-alternation and choice-point-replay**: these rely on thresholds and zones the paper never gives (what "nearly 100%" means, how big the choice point is). The criteria list them as stated choices.

Every main finding has a claim. All claims come from this paper and its supplement; the dataset description is used only to identify the data.
