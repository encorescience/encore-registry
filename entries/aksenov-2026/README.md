# Aksenov et al. (2026) from dandiset 001689

Tests the findings of [Aksenov et al. (2026)](https://doi.org/10.1016/j.neuroimage.2025.121676),
"Assessing chance in neuro-vascular interactions", on
[DANDI:001689](https://dandiarchive.org/dandiset/001689/0.251225.2239), which holds the processed
2 Hz tissue PO2, single-unit and LFP band series of the paper's 43 resting-state experiments in
awake rabbits.

| Claim | Outcome |
|---|---|
| 638 single units in 43 experiments | Reproduced |
| 15 of 43 experiments Bonferroni-correlated, against about 5 by chance (p_null 0.124) | Partially reproduced (seed sensitive) |
| 20 significant neurons, about 10% of recording time | Partially reproduced |
| Example neurons at r = 0.53 and 0.42 | Reproduced |
| The LFP band series can be named through the paper's code repository (link) | Reproduced |
| Delta band above chance (16 of 43) | Not reproduced on the files as deposited; reproduced with the bands paired with their own PO2 (proposed) |
| Theta, alpha, beta, gamma 1, gamma 2 and gamma 3 not above chance (six claims) | Reproduced |
| Surrogates give Bonferroni-significant correlations in every band | Reproduced |
| About 22% of delta surrogate iterations have 5 correlated experiments | Reproduced (seed sensitive) |
| SI does not differ between best and weakest fit (Figure S4) | Reproduced |
| Mean single-unit activity does not track PO2 (Figure 3; MUA not in the dandiset) | Reproduced |
| MUA model needs 30% (50% with negative neurons) synchronized (Figure 4) | Not reproduced |
| Participating clusters predict PO2 better (Figure 5I) | Reproduced |
| The two Figure 3 examples fit better on the participating cluster | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Each LFP file except experiment 1 holds the bands of one recording and the PO2 of another: the
PO2 in `sub-exp-k` of `PO2_LFP_NWB` is that of the k-th single-unit experiment in text order (1,
10, 11, ...), while its bands go with single-unit experiment k. With the bands paired with the
PO2 of single-unit experiment k, the recorded LFP counts come close to Table 1 (delta 18 or 16
against 16, theta 8 against 8) and delta is above chance; with the files as deposited, the
recorded counts are below Table 1's in 5 of 7 bands while the surrogate side matches it. The band series carry no band names, and
`subject_id` names an experiment, not one of the 11 rabbits. The timestamps of single-unit
experiment 16 are wrong after 100 s. The attempt record, with the
reasons and the differences from the paper's method, is
[`attempts/aksenov-2026-01.yaml`](../../attempts/aksenov-2026-01.yaml).

Checks made on the data (shown in the `sanity` cells): 43 experiments and 638 units; 1200 samples
at 2 Hz in the single-unit files and 1191 from 1 s in the LFP files; one unit (a.u.) for every
series; the two copies of PO2 of one recording matching after the 1 s offset of their starting
times (r 0.99984 to 1.0); every file equal to the CSV of the same number in the paper's code
repository.

- `reproduce_aksenov_2026.ipynb`: data checks and the single-unit claims at the best-fit window
  (about 30 minutes, most of it the 4300 surrogate experiments).
- `lfp_aksenov_2026.ipynb`: the LFP band claims and the link claim (about 30 minutes).
- `wb_aksenov_2026.ipynb`: single units tested in every window (about 30 minutes).
- `mua_aksenov_2026.ipynb`: the MUA model of Figure 4 (about 15 minutes).
- `seeds_aksenov_2026.ipynb`: su-bonferroni-experiments under the claim's seed and four more,
  and with the code's p-value null as a variant (about 35 minutes).
- `neurovasc.py`: loading, AAFT surrogates, the rolling correlation and Lasso, the surrogate
  p-values, the synchronization and participation indices and the MUA model, each parameter with
  its source. Other notebooks on this dandiset can import it.
