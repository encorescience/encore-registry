The round-1 revision of `peng-2018-01` is finished. Three outcomes changed, all close to their limits, and each needs a careful look in round 2. The full clean run passes in 202 s, the entry check gives 0 errors, and nothing is committed.

The 31 claims now stand at 16 reproduced, 8 partially reproduced, 4 not reproduced and 3 blocked. The verifier's round-1 outcomes matched mine on all 31, so these changes come from fixing the problems it reported.

## Outcomes that changed

| Claim | Before | Now | Why |
|---|---|---|---|
| `fig3b-lateral-pfc-no-response` | not reproduced | reproduced | Threshold 95: smallest p = 0.061 (0.028 at 100) |
| `fig4c-morphine-vs-placebo-60min` | not reproduced | reproduced | Threshold 95: p = 0.047 (0.051 at 100) |
| `fig8c-s1-morphine-attenuation` | partially reproduced | not reproduced | Corrected stimulus time: p = 0.066 at 30 min (was 0.034) |

- **Two depend on one threshold step.** At 95 the counts differ from the paper's Table 1 by 46 stimuli, and at 100 by 47. I fixed the rule on stimulus counts alone, before seeing any response at 95. The notes say which other thresholds reverse each result.
- **The main finding holds.** The medial BA 10 response is weaker 60 min after morphine (p = 0.044, paper 0.006). It still fails with all 14 subjects or with sub-017 in place of sub-018.

## What I corrected
- **Mistyped stimulus time (problem 1):** sub-010's stimulus stored at 36 s is now taken as 360 s, because the paper's 5 s on, 25 s rest design rules out 36 s. The stored time and leaving the stimulus out are shown as variants. The dataset finding is now a `metadata_error`, still rated minor.
- **Artifact threshold (problems 2 and 5):** it is now 95, the value my stated rule selects. The same rule on a wider grid still gives 50 for the S1 claims.
- **Channel covariances (problem 9):** channels fitted separately no longer have their shared noise set to zero.
- **Missing data (problem 8):** scans with no stimuli left now read "no data" instead of counting as failures.

## What I added
- **Outcomes under every choice:** one table gives each claim's outcome under 18 alternatives. Seven claims never change and 21 change at least once.
- **Filter edges (problem 7):** the notebook now shows residual variance per scan, and maps with long padding or trimmed edges. The verifier expected no effect, but five map claims change, including `fig5a-morphine-maps`, which becomes partial.
- **S1 checks:** thresholds 60 and 70, and other sets of S1 subjects.
- **Notes (problems 3, 4 and 6):** they now say where the claims file's own readings, a subject swap or the other false discovery rate form would change an outcome.

## Not done
- **Not settled by the data:** subject identity, channel numbering and the shared clock remain assumptions or unproven, as stated in the notebook.
- **HOMER3 defaults and main figures:** the verifier could not check these, and I added nothing for them.
- **Questions to a reader:** none, because the verifier found no misreading in the claims file.
- **Critical findings:** none are rated critical, so there are none for round 2 to review.
