# Khazaei, Parshi, Alam, Amin & Faghih (2024) on PhysioNet multimodal-nback-music

Tests the findings of [Khazaei et al. (2024)](https://doi.org/10.3389/fnins.2024.1406814) on
[PhysioNet multimodal-nback-music 1.0.0](https://physionet.org/content/multimodal-nback-music/1.0.0/)
(DOI 10.13026/6vh4-dk68), which holds the skin conductance, fNIRS, behaviour and other signals of
the paper's five participants during an n-back task with calming and then exciting music.

| Claim | Outcome |
|---|---|
| HAI differs between calming and exciting sessions for every participant and task level | Reproduced under one reading |
| Calming HAI medians lie outside the exciting boxes; task level changes HAI little | Reproduced under one reading |
| No calming-session HAI difference between 1-back and 3-back | Not reproduced |
| Only participants 3 and 4 show an exciting-session HAI difference between task levels | Partially reproduced |
| HAI lower in the exciting session for participants 4 and 5 | Reproduced |
| HPI higher in 1-back than 3-back for every participant and session | Reproduced |
| 3-back HPI higher in the exciting session, significant for all five | Partially reproduced |
| 1-back HPI differs between sessions for participants 1 to 4, not 5 | Reproduced under one reading |
| HPI elevated in the exciting session except participant 2 | Reproduced under one reading (participant 2 is elevated too) |
| Highest HbO and performance correlation in 3-back blocks, at the regions named | Reproduced under one reading |
| Highest correlation left (4 of 5) and prefrontal (4 of 5) | Reproduced under one reading |
| Prefrontal HbT energy peak in the exciting session except participant 3 | Partially reproduced |
| Inverted U in 1-back trials, minimum at the third 3-back trial | Partially reproduced |
| Sharp 1-back performance drop earlier with calming music | Not reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The paper links no code and leaves open how arousal events are taken from skin conductance, how
the HAI and HPI medians are taken, and how the performance decoder spans the sessions. The
notebook runs every reading the claims file names. Several outcomes hold under one reading only, and
no single set of readings supports all of them (section "Readings taken together").

The performance results need care. The first trial of a 1-back block and the first three of a 3-back
block have no possible answer and get no response; the claims file's rule counts them as wrong. With
them left out, no participant's highest HbO correlation falls at the paper's region and session, and
the 3-back minimum near the third trial is gone. The answer key of one whole 3-back block marks 1-back
repeats in other codes, so every response in it counts as wrong. The notebook shows each performance
claim with and without these. The performance curve in the paper's Figures S1 to S5 is the same for all
five participants, which the claims file does not have; this is asked in `questions/khazaei-2024.yaml`. The
printed curve has the early 3-back dip too, so the authors seem to have counted those trials as wrong as well.
With the printed curve, read from the figures as a variant, this dataset's HbO gives correlations close to the
printed ones, at the paper's region and session for 4 of 5 participants. The printed curves do not meet the
criterion of the last claim in the table, so its outcome is weak evidence against the paper.

The dataset does not say which subject is which participant; ascending subject order is assumed, and
the HbO correlations with the printed curve support it over all 119 other orders. The `dohb` files are copies of
the `ohb` files, so the dataset has no valid file of deoxygenated haemoglobin; `tothb` minus `ohb` should give
it, if `tothb` is the sum of the two. The answer key is wrong for 26 trials per subject outside the miscoded
block, which nothing in the key shows.

Checks made in the notebook: counts of trials, blocks and block order against the Methods and
between the behaviour and trigger files; reaction time and skin conductance ranges; the fNIRS
sampling rate from the trigger times; the offset between the BioPac and fNIRS clocks from their
shared block triggers; the answer key against the letters shown; the response rate by trial position;
the region-to-channel map against the positions of the labels in `channel_conf.pdf`; the SHA-256 of
every file read. That the signals share the trial clock is
consistent with the triggers, not shown from the signals.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/khazaei-2024-01.yaml`](../../attempts/khazaei-2024-01.yaml).

- `reproduce_khazaei_2024.ipynb`: the analysis. It takes about 25 minutes, most of it streaming
  330 MB from PhysioNet, which serves this project at about 0.25 MB/s.
- `nback.py`: loading with checksum checks, skin conductance impulse extraction
  (sparse deconvolution and SCR peaks), the arousal and
  performance EM decoders, the sign test, the fNIRS region map and epochs. Other notebooks on this
  dataset can import it.
