Round 2 is recorded in `attempts/matsumoto-2016-01.yaml`. The verifier agreed with all 42 outcomes, so none changed and nothing is under `proposed`. The final `entry.py all` run gave 0 errors and the notebook passed in 41 s. Nothing is committed.

**Outcomes:** 26 reproduced, 3 partially reproduced, 4 not reproduced, 9 blocked.

**Corrected**
- **`fig5s1h-air-puff-below-nothing-share`:** the note said no test gives the counts behind the paper's chi-square of 4.57 (23 of 38 and 12 of 34).
  - The notebook now shows that the normality-rule reading gives both counts in 90 of the 143 ways of leaving out two neurons, and the t-test in none.
  - The text says this favours the normality-rule reading. The outcome stays, because the criterion gives the t-test the decision.
- **Finding 6 (`checkLaser`):** in four files the stored value is an empty array, not the NaN the README describes. Those files also hold latencies of light-evoked spikes.
- **`fig2e-cs-value-order`:** t is -3.6498, which rounds to 3.6 where the paper prints 3.7.
- **`fig5s2b-late-response-high-reward`:** p rounds to 0.06 where the paper prints 0.07.
- **Deviation on thirteen free outcomes:** removed from the four claims it does not affect, and made specific on the other four.
- **README:** the statement on leaving out two neurons is narrowed, and it now says one question to a reader is still open.
- **Round-1 reasons:** the two gaps the verifier named are filled.

**Added**
- Free outcomes counted by task and kind.
- Dryad's publication date, printed from its API.
- The probable extra neuron's low waveform correlation, in finding 3.
- The source for what the linked code repository holds.

**Not done, and why**
- I did not add the 90-of-143 result to the open question for a reader. Readers do not see the data, and the criterion has to be settled from the paper alone.
- I added no new reader question, because the verifier found no misreading in the passages it checked.
- The low reward values under `fig5b-biphasic-air-puff-cs` and `fig6f-reward-cue-and-licking` still have no leave-two-out analysis. They are labelled as comparison only and decide no outcome.
- The round has no `findings` entries, because no finding is rated `critical` and the verifier would raise none.

**Still open for the paper's authors:** the test used within single neurons, the bin alignment behind Figure 5D, whether air puffs after Odor D counted as predicted, how neurons were classed as inhibited or excited, and which neurons were used.
