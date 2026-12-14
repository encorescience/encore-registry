I checked the `lawlor-2018` claims file against the paper and its supplement, fixed what I could show was wrong, and marked it ready.

**Checker result** (after my edits): `claims/lawlor-2018.yaml: 20 claims, 18 quotes, 0 statistical values, 0 problems`. There are now 18 quotes because I replaced 2 with notes, and 0 statistical values because I removed all 4.

**Changes, by claim**
- **fig8-warp-paths**: The test could never pass. It required the stretched reach to have more horizontal than up-2 steps overall. But every path runs from (1,1) to (T,T) with t moving one bin per step, so those two counts are always equal. The test now looks for a run of path in the middle of the reach with slope below 1, as in Fig. 3C. The run length of 3 is my threshold and is recorded as such. The statement also said "shallow stretch of path", which the paper does not say. It now names the reaches the Results give: 154 (shift), 315 (stretch) and 28 (little correction).
- **fig9-basic-sig-neurons, tab1-comprehensive-time-warp, tab1-spike-history, tab1-directional-tuning**: I removed the `statistics` entries. The p < .05 there is the cutoff used to count significant neurons, which the protocol treats as a method, not a result.
- **tab1-spike-history, tab1-directional-tuning**: The quoted table legend does not state the numbers. I replaced it with an `inferred` note saying the values come from Table 1 cells.
- **fig9-basic-sig-neurons**: The header said the reach exclusions (peak speed at least 12 cm/s, single speed peak) were open and named in the criteria, but no criterion named them. I added two readings: apply both rules, or use the code's reach set without them. They apply to every claim on the monkey data.
- **lambda-insensitivity**: The lambda values were called "a standard choice", but the choice of values could change the result, so it is now a reader's choice. The paper does not name the population measure, so I added the mean as a second reading next to the median. I also added the supplement's reason for using Monkey M (all fitting parameters were set on Monkey M).
- **figs3-gain**: The supplement does not say which model the gain analysis used. I added two readings: the basic and the comprehensive model.
- **figs6-convergence**: The expected value (7.5 ± 3.0) did not match the criterion's range of 4.5 to 11. That range is the protocol's rule for a reported range (5 to 10, widened by 10% of each bound), so I set it to 7.75 ± 3.25.

**Still open** (recorded in `checks`)
- The unit and session choices come from the code and the dataset description, not the paper. The dataset description lists 94 units for Monkey M; the paper says 95.
- I did not have the linked code repository, so the details the header attributes to it are unchecked. These are the bootstrap settings, which models are compared, the basis offsets, the shuffle bins and the stopping rule.

Every main finding has a claim: the time-warp effect and its significance counts, the shuffle control, the comprehensive-model comparisons, the robustness controls and the simulations. All claims come from this paper.

**Ready:** yes (`ready: true`). Only `claims/lawlor-2018.yaml` was changed; nothing was committed or pushed.
