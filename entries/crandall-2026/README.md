# Crandall et al. (2026) from PhysioNet pulsedb-ext-synthetic-model

Tests the findings of [Crandall, Schuessler, Belik et al. (2026)](https://doi.org/10.1038/s41467-026-72693-1)
that can be tested on [PhysioNet pulsedb-ext-synthetic-model 1.0.0](https://physionet.org/content/pulsedb-ext-synthetic-model/1.0.0/)
(doi:10.13026/zqga-jh51), which holds the PulseDB radial BP periods with the wrist resistance, blood
conductivity and radius of the paper's forward model, nominal and with biological variability.

The attempt that wrote this entry could not read any file: physionet.org did not answer for the whole run
(2026-12-20, 22:43 UTC, to 2026-12-21, 02:10 UTC, polled about every 45 s), and the project is not in PhysioNet's public S3
bucket. The notebook holds the analysis for the six claims the dataset can test, and was checked only on
arrays of the same shapes made up for the purpose, never on the data. Those claims are recorded as blocked
(data unreadable) until a run can reach the archive.

| Claim | Outcome |
|---|---|
| Design of the nominal and biological variability datasets (two claims) | Blocked: archive unreachable |
| Resistance shape and mean against radius, shear stress and hematocrit | Blocked: archive unreachable |
| Covariance and variance of the synthetic BioZ (two claims) | Blocked: archive unreachable |
| Linear regression and MLP baselines | Blocked: archive unreachable |
| Source periods before selection; conductivity against hematocrit | Blocked: data missing |
| sPINN predictions on the PulseDB and Graphene-HGCPT data (five claims) | Blocked: not runnable (72 to 110 GPU-hours of training, code not public) |
| Experimental cohorts, bench tests, model runs (nine claims) | Blocked: data missing |

No checks of the data against its description were made, as no file could be read. The attempt record is
[`attempts/crandall-2026-01.yaml`](../../attempts/crandall-2026-01.yaml).

- `reproduce_crandall_2026.ipynb`: the analysis, expected to take 20 to 30 minutes, most of it streaming
  2.5 GB of CSV files.
- `pulsedb.py`: reading the files with their SHA-256 checks, and the measures (SBP and DBP, the paper's error
  measures, the augmented resistance input, the per-index covariance).
