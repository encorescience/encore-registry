# Zhu, Hasanbegović, Liu, Gao & Li (2023) from dandiset 000572

Tests the findings of [Zhu et al. (2023)](https://doi.org/10.1038/s41593-023-01453-x) that can be
tested on [DANDI:000572](https://dandiarchive.org/dandiset/000572/0.230826.0140), which holds
cerebellar recordings from 36 L7-cre x Ai32 mice during a delayed response task (264 files) and
from one Sim1_KJ18-cre x Ai32 mouse during ALM photostimulation (25 files). It holds no unit
positions in the Allen CCF, no anatomy, no video, no ALM recordings and no behaviour-only
optogenetic mapping sessions. The claims on regions are tested by assigning each unit to the lobule
its craniotomy targeted, an assumption, with the two sites the coordinates do not settle read four ways; those on connectivity and the optogenetic map cannot be tested.

| Claim | Outcome |
|---|---|
| 1,366 units from 36 mice, 271 sessions, 542 penetrations | Reproduced (assumed: a penetration is a probe shank) |
| Expert performance, 78.55% ± 6.83% | Reproduced |
| 42, 134 and 402 selective neurons in sample, delay and response | Partially reproduced |
| 248 'lick right' and 289 'lick left' preferring neurons | Not reproduced |
| Sample selectivity fades, delay selectivity ramps up, hotspots in conjunction regions | Reproduced (reading T b; assumed regions by site; seed-sensitive) |
| Preparatory activity collapses at the response | Reproduced (assumed lobules by site) |
| Most delay-selective neurons ramp, most ramp up | Reproduced |
| More delay-selective neurons in conjunction regions | Not reproduced (assumed regions by site) |
| Stronger selectivity in conjunction regions | Not reproduced (assumed regions by site) |
| 244 identified Purkinje cells, 103, 74 and 67 by region | Partially reproduced (the total holds; the split by region is fitted, not tested; assumed regions by site) |
| SS selectivity in conjunction-region Purkinje cells reverses in error trials | Partially reproduced (assumed regions by site; seed-sensitive) |
| CS of the same cells not selective | Not reproduced (assumed regions by site) |
| Few Purkinje cells are CS-selective | Not reproduced |
| Six CS response types | Not reproduced |
| CS types do not differ between correct and error trials | Reproduced (seed-sensitive) |
| CS types not localized to conjunction regions | Reproduced (assumed regions by site) |
| Perturbing conjunction regions abolishes cerebellar delay selectivity | Not reproduced (assumed regions by site and laser power class) |
| Response to ALM photostimulation differs by region | Partially reproduced (one mouse of two; assumed regions by site) |
| Anatomy, MouseLight, medial against lateral, dentate regions, video, optogenetic map, ALM recordings (24 claims) | Blocked |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/zhu-2023-02.yaml`](../../attempts/zhu-2023-02.yaml). Checks made on the data: counts
by group, subject, file and cell; the epoch lengths from the trial table; the spike and trial
clocks (selectivity rises at the go cue and not with shifted labels); the location of every unit
and the recording sites; spike rates; the photostimulation epochs read from the laser trace, checked
against the trace's own timestamps, and the files where the trace holds no value.

- `reproduce_zhu_2023.ipynb`: the analysis. It takes about 18 minutes, 10 of them streaming the
  files.
- `zhu2023.py`: loading the files (spikes per trial, trial table, laser power at the epoch
  onsets) and the selectivity measures. Other notebooks on this dandiset can import it.
