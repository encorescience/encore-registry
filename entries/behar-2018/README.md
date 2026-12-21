# Behar, Rosenberg, Shemla, Murphy, Koren, Billman & Yaniv (2018) from PhysioNet physiozoo

Tests the findings of [Behar et al. (2018)](https://doi.org/10.3389/fphys.2018.01001) on
[PhysioNet physiozoo 1.0.0](https://physionet.org/content/physiozoo/1.0.0/) (DOI 10.13026/p63q-hq95),
which holds the ECG and reference R-peak annotations of the paper's 17 dogs, 20 rabbit records from 4
rabbits and 8 mice. The human data the paper trains its method on come from PhysioNet nsrdb 1.0.0 (DOI
10.13026/C2NK5R), an outside input.

| Claim | Outcome |
|---|---|
| Table 1, animal databases (counts, lengths, median and 95% RR) | Reproduced |
| Table 1, human database | Partially reproduced (lower RR bound 547 ms against 359) |
| Window counts of Tables S1 to S3 | Reproduced |
| Human bands from the GMM | Not reproduced |
| Dog bands | Partially reproduced |
| Mouse bands | Partially reproduced |
| Rabbit bands | Reproduced |
| Table 2, Gaussian means and sds | Not reproduced |
| Table 3, power ratios (HF higher in humans and dogs) | Partially reproduced |
| HR_m of 78 and 550 bpm | Reproduced |
| Power laws of the cutoffs in HR_m (Figure 3A to C) | Not, not, partially reproduced |
| Power laws of the Gaussian means in HR_m (Figure 3D to F) | Not reproduced |
| Only the HF peak scales with HR (Figure S2) | Not reproduced |
| Allometric laws in body mass (Figures 4, S3, Discussion) | Blocked: body masses not readable |
| HF means within the respiratory range | Reproduced |
| Mouse LF and HF Gaussians overlap least | Reproduced |
| Rat band prediction | Not reproduced |
| Mouse bands with 5 min windows | Not reproduced |
| HF content shifts up with smaller mammals (Figure S4) | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The dataset matches the paper's tables: every record length, window count, median and 95% RR interval
of the animals agrees with Table 1 and Tables S1 to S3. The band detection could not be repeated as the
paper ran it. The paper does not give its peak height threshold, Welch settings, detrending or GMM
fitting, and links no code. Each is run under every reading the claims file names (48 combinations,
two threshold rules), with the window mean removed as an assumption, and under all of them the human
VLF Gaussian falls on the lowest frequency bins. Most outcomes after Table 1 rest on these readings.

Checks made: SHA-256 of every file read against the version's list; durations and window counts
against Tables S1 to S3; counts, medians and percentiles against Table 1; sampling rates and units in
the headers; the R-peak annotations against the ECG of every record (annotated samples against
samples shifted by 15 or 40 ms); duplicated recordings (shared runs of RR intervals). Findings: the
mice are numbered differently from the paper with no mapping, and the quality annotation class "C" is
not defined.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/behar-2018-01.yaml`](../../attempts/behar-2018-01.yaml).

- `reproduce_behar_2018.ipynb`: the analysis. It takes about 14 minutes, most of it the human
  threshold sweeps.
- `zoo.py`: reading the physiozoo and nsrdb records with checksums, NN filtering, windowed Welch PSDs,
  peak detection, the Gaussian mixture fits and band cutoffs. It says where each parameter comes from.
