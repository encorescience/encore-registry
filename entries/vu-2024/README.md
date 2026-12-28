# Vu, Brown, Wen et al. (2024) from dandiset 001084

Tests the findings of [Vu, Brown, Wen et al. (2024)](https://doi.org/10.1016/j.neuron.2023.12.011) on
[DANDI:001084](https://dandiarchive.org/dandiset/001084/0.261211.1238), version 0.261211.1238, which holds multi-fiber
photometry of the striatum of head-fixed mice: responses to a light and a tone, to water rewards, and to stimulation through
single fibers. The findings whose data are only in the paper's Zenodo deposit
([doi:10.5281/zenodo.10272874](https://doi.org/10.5281/zenodo.10272874)) are tested on that deposit.

| Claim | Outcome |
|---|---|
| Transients under 470 nm that are absent under 405 nm (Figure 1C) | Reproduced |
| Signal correlations fall with distance in the brain (Figure S2D) | Reproduced |
| No cross-talk between neighbours in the bundle (Figure S2E, F) | Reproduced |
| Reward responses are stable over 12 weeks (Figure 1D) | Reproduced for weeks 5 to 12 after implantation; week 13 is outside the band |
| The dandiset holds the data behind the published responses (link) | Reproduced |
| The light evokes widespread increases (Figure 4E) | Reproduced |
| Light responses are smaller and rarer in the tail (Figure 4E) | Partially reproduced |
| The tone evokes increases in the tail and decreases in front (Figure 4F) | Reproduced |
| Tone decreases are more lateral and ventral (Figure 4F) | Partially reproduced |
| The patterns are consistent across mice (Figure S4A, C) | Partially reproduced |
| The patterns do not depend on movement (Figure S4) | Partially reproduced; would be reproduced with the mean before each stimulus taken off, a variant |
| No pattern under 415 nm (Figure S5E to H) | Not reproduced; the light is close to the threshold, and the paper's own estimates would give partially reproduced |
| Response latencies (Figure 5A, B) | Partially reproduced |
| Latency to light is shorter in front (Figure 5G) | Reproduced |
| Latency to the tone is shorter in the back (Figure 5H) | Reproduced |
| The latency gradients in single mice (Figure S6C, D) | Reproduced |
| Counts of stimulated and responding sites (Figure 6) | Partially reproduced |
| Evoked release falls with distance (Figure 6G, H) | Reproduced |
| Release spreads further dorsally (Figure 6G) | Partially reproduced; would be reproduced without three fibers that the paper's code leaves out |
| No response in tdTomato mice (Figure 6G) | Reproduced |
| Photoswitching only at the stimulated site (Figure S7A) | Reproduced |
| No loss of neurons around the fibers (Figure S1) | Reproduced by the paper's test, which cannot find a reduction |
| Targeting errors vary between mice and fibers (Figure S3) | Reproduced |
| Signals in freely moving mice (Figure 3) | Partially reproduced, on an assumption; the calcium part has no public data |
| Ventral, not dorsal, stimulation moves the jaw (Figure 7D) | Reproduced |
| One ventral fiber per mouse moves the jaw (Figure 7E, F) | Partially reproduced (two of three mice; the third has p = 0.0105 where the limit is 0.01) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Four claims (Figures 1D, S2D, S2F and S3B) were amended by a reader in answer to questions of this attempt
([`questions/vu-2024.yaml`](../../questions/vu-2024.yaml)) and are tested as amended. The planned fiber positions for Figure S3B are
not in the deposit and were read from the figure.

After the first verification round the outcome for Figure 7E changed from reproduced to partially reproduced, because the first p of one fiber (0.0096) was off by chance.
The second round agreed with every outcome. It led to clearer statements of what the outcomes for Figures S4, S5 and 7E depend on.

Checks made on the files: counts of mice, sessions, fibers and events; the clock of imaging and behaviour, frame by frame; the ranges of
DF/F, positions and speed; duplicated recordings; whether fluorescence follows the light at its stated times; and the fiber
flags and positions across sessions. The problems found are in the attempt record,
[`attempts/vu-2024-02.yaml`](../../attempts/vu-2024-02.yaml), with the reasons for each outcome and the differences from the
paper's method.

- `reproduce_vu_2024.ipynb`: the claims on the dandiset. About 10 minutes.
- `zenodo_vu_2024.ipynb`: the dandiset against the paper's published results, and the claims on histology, targeting
  errors and freely moving mice. About 5 minutes.
- `jaw_vu_2024.ipynb`: the claims on jaw movements. About 5 minutes, most of it reading from Zenodo.
- `earlier_findings.ipynb`: the findings of the earlier attempt vu-2024-01 that this one did not report in full, checked on
  this version, and a check of why one outcome differs. About 2 minutes. Written by the reconciliation of the two attempts.
- `microfiber.py`: loading of the dandiset, the GLM of the salient stimuli with its null, latencies, and stimulation responses.
- `zenodo.py`: reads single files, and MATLAB tables, out of the archives of the Zenodo deposit.
- `jaw.py`: the jaw measures of the paper's code.
