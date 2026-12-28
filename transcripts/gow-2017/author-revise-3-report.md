I applied the one round-3 change. The re-run with `python tools/entry.py all entries/gow-2017` passed with 0 errors (the notebook took 1765 s), and the entry check also passes.

**Outcome changed**
- **rct-model3-age-gender**: changed from reproduced to partially reproduced, and `proposed` is removed. The verifier agreed. It gave three reasons:
  - The matching reading contradicts Table 3's Model 3 statistics: its test against Model 2 has 6 degrees of freedom and p 0.348, where the paper gives 4 and 0.025.
  - The two matching readings are really one model fit.
  - What holds broadly is the base criterion, under 52 of 64 readings.

  `assumed: true` is kept, because the base criterion does not hold under the primary reading. I rewrote the claim's notes and its first deviation to fit the new outcome. Nothing else in the outcomes changed.

**Proposals still standing**: none. This was the only proposal.

**Other updates**
- In the notebook, the conclusion after cell `claim:rct-model3-age-gender` and the summary row now give the new outcome, and the header notes the round-3 revision. The re-run outputs still show the numbers the text cites, including the LRT p of 0.3478 under age in strata.
- The README's Model 3 row now says partially reproduced.
- Round 3 is recorded under `verifications` in `attempts/gow-2017-01.yaml`, with the verifier's agreement, its reasons and my response.
- The verifier also reported a weakness in the claims file. Its criterion for this claim accepts a full match under any one of 64 readings, which makes a chance match likely. It also does not tie the reading to Table 3's degrees of freedom. The verifier called this a flaw in how the criterion was designed, not a misreading of the paper, so I noted it in the record and added no question.

Nothing is committed.
