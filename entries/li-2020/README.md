# Li et al. (2020) from OpenNeuro ds005935

Tests the findings of [Li et al. (2020)](https://doi.org/10.1038/s41598-020-67327-5), "Brain correlates of motor complexity during
observed and executed actions", on [OpenNeuro ds005935](https://openneuro.org/datasets/ds005935/versions/1.0.0), snapshot 1.0.0, which
holds the raw fNIRS recordings of the paper's 21 participants.

| Claim | Outcome |
|---|---|
| `fig4a-exec-right-ifg-pmv` | Reproduced (assumption), not settled by the paper |
| `fig4b-exec-bilateral-m1` | Partially reproduced (assumption) |
| `fig4c-exec-right-ipl` | Reproduced (assumption) |
| `fig4d-exec-right-mog` | Not reproduced (assumption) |
| `fig4-exec-left-not-significant` | Reproduced (assumption), not settled by the paper |
| `exec-left-ipl-right-sts-uncorrected` | Partially reproduced (assumption) |
| `fig5a-obs-control-right-ifg-pmv` | Reproduced (assumption), not settled by the paper |
| `fig5b-obs-control-right-m1` | Not reproduced (assumption) |
| `fig5c-obs-control-right-ipl` | Not reproduced (assumption) |
| `fig5-obs-control-left-not-significant` | Reproduced (assumption) |
| `obs-simple-control-none` | Reproduced (assumption) |
| `fig6a-obs-complexity-right-ifg-pmv` | Not reproduced (assumption) |
| `fig6b-obs-complexity-bilateral-m1` | Not reproduced (assumption), not settled by the paper |
| `fig6c-obs-complexity-right-ipl-marginal` | Not reproduced (assumption) |
| `fig5d-6d-obs-mog-no-difference` | Reproduced (assumption) |
| `fig7-group-hbo-peak-times` | Reproduced (assumption) |
| `hbo-peaks-earlier-in-execution` | Reproduced (assumption) |
| `hbr-peak-time-no-difference` | Reproduced |
| `hbr-lags-hbo-in-execution` | Not reproduced (assumption), not settled by the paper |
| `fig8-11-image-peak-windows` | Blocked, data missing |
| `right-handed-only-unchanged` | Blocked, metadata insufficient |
| `figs2-obs-simple-against-baseline` | Partially reproduced (assumption) |
| `figs3-obs-complex-against-baseline` | Reproduced (assumption), not settled by the paper |
| `figs4-exec-simple-against-baseline-none` | Reproduced |
| `figs5-exec-complex-against-baseline` | Partially reproduced (assumption) |
| `figs6-control-against-baseline-none` | Not reproduced (assumption) |

"(assumption)" marks an outcome that rests on a choice the paper leaves open. The main one is whether the 197 trials the recordings
mark -1 were used. The attempt leaves them out, because the GLM function the paper names skips them. The paper mentions no trial exclusion, and using them would
change the six outcomes marked "not settled by the paper"; the notebook shows both. The first version of the attempt used all trials, and the choice was changed after the first
verification round, with both results known. The other main one is that all 21 participants are used: the paper may have left out three it does not name, and for several claims most sets
of 18 give another outcome.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Checks made on the data: file checksums, sampling rate, trial counts and orders, channel layout and distances against the paper, signal
levels, event times against the trigger pulses in `aux1`, the SNIRF metadata, and repeated recordings.

- `reproduce_li_2020.ipynb`: the analysis. It takes about two minutes and streams all recordings into memory.
- `mirror.py`: loading, the ported HOMER functions, the region averages and the tests. The ports of the HOMER functions for optical density, motion correction and the GLM were compared with the
  originals, run in GNU Octave on three recordings, and agreed to rounding error (not part of the notebook). Other notebooks on this dataset can import it.

The attempt record is [`attempts/li-2020-01.yaml`](../../attempts/li-2020-01.yaml).
