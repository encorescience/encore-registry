I've worked through every point in the round-1 report, re-run the entry, and recorded the round under `verifications`. The counts are now 52 reproduced, 18 partially reproduced and 5 not reproduced (before: 52, 19 and 4). The final clean run (747 s) and the entry check pass. Nothing is committed.

## Outcomes that changed
Both follow from the new artefact window and blink correction, and both are close to the limit.

| Claim | Before | Now | Why |
|---|---|---|---|
| `fig11a-adjustment-increases-cnv-rt-correlation` | partially reproduced | reproduced | One channel, C6, now passes (corrected p = 0.048). It is not one of the paper's three channels, and one of five seeds gives partially reproduced, so it is marked seed-sensitive. |
| `fig12c-explained-variance-higher-in-older` | reproduced | not reproduced | p went from 0.041 to 0.055. It is still reproduced in four of the six EEG variants. |

The verifier agreed with all 75 round-1 outcomes, so these two now differ from what it saw.

## What I corrected or added
- **EEG rejection (problems 1 and 2):**
  - The artefact window is now -0.2 to 6 s, as in the paper's code.
  - Every EEG claim also has a 100 uV variant, which leaves out six participants with fewer than 30 trials.
  - A new table shows trial counts at six limits. At 150 uV they are closest to the paper's and do not differ between groups. The conclusion now says the EEG part of the trial-number result is not evidence against the paper.
- **Blink correction (problem 3):** I replaced my rule with a copy of the paper's `stublinks.m` and kept the old rule as a variant. Both give the same misfit, so blinks do not explain the lower pupil fit quality.
- **Dependence on choices (problems 4 and 5):**
  - The eight affected conclusions now say they depend on which components were removed.
  - The joint-model conclusion says it passes largely by construction, and that independent contributions are not supported.
- **Smaller points (problems 6 to 9):**
  - I updated the seed statements.
  - Permutation p-values of zero now print as bounds.
  - The span of the pupil runs is stated; it matches the paper's code in 295 of 300 task runs.
  - The repeated passive runs of seven participants are a new finding about the dataset, added at the end of the list.
- **Other requests (section C):**
  - I added components and variance removed per participant and group, and pupil timing by target onset.
  - I removed the sentence saying the main analysis was chosen before any outcome was seen.

The 100 uV variant also shows that two reproduced alpha-power claims, `fig5b-alpha-power-reduced-occipital` and `fig7b-alpha-only-young-posterior`, are not reproduced at that limit. Their conclusions say so.

## Not done, and why
- **200 uV stays the main limit:** choosing the limit that matches the paper's trial counts would be circular for the claim about those counts.
- **No scalp maps:** the variance and component tables cover that request.
- **Figure-only values are still untested:** the marked electrodes are not in the text, so the record asks the authors for them.
- **No reader questions added:** the verifier found no misreading in the claims file.
- **Repository tests not run:** `pytest` is not installed here.
