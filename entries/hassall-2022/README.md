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
| Perception: scaled component, 42 to 100% of the interval | Partially reproduced (borderline, depends on the seed) |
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
| Production: PC2 shifts the peak in time | Partially reproduced (borderline, rests on an assumption, depends on the seed) |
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
code that it ends at the target time. Both are shown, and the code's is adopted where they disagree, because only it gives the variance
inflation of the paper's SI Fig. 9. The first notebook shows the comparison.

What the reproduced outcomes do and do not show:

- The better fit of the model with a scaled component is measured on the data used for the fit. The same test also favours that model
  on surrogate EEG without a scaled component, and on held-out contiguous data it is not better. These outcomes follow the paper's test
  and are not evidence for a scaled component. In decision making the scaling index, too, is higher for scaled-only EEG in most surrogates.
- The variances of SI Table 5 for production, not reproduced with the regression the Methods describe, come out within tolerance when the
  regression has no penalty and all 32 channels enter the PCA, as in the paper's code. With the other two sets of electrodes they do not, and
  the amplitudes of SI Fig. 4 are not matched, so the penalty is a plausible cause and not a proven one. Without a penalty the claim that
  PC2 shifts the peak would be reproduced, and the one on the shapes of PC1 and PC2 would stay partial.
- The ICA of sub-11 and sub-12 was trained on few epochs. Without them the production cluster, the distinct scalp maps and the scaling
  index in perception would get a lower outcome.

Checks made on ds004200, all shown in the first notebook: counts of participants, channels and trials; that EEG events and the
behaviour tables agree in time, and that the beep evokes a response at the same delay, within 10 ms, in both halves of every session
(except sub-05 in production, 110 and 50 ms, where the second peak is less clear); that no
recording or behaviour table is there twice; the unit and size of the signal; and that versions 1.0.0 and 1.0.1 hold the same data.
Problems found in the files have cells tagged `finding-...`.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/hassall-2022-01.yaml`](../../attempts/hassall-2022-01.yaml).

- `reproduce_hassall_2022.ipynb`: production, perception and the simulation. It takes about 15 minutes, most of it ICA, which is run
  five times per participant, and the checks on surrogate EEG.
- `decision_making.ipynb`: the decision-making task, and the attempt to read the prediction data. It takes about four minutes.
- `temporal_scaling.py`: loading, the EEG preprocessing and the measures. Other notebooks on these datasets can import it.
