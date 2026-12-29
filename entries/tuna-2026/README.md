# Tuna, Mourao & Maren (2026) from dandiset 002092

Tests the findings of [Tuna et al. (2026)](https://doi.org/10.1016/j.brs.2025.11.011) that can be
tested on [DANDI:002092](https://dandiarchive.org/dandiset/002092/0.261119.2120), which holds the
mPFC (IL, PL) and dorsal CA1 field potentials of the 8 rats of the paper's recording experiment
(4 ChR2, 4 mCherry), in the baseline session and the extinction session with 8-Hz stimulation of
nucleus reuniens. The behaviour and grooming data are not in it.

| Claim | Outcome |
|---|---|
| Baseline: 8-Hz power during stimulation above the null in ChR2, not mCherry (Fig. 2G-I) | Reproduced |
| Extinction: the same (Fig. 3G-I) | Reproduced |
| Baseline: 8-Hz power during stimulation higher in ChR2 than mCherry in IL, PL, dHPC (Fig. 2J-L) | Partially reproduced |
| Baseline: no group difference before stimulation or with the laser off (Fig. 2J-L) | Reproduced |
| Extinction: group effect on 8-Hz power (ART ANOVA, Fig. 3J-L) | Reproduced |
| Stimulation produces a spectral peak at 8 Hz in ChR2 rats | Not reproduced |
| Baseline: 8-Hz PLV during stimulation higher in ChR2 (Fig. 4K-L) | Reproduced |
| Baseline: no PLV difference before stimulation or with the laser off (Fig. 4K-L) | Reproduced |
| Extinction: group effect on 8-Hz PLV (ART ANOVA, Fig. 5K-L) | Reproduced |
| Baseline: PLV above the null in both groups, more in ChR2 (Fig. 4I-J) | Reproduced |
| Extinction, first block: the same (Fig. 5I-J) | Partially reproduced |
| Synchrony sustained over the 20-s stimulation in ChR2, not mCherry (Fig. S4-S5) | Partially reproduced |
| Behaviour and grooming (Fig. 1, Tables S1-S3; twelve claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The paper analyses one channel per region and does not say which, and the channel rows of its
code cannot be mapped to the dandiset's channels. Every channel and channel pair was therefore
analysed, and each outcome rests on the assumption that a region's result is the one most of its
channels give. The counts are in the notebook, with each outcome under three other readings
(every channel, any channel, and each animal's average over a region's channels); the two claims
of absence do not hold under the last two. For the phase-locking null the circular shift is
adopted from the two readings of the paper's unpublished shuffling function. A calibration on
segments without light shows that the power null, read as a permutation of 200 segments, gives
ChR2 z above 1.68 without stimulation. The record, with the reasons and the differences
from the paper's method, is [`attempts/tuna-2026-01.yaml`](../../attempts/tuna-2026-01.yaml).

Checks made on the data: subjects, groups and sexes against the paper; the order of the 8-Hz and
4-Hz baseline bouts against the paper's code; the clock shared by the signals and the stimulation
table (in the ChR2 extinction sessions the 8-Hz phase becomes consistent across trials while the
light is on; the 5-trial baseline sessions show it less clearly); duplicated recordings and channels; units and amplitudes. Two problems were found:
every signal states a negative starting time, which on the file's own clock puts every stimulation
bout outside the recording in 15 of the 16 files and at the wrong samples in the 16th, and the
extinction session of TTFM7 holds 20 of its 45 trials.

- `reproduce_tuna_2026.ipynb`: the analysis. It takes about 25 minutes: 6 to stream the files and
  most of the rest for the 1000-shuffle null distributions of every channel.
- `reuniens.py`: loading, the trial periods of the paper's code, Welch power, phase and PLV, the
  null distributions and the ART ANOVA. Other notebooks on this dandiset can import it.
