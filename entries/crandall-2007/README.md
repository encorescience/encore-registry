# Crandall, Aoki & Nick (2007) from CRCNS am-2

Tests the findings of [Crandall et al. (2007)](https://doi.org/10.1152/jn.00907.2006) that can be tested on
[CRCNS:am-2](https://doi.org/10.6080/K0NP22C8), which holds song and HVC population recordings of five
juvenile and four adult zebra finches.

| Claim | Outcome |
|---|---|
| HVC bursts in motifs are longer in juveniles (Figure 2C) | Partially reproduced |
| Burst rate is higher in adults (Figure 2D) | Partially reproduced |
| Both hold with other burst thresholds | Not reproduced |
| Every adult's canonical motif is longer than every juvenile's | Partially reproduced |
| Burst duration follows entropy variance in a second juvenile | Not reproduced |
| Activity outlasts vocalization in juveniles (Figure 1) | Blocked: data missing |
| Activity near vocalizations is greater in juveniles | Blocked: data missing |
| Comparisons at 6 and 7 days after implant (two claims) | Blocked: data missing |
| Blue-70 across age (Figures 3 and 4, five claims) | Blocked: data missing |
| Burst duration follows song similarity | Blocked: data missing |
| Single units (Table 1, Figures 5 and 6, eight claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Every tested outcome rests on assumptions, the main one being the choice of each bird's canonical motif, which the
paper does not identify. As a check of the method, Black-161 at 6 days after implant gives 22.4 ms and 22.3 Hz,
where the paper prints 23.1 ms and 22.2 Hz.

The two group comparisons are not at the paper's ages. Blue-15 and Blue-70 have no song before 95 and 93 days in the files,
and the paper's juveniles were 62 to 72 days old. Without these two birds both differences have p = 0.033. The notebook
also shows the group tests at 62 to 72 days, where two to four juvenile electrodes remain, and over the full grid of
readings. The second-juvenile test covers Blue-46, Blue-57 and Blue-81 only.

Checks made on the data: files, ages and days per bird against the data description and the paper; recordings
deposited twice (none); the timing of neural activity against song onset (consistent with one clock in every bird);
dead or overloaded channels; damaged files; the longest silence.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/crandall-2007-01.yaml`](../../attempts/crandall-2007-01.yaml).

- `reproduce_crandall_2007.ipynb`: the analysis. It streams about 50 GB and takes about 26 minutes.
- `hvc.py`: reading the zips in place (including those with wrapped offsets), the envelopes, motif matching, burst
  measures, entropy variance and song similarity, with the source of each parameter.
