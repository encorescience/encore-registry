The attempt is finished: all 75 claims were tested, with 52 reproduced, 19 partially reproduced, 4 not reproduced and none blocked. The final clean run passed, `check` gives 0 errors, and the handover is written to `executed/ribeiro-2022/handover`. I did not verify my own work, commit anything or change the claims file.

## 1. Outcomes

"A" means the outcome rests on a stated assumption (21 claims). "S" means it changes under one or more of the five seeds (2 claims). Values are from the main analysis, which removes all nonbrain components and rejects artefacts by rule. "Ocular only" is the variant that removes only eye components.

| Claim | Outcome | Why |
|---|---|---|
| fig4a-pd-peak-time | not reproduced | Peak at 2.55 s, against 3 ± 0.3 s |
| fig6s1-pupil-fit-quality-correlates | not reproduced | r = 0.12 with the offset, p = 0.32 |
| fig10a-cnv-time-on-task (A) | not reproduced | t = 1.15, p = 0.255 (paper p = 0.006) |
| prestim-eeg-sine-predicts-rt | not reproduced | Signs agree, but no channel is significant |
| errors-misses-more-in-older | partially | Percentages fit, p = 0.090 |
| included-trial-numbers (A) | partially | Means fit, but the older group has fewer trials |
| fig2d-cnv-amplitude-stronger-left-central (A) | partially | Largest difference at TP7, next to left central |
| fig5s1-eeg-fit-quality | partially | R² in the older group is 0.956, just outside 0.97 ± 0.01 |
| fig6s1-pupil-fit-quality | partially | Group test agrees, R² is lower |
| fig7a-cnv-variability-aperiodic-fcz (A) | partially | Exponent in the young, p = 0.060 |
| fig7b-aperiodic-other-channels (A) | partially | Holds for the offset, not for the exponent |
| fig7s1-cnv-variability-low-frequencies (A) | partially | In the older group the maximum is one bin higher |
| fig8-cnv-adjusted-no-group-difference (A) | partially | A difference remains after slow power, p = 0.035 |
| fig8-cnv-adjusted-other-channels | partially | Other channels remain after the exponent and slow power |
| fig8-pd-exponent-offset-not-enough | partially | Holds for the offset; exponent p = 0.095 |
| fig10-explained-variance-higher-in-young (A) | partially | Holds for the pupil, not for the EEG |
| fig10a-cnv-coefficients-no-group-difference (A) | partially | Run differs, p = 0.029 (paper 0.051) |
| fig10b-pd-other-predictors-no-effect (A) | partially | Run p = 0.049, time-on-task p = 0.030 |
| fig11a-adjustment-increases-cnv-rt-correlation (A) | partially | Right direction, no channel significant |
| fig12a-cnv-pd-correlation (A) | partially | Strongest channel is central in the third window |
| fig12b-cnv-pd-correlation-window-and-adjustment (A) | partially | Two of four effects hold |
| fig12c-rt-variance-explained (A) | partially | Four of six values within tolerance |
| simple-rt-pd-correlates-with-rt | partially | Correlation holds, but the adjustment does not strengthen it |

**Reproduced (52):**

| Group | Claims |
|---|---|
| Behaviour | fig1b-rt-median-no-difference, fig1b-rt-variability-higher, rt-coefficient-of-variation-no-difference, errors-total-low, errors-commission-no-difference, errors-responses-to-cue-more-in-older |
| CNV | fig2c-cnv-strongest-at-fcz, fig2b-cnv-amplitude-fcz-no-difference, fig2b-cnv-variability-fcz, fig2f-cnv-variability-parieto-occipital (A), fig3a-cnv-rt-correlation (A, S), fig3a-cnv-rt-correlation-no-group-difference, fig3b-fast-responses-more-negative-cnv |
| Pupil response | fig4b-pd-amplitude-no-difference, fig4b-pd-variability-reduced, pd-rt-no-correlation-unadjusted |
| Spectra | fig5b-exponent-reduced, fig5b-offset-reduced, fig5b-alpha-power-reduced-occipital (A, S), fig5b-beta-power-increased, fig5s1-eeg-fit-quality-correlates, fig6-pupil-exponent-reduced, fig6-pupil-offset-reduced, fig6-pupil-spectrum-aperiodic |
| Variability and spectra | fig7b-alpha-only-young-posterior, fig7b-beta-not-associated (A), fig7c-pd-variability-aperiodic (A), fig7s1-pd-variability-slow-frequency, fig8-cnv-adjustment-interaction, fig8-pd-adjustment-interaction, fig8-pd-slow-power-explains-difference |
| Single-trial models | fig9-evoked-amplitude-depends-on-phase, fig10-full-model-explained-variance, fig10-model-without-phase-explains-less (A), fig10a-cnv-time-on-task-stronger-in-young, fig10a-cnv-slow-fluctuation-effect, fig10a-cnv-run-and-alpha-no-effect, fig10b-pd-slow-fluctuation-effect, fig10b-pd-coefficients-no-group-difference |
| Adjusted responses | fig11a-adjusted-cnv-rt-more-electrodes, fig11b-adjusted-pd-rt-correlation, fig11b-adjustment-changes-pd-rt-correlation, fig11s1a-adjusted-cnv-variability-still-reduced (A), fig11s1b-adjusted-pd-variability-still-reduced |
| CNV, pupil and reaction time | fig12b-cnv-pd-correlation-no-group-effect, fig12c-joint-model-explains-more, fig12c-single-models-no-difference, fig12c-explained-variance-higher-in-older |
| Before the cue | prestim-eeg-cosine-and-groups-no-effect, prestim-pupil-cosine-predicts-rt, prestim-pupil-cosine-controls-time-on-task, prestim-pupil-sine-and-groups-no-effect |

## 2. Dataset, assumptions and questions

**Dataset findings (all minor)**
- `response_time` is n/a in every row. Reaction times can be computed from the event samples.
- The labels and values in `events.json` do not match the event tables.
- `events.json` describes the error tones (values 3, 7 and 11) wrongly or incompletely.
- Electrode coordinates are in cm, while the sidecar says mm.
- The pupil channels are uncorrected, and nothing says so.
- The metadata do not link this paper.

**Main assumptions**
- All components that did not look like brain activity are removed, classified automatically. Epochs are rejected by rule, where the authors did it by eye. I fixed both choices before seeing any outcome.
- Removing only ocular components agrees with the paper more often, for example on fig7a, fig8 (CNV) and fig11a. I report it as a variant and did not adopt it for that reason.
- Named scalp regions are read broadly where the readings give different outcomes.

**Questions for the paper's authors**
1. Which independent components were removed?
2. Which EEG periods and pupil epochs were rejected?
3. Which trials entered the Figure 10 models? The Methods and the code differ.
4. Which electrodes are marked in Figures 2D, 2F, 3A, 5B and 12A?
5. Was the 0.977 Hz bin included in Figure 7, figure supplement 1?

**Also recorded about the paper**
- Two indexing errors in the published code, which do not change the outcomes here.
- Some printed degrees of freedom do not fit the stated samples.
- The joint reaction time model rests on ordinary R², which cannot fall when a predictor is added. With adjusted R² it does not beat the CNV alone (p = 0.18).

I asked a reader no questions.

## 3. Protocol points

1. **Run time:** the target of under ten minutes does not fit 23 GB of raw recordings. I used 23 minutes on four processes.
2. **Combining open choices:** it does not say how to combine several open details that multiply. I fixed one main analysis in advance and ran the others as variants.
3. **When to use `assumed`:** it is unclear whether it applies when only a variant differs. I used it whenever an open reading could change the outcome.
4. **`seed_sensitive`:** it is unclear when only one reading of a region changes under a seed. I marked those claims.
5. **`inputs`:** it is unclear whether outside code read only for methods counts. I listed it.
6. **Seeds:** the seed rule does not cover algorithms with random internal starts. I made the outlier step deterministic.
7. **Several readings:** the claims file accepts `errors-total-low` if any one reading matches, which differs from step 1.6. I followed the claims file.
8. **Run-to-run differences:** component analysis differs in the last digits between runs, which shifts p values and channel counts near a limit. The protocol does not say how to quote these, so I rounded them or gave ranges.
9. **Reimplemented toolbox steps:** there is no guidance on validating them. My filter error below surfaced only through a mismatch with the paper.

## 4. Runtime and failures

- **Final run:** 23 min 10 s, with no error cells. An earlier clean run took about the same. I repeated it after correcting a few quoted values and the notebook's formatting.
- **My filter error:** my first band-pass filter let part of the electrode offsets through and produced false failures, such as in fit quality and slow power. I fixed it and reprocessed all 75 participants (22 min) before the clean runs. No reported result uses the faulty version.
- **Harmless messages:** library deprecation and progress messages still appear in the executed notebook.
