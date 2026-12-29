# Prentice et al. (2016) from DRYAD:1f1rc

Tests the findings of [Prentice et al. (2016)](https://doi.org/10.1371/journal.pcbi.1005148) on the
authors' recordings of salamander retinal ganglion cells in
[DRYAD:1f1rc](https://doi.org/10.5061/dryad.1f1rc), version 1813. The hidden Markov model with tree
emission distributions is written from the paper's methods and fitted anew.

| Claim | Outcome |
|---|---|
| The population response to the non-repeated natural movie (152 cells) consists of rapidly fluctuating groups of about 10 neurons spiking together, interspersed with periods of relative quiescence. | Reproduced |
| Periods of high population spike count generally correspond to well-defined modes (posterior probability of one mode near 1), while the posterior is smeared across several modes when the population is more quiescent. | Reproduced |
| One mode has a much higher probability than the others, the one with the highest emission probability for the all-silent state; the remaining modes have roughly similar probability. | Reproduced |
| Modes with higher average spike count pack response space less densely than low-activity modes. | Reproduced |
| The entropy of a mode's emission distribution increases with the mode's average population spike count. | Reproduced |
| The maximum possible entropy at a given spike count increases faster with spike count than the entropy per mode. | Not reproduced |
| The transition matrix is dominated by its diagonal; the median probability of staying in the same mode on the next 20 ms step is 0.70. | Reproduced |
| The average dwell time in a mode ranges from 20 ms to 77 ms across modes. | Not reproduced |
| The transition entropy is about 2 bits (about 4 accessible modes) for the full matrix and about 4 bits (about 16 modes) when the diagonal is removed and the rest renormalized. | Reproduced |
| The transition entropy is roughly constant across modes, with no modes of exceptionally low value, so no strong sequences of modes are seen. | Not reproduced |
| At a participation threshold of 3, the number of cells in a mode is highly skewed with an average of 13; the majority of modes have 10 or fewer cells and less than 30% have more than 20. | Reproduced |
| At a participation threshold of 3, the number of modes containing a given cell is roughly normally distributed around an average of 6. | Reproduced |
| Every mode is separated from its nearest neighbour by a d' of at least 1.5, and many modes by more than 2. | Reproduced |
| Nearest-neighbour discriminability increases slightly with the mode's average spike count. | Reproduced |
| The d' between arbitrary pairs of modes is typically higher than to the nearest neighbour, 1.5 to 4.5. | Reproduced |
| Modes made by randomly shuffling the assignment of time bins to modes have a clearly smaller d' than the real modes. | Reproduced |
| Words occurring once make up 90% of the unique words observed and 38% of the probability mass. | Partially reproduced |
| The frequency of unique words against their rank follows approximately a power law with exponent -0.99, close to Zipf's law. | Partially reproduced |
| For the non-repeated natural movie with 70 modes, the sequence of modes carries 2.0 bits/s per neuron of entropy. | Reproduced |
| The HMM has a higher held-out log-likelihood than the K-pairwise maximum entropy model. | Not reproduced (assumption) |
| The HMM is as good as the reliable interactions model (count threshold 2) in reproducing the probabilities of words that occur at least twice. | Reproduced |
| The model reproduces held-out low-order statistics; the coefficient of determination between predicted and measured values is 0.95 for pairwise correlations and 0.80 for triplet correlations. | Reproduced |
| The tree correlations in the emission distributions improve the predicted correlations over a model with independent emissions, which gives r2 of 0.92 for pairs and 0.74 for triplets. | Reproduced |
| The model accurately predicts the held-out probabilities of individual population words. | Reproduced |
| The model accurately predicts the held-out distribution of the population spike count, including its tail. | Not reproduced |
| The model underestimates the probability of rare words and has a slight downward bias in second- and third-order moments, and the mismatch for low-count words is largely what sampling error gives. | Reproduced |
| For the non-repeated natural movie, 70 modes maximize the 2-fold cross-validated likelihood, fewer than the 152 cells; the optimum is shallow, over roughly 30 to 100 modes. | Reproduced |
| The response to the white noise checkerboard (155 cells) is best described by 50 modes. | Reproduced (assumption) |
| Data simulated from linear-nonlinear models of the same cells, driven by the same checkerboard, are best described by only 6 modes, far fewer than the real data. | Partially reproduced (assumption) |
| When each cell's spike train is shuffled to remove all correlations, one mode fits best. | Reproduced |
| The optimal number of modes grows approximately linearly with the number of cells, with a slope below one (0.63 modes per cell). | Not reproduced |
| The checkerboard recording has 122 OFF cells and 33 ON cells. | Reproduced |
| Of the 50 checkerboard modes, 24 have intersection-type, 8 union-type, 3 oriented dipole and 14 independent receptive fields, and 1 is too noisy to classify. | Partially reproduced (assumption) |
| Union modes have receptive fields 16% larger, and intersection modes 19% smaller, than the average of their contributing cells (medians), both significant. | Partially reproduced (assumption) |
| The median receptive field radius is 165 um for union modes, 121 um for intersection modes, 138 um for independent modes and 143 um for cells. | Not reproduced (assumption) |
| Independent modes have receptive field sizes that do not differ from those expected from their constituent cells. | Blocked (assumption) |
| Intersection modes are predominantly OFF; union modes occur with both polarities, 6 OFF and 2 ON. | Partially reproduced (assumption) |
| In the dipole modes, ON and OFF cells both have a high firing probability, and the two groups' receptive fields form separate spatial regions with little overlap. | Not reproduced (assumption) |
| The temporal profiles of the mode-triggered averages resemble those of cells, mostly monophasic with some biphasic, but are slower. | Reproduced |
| The median information efficiency of modes over repeats is 0.57 for the natural movie, 0.60 for the moving bar and 0.44 for white noise, and is above 0.80 for some modes. | Partially reproduced |
| For the natural movie, modes are more informative than single cells, with a median efficiency of 0.57 against 0.41 and a best value of 0.81 against 0.68. | Partially reproduced |
| The reproducibility of individual words falls with spike count and is at its minimum possible level by a count of 5. | Reproduced |
| Mode reproducibility is substantially higher than that of words and increases slightly with activity level. | Reproduced |
| The average Hamming distance between words at the same time on different repeats exceeds the spike count and increases with activity. | Reproduced |
| Mode reproducibility over repeats is generally high but drops during quiescence (no more than two cells spiking) and during transitions between modes. | Reproduced |
| Modes with shuffled means are significantly less informative than the true modes, with a median information efficiency of 0.37. | Reproduced |
| Modes defined by a random partition of the words have very poor information efficiency, a median of 0.17, near the chance value of 0.14, and significantly below the true modes. | Reproduced |

"(assumption)" marks an outcome that rests on a choice the paper leaves open. The record says what was assumed, and
what other choices give.

- **50 modes for the checkerboard** is the most fragile. It is reproduced (60 modes, within 30 to 70) on the non-repeated
  stimulation with folds of 10 s blocks. Other readings fall outside: 20 modes with folds of single bins and the full HMM, 200
  (the end of the grid) on the whole recording with ordinary folds, and 100 with its repeats kept together and the mixture
  likelihood. So do two of four further seeds.
- **6 modes for the LN data** is partial with folds of blocks (25 and 20 modes). It would be reproduced with folds of single bins and the full HMM.
- **The types, sizes, radii and polarity of the mode receptive fields, and the blocked claim on independent modes**, rest on how the
  error of a radius is computed and on the size of the smoothing kernel. **The dipole modes** rest on the kernel.
- **The comparison with the K-pairwise model** rests on how that model is fitted.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/prentice-2016-01.yaml`](../../attempts/prentice-2016-01.yaml).

Checks of the data: cell, bin and repeat counts against the paper, the clock of spikes and
checkerboard frames against the deposited averages, the alignment of the repeats by the correlation of
odd and even ones, and the model code against the deposited word probabilities. The problems found are
in the `finding-` cells of `1_movie_modes.ipynb`. The main one is that the second presentation of the
non-repeated movie is a copy of the first.

- `1_movie_modes.ipynb`: collective modes of the non-repeated movie, about 5 minutes.
- `2_movie_performance.ipynb`: how well the model predicts held-out movie data, about 15 minutes.
- `3_number_of_modes.ipynb`: the best number of modes for the checkerboard, about 25 minutes.
- `4_modes_against_cells.ipynb`: number of modes against number of cells, about 15 minutes.
- `5_receptive_fields.ipynb`: receptive fields of the checkerboard modes, about 8 minutes.
- `6_repeats.ipynb`: reliability of modes over stimulus repeats, about 15 minutes.
- `7_movie_and_whole_checkerboard.ipynb`: the best number of modes for the movie, and for the whole
  checkerboard recording with its repeats, about 20 minutes.
- `treehmm.py`: loading, the model and the measures. `rf.py`: receptive fields.
