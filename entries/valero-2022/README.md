# Valero, Zutshi, Yoon & Buzsaki (2022) from dandiset 000568

Tests the findings of [Valero et al. (2022)](https://doi.org/10.1126/science.abm1891) that can be tested on
[DANDI:000568](https://dandiarchive.org/dandiset/000568/0.261203.0131), version 0.261203.0131. The dandiset holds
27 sessions from four CaMKIIa-Cre::Ai32 mice recorded with uLED probes in CA1. As the claims file's criteria say, the
main analysis uses the 24 sessions with pulse times and laps (mice fCamk1, fCamk3 and fCamk5); the 19 sessions of
fCamk1 and fCamk3, whose deposited cell types give the paper's 822 pyramidal cells, are shown as a variant.

| Claim | Outcome |
|---|---|
| 822 pyramidal cells in four mice, 43.3 per session | Partially reproduced (822 from two mice) |
| 20 ms pulses, 20 to 40 ms offsets, 0.3 to 0.6 s per site | Partially reproduced |
| 611 of 822 cells respond to light | Reproduced |
| Light responses decrease during SPW-Rs | Reproduced |
| SPW-R rate change against baseline rate, rho = -0.19 | Partially reproduced |
| Light gain largest at the theta trough | Not reproduced |
| 73% and 71% place cells, no difference | Not reproduced |
| Light gain higher inside the place field | Reproduced |
| In-field gain correlated with out-of-field and home-cage rates | Not reproduced |
| Place cells respond more to light in the home cage | Reproduced |
| Light unmasks fields in 69.3% of non-place cells | Reproduced, resting on an assumption |
| Light and control field locations agree | Reproduced, resting on an assumption |
| Light fields more stable than control fields | Not reproduced |
| Spatial information correlated, larger gain for unmasked fields | Reproduced |
| SPW-R cofiring follows spatial overlap for place pairs only | Partially reproduced |
| With light, the relationship appears for pairs with non-place cells | Reproduced |
| Pyramidal cells increase more than interneurons during SPW-Rs | Reproduced |
| Light intensity effects (Fig. 1J, 2F, 3D) | Blocked: data missing |
| Intracellular recordings (Fig. 1K to M) | Blocked: data missing |
| Position decoding | Not reproduced |
| Assemblies | Not reproduced |
| Replay | Partially reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

The claims file was amended on 2026-12-03, after a reader answered this attempt's questions
(`questions/valero-2022.yaml`) from the paper's supplement: cell types now come from the deposited classification,
place fields follow the supplement's rule (peak at least 3 Hz, 8.75 to 75 cm, spatial coherence above 0.7), the
later light analyses use the "high light-responsive" cells, and the criteria of the theta, interneuron, decoding,
assembly and replay claims follow the supplement. The supplement does not say how spatial coherence is computed;
it is taken on the smoothed rate map, an assumption on which the light-field claims rest (on the unsmoothed map 2.5% of the
light maps of high light-responsive non-place cells pass, and 20% of those of place cells), and on the claims header's
2.2 cm light-map bins (with the supplement's 5 cm bins fig3c is not reproduced under either reading), and every place-field claim is also shown with the other reading. The attempt record, with the reasons and the differences from the
paper's method, is [`attempts/valero-2022-02.yaml`](../../attempts/valero-2022-02.yaml).

Checks made on the data: cell and session counts against the dandiset's description, units and ranges of position
and pulses, the direction of travel on each lap against its `visited_arm`, and a shared clock for spikes, pulses,
ripples and position (responses at true against shifted times), the order of the pulse, ripple and lap tables, and
the computed theta phase against the phase the lab deposited for each pulse. Problems found: the paper's cells come from two of
the four mice, and one session with pulses has no cell types; a burst of spurious sub-millisecond pulse entries in
fCamk1 sess16; in fCamk1 sess16 the shank labelled non-stimulated is stimulated, while shank 3 has the sparse
pulses of a non-stimulated shank; about 1% of pulses overlapping the next; ripple detection thresholds that differ between sessions and
from the paper's Methods.

- `reproduce_valero_2022.ipynb`: the analysis. It takes about 30 minutes, mostly streaming the files, re-running the
  lab's light-response test, reading the LFP for theta phase and the replay shuffles.
- `valero.py`: loading, the lab's three-way light-response test, rate maps and place fields, the stratum oriens
  channel and theta phase, the single-neuron decoder and the assembly detection. Other notebooks on this dandiset can
  import it.
