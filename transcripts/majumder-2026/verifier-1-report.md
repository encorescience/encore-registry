**Basis for the outcomes.** `docs/protocol.md` and `docs/archives/` are not in the supplied directory, so I worked from your brief and the claims file. The claim's own seed decides; the other four seeds show stability. I did not re-run the notebook or download any NWB file. I queried the DANDI API, tested `alm.py` on synthetic inputs, and read the paper's Source Data workbook (its MD5 matches the one pinned in `alm.py`).

**Totals.** The claims file has 65 claims: 52 tested and 13 blocked. Of the 52 tested, I find 29 reproduced, 11 partially reproduced and 12 not reproduced.

## A. Outcomes

"Days 5-6 absent" means the control sessions stop at day 3, so that part of the claim is untested.

### Behaviour (Source Data) and model

| Claim | Outcome | Reason |
|---|---|---|
| fig1b-delay-learning | reproduced | Cell 84: 1.343 s (n = 41), within 1.36 ± 0.11. The paper's 34 mice are not identified. |
| fig1c-alm-paaip2-blocks-learning | reproduced | Cell 86: days 2 and 3 p = 0.0002 and lower; day 0 p = 0.91. The workbook has 7 light-off mice, the paper 6. |
| fig1c-light-alone-no-effect | reproduced | Cell 87: smallest p is 0.033 (day 3), above 0.0125. |
| fig1c-m1-no-block | reproduced | Cell 88: readings (a) and (b) have no passing day; (c) is longer on day 3 (p = 0.0002). |
| figs1k-after-reward-light | reproduced | Cell 90: day 3 difference -0.742 s, p = 0.0002. |
| figs1gi-variability-unchanged | reproduced | Cell 91: smallest CV p is 0.026, above 0.0125. |
| figs1j-weber | partially_reproduced | Cell 92: 0.492 and 0.542 are within tolerance. The expert slope is 1.906 against 1.0 ± 0.35; I recomputed the same value. |
| fig1d-cue-association | reproduced | Cell 94: p = 0.39 exact, 0.30 approximate. |
| fig1e-expert-execution | partially_reproduced | Cell 95: the readings disagree. The session bootstrap of the mean gives p = 0.033, the median 0.185, and the comparison with the light-off reference 0.25. |
| fig1f-camk2a-cko | reproduced | Cell 96: day 2 p = 0.004, day 3 p = 0.006, day 0 p = 0.85. |
| fig2c-pt-required | reproduced | Cell 98: day 3 p = 0.0002 in all three groups. |
| fig2c-it-ct-not-required | reproduced | Cell 99: smallest p on days 1 to 3 is 0.033. |
| fig2g-crispr-ko | reproduced | Cell 101: PTupper day 6 p = 0.0002, day 0 p = 0.27. No IT day is below 0.0071. |
| fig2h-cofilin-ptupper | reproduced | Cell 102: day 6 p = 0.0002 in both comparisons. |
| fig2h-cofilin-it-ct | reproduced | Cell 103: smallest p is 0.017, above 0.0036. |
| fig2j-pt-cortexwide-cko | reproduced | Cell 105: day 6 difference -1.363 s, p = 0.0002. |
| fig2j-it-cortexwide-cko | reproduced | Cell 106: no day passes; day 6 difference +0.518 s, p = 0.16. |
| fig4eh-two-attractor-model | reproduced | Cell 109, code's input: lick time rises from 0.449 to 1.026 s and the weakest input gives no lick. With the Methods' constant input, the weakest input still gives a lick. |
| figs13h-model-angle-limits-lick-time | reproduced | Cell 111: 0.904, 0.973 and 1.154 s; it also rises with the constant input. |

### Recordings: learning stages

| Claim | Outcome | Reason |
|---|---|---|
| recording-counts | partially_reproduced | Cell 16: expert (1665), PTupper (833) and PTlower (996) are within 10%. Control is 1628 cells from 10 mice against 8251 from 30. IT is 934 against 741. |
| figs9a-task-modulated-stable | reproduced | Cell 18: no stage differs from day 0 (smallest p 0.086). Days 5-6 absent. |
| fig3ce-cue-response-predicts-lick | partially_reproduced | Cell 20: holds on days 1-2 and day 3 at all seeds. Days 5-6 absent, so two stages of three. |
| fig3i-slope-days12 | not_reproduced | Cell 23: -8.62 against -11.4 ± 1.7; outside at all seeds. The interval [-13.7, -3.6] includes the paper's value. |
| fig3i-slope-flattens | not_reproduced | Cell 25: the expert slope is flatter, but p = 0.326 (0.17 to 0.33 over seeds). Days 5-6 absent. |
| fig3h-intercept-falls | partially_reproduced | Cell 26: expert is lower, p = 0.008; 3 of 5 seeds pass 0.0167. Days 5-6 absent. |
| figs10c-prelick-invariant | reproduced | Cell 29: Kruskal-Wallis p is at least 0.66 and the day 3 slope p at least 0.48. Days 5-6 absent. |
| fig3f-expert-cue-response | partially_reproduced | Cell 27: the own seed passes (p = 0.014) and the expert slope is flattest of the training and expert stages. Only 2 of 5 seeds pass and days 5-6 are absent. |
| fig3f-expert-temporal-scaling | not_reproduced | Cell 31: readings (a) and (b) both fail at the own seed. Only one seed passes (b), with the "rate" scaling. |
| fig3l-lick-time-encoding | reproduced | Cell 35: 0.045 to 0.135 (p = 0.008), expert 0.047 (p = 0.97). The rise is 3 to 4 fold, not "nearly doubled". See problem 5 on chance. |
| fig3m-trial-encoding-stable | not_reproduced | Cell 37: Kruskal-Wallis over sessions is p ≤ 0.008 in every reading. The bootstrap finds no difference, but the criterion needs both. |
| fig3n-bias-decays | not_reproduced | Cell 39: expert 1.30 against 3.71, p = 0.016, above 0.0125; 1 of 5 seeds passes. Days 5-6 absent. The direction agrees. |
| fig3o-lick-time-coefficient-shrinks | partially_reproduced | Cell 41: below day 0 in every available stage (p = 0.002). The fall from days 1-2 to day 3 is p = 0.21, and days 5-6 are absent. |
| fig3o-shuffle-control | reproduced | Cell 43: 1.80 against 0.76 (lick time) and 1.45 against 0.51 (trial), p = 0.002. |
| fig3p-trial-coefficient-expert | reproduced | Cell 45: p ≤ 0.004 under both readings and all seeds. |
| figs9e-cv-stable | not_reproduced | Cell 47: with SD over absolute mean, p < 0.001. The literal signed ratio gives p = 0.32, which would pass. The paper's panel shows only positive bars, 1.7 to 2.5, so I use the absolute form. |
| figs9-baseline-prelick | not_reproduced | Cell 49: on days 1-2 the interval for lick-time cells is wholly above 0.05 for both baseline (0.060 to 0.175) and pre-lick (0.066 to 0.18). |
| figs10d-population-correlation | reproduced | Cell 51: 0.78 to 0.80 after the cue against 0.48 to 0.50 with pre-cue times (own seed). |

### Recordings: modes and manipulations

| Claim | Outcome | Reason |
|---|---|---|
| fig4a-predictive-mode | reproduced | Cell 55: under cells (a), which I consider better supported (problem 1), the own seed and 4 of 5 pass per session, and all pass pooled. Under the notebook's main reading (b), the own seed is partial and 2 of 5 fail. |
| fig4b-invariant-mode | partially_reproduced | Cell 56, per session: part (1) holds and part (2) fails. Pooled scaling reproduces at all seeds. |
| figs12-two-modes-variance | not_reproduced | Cell 58: 67 to 87% against 55.1 ± 7.6; 0 of 12 readings fall within. "Over half" does hold. |
| figs13de-uncued-licks | reproduced | Cell 60: own seed p ≤ 0.022 for both modes. One seed fails with rates (i). See problem 3. |
| fig4d-angle-amplitude | not_reproduced | Cell 62, per session: angle p = 0.11 to 0.13, amplitude p = 0.18 to 0.21. Pooled scaling passes both at all seeds. |
| figs13a-behaviour-in-recordings | reproduced | Cell 71, day 3: PTupper 0.0002 and PTlower 0.0024, both below 0.0042; IT 0.58. |
| figs9r-proportions-unchanged | not_reproduced | Cell 73, own seed, cells as the unit: cue response p = 0.036, CV p = 0.049. This is fragile: 2 of 5 seeds pass everything, and sessions as the unit give p ≥ 0.18 throughout. |
| fig6c-ptlower-lick-time-coefficient | reproduced | Cell 75: PTlower p = 0.012 with a larger MAD; PTupper 0.092, IT 0.33. Two of 5 seeds miss 0.0167. |
| fig6d-trial-coefficient-similar | reproduced | Cell 76: smallest p is 0.068. |
| fig6e-predictive-mode-preserved | reproduced | Cell 64: no group differs in any reading or seed. |
| fig6f-invariant-mode-reduced | partially_reproduced | Cell 65: PTupper is lower in 60 of 60 rows (13% against 39%). The main reading misses 0.0167 at every seed (0.022 to 0.062). All baseline-subtracted readings pass. |
| fig6h-ptupper-angle-flat | not_reproduced | Cell 67: control fails per session (p = 0.10). Pooled, PTupper itself rises (p ≤ 0.021). |
| figs13g-ptlower-it-angle | partially_reproduced | Cell 68, per session: PTlower p = 0.019, IT p = 0.078. Both pass when pooled. |
| fig6i-it-dimensionality | not_reproduced | Cell 78: PC1 is lower in IT, but p = 0.054 against control. PCs for 90% do not differ (p ≥ 0.51 in the first bin). |
| figs14-fast-spiking-similar | partially_reproduced | Cell 80: days 1-2 hold at all seeds; day 3 fails at the own seed and holds at 3 of 5. |

### Blocked claims

The API lists 199 files, all `ecephys+ogen.nwb`, from 46 mice, with no video or image assets. It does not show unit columns or light descriptions, so for those I rely on cells 3 and 7.

| Claim | Outcome | Can any part be tested? |
|---|---|---|
| figs1f-withholding-movement | blocked, data_missing | No. No tracking or video in the archive. |
| figs3-expert-spiking-unperturbed | blocked, data_missing | No. The 1.5 s expert files are 6 Vgat-ChR2-EYFP mice and 2 C57 mice (ZY164, ZY166; 10 sessions). Neither set matches 4 paAIP2 mice with 20 sessions. |
| figs6-manipulated-counts | blocked, data_missing | No. |
| fig2e-sltp-blocked | blocked, data_missing | No. I confirmed the workbook has no sheet for Fig. 2e or Supplementary Fig. 4. The claims file's `where` entry is wrong here. |
| figs3-4-excitability-spines | blocked, data_missing | No. |
| fig3j-max-lick-time-grows | blocked, data_missing | The claim itself, no: training mice have only 3 to 5 sessions each. Days 1-2 against day 3 could be shown, beside the paper's 3-4 comparison (p = 0.304). |
| figs10i-motion-energy | blocked, data_missing | No. |
| fig5-tagged-counts, fig5g, fig5h, fig5i, fig5jk, figs12a | blocked, data_missing | No. The 10 control mice match the Supplementary Fig. 13a controls, not the 20 tagging mice, and there are no labels, pulse times or waveforms. |

## B. Problems

1. **[affects a conclusion]** Cell 53, `MAIN`. The notebook picks cells (b) because the gap to the printed counts is 216 against 382.
   - That sum includes mouse SM252, which cell 9 shows the paper's IT count leaves out (741 exactly without it).
   - Without SM252 the notebook's own output favours (a), 196 against 236, and it ignores this.
   - It changes fig4a's own seed from partial to reproduced. It also moves PTupper in fig6h from p = 0.050 to 0.030, though that outcome stays the same.
2. **[affects a conclusion]** `project(sessions=True)`, cells 55, 56, 62, 67, 68. Each session is divided by one projection value that can be near zero or negative when few cells are drawn.
   - In a synthetic 4-cell session, 11% of normalisers were below 0.2 in size and 20% changed sign.
   - This probably explains why the per-session results are unstable while pooled ones pass. Per-session scaling does follow the Methods.
   - The notebook reports no normaliser values. Angles are also fitted by a straight line without handling wrap-around at ±π.
   - fig4a, fig4b, fig4d and figs13g depend on this choice.
3. **[affects a conclusion]** `mode_session` and `explained`, cell 60. Uncued activity averages a median of 5 trials per cell, cued activity 10.
   - Fewer trials add noise to the denominator and lower the explained share. In my simulation an identical signal gave 0.40 with 5 trials and 0.56 with 10.
   - Part of the cued-uncued gap in figs13de may therefore be an artefact. Trial counts were not matched.
4. **[affects a conclusion]** Cell 41, fig3o. Lick times cover a narrow range on day 0, which inflates the coefficient's spread.
   - With pure noise, narrowing the lick-time SD from 0.3 to 0.05 s raised the MAD from 0.73 to 4.35. The notebook's day 0 MAD is 4.8.
   - The shuffle in cell 43 covers training days only, so the fall from day 0 may reflect behaviour, not coding. The paper's design shares this weakness.
5. **[affects a conclusion]** Chance level, cell 35. The paper's chance is 0.05; the notebook's shuffle gives 0.0024 (paired) and 0 (two-sample). My null simulation gave 0.0007.
   - Day 0 at 0.045 sits at the nominal level but about 19 times the empirical one. "At chance on day 0" therefore holds only against the nominal line.
   - The criterion's comparison with day 0 is unaffected.
6. **[affects a conclusion]** Missing days. Control data stop at day 3, which stands in for days 3-4. Absence claims (figs9a, figs10c) and the failed fig3m are judged without half of training. The notebook says this for the fig3h, fig3i and fig3f fits but not for figs9a, figs10c or fig3m.
7. **[affects a conclusion]** Seed sensitivity. fig3h, fig3f-expert-cue-response, fig3n, fig6c, figs9r and figs14 change outcome between seeds.
8. **[affects a conclusion]** SM252 is not tested as a variant in cells 68 and 73. IT decides figs13g (p = 0.078), and figs9r is marginal. SM252's day 3 lick time also differs from the paper's sheet by 0.82 s (cell 5).
9. **[affects a conclusion]** Cell 95, fig1e. The Methods describe a light-off reference, which the notebook runs (p = 0.25), but the claims file does not mention it. The claims file should name the statistic and the comparison.
10. **[affects a conclusion]** Claims file, figs9e. "Standard deviation over the mean" gives signed values that the panel cannot show, and the outcome turns on this.
11. **[does not affect a conclusion]** `_load_session` keeps spikes only to 2.2 s after the cue (3.4 s in no-cue trials), but lick times reach 10.55 s.
    - `modulation` still divides by the full time to the lick, so rates are too low in late-lick trials. These are under 1% of cue trials.
    - For uncued licks later than 3.4 s the pre-lick spikes would be missing. The notebook does not show whether any exist.
12. **[does not affect a conclusion]** `mode_session` requires at least one uncued-lick trial and 20 training trials per cell. Neither appears in the notebook's text on cell selection.
13. **[does not affect a conclusion]** Cells 39 and 41. The "By mouse" tables include paAIP2 mice, although the section concerns control and expert mice. The tests use the correct cells.
14. **[does not affect a conclusion]** Cell 47. Cells with a mean cue response of almost exactly zero give CV means near ±230,000, so the "means" columns are meaningless. The rank tests stand.
15. **[does not affect a conclusion]** Cells 105 and 106. Source Data p-values disagree with Supplementary Table 3 (PT against control, day 2: 0.0002 against 0.8357; day 4: 0.0002 against 0.8125). The notebook prints both without comment. It also does not say whether the 0.3 CDF exclusion was already applied; group sizes of 7, 7 and 11 suggest it was.
16. **[does not affect a conclusion]** Cell 91. CV differences are labelled in seconds. The trial-number sheet covers days 0 to 2 only and does not reproduce the changes highlighted in Table 3.
17. **[does not affect a conclusion]** Neural analyses use all good trials, not the engaged window of the Methods. The notebook does not state this as an assumption. It could change the no-lick responses.

**Checks that passed**
- `signed_rank` matches SciPy.
- `boot_weights` gives the expected mean weights.
- `ols_cv` recovers a known slope.
- `wasserstein_perm` matches SciPy's distance.
- `psth` is causal.
- The model port gives the notebook's values.
- Mode-defining and projected trials are separate for each cell, so I found no leakage.
- Measured results come from the loaded data; typed-in numbers are the paper's values, used for comparison.

## C. What I could not check

| Not checked | Output that would settle it |
|---|---|
| Whether late uncued licks lose spikes | Distribution of first lick times in no-cue trials, with the count above 3.4 s |
| Whether figs13de survives equal trial numbers | Uncued against cued shares with matched trials per cell |
| Whether the day 0 coefficient spread exceeds noise | Shuffled MAD for day 0 and expert, and the lick-time SD per stage |
| How far weak sessions drive the per-session mode results | Normaliser per session and iteration, and the share near zero or negative |
| IT results without SM252 | Rows without SM252 in cells 68 and 73 |
| Effect of the engaged window on no-lick responses | fig3ce repeated within the M13 window |
| Unit quality (ISI false positives, AUC) | Not in the files; only the rate and width rules can be checked |
| fig1e with mice, then sessions, resampled | Mouse names, which the workbook lacks |
| p-values inside main-figure panels (Fig. 5g, 5i to 5k, 6b to 6d, 6h) | The main article PDF, which was not supplied |
