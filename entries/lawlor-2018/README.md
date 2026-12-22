# Lawlor, Perich, Miller & Kording (2018) from CRCNS pmd-1

Tests the findings of [Lawlor et al. (2018)](https://doi.org/10.1007/s10827-018-0696-6), which models
PMd spiking during sequential reaching with a Linear-Nonlinear-Poisson model whose predictions are
time-warped reach by reach (dynamic time warping), on [CRCNS pmd-1](https://doi.org/10.6080/K0FT8J72),
the paper's own deposit: two monkeys (MM, MT), PMd units, reach-aligned and raw files.

| Claim | Outcome |
|---|---|
| The reaches rebuilt from the dataset are the paper's (link) | Reproduced |
| 48 and 38 units remain after exclusions | Reproduced |
| Time-warp corrections fit single reaches better (Fig. 7) | Reproduced |
| Shapes of the warp paths of the example reaches (Fig. 8) | Not reproduced |
| Time warping significantly improves 28 of 48 and 28 of 38 neurons | Partially reproduced |
| Median time-warp effect, basic model (Table 1) | Partially reproduced |
| Shuffled warps make predictions worse (Table 1) | Partially reproduced |
| Time-warp effect in the comprehensive model (Table 1) | Partially reproduced |
| Spike-history effect (Table 1) | Partially reproduced |
| Directional-tuning effect (Table 1) | Partially reproduced (assumed) |
| Ordering of the effects (Table 1) | Reproduced (assumed) |
| The uniform DTW prior fits best | Reproduced |
| LNP performance insensitive to lambda | Not reproduced |
| Firing-rate gain of the warp, mean 1.00, s.d. 0.09 (Fig. S3) | Reproduced |
| Effect present at speed thresholds 6 to 12 cm/s (Fig. S4) | Reproduced |
| Effect consistent across bins of 5 to 40 ms (Fig. S5) | Reproduced |
| The alternating fit converges in 5 to 10 iterations (Fig. S6) | Reproduced |
| Simulations (Figs. S1, S2; four claims) | Blocked: not runnable |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The paper's Matlab code (github.com/pnlawlor/LNTWP at commit 0c0bc457) is ported to Python, with
`glum` in place of `lassoglm`. The reach windows rebuilt from the dataset are identical to the
paper's own file for Monkey M, and the unit counts are the paper's. The basis widths follow the
Methods, as the claims file directs, kept exactly in milliseconds, with the code's widths (rounded
to whole bins) shown as a variant. `glum` is checked against a direct minimization of the
`lassoglm` objective. The directional
tuning outcome rests on an assumption: the code's untuned model also leaves out velocity and
acceleration, and gives a much larger effect than the untuned model the Methods describe. The
attempt record, with the reasons and the differences from the paper's method, is
[`attempts/lawlor-2018-01.yaml`](../../attempts/lawlor-2018-01.yaml).

Checks made on the data: the MD5 of the streamed archive against `checksums.md5`; reach, unit and
trial counts, columns, units and ranges against the data description; the shared clock of spikes,
kinematics and trial table (movement onsets against the trial table, and reach direction decoded
from spike counts by lag around onset); repeated sessions (trial tables compared); and a port of the
dataset's `clean_data.m`, which rebuilds the processed file from the raw file with identical spike
counts and kinematics within 4.2e-6.

- `reproduce_lawlor_2018.ipynb`: the analysis. It takes about thirty minutes; it streams the
  dataset's 385 MB archive once and fits about 36,000 GLMs.
- `lntwp.py`: loading, reach windows, unit selection, design matrices, the LNP+DTW fit, relative
  pseudo-R2 and its bootstrap. Other notebooks on this dataset can import it.
