I wrote both files and changed nothing else. One thing differed from the instructions: this dataset's entry is in `targets/osf.json`, not `targets/dandisets.json`. Its `catalystneuro` field is empty, so the second paragraph doesn't open with the CatalystNeuro sentence. The summary is 117 words. `git status` also lists some dotfiles, `.idea`, `.vscode` and `scripts` as untracked; I didn't create them, and they shouldn't go into the commit.

# fleming-2026, Fleming et al. 2026

Twenty claims reproduced on the dataset and one, `iauc-other-symptoms-none`,
not reproduced; the four validation claims that also use the 52 participants
of a later study with the same glucose protocol (OSF:rcusg, `with_inputs`) are
counted apart, and all four reproduced. No claim is blocked. Ten outcomes rest
on an assumption, nearly all on a detail the authors' code settles where the
Methods do not: the code's attention rule, the initial Q values of the
authors' Stan files, the end of the glucose window, the code's definition of a
win, and the rule that picks the 52 rcusg participants; three depend on the
seed. The first verification round agreed with 24 of the 25 outcomes and gave
`iauc-other-symptoms-none` as not reproduced where the record had reproduced;
the author took it. The second round agreed with all 25, and nothing was
proposed after it, so there was no third round. It pins `Data and code.zip` at
version 1, the only version, and records the project time,
2025-11-06T17:10:33.571722, as the version. The paper, Fleming, Sharma, Lewis,
Whalley and Nord, "Metabolism and the Mind: Investigating the Link Between
Glucose Control and Reinforcement Learning in Humans" (Biological Psychiatry
Global Open Science, doi:10.1016/j.bpsgos.2025.100645), gives 48 adults a 50 g
glucose drink tracked for 2 h with a Freestyle Libre 2 CGM and a probabilistic
selection task, fits a Rescorla-Wagner model with separate reward and loss
learning rates, and reports that poorer glucose control (higher iAUC) goes
with higher reward and loss learning rates, that iAUC rises with age, that the
reward learning rate goes with depressive symptoms, anhedonia and apathy, and
that affect ratings decline over training. The claims were written from the
version of record and its supplement; the authors' R and Stan code is in the
dataset and was read for method details, and Stan and rstanarm were replaced
by NumPyro and a Gibbs sampler with the same likelihoods and priors, with the
code's stan_lm R2(0.5) prior as a variant. Every claim could be tested. The
reward learning rate correlates with iAUC at r = 0.319 (90% HDI 0.239 to
0.401) and the loss learning rate at 0.233, the model comparison gives a
difference over its standard error of 16.19, and the iAUC rises with age at
0.0358 (90% HDI 0.0078 to 0.0642) in the primary sample. Three outcomes turn
on the initial Q values: under the other pairings the comparison ratio is
14.18, 8.71 or 3.17, and with 0.5 in the two learning rate model the outcome
sensitivity 66% HDI (-0.126 to -0.042) excludes 0 and the PHQ-9 correlation is
0.114 with an HDI from -0.037. Table S2's r = 0.15 is matched with the code's
window (0.153) and a window ending at exactly 2 h (0.157), not with readings
up to 2 h (0.123); win-stay matches with the code's definition (P(r > 0) =
0.862), while the claims file's definitions give 0.945 to 0.950 with those
windows. The not reproduced claim fails on apathy: iAUC with AES gives r =
0.155, 66% HDI 0.018 to 0.299, excluding 0 under every window, prior and seed.
Round 1 found that the AES pass came from Monte Carlo error under one seed, a
bug in the iAUC helper for a segment starting at baseline and falling below
it, that the attention rule was wider than the Methods', that the glucose
window and the initial Q readings were not all run, and that the reward
learning rate recovery fell below tolerance under two of five seeds (0.818,
0.822); in reply the regressions took 40,000 draws with flat-prior and
R2-prior variants, the bug was fixed (16 segments in 15 participants, at most
0.033 mmol/L x h), an interpolated window and both initial Q values were run,
the rank-normalised split-Rhat was added, and two questions went to a reader
in `questions/fleming-2026.yaml`, whether the exclusion criterion should name
the code's attention rule and whether win-stay should include the code's
definition. Round 2 found that the validation regressions did not yet do what
their deviations said, that four rcusg outcomes lacked the assumed flag, and
sentences the outputs did not support, among them an engagement HDI of -0.034
that no cell printed; these were corrected and the regressions rerun. The
notebook ran in 36.9 min at first, with peak memory 3 GB, after a first
development run died at 49 minutes when about 190 separately compiled NUTS
regressions used too much memory. The first revision's run took 105.5 min and
needed `--max-minutes 150`, and the second revision's runs took 81.0 and 80.8
min on a slower runner, the first failing the local 60-minute limit and the
second passing under the 120-minute limit of the pull-request check.

The task files' `correct` column records whether a trial was rewarded (it
equals points == 25 in every trial), not whether the better symbol was chosen,
as the analysis code takes it; the two agree in 70% of training trials, and the
zip describes no file's columns, so the questionnaire codings and attention
items are documented only by the code (minor). The CGM export holds 15-min
historic readings (4 to 9 per participant) and irregular scans (5 to 53), not
the readings every 2 min the Introduction describes, and the time of the
glucose drink is not recorded, so the first reading is taken as baseline and
time zero (minor). The code loads processed files by default but
`data/processed` is empty, so it does not run as deposited (minor). The Methods
exclude on the easy BAI check or both hard checks, but the code also excludes
on an easy check in the PHQ-9; participants 29, 34 and 36 fail only that one,
and the Methods' rule gives 1 attention exclusion and 50 participants against
the paper's 4 and 48. The code keeps glucose readings to about 2.2 h, its
adiposity model is iAUC ~ age + height x weight, not weight controlling for
height, and it holds no model of fasting glucose. The primary-sample adiposity
interval is printed as 0.01 to 0.04 where the data give 0.0148 (90% HDI -0.0103
to 0.0399), likely a lost minus sign. One rcusg height is entered as 1.7 and was
read in metres. Two questions are put to the paper's authors: which definition
of win-stay was used, and how the parameter recovery, the fasting glucose
analyses, the rcusg selection and the LOO comparison's "standardised units"
were done, as none of these is in the deposited code.

The author's points on the protocol: it has no rule for a method detail the
code settles when the claims file lists other readings, and the code's reading
was taken as an assumption with the claims file's readings shown; Stan and
rstanarm cannot be locked in a Python entry, so they were replaced and
recorded as a deviation; the five-seed rule is awkward when one model fit
feeds many claims, and five fits were shared by every claim using the
parameters; and the OSF instructions ask for a file's version while the record
pins the project's `date_modified`, so the file versions and SHA-256s were
pinned in the notebook header.

---

The paper's main findings held up in this data: participants with poorer glucose control after a glucose drink had higher reward and loss learning rates in a probabilistic selection task, the glucose response rose with age, and a higher reward learning rate went with more depressive symptoms, anhedonia and apathy. Several results rest on details settled only by the authors' code, and the link with depressive symptoms holds only with the starting values in the authors' Stan files. One exploratory null result did not reproduce: glucose control showed a small but consistent association with apathy, where the paper reports none. Minor claims on the sample, model fit and comparison, parameter recovery, affect ratings and task learning reproduced.
