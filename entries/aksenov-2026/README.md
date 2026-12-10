# Aksenov et al. (2026) from dandiset 001689

Tests the findings of [Aksenov et al. (2026)](https://doi.org/10.1016/j.neuroimage.2025.121676),
"Assessing chance in neuro-vascular interactions", on
[DANDI:001689](https://dandiarchive.org/dandiset/001689/0.251225.2239), which holds the processed
2 Hz tissue PO2, single-unit and LFP band series of the paper's 43 resting-state experiments in
awake rabbits.

| Claim | Outcome |
|---|---|
| 638 single units in 43 experiments | Reproduced |
| 15 of 43 experiments Bonferroni-correlated, against about 5 by chance (p_null 0.124) | Partially reproduced |
| 20 significant neurons, about 10% of recording time | Partially reproduced |
| Example neurons at r = 0.53 and 0.42 | Reproduced |
| The LFP band series can be named through the paper's code repository (link) | Reproduced |
| Delta band above chance (16 of 43) | Not reproduced |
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

The LFP files and the single-unit files are numbered differently: `sub-exp-k` in `PO2_LFP_NWB`
holds the recording of the k-th single-unit experiment in text order, so only experiment 1 is
filed under the same number in both folders. The band series carry no band names, and
`subject_id` names an experiment, not one of the 11 rabbits. The timestamps of single-unit
experiment 16 are wrong after 100 s. The recorded LFP counts are below Table 1's in 5 of 7
bands while the surrogate side matches it, and the log of the paper's own run shows a pattern
of correlated bands per experiment that the deposited series do not give. The attempt record, with the
reasons and the differences from the paper's method, is
[`attempts/aksenov-2026-01.yaml`](../../attempts/aksenov-2026-01.yaml).

Checks made on the data (shown in the `sanity` cells): 43 experiments and 638 units; 1200 samples
at 2 Hz in the single-unit files and 1191 from 1 s in the LFP files; one unit (a.u.) for every
series; the two copies of PO2 equal after the 1 s offset of their starting times; every file
equal to the CSVs in the paper's code repository.

- `reproduce_aksenov_2026.ipynb`: data checks and the single-unit claims at the best-fit window
  (about 50 minutes, most of it the 4300 surrogate experiments).
- `lfp_aksenov_2026.ipynb`: the LFP band claims and the link claim (about 30 minutes).
- `wb_aksenov_2026.ipynb`: single units tested in every window (about 30 minutes).
- `mua_aksenov_2026.ipynb`: the MUA model of Figure 4 (about 15 minutes).
- `seeds_aksenov_2026.ipynb`: su-bonferroni-experiments under the claim's seed and four more,
  and with the code's p-value null as a variant (about 35 minutes).
- `neurovasc.py`: loading, AAFT surrogates, the rolling correlation and Lasso, the surrogate
  p-values, the synchronization and participation indices and the MUA model, each parameter with
  its source. Other notebooks on this dandiset can import it.
