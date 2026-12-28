# Matsumoto, Tian, Uchida & Watabe-Uchida (2016) from DRYAD:8cz8w9gxj

Tests the findings of [Matsumoto et al. (2016)](https://doi.org/10.7554/elife.17328) on
[DRYAD:8cz8w9gxj](https://doi.org/10.5061/dryad.8cz8w9gxj), version id 258854, which holds the spikes, licks and event
times of 74 optogenetically identified dopamine neurons from 14 mice in four conditioning tasks with water and air puff.

| Claim | Outcome |
|---|---|
| `fig1-identified-neurons` | Blocked: data missing |
| `fig2-cs-inhibition-excitation` | Partially reproduced, on an assumption |
| `fig2e-cs-value-order` | Reproduced |
| `fig2e-monotonic-neurons` | Reproduced |
| `fig2fg-mixed-cs-intermediate-neurons` | Reproduced |
| `fig2h-mixed-cs-population` | Reproduced |
| `fig2h-monotonic-neurons` | Reproduced |
| `fig2s1-leave-one-animal-out` | Reproduced |
| `fig3-predicted-air-puff` | Reproduced, on an assumption |
| `fig3-air-puff-omission` | Reproduced |
| `fig3s1-predicted-water` | Reproduced |
| `fig4a-inhibition-scales-with-prediction-effect` | Reproduced |
| `fig4b-cs-response-and-prediction-effect` | Reproduced, on an assumption |
| `fig4c-water-air-puff-uncorrelated` | Reproduced |
| `fig4c-most-inhibited-and-excited` | Reproduced, on an assumption |
| `fig4s1-omission-and-prediction-effect` | Partially reproduced, on an assumption |
| `discussion-excitation-before-inhibition` | Reproduced |
| `fig5bg-neutral-cue-excitation` | Reproduced |
| `fig5b-biphasic-air-puff-cs` | Reproduced |
| `fig5hij-low-reward-air-puff-below-nothing` | Reproduced |
| `fig5cde-high-reward-no-difference` | Not reproduced, on an assumption |
| `fig5k-inhibited-share-by-task` | Reproduced |
| `fig5s1-low-contexts-air-puff-below-nothing` | Reproduced |
| `fig5s1-high-contexts-no-difference` | Reproduced |
| `fig5s1g-inhibited-share-by-context` | Reproduced |
| `fig5s1h-air-puff-below-nothing-share` | Not reproduced, on an assumption |
| `fig5s2a-late-response-low-reward` | Reproduced |
| `fig5s2b-late-response-high-reward` | Reproduced |
| `fig5s2-late-inhibition-below-baseline` | Reproduced |
| `fig5s2c-late-discrimination-share` | Not reproduced |
| `fig5s3-cs-and-us-excitation-differ` | Reproduced |
| `fig6-anticipatory-blinking` | Blocked: data missing |
| `fig6s2i-eye-area-by-trial-type` | Blocked: data missing |
| `fig6d-blink-trials-lower-response` | Blocked: data missing |
| `fig6e-low-reward-blink-effect` | Blocked: data missing |
| `fig6e-high-reward-no-blink-effect` | Blocked: data missing |
| `fig6e-blink-inhibition-by-context` | Blocked: data missing |
| `fig6e-inhibition-only-when-blinking` | Blocked: data missing |
| `fig6s3-late-window-blink` | Blocked: data missing |
| `anticipatory-behaviour-rates` | Partially reproduced: licking matches, blinking could not be tested |
| `fig6f-reward-cue-and-licking` | Not reproduced |
| `fig6s4-licking-by-reward-probability` | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

- The difference between the air puff and nothing cues in the high reward probability task has p = 0.04945, where the
  paper prints p = 0.05 and calls it not significant. The numbers agree, and the outcome is a matter of rounding. With
  spike and odor times in whole milliseconds p is 0.0503 to 0.0513, which would be reproduced.
- Two claims on the share of single neurons depend on a test the paper does not name. A reader answered this attempt's
  first questions ([`questions/matsumoto-2016.yaml`](../../questions/matsumoto-2016.yaml)) and amended both criteria to two readings, an
  unpaired t-test and the test chosen by the Methods' normality rule. For `fig5s1h-air-puff-below-nothing-share` the second
  would be reproduced (p = 0.02) and the first is not (p = 0.062); the first is assumed, as the
  criterion says. The counts implied by the paper's printed chi-square favour the second, and a question to a reader on the weighting of the two is open. For
  `fig5s2c-late-discrimination-share` neither reproduces the claim over all neurons.
- The files have two more neurons than the paper uses, not marked in the files or the dataset's README. All are used, and the outcome
  of each claim about the low reward tasks is also shown for every way of leaving out two.

Checks made on the data: the files' SHA-256 digests against Dryad's list; counts of neurons, mice, trials and outcomes
against the paper; outcome probabilities, by session, and event times; spike and lick order and refractory violations; a shared clock of spikes,
licks and events; and duplicate recordings. What was wrong is in the attempt record,
[`attempts/matsumoto-2016-01.yaml`](../../attempts/matsumoto-2016-01.yaml), under `findings`.

- `reproduce_matsumoto_2016.ipynb`: the analysis. It takes under a minute.
- `vta.py`: loading the files, trial rates, and the measures of each neuron. Other notebooks on this dataset can import it.

Dryad needs a token to download files, so the notebook reads them where the registry's workflow puts them (docs/archives/dryad.md).
