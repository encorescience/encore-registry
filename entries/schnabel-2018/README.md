# Schnabel et al. (2018) from EBRAINS NHHM-1S5

Tests the findings of [Schnabel et al. (2018)](https://doi.org/10.1038/s41598-018-36087-8) that can
be tested on [EBRAINS 10.25493/NHHM-1S5](https://search.kg.ebrains.eu/instances/476f9d47-d7b4-4ee0-a0a1-3ec075a10069)
(v1), which holds the multi-unit activity, LFP and single units of 29 laminar penetrations in V1 of
four awake mice, with the authors' MATLAB code. The behavioural experiments (Figure 1) and the
receptive field mapping (Figure 3D) are not in it.

| Claim | Outcome |
|---|---|
| Behaviour: learning, transfer, size, position and phase generalization (seven claims) | Blocked: data missing |
| Receptive field size and centring on the figure | Blocked: data missing |
| Example L2/3 site: late edge > figure > ground, similar early responses, delayed hole response | Not reproduced |
| Figure > background in the late window, not early | Partially reproduced |
| Edge > background in the late window, not early | Partially reproduced |
| Mean late d' of MUA sites, 0.79 (edge) and 0.31 (figure) | Not reproduced |
| Delayed MUA response to the grey hole | Reproduced |
| Visual response (52 ms) precedes edge (70 ms) and figure (72 ms) modulation | Reproduced |
| Edge and figure modulation have the same latency | Reproduced |
| Single units: no early figure effect, small early edge effect, late edge and figure effects | Reproduced |
| Single units: delayed hole response in 25 of 59 units | Reproduced |
| Background response sustained most in the deep layers | Reproduced |
| Figure-ground modulation weaker in L5 than in L2/3 and L4 | Partially reproduced |
| Edge-ground modulation stronger in L2/3 and L4 than in L5 and L6, weaker in L6 than L5 | Partially reproduced |
| Hole response weaker in L2/3 than in the other layers | Reproduced |
| CSD: early sink in L2/3 and L4, then L5 | Reproduced |
| CSD: extra L2/3 sink for figure and edge from about 70 ms, with an L5 source | Reproduced |
| CSD: hole response starts with an L5 sink, then an L2/3 sink moving down | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning
and the differences from the paper's method.

The outcomes for the laminar figure-ground and edge modulation (partial) and for d' (not
reproduced) come from the claims file's readings of the Methods (per-channel SNR of 2, channels
averaged per layer, d' per recording site). The authors' code deposited with the data departs from
the Methods in places (SNR threshold 3, d' on layer averages, an interpolated depth grid, missing
layers filled with the mean) and, run as a variant, gives the paper's statistics for those two
laminar claims and its d' values; for the hole response by layer it gives L2/3 against L4 at
p = 0.05. The two partial outcomes of Figure 3B have another source: the early-window effects the
paper reports as absent are present under every reading, and for the edge under the authors' code
too (p = 0.0033), so their cause is not known. The attempt record, with the reasons and the differences from the
paper's method, is [`attempts/schnabel-2018-01.yaml`](../../attempts/schnabel-2018-01.yaml).

Checks made on the data: counts of penetrations, conditions and single units against the paper;
the depth alignment against the CSD sink; stimulus onset against an edge-minus-background contrast
and a shuffled control; duplicate penetrations and sorted clusters; the stored averages against
the stored trials (they match after an undocumented moving average of about 11 samples); the
variables of the FG and UnitData files (no receptive field data); sampling rate and time base.

- `reproduce_schnabel_2018.ipynb`: the analysis. It takes about 13 minutes, most of it the
  latency bootstraps.
- `fg.py`: streaming the files, the per-penetration reductions, SNR and normalization, layers,
  d', the latency fit of the authors' code, the CSD and the cluster test, and the single-unit
  measures. Other notebooks on this dataset can import it.
