# Jacobsen, Nair, Obenhaus, Donato, Slettmoen, Moser & Moser (2022) from DANDI:000230 and EBRAINS:PH62-JRD

Tests the findings of [Jacobsen et al. (2022)](https://doi.org/10.1016/j.crmeth.2022.100221) that
can be tested on [DANDI:000230](https://dandiarchive.org/dandiset/000230/0.220506.1516) (version
0.220506.1516, the one the paper cites) and [EBRAINS:PH62-JRD](https://doi.org/10.25493/PH62-JRD)
(v1). The two deposits hold the same nine NWB files: tetrode recordings from two mice, each
session an open-field part followed by laser stimulation, with seven curated cells, the cells of
Figures 5C, S3 and S4. The histology (Figures 2 to 4, S1, S2) and the two-photon imaging (Figures 6
and 7) are in neither.

| Claim | Outcome |
|---|---|
| Grid, head direction and border cells are among the recorded MEC cells | Reproduced (assumed) |
| A laser-responsive cell with a 2 to 4 ms latency is a grid cell | Reproduced |
| Rates, latencies and fidelities of the three example cells of Figure 5C | Reproduced (assumed) |
| One input cell stays stable over six sessions (Figure S3B) | Reproduced (assumed) |
| Three spatially tuned cells did not respond to the laser (Figure S4) | Partially reproduced |
| Responsive cells with spatial firing at 19 days | Reproduced |
| Input cells detected from about 2 weeks | Reproduced (assumed) |
| Histology and imaging (22 claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/jacobsen-2022-02.yaml`](../../attempts/jacobsen-2022-02.yaml).

Checks made in the notebook: the DANDI and EBRAINS files have the same SHA-256 and the same
arrays; subjects, days and sessions agree with Table S2 and the figures; unit ids decode to the
tetrode of their electrode; units of position, head direction and speed; pulse durations and
rates; spikes and laser pulses on one clock (responses to the pulses, not to shifted times); the
spatial tuning of the grid, head direction and border cells against shuffled spike trains, with
the number of shuffles that had no score; the stored speed against the speed from the positions.

- `reproduce_jacobsen_2022.ipynb`: the analysis. It takes 6 to 8 minutes (5.9 to 7.7 min in the runs
  so far), most of it for the shuffles of the cell classification (310 to 409 s); the notebook
  prints both times.
- `optotag.py`: loading the files from both deposits, latency and fidelity, open-field rate, rate
  maps, grid, border and head direction scores and their shuffles. Its docstring says where each
  parameter comes from.
