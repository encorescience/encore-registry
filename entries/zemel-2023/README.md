# Zemel, Nevue, Tavares, Dagostin, Lovell, Jin, Mello & von Gersdorff (2023) from Dryad 1zcrjdfvs

Tests the findings of [Zemel et al. (2023)](https://doi.org/10.7554/elife.81992) on
[Dryad doi:10.5061/dryad.1zcrjdfvs](https://doi.org/10.5061/dryad.1zcrjdfvs), version 245933. The
dataset is one workbook with a sheet per figure panel and one for Table 1: per-cell summary values
(half-widths, rates, spike counts per current step, potassium currents), per-segment and per-spine
morphology values, and one pooled row per gene for the in situ hybridization.

| Claim | Outcome |
|---|---|
| Morphology: soma area, Sholl analysis, spine density, ShuTu segment densities (Figure 1, Fig. 1 supplement 1C) | Reproduced |
| Spine area distributions (KS test) | Partially reproduced: D is 0.249, not 0.19 |
| Spine density profile is unimodal | Reproduced, resting on an assumption about what counts as a second peak |
| ShuTu surface areas and volumes | Blocked: data missing |
| Surface area from capacitance | Reproduced (the ShuTu comparison not tested) |
| Passive properties (Table 1) | Not reproduced: two deposited 40 C input resistances are ten times their value |
| Half-width, repolarization and depolarization rates, spontaneous rate (Table 1, Figure 2) | Reproduced |
| Threshold, amplitude, peak and AHP similar | Partially reproduced: the AHP differs, as in Table 1 |
| Evoked firing and temperature (Figure 3) | Reproduced; instantaneous and steady-state frequencies blocked |
| TEA and 4-AP on spikes and evoked firing (Figures 4 and 5, supplements) | Reproduced |
| Other blockers on evoked firing | Partially reproduced: the mean iberiotoxin change is driven by one cell |
| Potassium currents (Figure 6) | Reproduced |
| In situ hybridization (Figure 7, three claims) | Blocked: no per-bird values |
| Zebra finch KCNC3 and Kv3.1b identities (NCBI RefSeq) | Reproduced |
| KCNC1L paralog across genomes | Blocked: not runnable |
| AUT5 (Figure 8) | Reproduced for half-width, repolarization and spike counts; peak, threshold and AHP blocked |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning
and the differences from the paper's method.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/zemel-2023-01.yaml`](../../attempts/zemel-2023-01.yaml).

Checks made on the data: the staged files against Dryad's sizes and SHA-256 digests; the units and
ranges of every Table 1 variable; the Fig. 2 sheets and the 0 pA spike counts against Table 1;
capacitance against tau / Rin in every cell; every numeric column of every sheet against every
other, for data deposited twice; the ratio sheets of Figure 4 against the before/after sheets; and
the group sizes against the paper's.

- `reproduce_zemel_2023.ipynb`: the analysis. It runs in under a minute, most of it reading the
  workbook and fetching 15 protein sequences from NCBI.
- `zemel.py`: reading the workbook, the statistics (Student's and paired t-tests, Mann-Whitney,
  ordinary and repeated measures ANOVAs with the Greenhouse-Geisser correction), and the protein
  alignments. Other notebooks on this dataset can import it.

The workbook is read from `/tmp/dryad/1zcrjdfvs/245933/`, where it is staged before a run (Dryad
downloads need a token; see docs/archives/dryad.md).
