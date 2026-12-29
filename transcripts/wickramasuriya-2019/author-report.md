I tested four of the 13 claims; the other nine are blocked for time (`too_large`). The full notebook was cut off after 75 min, and only a cut-down version (data checks, Table 1, Table 2) was run and kept.

## 1. Outcomes

| claim | outcome |
|---|---|
| table1-participants | reproduced |
| table2-time-constants | not_reproduced (rests on assumptions) |
| table2-impulse-counts | partially_reproduced (rests on assumptions) |
| table2-goodness-of-fit | reproduced (rests on assumptions) |
| table3-simulated-recovery | blocked, too_large |
| fig4-participant1 to 6, fig4-cognitive-above-emotional, fig4-state-follows-hai (8 claims) | blocked, too_large |

- **Table 1:** ages, sexes and BMIs of subjects 1, 5, 8, 9, 12 and 16 all match.
- **Rise and decay times:** at most 2 of 12 values are within tolerance under any reading (resampling a or b, p = 1 or 0.5). The fits have several local minima.
- **Impulse counts:** 3 to 9 times the paper's (for example 64 to 349 at p = 1, against 8 to 35). The ranking (participant 4 lowest, 5 highest) holds only at p = 1 with resampling a, which the criterion counts as partial.
- **R2:** 0.99 to 1.0 under every reading, consistent with the much larger number of impulses fitted.
- Only each claim's own seed was run; the four extra seeds the protocol asks for were not run.

## 2. Dataset, assumptions, questions

- **Dataset:** version 1.0.0 is the only published one. There are 20 subjects with 8 Hz EDA, the eight annotations are in the described order, the headers agree with `subjectinfo.csv`, there are no duplicate recordings, and an accelerometer contrast shows the annotations share the signals' clock.
- **Findings (all minor):**
  - The EDA unit is "NU" in every header, though the values look like microsiemens.
  - The 40 s instruction period is labelled "EmotionalStress", the same label as the movie period.
  - Counting and Stroop share one 346 to 364 s annotation with no boundary between them.
  - Subjects 11 and 20 have emotional periods of about 600 s where the others have about 360 s.
- **Assumptions:**
  - p = 1, as the claims header names it, with p = 0.5 shown as a second reading.
  - The counting task is the first 180 s of the CognitiveStress annotation (Methods 1.1 and the project page).
  - Sparse-recovery settings and 10 random starts are my own choices, recorded as deviations.
- **Question for the paper's authors** (a `methods_unavailable` finding): which p and recovery settings produced Table 2, and can the code be published?
- **Question for a reader** (in `questions/wickramasuriya-2019.yaml`): the header calls p = 1 "the l1 case the paper cites", but Methods 1.2.2 contrasts the usual l1 penalty with its own lp penalty. This matters: p changes impulse counts several-fold, and on subject 1 it decided the Figure 4 picture in development.

## 3. Protocol gaps

1. The time rule gives no way to check a full run's length before committing to it. My subset timings underestimated the clean-environment run by more than half, and a cut-off run keeps no output. I restricted the notebook to what had been run and blocked the rest; checkpointing results per stage would have saved work.
2. The 60 min notebook limit and the rule to run every reading (2 resampling × 3 p × windows × p0 × the criteria's own readings, × 5 seeds) multiply beyond what fits for slow, iterative methods like this one. The protocol gives no order for what to cut. I dropped p = 0.8, the extra seeds and the Figure 4 seed variants, and recorded each.
3. Editing an entry's README forces a full re-run (12 min here). It is not said whether a non-notebook edit needs one; I let it run.
4. It is unclear whether choices written in a claims-file header, like p = 1, bind the author or are open method details under step 1.6. I followed the header and asked a reader.
5. The schema validator reads the unquoted `date` as a date object, not a string; the example record has the same form, so I left it.

## 4. Runtime and failures

- The final notebook runs in about 12 min (735 s), peak memory 0.35 GB.
- A development run hung for 55 min: EM fits were running to their iteration cap. I lowered the cap to 20,000, and fits that reach it are reported as not converged.
- The full run was cut off at 75 min with no output kept.
- Entry checks pass (0 errors) and the handover is built in `executed/wickramasuriya-2019/handover/`.
- Untracked dotfiles (`.bashrc`, `.idea` and others) appeared in the repository root during the run. I did not create them on purpose and left them alone; they should not be committed.
