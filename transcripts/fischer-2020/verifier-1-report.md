## A. Outcomes

The claims file has 55 claims. The notebook tests 5 and blocks 50.

| Claim | My outcome | Reason |
|---|---|---|
| learning-cohort-task-score | partially_reproduced | The range is 44.61 to 49.81 cm. Reading (a), any first lick, gives 44.45 ± 4.39 and misses by 0.16 cm. Reading (b), first lick after the landmark, gives 45.96 ± 3.38 and passes (cell 19). The outcome depends on a detail the paper leaves open. All three expert scores are well above zero. |
| fig6b-neurons-gain-tuning | reproduced | Both kinds occur: 24 neurons gain tuning, and 4 (short) and 5 (long) are amplified. This holds under every seed and reading except activity (b), where nothing is engaged (cell 21). The support is weak, because the opposite changes are more common: 40 lose tuning, and 10 and 12 weaken. |
| fig6cd-naive-code-degraded | reproduced, with a serious caveat | The expert-halves diagonal is 0.94 (short) and 0.90 (long). Naive with expert gives 0.38 and 0.33, and naive halves give 0.59 and 0.61. The order holds under every reading that was run (cell 23). With expert trials cut to the naive number, the expert diagonal falls to 0.71 and 0.66, so most of the gap to the naive halves is trial count. |
| fig6f-naive-higher-error | partially_reproduced | The naive error is higher at p < 0.001 on both trial types in every row of cell 26. On short trials the base passes both values (2.16 and 5.36 cm). On long trials it fails both (3.48 against 2.67 ± 0.46, and 7.74 against 5.7 ± 0.62). No variant matches all four means. With equal trial numbers the difference disappears in the base (p = 0.11 and 0.95). |
| imaging-stable | not_reproduced | Only 4 of 6 slopes are within 0.01. Two expert sessions have slopes of −0.027 and −0.022, a fall of 16 to 17% over the session. They also fail per behaviour frame and with the ends trimmed (cell 29). This covers only the six deposited sessions, not all those in the paper's panel. |
| 18 claims on the main expert imaging (task-engaged-neurons, fig2*, fig3*, single-peak-neurons, trial-outcome-*, accuracy-modulated-subset, onset-reward-no-trial-type-selectivity, task-score-fractions-uncorrelated, running-speed-modulation-rare) | blocked: data_missing | They need the 7 main mice. The deposit holds the "separate group of 3 mice". |
| 13 claims on decoupled presentation (fig4c, 4d, 4g, 4h, 4j, 4k, 4l; fig5*) | blocked: data_missing | Wheel velocity is −1 in at least 99.98% of frames in all six sessions, so no open-loop recording is present (cell 10). |
| 6 behaviour claims (default-reward-fraction, licking-spatially-modulated, task-score-expert, training-sessions, first-lick-independent-of-start, running-speed-short-long) | blocked: data_missing | The 12 or 13 expert sessions and the training record are absent. |
| 4 inactivation claims | blocked: data_missing | There are no VGAT-Cre sessions. |
| 4 layer claims | blocked: data_missing | The main recordings are absent. The notebook's extra reason, that no depth is given, is not shown (problem 8). |
| 4 V1 axon claims | blocked: data_missing | The 4 axon mice are absent. |
| pupil-unchanged | blocked: data_missing | Pupil traces exist, but only in virtual navigation. |

**Archive check.**
- Dryad's API lists one version (49922) with one file, `Fischer_RSC_revision_data.zip`. Its SHA-256 is the one in the notebook.
- The paper's second deposit, 6vd388v, returns "not-found".
- The API does not list the zip's contents, so the inventory rests on cells 10 and 11.
- Several blocked measures could be computed on the three expert mice, such as alignment categories, landmark against onset error, default rewards and speed. They would be a test in other animals, not of the claims as written. Cell 31 does some of this and rightly assigns no outcome.

**Helper tests on synthetic data.** These behaved correctly:
- `transient_rate`
- `correlation_map`, which matches `np.corrcoef` to 1e-15
- `_average_runs` and `_average`, against a direct calculation
- `trials` and `task_score`
- `population`

## B. Problems

1. **[affects a conclusion]** Trial number is confounded with training (cells 23, 26, 27).
   - Naive sessions have 12 to 27 trials per type and expert sessions have 88 to 123.
   - I simulated two populations with the same tuning and noise, using the notebook's short-trial numbers. `population` alone gave errors of 4.7 against 1.0 cm (p ≈ 1e-17) and diagonals of 0.64 against 0.92.
   - The formal outcomes follow the criteria, but the data do not show that the naive code itself is worse for fig6f. For fig6cd reading (b), only a small gap remains. The conclusions must say this.
   - The control is a good addition. It tests nothing across mice, and non-significance is not proof of equality.

2. **[affects a conclusion]** The task score outcome turns on the reading of "first lick" (cell 19). Both readings must be reported. Quoting only (b), or only the 0.16 cm miss of (a), would mislead.

3. **[affects a conclusion]** The gain and amplification counts have no chance level (cell 21).
   - Losses exceed gains, and weakening exceeds amplification, in every usable reading.
   - Changes in threshold crossing between two noisy sessions could produce both kinds. "Reproduced" means only that such neurons exist.

4. **[does not affect a conclusion]** Cell 6 says the clock offset "moves all trials of a session alike". Cell 5 contradicts this.
   - The lag drifts within a session, for example from 0 to 0.28 s in LF191022_3/20191204 and from 0 to 0.30 s in two naive sessions.
   - At about 52 cm/s, 0.28 s is roughly 15 cm of smear between early and late trials.
   - Offsets also differ between sessions, so fig6cd reading (a), naive with expert, can be lowered by misalignment alone. Reading (b) does not compare sessions and has the same direction.

5. **[does not affect a conclusion]** The base activity rule looks wrong for this deposit (cell 16).
   - It keeps 110 of 438 expert ROIs, though the Methods say ROIs below 0.5 transients/min were already excluded.
   - The added "no activity rule" variant gives 70 and 81 neurons, close to the paper's 81 and 80. The base gives 46 and 57.
   - The variant is labelled as outside the criterion and gives the same outcomes.

6. **[does not affect a conclusion]** Activity reading (b) is named by the criterion and engages no neurons. The notebook drops it from cells 23 and 26 and says so. Under it, fig6b would fail and fig6cd and fig6f could not be computed. The conclusions should mention this.

7. **[does not affect a conclusion]** Bin averaging (`_mean`).
   - The Methods say "all data points falling within a bin were averaged", which is the pooled version. The notebook calls that a "variant" and uses per-trial means as the base without stating the choice as an assumption.
   - Pooling gives fig6f errors of 4.49 and 9.43 cm (short) and 5.10 and 15.06 cm (long), so all four values fail. The outcome stays partial, but the short-trial match depends on this choice.

8. **[does not affect a conclusion]** Cell 32 says no depth is given for any session. No cell prints the `.ini` files, so this is asserted and not shown.

9. **[does not affect a conclusion]** The end-of-map reading (b), 110 and 170 cm, was run for fig6f but not for fig6cd. It changes the maps by only 1 to 2 bins.

10. **[does not affect a conclusion]** Scaling reading (b) in `scale` divides by the peak and is unstable when a naive neuron's peak is near zero or negative. This probably explains the drop of the naive short diagonal from 0.59 to 0.21 (cell 23). It should not be read as stronger degradation.

11. **[does not affect a conclusion]** Expert default rewards fall near 360 and 440 cm, not 340 and 400 (cell 12).
    - The expert reward zones were therefore about 40 and 60 cm long. This conflicts with the paper's 20 cm zone and its "same … reward contingencies" in both conditions.
    - The cell shows it, but no text explains it or says that expert trials could run farther.

12. **[does not affect a conclusion]** The fig6f test treats 5 cm bins as independent samples. This is the paper's method, but the real n is 3 mice. Naive error is higher in all five mouse and trial-type combinations computed (cell 27).

13. **[does not affect a conclusion]** fig6cd selects neurons on the expert session and then scores that same session, which favours the expert. This is inherent in the paper's design and is not mentioned.

**Claims file.** I found no misreading of the paper that changes an outcome. Two notes:
- The 0.01 limit for imaging-stable is read from a figure and is not the paper's. The two failing slopes exceed it by more than a factor of two.
- Figure 6E, the diagonal with each session's own neurons, has no claim, and the notebook does not report it.

## C. What I could not check

- **Naive and expert labels.** They are inferred from dates and behaviour, which is reasonable. Printing the `.ini` files would help, and would also settle the depth question.
- **Full zip inventory.** Cell 10 prints only folders. A listing of all file names and sizes would confirm that no open-loop or other-mouse file is present.
- **Chance level for fig6b.** Gain, loss and amplification counts between random halves of one session, at naive trial numbers, would show it.
- **Effect of clock drift.** Rerunning fig6cd and fig6f with the measured lag removed would show it.
- **Trial-matched comparison for naive with expert.** Reading (a) with expert trials also cut to the naive number, and a spread over random draws for the control, are not shown.
- **Brightness units.** I could not confirm that the paper's panel uses raw units per imaging frame. The notebook's assumption is reasonable.
- **Protocol and archive page.** `docs/protocol.md` and `docs/archives/` are not in my directory. I followed the instructions as given to me.
- **Author's code and figures.** I relied on the claims file for what it says about MTH3.m and values read from the figures.
