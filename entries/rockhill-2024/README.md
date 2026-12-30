# Rockhill et al. (2024) from OpenNeuro ds005415

Tests the findings of [Rockhill et al. (2024)](https://doi.org/10.1371/journal.pone.0313155) on
[OPENNEURO:ds005415](https://openneuro.org/datasets/ds005415/versions/1.0.0), snapshot 1.0.0:
depth electrode (sEEG) recordings of 13 participants who saw or heard numbers as Arabic numerals,
dots, spoken numbers and beeps. One recording is truncated, so 12 participants are analysed.

| Claim | Outcome |
|---|---|
| Counts of significant contacts per format (Figure 3) | Not reproduced |
| Mean accuracy above chance in every format | Reproduced |
| 74 contacts significant for all four formats | Not reproduced |
| All formats: left parietal and lingual cortex highest | Not reproduced |
| All formats: parietal cortex on both sides, left inferior parietal | Not reproduced |
| All formats: areas of the three best contacts | Not reproduced |
| All formats: frontal, parietal and temporal contacts | Reproduced |
| Beeps: superior temporal and right inferior parietal cortex | Reproduced |
| Beeps and spoken: left putamen best subcortical area | Not reproduced |
| Spoken: putamen similar to superior temporal cortex | Not reproduced |
| Beeps: areas of the three best contacts | Not reproduced |
| Beeps: spectral features | Partially reproduced |
| Spoken: superior temporal cortex best | Partially reproduced |
| Spoken: three best contacts in left superior temporal cortex | Reproduced |
| Spoken: spectral features | Reproduced |
| Arabic: frontal, left parietal and inferior temporal areas | Reproduced |
| Arabic: areas of the three best contacts | Partially reproduced |
| Arabic: spectral features | Reproduced |
| Dots: left parietal cortex best | Partially reproduced |
| Dots: frontal cortex | Reproduced |
| Dots: right parietal lower than left | Reproduced |
| Dots: areas of the three best contacts | Partially reproduced |
| Dots: spectral features | Reproduced |
| Theta to beta well represented in every format | Reproduced |
| Auditory formats: high-frequency increases | Reproduced |
| Direction of theta and beta changes | Not reproduced |
| High-frequency increases go with the highest accuracy | Reproduced |
| Features below 30 Hz go with accuracy above chance | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The event times in the files need correcting before use. In 11 of the 12 readable recordings
they are 10 to 488 s away from the recording's clock, in seven participants the event called
fixation is the stimulus, and in sub-84 events and behaviour are one trial out of step.
`numbers_seeg.py` makes the corrections, and the notebook shows each problem in a cell of its own.

Many outcomes rest on details the paper leaves open, and several change with the reading. The
notebook shows each reading, and its section 4 sets side by side what every outcome would be under the
other readings, without each participant, and without the contacts that the paper's code lists as
epileptogenic. Time zero of the sounds is their end, as the paper's Results and
code have it; a reader confirmed this ([`questions/rockhill-2024.yaml`](../../questions/rockhill-2024.yaml)),
and the sounds' onset is shown as a variant. The attempt record, with the reasons and the differences from the
paper's method, is [`attempts/rockhill-2024-01.yaml`](../../attempts/rockhill-2024-01.yaml).

Checks made on the data: recordings deposited twice (none), length of each recording against its
header, event times against the photodiode (also trial by trial) and the response of auditory cortex, order of events
and behaviour rows, sampling rates and units, channel names against the header, contact counts
against the paper (2,567, as in its Results), trials per format, and trial amplitudes against the
rejection threshold.

- `reproduce_rockhill_2024.ipynb`: the analysis. It takes about 50 minutes, most of it the
  classification of every contact.
  On another processor, counts of significant contacts can differ by one or two, through rounding.
- `numbers_seeg.py`: streaming the files, correcting the event times, spectrograms, the
  classifier, cluster tests and contact labels. Other notebooks on this dataset can import it.
- `claim_tests.py`: the criterion of each claim under each reading and seed.
