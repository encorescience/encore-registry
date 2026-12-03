# Alvarez-Estevez and Rijsman (2022) from PhysioNet psg-ipa 1.0.0

Tests the findings of [Alvarez-Estevez and Rijsman (2022)](https://doi.org/10.1371/journal.pone.0275530)
that can be tested on [PhysioNet psg-ipa 1.0.0](https://physionet.org/content/psg-ipa/1.0.0/), which
holds 20 polysomnograms (5 each for sleep staging, leg movements, respiratory events and EEG
arousals), the manual and semi-automatic scorings of 12 sleep technicians, and the automatic
scorings the semi-automatic ones started from.

| Claim | Outcome |
|---|---|
| 20 recordings, 12 scorers, group ages, sex and time in bed (Table 1) | Reproduced |
| Scoring times and gain factors per task and altogether, and their rankings (Table 2, seven claims) | Blocked: data missing |
| Sleep staging kappa 0.76 to 0.80 | Reproduced |
| Leg movement kappa 0.72 to 0.91, the largest effect | Reproduced |
| Leg movement kappa in wake and in sleep | Reproduced |
| Respiratory event kappa 0.55 to 0.66 | Reproduced |
| Apnea kappa above hypopnea kappa, both rising | Reproduced (assumption) |
| Arousal kappa 0.58 to 0.65 | Reproduced |
| Sleep staging and leg movements have the highest kappa | Reproduced |
| Index ICCs higher with semi-automatic scoring, except SOL | Not reproduced |
| SE, SOL and WASO ICCs | Not reproduced |
| LMI and PLMI ICCs rise significantly | Reproduced |
| AHI, AI, HI and ODI ICCs | Partially reproduced |
| ArI ICC rises, not significantly | Reproduced |
| Median indices of Table 4 | Partially reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The kappas of Table 3 come out within a few thousandths of the paper's, with its effect sizes.
The ICCs of Table 4 for SE, SOL, LMI, PLMI, AHI, AI, HI and ArI fall inside the paper's printed
intervals, though not all within a few thousandths of its values (HI manual 0.579 against 0.601).
The p-values of the ICC tests are within 0.002 of the paper's for SE, SOL, LMI, PLMI and AI, and
0.014 to 0.036 from them for AHI, HI and ArI. WASO does not match under the two readings of the claims file, and matches when
taken as all wake in time in bed. A reader asked about this (`questions/alvarez-estevez-2022.yaml`)
found that all wake in time in bed is not a reading the paper allows, so the outcomes rest on the
claims file's two readings, under which the WASO ICC falls outside the paper's interval. The
verifier found the evidence for all wake in time in bed strong, and the question was asked again.
The dataset holds no scoring times and no oxygen desaturation events. The attempt record, with
the reasons and the differences from the paper's method, is
[`attempts/alvarez-estevez-2022-01.yaml`](../../attempts/alvarez-estevez-2022-01.yaml).

Checks made on the data: file counts per task, setting, recording and scorer; annotation labels and
event durations; lights markers identical across all scorings; the trimming of the recordings to
about a minute around the lights markers; channel sets, sampling rates and units against the data
description; that the 20 PSGs are distinct; that the .edf and .txt annotation files agree; that the
pre-filled hypnogram is the same across the scorings of a task; and that the scorings share the
clock of the signals (leg EMG, nasal pressure, EEG and chin EMG against the scored events and
stages, with the annotations shifted in time).

- `reproduce_alvarez_estevez_2022.ipynb`: the analysis. It takes about three minutes, most of it
  streaming the 20 PSG files once for the clock check.
- `psgipa.py`: loading the files with their checksums, the mini-epoch grids, kappa, ICC(A,1) with
  the McGraw and Wong test, and the diagnostic indices. Other notebooks on this dataset can import
  it.
