# Tang, Kelley, Kureli et al. (2025) on DANDI:001537

Tests the findings of [Tang et al. (2025)](https://doi.org/10.1177/0271678x251353141), on capillary
stalls measured by OCT and Bessel-2PM in awake mice, with
[DANDI:001537](https://dandiarchive.org/dandiset/001537/0.260921.1805) and the paper's GitHub
repository [BUNPC/OCTBesselStalls](https://github.com/BUNPC/OCTBesselStalls/tree/17dfa0461761fbbb435702885c007367780399c4).
The dandiset holds the OCT and Bessel-2PM angiograms of the 12 healthy datasets. The stall-o-grams
behind every analysis, the stroke data and a 1-hour OCT recording are in the repository, which the
claims file names as their source; a link claim matches the two by name.

| Claim | Outcome |
|---|---|
| The repository's stall-o-grams belong to the dandiset's 12 sessions | Reproduced |
| Double exponential fits 20-min incidence better, more so for Bessel-2PM | Reproduced |
| Table S2 and Table S3 fit coefficients | Reproduced |
| Down-sampled Bessel-2PM, and long stalls only, match OCT | Reproduced |
| 1-hour OCT fit shifts to the slow population | Reproduced (resting on an assumption) |
| 10-min single and double fits equal | Reproduced |
| Rate distributions, OCT finds fewer low-rate capillaries | Reproduced |
| Mean duration not related to rate | Not reproduced |
| 80% of stalls under 10 s, with 662 and 809 stalls | Reproduced (without each capillary's first stall) |
| Duration distributions comparable | Not reproduced |
| Repeatability (Figure 5, three claims) | Blocked: metadata insufficient |
| Frequent stallers repeat, OCT finds more of them | Reproduced |
| Stroke incidence differs at day 2 and week 1 | Reproduced |
| Table S4 stroke prevalences | Not reproduced |
| Stroke shift to frequent stalling | Reproduced |
| Stroke increases stalls of every duration | Partially reproduced |
| Stroke short-stall fraction lower at weeks 2 and 4 | Reproduced (without each capillary's first stall, by the paired t-test only) |
| More stalling capillaries with Bessel-2PM; plasma-only stalls | Reproduced |
| Control mice (Supp. Fig. S4), branch order (Supp. Fig. S8) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Checks made on the data: the subjects, sexes, sessions and frame rates of the 12 NWB files against
the paper and the repository; the frame counts of the angiograms against the stall-o-grams; the
repository's statistics files against curves recomputed from its stall-o-grams; recordings deposited
twice (none found, in the NWB images or the stall-o-grams); and whether the Bessel-2PM stall
annotations share the image clock (consistent, but weak without capillary positions; the OCT clock
could not be established on the subset that could be read). What was found is in the attempt record,
[`attempts/tang-2025-02.yaml`](../../attempts/tang-2025-02.yaml): no stall annotation in the NWB
files, no capillary identity anywhere, ages that differ from the Methods, the time axis stored last,
and no spatial scale.

- `reproduce_tang_2025.ipynb`: the analysis, 2.5 to 4.1 min in recent runs, most of it streaming the Bessel-2PM
  stacks.
- `stalls.py`: loading both sources, stall measures, the fits of the paper's code, MATLAB-style
  histograms and the weighted log-rank test.
