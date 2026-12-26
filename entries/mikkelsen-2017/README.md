# Mikkelsen et al. (2017) from OpenNeuro ds004348

Tests the findings of [Mikkelsen et al. (2017)](https://doi.org/10.1186/s12938-017-0400-5), "Automatic sleep staging using
ear-EEG", on [OpenNeuro ds004348](https://openneuro.org/datasets/ds004348/versions/1.0.5), snapshot 1.0.5: one night of ear-EEG
and partial polysomnography from nine subjects, with manual sleep scoring.

| Claim | Outcome |
|---|---|
| recording-amount | reproduced |
| sleep-quality-reports | reproduced |
| rejected-electrodes | not reproduced |
| fig7-known-bad-electrodes | blocked, data missing |
| fig3a-stage-spectra | reproduced |
| fig3b-sleep-events | blocked, methods underspecified |
| fig4-leave-one-out | reproduced |
| fig4-total | reproduced |
| fig4-individual | reproduced |
| abstract-kappa-range | reproduced |
| fig4-kappa-ordering | reproduced |
| table2-leave-one-out | reproduced |
| table2-total | reproduced |
| table2-individual | reproduced |
| table2-one-eared-subject | reproduced |
| fig5-subject-7 | reproduced |
| fig6-nrem1-hardest | reproduced |
| fig6-nrem2-nrem3-well-identified | reproduced |
| fig6-sleep-wake | not reproduced |
| neighbour-effect | partially reproduced |
| cohort-of-30 | reproduced |
| fig8-feature-elimination | blocked, too large |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the
paper's method.

The staging rests on assumptions where the paper leaves its method open, above all which electrodes were left out, the
definitions of the features taken from a reference that is not open access, and how the 20 subsets of the pooled scheme are cut.
The notebook shows the results under the other readings. Checks made on the data: the count of epochs and stages against Table
2, the channels' units and ranges, the sampling rate, the length of each file against its scoring, and the scoring's clock
against the delta power of the scalp EEG. The attempt record is
[`attempts/mikkelsen-2017-01.yaml`](../../attempts/mikkelsen-2017-01.yaml).

- `reproduce_mikkelsen_2017.ipynb`: the analysis. It takes about 50 minutes on four processors, of which two minutes go to streaming and features.
- `eareeg.py`: loading (including the two nights stored inside their `.set` file), the electrode rejection, the 99 features, the
  classifier and the cross validations. Other notebooks on this dataset can import it.
