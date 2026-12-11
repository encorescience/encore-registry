# Zhu, Hasanbegović, Liu, Gao & Li (2023) from dandiset 000572

Tests the findings of [Zhu et al. (2023)](https://doi.org/10.1038/s41593-023-01453-x) that can be
tested on [DANDI:000572](https://dandiarchive.org/dandiset/000572/0.230826.0140), which holds
cerebellar recordings from 36 L7-cre x Ai32 mice during a delayed response task (264 files) and
from one Sim1_KJ18-cre x Ai32 mouse during ALM photostimulation (25 files). It holds no unit
positions in the Allen CCF, no anatomy, no video, no ALM recordings and no behaviour-only
optogenetic mapping sessions, so most of the paper's findings on regions, connectivity and the
optogenetic map cannot be tested.

| Claim | Outcome |
|---|---|
| 1,366 units from 36 mice, 271 sessions, 542 penetrations | Reproduced (assumed: a penetration is a probe shank) |
| Expert performance, 78.55% ± 6.83% | Reproduced |
| 42, 134 and 402 selective neurons in sample, delay and response | Partially reproduced |
| 248 'lick right' and 289 'lick left' preferring neurons | Not reproduced |
| Sample selectivity fades, delay selectivity ramps up | Partially reproduced |
| Preparatory activity collapses at the response | Partially reproduced |
| Most delay-selective neurons ramp, most ramp up | Reproduced |
| 244 identified Purkinje cells | Partially reproduced |
| Few Purkinje cells are CS-selective | Not reproduced |
| Six CS response types | Not reproduced |
| CS types do not differ between correct and error trials | Reproduced (seed-sensitive) |
| Perturbing conjunction regions abolishes cerebellar delay selectivity | Partially reproduced (assumed region by recording site) |
| Anatomy, MouseLight, region analyses, video, optogenetic map, ALM recordings (30 claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/zhu-2023-02.yaml`](../../attempts/zhu-2023-02.yaml). Checks made on the data: counts
by group, subject, file and cell; the epoch lengths from the trial table; the spike and trial
clocks (selectivity rises at the go cue and not with shifted labels); the location of every unit;
spike rates; the photostimulation epochs read from the laser trace.

- `reproduce_zhu_2023.ipynb`: the analysis. It takes about 22 minutes, 13 of them streaming the
  files.
- `zhu2023.py`: loading the files (spikes per trial, trial table, laser power at the epoch
  onsets) and the selectivity measures. Other notebooks on this dandiset can import it.
