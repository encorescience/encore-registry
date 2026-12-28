# majumder-2026, Majumder et al. 2026

Twelve claims reproduced on the dataset, eleven partially and ten not
reproduced, and twelve are blocked, all for missing data; the 20 claims on
data elsewhere, 18 on the paper's Source Data file and two on its model code,
are counted apart, with 17 reproduced, two partially reproduced and
`fig2e-sltp-blocked` blocked as `other`, because the file the claim names has
no sheet for it. Eleven outcomes rest on an assumption, ten of them on the
dataset, and eleven are marked seed sensitive. The first verification round
agreed with 58 of the 65 outcomes; the author took five of the other seven
(`fig4a-predictive-mode` to reproduced, `fig1e-expert-execution` and
`fig6f-invariant-mode-reduced` to partial, `fig3i-slope-days12` and
`figs12-two-modes-variance` to not reproduced) and kept
`figs9-baseline-prelick` and `figs9r-proportions-unchanged` as partial, since
separate parts of each criterion hold. The second round agreed with all 65 and
nothing was proposed after it, so there was no third round. It pins version
0.260705.1606. The paper, Majumder and colleagues, "Complementary roles of
cell-type-specific plasticity in shaping neocortical dynamics for learning
action timing" (Nature Communications, doi:10.1038/s41467-026-74869-1), trains
mice to delay a lick after a cue, blocks CaMKII-dependent plasticity in cell
types of ALM with paAIP2 and blue light, and records ALM with silicon probes.
It reports that plasticity in PT neurons, and not in IT or CT neurons, is
needed to learn the delay, that the cue response predicts lick time and is
reshaped over training, that population activity has a lick-time-predictive
and an invariant mode resembling PTlower and PTupper activity, and that
blocking plasticity in each cell type changes the activity differently. The
claims were written from the version of record, its supplement and the two
MATLAB files the authors publish, which hold no code for the regression, the
modes, the bootstrap or PCA; the main article's PDF was not supplied, so
p-values printed only in some panels of Figures 3, 5 and 6 were not read. The
behavioural claims of Figures 1 and 2 were tested on the authors' own values
per mouse and day and all reproduce but for the expert mice of Figure 1e and
the slice claim of Figure 2e. In the recorded mice too, paAIP2 in PTupper
(0.312 s) and PTlower (0.326 s) neurons gives earlier licks on day 3 than
control (0.786 s), and in IT neurons (0.688 s) it does not. The share of cells
encoding lick time rises from 0.045 on day 0 to 0.135 on days 1-2 and is 0.047
in experts, though day 0 is at chance only against the nominal 0.05, as
shuffled trials give 0.0024. Later licks follow weaker cue responses on days
1-2 and day 3, with days 5-6 missing; the slope on days 1-2 is -8.6 spikes/s
per s against -11.4 with a tolerance of 1.7, and it is flatter in experts
without significance (p = 0.31). The spread of the lick-time coefficient falls
from day 0 in every later stage, but the spread of shuffled trials falls too,
and relative to it no later stage is significantly below day 0. The two modes
explain 67.4% of activity against 55.1%, and none of 12 readings comes within
tolerance. The invariant mode is weaker in PTupper mice, 14.6% against 38.0%,
which passes in 10 of 12 readings but not in the main one (p = 0.018 against a
level of 0.0167). The angle and amplitude claim of Figure 4d fails with
projections scaled per session, as the Methods say, and passes under every
seed when they are scaled once for the pooled cells, as the legends suggest;
under the claim's seed the contrast between PTupper and control angles is not
found with either scaling. IT mice have the lowest variance on the first
component, as in the paper, but short of the level (p = 0.054 against
control). The twelve blocked claims include all six on opto-tagged PT neurons,
the maximum lick time of days 5-6, and those that need videography, histology,
slice recordings or the expert mice with paAIP2. Round 1 found that the choice
of cells for the modes had counted IT mouse SM252, which the paper's count
leaves out, that uncued licks were averaged over fewer trials than cued ones,
and that spikes before late licks were cut off; in reply the modes were moved
to all pyramidal cells, a comparison with equal trial numbers was added, which
leaves the predictive-mode part of `figs13de-uncued-licks` weak, and the
spikes missing before 492 of 2209 uncued licks were restored. Round 2 found
sentences the outputs did not support, which were corrected, and that session
SM240_20230303 has its predictive axis turned round by the scaling; variants
without that session, on the trials of the engaged window and with at least 15
trials per type were added and no recorded outcome changed, though
`fig4a-predictive-mode` would be partial with 15 trials. Three questions on
the claims file went to a reader in `questions/majumder-2026.yaml` in the
first revision. The notebook ran in about 4.5 minutes at first and in 548 s at
the end. The publisher's site returned errors and Europe PMC timed out, so the
Source Data file was read from PubMed Central's open access copy; nothing
failed in the author's final run.

A large part of the electrophysiology the paper says is in this dandiset is
not there (major): it has 10 of the 30 control mice in training, on days 0 to
3 of the paper's 0 to 6, and lacks the 20 opto-tagging mice behind Figure 5,
the tag labels and light-pulse times, the 4 expert mice with paAIP2 (20
sessions) and the videography. 28 files labelled WT hold 4229 light trials,
about a quarter of the trials of those sessions, in seven mice, with the light
description and location given as 'NA' and no mention in the paper (major); in
ZY93 the light lowers the multi-unit rate just after the cue, from 39 to 6
spikes/s in one session, so an analysis that takes all trials as control would
be wrong for them, and the attempt left them out. The other findings on the
data are minor. The IT group holds 934 putative pyramidal cells where the
paper has 741, and without mouse SM252 the total and the three daily counts
match exactly; the expert group holds 1665 against 1623, and 1624 without
ZY93. The paper appears to count these mice and not their cells. The median
lick time of SM252 on day 3 is also 0.82 s from the value in the Source Data,
which the files do not explain. All 199 files give the stimulus as paAIP2
manipulation in ALM with light of 637 nm, control mice included, where the
paper used 470 nm for paAIP2, and the files of paAIP2 mice do not say when the
light was on. The times are on a made-up clock with one trial every 20 s,
which only the authors' example code explains, the column descriptions do not
state that FirstLick is measured from the cue, and the training day has to be
worked out from the dates and delays. 89 cue trials in 14 files have neither a
lick time nor the no-lick flag, and 308 trials in 19 files have no cue onset.
In the paper, the p-values of Supplementary Table 3 for Figure 2j do not
follow from the Source Data (PT knockout on day 2, 0.8357 against 0.0002),
though the sheet agrees with the figure's conclusion; the expert slope of
Supplementary Figure 1j is 1.91 on the Source Data where the legend prints
1.00; the sheets of Figure 1c and Supplementary Figure 1i also disagree with
Supplementary Table 3; and Supplementary Figure 14 counts about 10 components
for 90% of the variance where its own curve reaches about 65 to 70%. The model
code ramps the cue input down after 40 ms where the Methods say it is constant
for 200 ms, and with a constant input the weakest input also leads to a lick.
Eight questions are put to the paper's authors: how the projections were
scaled and which cells and sessions entered, how activity explained is reduced
to one number, what the unit of the Kruskal-Wallis tests is, how the CV is
taken when the mean response is negative, what the bootstrap of Figure 1e
resamples and tests, whether time-scaled rates are per scaled or per real
second, whether the encoding proportions use all pyramidal cells and a paired
test, and whether the spread of the lick-time coefficient falls more than the
wider range of lick times later in training would give.

The author's points on the protocol: it blocks a claim when the attempt's
chance rate is far from the paper's, and the paper's line at 0.05 was read as
the nominal level and nothing was blocked; a claim marked `elsewhere` whose
named file lacks the data cannot be given `data_missing`, so `other` was used;
judging a claim of absence on the paper's test as written does not help when
the test itself is unclear, and those cases were treated as assumptions; it
has no rule for criteria that name days the dataset lacks, and claims of
change were capped at partially reproduced while claims of no change were
judged on the days present; "the criterion decides" conflicts with counting a
weaker effect as partial, and the criterion was followed; it does not say
whether a result in the right direction but outside tolerance is partial, and
the author called it partial, which round 1 changed; it does not cover a
criterion that lists open readings without a main one, and for
`fig6f-invariant-mode-reduced` the one named for
`fig6e-predictive-mode-preserved` was used; and it does not say what to do
with undocumented conditions in the data, where the light trials were excluded
and expert results without ZY93 shown where they decide a claim.
