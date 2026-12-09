# Gonzalez-Suarez et al. (2022) from dandiset 000296

Tests the findings of [Gonzalez-Suarez et al. (2022)](https://doi.org/10.1016/j.cub.2022.06.075) on
[DANDI:000296](https://dandiarchive.org/dandiset/000296/0.220805.1724), version 0.220805.1724, the only
published version.

The dandiset holds 1278 NWB files, each with one two-photon movie and a genotype label. No file holds the
visual stimulus, its timing, ROIs or behaviour, and the paper's stimulus code is available only on request.
The kernels of Figures 2 to 4 and the T4 tuning curves of Figures 5, 6, S5 to S7 cannot be computed, so the 33
claims on the recordings are blocked, and two model claims that depend on them with them. The paper's toy
Barlow-Levick models and its circuit model are tested; the circuit model runs on the averaged kernels in the
paper's code repository (ClarkLabCode/TimingModels at commit 100bb2f).

| Claim | Outcome |
|---|---|
| Pure-delay model: ND suppression peaks at spacing / delay | Reproduced |
| Lowpass model: faster excitatory filter, stronger fast PD responses | Partially reproduced |
| Lowpass model: faster inhibitory decay, stronger fast PD responses | Partially reproduced |
| Lowpass model: shifts hold with spatial filters and isolated points | Partially reproduced |
| Faster-rising inhibition shifts the PD peak slower | Reproduced |
| Circuit model: Mi1 and Tm3 kernel shifts | Reproduced |
| Circuit model: Mi4 or CT1 cac-RNAi kernel reverses direction preference | Reproduced |
| Parallel-inhibition model: tuning and excitatory shifts | Reproduced |
| Parallel-inhibition model: inhibitory kernels slow the tuning | Reproduced |
| Circuit model robustness (deconvolution, synthetic filters, gain, silencing) | Reproduced, on an assumption |
| Model wild-type tuning against T4 data; model shifts smaller than T4's | Blocked: depend on blocked claims |
| Kernels, T4 tuning and behaviour (33 claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

Checks made in the notebook: the published version against the draft (same files); every file's groups, series,
shape, unit, rate, indicator and labels; the frame rate against the response's periodicity; the values against
the dF/F unit; duplicate recordings by a fingerprint of each movie, confirmed on a whole patch for two pairs;
subject identifiers and file counts against the paper's fly counts. What it found: no stimulus, ROI or
behaviour in any file; a series rate of 3.0 Hz where the imaging rate is 13 Hz; movies labelled dF/F that hold
non-negative integers; 18 pairs of files with the same movie, one pair under the same label and one under a
wild-type and a cac-RNAi label; subject identifiers that do not identify flies.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/gonzalez-suarez-2022-01.yaml`](../../attempts/gonzalez-suarez-2022-01.yaml).

- `reproduce_gonzalez_suarez_2022.ipynb`: the survey of the dandiset and the model claims. It takes about
  twenty minutes, most of it reading every file's metadata from the archive.
- `motion.py`: streaming the files, the survey, and the paper's toy and circuit models. Other notebooks on this
  dandiset can import it.
