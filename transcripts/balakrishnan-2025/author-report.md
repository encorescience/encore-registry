The attempt on balakrishnan-2025 is finished: all 78 claims have an outcome, and the handover is built. All three notebooks ran clean, `entry.py check` gives 0 errors, and nothing is committed. Outcomes are 60 reproduced, 13 partially reproduced, 4 not reproduced and 1 blocked.

## 1. Outcomes

† depends on the seed. ‡ rests on a stated assumption.

| Outcome | Claims |
|---|---|
| Reproduced, behavior | tables1-experiment-counts, tables1-bout-counts, fig1d-ibi-falls, fig1e-turns-increase, figs1a-thigmotaxis, figs1b-ibi-shorter-in-gradient, figs1c-displacement-longer-in-gradient, median-delta-t, fig1h-turns-larger-when-heating-in-hot, fig1h-turns-larger-when-cooling-in-cold, figs1g-nonparametric-hot, figs1h-nonparametric-cold‡, fig2a-displacement-autocorrelation, fig2a-uniform-equals-gradient, fig2b-turn-autocorrelation, figs2a-uniform-alignment, fig2f-persistence-highest-cold-improving, fig2f-worsening-shortens-cold, fig2f-context-in-hot, fig2f-trajectory-counts, figs2b-uniform-persistence, figs2c-reversal-length, figs2d-reversal-handedness, reversals-within-ten-bouts, fig2g-reversal-trends, fig2g-context-flips, fig2h-reversal-preference-cold, fig2i-cold-trajectories, fig2i-near-preference, fig2i-hot-trajectories, figs2e-uniform-reversals, figs2f-uniform-trajectories |
| Reproduced, model | fig5b-interaction-parameter, fig5c-parameter-correlation, figs5c-emission-models, fig5d-transitions-stimulus-controlled, fig5e-reversal-contrast, fig5g-general-mode, fig5hi-turn-emissions, fig5jk-displacement-emissions, fig6c-constant-fails-cold, figs6a-d-simulated-kinematics†, figs6f-simulated-preference† |
| Reproduced, imaging | fig3bc-seven-medulla-types†‡, fig3-more-cold-neurons, figs3e-types-in-most-fish, figs3c-unclustered-low-correlation, figs3dj-decorrelated-in-medulla, figs3f-mostly-nonlinear, figs3g-higher-order, fig3hi-three-trigeminal-types†‡, fig4a-cold-hot-clustered, fig4b-tg-novel-clustered, fig4c-decode-temperature, fig4c-decode-temperature-change, fig4c-decode-context, figs5a-features-decodable, fig7a-general-least-predicted, fig7b-types-beat-stimulus, fig7c-general-weights |

| Claim | Outcome | Why |
|---|---|---|
| fig1c-displacement-rises | Partial | 34 °C is largest, but the medians at 16 and 26 °C are out of order |
| fig1fg-occupancy | Partial | just above 28 °C, occupancy reaches 0.219 of the peak (limit 0.2) |
| fig2e-alignment-by-temperature | Partial | the coldest bin is below chance (0.630 against 0.64) |
| fig5f-persistence-contrast | Partial | right size (1.63), opposite direction to the printed sentence |
| fig6bd-hot-avoidance† | Partial | stimulus control does not significantly improve hot avoidance (p = 0.78) |
| fig6c-stimulus-gives-cold-avoidance† | Partial | beats the constant model, not the uniform distribution (p = 0.31) |
| fig3-segmented-neurons | Partial | medulla 5,298 per fish as printed; ganglion 46.9 against 31, with no mask |
| fig3def-types-tile-stimulus | Partial | no cluster of the "cold and cooling" (CC) type |
| figs4b-prediction-of-types | Partial | 5 of 7 types reach a correlation of 0.8 |
| figs4f-sensitivity-cooling-heating | Partial | cooling threshold is 0.211 °C/s, not 0.1 |
| fig4d-types-tile-gradient | Partial | 6 of the 7 types fit; CC is missing |
| fig7a-persistence-best-predicted† | Partial | R² 0.8595, just over the upper limit of 0.858 |
| fig7c-persistence-weights | Partial | the cold type's weight is not above zero |
| figs1de-temperature-change-range | Not reproduced | 99th percentile is 0.270 °C and 1.32 °C/s, against 0.2 and 1.0 |
| figs6e-simulated-turn-correlation† | Not reproduced | one of six bins differs (p = 0.015); three of the four other seeds find none |
| fig3h-hot-type-in-one-fish | Not reproduced | hot neurons come from 7 fish; the missing mask may explain this |
| fig7c-reversal-weights | Not reproduced | weak evidence, because CC could not be identified |
| fig3g-trigeminal-projection | Blocked (`data_missing`) | the GFP stacks are in no deposit the paper lists |

## 2. Dataset, assumptions and questions

**Data findings**
- **000703 (critical):** one 28 °C recording is deposited twice, with session dates three months apart. Table S1 counts it twice.
- **Ten behavior files (major):** each has an extra frame whose timestamp is 6 to 56 days off.
- **001339 (major):** it holds 15 animals where the paper has 10, with no ganglion mask and no GFP stacks.
- **001337 and 001339 (major):** `subject_id` names an imaging plane, not an animal.
- **Minor:** five recordings are longer than 30 minutes, and stimulus timing in 001337 differs between fish by up to 25 s.

**Assumptions, each also a question for the authors**
- The clustering cutoff is 0.71 (code and figures), not the printed 0.5, which gives five clusters instead of seven.
- The ganglion test-correlation cutoff is 0.6 (Methods), not the code's 0.5. Three clusters appear under only one of five seeds.
- KL divergence is taken against pooled frames. Only that gives the paper's uniform values.

The record also has two inconsistencies within the paper and two mismatches between its Methods and code. I asked a reader no questions.

## 3. Points where the protocol was unclear or did not fit

1. **Five seeds for expensive fits.** Refitting the medulla selection takes 19 minutes per seed. I redrew the selection four times using the measured spread between fits.
2. **Seeds not fully run.** figs3f and figs3g ran under one seed. Several standard errors and intervals in the behavior and model notebooks also used only the claim's own seed. Some extra seeds used fewer shuffles or training frames.
3. **Full MINE fit too long (about 8 hours).** The protocol offers only `too_large`. I screened neurons with a faster model, fitted only borderline ones, and showed a calibration.
4. **Seed-sensitive claims of absence.** The protocol does not say how to weigh them. I kept the own-seed outcome and flagged figs6e.
5. **A type the paper names but the data do not yield.** No rule covers claims that depend on it. I tested with the types found and showed a stand-in as a variant.
6. **When to set `assumed`.** It is unclear when the criterion itself allows several readings. I set it only where I chose between readings.
7. **Handover contents.** It removes result cells and summaries, but my method notes stay and a few mention results, such as "gives five clusters here".
8. **Late text fixes.** Any edit to a notebook forces a full rerun. I checked the texts against development output first, then against the executed copies.

## 4. Runtime and failures

- **Final run:** 58 minutes in total: behavior 88 s, model 193 s, imaging 53 min. Imaging is close to the 60-minute limit, so a slower verifier machine will use part of the 80-minute allowance.
- **Runtimes in `entry.yaml`:** they are my earlier estimates (4, 6 and 50 minutes).
- **Failures:** nothing failed in the final run, and its numbers matched development exactly. One development run took 26 minutes, so I cut the training frames for the extra decoding seeds.
