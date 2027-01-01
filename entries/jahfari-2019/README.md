# Jahfari, Theeuwes and Knapen (2019) from OpenNeuro ds002543

Tests the findings of [Jahfari et al. (2019)](https://doi.org/10.1093/cercor/bhz218) on
[ds002543, version 1.0.1](https://openneuro.org/datasets/ds002543/versions/1.0.1), 3T fMRI of 49 people who learned the value of
faces by reward and then chose between them. The paper asks whether visual regions carry learned value, with a
learning model fitted to BOLD and a random forest that predicts choices.

| Claim | Outcome |
|---|---|
| Better face chosen above chance in AB, CD and EF | Reproduced |
| Accuracy differs between pairs, lowest for EF, F = 13.74 | Reproduced |
| End-of-learning value difference falls with uncertainty, F = 39.70 | Reproduced |
| Value difference smaller for EF than for AB and CD | Reproduced |
| Simulated choices follow the observed learning curves | Not reproduced |
| AB value modulation in caudate and putamen | Partially reproduced (assumption) |
| No AB value modulation in the accumbens | Not reproduced (assumption) |
| AB value modulation in FFA and OC | Reproduced (assumption) |
| No value modulation for CD and EF | Reproduced (assumption) |
| Signed RPE in caudate, putamen and accumbens | Reproduced (assumption) |
| Late negative unsigned RPE in the accumbens | Reproduced (assumption) |
| Signed RPE in FFA and OC | Reproduced (assumption) |
| Positive unsigned RPE in the FFA | Not reproduced |
| No unsigned RPE in caudate, putamen or OC | Not reproduced |
| Only M1 among cortical regions has AB value modulation | Reproduced (assumption) |
| No learning modulation in the preSMA | Not reproduced |
| Cortical signed and unsigned RPE | Partially reproduced (assumption) |
| 34 of 43 participants are good learners | Partially reproduced |
| Forest accuracy 65%, AUC 0.75, all participants | Reproduced (assumption) |
| Forest accuracy 70%, AUC 0.76, good learners | Reproduced (assumption) |
| Accuracy higher in good learners | Reproduced (assumption) |
| Accuracy with shuffled labels 52% and 56% | Reproduced (assumption) |
| Out-of-bag error matches validation error | Partially reproduced (assumption) (seed-sensitive) |
| Forest agreement tracks Delta Value, good learners | Reproduced (assumption) |
| Forest agreement tracks Delta Value, all participants | Reproduced (assumption) |
| Ranking putamen, caudate, preSMA, FFA in good learners | Not reproduced (assumption) (seed-sensitive) |
| OC replaces the FFA in the ranking, all participants | Not reproduced (assumption) (seed-sensitive) |
| A random variable ranks last with negative importance | Partially reproduced (assumption) (seed-sensitive) |
| Removing one or two regions does not lower accuracy | Reproduced (assumption) |
| One set of regions alone gives lower accuracy | Reproduced (assumption) |
| Easy choices decoded better (68%) than hard (59%) | Reproduced (assumption) (seed-sensitive) |
| Easy choices, striatum first and visual regions last | Not reproduced (assumption) (seed-sensitive) |
| Hard choices, caudate, FFA and OC first | Not reproduced (assumption) |
| Single-trial BOLD correlated between all regions | Reproduced (assumption) |
| No region's single-trial BOLD relates to Delta Value | Reproduced (assumption) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

"(assumption)" marks an outcome that rests on a method the paper leaves open, and "(seed-sensitive)" one that is not the
same under all five random seeds. The paper's rule for good learners can be read in two ways. Above 60% on the mean of the three
pairs gives 31 participants, and above 60% in each pair gives 19, where the paper has 34. The first is used, as a reader of the paper
found it the better supported, and the notebook runs every claim on good learners with both. Three outcomes differ between them (shuffled
labels, the random variable, and Delta Value).

The forest's accuracy matches the paper's numbers but does not show decoding from BOLD. Always answering "optimal" scores higher
(70.7 against 68.9% in all participants), and a forest given only the participant and the trial type has a higher AUC (0.756 against 0.742).
The rankings of regions change with the split of the data, and the notebook gives each of them over 20 more splits.

Three BOLD results lie close to the significance threshold and changed between earlier runs: AB value in OC, and the unsigned RPE in the accumbens
and in the FFA. The likely causes are the processor's linear algebra code, which the image step now holds to one version, and the registration of sub-031, which had
failed and is corrected. AB value in FFA and OC is reproduced in this run (OC p = 0.0092 against 0.0125), as the third verification agreed. It rests on the
voxel weights of the authors' code (localizer t above 2.0). The Methods name no threshold, and their literal wording, all t values as weights, gives a partial result.

The attempt record, with the reasons and the questions for the authors, is
[`attempts/jahfari-2019-01.yaml`](../../attempts/jahfari-2019-01.yaml).

Checks of the data: sample size, feedback probabilities, response labels, feedback timing, the learning model's trial values and their direction,
a shared clock of events and images, duplicated recordings, head motion, registration (by number and by eye), template coverage and the
localizer contrast.

What was found about the dataset:

- BOLD files are missing for sub-031 (two transfer runs) and sub-032 (one learning run, all transfer runs, the localizer).
- sub-012, sub-017, sub-018 and sub-046 have task BOLD but no events files. The paper leaves them out.
- 48 of 86 learning runs list fewer than the 150 trials of the Methods, with as few as 247 of 300 for one participant.
- Most transfer runs and some learning runs have fewer volumes than the Methods state.
- The event columns have no description, and the README counts three learning runs where there are two.

Files:

- `reproduce_jahfari_2019.ipynb`: the analysis, about 55 minutes on 4 cores with 8 GB of memory. About a third is reading and
  processing the images, more than half is the forests.
- `ds002543.py`: loading, preprocessing, single-trial estimates and deconvolution. Other notebooks on ds002543 can import it.
- `qlearning.py`: the hierarchical Q-learning model.
- `forest.py`: the random forest, a compiled port of R's randomForest.
