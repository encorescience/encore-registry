# Romano et al. (2022) from EBRAINS 42NK-RYF

Tests the findings of [Romano et al. (2022)](https://doi.org/10.1016/j.cub.2021.12.020),
"Olivocerebellar control of movement symmetry", that can be tested on
[EBRAINS 42NK-RYF](https://doi.org/10.25493/42NK-RYF) v1. The dataset holds 233 Purkinje cells
with complex and simple spike times and one whisker angle trace per cell, averaged across
whiskers. It has no separate left and right traces, no electrode positions, and no cerebellar
nuclei, optogenetic or histological data.

| Claim | Outcome |
|---|---|
| SS rate after whisking onset does not differ between epochs with and without CSs (Figure 1I) | Reproduced, resting on an assumption |
| CS-related protractions are larger and faster in a subset of cells, not on average (Figure 3) | Reproduced, on the averaged trace |
| SS rate is lower in the middle of CS-related protractions (Figure S3D) | Reproduced, resting on an assumption |
| 82 of 127 cells have protractions in all three pre-CS ISSR groups (Figure 4) | Not reproduced |
| Left-right coherence and cross-correlation (Figures 1 and 2, seven claims) | Blocked: data missing |
| Per-side protraction claims (Figures 3K, 3L and 4, three claims) | Blocked: data missing |
| Optogenetics, cerebellar nuclei and tracing (Figures 5 to 7, eight claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The record, with the reasons and the differences from the paper's method, is
[`attempts/romano-2022-01.yaml`](../../attempts/romano-2022-01.yaml).

- `reproduce_romano_2022.ipynb`: the analysis. It takes about nine minutes, most of it streaming
  the 5.6 GB MATLAB file from the EBRAINS data proxy.
- `romano.py`: a range reader for the data proxy, loading of the cells, and the measures (30 Hz
  filtered protractions, whisking epochs, shuffled CS times, the instantaneous SS rate). Other
  notebooks on this dataset can import it.

Checks made on the data: the units of the spike and whisker times (seconds and milliseconds, from
the values), frame intervals, angle ranges and missing frames, recording durations against the
paper's 40 s rule, SS intervals against the 3 ms single-unit criterion, pairs of cells sharing
spike times (none), units split across consecutive time spans, spikes outside the whisker trace,
and the shared clock of spikes and whisker trace (SS rate against whisking, with the trace shifted
by 60 s as a null).
