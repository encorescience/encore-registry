The round 1 revision of `jepma-2016-01` is finished: two blocked claims are now tested, and no outcome that was already tested changed. The entry re-ran with 0 errors in 37 seconds, and nothing is committed.

The 35 paper claims are now 20 reproduced, 3 partially reproduced, 1 not reproduced and 11 blocked. There is also one link claim, reproduced, which I added. The verifier agreed with all 35 round 1 outcomes.

## Outcomes that changed
Both changes come from the change points printed in Figure 1A (B1), which I transcribed as a declared input. The two printed sequences match two of the four recovered ones, so the claims are tested on that half of the data.

| Claim | Was | Now | Result (paper) |
|---|---|---|---|
| `change-point-trial-classes` | blocked | partially reproduced | Learning rates .78 and .46 (.78 and .48). The nonobvious share is 2.75%, above the accepted 2.5%. |
| `normative-learning-rates-change-points` | blocked | partially reproduced, on an assumption | Model learning rates .86 and .23 (.87 and .26). The second is .002 below the accepted range. |

- **Choice of classes:** the second claim would be reproduced if I used the classes as drawn in the figure. I used the paper's 2 SD definition because the criterion states it. The two disagree at 4 of 39 change points, which I added as a finding.
- **Still blocked:** six claims need the trial classes in both sessions, and every participant did the two printed sequences in the same session.

## Added or corrected
- **Change points (B2):** there is now an overlay of printed and inferred change points; 28 of 30 inferred ones fall on a printed trial. Figure 2B also holds with the printed ones.
- **P3 saturation (B3):** the text now says that choosing errors of 20 to 80 decides the outcome. The slope difference has p = .03 pooled, but p = .87 in the placebo session.
- **Mediation (B4):** the text says these outcomes depend on keeping trials with a learning rate of 1. With the printed formula and precision weights, any value from .90 to .999 keeps the effect, and leaving the trials out removes it.
- **Hazard rate (B5, B6):** a one-step-ahead fit gives .35 and .33, but placebo is still out of range. No single participant drives R = -.45.
- **Smaller points (B7 to B10):**
  - The sections now say 27 participants, not 30.
  - The text says neither .084 figure is a count of change points.
  - A null simulation shows the bootstrap p-values are slightly too small.
  - The `recover` crash is fixed; I did not run it on a sequence that triggers it.

## For round 2 to check
- **Claims file:** I added the link claim `figure-1a-sequences`, and set `data` and `depends_on` on the two newly tested claims. No statement, expected value or criterion changed. I wrote the link criterion after seeing the match, and it says so.
- **Reading the figure:** the notebook cannot read images, so the transcription was made outside it. The overlay shows the printed means and lines, not the figure's outcome dots.

## Not done
- **Hazard-rate mismatch:** I did not find the cause. It remains a question for the paper's authors.
- **Reader questions:** I asked none, because the verifier found no misreading that changes an outcome.
