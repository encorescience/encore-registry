# Neyhart et al. (2024) from dandiset 001176

Tests the findings of [Neyhart et al. (2024)](https://doi.org/10.1016/j.celrep.2024.114808) that can
be tested on [DANDI:001176](https://dandiarchive.org/dandiset/001176/0.260610.2204), which holds 104
recordings of an acetylcholine sensor in visual, somatosensory and motor cortex of awake mice and 28
of cholinergic axons with a red acetylcholine sensor, all with running speed and most with pupil
size.

| Claim | Outcome |
|---|---|
| ACh puffs under anesthesia | Blocked (data missing) |
| ACh tracks running and pupil size (VIS) | Reproduced |
| Axons are more phasic than ACh, both track behavior | Reproduced |
| ACh rises before run onset and declines more slowly | Reproduced, on an assumption |
| Rise about 0.96 s before runs, alike in all areas | Partially reproduced |
| ACh decays more slowly in VIS than in SS or MO | Not reproduced, on an assumption |
| Rise time does not depend on run speed | Reproduced, on an assumption |
| Faster runs, larger ACh increases | Partially reproduced |
| Shortest runs, smallest ACh increases | Partially reproduced |
| Decay does not depend on speed, duration or level | Reproduced, on an assumption |
| Peak higher in SS and MO, matched by speed | Partially reproduced, on an assumption |
| Peak highest in MO, matched by duration | Partially reproduced |
| Dilations last 1.55 s, constrictions 1.75 s, 73% up to 2 s | Reproduced, on an assumption |
| ACh rises with small dilations, and before them | Reproduced |
| Coherence with the pupil in quiescence, highest below 0.1 Hz | Reproduced |
| Coherence with the pupil over full scans | Reproduced |
| Larger dilations, larger ACh increases | Reproduced, on an assumption |
| Larger dilations, shorter lag | Not reproduced, on an assumption |
| Shorter lag before dilations in VIS | Not reproduced, on an assumption |
| Size of the ACh increase differs between all areas | Reproduced, on an assumption |
| Axons change before ACh at run onset and offset | Reproduced |
| Axons start to rise 1.03 s before ACh | Not reproduced, on an assumption |
| ACh decays 4.4 times as slowly as axon activity | Partially reproduced |
| Faster runs, larger axon and ACh peaks | Reproduced, on an assumption |
| Longer runs, larger axon and ACh peaks | Partially reproduced |
| ACh peak lags the axon peak more in longer runs | Partially reproduced |
| Axons peak at 4.8% of the run, ACh at 110.4% | Reproduced, on an assumption |
| Axons lead ACh by about 200 ms at dilations | Reproduced, on an assumption |
| Larger dilations, larger axon and ACh peaks | Reproduced, on an assumption |
| ACh correlates with the pupil more than axons do | Partially reproduced |
| ACh coherent below 0.1 Hz, axons from 0.1 to 1 Hz | Reproduced |
| Axon coherence near 0.5 Hz at rest, lower frequencies with running | Partially reproduced, on an assumption |
| rACh response falls with distance from axons | Blocked (data missing) |
| Rise time the same at all distances | Blocked (data missing) |
| Example recording predicted with r 0.97 | Reproduced |
| Axon model predicts rACh, r 0.8 | Reproduced |
| Right-shifted sigmoid, instant release, slow decay | Reproduced, on an assumption |
| Deconvolved puff response | Blocked (data missing) |
| Deconvolution hardly changes timing around running | Partially reproduced, on an assumption |
| Deconvolved ACh rises and peaks sooner at dilations | Reproduced |
| Axons still precede ACh after deconvolution | Reproduced |
| Deconvolved ACh rises and peaks sooner at spikes | Partially reproduced |
| Lambda 11.3% larger over entire scans | Reproduced, on an assumption |
| LSTM reproduces training data, r 0.73 | Reproduced, on an assumption |
| Model beats pupil size (81%) and speed (98%) | Reproduced, on an assumption |
| Held-out data predicted as well as training data | Reproduced, on an assumption |
| Pupil and speed together predict best | Reproduced, on an assumption |
| Models generalize across areas | Reproduced, on an assumption |
| Axon segments respond alike | Blocked (data missing) |
| Hemodynamic dip larger with depth | Blocked (data missing) |
| Correction with the mutant sensor | Blocked (data missing) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning
and the differences from the paper's method.

Many outcomes rest on an assumption because the paper does not define several measures, such as the
time at which a signal starts to rise, and the files give no scale for the pupil. Four outcomes would
differ without five VIS files whose imaging depth is recorded as zero or negative; these are kept.
The notebook shows each result under every reading. The attempt record, with the reasons and the differences from the
paper's method, is [`attempts/neyhart-2024-01.yaml`](../../attempts/neyhart-2024-01.yaml).

Checks made on the data: counts of files, mice and areas, sampling rates, ranges of velocity and
pupil size, repeated traces between files, the paper's exclusion rules, runs outside the imaging,
the spike finder on a made-up trace, and whether fluorescence and pupil change at run onsets more
than at shifted ones (a check of the shared clock).

- `reproduce_neyhart_2024.ipynb`: the analysis. It takes about 47 minutes, most of it fitting the
  models of Figure 7.
- `ach.py`: loading and preprocessing the files, and the measures around runs, dilations and spikes,
  coherence, deconvolution and the axon model. Other notebooks on this dandiset can import it.
- `lstm.py`: the model that predicts acetylcholine from pupil size and speed.
