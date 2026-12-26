# Lu, Thompson, Zhang & Hu (2019) from OpenNeuro ds005284

Establishes what can be tested of [Lu et al. (2019)](https://doi.org/10.2147/jpr.s212080) on
[OPENNEURO:ds005284](https://openneuro.org/datasets/ds005284/versions/1.0.0), snapshot 1.0.0. The paper
compares pain ratings and laser-evoked EEG among silence, preferred music and white noise in 30
participants. The dataset holds one block of 16 laser pulses for each of 26 participants and does not
say which condition it is.

| Claims | Outcome |
|---|---|
| Pain ratings, laser-evoked potentials and time-frequency findings among conditions (13 claims) | Blocked: data missing |
| Skin temperature (1 claim) | Blocked: data missing |
| Ratings of the music and the noise (2 claims) | Blocked: data missing |
| No influence of gender (1 claim) | Blocked: methods underspecified, the test is in a supplement that was not supplied. The condition data are missing too, so the supplement alone would not unblock it |

Nothing here speaks for or against the paper's findings.

Checks made on the data. Every participant has one recording with 16 laser events, and the events match
the raw trigger channel. The grand average at Cz shows a laser-evoked response (negative at 201 ms,
positive at 335 ms), near the latencies in the paper. Its P2 minus N2 is 15.0 uV, against 4.4 uV with the
events moved 1 s earlier. Of the 26 single recordings, 21 pass both timing checks. No recording is
deposited twice. Ages, education and laser energies are consistent with the paper's participants, which does
not show that they are the same people.

The rating in the files has no description. It is read as pain intensity because the README says so of the
task.

The attempt record, with the reason for each claim and the problems found, is
[`attempts/lu-2019-01.yaml`](../../attempts/lu-2019-01.yaml).

- `reproduce_lu_2019.ipynb`: the data check and one cell per problem found. It takes about a minute,
  most of it streaming 1.8 GB of recordings.
- `laser_eeg.py`: reading the snapshot's files into memory, the BDF recordings with their triggers, and
  simple laser-evoked potentials. Other notebooks on this dataset can import it.
