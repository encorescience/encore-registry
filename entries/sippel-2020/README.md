# Sippel et al. (2020) from EBRAINS A2KP-FKD

Tests the findings of [Sippel et al. (2020)](https://doi.org/10.1038/s41598-020-72362-3) on
[EBRAINS A2KP-FKD (v1)](https://doi.org/10.25493/A2KP-FKD), which holds four 24 h EEG and EMG recordings
with manual sleep scoring and three days of water maze tracks for 10 Cyclin D2 knockout and 10 wild-type
mice, the authors' strategy script, and `All_Data.xlsx`, the authors' table of derived values with the
Ki67 counts.

| Claim | Outcome |
|---|---|
| Far fewer Ki67+ cells in KO | Reproduced |
| Water maze: groups similar on day 1 | Reproduced |
| Water maze: both groups improve over days | Reproduced (resting on the drop position) |
| Water maze: KO routes less efficient on days 2 and 3 | Not reproduced |
| Water maze: WT higher strategy ranking on days 2 and 3 | Not reproduced |
| Water maze: KO rarely use the most efficient strategies | Reproduced |
| Latency falls in both groups, day 1 to 2 only in WT | Reproduced |
| WT more time in the target quadrant on days 2 and 3 | Not reproduced |
| Swim speed differs between groups | Reproduced |
| Baseline: KO 11% less TST and 12% less NREM | Reproduced |
| Baseline: REM and NREM to REM ratio similar | Reproduced |
| Baseline: arousal index 30% higher in KO | Not reproduced |
| Learning: TST rises only in KO | Reproduced |
| Learning: NREM rises in both groups | Reproduced |
| Learning: REM falls only in WT | Reproduced |
| Learning: NREM to REM ratio rises, higher in WT | Reproduced |
| Arousal index difference falls from 30% to 19% | Not reproduced |
| Baseline: fewer SOs and spindles in KO | Not reproduced |
| Baseline: SO and spindle densities similar | Reproduced |
| Baseline: lower modulation index in KO | Reproduced |
| Learning: SO count rises in KO only | Not reproduced |
| Learning: spindle count rises in both, higher in WT | Partially reproduced |
| Learning: spindle density rises only in WT, lower in KO | Not reproduced |
| Learning: modulation index unchanged | Reproduced (assuming EEG2) |
| Spindle count against arousal index, r = -0.612 | Not reproduced |
| Arousal index against NREM, r = -0.573 | Not reproduced |
| Arousal index against NREM to REM ratio, r = -0.722 | Not reproduced |
| WT Ki67+ cells against NREM to REM ratio, r = 0.837 | Reproduced |
| WT Ki67+ cells against NREM and REM fractions | Reproduced |
| WT NREM against route efficiency, r = 0.936; none in KO | Reproduced |
| WT NREM against strategy, r = 0.686 | Reproduced |
| WT spindles against route efficiency, r = 0.876; none in KO | Not reproduced |
| No other sleep and water maze correlations | Not reproduced |
| Daily sleep: prompt ratio change, delayed spindle increase | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Every measure the raw files allow is recomputed from them, and the authors' table is shown beside it.
Three reasons account for most outcomes that differ from the paper. The water maze group tests here use one
value per mouse, as the paper's n = 10 states, while the paper's p-values are those of tests over trials.
The arousal index is read as every sleep to wake transition, as the claims file reads it; the table's index,
whose definition is not given, reproduces the paper's arousal results. SOs and spindles follow the Methods
(200 ms smoothing, exact percentiles); the table's spindle counts match the linked code's 200-sample smoothing on
EEG2, and its SO counts match the linked code on EEG2 with its thresholds read from histograms whose bin edges are
written in volts. The attempt
record, with the reasons and the differences from the paper's method, is
[`attempts/sippel-2020-01.yaml`](../../attempts/sippel-2020-01.yaml).

Checks made in the notebook: the bucket's files against the file list of the v1 Knowledge Graph record (all 524
addresses in the bucket, sizes agree); file counts and groups against the folders and the table; TST, NREM and REM
from the scoring files against the table (all 80 recordings equal); latency, speed, quadrant time and route
efficiency from the tracks against the table; track headers against folder names; EDF sampling rate,
duration, units and start times against the scoring files; recordings made together compared for
duplicates (none); the clock shared by scoring, EEG and EMG (delta power higher and EMG power lower in
NREM than in Wake, with the contrast falling when the labels are shifted), including the four baselines that span
the change to daylight saving time, whose scoring is aligned only when read as plain wall time; the drop
position of the water maze tracks; the deposited strategy script ported with platform N against the table's
points (two thirds agree); and the padding of the phac-python filter against its source.

- `reproduce_sippel_2020.ipynb`: the analysis. It takes about 30 minutes, most of it streaming and
  filtering the 80 EDF files (17 GB), two mice at a time.
- `sippel.py`: reading the EDF, scoring, track and table files from the EBRAINS data proxy (the
  versioned endpoint of v1, or the storage bucket its record names when the endpoint does not answer), the sleep
  measures, SO and spindle detection (Methods and the linked code), a port of the deposited strategy script, a port of phac-python v0.0.1 for the
  modulation index, and the statistics. Other notebooks on this dataset can import it.
