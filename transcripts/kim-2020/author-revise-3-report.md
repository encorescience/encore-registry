I've applied all three proposals: the verifier agreed with each in round 3, so no proposal stands. The re-run passed (`python tools/entry.py all entries/kim-2020`, 0 check errors, notebook ran in 1320 s), and the outputs match the numbers now in the record. Nothing is committed.

**Outcomes changed**
- **`tab1-fsi-spikes-higher-than-large`**: reproduced → not reproduced. Once the neurons with 1 and 3 spikes are left out, spikes no longer exceed large PSPs: p = 0.0544 at a 10-spike minimum, 0.396 at 50 and 0.792 at 100.
- **`fig6d-spike-threshold-transition-covary`**: partially reproduced → not reproduced. At a 10-spike minimum the spike correlation drops to r = −0.14 (p = 0.411), and no PSP correlation is significant at any minimum.
- **`tab2-btmf-currents-higher-than-spikes`**: not reproduced → reproduced. The verifier agreed with two caveats, both now in the record. First, the pass is narrow: it holds in 1 of 9 combinations of reading and event set (40 pA under D11 (a)). Second, it rests on a minimum spike count, which is not one of the claims file's readings.

**Other edits that go with the changes**
- **Record:** I removed the `proposed` blocks and added a deviation on each changed claim stating the minimum spike count as an assumption. For `tab2-btmf`, that replaces the old "37 neurons" deviation the verifier flagged.
- **`fig6d` text errors:** I corrected the small number errors the verifier found to match the notebook output (p = 0.411, threshold 12.45 s.d., and the 37-neuron figures).
- **`measured` values:** these now come from the analysis that decides each outcome (the 35 neurons with at least 10 spikes, or 40 pA under D11 (a) for `tab2-btmf`). I made this change myself to keep the values consistent with the new grades; the instructions didn't ask for it.
- **Notebook, README and verifications:** the notebook's three result cells, the problem-A cell, the summary table and its paragraph, and the README table and text now match. Round 3 is under `verifications` with one result per reviewed claim (`agrees: true`), the verifier's reasons and my responses.

**Left alone:** the conclusion text and notes for two claims the verifier didn't review differ slightly from the printed output. `fig6bc` gives 0.306, p 0.0653, 0.0322, 0.0472 and 0.338, where the output prints 0.304, 0.0673, 0.0324, 0.0494 and 0.335. `fig6efg` gives −0.62 where the output prints −0.61. Neither changes a grade, and I didn't edit them because they're outside this round.
