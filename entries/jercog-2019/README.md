# Jercog, Ahmadian, Woodruff, Deb-Sen, Abbott & Kandel (2019) from CRCNS hc-22

Tests the findings of [Jercog et al. (2019)](https://doi.org/10.1038/s41467-019-10139-7) that can be
tested on [CRCNS hc-22](https://doi.org/10.6080/K09W0CP7), read in place from the public bucket
(`hc-22/live/RatesNew10BinsEnvABC.mat`, data description version 0.71). The file holds binned rate
maps r(x, y, H) of 1244 CA1 cells from 12 mice in three environments, with the trajectories, but
no spike times.

| Claim | Outcome |
|---|---|
| 1244 neurons recorded, 697 analysed | Reproduced |
| 69.5% of neurons with significant spatial information | Blocked: data missing |
| Place explains under 50% of the variance | Reproduced (assumption) |
| 46% and 78% of neurons with heading tuning above the shuffle (Fig. 1d) | Blocked: methods underspecified |
| Leaving out poorly sampled bins increases heading tuning (Supp. Fig. 3) | Not reproduced |
| Heading tuning falls with time-shifted headings (Supp. Fig. 4) | Blocked: data missing |
| Preferred headings not explained by motion (Fig. 1f) | Reproduced (assumption); a change to blocked, methods underspecified, was proposed and not agreed by the verifier |
| 56% and 86% with reference-heading tuning above the shuffle (Fig. 2b) | Blocked: methods underspecified |
| The reference-point model can be fitted | Reproduced |
| Variance explained rises by a mean factor of 0.12, up to 0.6 | Not reproduced |
| Similar percentages in Environments B and C | Blocked: methods underspecified |
| Preferred reference angles peaked at zero | Reproduced |
| 38% of neurons with negative g | Not reproduced |
| Reference points 64% inside, 7% near, 29% distal | Not reproduced |
| Significant neurons have the same parameters | Blocked: methods underspecified |
| Distal reference points concentrated to the S-E | Blocked: metadata insufficient |
| No significant central clustering of reference points | Not reproduced |
| No correlation of reference point and place-field centre | Not reproduced (assumption) |
| Distal reference points to the S-E in all three environments (Supp. Fig. 9) | Blocked: metadata insufficient |
| Global remapping of place fields between environments (Supp. Fig. 9c) | Not reproduced (assumption) |
| About 40% of reference points within 50 cm across environments (Supp. Fig. 9d) | Not reproduced (assumption) |
| Results unchanged with a 0.1 Hz cutoff | Blocked: methods underspecified |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The file holds no spike times, but its standard deviations of the rates give, with the counts,
the sum of squared spike counts per frame in each bin, which is enough to run the paper's
heading permutation exactly. Run as the paper describes it, that shuffle finds 21% to 70% of
cells with no heading tuning significant at its 95% limit, so the claims that count significant
cells by it are blocked as methods underspecified, with every result shown. The circular shifts
of spike trains in time need spike times and stay blocked. A parameter-recovery test shows that
the model fit, as the paper specifies it, recovers the reference point poorly and puts part of the
preferred angles near zero by itself. The attempt record, with the reasons and the
differences from the paper's method, is
[`attempts/jercog-2019-01.yaml`](../../attempts/jercog-2019-01.yaml).

Checks made in the notebook: cells, animals and days counted against the paper and the data
description; the trajectory columns against their description; the binning against the file's
own occupancy array; rates against whole spike counts (bins with at least 100 spikes give whole counts at 29.97 Hz,
not at 30 Hz);
the heading against the displacement between frames; the standard deviations against the
counts (they give whole sums of squared counts per frame); duplicate sessions and rate maps, within Environment A and for the same cell across
environments (none);
NaN frames; the cell counts of the reference-frame arrays; the room orientation. Whether spikes and
positions share one clock could not be established for any session: the file holds the spikes
only as counts binned by position and heading, so neither stream can be shifted against the
other.

- `reproduce_jercog_2019.ipynb`: the analysis. It takes about 13 minutes, nine of them for the
  heading permutations (five seeds, and Environments B and C).
- `hc22.py`: loading the file, the occupancy rule and its readings, tuning strength, spikes per
  frame from the standard deviations, the heading permutation, pseudo spike trains, frame-level
  variance explained, and the model fit. Other notebooks on this data set can
  import it.
