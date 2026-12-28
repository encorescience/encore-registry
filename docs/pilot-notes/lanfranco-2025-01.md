# lanfranco-2025, Lanfranco et al. 2025

Nineteen claims reproduced on the dataset, one partially, one not reproduced
and 14 blocked, all 14 for missing data. No outcome carries `assumed`, though
two rest on assumptions stated in prose: `exp1-mratio-bayes-anova`, on the
fixed-effect prior scale of 0.5 the paper states, and
`exp3-rt-no-asynchrony-effect`, on rows 25 to 65 being the 41 participants
with post-decision times. The first verification round agreed with all 35
outcomes, and so did the second; nothing was proposed after it, so there was
no third round. It pins the project's state of 2025-11-20T00:22:42.583151, with
all 12 files at version 1. The paper, Lanfranco, Katyal, Hagerdal, Luan, Nos
and Ehrsson, "Conscious awareness, sensory integration, and evidence
accumulation in bodily self-perception" (PNAS 122), has participants who pass a
rubber hand illusion test choose which of two rubber hands, one tapped in
synchrony with their hidden hand and one at an asynchrony, feels most like
their own, and rate the clarity of that experience on a 3-point Perceptual
Awareness Scale (PAS). It reports that body ownership sensitivity (d') and
perceptual awareness sensitivity (meta-d') rise with asynchrony and exceed
chance from 31 ms (Experiment 1), that awareness efficiency (M-ratio) stays
constant, that rotated rubber hands abolish discrimination (Control Experiment
1), that awareness efficiency is lower for visuotactile simultaneity of wooden
blocks (Control Experiment 2), that d' and meta-d' rise with the number of
touches (Experiment 2), and that HDDM drift rates rise with asynchrony while
the v-ratio stays constant (Experiment 3). The claims were written from the
version of record and its SI Appendix; the paper's only code link is the
dataset itself, which holds no code, and the claims check made 10
corrections, among them that the Experiment 3 error degrees of freedom of 120
fit a repeated-measures design on 41. The deposit holds one value per
participant and condition, so the attempt tests the deposited indices as they
are, and the readings that need trial data (edge correction, the 1/sqrt 2
scaling, fit padding, pooled trials) could not be run. The Experiment 1 means
and SDs match Table S2 to the third decimal, and every frequentist test on
Experiments 1 and 2 and Control Experiment 1 gives a statistic within
tolerance of the printed one, the largest gaps F = 2.398 against 2.34 and F =
4.202 against 4.02. `exp1-metad-above-chance-from-31ms` is partial, as its
t-tests all hold but the 52 ms BF+0 is 3.543 against 4.5 +- 0.45.
`exp1-mratio-bayes-anova` is not reproduced: with the stated priors (r scale
0.5 fixed, 1 random) BF01 is 1.430 against the printed 6.199, which only a
fixed-effect scale from 0.951 to 1.024 gives. The hierarchical M-ratio claims,
the HDDM drift and boundary, the v-ratio drift and the seven Control
Experiment 2 claims are blocked; `exp3-vratio-constant` reproduces on the 40
deposited participants under both designs and both directions of the ratio.
`exp3-rt-no-asynchrony-effect` is blocked as the post-decision times are not
deposited, but its decision-time half holds between groups (p = 0.053, 0.119
and 0.382) and fails under repeated measures (F(3, 120) = 26.7 and 20.4), the
design the printed degrees of freedom fit. Round 1 found that this half was
run but left unjudged, that only a prior scale near 1 matches 6.199, that the
text understated how well the row order of the d' and meta-d' tables is
established, and that the Experiment 2 interaction sphericity was not shown;
in reply the decision-time verdicts, a grid of BF01 over fixed-effect scales
(0.796 to 21.77), a test of 2000 shuffled row orders and the Mauchly tests
were added, and two claims-file misreadings went to a reader in
`questions/lanfranco-2025.yaml`. Round 2 found sentences the outputs did not
support, among them that every frequentist test gives the printed statistic,
and a check of the Bayes factor helper that no output showed; these were
corrected and the check printed, and a third question on the Experiment 3
designs went to a reader. The author's run took about 21 minutes (05:09 to
05:30 UTC) and the notebook runs in about 27 s; pdftotext and nbconvert were
missing from the development environment, so the SI was read with pypdf and
the trial runs used nbclient.

The project holds only aggregated tables, one value per participant and
condition, with no trial-level choices, PAS ratings or response times, no
post-decision response times and no drift or boundary estimates, so the
hierarchical M-ratio fits, the HDDM and the drift of the v-ratio fit cannot be
repeated; seven claims are blocked by this (major). Control Experiment 2, the
wooden blocks and simultaneity task, is not deposited, and the seven claims
that need it are blocked, including the comparison the paper uses to argue
that conscious access is specific to body ownership (major). The Data
Availability statement says the data "along with custom code" are on the
project, but it holds only CSV and Word files (minor). There is no README or
data dictionary, the one control folder is named "Control Experiment" though
its contents show it is Control Experiment 1, the tables carry no participant
identifiers, so rows are matched across files only by position, and the unit
of the response times and the direction of the v-ratio are not stated
(minor). The v-ratio table holds 40 participants where the paper reports 41,
and the paper's own F(3, 156) fits 40 (minor). The deposited exclusion
criteria require scores "1 or greater" and use control items 5 to 9, where the
paper requires more than 1 and Q4 to Q9, and they add exclusions for more than
50 identical 2AFC or PAS responses in a row (minor). In the paper, the
Experiment 2 meta-d' Greenhouse-Geisser degrees of freedom (2.22, 86.95) read
as a misprint of 2.02, the touch effect F = 4.02 as a misprint of 4.20, the
Fig. 4C and 4F legends give Bayes factors of 0.327 to 1.38 where the data give
1008 to 1.7e6, the SI gives 45 participants for Experiment 2 where the main
text and the data have 44, and the Experiment 1 ANOVAs are printed uncorrected
though Mauchly's test is significant for both. Two questions are put to the
paper's authors: which prior scale and software gave BF01 = 6.199, and which
sample and design gave the Experiment 3 response time F(3, 120) = 0.646.

The author's points on the protocol: several readings the claims file names
need trial data and cannot be run, and the deposited indices were tested with
a deviation recorded; it does not say whether a claim with one testable and
one untestable half is blocked or partial, and `exp3-rt-no-asynchrony-effect`
was blocked with its decision-time results given; it has no rule for a printed
statistic that the stated prior does not give but another prior does, and the
criterion was applied as written with the other priors as variants and a
question to the authors; and its clock check does not apply to aggregated
tables with no time series.
