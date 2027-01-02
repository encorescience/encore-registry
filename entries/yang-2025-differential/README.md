# Yang et al. (2025) from OpenNeuro ds005385

Tests the findings of [Yang et al. (2025)](https://doi.org/10.3390/brainsci15060546) on
[OPENNEURO:ds005385](https://openneuro.org/datasets/ds005385/versions/1.0.3), snapshot 1.0.3, the resting EEG of the Dortmund
Vital Study. It uses the eyes-closed recordings of session 1, before and after a 2 h task block, of 203 younger (20 to 34) and
230 older (51 to 70) adults, of whom 195 and 226 have enough clean data.

| Claim | Outcome |
|---|---|
| Low-alpha power is lower after the task (mixed model) | Not reproduced |
| Low-alpha power is lower in older adults (mixed model) | Partially reproduced (assumed) |
| The low-alpha decrease is smaller in older adults (interaction) | Not reproduced |
| High-alpha power is lower in older adults (mixed model) | Reproduced |
| High-alpha power has no task effect | Reproduced |
| Age and task interact in high-alpha power in the occipital region only | Not reproduced |
| The aperiodic offset is lower in older adults (mixed model) | Reproduced |
| The offset rises after the task in the frontal region only | Not reproduced |
| Age and task do not interact in the offset | Reproduced |
| The aperiodic exponent is lower in older adults (mixed model) | Reproduced |
| The exponent is higher after the task (mixed model) | Not reproduced |
| The exponent increases more in older adults (interaction) | Not reproduced |
| The exponent steepens less in older adults (Discussion) | Reproduced |
| Low-alpha power does not differ by age (post hoc) | Not reproduced (assumed) |
| Low-alpha power falls after the task in younger adults | Not reproduced |
| Low-alpha power falls in older adults in the occipital region only | Not reproduced |
| High-alpha power is lower in older adults before and after the task | Reproduced |
| High-alpha power does not change in younger adults | Reproduced |
| High-alpha power changes in older adults in the middle region | Not reproduced |
| The offset is lower in older adults before and after the task | Reproduced |
| The offset does not change in younger adults | Reproduced (assumed) |
| The offset changes in older adults in the frontal and middle regions | Not reproduced (assumed) |
| The exponent is lower in older adults before and after the task | Reproduced |
| The exponent increases after the task in both groups | Not reproduced |
| Low-alpha wPLI decreases in younger adults | Not reproduced |
| Low-alpha wPLI changes in both directions in older adults | Partially reproduced (assumed) |
| High-alpha wPLI decreases in younger adults | Not reproduced |
| High-alpha wPLI mainly decreases in older adults | Not reproduced (assumed) |
| High-alpha wPLI is lower in older adults before the task | Reproduced |
| High-alpha wPLI does not differ by age after the task | Not reproduced |
| Task, age and interaction effects on low-alpha efficiency | Not reproduced |
| Task, age and interaction effects on high-alpha efficiency | Not reproduced |
| Low-alpha efficiency does not differ by age | Reproduced |
| Low-alpha efficiency declines in younger adults | Not reproduced |
| Low-alpha efficiency does not change in older adults | Reproduced (assumed) |
| High-alpha efficiency is lower in older adults before the task | Reproduced |
| High-alpha efficiency declines in younger adults | Not reproduced |
| High-alpha efficiency changes in older adults | Not reproduced |

"Assumed" marks an outcome that changes with a choice the paper leaves open: a method detail, the removal of ICA components, or the
participants kept. "The exponent steepens less in older adults" meets its criterion by the letter only. The exponent falls after the task
in both groups, and more in older adults, so nothing steepens.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Most age effects match the paper: older adults have lower high-alpha power, aperiodic offset, exponent, high-alpha wPLI and high-alpha
efficiency. The exceptions are low-alpha power, lower in older adults in the middle region only in the mixed model and also in one post hoc
test where the paper finds no difference, and high-alpha wPLI, which still differs by age after the task. The task effects run opposite to the
paper: in these files low-alpha power rises after the task, and the aperiodic offset and exponent fall. With pre and post exchanged, 10 of the 12
task effects of the paper's Table 1 match in direction, and roughly in size. The other two are high-alpha terms near zero. The electrode offsets support the files' labels, and the files hold no recording times that
would settle which is right.

The paper links no code and removes artifacts by eye. Fixed rules stand in for that here, and every claim is also tested
without removing ICA components, under each reading of the open method details, and with other limits on who is kept.

The ICA amplifies rounding, which differs between types of processor, so the helper fixes the code the numerical libraries use. With other code
all 38 outcomes were the same, but some p values near 0.05 crossed it. The notebook shows the effect on single recordings.

Checks made on the data: participant counts, ages and sex against the paper; sampling rate, units, reference, duration and electrode
names of each EDF file against its sidecars; the EDF scale against the 0.5 uV steps of the original recordings; flat and saturated
channels; recordings deposited twice; breaks in the recordings, from the events and from the signal; alpha with eyes closed against eyes open; and electrode offsets as a sign of recording order.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/yang-2025-differential-01.yaml`](../../attempts/yang-2025-differential-01.yaml).

- `reproduce_yang_2025_differential.ipynb`: the analysis. It takes just under an hour, most of it reading and cleaning 866 recordings. Its last cell prints the time.
- `alpha_fatigue.py`: reading the EDF files from the snapshot, cleaning, spectra, wPLI, network efficiency and the beta mixed
  model. Other notebooks on this dataset can import it.
