# anderson-2025, Anderson et al. 2025

Nineteen claims reproduced on the datasets, five partially and one not
reproduced; the three claims that also use the authors' Zenodo deposit of
predicted neuron responses (`with_inputs`) are counted apart, with two
reproduced and one not reproduced, and the link claim `classifier-inputs-link`,
which the author added, is partially reproduced. No claim is blocked. Six
outcomes, all on the networks of Figure 3 and S1D Fig, rest on an assumption:
that a bout counts as near the edge by its start position, that the frames of
excluded bouts stay in the data, and that the networks had 100 epochs. The
first verification round agreed with all 29 outcomes; in reply `figs1c-epochs`
moved from reproduced to partially reproduced, as networks trained separately
for each number of epochs, which is what the paper's code trains, do not meet
its second part. The second round agreed with 28 and gave
`fig3d-history-differences` as reproduced where the record had partially
reproduced; the author kept it with the disagreement recorded, and no change
was proposed, so there was no third round. It pins version 0.241014.2127 of
each of the four dandisets. The paper, "Sensorimotor integration enhances
temperature stimulus processing" (PLOS Computational Biology,
doi:10.1371/journal.pcbi.1013134), compares larval zebrafish whose temperature
follows their position in the arena (Plaid) with yoked fish that receive the
same temperatures regardless of position (Replay), and reports similar swim
statistics, networks that predict swims slightly better and have larger
temperature coefficients in Plaid, and mixed-selectivity neurons whose
predicted activity separates the two conditions. The claims were written from
the version of record, and the paper's code (haesemeyer/plaid_pub) was read but
not run. All twelve claims of Figures 1 and 2 reproduce, `fig2c-turn-vs-baseline`
only just, with p = 0.0518 and 0.0504 for Plaid against baseline over 1,000,000
resamples. The networks give a median AUC of 0.7029 for Plaid and 0.6913 for
Replay against the paper's 68%, and Plaid is predicted better, though not with
the 10 s history that the Methods and the Figure 3A legend state. The more
negative coefficient 600 ms before a swim is not reproduced (-0.0404 against
-0.0383, p = 0.087 against a threshold of 0.002) under any form of the Methods'
4 mm edge exclusion, and holds without it; with the settings of the published
code (no exclusion, 10 epochs, 30 fits) all ten network claims are reproduced.
The wider modulation of bout frequency with the Plaid field (Figure 3E and 3F)
reproduces under the main reading but reverses after 100 epochs when the frames
of excluded bouts are removed. On the deposited responses, ten components
explain 90.61% of the variance and the neurons separate the conditions with a
median AUC of 0.5686; that the inputs match them only at 10 s is not
reproduced, with weak evidence, as one reading holds in three of five seeds.
The neuron models were not rerun, and no numba network fit was compared with
one in TensorFlow. Round 1 found that the other edge readings had been run only
at 10 epochs and that the failing part of `figs1d-calibration` rested on one
sparse bin; the readings were then run at 100 epochs with 15 fits, against 50
for the main reading. Round 2 found that the text of the network notebooks came
from a different run than their outputs: fits after 100 epochs differ slightly
between runners, most likely through approximate processor instructions, and at
the point that decides `fig3d-history-differences` p was 0.0012 on one and 0.008
on another. No notebook failed in the author's first runs. The notebooks were
run one at a time, as the full run exceeds the 2 h limit on one command, and
`networks.ipynb` took 64 min, over the 60-minute default.

The findings on the datasets are all minor. The plaid offset in the notes of
the 000888 files does not describe the laser pattern: Equation 1 fits the
recorded power at the fish's position with a median relative error of 0.0069
without the offset and 0.34 with it. The hyperparameter set (000485 and 000486)
was recorded with 50 to 1000 mW and a plaid period of 20 mm, where the Methods
give 500 to 2000 mW and 15 mm and mention no difference, and it holds 37 Plaid
and 36 Replay files, as Plaid 10 has no Replay file. The first 120 s of every
recording in 000888 and 000889 are missing: the phase before the laser holds 8
min, while the notes give a habituation of 600 s. The codes of the experimental
phase (0, 1 and 9) have no description in those files; the laser power shows
that they are habituation without laser, baseline and stimulus. In the paper,
the Methods limit the analysis to bouts at least 4 mm from the arena's edge, but
the published code has no such step, the deposited classifier inputs contain
those bouts, and the published KS statistics of Figure 2 match the files to
within 0.0007 when no bout is excluded. The networks' history is 1 s in the
Results and the code and 10 s in the Figure 3A legend and the Methods. In the
Zenodo deposit two of the 52 numbered pairs are swapped: Plaid_5 was yoked to
Replay_6 and Plaid_6 to Replay_5. Two questions are put to the paper's authors:
whether and how the edge exclusion was applied to the network data, and whether
the published networks were trained for 100 epochs, as S1C Fig states, or 10, as
the code sets.

The author's points on the protocol: a full run of about 140 minutes is longer
than one command may take, and it does not say how to run an entry in parts;
conclusions are written after the run, but any text edit invalidates the run
stamp; five seeds are required even for expensive network fits, and fewer or
smaller ones were used; it does not say whether other readings may use fewer
fits than the main one; it has no rule for the outcome when the Methods and the
published code disagree, and the Methods were followed with the code's version
shown; and it does not say where a problem in an authors' deposit outside the
listed datasets belongs, which was recorded as a finding about the paper.
