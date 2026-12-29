# Kuo & Prat (2024) from OpenNeuro ds004771

Tests the findings of [Kuo and Prat (2024)](https://doi.org/10.1038/s41598-024-56090-6) on
[OpenNeuro ds004771](https://openneuro.org/datasets/ds004771/versions/1.0.0), the EEG of 61 programmers
reading lines of Python that are well-formed, implausible in meaning, invalid in syntax, or both.

| Claim | Outcome |
|---|---|
| Artifact rejection rates and exclusions | Partially reproduced |
| Plausible code is accepted more often than implausible code (11.66 points) | Reproduced |
| Valid code is accepted more often than invalid code (50.67 points) | Reproduced |
| N400 window: implausible code is more negative (1.71 uV) | Reproduced |
| N400 window: invalid code is more positive (1.40 uV) | Reproduced |
| N400 window: meaning and syntax do not interact | Reproduced, on an assumption |
| N400 window: Cz is more negative than Pz (1.18 uV) | Reproduced |
| P600 window: invalid code is more positive (2.97 uV) | Reproduced |
| P600 window: no effect of meaning, no interaction with syntax | Reproduced, on an assumption |
| P600 window: all three electrodes differ | Reproduced, on an assumption |
| Python test scores, effects of expertise, explained variance (ten claims) | Blocked: data missing |
| Models with English proficiency (two claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The dataset has no Python test scores and no English scores, only the labels Expert and Novice, so the
paper's findings on expertise cannot be tested as it tested them. The notebook shows what the labels give.
Three outcomes rest on assumptions. All three assume that the paper's amplitudes are the mean voltage over each
window, as in its authors' plotting code. The N400 interaction also assumes that the paper used the epochs its
authors flagged in the files; it depends on the reading, and four of nine artifact readings with the mean, and five
of nine with the peak voltage, would make it not reproduced. The attempt record, with the reasons and the
differences from the paper's method, is [`attempts/kuo-2024-01.yaml`](../../attempts/kuo-2024-01.yaml).

Checks made on the data: participants, sex and group counts against the paper; trigger codes against the four
stimulus lists; the baseline, sampling rate and filter; duplicate recordings; the timing of the answers and of
the brain responses.

- `reproduce_kuo_2024.ipynb`: the analysis. It takes about a minute or less, depending on the
  connection, as most of the time goes to streaming the files.
- `pyerp.py`: loading the epochs, answers and artifact flags, the artifact readings, and the mixed model for a
  balanced design. Other notebooks on this dataset can import it.
