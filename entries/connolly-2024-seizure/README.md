# Connolly et al. (2024) from dandiset 001069

Tests the findings of [Connolly et al. (2024)](https://doi.org/10.1371/journal.pone.0307906) that can be
tested on [DANDI:001069](https://dandiarchive.org/dandiset/001069/0.240621.2139), raw local field
potentials of two macaques during seizures induced by penicillin in the hippocampus (HPC).

The files hold no seizure times, no onset or offset pattern labels and no electrode locations. The
seizures are marked again here with an explicit rule, and the HPC and substantia nigra (SN) electrodes are
inferred from the channel numbers and signals. In NHP 1 the seizures are marked on an HPC contact, so
its rises in HPC power at onset and offset are partly built into the marks. Every tested outcome rests on these assumptions.

| Claim | Outcome |
|---|---|
| HPC power rises at onset in all three bands | Reproduced (weak at 1-7 Hz in NHP 2) |
| HPC power at offset: 8-25 Hz still raised, 1-7 Hz back to pre-ictal | Partially reproduced |
| SN power rises at onset at 8-25 Hz, not at 1-7 Hz | Partially reproduced |
| SN power at offset: still raised in NHP 2, not in NHP 1 | Partially reproduced (the NHP 1 half depends on the normalization, the NHP 2 half on the test on ranks) |
| HPC/SN coherence rises at onset only at 13-25 Hz | Partially reproduced (not reproduced if contacts that do not record with their electrode are kept, with the 12-contact electrode in NHP 2) |
| Number of seizures per animal | Blocked: metadata insufficient |
| Counts of onset and offset patterns, and all comparisons by pattern (16 claims) | Blocked: metadata insufficient |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Checks made on the data: the sampling rate against the clock times of consecutive files, repeated
recordings, the range and unit of the traces, which contacts follow their electrode, samples at the
limit of the converter, and the size of the
ictal signal on each electrode. The attempt record is
[`attempts/connolly-2024-seizure-01.yaml`](../../attempts/connolly-2024-seizure-01.yaml).

- `reproduce_connolly_2024.ipynb`: the analysis. It takes about two minutes.
- `seizures.py`: loading, the marking rule, the electrode layout, the multi-taper spectra and coherence,
  and the Friedman and Dunnett tests.
