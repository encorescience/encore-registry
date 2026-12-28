# Chinta & Pluta (2023) from dandiset 000301

Tests the findings of [Chinta and Pluta (2023)](https://doi.org/10.1038/s41467-023-41755-z) on
[DANDI:000301](https://dandiarchive.org/dandiset/000301/0.230806.0034): spike times of single units in
the superior colliculus of 14 mice, the movements of a tactile surface, and tracked whiskers.

| Claim | Outcome |
|---|---|
| About two-thirds of the neurons recorded in the superior colliculus respond significantly to surface movement (67 ± 6%, 578 of 873 neurons in 12 mice). | Reproduced |
| The head-fixed mice ran at 23.7 ± 1.6 cm/s (12 mice) and whisked rhythmically at 19 ± 1 Hz (10 mice). | Blocked (data missing) |
| Running mice shift the position of their whiskers to follow changes in the location of the surface. | Reproduced |
| Whisking frequency does not change with the location of the surface, for either of the two peaks of the whisk power spectrum. | Reproduced |
| Surface movement that pushes against the whiskers without gaining or losing contact with a whisker does not evoke a transient response; movements that gain or lose contact do. | Partially reproduced |
| Gaining or losing contact with a single whisker is enough to evoke a transient increase in firing rate. | Reproduced |
| Most neurons respond preferentially to gains in whisker contact (55 ± 4% of 385 neurons in 8 mice), over losses of contact and movements with no change in contact. | Reproduced |
| The transient response to external motion is significantly larger than the activity evoked by self-generated touch. | Reproduced |
| The mean transient and self-generated firing rates of 529 neurons are 10.4 ± 0.7 and 17.7 ± 1 spikes/s, as labelled in the legend of Figure 2C. | Partially reproduced |
| Trimming the whiskers abolishes nearly all responses to external motion (59 ± 4% of neurons responsive before, 6 ± 1% after). | Partially reproduced |
| Almost half of the neurons (251 of 529) raise their firing rate for both gains and losses of whisker contact; the others raise it for one and lower it for the other. | Reproduced |
| When consecutive surface movements gain contact with different whiskers, the transient response appears again with each gain, from an adapted state. | Blocked (metadata insufficient) |
| The velocity of external motion does not change the size of the transient response, but the response starts sooner when the surface moves faster. | Blocked (data missing) |
| The transient response to a gain in contact does not depend on the number of whiskers that gain contact. | Not reproduced |
| Losing contact with more whiskers at once gives a larger transient response than losing contact with fewer. | Partially reproduced |
| Neurons respond more strongly to externally generated than to self-generated gains in whisker contact. | Blocked (metadata insufficient) |
| Almost all neurons in the superior colliculus prefer externally generated over self-generated gains in whisker contact. | Blocked (metadata insufficient) |
| Firing rates before touch do not differ between externally and self-generated gains in contact. | Blocked (metadata insufficient) |
| Raw firing rates after touch, without baseline subtraction, are also higher for externally than for self-generated gains in contact. | Blocked (metadata insufficient) |
| Whisker curvature is nearly identical for externally and self-generated gains in contact, so stimulus strength does not explain the difference in response. | Blocked (metadata insufficient) |
| The angle of the whisker at touch onset is not correlated with the size of the external-GoW response, in any of four mice (R of 0.12, 0.10, 0.07 and 0.10). | Blocked (metadata insufficient) |
| Mice spent slightly less time without touch before an external than before a self-generated gain in contact, so adaptation would predict a smaller external response, the opposite of what was seen. | Blocked (metadata insufficient) |
| Running speed at touch onset differs between external and self-generated touches; the animal is already running at external touches and is starting to run at self-generated ones. | Blocked (data missing) |
| With locomotion and whisking matched, the response to an unexpected, externally generated touch is larger than to a repeated, self-generated touch of the same object. | Blocked (data missing) |
| Whisker position and curvature at touch are identical for external and self-generated touches in the matched experiment. | Blocked (data missing) |
| Neurons with a larger response to self-generated touch are more strongly modulated by external touch. | Blocked (data missing) |
| In the matched experiment the time without touch before external and self-generated touches does not differ, so sensory adaptation does not explain the larger external response. | Blocked (data missing) |
| The transient response decreases linearly with repetition of external gains in contact, across the population of transient neurons. | Reproduced |
| Activity related to self-generated touch does not decrease with repetition of the stimulus. | Reproduced |
| External gains in contact were about 1 minute apart (67 ± 5 s), too far apart for low-level sensory adaptation to explain habituation. | Reproduced |
| Whisker position during the transient response does not change notably with stimulus repetition. | Reproduced |
| Spike waveform amplitude is stable over stimulus repetitions, so loss of spikes does not explain habituation. | Blocked (data missing) |
| In the matched touch experiment, the response to external touch also decreases with repetition. | Blocked (data missing) |
| In the matched touch experiment, the slope of the self-generated response with repetition is not significantly below zero. | Blocked (data missing) |
| Population activity in one mouse classifies the surface as center, rostral or caudal with up to 99% accuracy, highest during external motion. | Reproduced |
| Before external motion starts, decoding accuracy is at chance, so activity does not predict the coming movement. | Reproduced |
| Neurons activated by self-generated touch encode surface location persistently, while neurons selective for external motion encode it equally well but only during movement. | Partially reproduced |
| Decoding from external selective neurons is best in mice where every movement gained or lost whisker contact (94 ± 5%), lower where half did (71 ± 7%) and lowest where none did (56 ± 3%); without contact changes these neurons carry almost no information about external movement. | Partially reproduced |
| Averaged across mice, self-responsive neurons carry a persistent code for surface location that outlasts the external motion. | Reproduced |
| In one recording where rostral and caudal movements gained contact with different whiskers (C3 and C1), each preferentially activated a different part of the superior colliculus, which is evidence for a map of whisker space. | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning
and the differences from the paper's method.

The files do not say which movements gained or lost whisker contact, which most claims need. It is
taken here from whisker curvature, an assumption on which 19 outcomes rest. Every other reading
that was run is shown in the notebook, and a table before the summary repeats the main results over a
range of contact thresholds. The claims on external against self-generated touch are blocked because
the files hold no touch times, two of the paper's four mice are absent, and self touches cannot be
found in one of the two present.

Checks made on the data: unit and trial counts against the paper, sorted spike times, no recording
deposited twice, units and ranges of the whisker data, the full contents of one file of each
experiment, the position and speed of the surface against the trial labels, and a common clock for
spikes, video and trials (consistent, though in five mice the whisker angle changes too little to
show it).

The attempt record, with the reasons and the differences from the method of the paper, is
[`attempts/chinta-2023-01.yaml`](../../attempts/chinta-2023-01.yaml).

- `reproduce_chinta_2023.ipynb`: the analysis. It takes 17 to 24 minutes, most of it decoding.
- `sc_touch.py`: loading the files, whisker contact, response classes, touch onsets and the decoder,
  with the source of each parameter. Other notebooks on this dandiset can import it.
