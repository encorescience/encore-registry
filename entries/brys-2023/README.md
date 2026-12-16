# Brys et al. (2023) from EBRAINS MV16-7TC

Tests the findings of [Brys et al. (2023)](https://doi.org/10.1038/s42003-023-05093-6) on
[EBRAINS MV16-7TC](https://doi.org/10.25493/MV16-7TC), version v1, which holds the LFPs and spike
times of 9 rats recorded 35 to 5 min before and 30 to 60 min after LSD, DOI, ketamine, PCP or
amphetamine. The files are streamed from the EBRAINS data proxy.

| Claim | Outcome |
|---|---|
| Behaviour (Figure 1, four claims) | Blocked: data missing |
| Fractions of inhibited and excited units per drug class | Not reproduced |
| 5-HT2A agonists inhibit units in each structure | Partially reproduced |
| NMDA antagonists excite INs and inhibit PCs in most structures | Reproduced (assumption) |
| Only integrative thalamus differs between psychedelics and amphetamine | Not reproduced |
| Bhattacharyya distances between drug classes | Not reproduced (assumption) |
| 5-HT2A and NMDA drugs increase HFOs, amphetamine does not | Reproduced (assumption) |
| Amphetamine increases gamma | Not reproduced |
| No difference in HFO detection between the four psychedelics | Not reproduced |
| Identical HFO prevalence pattern for 5-HT2A and NMDA | Partially reproduced (assumption) |
| HFOs in vStr, mPFC, OFC and OC | Not reproduced |
| HFO frequency lower with 5-HT2A agonists (127 against 143 Hz) | Reproduced |
| HFO frequency similar across structures at the same time | Reproduced |
| 37% of units entrained to HFOs | Not reproduced |
| Preferred phase about 2 rad before the trough | Not reproduced |
| Entrainment strength rises 17% | Partially reproduced |
| Entrainment strength similar for 5-HT2A and NMDA | Reproduced |
| vStr and TAA principal cells most entrained | Not reproduced |
| HFO spindles of about 50 ms | Not reproduced |
| Amplitude correlation within against between structures | Not reproduced |
| Strong amplitude correlation among OC, vStr, OFC and mPFC | Not reproduced |
| Near-zero phase lag between electrodes | Partially reproduced |
| About 2% of intrastructural pairs phase-inverted | Not reproduced |
| Small phase lags relative to the olfactory bulb | Reproduced (assumption) |
| Granger peak moves from gamma to the HFO band | Not reproduced |
| HFO-band Granger causality rises 97% | Partially reproduced |
| Granger causality strongest from vStr to mPFC | Partially reproduced |
| HFO network of OB, OC, vStr, OFC and mPFC | Not reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The paper's analysis code is not public, and the text available to the attempt lacks the
equations of the HFO detector, so the detector follows the claims file's readings. To keep the run
time near 30 minutes per notebook, the LFP analyses use up to four wires per structure and
hemisphere and a reduced IRASA. The attempt record, with the reasons and the differences from the
paper's method, is [`attempts/brys-2023-01.yaml`](../../attempts/brys-2023-01.yaml).

Checks made on the data: counts of animals, sessions, units and LFP files against the paper and
the data descriptor; treatments against the paper's Table S5; the time axes, sampling rates and
lengths of the LFP files; the ranges of spike times; duplicate spike trains (none); and the clock
shared by spikes and LFPs, by spike entrainment with shifted spikes. The dataset holds no behaviour
data, has no LFP files for 9 sessions (4 of them in the paper), holds 5 amphetamine sessions the
paper does not list, and 354 units where the paper reports 365.

- `reproduce_brys_2023.ipynb`: data checks, firing rates (Figure 2) and HFO detection (Figure 3,
  Figure 5d). About 31 minutes, most of it the HFO pass over about 4,900 LFP files.
- `reproduce_brys_2023_coupling.ipynb`: spike entrainment and HFO phase, amplitude and Granger
  coupling (Figures 4 and 5). About 18 minutes.
- `brys.py`: loading, firing-rate measures, the HFO detector and the coupling measures. Other
  notebooks on this dataset can import it.
