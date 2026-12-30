# Grootswagers, Robinson, Shatek & Carlson (2024) from ds004357

Tests the findings of [Grootswagers et al. (2024)](https://doi.org/10.1371/journal.pcbi.1011760) on
[OpenNeuro ds004357](https://openneuro.org/datasets/ds004357/versions/1.0.1), snapshot 1.0.1: EEG of 16
people viewing streams of 256 gratings at 6.67 and 20 Hz. Everything is computed from the raw recordings.

| Claims | Outcome |
|---|---|
| Decoding of orientation, spatial frequency, colour and contrast: onsets, peaks, their order, both rates, sensors, double peak, duration, single participants (13) | Reproduced; the duration under one of three readings, whose threshold is the registry's |
| Two stages in the time generalisation | Reproduced under the more lenient of two readings; weak for orientation |
| Interactions between features (7) | Reproduced; one of them, no variation with orientation, holds for the data as recorded and not with the average reference of the deposited epochs |
| Conjunctions of features: which are decoded, onsets, peaks, order, duration (8) | Reproduced |
| Feature models are orthogonal | Reproduced |
| Behaviour against the feature models (data in the paper's repository) | Reproduced |
| Neural dissimilarity against behaviour: timing and duration (2, with the repository's data) | Reproduced |

Found about the dataset: the event table of sub-02 lists the wrong sequences, so its labels are wrong for
the recording; the deposited epochs of sub-07 to sub-16 have an average reference that nothing documents, and are not the
ones behind the paper's published results;
and the EEG sidecar gives a wrong channel count and reference.

Checks made that passed: marker times against the stimulus log, stimulus levels and counts in every
recording, sampling rate, channel names, participants, the preprocessing against the authors' epochs, and the
decoding against the authors' published results for each participant.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/grootswagers-2024-01.yaml`](../../attempts/grootswagers-2024-01.yaml).

- `reproduce_decoding.ipynb`: Figures 2 to 5 and Table 1.
- `reproduce_similarity.ipynb`: Figure 6 and the behaviour row of Table 1.
- `features_eeg.py`: streaming, preprocessing, classifiers and Bayes factors. Other notebooks on this
  dataset can import it. `load_events` gives the right event rows for sub-02.
