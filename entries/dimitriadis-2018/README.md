# Dimitriadis, Neto et al. (2018), CMOS and ultra-dense silicon probes

Tests the claims of [Dimitriadis et al.](https://doi.org/10.1101/275818), "Why not record from every
electrode with a CMOS scanning probe?", on two data sets of the authors:
[CRCNS:hdr-1](https://doi.org/10.6080/K02V2D9Z), 18 recordings with a 255-electrode ultra-dense probe, and
[EBRAINS:1YN8-1J4](https://doi.org/10.25493/1YN8-1J4), six chronic sessions with the NeuroSeeker CMOS probe.
The acute CMOS recordings come from the Google Drive folder that the paper's page linked, and one passive
recording from CRCNS:spe-2.

There are three notebooks. `ultradense_survey.ipynb` has the claims on Figure 7, `acute_cmos.ipynb` those on noise and
Figure 1, and `reproduce_dimitriadis_2018.ipynb` those on the chronic sessions.

| Claim | Outcome |
|---|---|
| The survey has 18 recordings, four penetrations, five regions | Reproduced |
| 255 electrodes in the area of 20 CMOS electrodes | Reproduced |
| One neuron is seen on several adjacent electrodes | Reproduced |
| Amplitudes and places of the four example neurons | Partially reproduced, weak evidence |
| Noise with 2 and with 12 groups powered | Reproduced, in the paper's scale |
| Noise with the external and the internal reference | Reproduced, in the paper's scale |
| Noise in the brain, CMOS against passive probe | Reproduced, in the paper's scale |
| Spikes in cortex, hippocampus and thalamus at once | Reproduced |
| 831 to 1389 units per session | Reproduced |
| More than 1000 units over seven regions | Reproduced |
| Unit counts hold over 10 days | Reproduced |
| A reused probe gives as many units | Reproduced |
| 3.3 to 8 million spikes per hour | Reproduced |
| Spikes on 10 to 50 electrodes, most on 40 or more | Not reproduced |
| Firing around nose pokes differs from random times | Reproduced |
| These clusters span most regions, from 1 s before to 6 s after | Partially reproduced |
| The order of regions holds across animals | Not reproduced |
| Losses at 16 times lower density | Reproduced |
| Unit shares at two lower densities (Table 2) | Reproduced |
| Self-similar regions in the t-SNE of firing rates | Reproduced, weakly |
| 6 of 72 behavioural clusters are localised | Reproduced, but fragile |
| Behavioural clusters spread less with the full probe | Reproduced |
| Variance explained by 40 components (13% and 33%) | Partially reproduced, the direction only |
| Impedance, noise in saline (three claims) | Blocked: data missing |
| Four of five probes recovered intact | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

The noise of the CMOS probe matches the paper only with the scale factor of the authors' workflow. With the gain of 1000
that their own document states, the values are about 15% lower and outside the tolerance.

The survey notebook sorts ten recordings and takes 50 to 80 minutes, depending on the machine. One cell does most of
this, so on a slow machine `tools/entry.py` needs `--timeout 7200 --max-minutes 100`. The sorting repeats exactly on one
machine, but a few units differ between types of processor. Two or three of the four example neurons are matched, depending on
the run, and the outcome is the same for both.

Checks made on the data: the electrode map against the correlation of neighbours, the packet counter and the channel order
of the CMOS files, the authors' electrode lists, the refractory periods of the sorted units, and the deposited labels against
Table 1. Google Drive limits how much of a file it serves in a day, so `acute_cmos.ipynb` can fail after many runs and then
has to be run again later.

The chronic claims start from the authors' curated spike sorting and t-SNE embeddings, which are in the EBRAINS
data set. The raw data were not sorted again for them. The attempt record, with the reasons and the differences from the
paper's method, is [`attempts/dimitriadis-2018-01.yaml`](../../attempts/dimitriadis-2018-01.yaml).
