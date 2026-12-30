# Shalamberidze, Nash & Caplan (2025) from OPENNEURO:ds007609

Tests the findings of [Shalamberidze et al. (2025)](https://doi.org/10.1162/imag.a.44) on
[OPENNEURO:ds007609](https://openneuro.org/datasets/ds007609/versions/1.0.0), snapshot 1.0.0: resting-state EEG
of 51 participants, raw and cleaned, with their anxiety questionnaire scores.

| Claim | Outcome |
|---|---|
| Theta and alpha oscillations (Pepisode) at Fz during eyes-open and eyes-closed rest together significantly predict BIS scores. | Reproduced |
| Higher theta oscillations at Fz during eyes-open rest predict higher BIS scores. | Reproduced |
| Lower alpha oscillations at Fz during eyes-open rest predict higher BIS scores. | Reproduced |
| Oscillations at Fz during eyes-open rest predict BIS better than those during eyes-closed rest, which are not significant predictors. | Reproduced |
| Theta and alpha power at Fz during eyes-open and eyes-closed rest together significantly predict BIS scores. | Reproduced |
| Higher theta power at Fz during eyes-open rest predicts higher BIS scores, as theta oscillations do. | Reproduced |
| Lower alpha power at Fz during eyes-open rest predicts higher BIS scores, as alpha oscillations do. | Reproduced |
| Theta and alpha oscillations at Pz during eyes-open and eyes-closed rest together fall just short of significantly predicting BIS scores. | Reproduced |
| In the Pz oscillation model, eyes-open alpha is the only significant predictor of BIS, with lower alpha going with higher scores. | Reproduced |
| Theta and alpha power at Pz during eyes-open and eyes-closed rest together significantly predict BIS scores, unlike the oscillations there. | Reproduced |
| In the Pz power model, eyes-open alpha is the only significant predictor of BIS, with lower alpha going with higher scores. | Reproduced |
| Bayes factors do not give enough evidence to include eyes-open alpha at Pz, as oscillations or as power, in the models of BIS. | Reproduced |
| Power at Pz explains less of the variance in BIS scores than theta and alpha power or oscillations at Fz. | Reproduced |
| Theta and alpha oscillations at Fz and Pz entered together, eight predictors, significantly predict BIS scores. | Reproduced |
| In the combined oscillation model, eyes-open theta at Fz is the only significant predictor of BIS, with a positive coefficient. | Reproduced |
| Of the eight predictors in the combined models, frontal midline theta oscillations during eyes-open rest are the only one well supported by Bayes factors. | Partially reproduced |
| Theta and alpha power at Fz and Pz entered together, eight predictors, significantly predict BIS scores. | Reproduced |
| In the combined power model the significant predictors of BIS are theta power at Fz during eyes-open rest (positive) and during eyes-closed rest (negative). | Reproduced |
| Parietal alpha power, which predicts BIS on its own, is no longer a significant predictor when the frontal measures are in the model. | Reproduced |
| When the regressions are repeated on 10% to 100% of the recording, the average betas level off, and 30% to 50% of the data already gives stable predictions of BIS. | Reproduced |
| Eyes-open alpha oscillations at Fz correlate negatively with BIS, STAI trait and TIPI neuroticism scores. | Reproduced |
| Eyes-open alpha oscillations at Pz correlate negatively with BIS and STAI trait scores; the correlation with TIPI neuroticism is also negative, but Table 3 marks it only as p < 0.1. | Partially reproduced |
| Theta oscillations do not correlate significantly with any of the anxiety questionnaires; the nearest is a marginal positive correlation of eyes-open theta at Fz with BIS. | Reproduced |
| Across single frequencies, oscillations from 1 to 8 Hz are positively associated with BIS and those from 8 to 32 Hz more negatively, so the effects are not limited to theta and alpha. | Reproduced |
| The correlation of BIS with eyes-open oscillations at 8 Hz follows the negative trend of alpha and not the positive one of theta, although 8 Hz is counted as theta. | Reproduced |
| Frontal alpha asymmetry in oscillations, at the mid-frontal and lateral-frontal pairs with eyes open and closed, does not predict BIS scores, as a model or by any single predictor. | Reproduced |
| Frontal alpha asymmetry in power does not predict BIS scores, as a model or by any single predictor. | Reproduced |
| Greater rightward lateral-frontal (F8-F7) alpha oscillation asymmetry during eyes-open rest goes with lower overall BIS scores. | Reproduced |
| Split by subscale, the correlation with eyes-open lateral-frontal alpha oscillation asymmetry is significant for the fear-related J-FFFS items but not for the anxiety-related J-BIS items. | Reproduced |
| Alpha asymmetry in power does not correlate with the BIS scale or its subscales. | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

Most outcomes rest on assumptions about details the paper leaves open. The notebook shows every reading.

- For power, the reading adopted is the one that gives the printed coefficients that no claim tests. Under the first
  reading of the claims file seven claims would come out weaker.
- For the asymmetry of oscillations it is the plain difference, not the log ratio of the Methods. With the log ratio the
  two correlations of Table 5 are near zero.
- The theta results rest on one participant, sub-1033. Without this participant theta with eyes open at Fz is not
  significant in any model.
- Pz was interpolated from other sensors in 38 of the 46 participants with BIS.
- Four participants with BIS had more than 20% of their ICA components removed, the paper's own limit for exclusion, but its
  n of 46 includes them. Without them five claims would not be reproduced, among them that the Pz oscillation model is not
  significant.
- The plateau of Figure 3 meets its criterion, but so do shuffled BIS scores.

Checks made: sampling rate, length and beeps of every file; `events.tsv` against the beeps in the headers; raw
against cleaned recordings; alpha with eyes closed against open; recordings deposited twice; the scores against the
paper's means and ranges; the six sensors against their positions; which sensors were interpolated; the models with each participant,
the recordings of large amplitude, and the participants above the paper's limit on components, left out; the files of snapshot
1.0.0 against those of 1.1.0.

- `reproduce_shalamberidze_2025.ipynb`: the analysis. Most of its time goes to streaming 15 GB of recordings.
- `restbosc.py`: loading the files, BOSC (Pepisode and wavelet power), the regressions and the JZS inclusion Bayes
  factors. Other notebooks on this dataset can import it.

The attempt record is [`attempts/shalamberidze-2025-01.yaml`](../../attempts/shalamberidze-2025-01.yaml).
