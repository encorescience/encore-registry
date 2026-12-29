# Hassall, Harley, Kolling & Hunt (2022) from OpenNeuro ds004200

Tests the findings of [Hassall et al. (2022)](https://doi.org/10.1073/pnas.2214638119), who describe an EEG component that
stretches and compresses with the length of an interval. Production and perception of intervals are tested on
[OpenNeuro ds004200](https://openneuro.org/datasets/ds004200/versions/1.0.1) (20 participants), and decision making on
[OpenNeuro ds002734](https://openneuro.org/datasets/ds002734/versions/1.0.2) (18 participants), which the paper reuses. The
prediction task is in Dryad (doi:10.5061/dryad.5vb8h), whose files cannot be downloaded without an account.

| Claim | Outcome |
|---|---|
| The regression recovers simulated components that an average obscures | Reproduced |
| Produced intervals of 0.807, 1.634 and 2.319 s | Reproduced |
| Perception judgements follow the distance from the target | Reproduced |
| Conventional averages ramp differently for short, medium and long | Reproduced |
| Production: scaled component, 36 to 87% of the interval | Reproduced |
| Perception: scaled component, 42 to 100% of the interval | Partially reproduced (depends on the seed) |
| Production and perception: negative and central | Reproduced (rests on an assumption) |
| Production and perception: scalp maps distinct from the fixed components | Partially reproduced (rests on an assumption) |
| Production: the scaled component improves the fit | Reproduced |
| Perception: the scaled component improves the fit | Reproduced |
| Scaled component visible in many single participants | Reproduced |
| Activity before the response is fixed-time, before the probe scaled-time | Reproduced (rests on an assumption) |
| Production: scaling index higher for scaled-only EEG | Reproduced |
| Perception: scaling index higher for scaled-only EEG | Reproduced |
| Production and perception: original EEG is a mixture | Reproduced (rests on an assumption) |
| Production: PC1 and PC2 match the scaled waveform and its derivative | Partially reproduced |
| Production: PC1 explains 89% and PC2 4 to 5% of the variance | Not reproduced |
| Production: PC2 shifts the peak in time | Partially reproduced (rests on an assumption, depends on the seed) |
| Production: PC2 score depends on the response time | Reproduced |
| Production and perception: low variance inflation | Reproduced |
| Decision making: decision time of 763 ms | Reproduced |
| Decision making: scaled component, 36 to 55% of the interval | Reproduced |
| Decision making: the scaled component improves the fit | Reproduced |
| Decision making: scaling index higher for scaled-only EEG | Reproduced |
| Decision making: original EEG is a mixture | Partially reproduced |
| Decision making: PC2 score depends on the response time | Partially reproduced |
| Decision making: PC1 and PC2 explain 79 and 10% of the variance | Reproduced |
| Prediction task (eight claims, two of them joint with decision making) | Blocked: data unreadable |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the
paper's method.

The assumption that matters most is the span of the scaled regressor in perception. The Methods say it ends at the probe and the
code that it ends at the target time. Both are shown, and the code's is adopted where they disagree.

Checks made on ds004200, all shown in the first notebook: counts of participants, channels and trials; that EEG events and the
behaviour tables agree in time, and that the beep evokes a response at the same delay in both halves of every session; that no
recording or behaviour table is there twice; the unit and size of the signal; and that versions 1.0.0 and 1.0.1 hold the same data.
Problems found in the files have cells tagged `finding-...`.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/hassall-2022-01.yaml`](../../attempts/hassall-2022-01.yaml).

- `reproduce_hassall_2022.ipynb`: production, perception and the simulation. It takes about 12 minutes, most of it ICA, which is run
  five times per participant.
- `decision_making.ipynb`: the decision-making task, and the attempt to read the prediction data. It takes about three minutes.
- `temporal_scaling.py`: loading, the EEG preprocessing and the measures. Other notebooks on these datasets can import it.
