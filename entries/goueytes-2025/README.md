# Goueytes et al. (2025) from OpenNeuro ds006253

Tests the findings of [Goueytes et al. (2025)](https://doi.org/10.1038/s41467-025-61744-8) on
[OPENNEURO:ds006253](https://openneuro.org/datasets/ds006253/versions/1.0.3), snapshot 1.0.3: the trial tables and the
high-gamma activity of 21 patients who judged the direction of moving dots, rated their confidence and sometimes changed their mind.

| Claim | Outcome | Main numbers |
|---|---|---|
| behaviour-descriptives | Reproduced | 78.77%, 78.82%, 1.44 s, 2.89 s |
| behaviour-long-decision-times | Reproduced | 17.03% |
| behaviour-accuracy-decision-time | Reproduced | -0.085 (Methods), -0.204 (code) |
| behaviour-accuracy-confidence | Reproduced | 2.315 in 17 patients, 1.843 in 21 |
| behaviour-auroc | Reproduced | 0.604 |
| behaviour-patients-controls | Partially reproduced | no difference; three-way confidence not testable |
| fig1c-model-fit | Partially reproduced | 4 of 5 correlations; depends on the seed |
| model-postdecisional-better | Not reproduced | 7 of 15 (7 to 13 over seeds) |
| model-readout-time | Not reproduced | 0.131 s (0.131 to 0.307 over seeds) |
| model-parameters | Not reproduced | 0 of 4 within one SE (0 to 4 over seeds) |
| model-readout-auroc | Partially reproduced | R = 0.69 and 0.52 |
| figs2-model-controls | Partially reproduced | 4 of 5 correlations; depends on the seed |
| responsive-channels | Reproduced | 1138, 412, 103 |
| channels-higher-for-correct | Partially reproduced | 8 for correct, 3 for errors |
| ea-candidate-channels | Not reproduced | 41 channels; p = 0.12 or 0.001 by what is shuffled |
| fig2-ea-channels-all-regions | Reproduced | all seven regions |
| figs14-no-positive-correlation-at-decision | Reproduced | 0 of 41 |
| confidence-channels-before-decision | Reproduced | 9 |
| fig3-confidence-channels-after-decision | Reproduced | 11 |
| confidence-channels-after-decision-frontal | Reproduced | 81.82% |
| confidence-channels-overlap-windows | Reproduced | 5 |
| confidence-channels-outside-ea | Reproduced | 10 and 5 |
| confidence-stronger-than-decision-time | Reproduced | 0.294 against 0.189 |
| fig4-roi-evidence-accumulation | Partially reproduced | pSMA and insula; IFC with the code's filing only |
| table1-roi-no-evidence-accumulation | Reproduced | smallest corrected p 0.131 |
| fig4d-peak-latency-after-stimulus | Reproduced | 531 and 531 ms |
| fig4d-peak-before-or-after-decision | Reproduced | -141 and 344 ms |
| table1-roi-ea-postdecisional | Partially reproduced | pSMA and insula, not IFC |
| fig5-roi-confidence | Reproduced | all four regions |
| table1-roi-no-confidence | Not reproduced | visual cortex, 22 points, one participant |
| fig5-confidence-early-profile | Reproduced | -250 ms |
| fig5-confidence-late-profile | Reproduced | 133 ms |
| roi-both-markers-psma-insula | Reproduced | pSMA and insula only |
| roi-effects-with-decision-time-interaction | Reproduced | p at most 0.00075 in the two regions |
| roi-effects-with-mouse-velocity | Not reproduced | unchanged by velocity, but not the regions of Table S2 |
| figs7-sensory-evidence-covariate | Not reproduced | fails on the IFC only; holds with the code's filing |
| results-without-exclusions | Not reproduced | fails on the IFC only; holds with the code's filing |
| standardized-confidence-effects | Reproduced | 0.178 and 0.189 |
| fig5-simulated-confidence-traces | Reproduced | peaks at -177 and 264 ms |
| figs5-roi-accuracy | Reproduced | OFC 31 and insula 8 points, pSMA none |
| channels-outside-rois | Not reproduced | 724, 66, 30, 3; p = 0.28 or 0.001 by what is shuffled |
| com-proportion | Reproduced | 9.64% |
| figs4-com-accuracy | Reproduced | -0.307 |
| com-confidence | Reproduced | -4.871 |
| fig6b-com-timing-model | Partially reproduced | 5 of 9 bins; depends on the seed |
| figs1d-com-timing-not-correlated | Reproduced | R = 0.20, p = 0.51 |
| fig6c-roi-com | Partially reproduced | pSMA, OFC and insula; depends on the seed |
| com-ea-channels-no-effect | Not reproduced | insula, 4 points |
| no-signature-of-motion-direction | Blocked | no method given |
| no-common-code-ea-com | Blocked | no method given |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Several outcomes turn on one choice, and the notebooks show the result of each. They are whether channels moved to the insula by
hand stay there, what the null for evidence-accumulation channels keeps, and the random draws of the race model.

Checks made on the data: the notebooks compare the trial counts, decision times and changes of mind with the table in the
paper's code; click times with the response times in the tables; the sampling rate of every high-gamma file; the number and length of its
trials with the trial table, as stored and shifted by one; high-gamma activity before and after the stimulus and around the movement; the onset of mouse
movement against the decision time; the rows of the velocity files against the trials; and electrode coordinates in two places. The problems found are in the
attempt record.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/goueytes-2025-01.yaml`](../../attempts/goueytes-2025-01.yaml).

- `behaviour_and_race_model.ipynb`: behaviour, changes of mind and the race model. About 12 minutes, most of it fitting the model.
- `high_gamma.ipynb`: channels, regions and changes of mind in high-gamma activity. About seven minutes.
- `metardk.py`: loading from the archive, the trial and channel rules, the single-channel tests and the gamma mixed model. Other
  notebooks on this dataset can import it.
- `racemodel.py`: the race model, ported from the paper's MATLAB code.
- `regions.py`: channel selection, permutation tests and region models.
- `figures.py`: the plots used more than once.
