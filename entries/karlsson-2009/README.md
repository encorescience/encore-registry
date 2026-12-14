# Karlsson & Frank (2009) from CRCNS hc-6

Tests the findings of [Karlsson and Frank (2009)](https://doi.org/10.1038/nn.2344) on the CRCNS
data set [hc-6](https://doi.org/10.6080/K0NK3BZJ), which holds the tetrode recordings, positions
and LFP of nine rats on two W-tracks. The paper's three animals are Con, Bon and Fra, the animals
whose days follow the paper's schedule (Rest 1, E1, Rest 2, E1, Rest 3, E2, Rest 4) and whose
recorded days match Supplementary Fig. 2. Fra's last recorded day is not in the data set.

| Claim group | Outcome |
|---|---|
| Place fields stable within E1 and different between E1 and E2 | Reproduced |
| Local replay of E1 in the E1 runs (first and second run) | Partially reproduced (first run) / reproduced (second) |
| Awake replay of E1 in the rest box, and no difference from the E1 runs | Reproduced |
| Awake replay above chance in every animal | Reproduced, only when decoding on the arms laid end to end |
| Quiescent replay less frequent than awake (5 s and 60 s), more spiking in quiescent SWRs | Not reproduced |
| Fewer cells active in quiescent SWRs | Reproduced with all SWRs, not with candidate events |
| Pairwise sequence structure stronger awake than quiescent | Partially reproduced (direction holds, values differ) |
| Remote replay of E1 in E2, and replay of E2 in E2 | Reproduced |
| Pairwise E1 structure in E2, stronger in CA3 than CA1 | Not reproduced / reproduced |
| Joint E1 and E2 replay: 24 joint events | Not reproduced (8) |
| Independence of joint replay (p-values, cell counts, direction) | Reproduced |
| Direction of replay in E1 and in E2 | Reproduced in E1, not in E2 |
| Final rest: replay of both tracks | Reproduced under one reading; decline and quiescent effects not reproduced |
| First rest: minimal replay | Partially reproduced |
| Local spatial input to the first cell of remote replay (Fig. 5, Suppl. Figs. 11, 12) | Not reproduced |
| Controls: physically possible trajectories | Not reproduced |
| Controls: no replay outside SWRs, timing asymmetry, instability, theta/delta | Reproduced or partially reproduced |
| Isolation distance control | Blocked: data missing |

Most outcomes rest on assumptions about methods the paper leaves open (which tetrodes are in the
cell layer, the interneuron cut-off, how the shuffle test treats ties, and the readings listed in
the claims file); the record says which. The candidate events are about half the paper's in every
condition, for a reason not found, and on events with shuffled cell identities 15% to 18% pass the
paper's shuffle test, against the 5% the paper takes as chance.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The data set's files are one tar.gz per animal, which cannot be read at random, so the notebook
streams each animal's file twice (about 15 minutes in all, in parallel across animals) and reduces
it in memory. The record, with the reasons and the differences from the paper's method, is
[`attempts/karlsson-2009-01.yaml`](../../attempts/karlsson-2009-01.yaml).

- `reproduce_karlsson_2009.ipynb`: the analysis, about 25 minutes.
- `replay.py`: streaming the tar files, linear positions, SWR detection, rate maps, the Bayesian
  decoder and its shuffle test, and the pairwise measure. Other notebooks on hc-6 can import it.

Checks made on the data (shown in the notebook): the track geometry and positions are in cm and fit
the paper's 76 cm track; the task's exposure counts give the paper's 3 and 6 days of E2 before E1;
run sessions last 15 minutes; spikes, positions and LFP share a clock (decoding error during
running of 7 to 20 cm, against 50 to 89 cm with spikes shifted by 10 s), and the population firing
rate rises within 10 ms of the SWR start and peaks 25 to 45 ms after it; the days analysed are
those of Supplementary Fig. 2, with the task's epoch types printed for every day; rest epochs whose
ripple-band LFP is dominated by artefacts are listed and excluded.
