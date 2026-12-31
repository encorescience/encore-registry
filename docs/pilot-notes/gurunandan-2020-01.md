# gurunandan-2020, Gurunandan et al. 2020

Seventeen claims reproduced on the two datasets, seven partially and four not
reproduced, and four blocked for missing data. Ten outcomes rest on an
assumption: eight on leaving out the laterality indices (LIs) that the authors
marked yellow as outliers, which the datasets' README says they did and the
paper does not mention, one on a robust fit of the data ellipse, and one on
both. The first verification round agreed with all 32 outcomes but suspected
that the ellipse fit ran longer than the R routine it cites; the source of
`cov.trob` confirmed it, and the author changed
`fig5ib-comprehension-production-dissociate` from reproduced to partially
reproduced. The second round agreed with all 32 outcomes and nothing was
proposed after it, so there was no third round. It pins version 1.0.0 of both
datasets. The paper, Gurunandan, Arnaez-Telleria, Carreiras and Paz-Alonso,
"Converging Evidence for Differential Specialization and Plasticity of Language
Systems" (Journal of Neuroscience, doi:10.1523/jneurosci.0851-20.2020), scans
29 Spanish adults learning Basque at a basic or advanced level (Experiment I,
ds003542) and 19 Spanish adolescents before and after three months of English
training (Experiment II, ds003545), and reports that production is left
lateralized while reading and speech comprehension vary, that with proficiency
the native (L1) and new (Ln) languages move to opposite hemispheres in
comprehension but not in production, and that comprehension and production
dissociate while reading and speech converge. The claims were written from the
text without the figure images, and the paper links no code, so the r, q, d and
index values printed only in Figures 3 to 5 are judged on sign, order and size
words. The laterality, proficiency and accuracy claims could be tested, those
on laterality with the LIs the authors deposited, not recomputed from the
images; the two reaction time and two fluency claims could not. In Experiment
II the rank-sum W of Figure 2 (1099, 729.5 and 3840) and the V of Figure 4
(374.5, 15, 53 and 78) are the printed values. The increase in dissociation
reproduces in both experiments on the absolute L1 to Ln difference; the signed
index that Figure 4 plots does not show it in Experiment I (p = 0.79 across
modalities). `fig2a-modality-differences` is partial because reading against
speech has p = 0.077 (rank sum), and becomes reproduced if the 2 SD rule is
applied strictly in place of the marks. `fig3b-l1-ln-correlation-reverses` is
not reproduced because production also turns negative after training, with an r
of -0.07 that cannot be told from 0 (p = 0.81), and
`fig2a-comprehension-variable-production-left` because the LIs stop short of
the bounds set for the full range. In Figure 5 the dissociation of
comprehension and production rises by 5702% or 2038% in Experiment I against
1042%, from a basic-group angle of only 2 to 5 degrees, and by 39.34% in
Experiment II against 47.38%, where the converged fit gives 43.62%, inside
tolerance, and the sample covariance a fall of 58.07%. The convergence of
reading and speech reproduces in Experiment I only with the robust fit
(89.56%), and is not reproduced in Experiment II, where distances grow after
training (median 0.628 to 0.712, p = 0.0031). Round 1 also found that nine
outcomes change with the selection of LIs (eight after the revision), that the
failure of `exp2-ln-proficiency` had to be attributed to the deposited column
and that the sample of Experiment I matches the paper on group sizes only; in
reply every LI and the values under all five selections were printed. Round 2
found sentences the outputs did not support, among them that the marks with the
2 SD rule added are probably what the authors used, where the rule alone gives
the same statistics, and these were corrected. The author asked a reader no
questions at first; three were added in the revisions, in
`questions/gurunandan-2020.yaml`, on whether the paper supports a fall in
cluster separation, which sample the laterality claims should use, and a remark
of the claims file on a printed p. The author's session ran from about 12:57 to
13:09 UTC, and the notebook ran in 23 s at first and 22 s at the end. Early
scripts had a few coding errors, all fixed, and in the second revision one
shell command hung for an hour without changing anything.

In ds003545, `Ln_ses-02` in participants.tsv is 46 for each of the last eight
subjects (sub-17 to sub-24), whose scores before training run from 40 to 75, as
if one value had been filled down the column (critical). Five of them are in
the final sample, whose mean before training equals Table 1 exactly (58.00)
while the mean after is 60.84 where the paper prints 62.89, and the reported
increase in English is not significant (p = 0.32); without the eight it is
(58.00 to 66.14, p = 0.00046), a subset chosen after seeing the data. For the
printed mean the five would need to average 53.8, so the deposited values
cannot be the ones behind Table 1. Neither dataset holds response times or
fluency scores, which blocks four claims, and ds003542 lacks the IQ scores on
which the groups were matched (major). In ds003545, 11 functional runs of
session 1 are missing for sub-15, sub-17, sub-21 and sub-23, though the LI
workbook has values for them, sub-24 has functional images for one session only
and no events, and one events file stops after 24 of 37 rows; in ds003542 one
events file holds only its header, sub-32 has comprehension images without
events, and sub-34 has two functional runs and no events (major). The other
findings on the data are minor. The outlier marks of Experiment I do not follow
the README's 2 SD rule: sub-25, reading in Ln (z = -2.25), is not marked, while
the speech values in Ln of sub-22 (z = -1.77) and sub-10 (z = 0.08) are, and
with sub-25 also out Figure 4A gives the printed W (584.5 and 41, against 613.5
and 47 with the marks alone). In the comprehension events a wrong response and
no response are both coded 0, and sub-28 of ds003542 has no correct response in
any of six runs, which suggests that responses were not recorded. Nothing
labels the final samples of 29 and 19 or those left out for head motion. The
adolescents' mean age is 16.2 where the paper gives 17.2, and the 15 advanced
adults are 10 F and 5 M, where the paper has 8 and 7, with their course level
given as C2 and not C1. In the paper, the tests of Figure 2 are called
signed-rank tests but the printed W for Experiment II are rank-sum values, the
W and V of Figure 4 are those of the absolute difference, with most p-values
one-sided without saying so, and two labels in the Figure 2 statistics of
Experiment I may be exchanged. The final sample of Experiment II is given as
19, but the printed reading and speech statistics are matched only with all 21
subjects of the workbook, and Table 1 has 23 degrees of freedom. The Methods
name one scanner, a Siemens Trio, while 11 of the 24 adolescents were scanned
on a Prisma. Five questions are put to the paper's authors: which LIs were left
out and by which rule, which test the MANOVA with fractional degrees of freedom
is, as its printed F values are those of a rank-based ANOVA-type statistic, how
the ellipses were fitted, what the divisor of Cohen's d in Figure 4 is and
whether d is taken on the signed index, and which subjects and values gave W =
1998.5 for reading against speech in Experiment I.

The author's points on the protocol: it lists the paper and its code as sources
of method, while the rule for excluding LIs is only in the datasets' README,
which was used, cited and marked as an assumption where it changes the result;
the rule that any matching reading counts covers the readings a criterion names
and not selections of the data, so one main selection was judged and the others
shown; it is unclear whether a claim that fails on visibly bad data is
`not_reproduced` or `blocked`, and the first was used; it says what to give as
`measured` when several readings match but not when none does, and the first
reading listed was given; finding cells should load only what they need but
also be short, and these need the notebook's loading cell first; with 364
comprehension events files, the header prints the ids of the main files and one
checksum over the rest; and "lower SD" in the criterion of
`fig2a-comprehension-variable-production-left` does not say whether languages
are pooled, so both were shown.
