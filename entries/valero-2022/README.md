# Valero, Zutshi, Yoon & Buzsaki (2022) from dandiset 000568

Tests the findings of [Valero et al. (2022)](https://doi.org/10.1126/science.abm1891) that can be tested on
[DANDI:000568](https://dandiarchive.org/dandiset/000568/0.261203.0131), version 0.261203.0131. The dandiset holds
27 sessions from four CaMKIIa-Cre::Ai32 mice recorded with uLED probes in CA1. The main analysis uses the 19 sessions
of mice fCamk1 and fCamk3, whose deposited cell types give the paper's 822 pyramidal cells.

| Claim | Outcome |
|---|---|
| 822 pyramidal cells in four mice, 43.3 per session | Partially reproduced (822 from two mice) |
| 20 ms pulses, 20 to 40 ms offsets, 0.3 to 0.6 s per site | Partially reproduced |
| 611 of 822 cells respond to light | Reproduced |
| Light responses decrease during SPW-Rs | Reproduced |
| SPW-R rate change against baseline rate, rho = -0.19 | Partially reproduced |
| Light gain largest at the theta trough | Not reproduced |
| 73% and 71% place cells, no difference | Partially reproduced |
| Light gain higher inside the place field | Reproduced |
| In-field gain correlated with out-of-field and home-cage rates | Not reproduced |
| Place cells respond more to light in the home cage | Reproduced |
| Light unmasks fields in 69.3% of non-place cells | Reproduced |
| Light and control field locations agree | Reproduced |
| Light fields more stable than control fields | Not reproduced |
| Spatial information correlated, larger gain for unmasked fields | Reproduced |
| SPW-R cofiring follows spatial overlap for place pairs only | Partially reproduced |
| With light, the relationship appears for pairs with non-place cells | Reproduced |
| Pyramidal cells increase more than interneurons during SPW-Rs | Reproduced, resting on an assumption |
| Light intensity effects (Fig. 1J, 2F, 3D) | Blocked: data missing |
| Intracellular recordings (Fig. 1K to M) | Blocked: data missing |
| Position decoding | Not reproduced, resting on an assumption |
| Assemblies | Partially reproduced, resting on an assumption |
| Replay | Partially reproduced, resting on an assumption |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

The claims file was written without the paper's supplement and when the dandiset held pulse times in two sessions
and no cell types; the methods it lacks are taken from the supplement, now under `paper/`, and the places where its
choices differ from the supplement are asked of a reader in `questions/valero-2022.yaml`. The attempt record, with
the reasons and the differences from the paper's method, is
[`attempts/valero-2022-02.yaml`](../../attempts/valero-2022-02.yaml).

Checks made on the data: cell and session counts against the dandiset's description, units and ranges of position
and pulses, the direction of travel on each lap against its `visited_arm`, and a shared clock for spikes, pulses,
ripples and position (responses at true against shifted times). Problems found: the paper's cells come from two of
the four mice; a burst of spurious sub-millisecond pulse entries in fCamk1 sess16; about 1% of pulses overlapping the
next; ripple detection thresholds that differ between sessions and from the paper's Methods.

- `reproduce_valero_2022.ipynb`: the analysis. It takes about 27 minutes, mostly streaming the files, re-running the
  lab's light-response test and reading the LFP for theta phase.
- `valero.py`: loading, the lab's three-way light-response test, rate maps and place fields, theta phase, the
  single-neuron decoder and the assembly detection. Other notebooks on this dandiset can import it.
