# Scholl, Tan, Corey & Priebe (2013) on CRCNS lgn-1

Tests the findings of [Scholl et al. (2013)](https://doi.org/10.1523/jneurosci.0404-13.2013) that
can be tested on [CRCNS lgn-1](https://doi.org/10.6080/K05Q4T1N), which holds the drifting-grating
responses of 72 mouse LGN neurons, 20 of them recorded while muscimol silenced the cortex. The mouse
V1 recordings, the cat recordings and the sparse-noise maps of the paper are not in the data set.

| Claim | Outcome |
|---|---|
| Mouse LGN OSI: mean 0.19, SD 0.14, median 0.15 | Reproduced |
| 42% of LGN cells tuned (30 cells) | Reproduced (assumed) |
| Overrepresentation of horizontal preferences | Reproduced (assumed) |
| Tuning width 39 degrees (SD 22) | Reproduced (one reading of 24, not the leading one) |
| Direction selectivity of tuned cells (mean DSI 0.46, 83% significant) | Not reproduced |
| OSI with muscimol on the cortex (19 cells, no difference) | Partially reproduced |
| OSI not related to peak rate (LGN part) | Partially reproduced (assumed) |
| More selective cells have wider OSI confidence intervals (LGN part) | Partially reproduced |
| Sine against square gratings (two claims) | Blocked: no waveform label; second recordings missing |
| Example cells of Figures 2 and 3 (two claims) | Blocked: metadata insufficient |
| Receptive-field orientation from sparse noise | Blocked: data missing |
| Mouse V1, cat LGN and cat V1 (13 claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The claims file's visual response criterion (a one-way ANOVA of trial rates) rejects 19 of the 72
neurons, which the paper says it analysed, and none of nine other readings of the criterion keeps all
72 (they keep 38 to 60). The attempt analyses all 72 and shows every result with the criterion applied
as well; a section near the end shows every tested claim under one leading reading and three
selections, and no selection makes every claim hold. Checks made: the zip against the published MD5
sum, the zip's README, every stimulus field and count against the descriptor and the paper, duplicates
(no two files share a spike train, every trial with at least 3 spikes compared across all pairs of
files), and the stimulus onset (responses start 50 to 100 ms after the 250 ms pre-stimulus blank). The attempt
record, with the reasons and the differences from the paper's method, is
[`attempts/scholl-2013-01.yaml`](../../attempts/scholl-2013-01.yaml).

- `reproduce_scholl_2013.ipynb`: the analysis. It takes about two minutes.
- `lgn.py`: loading the zip in place, the F0 and F1 responses, OSI, DSI, the Gaussian fit and the
  bootstrapped PCA slope. Other notebooks on this data set can import it.
