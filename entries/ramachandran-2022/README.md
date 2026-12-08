# Ramachandran, Niu, Yu & He (2022) from dandiset 000173

Tests the findings of [Ramachandran et al. (2022)](https://doi.org/10.1088/1741-2552/ac889f) that
can be tested on [DANDI:000173](https://dandiarchive.org/dandiset/000173/0.220927.0404), which holds
spike times of units in the hind limb somatosensory cortex of 30 rats before and after transcranial
focused ultrasound.

| Claim | Outcome |
|---|---|
| Correlation change differs from sham at every SRF except 10 Hz | Not reproduced (10 Hz differs too) |
| 100 Hz gives the highest correlation change | Partially reproduced (control missing) |
| 50 Hz gives the lowest correlation change except 10 Hz | Partially reproduced (control missing) |
| Changes are positive at 75 Hz and above, negative at 50 Hz and below | Reproduced |
| Significant changes are mostly positive at 75 to 125 Hz, negative at 10 and 50 Hz | Reproduced |
| Most sessions of every condition mix positive and negative changes | Partially reproduced (control missing) |
| Changes last to the end in about half of the cases, else 10 to 20 min | Reproduced under some readings |
| A few neurons drive most significant changes | Reproduced under one reading |
| Firing response to peripheral stimulation (eight claims) | Blocked: data missing (no stimulus onsets) |
| Control condition, correlation | Blocked: data missing (no control sessions) |
| Layer analysis (four claims) | Blocked: data missing (no unit depths) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The files hold spike times only. Each holds an ultrasound session followed by the animal's sham
session, which is the same recording in each of the animal's files; the 118 assets are 59 distinct
files. No ultrasound time is given, so onset is taken from the restart of the stimulus phase near
30 min (or at 1800 s, the Methods' protocol), and every tested outcome rests on that assumption.
The notebook's data check shows the duplicate assets, the shared sham, the stimulus-locked spiking
at a 5 s period, the phase restarts, and the unit and session counts. The attempt record, with the
reasons and the differences from the paper's method, is
[`attempts/ramachandran-2022-01.yaml`](../../attempts/ramachandran-2022-01.yaml).

- `reproduce_ramachandran_2022.ipynb`: the analysis. It takes about four minutes, half of it
  streaming the files.
- `tfus.py`: loading, the layout of the files (junction of the sham, stimulus phase restarts), and
  STTC with the significant-change readings. Other notebooks on this dandiset can import it.
