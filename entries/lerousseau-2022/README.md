# Pesnot Lerousseau, Parise, Ernst & van Wassenhove (2022) from OpenNeuro ds003922

Tests the findings of [Pesnot Lerousseau et al.
(2022)](https://doi.org/10.1038/s41467-022-29687-6) on [OpenNeuro
ds003922](https://doi.org/10.18112/openneuro.ds003922.v1.0.1), snapshot 1.0.1, which holds the MEG
and the judgments of 13 people who judged the causality or the temporal order of the same
audiovisual sequences.

| Claim | Outcome |
|---|---|
| Average causality and temporal order judgments are only weakly, though significantly, correlated across participants and sequences (beta = 0.267). (`judgments-weakly-correlated`) | Reproduced |
| The time-averaged MCD_CORR output predicts causality judgments. The probability of answering "same cause" rises with MCD_CORR (beta = 1.80, R2 = 0.92). (`fig2b-mcdcorr-predicts-causality`) | Partially reproduced |
| The time-averaged MCD_LAG output predicts temporal order judgments. The probability of answering "visual first" rises with MCD_LAG (beta = 1.02, R2 = 0.81). (`fig2c-mcdlag-predicts-order`) | Reproduced |
| MCD_CORR predicts causality judgments better than MCD_LAG predicts temporal order judgments (difference in R2 across participants 0.108). (`corr-better-predictor-than-lag`) | Partially reproduced |
| Fitted to each participant's judgments in both tasks, the model's visual time constant is longer than the auditory one in all 13 participants (means 126 and 69 ms), and the audiovisual one is the longest (mean 746 ms). (`table1-time-constants`) | Partially reproduced |
| Although the stimuli are the same, reaction times are shorter in causality judgment blocks than in temporal order judgment blocks. (`suppfig2-rt-faster-causality`) | Reproduced |
| After peak-to-peak artifact rejection an average of 98.9% of epochs are kept. (`epochs-kept`) | Reproduced |
| Unisensory-free evoked responses to the same sequences are larger in amplitude in causality than in temporal order judgment blocks, in a bilateral cluster peaking around 700 ms (260 to 1250 ms over left sensors, 540 to 1025 ms over right sensors). (`fig3a-task-cluster`) | Partially reproduced |
| The first task cluster persists when unisensory activity is not removed (200 to 1250 ms over left sensors, 375 to 1200 ms over right sensors). (`suppfig5-cluster-without-removal`) | Partially reproduced |
| The first task cluster is not explained by the responding finger. In a task by finger analysis neither finger identity nor its interaction with task gives a significant cluster. (`suppfig6-no-finger-effect`) | Not reproduced |
| In causality judgment blocks, activity in the first cluster increases with the MCD_CORR value of the sequence (beta = 9.66 fT). (`fig3b-cluster-tracks-mcdcorr-causality`) | Partially reproduced |
| In temporal order judgment blocks, activity in the first cluster is not related to MCD_CORR (beta = 2.37 fT, p = 0.53). (`fig3b-no-mcdcorr-effect-order`) | Reproduced |
| The relation between activity in the first cluster and MCD_CORR differs between the tasks, being stronger in causality judgments. (`fig3b-mcdcorr-by-task-interaction`) | Not reproduced |
| Activity in the first cluster is not related to MCD_LAG. (`cluster-no-mcdlag-effect`) | Partially reproduced |
| Single-trial activity in the first cluster predicts the participant's response in the causality task, and this relation differs between tasks (significant interaction of activity and task). (`fig3c-activity-predicts-causal-report`) | Reproduced |
| Single-trial activity in the first cluster does not predict the participant's response in the temporal order task (p = 0.90). (`fig3c-activity-not-predict-order-report`) | Reproduced |
| The first task effect is source localized to the right posterior superior temporal sulcus, the right supramarginal gyrus and the bilateral superior parietal gyrus. (`fig3d-cluster-sources`) | Blocked (not runnable) |
| A second, later bilateral cluster over central to frontal sensors also shows larger amplitude in causality than in temporal order judgment blocks, from about 1450 ms to the end of the epoch. (`suppfig4-late-cluster`) | Not reproduced |
| Activity in the second cluster is not related to participants' responses (all p > 0.9). (`suppfig4-late-cluster-no-behavior-link`) | Not reproduced |
| Activity in the second cluster is related to the reaction time difference between the tasks. (`suppfig4-late-cluster-reaction-time`) | Not reproduced |
| The second cluster is source localized to the left motor and premotor cortices and the bilateral superior parietal gyrus. (`suppfig4-late-cluster-sources`) | Blocked (not runnable) |
| In auditory localizer blocks a temporal response function on the model's auditory input (MCD_A) predicts MEG activity in a bilateral central cluster (rho = 0.15). (`fig4b-audio-localizer-mcda`) | Partially reproduced |
| In visual localizer blocks a temporal response function on the model's visual input (MCD_V) predicts MEG activity in a bilateral posterior cluster (rho = 0.11). (`fig4b-visual-localizer-mcdv`) | Partially reproduced |
| In causality judgment blocks the MCD_A unit predicts MEG activity in a bilateral central cluster (rho = 0.14 in the text). (`fig4b-causality-mcda`) | Partially reproduced |
| In causality judgment blocks the MCD_V unit predicts MEG activity in a bilateral posterior cluster (rho = 0.18). (`fig4b-causality-mcdv`) | Partially reproduced |
| In causality judgment blocks the MCD_CORR unit predicts MEG activity in a bilateral central cluster (rho = 0.18). (`fig4b-causality-mcdcorr`) | Not reproduced |
| In causality judgment blocks the MCD_LAG unit has no significant predictive power on MEG activity (rho = 0.01, p = 0.1). (`fig4b-causality-no-mcdlag`) | Not reproduced |
| In temporal order judgment blocks the MCD_A unit predicts MEG activity in a bilateral central cluster (rho = 0.13). (`fig4b-order-mcda`) | Partially reproduced |
| In temporal order judgment blocks the MCD_V unit predicts MEG activity in a bilateral posterior cluster (rho = 0.16). (`fig4b-order-mcdv`) | Partially reproduced |
| In temporal order judgment blocks the MCD_LAG unit predicts MEG activity in a left frontal cluster (rho = 0.12). (`fig4b-order-mcdlag`) | Not reproduced |
| In temporal order judgment blocks, although correlation is not the task, the MCD_CORR unit predicts MEG activity in a bilateral central cluster (rho = 0.17). (`fig4b-order-mcdcorr`) | Not reproduced |
| Model fits are source localized to bilateral posterior superior temporal gyrus for MCD_A, bilateral occipital cortex for MCD_V, and bilateral superior temporal gyrus, posterior superior temporal sulcus and supramarginal gyrus for MCD_CORR. (`fig4c-unit-sources`) | Blocked (not runnable) |
| No consistent cortical source is found for the MCD_LAG fit. (`fig4c-mcdlag-no-source`) | Blocked (methods underspecified) |
| The temporal response function results are stable when the evoked response is split into an early (0 to 500 ms) and a late (500 to 1000 ms) half, which the paper takes to rule out decisional processes. (`suppfig7-stable-across-halves`) | Not reproduced |
| The temporal response function results are unchanged when only the four sequences that are ambiguous in the temporal order task are used. (`suppfig8-stable-ambiguous-stimuli`) | Not reproduced |
| The first task effect would be detected with far fewer data. Any combination of participants and repetitions above about 10,500 trials in total is sufficient, against the 19,500 recorded. (`suppfig9-sensitivity`) | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning
and the differences from the paper's method.

Checks made on the data. The photodiode links the trigger codes of all blocks with flashes to the
sequences of the paper's Supplementary Table 1. The codes of the auditory blocks are read by their
last digit, which the responses to the sounds support. The stimulus codes of MEG and behavior agree in all linked trials. One
recording is deposited twice and is used once. The channel named EOG063 holds the heartbeat and is
used as such, while the eye channel EOG062 is less certain. The removal of blinks is doubtful in four participants, and variants leave them out.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/lerousseau-2022-01.yaml`](../../attempts/lerousseau-2022-01.yaml).

- `reproduce_lerousseau_2022.ipynb`: the analysis. The last two runs took 43 and 54 minutes,
  17 and 21 of them streaming and cleaning 77 GB of MEG. Its own process used up to 9.9 GB of
  memory, and each of the two loading processes up to 4.4 GB.
- `meg_io.py`: streaming and preprocessing of the recordings, without writing files.
- `meg_stats.py`: evoked responses, cluster permutation tests and temporal response functions.
- `mcd.py`: the Multisensory Correlation Detector, its fit to judgments, and mixed models.
