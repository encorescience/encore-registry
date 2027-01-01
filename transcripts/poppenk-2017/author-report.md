The reproduction attempt on Poppenk & Norman (2017) is finished: of 31 claims, 13 are reproduced, 5 partially reproduced, 2 not reproduced and 11 blocked. The final clean run passed with 0 errors. The record, entry and handover folder are written, and nothing is committed.

## 1. Outcome per claim

BSR is the paper's bootstrap ratio; above 1.96 in size counts as significant.

| Claim | Outcome | Here (paper) |
|---|---|---|
| fig2a-localizer-accuracy-at-goal | reproduced | BSR 0.83 (0.83) |
| fig2b-phase5-accuracy-at-goal | reproduced | 1.64 (1.52); 2.27 if trials without a response are left out |
| fig2a-localizer-one-target-more-accurate | reproduced | 3.25 (3.31) |
| fig2b-phase5-one-target-more-accurate | reproduced, `assumed` | 6.35 (6.28); 7.05 with trials pooled |
| phase5-one-target-faster | partially reproduced | -1.98 (-2.41) |
| localizer-rt-load-no-difference | reproduced | -1.48 (-1.03) |
| fig2-cue-lure-accuracy-no-difference | reproduced | -0.29, 1.27, -0.30 (-0.28, 1.26, -0.30) |
| cue-lure-rt-no-difference | reproduced | 0.41, 0.67, -0.38 (0.73, 0.78, -0.88) |
| classifier-above-chance | partially reproduced | accuracy 0.65, BSR 7.10 (0.58, 3.18) |
| classifier-insensitive-to-load-on-lures | reproduced | 0.05 (1.14); 2.15 in the onset-normalized variant |
| fig3b-classifier-load | not reproduced, `seed_sensitive` | 1.17 (2.05); at most 1.72 over 24 readings |
| fig3b-classifier-lures-lower | partially reproduced, `seed_sensitive` | -4.72, -4.14 (-3.95, -4.48) |
| classifier-trialwise-normality | partially reproduced | mean p 0.44, 0.52 (0.48, 0.37) |
| fig4b-accuracy-reactivated-not-lower | reproduced | -0.42, -0.67 (-1.47, -0.95) |
| fig4b-accuracy-load-no-difference | reproduced | 0.35 (-0.29) |
| fig4c-reactivated-slower | reproduced | 2.50, 2.60 (2.51, 2.62) |
| fig4c-rt-load-no-difference | reproduced | 0.37 (0.38) |
| fig4d-classifier-five-targets-reduced | not reproduced | -0.95 (-2.58) |
| fig4d-classifier-other-no-difference | reproduced | 0.44, -0.25 (-1.47, -0.72) |
| fig4-weakening-greatest-five-targets | partially reproduced | response time and classifier evidence agree, accuracy does not |
| staircase-dot-velocity, trials-to-criterion | blocked, data missing | no data from Phases 1 and 2 |
| 9 visualization claims | blocked, data missing | no ratings in the dataset |

**The Phase 5 load result (`fig3b-classifier-load`) is fragile, and its outcome changed during this attempt.**
- Two earlier full runs, with registration at 2 mm and no fixed seed, gave "reproduced".
- I then fixed the registration seeds so results repeat, and moved to 3 mm so that five seeds fit the time. I decided both before seeing their full results.
- Under the claim's own seed the claim is not reproduced. One of the four other seeds would give "reproduced".
- The direction agrees with the paper in all 24 readings. The record says all of this.

## 2. Dataset, assumptions and questions

**Dataset**
- 23 of the 184 image files cannot be decompressed, because every byte 0x20 is missing. This leaves 21 participants for the classifier and 20 in Phase 6.
- There are no visualization ratings, no data from Phases 1 and 2, no README and no description of the events columns.
- Memory-test response times switch from milliseconds to microseconds above 2.5 s (74 of 1,245).
- The sidecars and headers of three of the four tasks give a repetition time of 1 s; it is 2 s.
- Event onsets mark the dot probe or the picture choice, not the word or the trial.
- Answers after 2.5 s are scored in `acc`. The paper's Phase 6 accuracy ratios appear only when those answers count as wrong.
- The BOLD files have been resampled without saying so, and two Phase 6 runs hold 334 volumes in place of 335.
- The paper prints two values for the same accuracy test, 3.11 and 3.18.

**Assumptions**
- Phase 5 accuracy with 5 targets is the mean of the cue and lure conditions. I adopted this after seeing the pooled result, and the record says so.
- The recall mask uses fsaverage labels registered to each participant, not FreeSurfer v5.1. For two participants it comes from the EPI alone. Masks from different seeds overlap only in part (Dice as low as 0.36).

**Questions for the paper's authors**
- How were voxels scaled, which labels made the recall mask, and which volume is TR 0?
- Is 5-target accuracy the mean of the two conditions?
- Was the median response time taken within each run?
- Were answers after 2.5 s counted as wrong for accuracy but kept for response times?

**Questions for a reader:** none.

## 3. Where the protocol was unclear, wrong or missing

1. **Randomness outside a claim's test.** The seed rule is per claim, but one registration serves eight claims. I used the seed of `classifier-above-chance` with the five offsets, each paired with the matching bootstrap seed.
2. **Libraries that ignore their seed.** The protocol does not ask for a repeat-run check. ANTsPy 0.6.3 ignores its `random_seed` argument, so I used its deterministic setting and confirmed that repeats are identical.
3. **`measured` when no reading matches.** The rule covers only several matches. I recorded the first reading listed for the load, lure, normality and Phase 6 classifier claims, and the closest one for `phase5-one-target-faster`.
4. **`measured` for claims of absence.** They have no expected value, so I left it out and put the numbers in the notes.
5. **"The reading that best matches the paper's accuracy".** This choice, set by the claims file, changes with the seed because the readings are nearly tied. I chose it separately under each seed.
6. **An assumption adopted after seeing results.** The protocol does not address this. I set `assumed: true` and stated the order of events.
7. **Damaged files.** No rule says how to treat participants whose files cannot be read. I kept every participant with a readable localizer and recorded the damage as `format_error`.
8. **Runtime and conclusions live in the hashed entry.** Correcting `runtime_minutes` or a sentence forces a full rerun. I wrote the conclusions from a cached run and confirmed that the clean run gave the same numbers.

## 4. Runtime and failures

- **Final run:** 2,799 s (47 minutes). `entry.yaml` says 42, because correcting it would have needed another full run, past the hard stop.
- **Failed or dropped:** one registration method was abandoned after 44 minutes on a test. A second, brain-only registration pass gave no clear gain and was not used.
- **Time:** analysis ended before 07:35 UTC, but the clean run finished at 07:42, and the record and handover at 07:43.
