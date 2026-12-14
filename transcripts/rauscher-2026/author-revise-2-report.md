I've worked through every point in the round-2 report. No outcome changed and nothing is under `proposed`. The entry check passes with 0 errors. One problem: the full re-run hit the 2-hour command limit, so the clean-run stamp was not written (details at the end).

**Outcomes**
- All 28 are as the round-2 verifier agreed: 12 reproduced, 11 partially reproduced, 5 not reproduced.
- **fig1d:** the new runs notebook output may favour a change, but I did not propose one. Over 2 to 8 runs per NE mouse, the NE mice's SSp performance averages 0.263. Combined with the one-run ACh mean (0.350), the 16-mouse mean would be about 0.306, inside 0.29 ± 0.03. That figure mixes one run per ACh mouse with several per NE mouse, and parts (2) and (3) were not run over several runs, so it doesn't test the claim. The record says so and leaves a proper test to a new attempt.

**Corrections and additions**
- **fig2de:** the notes wrongly said 0.573 was "just outside" the tolerance; it is within. The runs notebook now prints the 27-run means for every model (Global 0.311, SSp 0.263, Variant 0.417, Linear regression 0.573, Double IRF 0.568) and whether the last two are within tolerance.
- **fig2fi:** the notes and the notebook's result cell now say the outcome rests on the multi-start fit; from the code's start it would be not reproduced. I removed the unsupported sentence about an earlier bounded run and listed the degenerate and boundary kernels that remain.
- **fig1c, fig1d, fig1ef:** the notes now say these values rest on one run per mouse and are provisional, with the numbers above. fig1d now also lists the SSp near-delta kernels and Thy1_332's tauC at the upper bound.
- **Timing-fit assumption (all 14 outcomes that carry it), main cells 29 and 30:** the evidence is now the fit-cost comparison (the code's start ends at a higher Global fit cost in 5 of 16 mice). The overstated claim from the performance comparison is gone.
- **Lag sign (main cell 15):** corrected. A positive lag means Ca2+ follows the behaviour. The cell now lists the 3 mice whose accelerometer correlation is too weak to say anything about the clock (Thy1_110, 152, 301), and the README describes the lags correctly.
- **Runs notebook cell 0:** now says the IRF fits use the multi-start search, not the code's start.
- **discussion:** removed the conclusion that ACh adds to Ca2+, here and in the notebook. I marked it `assumed: true`, since it is judged on ext2dh, which rests on the standard-FOV assumption. This goes slightly beyond the verifier, who called all four missing flags harmless.
- **fig2c, ext6, ext9:** the notes now say the outcome does not rest on the timing assumption, which is why they carry no `assumed` flag.
- **fig1g and fig2bf:** fig1g's notes now state its thin margins. fig2bf's notes now say the weak within-mouse B relation tempers the pass.
- **README:** notebook run times corrected to about 50, 20 and 55 minutes.
- **Round-1 record:** added the "provisional" notes on fig3def and fig3h, and problem 3's bearing on the KS tests in fig2fi and ext5.
- **Round 2 under `verifications`:** recorded for all 28 claims. The critical region-label finding is recorded with the verifier's agreement, and its rating is unchanged.

**Not done**
- **No question added:** the verifier reported no place where the claims file misreads the paper.
- **fig2bf reading (a)** still isn't run, because it needs the runs registered to a common frame.
- **Run stamp missing:** the first `python tools/entry.py all` run was cut off at the 2-hour command limit after the main notebook (48 min) and the blocker notebook (20 min) had finished. I then ran the runs notebook alone (57 min) with the same environment and nbconvert command that `entry.py` uses.
  - All three executed copies come from the current entry files, and the claim outputs match the record.
  - Because the run was split, `entry.py` did not write `.clean-run.json`, and `executed/rauscher-2026/result.json` is still the stale one from the earlier run. A one-pass run would need more than 2 hours.

`tools/runner/chain.sh` was already modified before I started, and I left it alone. Nothing is committed.
