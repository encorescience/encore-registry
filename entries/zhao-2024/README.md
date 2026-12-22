# Zhao et al. (2024) from Dryad sxksn039m

Tests the findings of [Zhao et al. (2024)](https://doi.org/10.1038/s42003-024-06531-9) on
[doi:10.5061/dryad.sxksn039m](https://doi.org/10.5061/dryad.sxksn039m) (version id 281305). The dataset holds the values
behind each figure and not the recordings, so the entry runs the paper's statistics again on the paper's per-session
values. It does not check how those values were made from the LFP, accelerometer and video.

| Claim | Outcome |
|---|---|
| fig1bc-relabelling-likelihood | Reproduced |
| tables12-example-hmm | Reproduced |
| fig2a-same-state-highest | Reproduced |
| fig2a-states23-less-persistent | Reproduced |
| fig2-dwell-times | Not reproduced, on an assumption |
| fig2a-2to3-over-3to2 | Reproduced |
| fig2b-output-symbols | Reproduced |
| fig2b-animal-1777-lohi | Reproduced |
| fig3bcd-example-overlap | Reproduced |
| fig3e-overlap-five-sessions | Reproduced, on an assumption |
| fig3f-time-in-states | Reproduced |
| fig3f-animal-1777-less-sleep | Reproduced |
| fig4a-vp-example-spectrum | Reproduced |
| fig4bc-gamma-dmn-sites | Reproduced |
| fig4bc-gamma-v1-no-change | Reproduced |
| fig4de-high-gamma-vp-md | Reproduced |
| fig4de-high-gamma-ac-v1-no-change | Partially reproduced |
| fig4f-gc-dmn-over-v1 | Blocked, data missing |
| fig4g-gamma-gc-directions | Reproduced, on an assumption |
| fig4g-high-gamma-gc-no-difference | Reproduced |
| discussion-gc-vp-ac-bidirectional | Blocked, data missing |
| discussion-gc-md-vp-asymmetry | Reproduced, on an assumption |
| fig4h-gc-dmn-over-exploration | Reproduced |
| fig5ab-vp-example-behaviours | Reproduced |
| fig5c-gamma-quiet-eating-nest | Reproduced |
| fig5c-gamma-grooming-no-change | Reproduced |
| fig6bc-delta-sleep | Reproduced, on an assumption |
| fig6de-delta-bimodal | Reproduced |
| fig6f-high-delta-in-sleep-posture | Reproduced |
| fig7ab-md-example-cycle | Reproduced |
| fig7f-coupling-area | Reproduced |
| fig7f-coupling-strength | Reproduced, on an assumption |
| fig7g-preferred-angle-wake | Reproduced |
| fig7g-preferred-angle-sleep-no-difference | Reproduced |
| discussion-coupling-strength-sleep-similar | Not reproduced, on an assumption |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Checks made on the files: digests against Dryad's list; the same quantity in different files (Fig1B and 1C, Fig2A2B
and 3F, Fig3A and 3B to 3F, Fig4B to 4H, Fig5A5B and 5C, Fig6B to 6F, Fig7CE and 7FG), which agree except in three
places listed as findings (Fig4F against 4G, Fig3E against 3A, Fig6F against 6D); sessions that appear twice, of which
the ten files with values per session have none; and the time step of the HMM, which the epoch edges show to be 5 s.
The row order of the animals is supported for the coupling file and only in part for the Granger file. The problems
found, with the reasons for each outcome, are in
[`attempts/zhao-2024-01.yaml`](../../attempts/zhao-2024-01.yaml).

- `reproduce_zhao_2024.ipynb`: the analysis. It takes under a minute.
- `treeshrew.py`: loading the files, and the tests (Kruskal-Wallis comparisons, repeated-measures ANOVA, bimodality
  coefficient, Circular Median test, and a hidden Markov model for a trial fit on the 3 h movement extract).
