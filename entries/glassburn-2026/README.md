# Glassburn, Havener, Stangler, Marron Fernandez de Velasco & Krook-Magnuson (2026) from dandiset 001510

Tests the findings of [Glassburn et al. (2026)](https://doi.org/10.1113/jp291809) that can be tested on
[DANDI:001510](https://dandiarchive.org/dandiset/001510/0.260915.2135), which holds patch-clamp recordings of 236 cells of
the supramammillary area (SuM) and 160 image stacks of hippocampal terminals in 16 mice. The histology and tracing of Figures 1, A1
and A3 are not in it.

| Claim | Outcome |
|---|---|
| Fluorogold cells in CA1, CA2, CA3 and hilus | Blocked: data missing |
| Fluorogold cells most numerous in stratum oriens | Blocked: data missing |
| More Fluorogold cells in posterior sections | Blocked: data missing |
| SST share of the projecting cells | Blocked: data missing |
| M2R, PV and VIP rare among the projecting cells | Blocked: data missing |
| mDlx-GFP fibres dense ipsilaterally | Blocked: data missing |
| SST+ cells innervate the SuM more than NOS+ cells | Reproduced |
| Ventral SST+ cells give the densest innervation | Reproduced |
| No effect of sex | Reproduced |
| Anterior and posterior SuM alike | Reproduced |
| Innervation differs from ipsilateral to contralateral | Reproduced |
| Dorsal cells innervate the medial SuM sparsely | Reproduced (assumption) |
| Dorsal cells innervate both sides alike | Reproduced |
| Ventral SST+ cells prefer the ipsilateral SuM | Reproduced |
| Ventral NOS+ cells have no regional preference | Reproduced |
| SST and NOS overlap in the projecting cells | Blocked: data missing |
| Rebound firing more common in Tac1- cells | Partially reproduced (assumption) |
| Tac1+ and Tac1- cells have similar resting potentials | Reproduced |
| Tac1+ and Tac1- cells have similar evoked rates | Reproduced (assumption) |
| Tac1+, Tac1- and PV+ cells receive inhibition, about 20% each | Reproduced (assumption) |
| No preference for Tac1+ or Tac1- cells | Reproduced |
| Similar amplitudes in Tac1+ and Tac1- cells | Reproduced |
| Paired pulse depression in all Tac1+, Tac1- and PV+ responses | Partially reproduced (assumption) |
| PV+ cells are fast-spiking, 200 Hz on average | Reproduced (assumption) |
| Separate dorsal and ventral projecting populations | Blocked: data missing |
| Fibres to dentate gyrus and CA2 | Blocked: data missing |
| Dorsal and ventral hippocampus reach both projection groups | Reproduced (assumption) |
| Rates do not depend on the target | Reproduced |
| Bias to cells that project back to the hippocampus | Reproduced (assumption) |
| The bias is present in every scheme | Reproduced |
| Similar amplitudes in labelled and non-fluorescent cells | Reproduced |
| Labelled cells typically show paired pulse depression | Reproduced |
| Responses in anterior and posterior SuM | Blocked: metadata insufficient |
| Inward and outward currents have similar onset latencies | Not reproduced (assumption) |
| Gabazine abolishes every response | Reproduced (assumption) |
| Similar resting potentials for inward and outward responses | Reproduced |
| Latency not correlated with amplitude | Reproduced |
| A small subset of cells fires in a burst-wave pattern | Reproduced (assumption) |
| No marker predicts burst-wave firing | Blocked: data missing (NOS+ cells; the other three groups agree) |
| Burst-wave cells more common among cells projecting to vHi | Reproduced (assumption) |
| No burst-wave firing in septum-projecting cells | Blocked: data missing |
| Burst-wave cells are preferred targets | Reproduced (assumption) |
| Rebound firing does not predict input | Reproduced (assumption) |
| Rebound firing does not predict input, Tac1 cells | Reproduced |
| Similar resting potentials by projection | Reproduced |
| Similar evoked rates by projection | Reproduced (assumption) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

"(assumption)" marks an outcome that rests on a choice the paper leaves open. The attempt record, with the reasons and the
differences from the paper's method, is [`attempts/glassburn-2026-01.yaml`](../../attempts/glassburn-2026-01.yaml).

## Checks of the data

The notebook compares the metadata with the values: cells, mice and sexes per scheme against the paper's counts; the injection text
against the scheme columns; ages; units, sampling rates and sweep lengths; the size of each current step; the timing of the light
command in every sweep length; holding potentials; recordings deposited twice (none found); and the puncta counts in the workbooks against
those in the images and the stored masks. Problems found have cells tagged `finding-...`.

## Files

- `reproduce_glassburn_2026.ipynb`: the analysis. Two runs took 5 and 8 minutes, most of it streaming.
- `sum_cells.py`: loading the sessions and images, and the measures of responses, firing and puncta. Other notebooks on this
  dandiset can import it.
