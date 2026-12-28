The round-1 revision is done. The full run passed in 24 minutes with no cell errors, and `entry.py check` gives 0 errors. All 35 tested outcomes match what the notebook prints, and nothing is committed.

## Outcomes
The totals are now 14 reproduced, 19 partially reproduced, 2 not reproduced and 1 blocked. They were 18, 15, 2 and 1, which the verifier agreed with in full.

**Four outcomes went from reproduced to partially reproduced:**
- `fig14-right-hand-performance`
- `fig14-left-hand-performance`
- `left-right-hand-no-difference`
- `fig15-right-hand-lda-pls-better`

All four changed because of the hand names (B1). A classifier trained to tell which hand moves works among bilateral sessions S1 to S4, and between S5 and S6. Across the two groups it picks the other hand.

The unilateral sessions and Figure 13 point to S1 to S4 as the reversed ones, so the base now exchanges the hands there. All four claims are reproduced if the files' names are kept, and the notes say so.

**What rests on an assumption also changed:**
- **Now marked as assumed:** `fig9a-ipsi-example`, `fig12-ipsi-performance`, `fig12-unilateral-nrms` and `fig14-left-hand-improvement`.
- **No longer marked:** `fig11ab-nrms-below-diagonal` and `fig14-right-hand-improvement`.

## Added or corrected
- **Movement ends (B2):** I repeated the test with short pauses merged and with isolated movements only. At most 2 of 8 pairs rise, so the claim stays not reproduced.
- **Random folds (B4):** the search for the number of components is no longer capped. With random folds, the state-based method loses its advantage in ipsilateral movement.
- **Figure 10 (B6):** the errors for session S7 are now printed. They don't match the figure, so the claim stays blocked.
- **Smaller fixes (B8 to B10):** I corrected the statement on random numbers and removed the rounding before tolerance checks. A new reading leaves out the first second of testing data.
- **Other outputs asked for:** the notebook now prints all chosen orders and the measured heights at the figures' peak times.
- **Record:** round 1 is recorded for all 36 claims.

## For round 2
I raised the hand-name finding from major to critical, so the verifier needs to review it. That the names conflict between the two groups is well supported. That S1 to S4 are the wrong ones is less certain, because the unilateral test is near chance under one stricter setting.

## Not done
- **Mains interference (B3):** the confound in Figure 8 can't be removed, so it is stated beside the outcome.
- **Bilateral testing window (B5):** it can't be confirmed from the files and stays a stated assumption.
- **Units (B7):** each session and direction still counts as one value, as in the claims file. Results with one value per session are shown.
- **Questions file:** the verifier found no misreading of the paper, so I added none.
