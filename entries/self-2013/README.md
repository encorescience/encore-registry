# Self, van Kerkoerle, Supèr & Roelfsema (2013) from EBRAINS 6C7V-HKW

Tests the findings of [Self et al. (2013)](https://doi.org/10.1016/j.cub.2013.09.013) that can be
tested on [EBRAINS 6C7V-HKW](https://doi.org/10.25493/6C7V-HKW), version v1, which holds the
trial-averaged MUA and CSD of every contact of the paper's laminar V1 penetrations in two monkeys,
in the figure-center and figure-edge blocks.

| Claim | Outcome |
|---|---|
| The dataset holds the paper's penetrations and sites | Reproduced |
| Visual latency is earliest in layer 4c, the superficial layers 10 to 15 ms later | Reproduced |
| The first catch-trial current is a layer 4c sink with a layer 5 source | Reproduced (rests on an assumption about the CSD sign) |
| Sustained activity differs between compartments, transient in layer 4 | Partially reproduced |
| Center FGM is 0.072 (E) and 0.058 (S) of the peak, significant in both | Reproduced |
| Figure responses are 46% (E) and 28% (S) stronger than ground | Reproduced |
| Center FGM is stronger in the deep and superficial layers than in layer 4 | Reproduced |
| Center FGM in deep and superficial layers does not differ | Reproduced |
| Center FGM comes with extra sinks in layer 5 and layer 1/2 from about 100 ms | Partially reproduced (rests on an assumption about the CSD sign) |
| Edge FGM is significant in both monkeys | Reproduced |
| Early edge FGM exceeds center FGM, most in the superficial layers | Reproduced |
| Edge FGM comes with an early sink in upper layer 4/lower layer 3 at 58 ms | Partially reproduced |
| FGM latencies (Figure 6C, three claims) | Blocked: methods underspecified (a recovery test shows the fits cannot measure them at the noise of the deposited traces) |
| Behaviour, example-penetration ANOVA, per-site t tests, orientation and eye controls, RF size and tuning (seven claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The dataset holds averages only, so every test on single trials is blocked, and the CSD cluster
statistics use sign flips of whole penetrations in place of the paper's trial resampling. The
deposited MUA is already normalized by the authors; their values reproduce the paper's mixed-model
statistics closely, and the stated normalization applied again gives the same outcomes. The
attempt record, with the reasons and the differences from the paper's method, is
[`attempts/self-2013-01.yaml`](../../attempts/self-2013-01.yaml).

Checks of the data against its description made in the notebook: the shapes and columns of the
look-up table, the sampling times, the counts of monkeys, penetrations, blocks, conditions and
depths, the excluded sites, the units and normalization of MUA, the sign of the CSD, that MUA and
CSD responses and the figure-ground contrast follow the stimulus onset, that no recording is
deposited twice, and what the descriptor's CSD formula says (its text is garbled).

- `reproduce_self_2013.ipynb`: the analysis. It took 17 to 26 minutes in two runs (1025 s and
  1572 s), most of it the latency fits and their recovery test.
- `laminar.py`: loading the file from the EBRAINS data proxy, the compartments and normalization,
  a REML mixed model with Satterthwaite degrees of freedom and Bonferroni post hoc tests, the
  latency function, the CSD latency under two timing rules, and the CSD cluster statistic. Other notebooks on this dataset can import it.
