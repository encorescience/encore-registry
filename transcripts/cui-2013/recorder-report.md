I wrote the notes and the summary as two new files, and changed nothing else. `targets/dandisets.json` has no entry for CRCNS mt-1, so there was no `catalystneuro` field to read, and I left out the sentence about conversion. I also left out the paper's title, because none of the named sources I read gives it.

**`docs/pilot-notes/cui-2013-01.md`**

# cui-2013, Cui et al. 2013

Seven claims reproduced on the dataset, six partially, seven not reproduced and
nine blocked, eight for missing data and one, `fig3-example-neuron`, for
insufficient metadata, as the paper does not name the unit. Every tested claim
but `methods-recordings` rests on assumptions about the fit, and ten outcomes
are marked as sensitive to the seed, which sets the random split into fitted
and held-out segments. The first verification round agreed with all 29 outcomes
but was not blind, as the author's outcome table and summary had been left in
the notebook it was given. The second round also agreed with all 29, and
nothing was proposed after it, so there was no third round. CRCNS mt-1 is
recorded as `unversioned`. The paper, Cui, Liu, Khawaja, Pack and Butts (J
Neurosci 33(42):16715-16728), fits models of excitation with
direction-selective (DS-Sup) and non-direction-selective (NS-Sup) suppression
to the responses of 102 macaque MT units to continuous optic flow, and reports
that suppression improves the prediction for 81 of 94 units, that the two kinds
differ in tuning, delay and position, that DS-Sup is antagonistic, orthogonal or
opponent to excitation, and that models with suppression (ES) differ from the
excitation-only motion-opponency (MO) model under complex flow and decode the 3D
velocity of an object better. The claims were written from the version of
record; the paper has no supplement and links no code, and the penalty
strengths, the zero of the likelihood and the noise in the decoder are among the
details left open. The fits use 68 distinct responses of monkey M1. Suppression
improves 0.88 of the units against the paper's 0.862, but the shares with both
components, only DS-Sup and only NS-Sup (0.40, 0.24, 0.24) are outside
tolerance. The gains of the best model (15.2, 8.7 and 7.4%) match under one of
eight ways to compute the percentage. Opponent DS-Sup overlaps excitation most
(0.44 against 0.25 and 0.30) on every split. NS-Sup lies farther out than DS-Sup
(1.75 against 1.18, p = 0.0022) on two of five splits, and is not significantly
more dispersed on any. NS-Sup is nearly untuned for direction (circular variance
0.96), but the medians for excitation and DS-Sup are too low unless the other
parts of the model are refined in turn. The delays behind excitation are 11.3 ms
for DS-Sup and 73.8 ms for NS-Sup, against 12.6 and 25.5; with 40 lags no way of
taking the peak reproduces the claim on any split. Antagonistic units are 8 of
43 where the paper has 23 of 55. The two models' outputs correlate at 0.932 for
translation only and 0.607 without translation, the second just outside
tolerance, and `fig7b-dssup-drives-divergence` and the partial
`fig7c-mo-follows-translation` hold on the first split only. The ES model
predicts the correlation with flow better for 1 of 6 components. It decodes
better on all three axes only when response noise is assumed;
`fig8c-nssup-no-further-gain` is not reproduced with the sum of each kernel as
its gain and would be with its peak, and the decoding gain is largest for the
opponent units, where the paper finds none, though there are only 4 antagonistic
ones. The loss of accuracy off centre reproduces but is close to built in. The
claims on random-dot tuning and on the repeated 5-s segment, among them the
explained variance of Figure 4A, could not be tested. Round 1 found that latency
was timed on the positive lobe of kernels whose main lobe can be negative, that
the fit can miss NS-Sup when antagonistic DS-Sup is present, and that many
outcomes change with the split; in reply latency was taken at the largest lobe
and a notebook of checks was added, in which the model with both components is
selected in 1 of 8 such simulated responses, so `fig6a-antagonistic-with-nssup`
is weak evidence against the paper. Round 2 found decoding numbers and
statements that the outputs contradicted, which were corrected, and that the
size of the errors does not support the summed gain, which the record now says.
An early full run was cut off by the tool's one-hour limit, as the notebooks
loaded numpy before the thread limits were set; the final run of the first
version took 55 minutes, and the three notebooks took 42, 33 and 45 min in the
second revision. A few sentences were corrected after that run, with no change
of code.

The 21 multisite files, Cell64 to Cell84, hold only five distinct responses, as
the files of a recording are identical (7, 1, 5, 5 and 3 files) and nothing says
which channel is the unit each file stands for, so 16 of the 84 units cannot be
analysed (critical). In Cell6 the spike times in `spkt` are on another clock than
the stimulus, which starts 57,504 frames (960.3 s) into them; the correlation
with `spkbinned` is 0.03 without the offset and 0.999 with it, and `spkbinned`
is aligned (critical). Cell33 and Cell34, given as two units, hold the same
3,903 spikes after their stimuli end (critical). The dataset holds 84 of the
paper's 102 units: the 18 units of monkey M2, the repeats of the 5-s segment for
20 units and the random-dot direction, speed and size tuning are absent, and no
field says which units had repeats (major). Cell77 and its copies Cell78 to
Cell81 are not one well isolated unit, with 215,916 spikes in 18 minutes and 17%
of the intervals at 1 ms or less (major). `GetVelField.m`, the script that
rebuilds the stimulus, flips the grid from top to bottom but not the vertical
velocity, so in its output a pure expansion becomes a shear (major). The minor
findings are that eye position is at 60 or 75 Hz where the Methods give 500 Hz,
so microsaccades cannot be detected; that `spkbinned` and `eyeloc` have one
sample per stimulus frame, where the description says 25-ms bins; that Cells 6,
11, 13, 14 and 15 show one stimulus block twice; that `opticflows` has no stated
unit, and the low translation in Cell16 to Cell25 (SD 0.7 deg/s) is unexplained;
and that in 18 files 11 to 70% of the spikes come after the stimulus ends. In
the paper, the described components of the MO model give 278 parameters where the
Methods say 307, and the Discussion says that most cells have both suppressive
components where the Results give 33 of 94. Eight questions are put to the
paper's authors: the penalty strengths, the zero and reference of the likelihood
percentages, the function of Eq. 4, the range of the temporal kernel, the
measures and group boundaries of Figure 5, the simulated flow of Figure 7, the
noise and testing of the Figure 8 decoder, and whether kernels or speed tunings
were bounded in sign.

The author's points on the protocol: the handover removes only the result cells
and the summary, so the discussion in `fit_readings.ipynb`, some notes and the
printed outcome labels still showed the author's conclusions; some criteria
accept a match under any reading while the protocol says to adopt the
best-supported one, and each claim's criterion was followed with the first
reading's values given too; many claims share the same fits, and the seed of
`suppression-improves-most` was used for all of them; the criterion of
`fig5f-group-counts` asks for random picks among multisite units where the files
allow only one per recording; the entry's hash covers the README, so editing it
forces a full re-run, which the protocol does not say; and the fouke-2025
example uses bold labels, which the author's instructions exclude.

**`summaries/cui-2013-01.md`**

The paper's main findings on suppression in area MT held up only in part in this data. Adding suppression improved the predicted response of 88% of units, and models with suppression decoded simulated 3D object motion better, though only with assumed response noise. Opponent suppression overlapped excitation, and models with and without suppression diverged under complex optic flow, slightly more than reported. The reported suppression delays, the predominance of antagonistic suppression and better prediction of responses to individual flow components did not reproduce; the paper leaves key fitting details open, and the data hold only 68 distinct responses. The gain in explained variance could not be tested because the repeated stimulus segments are not in the dataset.
