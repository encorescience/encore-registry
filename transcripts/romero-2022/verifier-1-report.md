## A. Outcomes

The claims file holds 30 claims. The notebook tests 4 and blocks 26. The staging column comes from my own query of Dryad's file list.

| Claim | My outcome | Reason |
|---|---|---|
| stms-responsive-neurons | not_reproduced | Monkey A gives 16 to 22 of 35 under the six readings, against 35 ± 3.5 (cell 25). All three counts must match, so monkey Y cannot rescue it. The selection itself cannot be tested, because the deposit is already the selected set. |
| fig2a-immediate-reduction-recovery | not_reproduced, marginal and reading-dependent | With the net response, 0-40 ms, condition (iv) fails: at 60 min z = 2.04, p = 0.042 (cell 19). With the raw rate all four conditions hold; two or three hold under the other readings. The claims file's best supported O2(a) and O5(a) give "not reproduced" under both alignments. |
| fig2b-delayed-reduction-hyperexcitability | not_reproduced | The 40 min increase is not significant under any of the six readings (p = 0.14 to 0.47, cell 21). It is required even for "partially". The 10, 20 and 30 min conditions hold. The 50 min increase holds only with the pulse alignment (z = 2.68, as printed). See B3. |
| figs4-effect-similar-in-both-monkeys | not_reproduced | Monkey A's largest reduction is 34.3 to 57.7% by ratio of averages, and 4.1 to 173.6% by mean of percents. The target is 29 ± 2.9% (cell 27), and no reading is inside. |
| fig3a-growing-reduction-no-recovery | blocked (other: not staged) | The neuron's files, `YettiStim_70C_24_04_17_19h10` and `_19h38`, are on Dryad. It is fully testable from the archive. |
| fig3b-waveform-stable | blocked (data_missing) | The version holds 225 .mat files and a README. The fields read hold spike times only, and Dryad's usage notes say the raw signal was not deposited. The 4 spikes/s part is testable from the `24_04_17` files. |
| table1-stms-effect-grows | blocked (other: not staged) | "Reproduced" is already ruled out: at 60 min the pooled share is at most 79.1%, and 89.1% is needed (cell 29). "Partially" remains open. |
| combined-stms-baseline-effect | blocked (other: not staged) | The 60 min bound is below the required 74.7% in 11 of 12 combinations. It is 76.7% in the remaining one, so the claim is not settled. |
| table1-stms-effect-bonferroni, table1-baseline-effect-grows, table1-hyperexcitability-stms, table1-hyperexcitability-baseline | blocked (other: not staged) | They need the pooled neurons. Monkey Y's files are on Dryad. |
| hyperexcitable-at-least-once, hyperexcitability-follows-hypoexcitability, baseline-hyperexcitable-at-least-once | blocked (other: not staged) | Same. |
| fig4-stms-reduction-first-10-min, fig4-stms-reduction-peak, fig4-baseline-reduction | blocked (other: not staged) | Same. |
| fig5-stms-baseline-correlation, fig5-correlation-rises-then-falls | blocked (other: not staged) | Same. |
| no-effect-on-spike-timing, fig6-low-frequency-power-reduced | blocked (other: not staged) | Same. The methods are also underspecified, and the README's code only realigns spikes. |
| task-related-neurons, fig7a-late-task-activity-reduced, fig7a-early-task-activity-unchanged, fig7b-task-neurons-stms-reduced | blocked (other: not staged) | Same. |
| fig8-most-neurons-reduced-at-90-min, fig8-average-response-reduced-at-90-min, fig8-late-activity-reduced-at-90-min, no-recovery-at-2-hr | blocked (other: not staged) | Same. |

The paper states no chance level for a selection, so there was none to compare.

## B. Problems

1. **[affects a conclusion] Incomplete staging blocks 25 claims (cells 0, 1).**
   - Only 4 of monkey Y's 130 data files were staged. Dryad lists all 130, and the whole version is 56.9 MB, so neither size nor availability is the obstacle.
   - These blocks are a fault of the run, not a finding about the paper. Staging the other 126 files would let 25 of the 26 blocked claims be tested, plus the rate part of fig3b.

2. **[affects a conclusion] The adopted time zero conflicts with the notebook's own data check (`PULSE_MS = 12`, `READINGS`, cells 4 and 5).**
   - In stimulation trials spikes thin out from about -5 ms, are absent from -3 to 3 ms, and stay sparse to about 7 ms. That places the artifact around light onset, not 12 ms after it.
   - The README's +12 therefore looks like a shift past the artifact. The "pulse, 0-40" window is really 12 to 52 ms after light, which is not "the first 40 ms after TMS onset". The adopted baseline also includes the blanked period.
   - If the pulse really is at +12, then O5(b), 12 to 40 ms after the pulse, was never run with that alignment.
   - The conflict is not discussed. It matters most for fig2a (p = 0.042 at the deciding test) and for the 50 min condition of fig2b.

3. **[affects a conclusion] Epoch boundaries were not varied for fig2b (`Neuron`, cell 21).**
   - The files hold no cTBS time, so time zero at the first post-cTBS trial is an assumption.
   - The printed z and r imply about 40 trials in the paper's 40 min test ((2.24/0.355)² ≈ 40). The notebook has 43 (20 pre, 23 post), so the paper's epoch probably differs.
   - By file names, this neuron's second post-cTBS file starts about 31 min after the first, near the start of that epoch.
   - The 40 min test is the one that keeps the claim from "partially". No alternative, such as epochs counted per file or blocks of about 20 stimulation trials, was run. The "end of pre" variant was run for fig2a and the population only.

4. **[does not affect a conclusion] The pre-cTBS data are shorter than the paper describes (cell 9).** The median is 10.3 min against 20 min in the paper, with as few as 10 stimulation trials. This lowers power and should be stated beside the 22 of 35. It is unlikely to explain the whole gap, since p < 0.2 still selects only 23.

5. **[does not affect a conclusion] "Cannot change the outcome" is slightly too strong for figs4 (cell 22).** One of monkey A's 35 neurons (`11_06_18_16h35`) has no post-cTBS file, and only 32 to 34 neurons enter each epoch. By my arithmetic, under "light, 0-40, raw" one unchanged neuron at about 70 spikes/s would bring the 20 min reduction into tolerance. That is improbable but not excluded.

6. **[does not affect a conclusion] The fig2a identification is imperfect (cells 17, 19).**
   - The paper says the neuron did not respond to light without sTMS. The plotted pre-cTBS no-stimulation trace has a clear peak near 60 ms.
   - The 30 and 40 min z values are 4.45 and 3.59, against 6.58 and 5.27 printed.
   - The README names only three recordings for Figures 2 and 3, and this one is the nearest to the printed values, so the choice is still reasonable.

7. **[does not affect a conclusion] The fig2b neuron is not the nearest match (cell 17).** `05_03_18_16h23` is nearer (1.39 against 2.71). The notebook discloses this and runs it as a variant, which also fails under every reading. Distances are shown for the adopted reading only.

8. **[does not affect a conclusion] One recording is used twice (`group_neurons`, cell 12).** `10_04_18_17h18` is both one neuron's 60 min epoch and the next neuron's pre-cTBS file. This follows the README and is disclosed.

9. **[does not affect a conclusion] "Both effects" is tabulated with one baseline reading only (cell 30).** The stimulation-trial baseline is used per epoch. The all-trials baseline (O4b) appears only in the 60 min bound of cell 29.

**Checks that passed**
- `ranksum` matched SciPy's asymptotic test exactly on 300 synthetic tied samples.
- `group_neurons`, epoch assignment, clock-restart handling, baseline, response and `reduction` returned the planted values on a synthetic neuron.
- Units are consistent, and no analysis uses a train/test split.
- The numbers I traced derive from loaded files, apart from printed paper values used as targets.
- Using the stimulator label rather than the README's condition code is supported by the artifact gap.
- I found no misreading of the paper in the claims file that changes a tested claim.

## C. What I could not check

- **`docs/protocol.md` and `docs/archives/`** were not among my materials. I followed your message and Dryad's public API.
- **Sensitivity of fig2a and fig2b to alignment.** Needed: both verdicts with time zero at the observed artifact onset (about -4 ms), and with 12 to 40 ms after the adopted pulse.
- **Sensitivity of fig2b to epoch boundaries.** Needed: trial times and file boundaries for `13_03_18_18h50`, and the 40 min test with epochs counted per file and with blocks of about 20 stimulation trials.
- **The README's wording** on alignment and figure assignment. Needed: its full text printed in the notebook.
- **Effect of the missing monkey A neuron on figs4.** Needed: the pre-cTBS response of `11_06_18_16h35` under each reading.
- **Effect of dropping uncompleted trials** (551 of 32,473 for monkey A). Needed: the four tested claims rerun with every trial that has a light onset.
- **Every pooled claim.** Needed: the same cells run with all 226 files staged.
