I couldn't re-run the entry: PhysioNet, the only host serving noneeg 1.0.0, refused connections from this runner from 15:00 to after 18:08 UTC. The failure isn't the sandbox: physionet.org timed out on ports 80 and 443, while PyPI, GitHub and DANDI answered. `python tools/entry.py all` failed on the first data read after 144 s with a connection timeout. So no outcome rests on new numbers, and the revised notebook is committed unexecuted. The first run's executed copy (14:37) is intact, and the record's numbers still match it.

**What changed in the outcomes**
- The four tested claims keep the first run's outcomes. table1 is reproduced; table2-time-constants is not reproduced; table2-impulse-counts is partially reproduced; table2-goodness-of-fit is reproduced. Their notes now say these came from the first run at p = 1. They also say that the first run's p = 0.5 reading would have made impulse-counts not reproduced, and they repeat the verifier's point that the partial and R2 matches are weak evidence.
- The nine untested claims (Table 3 and Figure 4) stay blocked, but the reason changes from `too_large` to `other`. I agree with the verifier that the cost was runtime, not data size. The notes say the analysis is now in the notebook and could not be run.

**What I fixed in the code (not yet run in the notebook)**
- **Problem 1, over-detection:** I traced it to p. On 25 dB synthetic data at the true time constants, p = 1 keeps about twice the true impulses and splits real ones across neighbouring grid points; p = 0.5 recovers counts and times. These development runs decide nothing in the record.
- **New adopted reading:** the revision adopts p = 0.5, with p = 1 kept as a reading. The support is that Methods 1.2.2 contrasts the usual l1 penalty with its own lp penalty, and Table 3 shows the paper's pipeline recovering simulated counts. The notebook now has a method check that uses the Table 2 times and counts as known truth under both values of p.
- **Problem 2, input scaling:** z-scored cvxEDA input is added as a reading. Raw µS stays adopted, because the Figure 2 legend draws the cvxEDA tonic over the raw skin conductance.
- **Problem 3:** the Table 3 simulation (five noise draws) and the full Figure 4 analysis under every named reading are now in the notebook. Development timing puts the run at about 40 min, under the 60 min limit.
- **Problem 4:** a new cell shows the EDA and accelerometer across the whole CognitiveStress annotation, to show where the extra 46 to 64 s falls.
- **Problem 5:** the four further seeds are added for the adopted reading.
- **Section C:** the notebook prints the GCV λ and an impulse-amplitude histogram per fit, and the p0 values. The paper gives no p0 to compare with.
- `scr.py` now returns the GCV λ and has a `check_job` for the synthetic check. I tested every new code path end to end on mocked recordings, but none of that output is used.
- The notebook's result cells, header, summary and the README say plainly that this revision has not been executed. `entry.yaml` runtime is now 40 min.

**Record and checks**
- Round 1 is under `verifications`, with the verifier's reasons in its own words and my responses. For the nine blocked claims I recorded `agrees: false`, because the verifier disputed `too_large`.
- `entry.py check` passes with 0 errors.
- I added no question to `questions/wickramasuriya-2019.yaml`. The verifier reported no misreading of the claims file, only the missing input-scaling detail, which I took from the paper.

**Not done**
- The revised notebook has no outputs, so the conclusion cells contain no numbers, and the round-2 handover would only contain the first run's executed copy. It needs one run once PhysioNet answers; the PR's CI run of the entry would also do it.
- Finding 4 (`methods_unavailable`) is unchanged.
