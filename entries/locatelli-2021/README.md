# Locatelli, Soda et al. (2021) from EBRAINS JNFA-HDP

Tests the findings of [Locatelli, Soda et al. (2021)](https://doi.org/10.1523/JNEUROSCI.3013-19.2020)
that can be tested on [EBRAINS JNFA-HDP](https://doi.org/10.25493/JNFA-HDP) (v1). The dataset holds
voltage-clamp recordings of 10 cerebellar Golgi cells from 7 mice: a test-step ("IV") protocol and
mossy fibre EPSCs evoked at 0.1 Hz. The paper's plasticity experiments (TBS in current clamp, drug
perfusions, Ca2+ imaging) and its morphology are not in it.

| Claim | Outcome |
|---|---|
| Passive properties, tau_vc 246.4 us and Rin 176.7 MOhm | Not reproduced (on the IV files; an assumption) |
| sEPSC rate of 3.4 Hz and the Poisson p(1) of 0.04 | Not reproduced (3.02 Hz on 3 cells; rests on the detector settings, and the miss is within the detector's undercount) |
| Isolated m-EPSC latency peak at 2.03 ms | Blocked: no eligible cell of the class |
| Multimodal latencies, first peak at 2.04 ms and later peaks | Not reproduced |
| Isolated d-EPSC latency peaks | Blocked: no eligible cell of the class |
| Resting potential and firing, morphology | Blocked: data missing |
| Plasticity, Ca2+ imaging and Vhold (Figures 2 to 7, Table 1; 23 claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Six IV cells and three EPSC cells pass the paper's basal-current rule, against the paper's 119
cells, so the tested claims rest on small samples. The attempt record, with the reasons and the
differences from the paper's method, is
[`attempts/locatelli-2021-01.yaml`](../../attempts/locatelli-2021-01.yaml).

Checks made on the data: the units and ranges of the current; the -70 mV holding of the EPSC
protocol; the stimulus artefact and the test step against the protocol's epochs; evoked events
against a window shifted by 100 ms; duplicated recordings (none); and the dataset's versions (the
DOI resolves to v1 and its Knowledge Graph record names no other version, a weak check, as a
version's record need not list its siblings).

- `reproduce_locatelli_2021.ipynb`: the analysis. It takes about three minutes, of which streaming
  the files from the EBRAINS data proxy takes under one.
- `golgi.py`: reading ABF files from the data proxy into memory, the passive measures,
  threshold-above-baseline event detectors (one for spontaneous events, checked on white noise and
  on synthetic events added to the recordings; one for evoked events, checked on white noise, where
  it counts noise at 3 SD, and against a window shifted away from the stimulus), and the Gaussian fits
  of latency histograms. Other
  notebooks on this dataset can import it.
