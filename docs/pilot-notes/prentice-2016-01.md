# prentice-2016, Prentice et al. 2016

Thirty claims reproduced on the dataset, eight partially and eight not
reproduced, and one, `figs4-independent-modes-match-cells`, is blocked
(`other`). Eight outcomes rest on an assumption: the fitting algorithm of the
K-pairwise model, the data and folds of the Figure 9 cross-validation, and the
smoothing kernel and radius error of the receptive fields. Nine are marked seed
sensitive. The first verification round agreed with 44 of the 47 outcomes; the
author took the verifier's outcome for `fig7f-spike-count-distribution`
(partially to not reproduced) and, after adding a grid point at 25 modes, for
`fig9-ln-model-6-modes` (not to partially reproduced), and kept
`fig9-checkerboard-50-modes` as reproduced on its stated assumption. The second
round agreed with all 47 and nothing was proposed after it, so there was no
third round. It pins version 1813, the only one published. The paper, Prentice,
Marre, Ioffe, Loback, Tkacik and Berry, "Error-Robust Modes of the Retinal
Population Code" (PLoS Comput Biol 12(11):e1005148), fits a hidden Markov model
with tree-structured emissions to the spikes of 140 to 170 salamander retinal
ganglion cells, and reports that the population response falls into collective
modes that are discriminable, reproducible over repeats and tuned to stimulus
features that differ from those of single cells. The claims were written from
the version of record and the supplement, without the main figure images, and no
code was found. Every claim but the blocked one could be tested, the
checkerboard stimulus claims on the non-repeated half only. The structure of the
70 modes of the natural movie mostly reproduces: median self-transition 0.701
(0.70), 12.8 cells per mode (13), 5.91 modes per cell (6) and a smallest
nearest-neighbour d' of 1.58, though the best number of modes is 40 or 30, in
the paper's range of 30 to 100 but below its 70. Dwell times of 43.8 to 103 ms
do not match 20 to 77 ms; p / (1 - p) times 20 ms gives 19.8 to 76.7 ms on the
authors' deposited fit, and a reader is asked in `questions/prentice-2016.yaml`
whether the criterion should list it. The HMM scores below the K-pairwise model
in all 10 splits, by a median of 0.013 nats per bin of about -13.06, an order
that rests on an algorithm the paper does not describe. On the checkerboard the
real data are best fit by 60 modes (50) and shuffled data by 1, but simulated
linear-nonlinear data by 25 or 20 where the paper has 6, and the 60 is fragile,
as some other folds, data and seeds fall outside 30 to 70. Of the 50
checkerboard modes 36 are intersection, 8 union, 2 dipole, 4 independent and 0
noise, against 24, 8, 3, 14 and 1; the paper's formula for the radius error
comes out 11 to 15 times too small on known fields, and with an error 5 times
larger all five counts would be within tolerance. The same formula leaves only 4
independent modes, too few for the blocked claim's test to reach p below 0.05,
while a bootstrap error gives 18 and would reproduce it, and the formula's error
taken 5 times larger gives 15 and would not. Over repeats, modes are far more
reliable than words, and their median efficiency is 0.559 for the movie and
0.595 for the bar, in tolerance, but 0.533 for white noise against 0.44. The
best number of modes does not grow with the number of cells (slope -0.48 or
-0.18 against 0.63), in a run reduced to five sizes and two repetitions. Round 1
found the bias of the radius error, that the whole-recording grid ended at its
own best value and that results at half the iterations were missing; in reply
the grids were widened, the bootstrap added and a seventh notebook made. Round 2
found ten sentences the outputs did not support or that overstated them, which
were corrected. The first clean run took about 59 minutes and the last, with
seven notebooks, about 70; during development one parallel run hit the one-hour
tool limit through thread oversubscription, which was fixed.

The second presentation of the non-repeated movie is a copy of the first
(critical): a median of 99.2% of each cell's spikes (lowest cell 79.5%) lie
within 0.1 ms of those in the first, at one shift for all cells, while the
description says the movie was presented twice, and the deposited word counts
count almost every bin twice (their sum is 180,001 for 90,001 bins). The
deposited model fit of the checkerboard is not a fit of the deposited recording
(major): it has 115 cells and 197,833 bins where the recording has 155 cells and
208,665 bins, and its expected spike count does not follow the recording's at
any offset (correlation 0.008), so the 0.44 for white noise may come from
another fit or data set. The checkerboard frames cover only the 34.4 minutes of
non-repeated stimulation, with none for the 69 repeats, half of the 69.6 minute
recording (major). The other findings on the data are minor. The deposited mode
sequences are not the most likely paths of the deposited models, agreeing with
the exact Viterbi path in 70% of bins for the movie and 78% for the bar. In the
repeated movie's fit the fields data_frequency and model_probability hold each
other's values, 68 of 100 log-likelihood values there and 8 of 100 in the
checkerboard fit are not a number, and 11 spike trains of the repeated movie are
not in time order. The moving bar lists 238 repeats, of which 108 last 60 s, as
in the paper, and 130 last 6 s with no explanation. The spikes used for the
movie fit start 600 s into the first presentation, which the files do not say,
and the description gives the looped clip as 10 minutes long where the paper has
7. In the paper, the supplement's text gives 7 union modes where its Table 1 and
the main text give 8, which the printed p of 0.0039 needs, and Figure S2 shows
about 163 modes at 115 cells where the main text has 70 modes for 152 cells. Six
questions are put to the paper's authors: how dwell time was computed, how the
K-pairwise model was fitted, stopped and normalized, which data, folds and
likelihood Figure 9 used, how large the smoothing kernel was and how the error
of the radii was scaled, how r2 and the triplet correlation of Figure 7 are
defined, and how the silent word was assigned in the random partition.

The author's points on the protocol: it forbids local paths and `check` rejects
a literal `/tmp` path, while the Dryad guide says to read staged files there, so
the path was built from its parts; seeds are set per claim but many claims share
one fit, and one claim's seed was used per shared fit and recorded as a
deviation; some criteria have no rule for a partial outcome, and the general
definition was used; five seeds are costly for cross-validation, so the extra
seeds of Figure 9 use one fold, or two for shuffled data, and
`figs2-modes-against-cells` has two repetitions in their place; it does not say
how to use the authors' own deposited fits, from which iteration counts and
filter length were taken and which were otherwise shown for comparison only; the
listed dwell-time readings miss the formula that matches the paper, which was
printed as a variant and did not decide the outcome; and editing the README or
`entry.yaml` appears to invalidate the executed copies, so the estimated
runtimes were left there, though notebook 3 took 25 minutes and not the 20
stated.
