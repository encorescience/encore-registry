# Chowdhury, Glaser and Miller (2020) from DRYAD:nk98sf7q7 and DANDI:000127

Tests 19 findings of [Chowdhury et al. (2020)](https://doi.org/10.7554/elife.48198) on area 2 of
somatosensory cortex in three monkeys, with the paper's data on
[Dryad](https://doi.org/10.5061/dryad.nk98sf7q7) (version 177788) and the one session of them on
[DANDI:000127](https://dandiarchive.org/dandiset/000127/0.220113.0359).

| Claim | Outcome | Main numbers |
|---|---|---|
| fig1-receptive-field-maps | reproduced | p = 0.011 (C), 4.5e-7 (H), towards posterior |
| fig4-whole-arm-fits-better | reproduced | 222 of 288, 0 for hand-only (paper 238, 0) |
| fig5-consistent-across-workspaces | reproduced (assumed) | own workspace better in 106 and 73 of 288; means 14% and 12% apart |
| fig6-tuning-curves | reproduced (seed sensitive) | 125 against 1 (paper 138, 2) |
| tuned-in-both-workspaces | reproduced | 255 (paper 260) |
| fig7a-pd-shifts | reproduced (assumed) | both signs; hand-only medians 5 to 13 degrees against 17 to 36 |
| fig7-pd-shift | reproduced | 0.738 and 0.570 (paper 0.75, 0.57) |
| fig7b-session-comparisons | partially reproduced | 6 of 8 sessions (paper 7) |
| app1-fig1-hand-only-beats-egocentric | reproduced | 119 to 25, 174 to 5, cVAF 0.574 to 0.508 |
| app1-fig2-whole-arm-beats-biomechanical | reproduced | better than both on all measures |
| app1-opensim-control | reproduced | 0.739, 0.710, 0.664 (paper 0.75, 0.67, 0.67) |
| app1-fig3-kinematic-force-similar-fit | reproduced (assumed) | 59 to 59 on pR2, 53 to 18 on tuning curves |
| app1-fig3-kinematic-force-pd-shift | reproduced | 4 of 8 sessions (paper 4) |
| fig8-hand-speed-similar | not reproduced (assumed) | passive 47% to 103% faster |
| fig8-arm-kinematics-separable | reproduced | 0.891 (paper 0.89) |
| fig8-neurons-separable | reproduced (assumed) | 115 of 173 above chance |
| fig9-whole-arm-fits-better | reproduced | no difference for 82%, against 23% |
| fig10-inconsistent-across-conditions | reproduced (assumed) | negative pR2 for 53% and 60%, against 10% and 7% |
| fig11-separability-vs-consistency | reproduced | below zero in the active condition in all four sessions |

"Assumed" marks an outcome that rests on a limit the paper does not give, such as how close is
"similar".

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

The two outcomes that differ from the paper have a likely cause in each case. Figure 7B gives the
paper's seven of eight sessions when the analysis window runs to the start of the next trial, as in
the published code, and not to the end of the trial, as in the Methods. The hand speeds of Figure 8B
depend on how movement onset is found.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/chowdhury-2020-02.yaml`](../../attempts/chowdhury-2020-02.yaml).

- `reproduce_chowdhury_2020.ipynb`: the analysis. It takes about 45 minutes on four cores, most of it
  cross-validated model fits under five seeds.
- `area2.py`: loading both datasets, the models, the cross-validation and the tests.

The Dryad zip needs a token to download. The notebook reads it from the folder where
`tools/stage_files.py` puts it.
