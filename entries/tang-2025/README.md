# Tang, Kelley, Kureli et al. (2025) from dandiset 001537

Tests the findings of [Tang et al. (2025)](https://doi.org/10.1177/0271678x251353141) on capillary
stalls measured by OCT and Bessel-2PM. [DANDI:001537](https://dandiarchive.org/dandiset/001537/0.260921.1805)
holds the OCT and Bessel-2PM angiograms of the 12 healthy datasets, but no stall annotations,
capillary counts or capillary positions. Every finding of the paper is computed from the stall
annotations (stall-o-grams), so the claims are tested on the stall-o-grams the paper deposited in
its GitHub repository ([BUNPC/OCTBesselStalls](https://github.com/BUNPC/OCTBesselStalls/tree/17dfa0461761fbbb435702885c007367780399c4),
commit 17dfa04), and a link claim checks that they belong to the dandiset's sessions.

| Claim | Outcome |
|---|---|
| The repository's stall-o-grams belong to the dandiset's 12 sessions (link) | Reproduced, sessions only |
| Double exponential fits the 20-min incidence better than single, more so for Bessel-2PM | Reproduced |
| Single and double exponential coefficients (Tables S2, S3) | Reproduced |
| Down-sampled Bessel-2PM and long stalls match OCT (Figure 2c) | Reproduced |
| 1-hour OCT shifts to the slow population (Supp. Fig. S1) | Reproduced |
| Stall rates: a minority of frequent stallers; OCT detects fewer low-rate capillaries | Reproduced |
| Mean duration does not differ with stall rate | Reproduced, on an assumed test |
| 80% of stalls shorter than 10 s, with 662 and 809 stalls | Partially reproduced |
| Duration distributions of the two methods comparable | Not reproduced |
| 10-min repeatability (consecutive periods only) | Partially reproduced |
| 1-week and between-method repeatability | Blocked: metadata insufficient |
| Frequent stallers repeat; OCT has more of them (Figure 6) | Reproduced |
| Stroke: incidence differs at day 2 and week 1; rate shift | Reproduced |
| Stroke: prevalences of Table S4 | Not reproduced |
| Stroke: more stalls of every duration | Partially reproduced |
| Stroke: smaller fraction of short stalls at weeks 2 and 4 | Not reproduced |
| More stalling capillaries in Bessel-2PM; plasma-only stalls; 10-min fits equal | Reproduced |
| Control mice (Supp. Fig. S4) and branch order (Supp. Fig. S8) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning
and the differences from the paper's method.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/tang-2025-01.yaml`](../../attempts/tang-2025-01.yaml).

Checks made of the data against its description: subjects, sex and session counts; frame periods
and frame counts of both angiograms; the matching of the repository's datasets to the NWB files by
name, subject, sex and frame counts; duplicate recordings (one Bessel-2PM row and one OCT column
compared between every pair of files, and the stall-o-grams compared between datasets); and a blind
check of the annotations' clock against the Bessel-2PM images of one session, which could not
establish it.

- `reproduce_tang_2025.ipynb`: the analysis. It takes about a minute: it reads the repository's
  165 kB zip into memory and streams metadata, one row and one column of each NWB file, and one
  Bessel-2PM movie.
- `stalls.py`: loading the repository's stall-o-grams and the stall measures of the paper's code
  (runs of stalled frames, cumulative incidence, MATLAB-style histograms, the fits of Figure2.m and a
  weighted log-rank test). Other notebooks on these data can import it.
