# Blasing, Buder, Reiser, Nisser, Derlien & Vollmer (2022) from PhysioNet simultaneous-measurements

Tests the findings of [Blasing et al. (2022)](https://doi.org/10.1371/journal.pone.0274994) on
[PhysioNet simultaneous-measurements 1.0.2](https://physionet.org/content/simultaneous-measurements/1.0.2/),
which holds the ECG of 13 participants who wore five devices at once (eMotion Faros 360, Hexoskin
Hx1, NeXus-10 MKII, SOMNOtouch NIBP and Polar RS800 Multi) through rest, walking, a 2-back task and
uphill walking. Version 1.0.2 holds the same files as version 1.0.1, which the paper cites.

| Claim | Outcome |
|---|---|
| Overall morphSQI per device, 0.023 (Faros) to 0.048 (Hexoskin) | Partially reproduced (assumed) |
| morphSQI per device and phase (Table 3) | Not reproduced (assumed) |
| morphSQI rises with movement, NeXus 0.072 and Hexoskin 0.082 in P4 | Reproduced (assumed) |
| Share of beats with morphSQ of 10% or more, Faros 1.22% to Hexoskin 8.67% | Partially reproduced (assumed) |
| Quality rises from P2 to P3 for all devices but NeXus | Reproduced (assumed) |
| 42364 reference beats, 27186 within the phases | Reproduced |
| Peak HR and median breathing rate per phase | Reproduced |
| FP and FN of eplimited per device | Partially reproduced (assumed) |
| Misclassification rates (NeXus P4 10.8%, Polar P3 6.6%) | Not reproduced (assumed) |
| PPV 0.985 to 1.000, FNR 0.003 to 0.017 | Partially reproduced (assumed) |
| Participants with low F1 (Figure 5) | Partially reproduced (assumed) |
| Smith-Waterman FP, FN and misplaced counts (Table 5) | Not reproduced (assumed) |
| Misplaced beats dominate and come from a few participants | Partially reproduced (assumed) |
| NeXus without one participant, morphSQI 0.015 (P3) and 0.028 (P4) | Not reproduced (assumed) |
| morphSQ rises as SNR falls on the Noise Stress Test database | Reproduced (assumed; outside data) |
| morphSQ and Smith-Waterman rank the devices alike | Reproduced (assumed) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

"Assumed" marks outcomes that rest on a method the paper leaves open: the form of Eq 1 and the
morphSQ weights, the signal, its bandpass filter and the SOMNOtouch lead used, and the deletion
score of the RR alignment (Eqs 2 to 4 did not survive in the text); for the detection claims, how
eplimited was fed (rate and amplitude) and the SOMNOtouch lead. Each was run under every
reading the claims file names; the overall morphSQI matches the paper with two of the three
bandpass filters tried, but not with the one kept as the main reading.
The reference beats and five-minute phases give the paper's beat counts exactly, and the detection
counts of NeXus and Polar match the paper's. The attempt record, with the reasons and the
differences from the paper's method, is
[`attempts/blasing-2022-01.yaml`](../../attempts/blasing-2022-01.yaml).

Checks made on the data (cells `sanity`, `clock` and `versions`): record lengths, beat counts and
symbols, phase markers, channel names, units, ranges and missing samples, the sampling rates of the
raw files, the clock shared by every ECG stream, the Polar beats and the reference beats (with a
300 ms shifted contrast), the phase markers against Hexoskin's activity, flat or zero stretches in
the four ECG channels used for detection, the RR intervals of the raw files against the reference RR intervals, and the
files of versions 1.0.0, 1.0.1 and 1.0.2. The eplimited port is checked on the MIT-BIH Arrhythmia
Database. Problems are shown in the cells tagged `finding-...`.

- `reproduce_blasing_2022.ipynb`: the analysis. It takes about sixteen minutes, most of it morphSQ
  at every beat under every reading.
- `ecgq.py`: loading the records and raw files, morphSQ, a port of eplimited (the R package's C
  code of EP Limited's OSEA detector), beat matching, and the RR alignment. Other notebooks on this
  dataset can import it.
