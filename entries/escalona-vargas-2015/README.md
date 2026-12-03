# Escalona-Vargas et al. (2015) from PhysioNet mmgdb

Tests the findings of [Escalona-Vargas et al. (2015)](https://doi.org/10.1371/journal.pone.0140894) on
[PhysioNet mmgdb 1.0.0](https://physionet.org/content/mmgdb/1.0.0/), which holds the processed uterine
magnetomyogram (32 Hz, filtered, movement removed) of the paper's 25 term subjects, and the positions of the
SARA sensors.

| Claim | Outcome |
|---|---|
| 25 subjects processed, 15 delivering within 3 days | Reproduced |
| Subject 202: delays 1 to 16 s, distances 11 to 26 cm, crossed pairs farther apart | Reproduced (rests on assumptions, 20 of 384 combinations) |
| Subject average speeds 1.3 to 9.5 cm/s | Reproduced (envelope detection only) |
| Median speeds per quadrant pair | Partially reproduced (all six match under one other bootstrap seed) |
| No difference in speed within an orientation | Reproduced |
| Q1-Q4 and Q3-Q4 differ from both crossed pairs | Reproduced (mostly left-right reading b, no bootstrap filter) |
| Most active segments in Q3-Q4 | Reproduced (rests on the array's assumed orientation) |
| Most segments with delay in Q3-Q4 | Reproduced (mostly with the envelope detection) |
| Q3-Q4 has more segments with delay than every pair but Q1-Q4 | Reproduced (one combination; rests on the assumed orientation) |
| Propagation between vertical and horizontal pairs | Reproduced |
| Two high-speed segments near 40 cm/s | Not reproduced (matches under the four other bootstrap seeds) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The paper gives its contraction detection, center-of-gravity cross-correlation and bootstrap only by
citation; they are taken from the cited papers (Furdea et al. 2009 and 2011, Govindan et al. 2008). Many
details are still open, so the notebook runs every combination of the readings the claims file names, and
most outcomes hold under some combinations only. Two assumptions are also run the other way: the array's
vertical orientation, on which the findings about the lower pair Q3-Q4 depend, and the exclusion of
artefact channels. The attempt record, with the reasons and the differences
from the paper's method, is [`attempts/escalona-vargas-2015-01.yaml`](../../attempts/escalona-vargas-2015-01.yaml).

Checks made on the data: subjects, gestational ages, record lengths and days to delivery against the paper's
Table 1; sampling rate and filters against the power spectrum; the decoding against `wfdb.rdrecord`;
recordings deposited twice; sensor positions and channel names; channel artefacts; the per-sensor SNR on
which the cited contraction detection depends.

- `reproduce_escalona_vargas_2015.ipynb`: the analysis, about 35 minutes, most of it the bootstrap.
- `mmg.py`: loading, contraction detection, quadrants, CoG, delay, bootstrap and the claim measures. Other
  notebooks on this dataset can import it.
