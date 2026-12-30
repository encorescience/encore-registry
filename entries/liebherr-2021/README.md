# Liebherr, Corcoran et al. (2021) from OpenNeuro ds003620

Tests the findings of [Liebherr, Corcoran et al. (2021)](https://doi.org/10.1038/s41598-021-01772-8) on
[ds003620, snapshot 1.1.1](https://doi.org/10.18112/openneuro.ds003620.v1.1.1): an auditory oddball task done while sitting
in a lab, walking round a sports field, and finding the way across a campus, with the deviant tones counted or ignored.

The data as deposited give the paper's numbers: 24 of the 25 claims are reproduced and one is partially reproduced. The
environment labels are wrong in seven participants, and three claims would come out differently with the labels corrected. The outcomes are judged on the
data the paper analysed. The notebook shows each result again with the problems corrected, and with the affected participants
left out.

| Claims | Outcome | With the labels corrected |
|---|---|---|
| Counts of deviants: lower in Campus, equal in Lab and Field (3) | Reproduced | Same |
| Grand average ERPs of Figure 3 (3) | Reproduced | Same |
| Task differences in the ERPs while walking (Figure 3) | Partial, resting on an assumption: the MMN is more frontal but not larger at Cz when tones are ignored | Same |
| MMN window: interaction, MMN in every cell, largest in the Lab, driven by standards (4) | Reproduced | Same |
| Counting enlarges the MMN effect in Lab and Campus relative to the Field | Reproduced | Partial: the Lab part is gone |
| P3 window: interaction, five cells, absence in Campus and Ignore, decrease, counting, deviants in Lab and Field, standards (7) | Reproduced | Same |
| Counted and ignored deviants do not differ in Campus (P3 window) | Reproduced | Not reproduced: they differ |
| Midline topography of Table S1 | Reproduced | Same |
| Gait: faster steps in Campus | Reproduced | Same under the first reading; under four of eight the difference is larger than the tolerance allows |
| Gait: more variable steps in Campus, no interaction (2) | Reproduced | Same |
| No effect of the task on gait | Reproduced with the authors' outlier rule; partial under two of eight readings | Partial under all eight readings: steps are 5.8 ms longer in Count under the first |

The gait entries use the first reading, that of the authors' code, unless they say otherwise. With the affected participants left out,
the absence of a task effect on gait holds under the first reading, and five of the eight would give a partial result.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the
paper's method.

Problems found in the dataset, each shown in a cell tagged `finding-...`:

- environment labels that do not match the accelerometer (sub-08, 20, 25, 26, 31, 32, 41);
- tone markers of sub-30 that are not from its recording, and deposited averages of it that are nearly flat;
- responses about 150 ms late in sub-01 to sub-04;
- the wrong order of environments in `participants.tsv` for eight participants (the event labels show the error in three of them);
- a log of sub-07 from another session than its EEG;
- some missing files and format problems.

Checks that passed: the number of participants, channels and observations and the rejection rates are the paper's; the
deposited window means follow from the deposited epochs (all 36 participants); tone markers and logs share a clock in 40 of 42
participants; no large file is deposited under two participants; the seated and walking segments are told apart by the accelerometer in
every participant with labels; snapshots 1.1.0 (cited by the paper) and 1.1.1 hold the same data.

The attempt record, with the numbers and the differences from the paper's method, is
[`attempts/liebherr-2021-01.yaml`](../../attempts/liebherr-2021-01.yaml).

- `reproduce_liebherr_2021.ipynb`: the analysis, about five minutes, most of it streaming the epochs and raw recordings.
- `runabout.py`: loading, marker and log alignment, movement and step times from the accelerometer, the mixed models and
  their contrasts. Other notebooks on this dataset can import it.
