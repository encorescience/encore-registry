# Liu, Worthy & Emanuel (2026) from dandiset 001788

Tests the findings of [Liu, Worthy & Emanuel (2026)](https://doi.org/10.1113/jp290937) that can be tested on
[DANDI:001788](https://dandiarchive.org/dandiset/001788/0.260921.1942), which holds 38 Neuropixels recordings from the
primary somatosensory cortex (S1) of awake mice. Light activated one of two subtypes of touch receptor in the paw, Aβ SAI-LTMRs or Aβ
RAI-LTMRs, with synchronous or asynchronous pulse trains. The recordings from dorsal root ganglia and the histology of the
paper are not in the dandiset.

| Claim | Outcome |
|---|---|
| Stimulating the paw centre drives S1 units (273), which follow 5 Hz pulses | Partially reproduced: 332 units, 5 Hz holds |
| Share of units with a sustained response at 20 Hz, 40 Hz and to a physiological train | Partially reproduced: the last of the three |
| Share of responsive units, forepaw and hindpaw, both subtypes (four claims) | Reproduced |
| Pads per unit, forepaw: more with synchrony, fewer for SAI, no interaction (three claims) | Reproduced |
| Pads per unit, hindpaw: more with synchrony | Reproduced, changes with the random seed |
| Pads per unit, hindpaw: fewer for SAI | Reproduced |
| Synchrony raises the onset response for SAI only (two claims) | Reproduced |
| Synchrony raises the sustained response, forepaw and hindpaw (two claims) | Reproduced |
| RAI gives larger sustained responses, forepaw and hindpaw (two claims) | Reproduced |
| RAI drives stronger responses, especially with asynchronous activation | Reproduced, changes with the random seed |
| The effect of synchrony does not depend on layer, forepaw | Not reproduced |
| The effect of synchrony does not depend on layer, hindpaw | Reproduced |
| The gain at onset is larger for SAI in the model by layer | Reproduced |
| The effect of synchrony does not depend on cell type (two claims) | Reproduced |
| No effect on the hindpaw onset response | Reproduced |
| Responses vary more between units for RAI (two claims) | Reproduced |
| Asynchronous SAI activation rarely gives sustained responses | Reproduced |
| LFP: largest in layer IV, no onset difference, sustained effects (four claims) | Reproduced |
| LFP: smaller in hindpaw than in forepaw S1 | Partially reproduced |
| Figure 1: receptor recordings and skin staining (five claims) | Blocked: data missing |
| Recording sites from histology (two claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from
the paper's method.

Anyone who uses the dandiset should know that five of the six ALC files carry another session's trial times, and that the raw
AP and LFP streams of all 32 sessions run on a slower clock than the spikes and trials. The notebook shows both, and the helper
corrects them where that is possible.

Checks made on the data: counts of files, animals, units and trials against the paper; spike times sorted; the first pulse 1 s after each
trial's start; the light response at a steady latency through every pad session, so that trials and spikes share a clock; the clocks of the raw
streams against the spikes and against each other. The tools were checked against zetapy and the model tables of the paper's appendix.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/liu-2026-synchrony-01.yaml`](../../attempts/liu-2026-synchrony-01.yaml).

- `reproduce_liu_2026.ipynb`: the analysis. It takes about half an hour, most of it streaming raw data and running ZETA tests.
- `synchrony.py`: reads the files over HTTP, corrects the clocks and trial times, measures waveforms, depths and LFPs from the
  raw data, and holds the ZETA test and the mixed models. Other notebooks on this dandiset can import it.
