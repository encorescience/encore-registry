# Cecchini et al.: learning in sequential decisions with consequences

This entry tests the findings of Cecchini et al. (doi:10.1101/2023.02.14.528595; version of record
doi:10.3389/fnbeh.2024.1399394) on the behaviour of 28 participants in the consequential decision-making task, EBRAINS
A6JP-E63, version v1, and on the paper's three-layer model of the task.

Of 38 claims, 32 are reproduced, 3 partially reproduced, 1 not reproduced and 2 blocked. 12 outcomes rest on a choice
the paper does not state.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

## Notebooks

| Notebook | What it tests | Runtime |
|---|---|---|
| `behaviour.ipynb` | Behaviour in the consequential decision-making task | 3 min |
| `model.ipynb` | Simulations of the three-layer model | 7 min |
| `fits.ipynb` | Fitting the model to three sample participants, and parameter recovery | 25 min |
| `all-participants.ipynb` | Fitting the model to all 28 participants | 35 min |
| `all-participants-checks.ipynb` | Further fits to all 28 participants: more seeds, another scaling, RTs without floored trials | 25 min |

Helpers: `cdm.py` (loading, learning rule, mixed models), `model.py` (the model and the measures of its fit), `fits.py` (the
fit of participants).

## Outcomes

| Claim | Outcome |
|---|---|
| learned-nh0 | reproduced |
| learned-nh12 | reproduced |
| figs2-nested-learning | reproduced, assumed |
| fig2a-learning-times | reproduced, assumed |
| fig2b-visual-discrimination | reproduced |
| fig2c-performance-difficulty | reproduced |
| fig2d-rt-difficulty | reproduced |
| fig2e-optimal-choice-trial | reproduced |
| fig2e-optimal-choice-horizon | reproduced |
| fig2e-optimal-choice-time | reproduced, assumed |
| fig2e-optimal-choice-ds | reproduced |
| fig2e-groups-differ | reproduced, assumed |
| fig2f-rt-trial | reproduced, assumed |
| rt-longer-with-consequence | reproduced |
| fig2f-rt-horizon | reproduced, assumed |
| fig2f-rt-ds | reproduced |
| fig2f-rt-time | reproduced, assumed |
| fig2f-groups-differ | reproduced, assumed |
| figs1a-size-before-learning | reproduced |
| figs1b-nonlearners-order | blocked (methods_underspecified) |
| figs1-nonlearners-choose-larger | reproduced |
| questionnaire-strategies | blocked (data_missing) |
| figs3a-nh0-order | reproduced, assumed |
| figs3b-nh1-faster-after-nh2 | reproduced |
| figs3c-nh2-faster-after-nh1 | reproduced |
| fig3-sample-participants | reproduced |
| fig3c-negative-rts | reproduced |
| table1-learning-times | reproduced |
| fig9b-initial-bias | reproduced |
| fig5b-initial-condition | reproduced |
| fig7a-rt-tau-threshold | reproduced, assumed |
| figs4-rt-noise | reproduced |
| fig7b-learning-time-parameters | reproduced |
| fig8-example-simulation | reproduced |
| table1-model-parameters | not reproduced |
| fig9d-fit-quality | partially reproduced |
| figs5-parameter-recovery | partially reproduced, assumed |
| fig10-fit-all-participants | partially reproduced, assumed |

## Main results

- The learning rule gives 26 participants who learned nH 0 and 22 who learned nH 1 or 2, the paper's numbers, with the
  same six non-learners as Supplementary Figure 2.
- The mixed models match the t values of Table 2, those of RT when RT, episode number and dS are standardised, and so do the statistics on difficulty (F = 160.1 for
  RT; F = 59.7 for performance when it is recomputed from the stimuli, 51.0 with the stored values, against the paper's 59).
- The learning times agree with Supplementary Figure 2 in 150 of 168 blocks, and in 157 when the blocks of a horizon are
  placed by their number and not in the order performed.
- The model behaves as described in the simulations: RT with tau and Delta, learning time with k and uncertainty, and
  the example of Figure 8.
- The goodness of fit of the sample participants is within 10% of the printed one in 8 of 9 values. Within that margin the
  initial performance of participant 1 is fitted less well than printed (0.888 against 0.96). The fitted parameters are not those of
  Table 1 (at most 3 of 9 values in 64 readings). Participant 1 always has the highest learning rate in these. With
  alpha tied to beta, as in the linked code, the result is the same (at most 3 of 9 in 64 readings), though one further
  seed of eight reaches 5. One simulated block per grid point determines tau and beta poorly, so the mismatch reflects this
  as well as any difference from the paper.
- Recovery of known parameters is weaker than printed when a data set is one block, and near the printed values under
  easier designs. With alpha tied to beta on centred stimuli, one seed of five comes within 10% of all three.
- For all 28 participants two of three median fits match for the first nH 1 block. For the second all three do, but under
  three of five seeds only. Without the four participants whose nH 0 block has many onsets at the end of the second
  stimulus, the first block matches under three of five seeds.

## Findings about the dataset

- The events that the descriptor calls first and second stimulus are the left and the right one. In 27 participants
  event 4 comes after event 6 in about half the trials. In subj_069 it is always the earlier one and the order shown
  is not known.
- In 28 of 168 blocks (14 participants) a tenth or more of the trials have a movement onset exactly at the end of the
  second stimulus, 183 ms before the GO signal. This is 8.2% of all trials and 57% of the negative RTs. The RT
  statistics of Table 2 are matched only with these blocks included.
- Performance is 0 in the last episode of the nH 1 blocks (25 of 25 and 21 of 26 participants without an error there)
  and in the first episode of nH 0 (12 of 16), also when all choices were optimal. With the recomputed values the
  paper's F for performance against difficulty is matched.
- Six aborted trials have decision = 1 with no stimuli and no choice, and subj_069 stores 0 for the stimuli of its
  error trials.
- Eye data are also in subj_079, which the descriptor does not list; in subj_095 the array of nH 1 has one dimension,
  not time by trials. The variable names carry a suffix that the descriptor leaves out.
- The answers to the questionnaire and the raw mouse traces are not in the dataset.

## Differences from the paper's method

- Own code for the learning rule and the mixed models, as the paper publishes none.
- Learning times are the number of the episode at which the rule is met, as the figures seem to show, where the text
  defines them as the episodes before it. Both counts are given.
- The learning rule, the coding of trial and episode number, and the assignment of trials to strategies are open in
  the paper; every reading was run.
- The RT model was fitted in seconds and also with RT, episode number and dS standardised, the scale of Table 2.
- Side shown first taken from the onset times, not from the event labels.
- RTs tested with and without the blocks that have many onsets at the end of the second stimulus.
- The model is a Python version of the linked MATLAB code that stops a trial once it is decided; it is compared with a
  run of every step. Its RTs are about 1.3 times those of Supplementary Figure 4, for a reason not found.
- The initial bias of nH 0 is not stated; 1 was assumed, and 0.5 and 0.7 give the same RTs.
- Scaling of the stimuli, reward term and number of runs are not stated for the figures; the readings are shown.
- Grid steps, bounds of the time shift, scaling, reward term and the treatment of blocks not learned are not stated;
  64 combinations were run, and 64 more with alpha tied to beta as in the linked code.
- The design of the parameter recovery is not stated; one was adopted and others are shown.
- Open details of the simulations were changed one at a time from the adopted reading, for run time.
- Which block was fitted is not stated; the first is adopted and the second shown.

## Questions for the paper's authors

1. Learning rule (Results 2.2, paragraph 4). Are the episodes with dS = 0.01 removed before the window of 10 is
   formed, is an episode with an error trial left out or counted as not optimal, and does the learning time count nH
   0 episodes? Is a block learned when no episode is left after the 10? The choices adopted here match Table 1 and Supplementary Figure 2.
2. Mixed models (Methods 5.5, Table 2). Is the last trial coded 1 or 0 when TE is reversed, and does the episode
   number run within a horizon, within a block or through the session? The group and horizon effects depend on the
   first, and the change over time on the second. Were RT, E and dS standardised? The values of Table 2 are matched so.
3. Strategies (Supplementary Figure 1). How is a trial assigned to the size, location or order strategy, and when is
   a strategy considered throughout the session? In which order were the stimuli shown to subj_069?
4. Fit of the model (2.4 and 2.5). How are the stimuli scaled (the code centres each pair and derives beta from
   alpha; the text varies beta alone), what are the bounds of the time shift and the grid steps, how many simulated
   trials does each grid point have, which reward term was used, and which block was fitted for each participant in
   Figure 10?
5. Parameter recovery (2.5, Supplementary Figure 5). Which parameters were held fixed while one varied, were tau and
   beta refitted together, and how many simulated blocks made one data set?
