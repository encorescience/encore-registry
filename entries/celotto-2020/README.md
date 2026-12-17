# Celotto, De Luca, Muratore et al. (2020) from EBRAINS:QFZK-FXS

Tests the findings of [Celotto et al. (2020)](https://doi.org/10.3390/mps3010014) on
[EBRAINS:QFZK-FXS](https://doi.org/10.25493/QFZK-FXS), version v2, which holds eight 40 s sets of wide-field
GCaMP6f imaging (100 x 100 pixels, 25 Hz) for each of two mice under ketamine and xylazine. The paper's code is not
public, so the pipeline and the Toy Model are rebuilt from its text.

| Claim | Outcome |
|---|---|
| Mask and macro-pixel counts of Figure 5 | Reproduced (rests on an assumption) |
| Keta1 spectral peak near 1.7 Hz | Reproduced (one set of eight) |
| Keta2 spectral peak near 1.9 Hz | Not reproduced |
| Spectral peaks of the two mice similar | Reproduced |
| Little spectral content above 3 Hz | Reproduced |
| Transitions form global waves | Reproduced |
| Waves start in the frontal cortex; Keta1 also posterior | Reproduced (rests on an assumption) |
| Mean wave speed, Keta1 26 ± 8 mm/s | Reproduced |
| Mean wave speed, Keta2 30 ± 8 mm/s | Reproduced |
| Speeds of the two mice consistent | Reproduced |
| Mean excitability values | Not reproduced |
| Excitability skewed to high values | Not reproduced |
| Excitability peaks in the centre of the field | Not reproduced |
| Toy Model spectrum agrees with the data | Reproduced |
| Toy Model signal agrees after a 2.93 ms shift | Not reproduced |
| Toy Model wave speed 18 ± 6 mm/s | Not reproduced (rests on an assumption) |
| Toy Model excitability closer to Gaussian | Not reproduced (rests on an assumption) |
| Toy Model excitability map has no structure | Partially reproduced (rests on an assumption) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/celotto-2020-01.yaml`](../../attempts/celotto-2020-01.yaml).

- `reproduce_celotto_2020.ipynb`: the analysis. It takes six to eight minutes; it streams the 16 RAR archives
  (about 17 MB each) from the EBRAINS data proxy and decompresses them in memory.
- `slowwaves.py`: loading, the pipeline (mask, macro-pixels, spectrum, filter, minima, WaveHunt, speeds, origins)
  and the Toy Model. Other notebooks on this dataset can import it.

Reading the RAR archives uses `libarchive-c`, which needs the system's libarchive (3.4 or later, for RAR5).

Checks made on the data: frame size, frame rate and capture times from the TIFF headers, the capture region and
exposure, the number of sets and frames per mouse, the identity of the files shared by v1 and v2, and a search for
recordings deposited twice (none).
