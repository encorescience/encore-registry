# Li et al. (2020) from OpenNeuro ds005935

Tests the findings of [Li et al. (2020)](https://doi.org/10.1038/s41598-020-67327-5), "Brain correlates of motor complexity during
observed and executed actions", on [OpenNeuro ds005935](https://openneuro.org/datasets/ds005935/versions/1.0.0), snapshot 1.0.0, which
holds the raw fNIRS recordings of the paper's 21 participants.

| Claim | Outcome | Readings of the method | Sets of 18 participants that differ |
|---|---|---|---|
| `fig4a-exec-right-ifg-pmv` | Reproduced, not settled by the paper | 5 of 12 differ | 865 of 1330 |
| `fig4b-exec-bilateral-m1` | Partially reproduced | 5 of 12 differ | 909 of 1330 |
| `fig4c-exec-right-ipl` | Reproduced | all agree | 641 of 1330 |
| `fig4d-exec-right-mog` | Not reproduced | all agree | 26 of 1330 |
| `fig4-exec-left-not-significant` | Reproduced, not settled by the paper | 5 of 12 differ | 188 of 1330 |
| `exec-left-ipl-right-sts-uncorrected` | Partially reproduced | 3 of 12 differ | 637 of 1330 |
| `fig5a-obs-control-right-ifg-pmv` | Reproduced, not settled by the paper | 6 of 12 differ | 711 of 1330 |
| `fig5b-obs-control-right-m1` | Not reproduced | all agree | 49 of 1330 |
| `fig5c-obs-control-right-ipl` | Not reproduced | 1 of 12 differ | 225 of 1330 |
| `fig5-obs-control-left-not-significant` | Reproduced | all agree | 9 of 1330 |
| `obs-simple-control-none` | Reproduced | all agree | 23 of 1330 |
| `fig6a-obs-complexity-right-ifg-pmv` | Not reproduced | all agree | 4 of 1330 |
| `fig6b-obs-complexity-bilateral-m1` | Not reproduced, not settled by the paper | 6 of 12 differ | 125 of 1330 |
| `fig6c-obs-complexity-right-ipl-marginal` | Not reproduced | all agree | 12 of 1330 |
| `fig5d-6d-obs-mog-no-difference` | Reproduced | all agree | 1 of 1330 |
| `fig7-group-hbo-peak-times` | Reproduced | all agree | 50 of 1330 |
| `hbo-peaks-earlier-in-execution` | Reproduced | 6 of 18 differ | none of 1330 |
| `hbr-peak-time-no-difference` | Reproduced | all agree | none of 1330 |
| `hbr-lags-hbo-in-execution` | Not reproduced, not settled by the paper | 9 of 18 differ | 18 of 1330 |
| `fig8-11-image-peak-windows` | Blocked, data missing |  |  |
| `right-handed-only-unchanged` | Blocked, metadata insufficient |  |  |
| `figs2-obs-simple-against-baseline` | Partially reproduced | 2 of 10 differ | 988 of 1330 |
| `figs3-obs-complex-against-baseline` | Reproduced, not settled by the paper | 7 of 10 differ | 956 of 1330 |
| `figs4-exec-simple-against-baseline-none` | Reproduced | all agree | none of 1330 |
| `figs5-exec-complex-against-baseline` | Partially reproduced | 3 of 10 differ | 939 of 1330 |
| `figs6-control-against-baseline-none` | Not reproduced | 1 of 10 differ | 147 of 1330 |

The paper leaves several choices open. The third column says whether the readings of the method it allows give the outcome in the table, and the fourth how
many of the 1330 sets of 18 participants do not. Where all readings agree and few sets differ, the outcome depends little on these choices. The main
choice is whether the 197 trials the recordings mark -1 were used. The attempt leaves them out, because the GLM function the paper names skips them. The paper mentions no trial exclusion, and using them would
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
