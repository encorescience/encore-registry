`claims/cecchini-2023.yaml` is written, and the checker reports 0 problems. I did not commit anything.

**Text read**
- I read the full main text, the Methods and the 5-page supplement. The stored file's header calls it the preprint, but it is the published version (Front. Behav. Neurosci. 18:1399394, 2024), under a new title. I did not read any bioRxiv version.
- I read the figures, Tables 1 and 2 and the equations from the PDFs where the text garbles them.
- The linked GitHub repository (commit `067034d`) holds only the model and three stimulus lists. It has no behavioural analysis, mixed-model or fitting code. I did not open the EBRAINS copy of the code or the dataset's data.

**Claims**

| | Count |
|---|---|
| Claims | 37 |
| With a quote | 34 (the other 3 have an `inferred` note) |
| With statistics | 13 (22 tests) |
| With a criterion | 35 (the other 2 rest on expected values) |
| With expected values | 11 |
| Data: dataset / with_inputs / elsewhere | 28 / 3 / 6 |

The `elsewhere` claims are pure model simulations, and the `with_inputs` claims are model fits to participants.

**Left open, with the readings named in the file**
- **Learning rule:** whether the hardest episodes are dropped before or after the 10-episode window is formed, and whether episodes with an error trial count as not optimal or are left out.
- **Session learning time:** nH 1 and 2 episodes only (favoured by the figures), or all episodes.
- **Visual discrimination:** the last 80 episodes, or the last 80 without error trials.
- **Figures 2C and 2D:** the test is not named. The printed F and p fit a linear effect of the stimulus difference (1 and 108, 1 and 138 degrees of freedom). The readings are regression with or without a random intercept per participant. Which horizons count (2C) and mean or median RT (2D) are also open.
- **Mixed models:** the coding of the reversed trial number, the episode numbering, logit or linear, the handling of error trials, and how the learners' slopes were tested. No significance level is stated, so 0.05 is used.
- **Supplementary Figure 1:** how a trial is assigned to a strategy is not described. I name two readings, but they are only what the text loosely allows, and the claim may end as `methods_underspecified`.
- **Supplementary Figure 3:** how to split participants who alternated nH 1 and nH 2.
- **Non-learners:** what counts as "repeatedly" choosing the larger stimulus (75% or 90%).
- **Model:** stimulus scaling, the reward term, the range of k, the block fitted per participant, and how missing learning is scored.

**Inconsistencies in the paper, recorded in the file**
- In Table 2, three estimates in the optimal-choice model have the opposite sign to their t statistics.
- Fitted k is 2.6 and 0.2 in the text but 2.8 and 0.4 in Table 1 (participants 1 and 3).
- Participant 2's learning time is 15 in the text and 14 in Table 1.
- The text says an nH 2 block was fitted for participant 2, but the Figure 9 legend says nH 1.

**Missing for some claims**
- The analysis and fitting code, the questionnaire answers (not mentioned in the archive description) and the random seed of the Figure 8 simulation.
- Confirmation that the dataset numbers its participants as Supplementary Figure 2 does. The file gives the block orders to check this.
