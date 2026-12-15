# Karlsson & Frank (2009) from CRCNS hc-6

Tests the findings of [Karlsson and Frank (2009)](https://doi.org/10.1038/nn.2344) on the CRCNS
data set [hc-6](https://doi.org/10.6080/K0NK3BZJ), which holds the tetrode recordings, positions
and LFP of nine rats on two W-tracks. The paper's three animals are Con, Bon and Fra, the animals
whose days follow the paper's schedule (Rest 1, E1, Rest 2, E1, Rest 3, E2, Rest 4) and whose
recorded days match Supplementary Fig. 2. Fra's last recorded day is not in the data set.

| Claim | Outcome |
|---|---|
| behavior-alternation | Partially reproduced |
| figs3-distinct-representations | Reproduced |
| e1-local-replay-first-run | Partially reproduced |
| e1-local-replay-second-run | Reproduced |
| choice-point-replay | Reproduced |
| rest-awake-e1-replay | Reproduced (seed sensitive) |
| rest-awake-e1-replay-per-animal | Reproduced, only when decoding on the arms laid end to end |
| rest-awake-equals-e1-run | Reproduced |
| fig3a-quiescent-less-replay | Not reproduced |
| quiescent-60s-less-replay | Not reproduced |
| fig3b-quiescent-higher-swr-rates | Not reproduced |
| fig3c-fewer-cells-quiescent | Reproduced with all SWRs, not with candidate events |
| fig3d-pairwise-awake-gt-quiescent | Partially reproduced (direction holds, values differ) |
| supp-table1-rest2-rest3 | Not reproduced |
| decay-control | Partially reproduced |
| e2-remote-replay-of-e1 | Reproduced |
| e2-local-replay-of-e2 | Reproduced, only when decoding on the arms laid end to end |
| e2-immobility-cutoffs | Partially reproduced |
| fig4m-pairwise-e1-in-e2 | Not reproduced |
| ca3-gt-ca1-pairwise | Reproduced |
| ca3-ca1-awake-gt-quiescent | Reproduced |
| joint-replay-counts | Not reproduced (8 joint events against 24) |
| joint-replay-pvalues-uncorrelated | Reproduced |
| e1-pvalue-vs-e2-cells | Reproduced |
| e1-replay-direction-in-e1 | Reproduced |
| e1-replay-direction-in-e2 | Not reproduced |
| joint-replay-direction-uncorrelated | Reproduced |
| rest4-replay-both-environments | Reproduced under one reading of 36 |
| rest4-e1-decline | Not reproduced |
| rest4-pairwise-no-decline | Not reproduced |
| rest4-quiescent-lower | Not reproduced |
| rest1-minimal-replay | Partially reproduced |
| fig5-first-cell-higher-local-rate-e2 | Not reproduced |
| fig5-first-cell-rest4-awake-not-quiescent | Not reproduced |
| supp12-e2-replay-first-cell-rest4 | Not reproduced |
| supp11-five-spike-local-rate | Not reproduced |
| first-spike-asymmetry-control | Reproduced |
| physically-possible-trajectories | Not reproduced |
| no-remote-replay-outside-swr | Reproduced |
| supp15-replay-low-theta | Partially reproduced |
| rest4-independence | Reproduced |
| isolation-distance-control | Blocked: data missing |
| instability-control | Partially reproduced |
| different-tetrode-control | Partially reproduced |

Most outcomes rest on assumptions about methods the paper leaves open (which tetrodes are in the
cell layer, the interneuron cut-off, how the shuffle test treats ties, and the readings listed in
the claims file); the record says which. The candidate events are 24% to 63% of the paper's (about 25% in
Rest 4, 37% for E2 events in E2), for a reason not found, and on events with shuffled cell identities 15% to 18% pass the
paper's shuffle test, against the 5% the paper takes as chance.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The data set's files are one tar.gz per animal, which cannot be read at random, so the notebook
streams each animal's file twice (about 20 minutes in all, in parallel across animals) and reduces
it in memory. The record, with the reasons and the differences from the paper's method, is
[`attempts/karlsson-2009-01.yaml`](../../attempts/karlsson-2009-01.yaml).

- `reproduce_karlsson_2009.ipynb`: the analysis, about 27 minutes.
- `replay.py`: streaming the tar files, linear positions, SWR detection, rate maps, the Bayesian
  decoder and its shuffle test, and the pairwise measure. Other notebooks on hc-6 can import it.

Checks made on the data (shown in the notebook): the track geometry and positions are in cm and fit
the paper's 76 cm track; the task's exposure counts give the paper's 3 and 6 days of E2 before E1;
run sessions last 15 minutes; spikes, positions and LFP share a clock (decoding error during
running of 7 to 20 cm, against 50 to 89 cm with spikes shifted by 10 s), and the population firing
rate rises within 10 ms of the SWR start and peaks 25 to 45 ms after it; the days analysed are
those of Supplementary Fig. 2, with the task's epoch types printed for every day; rest epochs whose
ripple-band LFP is dominated by artefacts are listed and excluded.
