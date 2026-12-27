The round-2 revision of `wang-2020-01` is finished, and no outcome changed. The verifier agreed with all 61: 43 reproduced, 9 partially reproduced, 5 not reproduced and 4 blocked. I proposed no changes either. The entry re-ran cleanly in 38 minutes and passes its check, and the numbers behind the existing outcomes came out the same.

**Outcomes that depend on a choice**
- **Figure 3, figure supplement 2B (reproduced):** in the files, the first two trials after every switch are always the reversing stimulus. If the simulation does the same, model 4 also reverses later than the mice (7.65 against 6.43 trials), which would be partially reproduced. The claims file draws stimuli at random, so the outcome stands.
- **Figure 4H (partially reproduced):** the paper starts the models at 20% correct, but these mice are at 32%. Starting at 30%, or at each mouse's own rate, would give reproduced. The paper's 20% decides the outcome.
- **Parameter recovery (partially reproduced):** the other reading of the starting decision criterion (DC) gives 6 of 8 parameters, which would be reproduced. The outcome is now marked as resting on an assumption.

I added a question to the paper's authors for each of these three.

**Corrected**
- The README and summary sentences on Figures 4H and 5L, on which readings were run, and on run time.
- The right choice bias (`fig3s7`) now says that choices with no history effect meet the criterion in 100 of 100 draws, so meeting it is no evidence of a history effect.
- The README now lists every Figure 6 comparison that could vanish with other neurons, and the notes for Figure 5K give the values for the 96-neuron set.
- Findings 3, 7, 8, 17 and 18 were updated. In finding 3 I also fixed an error of my own: the nearest neuron counts are 111 and 77, and 107 and 76.

**Added**
- The check without the seven possible duplicate units now covers every tested neuronal claim, with p-values. No outcome changes.
- The round is recorded under `verifications`. No finding is rated critical, so there were none to review.

**Not done**
- The cause of 150 and 96 neurons against the paper's 113 and 72 is still unknown.
- The other starting DCs were not used to repeat the comparison of models in the recorded mice, only the tests of their parameters.
- I added no reader question, as the verifier found no misreading that changes a test.
- I left the existing changes under `tools/` alone, and committed nothing.
