# tisdall-2023, Tisdall et al. 2023

Fourteen claims reproduced on the dataset, three partially and two not
reproduced; the 19 claims that also use the covariates of the paper's own table
of participants on OSF (`with_inputs`) are counted apart, with 11 reproduced
and eight partially, and none is blocked. The link claim
`osf-participant-link`, which the author added and which matches all 175 rows
of that table to exactly one participant each, is left out of these counts and
reproduced. Six outcomes rest on an assumption, mostly on which reading of the
first-level models decides, and two are marked seed sensitive. Both
verification rounds agreed with all 39 outcomes and nothing was proposed after
the second, so there was no third round. It pins version 1.0.0. The paper, by
Tisdall and Mata (Cognitive, Affective, & Behavioral Neuroscience,
doi:10.3758/s13415-022-01060-6), scans 175 people aged 16.15 to 81.38 during a
balloon risk-taking task (BART) and a delay discounting task, and runs 768
specifications of the effect of age on behavior and on activation in nucleus
accumbens, anterior insula, medial prefrontal cortex (MPFC) and thalamus. It
reports that most age effects are null, that those found are mainly in BART
activation, and that the choice of outcome seems to matter more than the choice
of covariates. The claims were written from the version of record, the
supplement and the authors' five R scripts, which start from derived tables and
hold no scoring, preprocessing, first-level models or group maps. Every claim
could be tested, but with a Python pipeline in place of SPM12, with ANTs for
the normalization, and with an analysis mask at 0.2 of the global mean in place
of SPM12's default of 0.8. All claims on behavior alone reproduce. 646 of 768
specifications are null (624 in the paper), and the spread of the age effect is
0.112 over outcomes and 0.008 over covariate sets. The significant effects are
26 positive and 96 negative against 58 and 86, and `table1-significant-effects`
is partial only because other readings bring the negative count within
tolerance. All seven claims on single age effects in the brain are partial,
with the paper's direction but other counts of significant specifications,
among them 16 of 32 for MPFC in the parametric contrast and 2 of 32 for MPFC in
the delay contrast, where the paper has 32 for both. The paper's own table run
through the same code gives its counts exactly, so the differences come from
the activation values, which correlate 0.46 to 0.88 with the paper's. In the
group maps the insula, cingulate and prefrontal effects of the BART are found
but the accumbens increase is not (largest t 4.15 against a threshold of 5.18
in the average contrast); only 61 of the region's 153 voxels have data in all
participants, signal loss appears to weaken the effect, and most of the gap to
the paper is not explained. The two claims that no voxel differs, between
linear and exponential balloons and between two-week and four-week delays, fail
on four voxels each (FWE p = 0.018 and 0.021), and one reading of each gives
none. Round 1 found that the thalamus claim rests on a rule for the
coregistration of sub-013 added after results were seen, that the mask and a
single registration seed carried several outcomes, that the permutation test
was run only under the deciding readings and that alignment was not shown; in
reply the images of the 175 participants were run under a second registration
seed, which would turn `table1-permutation` (p = 0.044, then 0.052) and
`fig6-age-mpfc-delay` (2 of 32, then 0) to not reproduced, and the other checks
were added with no outcome changed. Without the rule for sub-013 the thalamus
claim has one significant specification (p = 0.0497), with it none (smallest p
0.051), and with the 0.8 mask it would not be reproduced. Round 2 found
last-digit differences between text and outputs and counts that had moved
between copies, most likely because `numpy` uses AVX-512 instructions where the
processor has them; the helper now fixes this and the text's numbers came back.
The author put one question to a reader in `questions/tisdall-2023.yaml`,
whether the mean of the two runs' means should be listed as a scoring of
adjusted pumps. The notebook ran in 52.5 minutes at first, against a limit of
60, and the two notebooks in 46 and 47 minutes at the end. OSF returned server
errors during the last runs, so the helper now falls back to OSF's storage
service for the same table and checks its md5. Three more registration seeds
and a comparison with SPM12 itself were not run, and the event timing in the
BART is not proven for every run.

The functional and T1w images are skull-stripped, and with SPM12's default mask
only 28% of nucleus accumbens, 59% of frontal medial cortex and 69% of thalamus
voxels are kept on average, with no accumbens voxel in one participant; neither
this consequence nor the mask used for the stripping is described, and images
with the skull are not in the dataset (major). The events column
`pumps_demean_type` is described as the demeaned number of pumps on a balloon
but holds the running index of the display minus the run's mean pumps per
balloon of that type; the two agree on 12% of displays, the column is missing
on 7643 displays, and its mean is -2.28, not 0 (major). Nothing in the dataset
says which participants the paper excluded or why: sub-042, sub-147 and sub-148
have all images but are not among the 175, and two of them exceed the paper's
motion limit while the third has little motion (major). Education, income,
numeracy and working memory, which the specification curve uses, are not in the
dataset (major), and its participant labels differ from the identifiers of the
OSF table with no mapping given, so rows could be matched only through age,
gender and task indices (major). Five participants have fewer than 80 delay
discounting trials (75 to 79), with trial numbers that run without a gap, so
the missing trials cannot be seen in the numbering (minor). In the paper, the
main text and equation A1 give 0.05 CHF per pump on linear balloons, where the
task paid 0.10 CHF on all 2213 cashed-out linear balloons, which gives the 7.00
CHF of Table B1; and the Results call the association of age with MPFC
activation for linear against exponential balloons positive, where the
Discussion, Figure B6 and the counts of Table 1 make it negative. In the table
the paper's code starts from, adjusted pumps are the mean of the two run means,
where the Methods define a mean over trials, and the proportion of immediate
choices leaves out trials without a response, where the text counts all trials
with a today option. The questions put to the paper's authors are which
definition of adjusted pumps was meant; how the pump number was demeaned and
whether `pumps_demean_type` was the modulator used, as with it and two sessions
two counts of age effects equal the paper's (24 of 32 for insula in the
parametric contrast and 16 of 32 for MPFC in linear against exponential
balloons) while MPFC in the parametric contrast stays at 16 against 32; whether
the two BART runs were modelled as one session or two; which onset vectors the
delay discounting model had and how the removed 4 against 6 week trials were
handled; which analysis mask and voxel size were used and whether the images
were stripped before or after the published analysis; and which atlas labels
stand for ventral striatum and ventromedial prefrontal cortex, and whether the
effect of pump number in the latter is a decrease.

The author's points on the protocol: the claims file is fixed but outside data
needs a link claim, and the other claims cannot list it in `depends_on` without
being changed, so the record says so under each; claims marked `dataset` also
need the paper's table to know the 175 participants, which was recorded as a
deviation; no rule covers the seed of a step that serves many claims, and one
shared seed was derived for the normalization, as five runs of the pipeline
would take over four hours; it does not say when replacing software is
acceptable and when a claim is `not_runnable`, and SPM12 was replaced with the
deviation recorded; some criteria accept any reading and others name a deciding
one, and each was followed as written; no rule covers fixing the pipeline after
seeing results, and the late check that affects only sub-013 and moved the
thalamus claim from not reproduced to reproduced was disclosed; "Do not
download files to disk" does not mention derived results, which were kept in
the temporary directory during development while the entry streams everything;
and a runtime under ten minutes is not reachable for the preprocessing of a
whole fMRI dataset.
