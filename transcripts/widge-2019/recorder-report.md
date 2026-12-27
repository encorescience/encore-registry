# widge-2019, Widge et al. 2019

Seventeen claims reproduced on the dataset, seven partially, eight not
reproduced and seven blocked, all seven for missing data. Three outcomes rest
on an assumption: `fig3cd-task-theta-aifg`, that theta above baseline for the
entire period is about all trials together,
`results-aifg-largest-theta-effects`, that the task effect is measured from 0
to 400 ms after the task stimulus, and `figs4c-resting-theta-per-subject`, that
a change is one with p < 0.05 over a subject's epochs. Three are marked
sensitive to the seed: `fig3d-dbs-theta-aifg-resp`,
`figs1-no-eeg-dbs-interference-interaction` and
`fig4g-interference-arousal-only`. The first verification round agreed with all
39 outcomes, then 16, 6, 10 and 7, but raised problems that bore on them; in
reply `figs3-dbs-theta-left-favored` moved from not reproduced to reproduced
and `fig4g-interference-arousal-only` from not reproduced to partially
reproduced. The second round agreed with all 39, and nothing was proposed after
it, so there was no third round. It pins version 1.1.2. The paper, Widge,
Zorowitz, Basu, Paulk, Cash, Eskandar, Deckersbach, Miller and Dougherty, "Deep
brain stimulation of the internal capsule enhances human cognitive control and
prefrontal cortex function" (Nature Communications,
doi:10.1038/s41467-019-09557-4), tests 14 patients with DBS of the ventral
capsule/ventral striatum (VCVS), ON and OFF, on the Multi-Source Interference
Task (MSIT) with emotional pictures, with EEG analysed in 8, and reports faster
responses with DBS, more theta power in medial and lateral PFC, and a theta
change that tracks the clinical response. The claims were written from the
version of record and its supplement, and the authors' code (EMOTE-afMSIT) was
read for parameters the Methods leave open. The behavioral claims that need no
picture ratings, the sensor and source EEG claims, the resting EEG and the
clinical correlations could be tested; the three claims on the subjects' own
ratings, the three on the EEfRT effort task and the one on epilepsy patients
could not. The behavior reproduces: interference slows responses by 223.9 ms
(224 in the paper), DBS speeds them by 36.9 ms (34), a match in size that
depends on the outlier rule, and the error rates are 1.74% and 1.69% exactly.
At FCz, which needs no head model, both evoked potential claims reproduce. In
left aIFG the DBS theta cluster around the response runs from -179 to 91 ms
(-199 to 120 in the paper; corrected p = 0.042, significant under three of five
seeds), but the one after the stimulus covers 50.5% of the decision period
against the 90% asked for, and neither is significant without sub-01. Summed
over the two time-locks, DBS clusters are found in 8 labels in theta and 4 in
alpha and beta, where the paper has 3 in those two bands, and Fz ranks third of
46 channels for task theta, behind its neighbours AF1 and AFz. Theta in left
aIFG does not correlate with the depression score change (r = -0.21 against
0.76), and it separates responders with an area of 0.60 against 0.87. With the
normalization of the authors' code the area is 0.867 and
`fig3ef-dbs-specific-to-theta`, `figs4a-no-interference-theta-fz` and
`figs6-theta-rt-correlation` would reproduce as well, while the depression
correlation (r = 0.60, p = 0.12) would still not be significant. On source
evoked potentials, left dACC has no significant interference cluster and DBS
has 18 clusters in nine labels where the paper has none; these claims rest on
head models built from the deposited MRI in place of the paper's, so the record
says the failures cannot be assigned to the paper. Round 1 found that the head
models were only weakly tested, that the registration of sub-01 was unverified,
that the normalization decides several outcomes and that the partial rule for
`figs7-interference-alpha-beta-timing` was the author's own. In reply the cap
of sub-01, which a fit to the scalp alone turns back by 20 degrees, was
registered with the help of the other seven caps, the noise covariance was
computed as in MNE-Python 0.12, as by the author's account version 1.13 gave
results that differed between processors, and variants of the head model, runs
without sub-01 and tests with 10,000 permutations were added;
`fig4g-interference-arousal-only` does not survive the last. Round 2 found that
effects of the seed were reported as effects of a variant and that the two
changed outcomes were credited to the registration without support; in reply
every variant was run under its own claim's seed, and a run that changes the
registration alone showed that both outcomes do rest on it. The author's work
ran from 13:27 to about 15:40 UTC, and the notebook took 21 minutes at first
and 27 at the end. Nothing failed in the final run.

The subjects' own valence and arousal ratings, which the paper uses in its
behavioral model and as covariates of every EEG regression, are not in the
dataset; the valence and arousal columns hold the published norms, the same for
all 14 subjects (major). The source time courses that the Data availability
statement says are deposited are missing, as are the head models, which the
README says can be shared on request, the electrode coregistration and the
EEfRT data (major). The digitized fiducials of sub-01 are wrong: the nasion is
25 mm in front of the line between the ears, against 95 to 117 mm in the other
seven recordings (major). In sub-06, sub-07, sub-08 and sub-10 the MSIT
stimulus follows the picture by 0.716 s, against 0.416 s in the other ten and
the 0.4 s stated, and three of the four have response times above the 1.5 s a
trial is said to allow (53 trials, up to 2.7 s), with the two task versions not
described (major). Four findings are minor: seven of the eight concatenated
task recordings mark the extra head points as EEG electrodes (168 to 229 points
for 60 electrodes); missed trials are coded -1, x or -3 where the sidecar says
NaN, so a mean response time taken from the column as it is comes out too low;
the recording of sub-13 has 16 s set to exactly zero, which the README of the
derivatives does not mention; and 142 of the 160 FreeSurfer label files have
zero in place of all vertex coordinates. The published code divides each
trial's power by its own median over time and takes the baseline as a median,
which the Methods do not describe and which changes outcomes here. The outlier
rule for response times keeps 3821 trials as the code reads it and 3857 as a
density, where the paper keeps 3785. In the paper, the resting recordings are
given as at least 2 min and as 1 min each with eyes open and closed, where the
deposited ones last 61 to 106 s; resting data are said to be collected in four
subjects and analysed in five; and the 72 ms and 59 ms printed in Supplementary
Figure 1 do not fit the lines drawn there. Six questions are put to the paper's
authors: whether that version of the code made the published figures, which
outlier rule and order of exclusions give 3785 trials, on what scale the 72 ms
and 59 ms are, whether theta above baseline refers to all trials or to each DBS
state, how the labels were ranked to call anterior IFG the largest, and what
counted as a change in resting theta in one subject.

The author's points on the protocol: it does not say which seed applies when
several claims use one test, and giving each claim its own in place of one per
test family moved `fig3d-dbs-theta-aifg-resp` from not reproduced to
reproduced, a change made before the new result was seen; some readers need a
file path where no files may be on disk, and temporary files in memory were
used; it does not say when a substitute for missing head models is acceptable
and when to block; it does not cover a missing input that is only a covariate,
and the claims about ratings were blocked and the norms used elsewhere; it is
unclear whether `assumed` applies when the criterion itself makes the choice;
`handover` removes conclusions but not outcomes printed by code, so the
verifier can see them; and it gives no place for corrections made after early
results were seen, of which three source steps were listed as deviations.

The paper's main behavioral finding holds up in this data: deep brain stimulation of the internal capsule speeds responses in a conflict task without changing the error rate. Its main EEG finding holds in part: stimulation raises prefrontal theta power, but in left inferior frontal cortex the increase covers about half of the decision period and depends on one subject. The link between theta change and clinical response did not reproduce, most likely because the published code normalizes power in a way the Methods do not describe. Stimulation also altered source evoked potentials, unlike in the paper, but the original head models are not deposited. The effort task could not be tested, as its data are missing.
