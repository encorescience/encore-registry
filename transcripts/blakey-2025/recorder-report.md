I've written `docs/pilot-notes/blakey-2025-01.md` and `summaries/blakey-2025-01.md`. Nothing else was changed or committed.

`targets/dandisets.json` has no entry for OSF:qr6ne, so there was no `catalystneuro` field to read. The dataset-findings paragraph therefore does not open with the CatalystNeuro sentence.

The checkout also has untracked files at the repository root that I didn't create (`.bashrc`, `.profile`, `.idea`, `.mcp.json`, `scripts` and others). The attempt's author noted them too. I left them alone, but make sure the workflow doesn't commit them.

---

# blakey-2025, Blakey et al. 2025

Twenty-one claims reproduced and one blocked, `coding-reliability`, for
missing data. One outcome, `first-latency-species`, rests on an assumption:
that action is coded 1, 2, 3 in the first-trial latency models, as in the
workspace's hes1.data and the script's stored fits, though the script's line
1276 recodes it to -1, 0, 1. The first verification round agreed with all 22
outcomes, then with `first-latency-species` partially reproduced, and found
that `mixed.kenward_roger` gave Kenward-Roger results that changed with the
scale of sigma2; in reply the function was fixed and checked on synthetic
data under five seeds, passed the ML fit's covariance as V0 as emmeans does,
and with the stored fits' coding of action the children against pigs contrast
gave t(5.07) = -3.21, p = 0.052, the paper's, which moved the claim to
reproduced (assumed); under the script's recoding it gives p = 0.043 and
would fail. The second round agreed with all 22, and nothing was proposed
after it, so there was no third round. It pins the OSF version of
2025-08-01T17:03:07.136834. The paper, Blakey, Rafetseder, Melis, Veit and
Viranyi (Child Development, doi:10.1111/cdev.70020), tests 36 children aged
25 to 36 months, 39 companion dogs and 21 Kune Kune pigs who see a Reliable
and an Unreliable informant indicate a reward by crouching, lifting and sound
actions, and reports that evidence following did not differ between the
informants, that it declined across actions, more steeply in children than
in dogs and pigs, that dogs followed more than pigs (90.9% against 57.6%),
that by the sound action children and pigs were at chance while dogs still
followed in over 75% of trials, similar results in the first trials, that
peeking lengthened choice latencies, and no preference for the Reliable
informant in the Transfer tasks. The claims were written from the version of
record and its Supporting Information, with the analysis script on OSF,
pinned by its hash, read for method details. R cannot be installed in the
registry's locked environment, so the GLMMs and LMMs were fitted with
`mixed.py`, which minimises lme4's deviances in JAX, and the model data were
rebuilt from the trial table, as the script starts from objects of its R
workspace that it does not build. The inclusion counts (36, 39 and 21
included, 7, 15 and 14 not meeting the criterion) reproduce exactly, and the
evidence following models give chi2(11) = 59.72 for all trials and 33.44 for
561 first trials, with the log-likelihoods the script prints. The slopes over
action are -1.215 in children, -0.297 in dogs and -0.269 in pigs, and the
estimated probabilities to follow are 0.909 in dogs and 0.576 in pigs.
`latency-full-null` gives chi2(11) = 17.50, p = 0.094, 1.98 below the paper's
19.48 and just outside the tolerance of 1.95, as the script's null stopped
short of its minimum; the criterion decides on p. The dog and pig mean ages of
`sample-demographics` could not be tested, and the inter-rater kappas and
ICCs of `coding-reliability` are blocked. Round 1 also found that the
first-trial latency null stopped short (chi2 38.87), that the REML fits of the
reduced models disagreed with the script in places, and that the workspace
was not read; in reply `rdata.py` was written to read it, which showed its
model data hold the trials rebuilt here and its null.hes2 stopped short, and
the coding of action and restarts from variance parameters at 0 gave the
paper's chi2(11) = 36.898 and every first-trial latency F test. Round 2 found
sentences the outputs did not support, among them that the fixed-effect
estimates equal those the script prints, when only log-likelihoods had been
compared; a cell now compares them with the stored fit full.cue2.wpc (within
0.0001, SEs within 0.015). The notebook ran in 18.4 min at first and about 23
min at the end. Parsing the workspace with `rdata` and `pyreadr` failed in
the first run, and lmerTest's Type III F tests for terms inside interactions
were not implemented, so the species and species x action F tests of the
all-trial latency model were not computed. The OSF API returned intermittent
500 errors, and retries were added.

The inter-rater reliability codings (three raters for every child, two for 12
dogs and 10 pigs) are not deposited; the table holds one coding per trial, and
the workspace's 196 objects hold none either, so the agreement the paper
reports cannot be checked (minor). The age columns (age_y, age_m, age_d) are
empty for all 54 dogs and 35 pigs, though the paper reports their ages, and
the R workspace's tables lack them too (minor). In 4 of the 284 first
Unreliable trials of the included subjects (C9U of dog1, dog18 and dog53, L7U
of dog18) the reward was on the indicated side and misleading.indicator is
"not misleading", while the paper says the Unreliable informant's first trial
in each action always misled, and one other Unreliable trial (pn053, C14U) is
labelled misleading though its reward side equals its action side (minor).
transfer.approach.1, .2 and .3 hold "Left " and "Right " with a trailing space
(549 values), so a comparison with "Left" fails without an error (minor). The
data dictionary names the roles "Reliable A", "Reliable B" and "Unreliable"
without saying that "Reliable A" is the paper's Demonstrator (minor); two
choice latencies are near zero (pn023 C7B 0.001 s, pn024 S10B 0.005 s), which
the script keeps (minor); and the workspace holds two tables of a
questionnaire the paper does not use and the project does not describe
(minor). On the paper's side, the script recodes action in the first-trial
latency data to -1, 0, 1 while the stored fits whose outputs the paper reports
were made with 1, 2, 3, and run as written it gives chi2(11) = 38.87 and p =
0.043 for children against pigs; the script's null model for latency over all
trials stopped below its maximum, which makes the reported chi2(11) = 19.48, p
= 0.053, a chi2(11) = 17.50, p = 0.094, with the same conclusion; the script
does not build the data objects it starts from, and its comments give 548 and
549 rows for the first-trial data where the objects hold 561; and the Results
give the species effect on first-trial latency as chi2(2) = 35.90, which Table
S6C and the script give as a Satterthwaite F. One question is put to the
paper's authors: whether the first-trial latency models were fitted with
action coded 1, 2, 3, as the stored objects show, and whether that coding is
intended.

The author's points on the protocol: it assumes the paper's software can run,
and reimplementing R and lme4 is not covered; its seed rules do not address
fitting mixed models from several fixed starting points, and no seeds were
set; it does not say how to treat an expected value that is off because the
paper's own fit did not converge, and the criterion's p value was followed; it
has no rule for model data the deposited code builds only in a binary R
workspace, and the data were rebuilt from the CSV and checked against the
printed log-likelihoods; and its file-reading guidance does not anticipate the
intermittent 500 errors of the OSF API, for which retries were added.

---

The paper's main findings held up in this data, with the authors' mixed models refitted in Python because R could not be installed. Children, dogs and pigs followed the Reliable and the Unreliable informant alike, and their evidence following declined across the actions, more steeply in children than in dogs or pigs; first trials showed the decline too. Dogs followed more than pigs, by the sound action only dogs still followed above chance, and the Transfer tasks showed no preference for the Reliable informant. Of the minor claims, the first-trial latency contrasts match only under the action coding of the authors' stored fits, and inter-rater agreement could not be tested, as the second raters' codings are not deposited.
