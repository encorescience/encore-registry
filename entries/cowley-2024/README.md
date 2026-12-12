# Cowley, Calhoun, Rangarajan, Ireland, Turner, Pillow & Murthy (2024) from dandiset 000951

Tests the findings of [Cowley et al. (2024)](https://doi.org/10.1038/s41586-024-07451-8) that can
be tested on [DANDI:000951](https://dandiarchive.org/dandiset/000951/0.240418.2218), version
0.240418.2218, with the trained networks the paper released
([murthylab/one2one-mapping](https://github.com/murthylab/one2one-mapping) at commit
211e49886f74bd954866ded2474cace72187f4a6). The dandiset holds the courtship tracking, song and
reconstructed visual input of 459 pairs and 36 two-photon imaging sessions. The imaging files name
no LC type, and their stimulus image series all start at time 0 with no presentation onsets, so
the neural claims are blocked.

| Claim | Outcome |
|---|---|
| 459 courtship sessions, 75 control, counts per LC type | Reproduced |
| About 70% courtship frames in controls, 42% for LC9 | Not reproduced |
| Silencing LC10a or LC9 raises male-female distance, LC6 or LC26 lowers it | Partially reproduced (assumes the median as test statistic) |
| LC10a +1.03 mm and LC6 -2.15 mm, the largest changes | Not reproduced |
| Blinding raises distance by 4.80 mm | Blocked: sessions not in the dandiset |
| Six LC types raise the proportion of sine song | Partially reproduced (with the mean as test statistic, seed sensitive) |
| LC10a and LC9 sing less of all three song types | Reproduced |
| LC9, LC10a, LC10ad and LC21 have the female in front less | Reproduced |
| 2017 and 2021 controls differ only in Pfast song | Reproduced (assumes the mean as test statistic) |
| KO network R2 about 0.5 forward, 0.15 lateral and angular | Not reproduced |
| Predicted mean behaviour across LC types correlates with real | Reproduced |
| KO beats DO and noKO on mean changes for all six outputs | Partially reproduced |
| KO beats DO in 8 of 10 runs, noKO in 5 of 10 | Reproduced (higher mean R2) |
| Most model units respond to female position, size and rotation | Reproduced (nonzero variance) |
| No single unit encodes a parameter, all units together do | Reproduced |
| One-hot maximisation works for five named units only | Not reproduced |
| Single-unit inactivation drops performance little | Reproduced |
| CLIP contributors (LC13, LC22, LC31, LC10a) | Not reproduced |
| Size encoders on the vary size sequence | Partially reproduced |
| Distributed code over the simple sequences | Reproduced |
| Ten units sufficient, the rest necessary, for forward velocity on vary size | Reproduced |
| All but LC11 and LC25 required for Pslow | Not reproduced |
| Contributors on the simple sequences | Not reproduced |
| KO runs agree more in their unit responses | Reproduced (seed sensitive) |
| KO runs agree more in inactivation effects | Partially reproduced |
| Variance decomposition of tuning maps, 25% interaction | Not reproduced |
| Tuning examples LC31, LPLC2, LC10a | Not reproduced |
| Imaging: fly counts, reliable combinations, real vs model responses (seven claims) | Blocked: metadata insufficient |
| Connectome sharing (FlyWire 630) | Blocked: not attempted |
| Knockout training recovers silenced units in linear-network simulations | Not reproduced (seed sensitive) |

The paper does not name the statistic of its permutation tests. No single statistic makes all three
behavioural outcomes above hold: with the difference of means the distance claim is not reproduced, and
with the difference of medians the sine claim and the 2017 against 2021 claim are not.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/cowley-2024-02.yaml`](../../attempts/cowley-2024-02.yaml).

- `01_behaviour_and_data.ipynb`: the data check, the findings about the files and the behavioural
  claims. Four to six minutes.
- `02_networks_on_courtship.ipynb`: the released networks on the dataset's reconstructed visual
  input. 50 to 55 minutes in the two complete runs, most of it running 30 networks and drawing two
  further sets of test windows.
- `03_networks_on_simple_stimuli.ipynb`: the networks on the repository's simple sequences and a
  bank of 125,000 static images drawn by the repository's procedure, at two size scales. 30 to 47
  minutes, most of it drawing the images and running the networks on them.
- `04_knockout_simulations.ipynb`: the paper's linear-network simulation scripts under ten seeds.
  12 to 17 minutes.
- `earlier_findings.ipynb`: written by the reconcile step after this attempt was verified. It checks
  the findings of the earlier attempt cowley-2024-01 that this one did not report. About three
  minutes.
- `cowley.py`: loading, the courtship-frame criteria, the permutation tests, and the network
  evaluated from its weights file (the `.keras` files were written by Keras 2 and do not load in
  Keras 3).

Checks made: the counts of sessions by genotype and year, units and ranges of every variable
used, the alignment of the reconstructed images with the tracks (the female's position in the
image against her angle from the tracks, best at lag 0 in three sessions), the dataset's images
against images redrawn from the tracks by the repository's procedure (correlation above 0.99), and
a numpy against a Keras evaluation of the vision network (differences below 1e-5).
