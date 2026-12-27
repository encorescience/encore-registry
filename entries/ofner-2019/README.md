# Ofner et al. (2019) from Zenodo record 2222268

Tests the findings of [Ofner et al. (2019)](https://doi.org/10.1038/s41598-019-43594-9) on [ZENODO:2222268](https://zenodo.org/records/2222268), which holds the EEG of 10 persons with
cervical spinal cord injury who attempted or executed five arm and hand movements, and two online sessions of one of them (P09).

| Claim | Outcome |
|---|---|
| Five movements classified with a peak of 45.3%, 1.1 s after the cue (`fig2a-five-class-accuracy`) | Partially reproduced, on an assumption, depends on the seed |
| Peak accuracy and latency of each participant (`table2-individual-peaks`) | Partially reproduced, on an assumption |
| All classes told apart, with more confusion between movements of common joints (`fig2b-confusion-common-joints`) | Partially reproduced, on an assumption, depends on the seed |
| Accuracy grows with the feature window and saturates above 1 s (`figs2d-window-length`) | Reproduced, on an assumption |
| Accuracy above the significance level before the cue (`fig2a-accuracy-before-cue`) | Reproduced, on an assumption |
| Significant accuracy at both Cz peaks (`accuracy-at-both-cz-peaks`) | Reproduced, on an assumption |
| Three hand classes at 53.0% without active hand movement (`fig3a-subset-three-class-accuracy`) | Reproduced, on an assumption |
| All three hand classes told apart in the subset (`fig3b-subset-confusion`) | Reproduced, on an assumption |
| Positive peak on Cz 500 ms after the cue, then a negative peak around 1 s (`fig2e-cz-peaks`) | Partially reproduced, on an assumption |
| Amplitudes and latencies of the two peaks per class (`table3-peak-values`) | Partially reproduced, on an assumption |
| Class affects the amplitude of both peaks (`friedman-peak-amplitude`) | Partially reproduced, on an assumption |
| Class affects the latency of both peaks (`friedman-peak-latency`) | Partially reproduced, on an assumption |
| The subset has the same two peaks on Cz (`fig3d-subset-cz-similar`) | Reproduced, on an assumption |
| Class differences are largest over the central motor cortex around 1 s (`fig2c-difference-topoplots-central`) | Reproduced, on an assumption |
| Only the time of the negative peak has significant differences (`fig2c-only-negative-peak-significant`) | Reproduced, on an assumption, depends on the seed |
| No apparent lateralization of the class differences (`fig2c-no-lateralization`) | Reproduced, on an assumption |
| Central differences in the subset, with occipital involvement around 1.5 s (`fig3c-subset-topoplots`) | Partially reproduced, on an assumption |
| Smaller positive peak in the training paradigm (`fig4c-training-cue-positivity-reduced`) | Reproduced |
| The two training sessions differ, with a second negativity in session 2 only (`fig4c-training-sessions-differ`) | Reproduced |
| Online accuracy of 68.4% for hand open against palmar grasp (`table4-online-accuracy`) | Reproduced |
| Detections and reported attempts of the online test (`table4-online-detection`) | Reproduced, on an assumption |
| Best reporting offset of 2.2 s and 4.2 s (`figs1ab-reporting-offset`) | Reproduced |
| Best training accuracy at 1.875 s and 1.625 s after the go cue (`online-training-latency`) | Partially reproduced, on an assumption, depends on the seed |
| Pre, movement and post classes peak in sequence, 500 ms apart (`figs1cd-classifier-sequence`) | Reproduced, on an assumption |
| MRCP at the true positives, larger than in training (`fig4d-test-mrcp`) | Reproduced |
| Broad central negativity, then a lateralized positivity, at the classifier's lags (`fig6-test-topoplots`) | Partially reproduced, on an assumption |

Of 26 claims, 16 are reproduced and 10 partially reproduced. None is blocked.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

The paper removed noisy channels and artefact components by eye and does not list them. They were chosen again here, the components with ICLabel, and most outcomes on the offline study rest on
that assumption. Two other choices are run beside it for every offline claim. In the online data, which have no ICA, noisy channels were removed by a rule. The detections made during the online sessions are stored in the files and are used as they are.

Checks made on the data: counts of participants, runs, trials and classes, the time of the cue in every trial, the sampling rate, channel lists, runs deposited twice, the reported attempts of the online
test, the class codes of the detections, noisy channels, the convergence of the ICA, and the timing of the signals against the trial tables.

The attempt record, with the reasons and the differences from the paper's method, is [`attempts/ofner-2019-01.yaml`](../../attempts/ofner-2019-01.yaml).

- `reproduce_ofner_2019.ipynb`: the analysis. It takes about 55 minutes, about 25 of them to stream 2.8 GB and clean the signals.
- `ofner.py`: reading GDF files from the record, the preprocessing, the shrinkage LDA, the topoplots with their permutation test, and the scoring of the online detections. Other notebooks on this dataset can import it.
