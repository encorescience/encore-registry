# Polonenko & Maddox (2024) from OpenNeuro ds005340

Tests the findings of [Polonenko and Maddox (2024)](https://doi.org/10.1121/10.0034329) on
[OPENNEURO:ds005340](https://openneuro.org/datasets/ds005340/versions/1.0.4), snapshot 1.0.4, which
holds the raw EEG of 15 participants listening to clicks and to peaky speech of a male and a female
narrator at mean rates or f0s of 123, 150 and 183 Hz, and the stimuli with their pulse times.

| Claim | Outcome |
|---|---|
| fig1b-natural-ratio | Reproduced |
| fig1b-natural-male-earlier | Reproduced |
| fig1b-ratio-as-in-previous-work | Blocked: dataset missing |
| fig3a-correlation-male-female | Reproduced |
| fig3a-correlation-split-half | Partially reproduced |
| matched-f0-reduces-talker-difference | Reproduced |
| fig3b-male-larger | Reproduced |
| fig3b-male-earlier | Reproduced |
| fig3b-talker-difference-largest-at-150 | Reproduced |
| fig3b-amplitude-falls-with-f0 | Reproduced |
| fig3b-latency-rises-with-f0 | Reproduced |
| fig3b-narrator-slopes-similar | Reproduced |
| fig3b-female-smallest-latest | Reproduced |
| fig3b-clicks-larger | Reproduced |
| fig3b-clicks-earlier | Partially reproduced |
| fig3b-click-slopes-similar | Partially reproduced |
| fig3a-clicks-distinct-early-waves | Not reproduced |
| click-speech-gap-smaller-than-before | Blocked: data missing |
| fig2-isi-distributions | Reproduced |
| fig4-model-speech-f0-trend | Reproduced |
| fig4-model-clicks-larger-earlier | Reproduced |
| fig4-model-click-latency-flat | Reproduced |
| fig4-model-no-talker-difference | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning
and the differences from the paper's method.

The outcomes follow the order of filtering in the paper's Methods. The paper's code filters in
another order, and with it the correlation tests of the paper come out exactly (W = 10, 28 and 44).
Some other numbers differ from the paper's in both orders, among them the latency difference between
clicks and speech.
The early waves of the click ABR are judged by a measure of the registry's, as the paper gives none, so
that outcome is not evidence against the paper's description.
The authors picked wave V by eye and their picks are not public, so it is picked by rule here.
Two rules were run. They share the peak and differ in the trough, and give the same outcomes.

Checks made: ages and sexes against the paper; the trial table against the trigger codes of all 810
trials of each participant; the drift between the amplifier and sound card clocks; each participant's
ABRs against a null made with other trials' pulse times; the stimuli's f0s and rates; recordings
deposited twice (none); the stored nerve model output against a new run of the model on two trials;
amplifier saturation in all recordings; and snapshot 1.0.2, which the paper cites, against 1.0.4 (same data).

- `reproduce_polonenko_2024.ipynb`: the analysis. It streams about 23 GB (20.6 GB of recordings and
  stimuli, and four recordings a second time for a data check) and takes about five minutes.
- `peaky.py`: loads the EEG and stimuli, derives the ABRs, picks wave V, fits the mixed model and
  computes the modeled ABRs. It can also
  compile the auditory nerve model, for the check of the stored output, which needs a C compiler. Other notebooks on this dataset can import it.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/polonenko-2024-01.yaml`](../../attempts/polonenko-2024-01.yaml).
