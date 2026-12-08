# Harris & Gong (2026) from dandiset 000713

Tests the findings of [Harris and Gong (2026)](https://doi.org/10.1038/s41467-026-68893-4) on
[DANDI:000713](https://dandiarchive.org/dandiset/000713/0.240702.1725), the Allen Institute Visual
Behavior Neuropixels data that the paper reuses. The session filter is applied to all 153 sessions;
the LFP and spike claims are tested on 9 of the 58 sessions it keeps.

| Claims | Outcome |
|---|---|
| Session filter keeps 53 sessions from 36 mice | Reproduced (58 and 37, layer boundaries judged per area) |
| Theta waves: negative frequency rare, bidirectional wavenumber, weaker on misses, flash propagation downward, onset order parameter, LDA decoding (four claims) | Reproduced |
| Gamma preferred phase, spike-LFP coupling in superficial layers | Reproduced |
| Spectral peaks, theta power with depth, gamma and aperiodic hierarchy, offset order parameter hierarchy, task engagement, spatiotemporal PAC, hit firing rate | Partially reproduced |
| Theta hierarchy, exponent with depth, hit-miss exponent, flash onset order parameter, gamma packet duration, width and width hierarchy, layer-wise PAC, spike preferred phase, hit-miss phase | Not reproduced |
| Inter-areal propagation (Figure 4, Supplementary Figs. 13 to 16), Supplementary Figs. 2 and 9 | Blocked: too large |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The dataset has no layer labels, so layers and depths come from the Allen CCF, and the abnormality
flags the filter uses are in an Allen table outside the NWB files. 36 probes listed with LFP have no
LFP file. Several spectral outcomes depend on which FOOOF model is fitted, which the Methods and the
paper's code give differently. The attempt record, with the reasons and the differences from the
paper's method, is [`attempts/harris-2026-01.yaml`](../../attempts/harris-2026-01.yaml).
