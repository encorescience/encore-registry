# collomb-clerc-2023, Collomb-Clerc et al. 2023

Four claims reproduced on the dataset, two partially, two not reproduced and 18
blocked, all 18 for missing data; `figs4-cortex-similar`, on cortical and
hippocampal recordings that are not public (`data: elsewhere`), is counted apart
and is blocked as `other`. One outcome, `fig2c-qp-after-cue`, rests on an
assumption, that a loss enters the regression as +1; with signed losses it would
not be reproduced. Both verification rounds agreed with all 27 outcomes, the
first giving `figs4-cortex-similar` as blocked for missing data where the record
has `other`, and there was no third round. It pins version 1. The paper,
Collomb-Clerc et al., "Human thalamic low-frequency oscillations correlate with
expected value and outcomes during reinforcement learning" (Nature
Communications, doi:10.1038/s41467-023-42380-6), records from 48 thalamic sites
in 8 patients with epilepsy who learn to win or to avoid losing money, and
reports that low-frequency oscillations (LFO, 4 to 12 Hz) rise with expected
value before the choice, more so for punishment, and after the outcome go
positively with expectation and negatively with the outcome, the two components
of a prediction error. The claims were written from the version of record
without its figures or its supplement, which could not be fetched, and the
paper's code is available only on request. Only the behaviour and the cue-locked
LFO could be tested; every claim on activity before the choice or after the
outcome, on other frequency bands and on nucleus or side is blocked. The
accuracy claims reproduce with the paper's t-values (0.654 and 0.603 correct,
t(7) = 4.23 and 5.13), and the Q-learning model has the lower AIC (636.6 against
732.0) once the paper's two printed labels are read as swapped. Patients choose
faster for reward (p = 0.018), but the mean reaction times are 1679 and 2180 ms
against 1173 and 1726, so `fig1d-slower-punishment` is partial; per-patient
medians give 1172 and 1726 ms, and a reader asked in
`questions/collomb-clerc-2023.yaml` answered that they do not count, as the paper
mentions no median and the reading was proposed after its match was seen. LFO
correlates with punishment expectation in the reported window after the cue, but
with an estimate of 0.054 against 0.39; it also correlates with reward
expectation there, where the paper finds nothing, and the difference between the
two is not significant (0.033 against 0.41, pc 0.137 to 0.139). Round 1 found
that both associations are already present before the cue, that the permutation
test treats correlated sites as independent, and that the size of the estimates
cannot be compared fairly; in reply the regressions were also run with trial
number, previous outcome and session as covariates and with the trials of a
patient's six sites shuffled together. With the covariates the reward
association is gone from the window and punishment expectation exceeds reward
expectation from 0.36 to 0.98 s (pc 0.035 to 0.037), in line with the paper, and
with both controls no cluster overlapping the paper's windows is significant;
these checks are not the paper's method and changed no outcome. Round 2 found
sentences the outputs did not support, among them that slow change over the
session causes the effect before the cue, which were corrected. The author's
session took about 16 minutes, and the notebook ran in 46 s at first and 173 s at
the end. The first check of the entry failed on the block category of
`figs4-cortex-similar` and passed once that was fixed.

The choice-locked and outcome-locked LFO files hold only trial 1 of each patient
(1,824 rows each, 48 sites by 38 times), while the cue-locked file holds all 384
to 576 trials per patient (963,072 rows), so no regression across trials can be
run on activity around the choice or the outcome, which blocks most of the
paper's findings (major). Only power averaged over 4 to 12 Hz is deposited, not
the power by frequency behind Figures 2a, 2b, 3a and 3b or the delta, beta and
gamma power behind Figure 4 and the model comparison (major). The LFO values are
z-scored across trials at each site and time point, which the dataset does not
say and which differs from the trial-wise z-score over 10 s in the Methods, so
regression estimates cannot be compared in size (major). In patient 3 the
cue-locked LFO of all six dipoles is nearly the same (pairwise correlations 0.89
to 0.99), for a reason the files do not give (major). The Dipole column (1 to 6)
has no description, so sites cannot be assigned to a side or nucleus (major). The
trials the paper excluded, on average 6.1% per patient, are not marked, the
header of the cue pair column in `Behavior.csv` says 1/2/3/4 where the values run
from 1 to 24, and one trial (patient 6, session 5) has a reaction time of 0 (all
minor). In the paper, the AIC of 642 is printed for random responding and 732 for
the Q-learning model, in a sentence that says the model has the lower AIC. The
questions put to the paper's authors are whether reaction times were summarised
as per-patient medians, whether losses enter the regressions as -1 or +1, over
which trials Q and R were z-scored and which Q was used, in what units the LFO was
regressed, and whether slow change over a session and the correlation between a
patient's sites were checked.

The author's points on the protocol: it asks for `data: dataset` and
`data_missing` where data are not public, but the claims file marks
`figs4-cortex-similar` as `elsewhere` and the checker rejects `data_missing`
there, so `other` was used; it has no rule for a claim of absence of which only
one of three epochs can be tested, and `figs2-s3-no-nucleus-side` was blocked
with the cue-locked result shown; it does not say whether data rebuilt from
another file can decide a claim, and the 49% of cue-locked trials re-aligned to
the choice were shown as exploratory only; it has no rule for expected estimates
when the deposited data have a different scale, and the tolerance was applied as
written; it is unclear whether a criterion narrower than the paper, as in
`fig1d-slower-punishment`, is a misreading or a missing detail, and a reader was
asked; and "overlaps the window" has no minimum, so an overlap of a single time
point in one reading of `fig2c-no-qr-after-cue` was counted and flagged.
