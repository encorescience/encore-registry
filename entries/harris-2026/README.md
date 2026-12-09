# Harris & Gong (2026) from dandiset 000713

Tests the findings of [Harris and Gong (2026)](https://doi.org/10.1038/s41467-026-68893-4) on
[DANDI:000713](https://dandiarchive.org/dandiset/000713/0.240702.1725), the Allen Institute Visual
Behavior Neuropixels data that the paper reuses. The session filter is applied to all 153 sessions;
the LFP and spike claims are tested on 9 of the 58 sessions it keeps.

| Claims | Outcome |
|---|---|
| Session filter keeps 53 sessions from 36 mice | Reproduced (58 and 37, layer boundaries judged per area) |
| Theta waves: negative frequency rare, bidirectional wavenumber, weaker on misses, flash propagation downward, onset order parameter, LDA decoding (four claims) | Reproduced |
| Exponent with depth, aperiodic hierarchy (under the code's fixed FOOOF fit only), offset theta frequency (Supplementary Fig. 2), gamma packet duration and width (under the code's computation only; the duration's SD does not match), gamma preferred phase (under the Natural_Images reading only), spike-LFP coupling in superficial layers | Reproduced |
| Spectral peaks, theta power with depth, theta hierarchy, gamma hierarchy, offset order parameter hierarchy, task engagement, layer-wise PAC, spatiotemporal PAC, hit firing rate | Partially reproduced |
| Hit-miss exponent, flash onset order parameter, functional switch (Figure 4d), packet width hierarchy, comodulograms (Supplementary Fig. 9), spike preferred phase, hit-miss phase | Not reproduced |
| Anatomical switch (Figure 4b), flash absence (Supplementary Fig. 16), band and filter variants (Supplementary Figs. 13 to 15) | Blocked: too large (the significance test needs more sessions than the time limit allows) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The dataset has no layer labels, so layers and depths come from the Allen CCF, and the abnormality
flags the filter uses are in an Allen table outside the NWB files. 36 probes listed with LFP have no
LFP file, and for 40% of cortical channels the CCF voxel at the channel's coordinate lies in another
area than its structure label, which Allen staff say is expected, as the labels come from each mouse's
retinotopic map. Several spectral outcomes depend on which FOOOF model is fitted, which
the Methods and the paper's code give differently; each Figure 2 claim follows the fit under which it holds
best, and no single fit reproduces the figure, and the packet widths match the paper only as the
paper's code computes them, counting a time point with no packet at the probe's full extent. The attempt record, with the reasons and the differences from the
paper's method, is [`attempts/harris-2026-01.yaml`](../../attempts/harris-2026-01.yaml).
