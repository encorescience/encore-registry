# Nwakamma et al. (2024) from OPENNEURO:ds003522

Tests the findings of [Nwakamma et al. (2024)](https://doi.org/10.1089/neur.2024.0004) on
[OPENNEURO:ds003522](https://openneuro.org/datasets/ds003522/versions/1.1.0), snapshot 1.1.0: resting EEG
with eyes closed in 44 people with a recent mild traumatic brain injury (mTBI) and 26 controls, and
executive function scores of 58 and 32. The paper has 56 and 32 for both.

| Claim | Outcome |
|---|---|
| table1-cohort-matched | reproduced |
| table1-education-differs | reproduced |
| supptable1-preprocessing-quality | reproduced |
| suppfig1-model-fit | reproduced (assumption) |
| aperiodic-whole-brain-no-difference | reproduced |
| aperiodic-fp-no-difference | reproduced |
| peak-counts | not reproduced (assumption) |
| group-peaks-alpha-beta1 | reproduced |
| table2-whole-brain-periodic-no-difference | not reproduced (assumption) |
| fig2-fp-alpha-frequency-slower | reproduced (assumption) |
| table2-fp-other-periodic-no-difference | reproduced |
| suppfig3-frontal-electrodes-drive | not reproduced (assumption) |
| alpha-slowing-outside-canonical-band | reproduced |
| supp-theta-power-increased | reproduced |
| supp-fp-beta1-power-decreased | partially reproduced |
| supp-other-relative-power-no-difference | reproduced |
| supp-canonical-alpha-peak-slower | not reproduced (assumption) |
| whole-brain-alpha-difference-disappears | not reproduced (assumption) |
| fp-alpha-slowing-more-pronounced | reproduced |
| fig3-composite-lower | reproduced |
| fig3-fluency-lower | reproduced |
| table3-control-memory-no-difference | reproduced |
| fig4-alpha-by-time-composite | partially reproduced (assumption) |
| fig4-simple-slopes | partially reproduced (assumption) |
| fluency-no-interaction | reproduced |

"Assumption" marks an outcome that rests on a choice the paper leaves open; the notebook shows the
result under every reading.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The main finding, a slower alpha centre frequency over frontoparietal channels in mTBI, is found with
nearly the paper's values (9.84 against 10.48 Hz, p = 0.023).

How firm the outcomes are: for the EEG claims the notebook applies each criterion under every reading
(canonical measures from summed power, alpha peak over 8 to 12 Hz), and with single participants or
groups left out. For the claims on demographics and cognition it shows the tests with groups left out.
The frontal against parietal result changes with small choices, and with one control (sub-041) who has
two alpha peaks of nearly equal height. One noisy recording (sub-024) decides both outcomes on the
canonical alpha peak, and the main finding too if the wavelet threshold is set higher. MATLAB's
`wdenoise` is replaced by a published method and was not compared with MATLAB; without the wavelet step
three outcomes change, the main finding not among them.

Checks made: sex, age and group agree between `participants.tsv` and the sheet; posterior alpha power is
higher during the eyes closed triggers in 70 of 70 participants; the number and length of the rest
periods; amplitudes; repeated recordings and repeated scores; the model code against statsmodels, and its
degrees of freedom against an exact test on made-up data.

- `reproduce_nwakamma_2024.ipynb`: the analysis. Most of its time is the preprocessing, on four processes.
- `restmtbi.py`: reading the snapshot, HAPPE's preprocessing steps written again in Python, spectra,
  FOOOF measures, and the logistic and mixed models. Other notebooks on this dataset can import it.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/nwakamma-2024-01.yaml`](../../attempts/nwakamma-2024-01.yaml).
