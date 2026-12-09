# Liu et al. (2025) from dandiset 001541

Tests the findings of [Liu et al. (2025)](https://doi.org/10.1364/boe.570754) that can be tested on
[DANDI:001541](https://dandiarchive.org/dandiset/001541/0.260921.1805). The dandiset holds the
per-pixel laser speckle contrast and the fitted fast (blood flow) and slow (tissue) dynamics of
three mice, from baseline to 48 h after a permanent or transient distal MCA occlusion. The
oblique-illumination recordings, the phantom and the OCT are not in it.

| Claim | Outcome |
|---|---|
| Figure 1: oblique against epi-illumination (five claims) | Blocked: data missing |
| Beta of 0.72 from a static phantom | Blocked: data missing |
| rho1 and 1/tau_c1 highest in pial vessels | Reproduced (assumed masks) |
| rho2 lower in vessels, 1/tau_c2 similar | Partially reproduced (assumed masks) |
| Mean rho2 0.028 in vessels and 0.038 in parenchyma | Not reproduced (assumed masks) |
| rho2 does not approach zero in vessels | Reproduced (assumed masks) |
| Permanent stroke: flow reduced over 80%, persisting to 48 h | Reproduced (assumed core box) |
| Permanent stroke: OCT core expands | Blocked: data missing |
| Permanent stroke: 1/tau_c2 falls over four-fold within 1 h | Blocked: metadata insufficient |
| Permanent stroke: slowed SSD region contracts onto the OCT core | Blocked: data missing |
| Permanent stroke: core 1/tau_c2 returns to half of baseline | Blocked: metadata insufficient |
| Transient stroke: flow reduced over 80% during occlusion | Reproduced (assumed core box) |
| Transient stroke: reduced SSD region contracts by 90 minutes | Reproduced |
| Transient stroke: vessel flow recovers by 1.5 h | Not reproduced (first entry after release) |
| Transient stroke: SSD falls after reperfusion, region gone by 5 h | Reproduced (assumed registration) |
| Transient stroke: core SSD from one half to one quarter of baseline | Not reproduced (assumed core box) |
| Transient stroke: both rates above baseline beyond 5 h | Reproduced (assumed core box) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The dandiset has two permanent-stroke mice where the paper has one, and does not say which is in
the paper; the two disagree on two claims, which are blocked. The paper's vessel masks, core boxes
and OCT outlines are not public, so masks and boxes are chosen here and the outcomes that use them
rest on that choice. The maps of different sessions are not registered; per-pixel results are given
as deposited and after registration. The attempt record, with the reasons and the differences from
the paper's method, is [`attempts/liu-2025-01.yaml`](../../attempts/liu-2025-01.yaml).

Checks made on the data: the fit maps reproduce the deposited contrast through Eqs. 2 and 3 at every
time point, which aligns the fit and contrast files and shows that `R` holds R^2 and that beta' is
each pixel's K^2 at 1 s; units and ranges of every map; time stamps of every file; registration
across sessions; that no recording is deposited twice; and which stroke each mouse had.

- `reproduce_liu_2025.ipynb`: the analysis. It takes about six minutes, most of it streaming the
  contrast files for the data check.
- `lsci.py`: loading the files, Eqs. 2 and 3, masks, the core box and registration. Other notebooks
  on this dandiset can import it.
