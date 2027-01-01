# oosterwijk-2017, Oosterwijk et al. 2017

Thirteen claims reproduced on the dataset, twelve partially and six not
reproduced, and two are blocked for missing data. Twenty-one outcomes rest on
an assumption, most of them on first-level model details the paper does not
give (a 100 s high-pass filter, no confound regressors and no temporal
derivatives were assumed), and two are marked seed sensitive; 16 outcomes
change with the filter, confounds or derivatives. The first verification round
agreed with all 33 outcomes, but its points led the author to change two:
`fig4-weight-regions` went from partially to not reproduced and
`figs6-self-cross-uncorrelated` from not reproduced to reproduced. The second
round agreed with all 33, four of them with low confidence, and nothing was
proposed after it, so there was no third round. It pins version 1.1.0. The
paper, by Oosterwijk, Snoek, Rotteveel, Barrett and Scholte (Social Cognitive
and Affective Neuroscience, 2017, doi:10.1093/scan/nsx037), trains a
classifier on fMRI patterns of 20 subjects imagining their own actions,
interoceptive sensations and situations, and reports that it decodes these
classes and also which of them subjects attend to in images of other people.
The claims were written from the full text, the supplement and the authors'
code, without the images of the main figures. Every claim could be tested
except the two on the subjects' success ratings. The images are the dataset's
fMRIPrep output where the paper used FSL 5.0, FSL's models were rewritten in
Python, and at most 4000 iterations were run where the paper has 100 000. All
three classes are decoded above chance within the self-focused task (precision
0.582, 0.565 and 0.661 against 0.55, 0.55 and 0.67) and from the self-focused
to the other-focused task, with no permuted mean out of 400 reaching the
observed ones. Precision across tasks is 0.546, 0.553 and 0.541, 0.10 to 0.11
above the printed 0.45, 0.44 and 0.44, and outside tolerance under every seed
and reading, so that claim is not reproduced; the cause is not established,
and the effect of fMRIPrep's distortion correction was not tested. Of the ten
claims on the univariate contrasts five reproduce and five are partial, with
one or two named regions missing in each of the five, among them the insula
for interoception over action and the hippocampus for situation in the
self-focused task. The absence of the insula in the other-focused task is
fragile, as 138 voxels are significant at z = 2.58 and 159 with motion
parameters. The weight map of Figure 4 shows 4 of 16 regions with true and
permuted runs of 4000 iterations, where 8 are needed for a partial outcome;
the number grows with the iterations (1, 1 and 4 at 250, 1000 and 4000), and
100 000 were not run. The correlation between self- and cross-analysis scores
is undecided at the threshold (r = 0.41, p = 0.071, and p = 0.049 over all
five seeds), which is not evidence that there is none. One subject, sub-08,
scores 0.308 in the self-analysis, below chance, though its runs match their
own event files. Cross-analysis scores differ by session (p = 0.001) and by
membership of the optimization set (p = 0.014), against the paper, but all 7
subjects tested in session 2 are also in the set, so these are not two
separate failures, and both absences would be reproduced without a filter or
with motion parameters. The best settings of the parameter search cannot be
told apart, as subjects differ by more than the settings do, and its ICA step
was not run. Round 1 found that the first Figure 4 result came from a null
extrapolated to 100 000 iterations while the true weights had at most 1000,
that maps in fMRIPrep's template were read with masks in FSL's space, that the
13 against 7 split of the optimization set had not been run and that some
readings were missing; in reply runs of equal length, a transform between the
templates, all eight possible splits and the other readings were added. Its
factor for FSL's smoothness correction (1.067) was itself wrong, as the code
applies 1.031, which round 2 confirmed. Round 2 found that the text explained
the Figure 4 null wrongly and did not say that the two group effects overlap,
and both were corrected. The author asked a reader one question, on the group
sizes of `tables3-no-session-effect`, and the claims file was corrected from
14 and 6 to 13 and 7 with no outcome changed. An early run hit a one-hour
limit and saved nothing, after which iterations and permutations were cut, and
a later full run failed when GitHub's hourly limit for anonymous calls was
used up, so the masks are now read from one archive of the same commit. The
clean run took 67 minutes at first, 91 minutes after round 1 and about 70
minutes at the end.

The subjects' ratings of how many trials they executed successfully are not in
the snapshot, nor in the authors' code repository, so the paper's test that
the tasks were equally feasible for the three classes cannot be repeated
(major). The other findings on the data are minor. 26 subjects are deposited
where the paper reports 22; sub-10, sub-11, sub-14, sub-18 and sub-25 have no
age and no validation session, and the files do not say why. The paper
excluded one subject for movement over 3 mm within runs, but none of the
subjects outside the validation set moved more than 1.31 mm within a run, so
the exclusion cannot be identified. The optimization sessions are not marked:
12 validation subjects have a second session where the paper has 13 in the
set, and sub-21, which has two sessions and no validation session, was taken
as the thirteenth. sub-14 has no other-focused run and session 1 of sub-21 has
no second self-focused run, although the README says that each session has all
three. The events files name the class of a trial but not the sentence or
image shown, so trials cannot be kept apart by stimulus in cross-validation.
In the paper, Supplementary Table 3 marks 13 validation subjects as part of
the optimization set where the authors' notebook uses 12; the Methods give
blocks of six images where the supplement's instruction and the events files
have five; and the Methods print a 64 x 64 matrix where the field of view and
voxel size imply the 80 x 80 of the files. Supplementary Figure 1 prints F(2,
17) for a test whose error df is 57, Supplementary Figure 2 gives 5000
iterations where the Methods give 1000, Supplementary Figure 7 counts 90 and
120 training trials where the Methods and code leave 78 and 108, and the
legend of Supplementary Figure 8 disagrees with the authors' notebook on which
cross-analysis scores are significant. The voxel threshold is printed as 0.005
(z = 2.7), but a one-sided p of 0.005 is z = 2.58. In the paper's code,
`main.py` selects voxels before standardizing them, where the Methods
standardize first, and the deposited script for the other-to-self permutations
fits on the self-focused data. The questions put to the paper's authors are
which high-pass cutoff, confounds and derivatives the first-level models had;
how many permuted runs and iterations stand behind Figure 4, and whether
absolute values were taken before or after averaging; how the two self-focused
runs were combined, whether normalization was linear or nonlinear and which
voxel threshold was used; how many tests the Bonferroni correction covers; and
how FIX was trained and what the other options were during the first step of
the parameter search.

The author's points on the protocol: it does not say what to do when a
criterion does not ask for the other readings of an open detail, and the main
reading alone was run at first and the outcome marked as assumed; one seed per
claim does not fit claims that share one expensive analysis, and they share
the seed of the first; repeating a costly permutation test under four more
seeds was not feasible, and the scores were repeated and the permutations
split into quarters; it does not cover p-value bounds that too few
permutations cannot resolve, and the count and the distance from chance in SDs
were reported; the Figure 4 result depends systematically on the number of
iterations, which the claims file calls only Monte Carlo error; the
criterion's split of 13 against 7 for the optimization set cannot be formed
from the dataset, and 12 against 8 was used; one step of the parameter search
could not be run, and the claim was still judged, as that step could not
change the outcome; listing the `id` of every file in the header is
impractical for hundreds of files, and the second code cell prints them; the
header table comes before the results and stays in the verifier's copy, so it
says only "tested" or "blocked"; and the target of under ten minutes per
notebook cannot be met for this analysis, though all three are under the limit
of sixty.
