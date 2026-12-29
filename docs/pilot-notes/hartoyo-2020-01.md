# hartoyo-2020, Hartoyo et al. 2020

Seven claims reproduced on the dataset, five partially and seven not
reproduced; none is blocked. The link claim `link-spectra`, which shows that
the spectra computed from the dataset are the ones the authors deposited and
fitted, is left out of these counts and reproduced. One outcome,
`gamma-i-identifiable-eyes-open`, rests on an assumption, that the eyes-open
fits behind it used the particle swarm of the authors' 2019 study, and six are
marked seed sensitive. The first verification round agreed with 18 of the 20
outcomes and gave `fig5-pei-most-sensitive` and `fig5-pee-reversed` as not
reproduced where the record had partially reproduced; the author took both. The
second round agreed with all 20, so there was no third round. It pins version
1.0.0. The paper, Hartoyo, Cadusch, Liley and Hicks, "Inferring a simple
mechanism for alpha-blocking by fitting a neural population model to EEG
spectra" (PLOS Computational Biology, doi:10.1371/journal.pcbi.1007662), fits a
neural population model jointly to the eyes-closed and eyes-open spectra of 82
of the 109 subjects, with a penalty on parameter differences between the
states, and attributes alpha blocking largely to an increase in p_ei, the tonic
excitatory input to the inhibitory population. The claims were written from the
version of record, its supplement, the figures on the journal's site and the
authors' code. Every claim could be tested, but with 200 fits per subject for
the claim's own seed and 100 for each of four others, where the paper has 1000;
the five example subjects had 1000 under every seed. The claims on the spectra
all reproduce: D_JS, the divergence between the two spectra, matches the five
printed values to four decimals, runs from 0.0090 to 0.312 and follows the loss
of alpha (Spearman 0.975). The p_ei response rises with D_JS, but with a slope
of 0.098 +/- 0.037 against 0.58 +/- 0.077, and it is not dominant, exceeding
five of the other eight parameters by the margin asked. The slopes of p_ee
(-0.101 against -0.24) and of the total response (0.538 against 1.2) are also
smaller than printed. `fig4-no-response` fails on Gamma_e (-0.040 against a
limit of 0.0098), a limit that is small because the p_ei slope is small. The
unregularized fits are more uncertain for all nine parameters, as the paper
says, and the rule for the penalty weight gives 0.1, close to a tie with 0.5 at
1000 seeds. In the best fit of subject 25 raising p_ei lowers alpha, but p_ee
has the slightly larger effect (0.227 against 0.206 in peak PSD); the four
other seeds reproduce `fig5-pei-most-sensitive`. `fig2-good-fits` misses
narrowly, with 49% of the bins inside the quantiles where more than half are
needed, and `fig5-gamma-frequency` reproduces in two of five seeds. With the
penalty as the authors' code applies it, six outcomes change, and
`fig4-no-response` in one of two draws, but the p_ei slope is still 0.234 or
0.262 and p_ei is still not dominant. Round 1 found that this variant should
stand beside every regularized claim, that the paper's figures exchange two
pairs of labels, that the scan of the penalty weight was short of 1000 seeds
and that the seeds were compared at unequal numbers of fits; in reply the
missing fits were run and the label question went to a reader in
`questions/hartoyo-2020.yaml`. In that revision the starting values of the main
fits were redrawn by mistake, which moved the p_ei slope from 0.109 to 0.098
and changed no outcome. Round 2 found statements the outputs did not support,
among them that the 2019 swarm had been run for nine claims where it had not,
which were corrected. The author's first full run failed after 45 min, when a
best fit lost its stable fixed point under perturbation, and the final one
passed in 52 min; the entry was then split into three notebooks, which ran in
53, 35 and 56 minutes, too long for one 120-minute command, and in 37, 22 and
37 minutes at the end.

Both findings on the data are minor. The baseline runs are described as one
minute long, but 213 of 218 last 61 s, and 215 end in zeros on all 64 channels,
for 0.80 s in the median run, which the description does not mention; in two
runs of the paper's subjects, S097R02 and S109R01, the zeros start before 60 s
and are in the deposited spectra, where leaving out the last window moves D_JS
from 0.0429 to 0.0428 and from 0.1538 to 0.1566. Both baseline runs of subject
89 are annotated T1, a code for movement or imagery, where every other baseline
run has T0, and their headers give a physical range of -4096 to 4096 microvolts
in place of -8092 to 8092; their Oz signal has the smallest amplitude of the
109 subjects (SD 8.4 against a median of 41.7 microvolts), and whether it is
right cannot be told from the files. In the authors' code the penalty is half
of the one Eq 12 states, and the order of the deposited fits by cost shows that
the published results use the halved one. The deposited regularized fits do not
look like a sample from the published code: of 8200 fits made here with the
code's penalty, 13.9% have a lower cost than the 100th best of 1000 deposited
fits, where 10% are expected, and the p_ei slope is 0.58 from the deposited
fits and 0.23 from fits by the code. In the paper, Fig 4 and S1 Appendix, Fig
B, exchange the labels gamma and Gamma relative to the code; with the code's
labels all nine slopes of `figb-slopes` match under the claim's own seed,
against seven as printed. The questions put to the paper's authors are how the
regularized fits were run, with what swarm settings and starting points; for
the eyes-open fits behind the sentence on gamma_i, whether eta was fitted,
which swarm was used and how a detectable alpha peak was defined; whether 100
or 1000 fits were made at each penalty weight; and how a perturbed fit with no
stable fixed point should be treated.

The author's points on the protocol: it does not say which seed to use when
several claims share one computation, and the seed of `fig4-pei-slope` was used
for all; five full sets of 1000 fits do not fit in 60 min, so fewer were run
and the best 10% kept; the criteria of the two Fig 5 sensitivity claims and of
the gamma_i claim name no partial outcome, and partially reproduced was given
when one part held; the "that" in the criterion of `fig3-other-distributions`
is ambiguous and was read as covering both comparisons, where the other reading
would give a partial outcome; conclusions must match the executed numbers and
any text edit forces a new run, so two full runs are needed, and a cached
development copy was used first; and the 1000-seed reading of the penalty
weight claim would take many hours at 19 values, so it was first run with 600
seeds at 0.1 and 250 at 0.5.
