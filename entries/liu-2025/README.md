# Liu et al. (2025) from dandiset 001541

Tests the findings of [Liu et al. (2025)](https://doi.org/10.1364/boe.570754) that can be tested
on [DANDI:001541](https://dandiarchive.org/dandiset/001541/0.260921.1805). The dandiset holds, for
three mice, the speckle contrast K(T) at synthetic exposure times and the fitted fast (FSD) and
slow (SSD) speckle dynamics maps at each time point from baseline to 48 h after a permanent or
transient dMCA occlusion. The oblique-illumination recordings, the phantom recording and the OCT
maps of the paper are not in it.

| Claim | Outcome |
|---|---|
| Figure 1: oblique against epi illumination (five claims) | Blocked: data missing |
| Coherence factor beta of 0.72 from a static phantom | Blocked: data missing |
| rho1 and 1/tau_c1 highest in pial vessels | Reproduced (assumed masks) |
| rho2 lower in vessels, 1/tau_c2 similar | Partially reproduced |
| Mean rho2 0.028 in vessels and 0.038 in parenchyma | Partially reproduced (one mouse of three matches) |
| rho2 does not approach zero in most vessel pixels | Reproduced |
| Permanent stroke: blood flow reduced over 80%, for 48 h | Reproduced under one reading (assumed ROI and mouse) |
| Permanent stroke: OCT core expands | Blocked: data missing |
| Permanent stroke: 1/tau_c2 falls more than four-fold within 1 h | Reproduced (assumed ROI and mouse) |
| Permanent stroke: slowed region contracts and overlaps the OCT core | Blocked: data missing |
| Permanent stroke: core 1/tau_c2 back to about half of baseline beyond 3 h | Reproduced, close to the limit (assumed ROI and mouse) |
| Transient stroke: blood flow reduced over 80% during occlusion | Partially reproduced (only in boxes placed on the tested maps) |
| Transient stroke: reduced-SSD region contracts by 90 minutes | Reproduced |
| Transient stroke: vessel blood flow back to baseline at 1.5 h | Not reproduced |
| Transient stroke: SSD falls after reperfusion, region gone by 5 h | Partially reproduced |
| Transient stroke: core 1/tau_c2 from about 1/2 to about 1/4 of baseline | Not reproduced |
| Transient stroke: both rates above baseline beyond 5 h | Reproduced (assumed ROI) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The paper's stroke-core boxes, hand-drawn vessel masks and OCT outlines are not in the
dandiset, so the ROIs and masks are drawn here, and most outcomes rest on them. The core box is
placed where both blood flow and slow dynamics fell most during the occlusion, with boxes placed
on either rate alone and three box sizes as variants; the masks are run in three kinds at three
vessel thresholds. The notebook shows every result. The files do not
say which mouse is in which figure. sub-003 (male, 17 weeks, transient schedule) is taken as the
transient mouse and sub-001 as the permanent one; sub-002 is shown as a variant. The attempt
record, with the reasons and the differences from the paper's method, is
[`attempts/liu-2025-02.yaml`](../../attempts/liu-2025-02.yaml).

Checks made in the notebook:

- file list, subjects, time points and exposure times against the paper
- units and ranges of every map
- a refit of 25 pixels per mouse from the deposited contrast with Eqs. 2 and 3, which matches the
  deposited maps and shows that the SSD beta' is K^2 at 1 s per pixel and that `R` is the
  coefficient of determination
- which fitted map each contrast stack of sub-002 belongs to
- the registration of time points: the shift from each map alone, the correlation before and
  after, and overlays; a rigid shift aligns the maps only in part
- that the FSD and SSD maps of a time point are aligned with each other as deposited
- where the stroke-core region meets the image edge, with boxes cut by the edge as a variant
- a refit of the SSD contrast at every time point in the main core box, which shows that the
  deposited maps differ from the refit by a factor that changes with time, and the core ratios
  on the refit maps
- that sub-001 and sub-002 are different animals (their baseline vessel patterns do not match)
- that the files store no acquisition time or description for the three 1.5-h maps of sub-003
- that the time labels agree with the stroke: blood flow falls after occlusion in every mouse,
  and in sub-003 it recovers after release

No analysis uses random draws.

- `reproduce_liu_2025.ipynb`: the analysis. It takes about eleven minutes, most of it streaming
  the files and refitting grids of pixels.
- `lsci.py`: loading, the models of Eqs. 2 and 3, registration, masks and the core ROI. Other
  notebooks on this dandiset can import it.
