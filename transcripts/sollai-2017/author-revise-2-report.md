No outcomes changed and none are proposed. The round-2 verifier agreed with all 28 outcomes and found no misreading of the paper in the claims file. No finding is rated `critical`, so the round has no `findings` list. I made the text fixes it asked for, re-ran the entry with `python tools/entry.py all entries/sollai-2017` (it passed in 150 s), and `python tools/entry.py check` reports 0 errors. The key numbers are the same as before (F = 11.607, 4.77, 2.21, 8.13, ratio 2.04, GG P = 0.0548).

**What I corrected:**
- **fig5a, missing output:** cell 31 now prints the ANOVA P for each reading to two significant digits. This shows the 0.00013 for O2b O3b that cell 33 quoted.
- **fig5a, which reading it rests on:** cell 33 and the record's notes now say O3c gives F = 10.28 under O2b as well as O2a, which is outside tolerance. So the outcome rests on O2b together with O3a or O3b, not on O2b alone.
- **fig3c:** cell 29 and the notes now cite the per-subject fits as the evidence that the fit flattens the initial fall, in place of "fig5b section". They also say the support from the measure that uses no fit is weak, since it gives very high values elsewhere (d38 at 261.8 mV/s, d15 at 177.1 mV/s) and may pick up fast transients.
- **fig6a:** cell 45 and the notes now say 20 combinations with the T records assigned, plus the 4 rows with them left out, and that all 24 are significant.
- **fig6b:** "the same under every reading" now covers only the O2, O3 and O4 readings. The text adds that with d8 as NT and d9 as ST, the O4a interaction is not significant, and that F is outside tolerance under every assignment.
- **README:** the time spent reading files said about 40 s. It now says 30 to 50 s, because it varies between runs (28 s before, 51 s in this run).

**Record:** round 2 is added under `verifications` in `attempts/sollai-2017-01.yaml`. It has every claim with `agrees: true`, the verifier's reasons in close paraphrase, and a response for each.

**Not done:**
- No question went to `questions/sollai-2017.yaml`, because the verifier found no misreading.
- The step-down rule under the "all" post hoc span is still not applied. The record explains why, and the verifier says it does not bear on any outcome.

Nothing was committed, as instructed.
