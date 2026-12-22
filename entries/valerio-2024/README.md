# Valerio et al. (2024) from DRYAD:rn8pk0pj5

Tests the findings of [Valerio et al. (2024)](https://doi.org/10.1126/sciadv.adi7624) on their
[Dryad dataset](https://doi.org/10.5061/dryad.rn8pk0pj5) (version id 269976). It holds the values plotted in
Figures 1 to 6, one per unit except in Figure 2A (one population average per standard tone), and no recordings. A match shows that the deposited values support the paper's
statistics; it does not test how the values were computed from the recordings.

Of 46 claims, 19 are reproduced, 6 partially reproduced, 3 not reproduced and 18 blocked.

| Claims | Outcome |
|---|---|
| CSI across ages in ICC, MGV and A1, and between areas (Figure 1, six claims) | Reproduced |
| Adaptation to the standard in the first trials (Figure 2A) | Reproduced, on an assumption |
| Deviant response grows with the number of standards (Figure 2C) | Partially reproduced, on an assumption |
| Standard response is flat within a sequence (Figure 2D) | Partially reproduced, on an assumption; a change to not reproduced is proposed for a third verification round |
| Spontaneous activity and bandwidth across ages (Figure 3A, 3C) | Reproduced |
| CSI unrelated to spontaneous activity, to bandwidth, and to best frequency (Figures 3B, 3D, S3) | Not reproduced (three claims; best frequency on an assumption) |
| Coefficients of Table S1, control groups | Partially reproduced (23 of the 24 that can be computed, of 36) |
| White noise and oddball exposure (Figure 4, three claims) | Reproduced |
| Decrease in deep layers only (Figure 5D) | Reproduced |
| Exposure acts in deep layers only (Figure 5D) | Partially reproduced, on an assumption |
| Both cell types, all layers (Figure 5F) | Partially reproduced, on an assumption |
| Both cell types, deep layers (Figure 5G) | Partially reproduced |
| MGV CSI without light, wild type and PV-ChR2 (Figure S6D) | Reproduced, on an assumption |
| Silencing A1 or its layer 6 projections (Figure 6, five claims) | Reproduced, four on an assumption |
| SI values, all units, sexes, deviant adaptation, threshold, properties after exposure, A1 of PV-ChR2 mice, video (18 claims) | Blocked: data missing |

The four Figure 6 claims assume that the paper required SI above 0 with light off only. Had it required this with light on
too, one would be partially reproduced (CSI reduction at each age, Figure 6C) and three not reproduced (its size, Figure 6C;
no maturation with light, Figure 6D; layer 6 projections, Figure 6H).

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method. For spontaneous activity and bandwidth the data agree with the
paper's own Table S1, which has significant correlations that the text does not mention.

Checks made: the number of units in every group against the legends; the range of CSI; that the A1 units of Figure 5 are
those of Figures 1 and 4; that no unit is deposited twice within a group; that rows of Figure 1 match the
spontaneous activity and bandwidth rows of Figure 3 (through Table S1), and in part its best frequency rows; whether rows of
Figures 6C and 6D are the same units; and whether the paired columns of Figures 6F and 6H line up.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/valerio-2024-01.yaml`](../../attempts/valerio-2024-01.yaml).

- `reproduce_valerio_2024.ipynb`: the analysis. It takes under a minute.
- `ssa.py`: loading the files by group, the ANOVA with its pairwise comparisons, the pairing of Figures 6C and 6D, and the
  exponential fits.
