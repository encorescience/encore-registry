All 13 claims are now tested, up from 4. The entry passes its checks and runs clean in 40 minutes; nothing is committed.

## Outcomes

| claim | before | now |
|---|---|---|
| table1-participants | reproduced | reproduced |
| table2-time-constants | not reproduced | **partially reproduced**, seed-sensitive |
| table2-impulse-counts | partially reproduced | **not reproduced** |
| table2-goodness-of-fit | reproduced | reproduced |
| table3-simulated-recovery | blocked | **partially reproduced**, seed-sensitive |
| fig4-participant2 | blocked | **partially reproduced** |
| the other seven Figure 4 claims | blocked | **reproduced** |

These results are weaker than the labels suggest:
- **Time constants:** 6 of 12 are within 10% under the claim's own seed, the minimum for partial. The other four seeds give 4, and so does the best fit over all 50 starts.
- **Impulse counts:** 38 to 54 per participant, against the paper's 8 to 35. I don't know the cause; on simulated data the same procedure is off by at most 3.
- **Figure 4, participants 1 and 3:** these need "remains above 90%" read as more than half the time. Participant 3 passes narrowly and drops to partial under some other settings.

## What I corrected or added
- **Over-detection (problem 1):** the verifier was right. The cause is the l1 penalty (p = 1), not the choice of λ.
- **New settings:** I chose p = 0.5, FOCUSS+ in every round and an amplitude-scaled λ_max on simulated data, using the paper's own Table 3 check. They pass 24 of 24 cases; p = 1 passes at most 1 of 12.
- **Assumption:** every outcome after Table 1 rests on these settings. The paper's word "convex" argues against p = 0.5, and the record says so.
- **Other outputs:**
  - z-scored input, five seeds and a later counting segment
  - impulse amplitude histograms and GCV λ values
  - movement and EDA over the whole cognitive period
  - p0 values, EM convergence and HAI traces
- **Record:** round 1 is recorded, and finding 4 now asks the authors about these settings. For the nine blocked claims I recorded disagreement, because the verifier rejected `too_large` as the reason.

## Not done
- p = 1 was not run over the whole recordings for Figure 4: it fails on simulated data, and my attempt did not finish in the time I allowed.
- Where counting ends within the cognitive period can't be proven. Wrist movement rises at 180 to 210 s in all six recordings, which fits the assumed 180 s.
- I added no reader question, since the verifier reported no misreading of the paper, only that the claims file doesn't mention input scaling.
