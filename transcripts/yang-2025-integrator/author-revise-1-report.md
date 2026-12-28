The revision after round 1 is finished. The final full run passed in about 35 minutes with 0 errors, and its printed outputs are identical to the run the conclusions were written from. Nothing was committed or pushed, and the claims file is untouched.

The tally is now 15 reproduced, 11 partially reproduced, 3 not reproduced and 7 blocked. Before, it was 14, 11, 3 and 8.

## Outcomes that changed

| Claim | Before | Now | Why |
|---|---|---|---|
| `str-cell-types` | not reproduced | reproduced, on an assumption | The Methods select units by a rule on inter-spike intervals that I had not applied. With it, 61.5% are projection neurons, 30.0% are fast-spiking, and there are 2,053 units. |
| `ed11-rewind-direction` | blocked | partially reproduced, on an assumption | The 30-point minimum belongs to the control field only, so there are enough states. |
| `fig4jm-str-during-alm-silencing` | not reproduced | partially reproduced | Three of the four parts hold. |
| `ed2-temporal-scaling-cells` | partially reproduced | not reproduced | No reading matches, and made-up cells that only code time from the cue pass as often. |
| `fig5e-inhibition-efficacy` | partially reproduced | not reproduced | Three of the four values miss. |

The last three follow the verifier. The first two go beyond the verifier's round-1 outcomes, so round 2 should look at them closely.

**Disagreement kept:** `ed4-trial-history-predicts-slope` stays partially reproduced, where the verifier would say not reproduced. The effect appears in 13 of 23 sessions, against 5% expected by chance, but falls short of the paper's 16 of 19. The record says so.

## Added or corrected
- **Unit selection:** the inter-spike interval rule now applies to the single-cell and pooled analyses. It comes from [Majumder et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC10441538/), which the Methods cite. The refractory period of 2 ms is my assumption; key results are also shown at 1.5 and 2.5 ms and without the rule.
- **`ed3-three-modes-explain` is fragile:** the second reading the verifier asked for puts the striatum at 67.3%, below the 72% limit. The outcome rests on the first reading, now stated as an assumption.
- **`fig6bc-timer-model`:** the conclusion now says that the main reading partly builds in the effect it tests.
- **Light timing:** D1-SPN light onset is checked in the spikes. For ALM silencing, onsets are guessed per trial in the unlabelled sessions. Only one file seems to have both onsets that `fig6-onset-and-hazard` needs, so it stays blocked.
- **My error:** a finding about the silencing strengths in the paper's network code was wrong and is corrected.
- **Records:** round 1 is recorded for all 36 claims, with one new question for the paper's authors. Three questions for a reader are in `questions/yang-2025-integrator.yaml`.

## Not done
- **The paper's 19 simultaneous sessions** cannot be picked out of the 23 used, because the files carry no flag.
- **The MATLAB models** were not run, because MATLAB is not available here; the numpy port stands.
- **The paper's second unit-quality metric** could not be applied, because it needs waveform data the files do not hold.
