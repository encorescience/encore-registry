The claims file is ready for an attempt. I made 12 corrections and left two problems open. All the changes are in `claims/obando-2025.yaml`, with a `checks` entry at the end; nothing is committed.

**Checker result** (before and after my edits): `claims/obando-2025.yaml: 31 claims, 30 quotes, 42 statistical values, 0 problems`

**Changes, by claim**
- **Header, O2 (how coherence is coded):** settled as a proportion. The Table S1 and S2 coefficients are only possible that way; in percent, accuracy would go above 1 and decision time below 0. Updated `table-s1-accuracy-learning` and `table-s2-decision-time-learning` to match.
- **Header, O3 (the t0 subtracted to get decision time):** settled as the group mean of 310 ms, which the SI Methods state. A per-participant t0 is now a variant only. Every criterion that listed O3 as open now says 310 ms.
- **Header, new O9:** whether the Block 1 regressors are centered or scaled is not given anywhere. With an interaction in the model, this can change the main effects' signs. The readings are raw, mean-centered and z-scored. It is named in `fig4c-block2-threshold-regression` and `table-s6-dt-skill-and-learning`, and the claims built on those inherit it.
- **`table-s2-decision-time-learning`:** removed "with no main effect of coherence" from the statement. The paper does not claim it and the criterion does not judge it.
- **`fig3f-starting-threshold-similar`:** the criterion now says the paper gives no interval for "largely overlapped". The 89% interval comes from the SI's other figures and is marked as an assumption.
- **`fig4c-block2-threshold-regression`:** the inferred final threshold now only needs a positive posterior mean. The paper (Fig. S9 legend) claims its sign, not a credible interval above 0.
- **`table-s6-dt-skill-and-learning`:** now states decision time is in seconds, which the intercept of -0.225 implies.
- **`ddm-fit-sanity` and `table-s11-collapsing-bound-dic`:** the source said "DDM regressions, paragraph 3"; the passage is the last paragraph of that section.
- **`ddm-fit-sanity`:** added that the Table S12 prior caps Block 2 non-decision time at 0.01 s, so only Block 1 actually tests it.
- **`figs14-collapsing-bound-fixed-angle`:** the prior for Block 2 initial threshold is now named as open, with the two Table S12 rows it could be.
- **`figs18-sophisticated-greedy-mismatch`:** the order of first thresholds is judged only at a timestep of 1 trial. The Fig. S18 legend says a 25-trial timestep can raise or lower the first threshold depending on difficulty.
- **`figs6-lapses-long-decision-times` and `figs21-decaying-threshold-block2`:** the participant set is now named against the figure legends (n = 195), with the 159 included participants as a variant (or the reverse).

**Still open**
- `ddm-fit-sanity` uses 50 ms as the bound for non-decision time "around 0", which the paper does not give. The Fig. S7a axis runs to 0.15 s, so this bound could fail where the paper calls the value near 0. I left it, recorded as a deviation.
- The paper's code on OSF was not read. Several details remain open until it is: O1, O4 to O9, the response-to-stimulus interval, the Eq. 6 time constant and the threshold grid.

Every main finding has a claim, and every claim comes from this paper.
