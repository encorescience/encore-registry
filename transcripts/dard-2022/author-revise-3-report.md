The verifier agreed with the only proposed change, so one outcome changed and no proposals remain open.

**Changed:** `fig2s1a-dff-pmth-switch` went from not reproduced to **reproduced**. It is still marked `assumed: true`, and I removed `proposed`. Like fig2a, it is now judged bin by bin. The record still states the verifier's caveat: bin by bin, the test says little about direction. Judged by the mean over the 0 to 2 s window, the claim would not be reproduced, because the window means at P10 and P12 are above the surrogate median.

**Proposals still open:** none.

To match the new outcome I updated:
- the outcome's notes and deviation in the record;
- the conclusion and summary in `reproduce_dard_2022_dff.ipynb`;
- the cross-reference in the fig2a conclusion;
- the entry README row;
- the finding that asks how the decrease was judged.

That summary no longer carries the "failure to reproduce" sentence, because all its claims are now reproduced. The README keeps it, since other claims are still not reproduced or only partly reproduced. Round 3 is recorded under `verifications` with the verifier's reason in its own words and my response.

**fig1b values:** The first run printed the second of fig1b's two known value sets (P6 54.8%, r2 0.780 to 0.786), while the conclusion quoted the other set as this run's output. I reworded the conclusion to give both sets without saying which one a run prints. The record's notes now say the two runs after round 3 printed the 54.8 set. The outcome and measured values are unchanged.

**Runs:** `python tools/entry.py all entries/dard-2022` passed twice, the second time after the fig1b edit. Both runs passed all three notebooks with 0 check errors, and the final `check` after the last record edit also gave 0 errors. Nothing is committed.
