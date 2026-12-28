**Verifier report, round 1: Sedlinska et al. (2023), OSF:73huk**

I count 16 claims in `sedlinska-2023.yaml`. The notebooks treat 15 as tested and 1 as blocked (`blinding`). In my verdicts below, 10 are reproduced, 3 partially reproduced, 1 not reproduced and 1 blocked; `eeg-theta-null` is reproduced but only weakly.

### A. Outcomes

| claim | outcome | reason |
|---|---|---|
| sample-exclusions | partially_reproduced | 57 task files, 30 active and 27 sham, and all 57 pass the 10% rule (behaviour_eeg cell 6). The three excluded participants (13, 17, 59) have no deposited files, so "3 excluded by the response criterion" can't be tested (data_missing). The EEG sample of 55 matches the README, which excludes 27 and 60; the claims file says this part is reported, not tested. |
| blinding | blocked (data_missing) | I checked the archive through the API: 296 files, all at version 1, one storage provider, no child components, no wiki. No table, README or task file holds the end-of-session guesses (cell 8 prints the task-file columns). Nothing can be tested. |
| success-ratings-block | reproduced | n = 56, and participant 8 has no ratings, which matches the paper's df of (1,54). Block F = 40.285 (p < .001), Stimulation p = .788, interaction p = .078. With pooled SD, d = -0.933 for block 2 and 0.596 for block 3, both exact (cell 11). |
| control-ratings-block | reproduced | Block F = 17.867, Stimulation p = .934, interaction p = .286. d for block 2 against 1 is -0.643 (exact). Block 3 is above block 2 (d = 0.865) (cell 12). |
| ppi-stimulation-block2 | reproduced | Stimulation F = 4.117, p = .047. Block × Stimulation F = 3.802, p_GG = .031. d in block 2 = 0.672 [0.091, 1.250] (cell 14). |
| ppi-index-effects | reproduced | With Greenhouse-Geisser: Block p = .0175, Block × Index p = .0236, Index p = .115, Index × Stimulation p = .099, three-way p = .363 (cells 14–15). |
| ppi-pre-post | reproduced | Block F = 7.22, p = .0095. Stimulation p = .468, interaction p = .789. PPI is lower in block 3 (cell 17). |
| accuracy-congruence-stimulation | reproduced | Stimulation p = .479, Congruence × Stimulation p = .025, Block × Congruence × Stimulation p_GG = .029. With the criterion's per-participant mean, the block 2 congruent d is 0.752 [0.189, 1.402], inside the paper's CI (cell 19). |
| accuracy-no-transfer | reproduced | Block 3 CIs include zero: congruent 0.148 [-0.369, 0.662], incongruent -0.142 [-0.651, 0.409] (cell 21). |
| accuracy-valence-stimulation | reproduced | Congruence × Valence × Stimulation p = .032. Under reading (a), Go-to-Win d = 0.824 [0.248, 1.344] and both Avoid CIs include zero (cell 23). That d is outside the 0.421 ± 0.317 tolerance, which the criterion doesn't require. |
| accuracy-other-effects | reproduced | All five effects p < .05 (cell 25). Congruent cards are 0.121 more accurate. |
| eeg-theta-null | reproduced (weak) | None of the main effects or the three-way interaction reaches significance under any baseline reading, nor on the deposited values (cell 33). The notebook's own MFtheta correlates only 0.4–0.55 with the deposited values (cell 31), and gives a three-way F of about 0 and a negative d. The paper's F = 3.259 and d = 0.317 come out only from the deposited table. |
| model-pi | not_reproduced | Under every reading and seed, 1 of 4 HDIs matches the paper. Block 2 pi is reliably *positive* (MC = +1.67 [0.70, 2.75]) where the paper has -0.233 (model cell 8). Neither the block pair nor the stimulation pair holds. |
| model-go-bias | partially_reproduced | Best reading (logit) gets 3 of 4. The block 2 increase is never found; the main reading gets 2 of 4 (cell 10). |
| model-learning-rate | reproduced | The go-cost reading gets 3 of 3. The main reading gets 2 of 3: stim × block3 HDI [-0.476, 0.019] against the paper's [-0.474, -0.0066] (cell 12). |
| model-temperature | reproduced | Main reading gets 4 of 4. MCs are -0.505, -0.457, 0.226, 0.228, all within tolerance, with HDIs almost identical to the paper's (cell 14). |
| pi-theta-mixed-model | reproduced (deposited inputs only) | On the deposited pi and theta with ±1 coding: Stimulation × Block = 0.053, t = 32.86, p < .001, and no theta term p < .05. Every t matches the paper, except that the Stimulation and Block signs are flipped, which points to opposite coding (cell 16). On the notebook's own pi with the same coding, Block × theta has p = .018, so only one part would hold. |

### B. Problems

1. **[affects a conclusion]** `gonogo.rl_model` with `block_dev=False` (model cells 0 and 3). The criterion asks for parameters per participant *and block*, but no reading with participant-by-block deviations was run (the notebook cites time). Leaving them out narrows the group-level HDIs, which favours "excludes zero" in model-learning-rate, model-temperature and model-go-bias.
   - Two things support the choice: the deposited pi changes are nearly constant within each group, and the beta HDIs match the paper.
   - Against it: the fitted pi correlates only 0.164 with the deposited pi (cell 6). The fitted model is therefore not the authors' model for pi, and the model-pi verdict rests on an unvalidated model.
2. **[affects a conclusion]** Model cell 4. The readings are not crossed: go-cost was run only with probit, and logit only without the cost. For model-go-bias the best reading is logit at 3 of 4, so logit with the go-cost could change partial to reproduced.
3. **[affects a conclusion]** Model cell 16 (pi-theta-mixed-model).
   - Theta is the deposited "conflict theta" (incongruent minus congruent, per its README). That is neither of the criterion's readings (mean over congruency, or incongruent only), and the notebook's own MFtheta isn't used.
   - The verdict that matches the paper depends entirely on the authors' deposited pi and theta. With the notebook's own pi and the paper's (effect) coding, Block × theta has p = .018.
   - It uses Wald z instead of the Satterthwaite df the criterion names. This is minor at about 53 df.
4. **[does not affect a conclusion, claims-file misreading]** Accuracy effect sizes (cells 19, 21, 23). The paper's d values (0.563, -0.352, 0.113, -0.120, 0.421, -0.274, 0.167, 0.037, and the CI [-0.262, 0.492] against the paper's [-0.254, 0.498]) come out exactly only when card or block values are *stacked* as separate observations. The claims file says each participant's mean. So the paper's ds probably treat repeated measures as independent, and the claims-file expected values don't match the measure the criterion defines. The verdicts hold under the criterion's measure.
5. **[does not affect a conclusion]** Behaviour_eeg cell 30: EEG timing. Intervals between cues in the EEG differ from the task file's by a median of 239 ms and up to 480 ms per recording. Whether the markers are locked to cue onset, rather than the task `time` logging another event, is never settled. Together with the 0.4–0.55 correlation with the deposited theta, the notebook's own MFtheta can't be taken as the paper's measure. The absence verdict holds on the deposited values as well.
6. **[does not affect a conclusion]** Cell 6. The "IDs 1–61 without 20" sampling frame is asserted without a printed source. Participant 27's artifact exclusion isn't examined, though their EEG files exist and `theta()` could report their kept epochs.
7. **[does not affect a conclusion]** Model cell 3, `table(..., "pm")`. The ±0.5 coding is derived algebraically from the 0/1 draws rather than refitted, so the priors are not those of a true ±0.5 model. The algebra itself is correct.
8. **[does not affect a conclusion, claims-file note]** ppi-pre-post. The notebook's Index × Stimulation result is F = 1.931, p = .170, so in Supplementary Table 2 only the printed F (0.011) is the misprint, not the whole row.

### C. What I could not check

- **Helper functions on synthetic inputs** (`mixed_anova` with its GG/HF epsilons, `bca_paired`, `hdi`): my environment has no numpy or scipy. The many exact matches to the paper's F values are indirect evidence that `mixed_anova` is right.
- **Hierarchy, priors and reward coding:** the manuscript's section 2.6 is printed only up to "hierarchical Bayesian modeling using Hamil…" (model cell 1). Printing the rest of the section would show whether the manuscript specifies these.
- **EEG marker timing:** a per-recording lag distribution between the EEG markers and each task-file event (cue and response) would settle problem 5.
- **Missing outputs** that would let me finish the checks:
  - the go-cost × logit fit;
  - a participant-by-block fit, even with fewer chains;
  - the mixed model on the notebook's own MFtheta (both criterion readings) with its own pi;
  - the epochs kept for participant 27;
  - the text of the deposited LME/theta READMEs.
