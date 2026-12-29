Steps 1 to 6 are done for campbell-2023. The entry passes its checks with 0 errors, the notebook runs from a clean environment, and the handover package is built. Of 25 claims, 17 were reproduced, 3 partially reproduced, 3 not reproduced and 2 blocked. I have not verified my own work, and nothing is committed or pushed.

## 1. Outcomes

"Assumed" marks outcomes that rest on a stated assumption.

| Claim | Outcome | Key numbers (paper in brackets) |
|---|---|---|
| demographics-groups-matched | reproduced | smallest p .152 |
| audit-bdi-group-difference | reproduced | means 1.31, 10.59, 4.62, 11.44 |
| bdi-audit-correlation | partially reproduced | rho .388, p .046 (.445) |
| alcohol-image-ratings | blocked, data_missing | ratings not deposited |
| alcohol-ratings-audit-correlation | blocked, data_missing | ratings not deposited |
| fig2a-exploration-peaks-post-insertion | reproduced | .264 to .403 and .282 to .420 |
| fig2a-exploit-more-than-explore | not reproduced | .061, p .118 (.063, p .008) |
| fig2a-explore-more-than-worst | partially reproduced | .119, p < .001 (.064) |
| fig2b-group-cue-interaction | reproduced | -.424; -.469 with ties left out (-.416) |
| fig2b-hd-explore-alcohol | reproduced | -.237; -.226 with ties left out (-.208) |
| fig2b-controls-explore-nonalcohol | reproduced | .186; .243 with ties left out (.208) |
| pomdp-fit-choice-correlation | reproduced | .760 (.737) |
| bonus-iev-coefficient-correlation | reproduced | -.193 and -.298 (-.192 and -.298) |
| fig2c-bonus-group-cue-interaction | reproduced, assumed | -.126, p .041 (-.126, p .038) |
| fig2c-hd-higher-alcohol-bonus | reproduced, assumed | -.150, p .032 uncorrected, .064 corrected (-.15, p .031) |
| fig2d-iev-no-difference | reproduced | all p at least .47 |
| fig3-p3a-three-way-choice | not reproduced, assumed | .099, p .236 (.155, p .025) |
| fig3-hd-p3a-alcohol-exploration | not reproduced, assumed | .071, p .231 (.133, p .007) |
| p3b-not-related-to-choice | reproduced, assumed | p .367 (p .575) |
| fig4-bonus-p3a-stronger-alcohol | reproduced, assumed | .078 and .118 (.078 and .116) |
| fig4-bonus-p3a-hd-only | reproduced, assumed | hazardous drinkers p .022, controls p .41 (corrected) |
| fig4-iev-p3a-three-way | partially reproduced, assumed | -.318, outside tolerance (-.227); contrast -.190 (-.179) |
| fig5-iev-p3b-three-way | reproduced, assumed | .239 and .189 (.198 and .171) |
| fig5-bonus-p3b-no-relation | reproduced, assumed | all P3b terms p at least .063 |
| figs1-response-time-insertion | reproduced | insertion trial longest in all four |

- **Figure 3:** the miss comes from the EEG cleaning. With the authors' deposited P3a amplitudes and my rebuilt choices, the interaction appears (.156, p .041).
- **Fragile results:**
  - The BONUS interaction loses significance when any one of 18 of the 53 participants is left out.
  - The Figure 4 and 5 relations disappear if the insertion trial is used as the "pre-insertion" trial.

## 2. The dataset, assumptions and questions

**Problems in the data** (snapshot 1.0.0, the only one published):
- **Critical:** 47 of 53 participants' model value files end with another participant's rows, and two BONUS columns are swapped.
- **Major:**
  - The image ratings are missing.
  - In sub-026, sub-027 and sub-028, event codes are split in two, and missed responses are labelled as left button presses.
  - The events do not identify images or insertions.
  - The authors' analysis table is undocumented, and its exploit measure cannot be derived from the trials.
  - Six recordings name their eye and mastoid channels as scalp electrodes.
  - What was rejected from the EEG is not deposited.
- **Minor:** a parameter file has shifted lines, the EEG sidecars contain errors, and 9 of 27 hazardous drinkers score at or below the paper's AUDIT criterion.

**Timing check:** the brain response confirmed event timing in 40 of 53 recordings. It was inconclusive in the other 13, although their events match the trial table on every trial.

**Problems in the paper and its code:** seven findings are recorded. The main one is that the deposited R script uses the insertion-trial P3, while the printed numbers come from the post-insertion P3.

**Assumptions:**
- Automatic rules replace the authors' visual EEG rejection.
- The robust model uses the older robustlmm default (1.345), the setting that returns the printed standard errors.
- For Figure 2C, the uncorrected p is used, as printed.
- For the P3, the adopted readings are:
  - the trial before the insertion as the pre-insertion trial;
  - the inserted image's cue type;
  - a -200 to 0 ms baseline;
  - outliers removed trial by trial.

**Questions for the paper's authors:**
1. What was removed from the EEG, by what rule, and with what baseline?
2. Which robustlmm version and settings were used?
3. How were tied alternatives and missed responses handled, and what went into the Figure 2A t-tests?

I asked a reader no questions.

## 3. Protocol points

1. **Competing rules for readings.** "Reproduced if any reading matches" and "adopt the best-supported reading" can conflict. I used the first only where the criterion says so, and the second for method details. This is why fig4-iev-p3a is partial although six other readings pass in full.
2. **Methods against the printed numbers.** The Methods come first, but the printed p-values show the stated correction was not applied. I adopted the printed version as an assumption.
3. **Authors' derived tables inside the dataset.** The protocol does not say whether they can decide an outcome. I used them only as checks.
4. **Software that cannot be installed.** The protocol offers `not_runnable` but does not mention reimplementing the method. I wrote the R estimator in Python and checked it against the printed numbers.
5. **When a choice counts as assumed.** It is unclear for choices settled by deposited code. I did not mark those as assumed.
6. **`measured` when no reading matches.** This is undefined. I recorded the reading nearest the paper.
7. **Seeds.** The rules do not cover a fully deterministic analysis. I stated that none are used.
8. **Handover.** The tool removes only the Result cells, so interpretation elsewhere reaches the round 1 verifier. I moved one such paragraph into a Result cell. Comments on the data checks remain.
9. **Step references.** "Step 6" can mean step 1.6 or the handover step. I read it from context.

## 4. Runtime and failures

- **Runtime:** the notebook takes about 4.6 minutes (276 s), mostly streaming the EEG. The session ran from 14:35 to 16:45 UTC.
- **Failures:** no claim was blocked for time, and all models converged. One draft run outside the notebook took 55 minutes because my test script set the thread limit too late. The notebook is not affected.
- **When committing:** `git status` also lists sandbox placeholders at the repository root (such as `.bashrc`, `.idea`, `scripts`). They are not part of this work. The commit should hold only `entries/campbell-2023/` and `attempts/campbell-2023-01.yaml`.
