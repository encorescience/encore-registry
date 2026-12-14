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
| 46% and 78% of neurons with heading tuning above the shuffle (Fig. 1d) | Blocked: data missing |
| Leaving out poorly sampled bins increases heading tuning (Supp. Fig. 3) | Not reproduced |
| Heading tuning falls with time-shifted headings (Supp. Fig. 4) | Blocked: data missing |
| Preferred headings not explained by motion (Fig. 1f) | Blocked: data missing |
| 56% and 86% with reference-heading tuning above the shuffle (Fig. 2b) | Blocked: data missing |
| The reference-point model can be fitted | Reproduced |
| Variance explained rises by a mean factor of 0.12, up to 0.6 | Not reproduced |
| Similar percentages in Environments B and C | Blocked: data missing |
| Preferred reference angles peaked at zero | Reproduced |
| 38% of neurons with negative g | Not reproduced |
| Reference points 64% inside, 7% near, 29% distal | Not reproduced |
| Significant neurons have the same parameters | Blocked: data missing |
| Distal reference points concentrated to the S-E | Blocked: metadata insufficient |
| No significant central clustering of reference points | Not reproduced |
| No correlation of reference point and place-field centre | Not reproduced (assumption) |
| Supplementary Fig. 9 (three claims across environments) | Blocked: data missing |
| Results unchanged with a 0.1 Hz cutoff | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The paper's significance tests shuffle spikes and headings frame by frame. The file holds only
spike counts per bin, and a surrogate built from them gives anything from 8% to 98% of cells
significant depending on how spikes share frames, so those claims are blocked. The claims that
use the model fit run on the stored rates. The attempt record, with the reasons and the
differences from the paper's method, is
[`attempts/jercog-2019-01.yaml`](../../attempts/jercog-2019-01.yaml).

Checks made in the notebook: cells, animals and days counted against the paper and the data
description; the trajectory columns against their description; the binning against the file's
own occupancy array; rates against whole spike counts (which fixes the frame rate at 29.97 Hz);
the heading against the displacement between frames; duplicate sessions and rate maps (none);
NaN frames; the cell counts of the reference-frame arrays; the room orientation.

- `reproduce_jercog_2019.ipynb`: the analysis. It takes about eight minutes, five of them for the
  shuffle surrogate of the blocked Fig. 1d claim.
- `hc22.py`: loading the file, the occupancy rule and its readings, tuning strength, the shuffle
  surrogate and pseudo spike trains, and the model fit. Other notebooks on this data set can
  import it.
