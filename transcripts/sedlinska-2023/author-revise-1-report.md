I've worked through every point in the round-1 report and re-run the whole entry. One problem: `model.ipynb` took 61 minutes, so `tools/entry.py` marked it FAIL against its 60-minute limit even though every cell ran without error. The other two notebooks passed.

**Outcome changes**
- **sample-exclusions** is now `partially_reproduced`, as the verifier said. The 57 analysed participants are reproduced. The three excluded participants have no deposited files, so the rule that excluded them can't be tested.
- **All other outcomes are unchanged.** Every model outcome stays marked as resting on assumptions.

**What I added or corrected**
- **Participant-by-block deviations (problem 1):** a new notebook, `model_blockdev.ipynb`, fits the model with them under three readings. All fits converged.
  - model-pi still gets 1 of 4.
  - go-bias falls to 1 of 4, learning rate to 2 of 3, and temperature to 2 of 4 (1 of 4 with the go-cost).
  - I kept the model without these deviations as the main reading. The deposited pi changes from block 1 to 3 almost identically within each group (SD 0.004 to 0.009), which only that model can produce. The notes now say these three outcomes depend on that choice.
- **Crossed readings (problem 2):** logit with the go-cost gives go-bias 2 of 4, so it stays partial. Learning rate gets 3 of 3. The ±0.5 Stimulation coding is now also refitted (problem 7); this changes no outcome.
- **pi-theta-mixed-model (problem 3):** it now runs as the criterion says: this attempt's own pi and theta, both theta readings and both codings, and the correct degrees-of-freedom method (Satterthwaite). That method reproduces the paper's printed df exactly. All eight readings hold: Stimulation × Block p 0.0013 to 0.0046, and no theta term has p < 0.05. The estimates are about a quarter of the paper's (0.0118 against 0.053), and the notes say so. A new finding records that the paper's mixed model used "conflict" theta (incongruent minus congruent) without saying so.
- **EEG timing (problem 5):** settled. The response marker follows the cue marker by the task file's reaction time plus a constant 992.8 ms (SD at most 3.5 ms per recording), so the markers are locked to the trial.
- **Sampling frame and participant 27 (problem 6):** the source of the 60-participant frame (the task-file README) is now printed. Participant 27 keeps 93 of 160 epochs in block 1, which fits the README's exclusion for artifacts.
- **Other outputs the verifier asked for:** the manuscript's model section is printed in full (it gives no priors or hierarchy), and the README text is quoted.
- **Questions for a reader (problems 4 and 8):** `questions/sedlinska-2023.yaml` asks about the accuracy effect sizes, which come out exactly only when repeated measures are stacked, and about the Supplementary Table 2 note. The claims file is unchanged.
- **Record:** round 1 is under `verifications`. Findings keep their order, with the new one at the end. No finding is rated critical. `entry.py check` reports 0 errors.

**Not done**
- **Clean re-run:** I did not re-run after the 61-minute run, because a full run takes about 95 minutes and wouldn't have finished before 15:31. The fits are deterministic (two runs of the block-deviation notebook gave identical numbers), so the conclusions match what a re-run will print. But the executed copies lack the new conclusion text, and there is no clean-run stamp. A future revision should split `model.ipynb`, for example by moving the four extra-seed fits into their own notebook, to get under 60 minutes.
- **Trigger sheet:** I couldn't open `EEG_triggers.xlsx` (openpyxl isn't in the environment), so the response marker was identified from its timing, not from that sheet.
