# Pimentel et al. (2017) from PhysioNet bidmc

Tests the findings of [Pimentel et al. (2017)](https://doi.org/10.1109/tbme.2016.2613124) on
[PhysioNet bidmc 1.0.0](https://physionet.org/content/bidmc/1.0.0/), 53 recordings of 8 minutes from intensive care
patients, and on the [CapnoBase benchmark](https://doi.org/10.5683/SP2/NLB8IT) (version 1.1, 42 recordings) that the
paper also used.

| Claim | Outcome |
|---|---|
| `bidmc-valid-reference-windows` | Not reproduced |
| `bidmc-reference-rr-range` | Partially reproduced (rests on an assumption) |
| `bidmc-proposed-retention` | Reproduced (rests on an assumption) |
| `bidmc-karlen-retention` | Reproduced (rests on an assumption) |
| `bidmc-proposed-mae-32s` | Partially reproduced (rests on an assumption) |
| `bidmc-proposed-mae-64s` | Not reproduced |
| `bidmc-comparators-mae-32s` | Not reproduced (rests on an assumption) |
| `bidmc-comparators-mae-64s` | Not reproduced (rests on an assumption) |
| `bidmc-methods-no-difference-32s` | Not reproduced (rests on an assumption) |
| `bidmc-methods-differ-64s` | Reproduced (rests on an assumption) |
| `bidmc-proposed-better-than-nilsson-64s` | Not reproduced |
| `bidmc-window-size-no-difference` | Reproduced |
| `bidmc-larger-window-trend` | Not reproduced (rests on an assumption) |
| `bidmc-karlen-larger-error` | Not reproduced (rests on an assumption) |
| `bidmc-proposed-underestimates` | Reproduced (rests on an assumption) |
| `bidmc-underestimation-low-frequency` | Reproduced (rests on an assumption) |
| `bidmc-spectrum-magnitude-weights-noise` | Reproduced (rests on an assumption) |
| `bidmc-fleming-order-11-best` | Partially reproduced (rests on an assumption) |
| `capnobase-proposed-retention` | Reproduced (rests on an assumption) |
| `capnobase-karlen-retention` | Reproduced (rests on an assumption) |
| `capnobase-proposed-mae-32s` | Partially reproduced |
| `capnobase-proposed-mae-64s` | Partially reproduced |
| `capnobase-comparators-mae-32s` | Not reproduced (rests on an assumption) |
| `capnobase-comparators-mae-64s` | Not reproduced |
| `capnobase-methods-differ-32s` | Reproduced (rests on an assumption) |
| `capnobase-proposed-posthoc-32s` | Partially reproduced (rests on an assumption) |
| `capnobase-methods-differ-64s` | Partially reproduced (rests on an assumption) |
| `capnobase-window-size-no-difference` | Reproduced (rests on an assumption) |
| `capnobase-larger-window-trend` | Not reproduced (rests on an assumption) |
| `capnobase-reference-rr-range` | Reproduced |
| `capnobase-largest-errors-low-rr` | Not reproduced (rests on an assumption) |
| `capnobase-fleming-order-11-best` | Not reproduced |
| `controlled-vs-spontaneous-no-difference` | Reproduced (rests on an assumption) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

The statements of the claims are in [`claims/pimentel-2017.yaml`](../../claims/pimentel-2017.yaml), and the reasons and
the differences from the paper's method in [`attempts/pimentel-2017-01.yaml`](../../attempts/pimentel-2017-01.yaml).

Checks made on the data: each file's SHA-256; recording lengths and the 125 Hz sampling rate (against the monitor's heart
rate); that the PPG, the monitor's numerics and the breath marks are consistent with one clock; that no recording is
deposited twice; that the CSV and MATLAB breath marks are the same; for CapnoBase, the breath labels against the files'
own reference rate.

The claims file lists a zero-padded FFT first for Karlen (2013). The attempt does not pad, because Section IV-B of the
paper says the windows "did not need zero padding". By the same sentence it does not pad Shelley (2006), which the
sentence supports less well, as that spectrum is of the PPG itself. A question to a reader is in
[`questions/pimentel-2017.yaml`](../../questions/pimentel-2017.yaml). Several outcomes depend on choices like this one,
and the notebook runs the comparisons of methods under every combination of the methods' readings. Two readings of the
signal, beats found on the whole recording and the PPG at 125 Hz, are run only on their own.

The ports in `beats.py` were compared with their MATLAB sources in GNU Octave on 80 windows (not run in the notebook);
its docstring gives the result.

- `reproduce_pimentel_2017.ipynb`: the analysis. It takes about 12 minutes, a few of them streaming the files.
- `ppgrr.py`: loading both datasets, the reference rate, the signal quality index, the five methods, the readings of
  the details the paper leaves open, and the criteria as rules.
- `beats.py`: two published beat detectors, ported from MATLAB. They keep their sources' licences (BSD 2-clause, and GNU
  GPL version 2 or later and version 3 or later); the rest of the entry is Apache 2.0.
