# Wang, Liu & Yao (2020) from DRYAD:1c59zw3rs

Tests the findings of [Wang, Liu and Yao (2020)](https://doi.org/10.7554/elife.54474) on
[DRYAD:1c59zw3rs](https://doi.org/10.5061/dryad.1c59zw3rs) (version id 74099), which holds 1176
behaviour sessions of mice that switch between two category boundaries, and the spikes of tracked M2
units in 11 of them.

Of 61 claims, 43 are reproduced, 9 partially reproduced, 5 not reproduced and 4 blocked.

| Finding | Outcome | |
|---|---|---|
| Trials per block, 61.9 | Reproduced |  |
| Switches per session, 6.91 | Reproduced |  |
| The boundary switch influences both stimulus types | Reproduced |  |
| The subjective boundary is lower in low-boundary blocks | Reproduced |  |
| Trials to reverse choice, 6.41 | Reproduced |  |
| gamma1 above zero in both periods | Reproduced |  |
| alpha1 not different from zero | Reproduced |  |
| alpha2 above zero in the stable period only | Reproduced |  |
| gamma2 above zero in both periods | Reproduced |  |
| beta above zero in the switching period only | Reproduced |  |
| Stable period, only fixing gamma1 lowers the CV likelihood | Reproduced |  |
| Switching period, beta, gamma1 and gamma2 are each needed | Reproduced |  |
| Model 4 has a higher CV likelihood than the full model | Not reproduced |  |
| RL model worse in the switching period | Reproduced |  |
| RL model equal to model 4 in the stable period | Not reproduced |  |
| Model 4 best for most mice in both periods | Not reproduced | seed-sensitive |
| Models 1 and 4 beat the RL model on all trials | Reproduced |  |
| Model 4 wins on all trials | Not reproduced |  |
| Model 4 simulations match the reversal, model 1 is slower | Reproduced | rests on an assumption |
| Simulated boundary lower in low-boundary blocks only | Partially reproduced | rests on an assumption, seed-sensitive |
| Performance asymmetry larger in mice's high-boundary blocks | Reproduced |  |
| Parameters recovered from simulated data | Partially reproduced | seed-sensitive |
| gamma2 of model 4 above zero in both periods | Reproduced |  |
| Right choice bias larger after a low SF, switching period | Reproduced | rests on an assumption |
| gamma2 predicts faster reversal | Reproduced | rests on an assumption |
| CNO reduces M2 firing | Blocked: data missing |  |
| M2 inactivation lowers correct rate and latency, switching period | Partially reproduced | rests on an assumption |
| M2 inactivation has no effect in the stable period | Reproduced | rests on an assumption |
| More trials to reverse with CNO, 7.48 against 5.45 | Partially reproduced |  |
| EGFP controls, performance unchanged | Reproduced |  |
| M2 inactivation, no general deficit | Reproduced |  |
| M2 inactivation, stable period model unchanged | Reproduced |  |
| gamma1 unchanged by M2 inactivation | Reproduced |  |
| M2 inactivation reduces gamma2, switching period | Reproduced |  |
| History bias smaller with M2 inactivation | Reproduced |  |
| M2 inactivation slows the change of the DC | Partially reproduced | rests on an assumption |
| Drop in gamma2 recovered from simulations | Reproduced | seed-sensitive |
| EGFP controls, model unchanged | Reproduced |  |
| mPFC and OFC inactivation, performance unchanged | Reproduced |  |
| OFC inactivation tends to lengthen blocks | Reproduced | rests on an assumption |
| mPFC and OFC inactivation, model unchanged | Partially reproduced |  |
| Recorded mice use similar strategies | Partially reproduced |  |
| Win-shift strategy, alpha1 below zero | Reproduced |  |
| Recorded mice, bias larger after a low SF | Reproduced | rests on an assumption |
| Preferences equal between hemispheres | Blocked: metadata insufficient |  |
| Choice preference correlated between correct and wrong trials | Partially reproduced |  |
| Choice and history preference anticorrelated, correct trials | Reproduced |  |
| Correlation present in each hemisphere | Blocked: metadata insufficient |  |
| Anticorrelation in all time bins | Reproduced |  |
| Choice not coupled to the trial before last | Not reproduced |  |
| No correlation in wrong trials | Reproduced |  |
| Ipsi-contra preference not coupled to history | Blocked: metadata insufficient |  |
| Choice decoded better in the switching period | Reproduced |  |
| Choice decoded better in correct trials | Reproduced |  |
| Previous stimulus decoded better in the switching period | Reproduced |  |
| Previous stimulus decoded better in correct trials | Reproduced |  |
| Choice accuracy rises during holding | Partially reproduced |  |
| Switching advantage for choice near stimulus onset | Reproduced |  |
| Previous stimulus accuracy peaks at port entry | Reproduced | seed-sensitive |
| Switching advantage for history at entry and after Go | Reproduced |  |
| History accuracy falls more in wrong trials | Reproduced |  |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

## Checks made

- The zip's SHA-256 matches the archive's, and the groups, mice and sessions are those of the paper.
- Every trial has a documented code, and no session is deposited twice.
- All 2144 unit-sessions match a behaviour file of the same mouse by their trial sequence, and the
  choice signal in the spikes is strongest when spikes and trials are aligned.
- The compiled fits reach the optimum that scipy's SLSQP finds, on a sample of mice and models.
- Reversal fits that cross 50% outside the data are counted, and parameters at a bound are listed by
  mouse and model.
- Decoding is compared with shuffled labels and with neurons and mice drawn with replacement, and the
  correlations of preferences with neurons that code only the choice.

## The dataset

- The hemisphere of each recording is not given, which blocks three claims, and the recordings around a CNO injection are absent, which blocks one.
- The paper's rule selects 150 and 96 neurons where the paper has 113 and 72.
- The files do not follow the stated switch criterion in every group. In the Figure 1 mice 28.7% of switches come with fewer than 7 of the last 10 reversing-stimulus trials correct.
- Seven of the 13 EGFP mice were shown the wider stimulus set, and the two frequent stimuli make up 85 to 92% of trials, where the paper says 90%.
- Seven pairs of units recorded together meet the paper's own rule for duplicates, which should have removed them. One pair has both units among the selected neurons. Leaving the seven units out changes no outcome.
- The first two trials after every boundary switch are the reversing stimulus, which the paper does not describe.
- The unit of the response latencies is not stated. The values fit milliseconds.

## Results that hold by the criterion and need care

- Figure 3, figure supplement 7. Most of the right choice bias in the Figure 1 mice comes from the recovery of choices after a switch. At matched trial positions it is +0.020 and -0.029 (p = 0.0645). In the recorded mice it stays at matched positions (p = 0.001).
- Figure 5L and its figure supplement 6A and 6B. In correct trials the task ties the previous stimulus to the choice, and neurons that code only the choice give the same correlation. The accuracy for the previous stimulus in Figure 6B (0.872 against 0.653 for such neurons) and the wrong trials of Figure 5M are not explained by the choice alone.
- Figure 6A. The higher accuracy for choice in the switching period (0.701 against 0.673) could vanish with another draw of neurons (95% range -0.029 to +0.104).
- Figure 4H. The outcome is partial because model 1 is read at trial 15. Between trials 2 and 14 its DC also moves more slowly with CNO.

## Differences from the paper's method

- Fits use a compiled bound-constrained Newton method in place of Matlab's fmincon. It was checked against scipy's SLSQP on a sample of fits. Folds hold whole blocks.
- The decoder is an own linear SVM in place of fitcsvm, with the same default box constraint.
- The psychometric function is fitted by maximum likelihood in place of psignifit, whose settings the paper does not give.
- Where the paper leaves a choice open, every reading is run. Outcomes that rest on one of them are marked in the table, and the attempt record puts the question to the paper's authors.
- Results per recording session cannot be given, as no session has enough trials for the paper's rule.

The attempt record, with the reasons and the open questions, is
[`attempts/wang-2020-01.yaml`](../../attempts/wang-2020-01.yaml).

- `reproduce_wang_2020.ipynb`: the analysis. It takes about 24 minutes on 4 CPUs, most of it the
  cross-validated fits under five seeds.
- `flexcat.py`: loading the files, the behavioural measures, the dynamic decision criterion and RL
  models, simulation, neuronal preferences and decoding. Other notebooks on this dataset can import it.
