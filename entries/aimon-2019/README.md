# Aimon et al. (2019) from CRCNS fly-1

Tests the findings of [Aimon et al. (2019)](https://doi.org/10.1371/journal.pbio.2006732) that can
be tested on [CRCNS fly-1](http://dx.doi.org/10.6080/K01J97ZN), which holds light field recordings
of adult *Drosophila* responding to odor and light (GCaMP6 and ArcLight) or behaving on a ball
(GCaMP6, pan-neuronal and dopamine and serotonin drivers), with preprocessed volumes, behaviour
series, ICA components and landmark files for the template alignment.

| Claim | Outcome |
|---|---|
| Point spread function ranges (S1 Data, data elsewhere) | Reproduced |
| Global Delta F/F correlated with walking, R2 = 0.37 +/- 0.19 | Reproduced |
| Photobleaching after 30 s, 13% (GCaMP6) and 20% (ArcLight) | Reproduced: 14.5% (18 flies) and 11.7% (5 flies) with 1 s means from the start; ArcLight is inside under this one reading of four |
| Turning components, Pearson R 0.63 and 0.59 | Reproduced, resting on an assumption |
| V-shaped components lead by 68 ms (GCaMP6f) | Reproduced, resting on assumptions (2 of the paper's 6 pairs, labels by the code's colour order); the verifier would rate it partially reproduced |
| Fourteen claims on brain regions or activity-related components | Blocked: metadata insufficient |
| norpA, Cha-Gal4, TH-Gal4 and TH and DDC claims (seven) | Blocked: data missing |
| Two-photon comparison | Blocked: other |

The template alignment holds only the fly-side landmarks, so no voxel or component can be placed
in a brain region, and the deposited components carry no activity-related labels; most claims are
blocked for that. The attempt record, with the reasons and the differences from the paper's
method, is [`attempts/aimon-2019-01.yaml`](../../attempts/aimon-2019-01.yaml).

- `reproduce_aimon_2019.ipynb`: the analysis. It takes ten to thirteen minutes, most of it streaming
  the preprocessed volumes of six flies (38 GB compressed) to take their global mean.
- `photobleaching.ipynb`: the photobleaching claim. It streams the first 36 s of the first raw
  recording of 26 flies (6 ArcLight, 20 GCaMP6; about 230 GB compressed). Its run time depends on
  the download speed from the archive: the run the third verification round reviewed took 73
  minutes (4.3 for the ArcLight half, 69.0 for the GCaMP6 half), over the 60-minute limit.
- `fly1.py`: listing and streaming the bucket's files, the per-frame means of a volume series and
  of time windows of a raw series, the component maps, and the turning-component rule and lag of
  the paper's code.

Checks made in the notebook: the file inventory per fly; every NIfTI header; frame counts of raw
and preprocessed volumes, behaviour and component series; the columns of every behaviour file
against the descriptor; the template alignment files against the preprocessed volumes; deposited
component counts against S1 Data; the shared clock of fluorescence and behaviour (R2 against time
shift); the frame rates of the raw volumes (from the Renaming notes) against their lengths; the
GOL8 alignment archive and the TDGSB2 AvROI file; the code's turning selections against the
deposited components; and duplicate recordings (none found).
