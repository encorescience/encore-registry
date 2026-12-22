# Feierstein, Quirk, Uchida, Sosulski & Mainen (2006) from CRCNS ofc-1

Tests the findings of [Feierstein et al. (2006)](https://doi.org/10.1016/j.neuron.2006.06.032) on
[CRCNS ofc-1](https://doi.org/10.6080/K0QC01D2), which holds 522 single units from the orbitofrontal
cortex of five rats, with the events of their odor-guided choice task. CRCNS gives no version numbers;
the copy read is fixed by the MD5 of its archive, which the notebook checks.

| Claim | Outcome |
|---|---|
| 598 units recorded, 8% narrow-spiking, 544 analysed | Blocked: data missing |
| Up to 10 units on a tetrode, 2.8 on average | Partially reproduced (assumption) |
| Sites in VLO, LO and AI | Blocked: data missing |
| 62 to 452 trials per session (mean 227), 7 to 22 sessions per rat | Partially reproduced |
| Accuracy for pure odors rises from 82% to 89% | Reproduced (assumption) |
| Odor sampling 255 ms, movement 386 ms | Reproduced |
| One rat with sampling 0.255 s and movement 0.454 s | Reproduced |
| Left and right valves gave equal water | Blocked: data missing |
| Mean firing rate 3.54 Hz | Reproduced (assumption) |
| 87% of units modulated; 57, 56 and 75% by epoch | Partially reproduced (seed sensitive) |
| 24, 27 and 36% modulated in one, two and three epochs | Reproduced (assumption, seed sensitive) |
| Increases and decreases roughly balanced | Reproduced (assumption) |
| 14.5% of units stimulus-selective | Partially reproduced |
| 12.3% category-selective in multiple-odor sessions, as in two-odor ones | Reproduced (assumption) |
| Only 3.5% of units separate odors of one side (stimulus period) | Not reproduced |
| Stimulus response rises 100 to 130 ms after the odor and peaks near the end | Reproduced (assumption) |
| 5.8% of units predict the choice; mean choice probability 0.57 | Reproduced (assumption, seed sensitive) |
| 41% of units direction-selective | Reproduced |
| Direction selectivity symmetric for left and right | Reproduced |
| 35% of units location-selective at the goal port | Reproduced (assumption) |
| 56% tuned to left or right in either epoch | Reproduced |
| Direction is the most common selectivity | Reproduced |
| 23% and 8% of left/right units also modulated by odor within a side, weakly | Partially reproduced (assumption) |
| Selective units follow the choice and not the odor | Reproduced |
| 19% of direction-selective units also selective on the way back | Reproduced (assumption) |
| 34.4% of direction-selective units correlate with speed | Reproduced |
| Speed tuning has one sign for both directions | Reproduced |
| An example unit with r = -0.45 and -0.57 | Reproduced (assumption) |
| Direction preference does not follow choice bias | Reproduced |
| No slowly drifting choice biases | Reproduced |
| For all but 3.6% of units the current choice is the best model | Reproduced (assumption) |
| On average only the current choice has a coefficient | Reproduced |
| Two named units, one with one term and one with two | Partially reproduced |
| Direction selectivity does not vary with depth | Blocked: data missing |
| 29% of units outcome-selective | Reproduced (assumption) |
| More units prefer omission (mean preference -0.21) | Partially reproduced |
| 30% of location-selective units also outcome-selective | Not reproduced |
| 34% of outcome-selective units also direction-selective | Not reproduced |
| Example units of Figures 3A, 4A, 4D, S2, 5A, 8A and 9A | Partially reproduced (assumption) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

An outcome marked "assumption" rests on a choice the paper does not state, and one marked "seed
sensitive" is not the same under all five random seeds. In 24 of 66 sessions water came about 0.1 s after
port entry, not 0.2 to 0.5 s. The outcome results depend on how error trials are timed in those sessions,
and the notebook shows four ways of timing them. One failure, the share of location cells that
also code the outcome, would turn into a match with two of these. In the other 42 sessions it is still above the tolerance (35.5%, where
the paper has 30%), so the timing may not be the whole explanation.

Checks made on the data: counts of rats, sessions, trials and units; the correct and error flags against
odor and choice; the errors of each session (N1/040701c has none); the order of the spikes, short intervals and units that share spikes; the units of the
spike and event times; the lengths of the epochs; every file and variable of the archive; and whether spikes and events share a clock, which
could not be established for two sessions with few units.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/feierstein-2006-01.yaml`](../../attempts/feierstein-2006-01.yaml).

- `reproduce_feierstein_2006.ipynb`: the analysis. It takes about four minutes.
- `ofc1.py`: loading the archive as a stream, the epochs, and the ROC, permutation, regression and
  response-average measures. Other notebooks on this dataset can import it.
