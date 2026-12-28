# Seleznov, Zyma, Kiyono, Tukaev, Popov, Chernykh & Shpenkov (2019) from PhysioNet eegmat 1.0.0

Tests the findings of [Seleznov et al. (2019)](https://doi.org/10.3389/fnhum.2019.00270) on
[PhysioNet eegmat 1.0.0](https://physionet.org/content/eegmat/1.0.0/) (doi:10.13026/c2jq1p), which
holds the resting and mental arithmetic EEG of the paper's 36 subjects, with their number of
subtractions and a count quality label.

| Claim | Outcome |
|---|---|
| Groups B (12) and G (24) from the ranked number of operations | Reproduced |
| Resting theta power in G | Partially reproduced |
| Resting beta power higher in G | Not reproduced |
| Coherence topography similar between groups | Reproduced |
| Task theta1 power increase in G | Partially reproduced |
| Task theta2 power decrease in G | Not reproduced |
| Task beta1 posterior power increase in G | Partially reproduced (under the adopted 10 s, raw-power reading, through one site, T5, where most subjects fall) |
| Task coherence changes in G (theta1, theta2, beta1, beta2) | Not, partially, not, partially reproduced |
| Task theta power changes (paragraph 13) | Partially reproduced |
| Task beta power changes (paragraph 13) | Not reproduced |
| Task coherence changes in B (theta, beta) | Partially reproduced, not reproduced |
| DFA claims: orders, exponent levels at rest and during the task, comparisons between states and groups (eleven claims) | Blocked: methods underspecified |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Every claim on groups rests on an assumption: the dataset's `Count quality` column splits the
subjects 10 and 26, not 12 and 24 as the README and the paper say, so the groups are taken as the
12 subjects with the fewest subtractions, which matches the paper's group means and SDs. The DFA
pipeline of the Methods gives exponents near 2 even for white noise (about 1.4 to 1.5 with DFA
windows up to half of the series), where the paper reads 0.5 as uncorrelated activity, so the
procedure is taken to differ from the paper's and all eleven DFA claims are blocked, with their
values shown. Where the PSD segment and normalization readings give
different outcomes (one claim), 10 s Hamming segments and raw power are adopted as an
assumption. That claim, the beta1 increase in G, counts as partial because the direction of a change
is taken from the group medians, as in the paper; within subjects T5 power falls in 16 of 24, so no
paired evidence supports it. The attempt record, with the reasons and the differences from
the paper's method, is [`attempts/seleznov-2019-01.yaml`](../../attempts/seleznov-2019-01.yaml).

Checks made on the data: SHA-256 of every file against the version's list; channel labels, units,
sampling rate and record lengths against the README and the paper; the group sizes, means and SDs
of the subject table; duplicate recordings (none); occipital alpha falling from rest to count
(29 of 36 subjects), consistent with the state labels.

- `reproduce_seleznov_2019.ipynb`: the analysis. It takes about 11 minutes, most of it the
  coherence surrogates under five seeds.
- `eegmat.py`: reading the EDF files from PhysioNet (or its open-data bucket on S3 when
  physionet.org does not answer), Welch band power, the spectrogram band power
  series and DFA, and coherence with phase-randomized surrogates. Other notebooks on this dataset
  can import it.
