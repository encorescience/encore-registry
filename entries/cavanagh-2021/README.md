# Cavanagh et al. (2021) from OpenNeuro ds003638

Tests the findings of [Cavanagh et al. (2021)](https://doi.org/10.1038/s41398-021-01562-w) on
[OpenNeuro ds003638](https://openneuro.org/datasets/ds003638/versions/1.0.0), snapshot 1.0.0. It
holds the EEG of 57 people doing three tasks and, in its code folder, the epoched recordings of the
mice that did the same tasks.

| Claim | Outcome |
|---|---|
| In humans the mean breakpoint on the progressive ratio task was around 7. | Reproduced |
| In mice the breakpoint on the progressive ratio task was around 4. | Not reproduced |
| Neither humans nor mice showed a sex difference in the number of trials completed or in the breakpoint. | Reproduced |
| In humans, posterior alpha power during the progressive ratio task was higher at the end of the task than at the start. | Reproduced, on an assumption |
| In mice, posterior alpha power during the progressive ratio task was higher for the last than for the first rewarded responses. | Reproduced |
| Sex had no main effect on posterior alpha power in the progressive ratio task, and did not interact with time, in either species. | Reproduced, on an assumption |
| In humans, the change in posterior alpha power (last minus first) correlated negatively with the breakpoint. | Not reproduced, on an assumption |
| In humans, the time spent on the progressive ratio task did not correlate with the breakpoint. | Not reproduced |
| In a stepwise regression, seconds on the task did not predict the human alpha difference, while adding the breakpoint significantly improved the model. | Reproduced, on assumptions, at p = 0.05 (a proposed change to partially reproduced was not agreed) |
| In mice, alpha power was not related to the number of epochs completed. | Reproduced |
| Mice with a breakpoint of four had a higher alpha power than mice with a breakpoint of seven, but not significantly so. | Blocked (too few or no units under the paper's rule) |
| Human accuracy on the probabilistic learning task was greater than chance. | Reproduced |
| Human accuracy on the probabilistic learning task did not differ between the sexes. | Reproduced |
| The accuracy of all mice on the probabilistic learning task did not differ from chance. | Reproduced |
| The mice kept for the probabilistic learning EEG analysis performed above chance. | Reproduced |
| In humans, frontal delta power after rewards was greater for low probability than for high probability rewards. | Reproduced, on an assumption |
| In humans, reward-locked frontal delta power was greater in males than in females, with no interaction with probability. | Reproduced, on an assumption |
| In mice, frontal delta power after rewards was greater for low probability than for high probability rewards, by 0.65 dB on average. | Reproduced |
| In mice, reward-locked frontal delta power showed no main effect of sex and no interaction of sex with probability. | Reproduced |
| A second cohort of 12 mice, trained on one stimulus pair rewarded at 100% and 50%, chose the better option about 80% of the time, above chance. | Not reproduced |
| In the second cohort of mice the low minus high probability delta difference was not significant, but its mean was the same as in the first cohort, 0.65 dB. | Reproduced |
| In humans, masking the stimuli (hard condition) lowered the hit rate. | Reproduced |
| In humans, hit reaction times were longer in the hard than in the easy condition. | Reproduced |
| In humans, d prime was lower in the hard than in the easy condition. | Reproduced |
| In humans, difficulty changed neither the false alarm rate nor the response bias. | Partially reproduced |
| In humans, sex had no main effect on 5C-CPT performance and did not interact with difficulty. | Reproduced |
| In mice, the hard condition gave faster hit reaction times but no change in performance (hit rate, false alarms, d prime, bias). | Reproduced, on an assumption |
| In mice, sex had no main effect on 5C-CPT performance and did not interact with difficulty. | Reproduced |
| In humans, frontal theta power before the response was greater on target than on nontarget trials. | Reproduced, on an assumption |
| In humans, preresponse frontal theta power was greater in the hard than in the easy condition, over both trial types. | Reproduced, on an assumption |
| In humans, response and difficulty interacted, with preresponse theta highest for hard targets, then easy targets, then nontargets. | Reproduced, on an assumption |
| In humans, preresponse frontal theta power on hits was greater for hard than for easy targets. | Reproduced, on an assumption |
| In mice, frontal theta power before the response was greater on target than on nontarget trials. | Blocked (too few or no units under the paper's rule) |
| In mice, preresponse frontal theta power on hits did not differ between hard and easy trials. | Reproduced |
| Sex had no main or interactive effect on preresponse frontal theta power in either species. | Reproduced in humans, on an assumption (mice not testable) |
| In humans, frontal theta power after punishment was greater for low probability than for high probability punishments. | Reproduced, on an assumption |
| In mice, frontal theta power after punishment was not modulated by the probability of the punishment. | Reproduced |
| In mice, frontal theta power after punishment was greater in females than in males. | Reproduced |
| In mice, the low minus high probability theta difference after punishment was larger in animals that performed the task more accurately. | Reproduced |
| In mice, the low minus high probability delta difference after reward was also larger in more accurate animals, but the relationship was not significant. | Reproduced |
| In pre-training on the five-choice serial reaction time task, mice had lower hit rates as the stimulus duration decreased, with no main effect of sex but a sex by duration interaction. | Blocked (data missing) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

"On an assumption" marks the claims that rest on a choice the paper leaves open. For the human EEG
this is which independent components were removed as blinks, as the authors' lists are not deposited.
The regression also rests on how seconds on the task are counted, here from the first to the last
event; with the number of 1 s markers it gives a partial result. The claim on mouse 5C-CPT behaviour
rests on the type of sums of squares, type III, which gives the paper's own F values; with type II two
more measures change.

The regression lies at p = 0.05. The component analysis has several solutions, which one it reaches
differs between machines, and the test passes with some and fails with others: p = 0.0499 and 0.0480
in the run the verifier read, 0.0518 and 0.0515 in the author's run. A run of the notebook can
therefore print either outcome. A change to partially reproduced was proposed, and the verifier did
not agree, since the solutions tried split evenly. The claim stays reproduced by the letter of its
criterion. The authors' own values, with their rows realigned, do not support it.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/cavanagh-2021-01.yaml`](../../attempts/cavanagh-2021-01.yaml).

Checks made on the data: the event codes against the status channel of every recording; the reaction
times and outcomes of the behaviour sheets against the triggers; the trial counts of each task; the
breakpoints of the authors' sheet against the level displays; the removed blink components of the
recordings where they are most in doubt; the reward rates of the mouse events
against the design; repeated traces and traces at the amplifier limits in the mouse files.

- `reproduce_cavanagh_2021.ipynb`: the analysis. It takes about 45 minutes, most of it streaming
  and cleaning the EEG. Its last cell prints the time and the memory used.
- `regression_solutions.ipynb`: the regression on the breakpoint again, with the component analysis
  solved from five seeded starts. It takes about 40 minutes.
- `uh2.py`: reading the snapshot, the events, the mouse files and the EEG, the cleaning of the
  authors' APPLE_UH2.m in Python, wavelet power and the ANOVAs. Other notebooks on this dataset can
  import it.
