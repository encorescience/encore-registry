I finished steps 1 to 6 of the Author section for `goueytes-2025`. The entry is locked, runs cleanly from a fresh environment and passes the checks, and the verifier's package is in `executed/goueytes-2025/handover/`. I looked at every plot in the executed copies. Nothing is committed.

## 1. Outcomes

Of 50 claims, 29 are reproduced, 9 partially reproduced, 10 not reproduced and 2 blocked. "Seed" marks an outcome that is not the same under all five seeds, and "assumed" one that rests on a stated assumption.

| Claim | Outcome | Main numbers |
|---|---|---|
| behaviour-descriptives | reproduced | 78.77%, 78.82%, 1.44 s, 2.89 s |
| behaviour-long-decision-times | reproduced | 17.03% |
| behaviour-accuracy-decision-time | reproduced | -0.085; the code's model gives -0.204 |
| behaviour-accuracy-confidence | reproduced | 2.315; 1.843 in all 21 patients |
| behaviour-auroc | reproduced | 0.604 |
| behaviour-patients-controls | partial | no difference; three-way confidence not public |
| com-proportion | reproduced | 9.64% |
| figs4-com-accuracy | reproduced | -0.307 |
| com-confidence | reproduced | -4.871 |
| fig1c-model-fit | partial, seed | 4 of 5 correlations |
| model-postdecisional-better | not reproduced, seed, assumed | 7 of 15 (7 to 13 over seeds) |
| model-readout-time | not reproduced, seed | 0.131 s (0.131 to 0.307) |
| model-parameters | not reproduced, seed | 0 of 4 within one SE (0 to 4) |
| model-readout-auroc | partial, seed, assumed | R = 0.69 and 0.52 |
| figs2-model-controls | partial, seed | 4 of 5 correlations |
| fig5-simulated-confidence-traces | reproduced | peaks at -177 and 264 ms |
| fig6b-com-timing-model | partial, seed | 5 of 9 bins |
| figs1d-com-timing-not-correlated | reproduced | R = 0.20, p = 0.51 |
| responsive-channels | reproduced | 1138, 412, 103 |
| channels-higher-for-correct | partial | 8 for correct, 3 for errors |
| ea-candidate-channels | not reproduced, assumed | 41 channels, p = 0.12 or 0.001 by null |
| fig2-ea-channels-all-regions | reproduced | all seven regions |
| figs14-no-positive-correlation-at-decision | reproduced | 0 of 41 |
| confidence-channels-before-decision | reproduced | 9 |
| fig3-confidence-channels-after-decision | reproduced | 11 |
| confidence-channels-after-decision-frontal | reproduced | 81.82% |
| confidence-channels-overlap-windows | reproduced | 5 |
| confidence-channels-outside-ea | reproduced | 10 and 5 |
| confidence-stronger-than-decision-time | reproduced | 0.294 against 0.189 |
| fig4-roi-evidence-accumulation | partial | pSMA and insula, not IFC |
| table1-roi-no-evidence-accumulation | reproduced | smallest corrected p 0.131 |
| fig4d-peak-latency-after-stimulus | reproduced | 531 and 531 ms |
| fig4d-peak-before-or-after-decision | reproduced | -141 and 344 ms |
| table1-roi-ea-postdecisional | partial | pSMA and insula, not IFC |
| fig5-roi-confidence | reproduced | all four regions |
| table1-roi-no-confidence | not reproduced | visual cortex has the effect, in one participant |
| fig5-confidence-early-profile | reproduced | -250 ms |
| fig5-confidence-late-profile | reproduced | 133 ms after the decision |
| roi-both-markers-psma-insula | reproduced | these two only |
| roi-effects-with-decision-time-interaction | reproduced | p at most 0.00075 |
| roi-effects-with-mouse-velocity | not reproduced | unchanged by velocity, but IFC missing and visual extra |
| figs7-sensory-evidence-covariate | not reproduced | fails on the IFC only |
| results-without-exclusions | not reproduced | fails on the IFC only |
| standardized-confidence-effects | reproduced | 0.178 and 0.189, 1 of 8 combinations |
| figs5-roi-accuracy | reproduced | OFC and insula, not pSMA |
| channels-outside-rois | not reproduced, assumed | counts match; p = 0.28 or 0.001 by null |
| fig6c-roi-com | partial, seed | pSMA, OFC, insula |
| com-ea-channels-no-effect | not reproduced | insula, 4 points |
| no-signature-of-motion-direction | blocked | no method given |
| no-common-code-ea-com | blocked | no method given |

Two choices drive many of the failures:
- **Channels moved to the insula by hand:** the Methods keep them in the insula, and the paper's code puts them back in the IFC. With the code's filing, `figs7-sensory-evidence-covariate`, `results-without-exclusions` and `fig4-roi-evidence-accumulation` would be reproduced.
- **Trials in the race model:** the Methods exclude changes of mind, and the code's table keeps them. With them kept, the count of patients and the readout time are within tolerance in every seed.

## 2. Dataset, assumptions and questions

**Major problems in the data**
- In snapshot 1.0.1, the one the paper cites, sub-02 has no changes of mind. This was fixed in 1.0.2.
- The trial table columns have no data dictionary. `coh` and `stim_int` hold the spread of directions, so a larger value is a harder trial.
- 430 trials that the code lists as artifacts are still in the tables, unmarked.
- The velocity files of sub-10, sub-12, sub-13 and sub-16 have more rows than trials and no trial number.

**Minor problems in the data**
- Some changes of mind start before the movement they change.
- sub-05 has no electrode, channel or event files.
- Electrode coordinates are in millimetres but labelled as metres.
- `participants.tsv` is empty besides the ids, and some other metadata is wrong.
- The hand-made channel lists are only in the paper's code.

**Assumptions**
- The shuffled decision time also ends the window in which the slope is fitted (two claims).
- Confidence is split at each patient's median (two claims). The code's own table matches this split exactly.

**Questions for the paper's authors**
- Which shuffle gave p = 0.001 for the evidence-accumulation channels?
- Which trials and which split of confidence entered the race model?
- How were the standardized coefficients computed?
- What methods were used for the two blocked analyses?

I asked a reader nothing, as I found no misreading in the claims file.

## 3. Points about the protocol

1. It says to pin the version the paper cites (1.0.1), but the task gave 1.0.3. I used 1.0.3 and show the difference.
2. The criterion of `ea-candidate-channels` says "reproduced under one reading" and also that (a) is better supported when the two disagree. I let (a) decide and marked the outcome as assumed.
3. It does not say what to do when one part of a claim of absence cannot be tested. I recorded `behaviour-patients-controls` as partial, with the reason.
4. It gives one seed per claim, but several claims share one set of model fits. I used the seed of `fig1c-model-fit` for all of them.
5. It does not say whether a variant named in the claims file that would flip an outcome counts as an assumption. I did not mark these, and the notes say what would change.
6. For a claim that a control leaves the results unchanged, the criterion tests against the paper's regions, so a difference in the main analysis fails it again. I followed the criterion and say so in the notes.
7. It does not say how to seed five repeats of an expensive fit within the time limits. I ran all five, which takes most of the behaviour notebook's time.

## 4. Runtime and failures

- **Runtime:** the clean run took 690 s for `behaviour_and_race_model.ipynb` and 390 s for `high_gamma.ipynb`. No cell failed.
- **Not checked:** the race model is a Python port that I did not compare with the authors' MATLAB. I compared the gamma mixed model with lme4 during development only, not in the notebooks.
- **Temporary files:** while developing I cached derived arrays in the temporary directory. The notebooks themselves stream everything.
