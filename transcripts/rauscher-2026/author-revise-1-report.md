I've finished the round-1 revision and re-run the entry cleanly with `python tools/entry.py all`: all three notebooks pass, `check` reports 0 errors, and the key numbers in the executed copies match what the record and conclusions say. Nothing is committed.

**Outcome changes (4, all upward)**
- fig1g goes from not reproduced to reproduced. Averaged per mouse over the new runs, the cohort value is −0.271 (Methods windows) or −0.249 (code's windows), both within −0.23 ± 0.07. Thy1_332 over 8 runs gives −0.519 (just outside) or −0.475 (within).
- fig1h goes from not reproduced to reproduced. MOs is the most negative region (−0.271) and SSp-bfd is now negative and weaker (−0.014).
- fig2b goes from partially reproduced to reproduced, and fig2g likewise. A > 0 and B < 0 hold in all 8 mice.

These four are now judged in a new notebook, `runs_rauscher_2026.ipynb`. It reads 27 runs of the 8 NE mice: every run of Thy1_280, the first two of each imaging day of Thy1_332, and two of each other NE mouse. The claims average over each mouse's runs, and one run per mouse turned out to be unrepresentative. Thy1_280's B is positive in its three runs of 24-04-16 and negative in its four later runs; the main notebook had picked the first of the three. The same rule applies to ext4, fig3def, fig3g and fig3h, whose outcomes did not change. It also cuts the other way: fig2de's LR value over these runs is 0.573, just outside tolerance, though its outcome stays partial. Round 2 should look hardest at this rule, because these runs were added after the one-run results were known.

**Disagreement kept:** fig1ef stays partially reproduced. The verifier would give not reproduced; the record notes why I kept it (the test part holds, the value does not, as the verifier itself judged for fig2de and ext2dh).

**Added or corrected, by verifier point**
- **Binning:** in one NE and one ACh run, full resolution lowers every performance value by only 0.002 to 0.008, so binning explains little of the gaps from the paper.
- **Optimizer:** every model is now also fitted from the code's single start, in all notebooks. The multi-start fit stays the main reading. From the code's start alone, the Variant fit is worse than the Global fit it contains in 2 of 16 mice, so that start does not reach the least-squares fit the Methods ask for. The code-start fit leaves every outcome unchanged. SSp IRF parameters per mouse are now printed.
- **Thy1_280:** traces plotted and all 7 runs tabulated. Why its first day differs is not known, and I did not record it as a data finding.
- **Mixed-model p values:** now from t with residual degrees of freedom, as `fitlme` computes them. All outcomes are unchanged.
- **Morlet width:** `f_morlet.m` at the cited commit defines it the same way as the helper, so no change; the notes now say what that means at 0.02 Hz.
- **ext9:** new variants show that the low-pass filter, not the lag, separates the two readings.
- **Band FC:** HbT regions with vessels added as a variant (the code itself uses vessel-free regions there).
- **Image orientation:** checked from the masks. Anterior is up in all 16 runs, and the single-sided mice match Supplementary Table 1's hemisphere in 7 of 7.
- **fig2bf:** a variant that needs no registration, correlating within each mouse's own pixels, is added.
- **Record:** the round is in `verifications` with all 28 claims, and the notes, deviations, README, entry.yaml and conclusion cells are updated.

**Not done**
- Only 8 of Thy1_332's 31 runs were read. All of them would have pushed the runs notebook to about 55 minutes, close to the 60-minute limit.
- fig2bf reading (a), which needs every run registered to a common frame, was not run.
- No questions were added to `questions/rauscher-2026.yaml`; the verifier reported no misreading of the claims file.
- No critical-finding review is recorded yet; that happens in round 2.
- `tools/runner/chain.sh` was already modified before I started; I left it alone.
