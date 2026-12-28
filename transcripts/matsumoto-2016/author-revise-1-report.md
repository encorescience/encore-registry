I've answered the round-1 report and recorded it under `verifications`. One outcome changed. The entry re-ran cleanly with `tools/entry.py all`, and `check` gives 0 errors. The attempt now stands at 26 reproduced, 3 partially reproduced, 4 not reproduced and 9 blocked, the same as the verifier's table. Nothing is committed.

**Outcome changed**
- `anticipatory-behaviour-rates` goes from blocked to partially reproduced. Its criterion gives that when one of the two values is within tolerance, and the licking value is (96.8 to 97.2% against the paper's 98%). The text says the blinking half is untested, not contradicted.

**Added**
- **Dataset files:** the README, coordinate file and file headers are now printed. None of them mentions the two extra neurons.
- **Figure 5D (`fig5cde-high-reward-no-difference`):** with spike and odor times in whole milliseconds, p is 0.0503 to 0.0513, which would be reproduced. On the times as stored it is 0.04945. I kept "not reproduced" on the literal window, marked as an assumption, because switching would mean choosing by the result.
- **Figure 6F:** each of the ten 9-neuron subsets is now tested. Five are not reproduced and five are partially reproduced, as the verifier estimated.
- **Single-neuron tests:** the two neurons on which the t-test and rank-sum test disagree are shown for each of the two claims, with the result for every choice of test.
- **Smaller checks:** licks are in time order in all 74 files. Keeping the 13 "free" outcomes is now shown for both readings, and it changes no outcome.
- **New minor finding (number 14):** some sessions depart from the paper's design. For example, mouse `hr036` has 5.8 to 12.7% no-odor trials against the paper's 4%.

**Corrected**
- The text no longer says that all sessions match the paper's design, or that the Figure 5D window was coded before any result.
- The helper's docstring now says which windows are shown.
- The notebook and the notes that rely on it say that agreement of the best-matching neurons is not independent evidence.

**Not changed**
- `fig5s1h-air-puff-below-nothing-share` stays not reproduced, because the criterion gives the t-test priority. The verifier disputes that weighting, so I added a question for a reader, which is still unanswered.
- Where two readings differ and the criterion has no rule, I kept the reading the paper best supports, marked as an assumption. The verifier reached the same outcomes.
- The figure images are still unavailable, so the points the verifier could not check in them remain open.
