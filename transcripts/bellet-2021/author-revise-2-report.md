## Round 2 revision of `bellet-2021-01`

**Outcomes:** none changed and none are proposed. The verifier agreed with all 38: 28 reproduced, 6 partially reproduced, 1 not reproduced and 3 blocked. The full re-run passed both notebooks (542 s and 941 s) with no check errors, and every printed outcome matches the record.

**Corrected**
- **fig6d-diverse-mua:** the range the notes gave as t values was in fact rate differences. The notes now give both. Over the five seeds, t runs from -5.31 to -1.62 for the lowest channels and from 2.96 to 5.74 for the highest.
- **Methods or code:** the Summary no longer says that the Methods always give the result. It names two exceptions: participation-ratio and the training images of Figure 6. The README and both summaries now say that fig6c-deviance-not-adaptation is not significant under the Methods' training restriction.
- **Wording:**
  - The slope factor is now "suggested, not proved".
  - The drop after isolated deviants points the same way in all four cases, and one is significant.
  - The isolated deviants are 16 to 21% of the events.
  - The caution about block differences is repeated under fig4a-d-context-after-any-trial.
  - The list of thinly supported outcomes now counts five.
  - Finding 3 now describes coinciding 5 ms bins, not correlated spike counts.

**Outputs added**
- The t values of fig6d over the five seeds.
- The number of participation-ratio values within 10%, per seed. These match the counts already in the notes.
- The outcome with shared and with separate shuffles, per seed, for the three Figure 5 claims. All are reproduced, so the earlier statement stands.
- The columns of the A11 isolated-neuron table, which hold no eye signal.
- The aborted-trial probabilities in thirds of 0 to 900 ms. The old explanation covered only stops after item 3. In both monkeys the reversal comes from 600 to 900 ms, after the next item of the completed trials appears.

**Record:** round 2 is added with a verdict, reason and response for each claim. In round 1, I restored the verifier's synthetic false-positive rates and noted that its cell numbers refer to the earlier notebooks.

**Not done**
- There is no `findings` block for round 2, because no finding is rated `critical`. Finding 3 stays `major`, as the verifier advised.
- No question was added for a reader, because the verifier found no misreading that changes an outcome.
- The source of the twofold slope factor is still unknown and stays a question for the paper's authors.

Nothing was committed or pushed.
