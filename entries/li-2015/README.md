# Li, Chen, Guo, Gerfen & Svoboda (2015) from DANDI 000010, CRCNS alm-1 and CRCNS alm-2

Tests the findings of [Li et al. (2015)](https://doi.org/10.1038/nature14178) on the three deposits of
their data: [DANDI:000010](https://dandiarchive.org/dandiset/000010/0.220126.1905), which holds both
experiments, [CRCNS:alm-1](https://crcns.org/data-sets/motor-cortex/alm-1), the silicon probe recordings
from 19 mice (Figures 2 and 3), and [CRCNS:alm-2](https://crcns.org/data-sets/motor-cortex/alm-2), the
two-photon imaging of 4 mice (Figure 4). They are two copies of the same recordings, and each recording
counts once.

| Claim | Outcome |
|---|---|
| Performance 78.4%, about 13% early responses | Reproduced |
| 1,408 units; 124 fast-spiking, 1,245 pyramidal, 39 intermediate by spike width | Partially reproduced |
| 73% (912 of 1,245) of pyramidal neurons are selective | Reproduced |
| 219 preparatory only, 389 and 304 with peri-movement activity | Reproduced |
| Selectivity emerges in the sample, grows in the delay, peaks after the cue | Reproduced |
| Single neurons are dynamic, population selectivity is stable | Reproduced |
| On error trials activity predicts the lick direction | Reproduced |
| Equal numbers of contra- and ipsi-preferring neurons | Reproduced |
| No contralateral bias in the overall spike count | Reproduced |
| Large differences are mostly contra, suppression mostly ipsi | Reproduced |
| Fast-spiking neurons fire more and are less selective | Reproduced, on an assumption |
| Collision test: 45 PT and 27 IT neurons passed, 22 and 106 failed | Partially reproduced |
| Antidromic latencies and jitter of PT and IT neurons | Partially reproduced, on an assumption |
| IT neurons have less jitter after a second pulse | Reproduced, on an assumption |
| PT and IT neurons have preparatory and movement activity | Reproduced |
| PT neurons are mostly contra-preferring, IT neurons not | Reproduced |
| Contra-selectivity emerges in PT neurons only | Not reproduced, on an assumption |
| Reaction time 61.1 ms | Blocked: methods underspecified |
| 58% (2,740) of 4,706 imaged cells are task-related | Reproduced |
| 57% (1,575) of them are selective | Reproduced |
| 61% (971) of these prefer contra | Reproduced |
| Both types in all 59 fields of view | Reproduced |
| Nearest neighbours share a preference no more than by chance | Not reproduced, on an assumption |
| Distance to the nearest cell of the same type is at chance | Not reproduced, on an assumption |
| Selective labelled PT (182 of 534) and IT (174 of 542) cells | Reproduced |
| PT cells are mostly contra-preferring (67%) | Reproduced |
| IT cells are not (48%) | Reproduced |
| PT cells are more often contra-preferring than IT cells | Reproduced |
| Photoinhibition behaviour (Figure 1, two claims) | Blocked: data missing |
| Photoactivation behaviour (Figure 5, Extended Data Figures 3 and 6, six claims) | Blocked: data missing |
| Photoactivation with recordings (Extended Data Figure 7) and anatomy (Extended Data Figure 3) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

The authors' MATLAB scripts, which are files of alm-1 and alm-2, settle several details the paper leaves
open; the other readings are shown beside them. The attempt record, with the reasons and the
differences from the paper's method, is
[`attempts/li-2015-03.yaml`](../../attempts/li-2015-03.yaml).

- `reproduce_li_2015.ipynb`: the analysis. It takes twelve to sixteen minutes, most of it streaming the files.
- `earlier_findings.ipynb`: four findings of the earlier attempt `li-2015-02` that this one did not
  report, checked on alm-1 and DANDI:000010. It takes about six minutes.
- `earlier.py`: loading for that notebook.
- `alm.py`: loading each deposit into one form, the comparison of the deposits, and the measures of the
  paper. Other notebooks on these datasets can import it.
