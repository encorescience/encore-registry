## A. Outcomes

All 26 claims in the claims file are tested in the notebook, and none is treated as blocked. My outcomes use the reading the notebook adopts: model A (2019 code), cluster rule (i), 40 seizures from 13 subjects. The claims file calls model A the reading the paper best supports. Where other readings differ, I say so.

| Claim | My outcome | Reason |
|---|---|---|
| fig1-htb-lf-widespread | not_reproduced | 0/0/0 channels for delta, theta and alpha under A, Bi and Bii with both cluster rules (cell 24). It becomes partial only when HRV power is smoothed over 10 s or 5 s. |
| fig1-htb-lf-theta-almost-all | not_reproduced | 0 of 29 channels under every named reading. The best variant gives 3 (cell 26). |
| fig1-htb-lf-beta-regions | not_reproduced | 0 channels under A and Bi. Bii gives partial, with right-sided channels only (cell 28). |
| fig1-htb-lf-minimum-p | not_reproduced | The smallest p is delta>HF at 3.9e-5, then theta>HF. The best of LF>delta and LF>theta is 0.044 (cell 30). |
| fig1-htb-hf-less-spread | not_reproduced | LF 0 against HF 0 under A, so HF is not smaller. This is a floor effect, and it turns to reproduced with HRV smoothing of 20 s or less (cell 32). |
| fig1-htb-hf-theta-right-posterior | not_reproduced | No significant channel under any reading or variant (cell 34). |
| fig1-htb-hf-alpha-frontal | not_reproduced | No channel survives the cluster rule under any reading or variant (cell 36). |
| fig1-htb-hf-delta-small-cluster | not_reproduced | No preictal-higher channel. Bi gives 2 channels in the opposite direction (cell 38). |
| fig1-bth-hf-central | partially_reproduced | Under A, delta>HF and theta>HF are each significant at 29 of 29 channels, so nothing is concentrated centrally. Bi and Bii give not_reproduced (cell 40). |
| fig1-bth-alpha-beta-hf-none | not_reproduced | A gives 25 alpha and 24 beta channels, smallest p 0.00039. Bi and Bii give none, which would be reproduced (cell 42). |
| fig1-bth-lf-none | reproduced | A gives 0 channels, smallest p 0.05, and all A variants agree. Bi and Bii contradict it, with up to 29 channels postictal-higher (cell 44). |
| fig1-beta-only-htb-lf | not_reproduced | beta>HF has 24 channels under A, and beta>LF has 29 under Bi and Bii (cell 46). |
| fig1-htb-more-than-bth | not_reproduced | HtB 0 against BtH 107 under A. BtH is larger under every reading and variant (cell 48). |
| fig1-postictal-lower | reproduced | 107 channel maps up and 0 down under A. All of them are brain-to-HF, not the heart-to-brain effects the paper stresses. Bi and Bii give not_reproduced (cell 50). |
| fig1-right-lateralization | reproduced | Reading (a) gives right 51, left 45. Reading (b) gives 0 and 0, so (a) decides. The margin is small and untested (cell 52). |
| fig2-long-windows-comparable | not_reproduced | At 7 and 5 min under A, both brain-to-HF pairs are present but all three LF-to-brain pairs have 0 channels. The 10 s HRV variant gives partial (cell 56). |
| figs1-short-windows-weaker | partially_reproduced | Counts at 10, 7, 5, 3, 2 and 1 min are 107, 86, 83, 83, 111 and 33. Only 1 min is below all the long windows (cell 58). |
| figs1-direction-consistent | partially_reproduced | Reading (b), which the criterion adopts, holds at 5 of 6 lengths, failing at 5 min with 5 channels down. Reading (a) holds at 0 of 6 (cell 60). |
| fig3-theta-hf-preictal-higher | reproduced | The lowest preictal minute (+0.224) is above the highest postictal one (−0.160). This holds in all 12 named combinations, and the central difference is larger, 0.696 against 0.597 (cell 64). |
| fig3-theta-hf-time-course | partially_reproduced | The low first minute and the rebound at +2 hold. The early preictal peak does not (cell 66). |
| fig3-lf-delta-time-course | not_reproduced | The preictal mean (−0.033) is below the postictal mean (+0.033), so part 1 fails under A and Bi. The 10 s variant gives partial (cell 68). |
| fig3-hf-theta-near-seizure | not_reproduced | The near difference is −0.14 under A and negative in all 12 named combinations (cell 70). |
| fig3-hf-theta-recovery | reproduced | The criterion is met over all channels (−0.03 / +0.06 / +0.01) and temporal channels (−0.01 / +0.04 / −0.00). This is weak support (see B4). |
| figs3-surrogate-none | reproduced | 0 channels under every named reading, placement and event count (cell 76). |
| figs4a-far-vs-preictal-limited | reproduced | No cluster in the adopted reading. One combination (starts, b, A, i) gives partial (cell 78). |
| figs4b-far-vs-postictal-several | reproduced | Four pairs are far-higher, at 28 to 29 channels each, against 0 for far versus preictal. Only two of the paper's six pairs recur. Bi and Bii mostly give partial or not_reproduced (cell 80). |

## B. Problems

1. **[affects a conclusion] The HRV smoothing window decides several outcomes** (`spwv_power`, cells 19–20).
   - The claims file lists MATLAB's default window as a standard choice. That default is 60 s for a 10-min window, and the paper does not state a window.
   - Shorter smoothing changes these claims:
     - fig1-htb-lf-widespread: partial at 10 and 5 s.
     - fig1-htb-hf-less-spread: reproduced at 20 s or less.
     - fig1-htb-lf-beta-regions: partial at 15 s only.
     - fig2-long-windows-comparable: partial at 10 s.
     - fig3-lf-delta-time-course: partial at 10 s.
     - fig3-hf-theta-recovery: not_reproduced or partial at 10 s.
   - The adopted outcomes follow the criterion, but these negatives should be described as dependent on this choice. The printed line "the named readings agree" does not cover it.
   - The shorter windows were run only with 2 s EEG band power, not with Wigner-Ville EEG power.

2. **[affects a conclusion] Models A and B often give opposite answers.**
   - The sharpest cases are fig1-bth-lf-none, fig1-postictal-lower, fig1-bth-alpha-beta-hf-none and figs4b-far-vs-postictal-several.
   - Adopting A is justified by the claims file, but these outcomes hold for the 2019 code only.

3. **[does not affect a conclusion] The brain-to-HF effect under A may largely reflect EEG amplitude** (`model_2019`).
   - BtH is a heartbeat term divided by the square root of unnormalised EEG power, and no EEG artifacts are rejected.
   - A postictal rise in EEG power would therefore lower BtH in every band. The scalp-wide effect in all four bands fits this, and it disappears under B, which rescales each series.
   - This is a property of the authors' model. It limits what the "reproduced" brain-to-HF results mean, and the notebook does not test it.

4. **[does not affect a conclusion] fig3-hf-theta-recovery passes the criterion without the paper's pattern** (cell 72).
   - The first two postictal minutes are above the preictal level, not below it, and the differences are under 0.1 z.
   - There is no postictal drop to recover from, as cell 70 also shows.

5. **[does not affect a conclusion] The seizure set is not the paper's.**
   - 41 seizures qualify against the paper's 38, and one is dropped by the author's own 50% artifact threshold (cell 6).
   - The 41-seizure and 38-seizure variants give the same Figure 1 outcomes. The 38-seizure set has 12 subjects, not 13.
   - The far-window counts are 30 and 27 against the paper's 28 and 25.

6. **[does not affect a conclusion] Seizures are treated as independent.** This follows the paper. With one value per subject, brain-to-HF falls from 107 to 22 channels, and no Figure 1 outcome changes.

7. **[does not affect a conclusion] One-sample slip in `model_2019`.** The first BtH value is dropped, while `interplay` still labels the series from second 1. Compared with a direct port, the values match exactly apart from this 1 s shift.

8. **[does not affect a conclusion] The lag window may be half the intended length** (`_band_edge`). The docstring says "a half of the lags", but the code uses a half-length of a quarter of the signal. MATLAB's page does not settle which is right. The effect is negligible at 10 min and could matter for LF power in 1- and 2-min windows.

9. **[does not affect a conclusion] Seizure timing is uncertain by up to 20 s** in 20 seizures (cells 8–9). The notebook states this. It matters most for the 1-min windows and the Figure 3 minutes, and no shifted variant was run.

**Checks that passed**
- **Synthetic tests:** `arx` matches least squares, and `test` matches SciPy's signed-rank p values exactly. `poincare` matches a direct port of the MATLAB loop. `spwv_power` recovers the expected power ratios and band separation.
- **Model code:** I compared the ports with the authors' code at both commits and found no other discrepancy that matters.
- **Windows, bands and thresholds:** these follow the claims file. There is no train/test split, so leakage does not arise.
- **Claims file:** I found no misreading of the paper's text or of Figures S1, S3 and S4.
- **Archive:** nothing is blocked, so no archive check was needed for that. I did confirm the late end time listed for PN00 seizure 3.

## C. What I could not check

- **The disagreement rule.** The claims file defers to `docs/protocol.md`, which is not in my materials. I relied on the claims file's statement that A is best supported.
- **Figures 1 to 3.** Their images were not supplied, so I could not confirm the region lists or "about three electrodes" read from them.
- **R-peak quality.** Only summary scores are shown. ECG traces with detected beats for the worst windows (PN03-2, PN10-1) would allow a check.
- **EEG amplitude as the cause of the brain-to-HF effect.** A pre/post test of band power per channel, and of the heartbeat term alone, would settle B3.
- **Smoothing and EEG power separately.** Model A with Wigner-Ville EEG power and HRV smoothing of 5 to 30 s would separate the two.
- **Wigner-Ville over a longer segment.** The authors may have computed it on the whole recording before cutting windows, which would change the default smoothing. An output for that reading would show whether it matters.
- **Exact MATLAB behaviour.** I could not run `wvd` or `arx`. A reference output from MATLAB would settle B8.
- **The paper's 38, 28 and 25 events.** The paper does not list them, so no notebook output could resolve this.
