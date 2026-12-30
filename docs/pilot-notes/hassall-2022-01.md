# hassall-2022, Hassall et al. 2022

Fourteen claims reproduced on the dataset, four partially and one not
reproduced, and none blocked; the 16 claims on data elsewhere are counted
apart, with six reproduced, two partially reproduced and eight blocked as
`data_unreadable`. Five outcomes rest on an assumption: four on where the
scaled regressor of the perception task ends, at the target time as in the
paper's code (P2) and not at the probe as in the Methods (P1), adopted because
only P2 gives the variance inflation of SI Fig. 9, and
`sifig4-pc2-shifts-latency` on the legend of SI Fig. 4 describing what was
plotted. Two are marked seed sensitive. Both verification rounds agreed with
all 35 outcomes and nothing was proposed after the second, so there was no
third round. It pins version 1.0.1, where the paper cites 1.0.0; the two hold
the same data. The paper, Hassall et al., "Temporal scaling of human
scalp-recorded potentials" (PNAS, doi:10.1073/pnas.2214638119), uses a
regression to separate EEG components of fixed duration from one that stretches
with the timed interval, and reports a negative, central scaled-time component
in four tasks (production, perception, prediction and decision making), a
higher scaling index for scaled-only than for fixed-only EEG, and a second
principal component (PC2) that follows response time. The claims were written
from the published article, the SI Appendix and the paper's code (commit
8d7b8a4), without the main figures. The dataset holds the production and
perception tasks; decision making was tested on 18 participants of OpenNeuro
ds002734 and the unmixing claim on the paper's simulation, while the six
prediction claims and the two that join prediction with decision making are
blocked, as the Dryad files refuse a download without an account (HTTP 401).
The behaviour reproduces, with produced intervals of 0.807, 1.634 and 2.319 s
as in the paper. The scaled component spans 39.1 to 86.7% of the interval in
production (36 to 87% in the paper) and 37.9 to 53.6% in decision making (36 to
55%), there with p = 0.0038 against the paper's p < 0.001. In perception it is
partial and borderline: under P2 the cluster spans 50.9 to 100% against 42 to
100%, three of five draws would reproduce it, and under P1 there is no FC1
cluster. The topographies claim is partial, as only one of four fixed-time maps
differs from the scaled one by both measures. The scaling index is higher for
scaled-only than for fixed-only EEG in all three tasks tested. PC2 has the
shape of the scaled component's derivative in 15 of 18 cases, which is partial.
PC2 follows response time in production (F = 5.20 to 10.18 against 6.18), but
in decision making only with the code's electrodes (p = 0.027, against 0.122
with those of the Methods). `sitable5-pca-variance-production` is not
reproduced, with PC1 at 75 to 81% of the variance against about 89% and PC2 at
9 to 13% against 4 to 5%. Round 1 found that the model-fit test can hardly
fail, that the choice of P2 was not justified in the notebook, that the
variance gap was unexplained and that no analysis without sub-11 and sub-12,
whose ICA lost many epochs, was shown; in reply the author showed that
surrogate EEG without a scaled component passes the paper's fit test and that
on held-out contiguous data the full model is not better in any task, so the
three fit outcomes are not evidence for a scaled component. Without sub-11 and
sub-12, `fig3a-scaled-component-production`, `fig3ab-topographies-distinct` and
`fig4b-scaling-index-perception` would get a lower outcome. With no penalty in
the regression and all 32 channels in the PCA, all six variances fall within
tolerance, which round 2 held to be a plausible cause and not a proven one.
Round 2 also found sentences the outputs did not support, among them a count of
122 trials that is 120, which were corrected, and that the paper's own result
should carry no weight in choosing P2, and that argument was removed. In
decision making, surrogates also show the scaling index difference in 5 of 5
cases with one formula and 4 of 5 with the other, so that outcome is weak
evidence for scaling. ICA and ICLabel were not compared with EEGLAB. One
question went to a reader in `questions/hassall-2022.yaml`, on the channel the
code reads for the decision-making index. The author's final run took 11.5
minutes for production and perception and 2.8 minutes for decision making, and
the last one about 14.5 and 3.5 minutes. Only the Dryad download failed, and 4
of 100 ICA runs reached the step limit without converging and were kept.

The labels in `task-temporalscaling_events.json` do not describe the event
codes in the recordings (major): codes 43, 53 and 63 are labelled "Participant
response" but mark the computer's second beep in perception, the codes labelled
correct and early feedback (44, 54, 64 and 45, 55, 65) occur in every one of
the 3,540 perception trials, the production feedback codes have no label, and
all 120 production trials of sub-02 have an fbCondition of 1 or 2, which the
description gives to perception only. The meaning can be worked out from the
behaviour tables. The other findings on the data are minor. The paper describes
20 university-aged participants of mean age 23.40, five male and two
left-handed, which are exactly the figures of sub-01 to sub-10; sub-11 to
sub-20 are aged 39 to 77, and over all 20 the mean age is 41.25. There are no
`events.tsv` files, so tools that read BIDS events find none.
`participantJudgement` is described as 1 yes and 2 no but holds 1 and 0. sub-02
has 240 trials where the others have 360, which neither the paper nor the
dataset says. The recording metadata name an actiCHamp Plus amplifier where the
paper names Synamps, and place both mastoids and the three ocular channels at
the position of Cz. Three stray production codes occur in perception trials,
two in sub-12 and one in sub-18. In the paper, the Methods and the code differ
on the end of the scaled regressor in perception, and the Methods, the SI Fig.
4 legend and the code give three different sets of electrodes for the
production PCA. The code for the decision-making scaling index reads channel F2
for the fixed-only and scaled-only EEG but C1 for the original, though the
difference holds at both, and the printed confidence intervals of the share of
samples removed divide the SD by n and not by its square root. The questions
put to the paper's authors are where the scaled regressor in perception ends,
which electrodes and rows entered the PCA and SI Fig. 4 and whether the
production regression behind them had a penalty, which formula gives the
scaling index, as its function `myrsquare` is not in the repository, when the
decision-making artifacts were marked and whether the original EEG of Figure 4
was re-referenced, and why 18 of the 22 participants with EEG in ds002734 were
used.

The author's points on the protocol: it says to pin the version the paper
cites, 1.0.0, but the task gave 1.0.1, which was used after showing that the
data are identical; no block reason names public data behind a login, and
`data_unreadable` was used; seeds are defined per claim though most claims
share one ICA and cross-validation, which were seeded from
`fig3a-scaled-component-production`; some criteria require every reading to
hold while the protocol allows adopting one, and a reading was adopted only
where the claims file allows it or the claim's own figure legend supports it;
it does not say how seed sensitivity combines with several readings, and
`fig3b-scaled-component-perception` kept the outcome of its own seed with the
flag set; it is unclear whether a reused dataset such as ds002734 belongs under
`datasets` or `inputs`, and `inputs` was used; findings about an input dataset
have no place, so the missing channel names of ds002734 are noted in the
notebook and the deviations; a claim that joins a blocked and a testable task
is blocked whole, and the decision-making half was shown without an outcome;
and no finding kind fits a paper that misdescribes its sample, so `other` was
used.
