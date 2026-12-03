# Matran-Fernandez and Poli (2017) from PhysioNet ltrsvp 1.0.0

Tests the findings of [Matran-Fernandez and Poli (2017)](https://doi.org/10.1371/journal.pone.0178498)
on [PhysioNet ltrsvp 1.0.0](https://physionet.org/content/ltrsvp/1.0.0/) (doi:10.13026/c2kx0p), which
holds 8 parieto-occipital EEG channels from the paper's 11 participants viewing aerial images at 5, 6
and 10 Hz, with annotations of image onsets and of each target's horizontal position.

| Claim | Outcome |
|---|---|
| 144 of 240 targets are lateral, 59 left and 85 right | Blocked: data missing |
| Plane counts fall with presentation rate (Table 1) | Blocked: data missing |
| N2pc peak smaller at 10 Hz than at 5 and 6 Hz | Not reproduced |
| N2pc latency shortens with rate | Reproduced |
| Epoch counts by distance to the previous target (Fig 5) | Blocked: data missing |
| No refractory effect at 10 Hz (Fig 5) | Blocked: data missing |
| Per-participant AUCs of Table 2 | Not reproduced |
| Median AUCs of Table 2 | Not reproduced |
| Inner and outer loop AUCs agree | Not reproduced |
| No difference between rates | Reproduced |
| Top quartile of AUCs at least 0.80 | Not reproduced |
| Groups accepted by the similarity threshold (Table 3) | Not reproduced |
| cBCI AUCs of Table 4 | Not reproduced |
| Group selection reaches a given AUC with smaller groups | Not reproduced |
| Decision fusion beats signal fusion | Not reproduced |
| Gains over the average member (Table 5) | Not reproduced |
| Gains over the best member (Table 6) | Not reproduced |
| Similar gains at 5 and 10 Hz | Not reproduced |
| Gain over the best member tracks similarity (Fig 6) | Partially reproduced |
| A Gaussian model predicts the gains (Fig 7) | Partially reproduced |
| Single-user localisation (Table 7) | Not reproduced |
| Best single-user localisation, participant 3 at 6 Hz | Not reproduced |
| Collaborative localisation correlations, slopes, ratios (Tables 8 to 10) | Not reproduced |
| Best localising group (Fig 9) | Partially reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Every file holds exactly one image annotation per one-second data record, though each record has
room for more, so the annotations stop after 3 to 6 of the 12 bursts of each recording, and the
trigger channel is empty. The analysis
therefore runs on 17 to 34% of the paper's trials (25 to 49 lateral targets per participant
and rate against 144), which bears on every classification and localisation claim: where levels
do not match, the published data, not the paper's method, are what the test could use. The plane
counts and the frontal channels used for blink correction are not deposited. The attempt record,
with the reasons and the differences from the paper's method, is
[`attempts/matran-fernandez-2017-01.yaml`](../../attempts/matran-fernandez-2017-01.yaml).

Checks made on the data: file checksums against `SHA256SUMS.txt`, channels, units, sampling rate
and ranges, files per participant and rate against the paper's Table 2, the burst sequences
(identical in every file), inter-image intervals per rate, the annotation records byte by byte,
and the clock of the annotations, which the weak lateralisation in the annotated trials could not
establish to better than about 0.2 s (the fine scan is flat over -100 to +100 ms, and the
target response of the coarse scan is largest at the annotated onsets against shifts of 0.2 s).

- `reproduce_matran_fernandez_2017.ipynb`: data check, N2pc, single-user and collaborative left vs
  right classification (Tables 2 to 6, Figs 4 to 7). About 30 minutes, most of it the SC-cBCI
  fits (4062 groups under one seed, and the 6 Hz groups under four more).
- `localisation_matran_fernandez_2017.ipynb`: single-user and collaborative localisation (Tables 7
  to 10, Fig 9). About 8 minutes.
- `ltrsvp.py`: streaming and parsing the EDF+ files, epochs and features, the SVM pipeline, the
  cBCIs and the localisation networks. Other notebooks on this dataset can import it.
