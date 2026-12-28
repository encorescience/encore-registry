# herman-2020

Tests the claims in `claims/herman-2020.yaml` for Herman, Arcizet and Krauzlis (2020), eLife 9,
e53998, on Dryad doi:10.5061/dryad.xd2547dcx, version 79965, the only published version.

Dryad files need a token to download, so they are staged before a run in
`/tmp/dryad/xd2547dcx/79965/` and read there; `herman.check_dryad_files()` checks each against the
SHA-256 of Dryad's public file list.

The deposit holds figure source data, not recordings: behavioral counts per session, the two
example neurons, per-epoch significance and ROC areas of the independent subpopulations, pooled
pairwise correlations and classifier outputs. Every neuronal claim that can be tested is therefore tested
on the paper's own intermediate results. Claims on the continuously isolated neurons, microsaccades,
firing rates, within-phase behavior and the comparison of classifier types are blocked
(`data_missing`).

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning
and the differences from the paper's method.

Seven outcomes rest on an assumption, stated with the result: the reading of the behavior file's labels
(four claims), the model of the opposite-side logistic regression (one), and a binomial size of one trial
per classifier rate (two). The opposite-side classifier result, an absence of effect, depends on the last.

Checks made on the data. In the notebook's first code cell: file digests. In the cell after it: every
variable and readme. In the `sanity` cell: session and monkey counts of the behavior file; that 281 neurons
before and 263 during match the paper's counts; that the ROC rows are neuron-major (the Figure 2 example unit
is rows 40 to 44); that the cue-contra flags (column 2) agree with the ROC signs and, in total, with the
per-epoch matrices, which list the neurons in another order (the cue-ipsi flags, column 3, do not; see
below); that confusion matrices and category rates sum to one; and the numbers of classified vectors behind the
classifier rates, which give exactly the counts the Methods print for two sessions. In
`finding-classifier-panels`: that the stored difference panels equal during minus before. In
`finding-correlation-counts`: that the correlation values are ordered by session, condition and pair, with 10
values per pair. The order gives exactly the deposit's 85 and 72 opposite-side neurons, and 193 and 188
same-side neurons where the deposit has 196 and 191. No data stream has trial-aligned timestamps, so no
clock could be checked.

Problems found, each in a `finding-` cell: the behavior file's phase labels, read as documented,
reverse the paper's behavioral results (the trials behind the classifier outputs agree with swapped
phases), and it has no session column; the cue-ipsi flag column of
the four ROC files copies the cue-contra column; classifier panels G and L are swapped; three
figure3 readmes describe the wrong population, figure4 panel D has no readme, and the figure2
readmes give the interval array's dimensions in the wrong order; the correlation files have no labels
and hold about half as many pairs as the paper prints, as if it counted each pair once per cue side; the Figure 2E to 2H neuron has opposite cue
preferences in the deposit's figure2 and figure3; the paper's Figure 3, its figure supplements and all
trial-level data are not deposited.
