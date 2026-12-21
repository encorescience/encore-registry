# liu-2024-object, Liu et al. 2024

Ten claims reproduced on the dataset, three partially, one not reproduced and
three blocked, all three for missing data; the seven model claims, which the
claims file marks `with_inputs` as needing the pretrained ImageNet weights, are
counted apart, with two reproduced, three partially and two not reproduced.
Three outcomes rest on an assumption: `fig3b-exp2b-object-by-age`, that the
mixed ANOVA used unweighted (type III) means, `fig3c-exp2b-models`, that the
paper's model differences are means of the resample PSEs, and
`resnet-regression-vpa`, that the ResNet-50 SVM was given the correct answer
among its features; `fig3c-exp2a-models` and `fig4ab-vpa-centroid-height` are
seed sensitive. The first verification round agreed with 23 of the 24 outcomes
and gave `si-rt-proportion-of-falling` as not reproduced where the record had
partially reproduced; the author took it. The second round agreed with all 24
and asked that `resnet-regression-vpa` be marked assumed, which it now is;
nothing was proposed after it, so there was no third round. It pins the OSF
version of 2026-02-15T05:11:40.599639, and the project's 304 files are all at
version 1. The paper, Liu, Ayzenberg and Lourenco, "Object geometry serves
humans' intuitive physics of stability" (Scientific Reports,
doi:10.1038/s41598-024-51677-5), asks adults and children aged 5 to 7 whether a
tilted 3D object on the edge of a table will fall, in four experiments (1A, 1B,
2A, 2B), and compares each object's point of subjective equality (PSE) with its
ground-truth critical angle and with SVM models trained on base, centroid,
height, top-to-base (T/B) ratio and ResNet-50 features. It reports that humans
judge objects to fall at smaller angles than the critical angle, children more
than adults, that their PSEs follow the centroid across objects, that the
centroid explains the most unique variance of human responses, and that
ResNet-50 fits them well, its principal components correlating most with the
centroid. The claims were written from the version of record and its
Supplementary Information without the figures; the paper links no code, and the
scripts on OSF, part of the dataset, were read by the author. The safe-side
bias, the age difference, the 2A and 2B object tests, the supplement's
age-group analyses and the geometric regression and variance partitioning
reproduce, the ANOVAs mostly to the printed digit. The 1A and 1B trends are
negative with p < 0.001 but outside tolerance under both contrast scales the
claims file names; the paper's coefficients are the orthonormal ones times
sqrt(5)/2 and sqrt(2), and on that scale, shown as a variant, they are within
tolerance under the point readings. The model PSEs were retrained from the deposited feature table and
ResNet-50 components, as the dataset does not hold the paper's resamples; only
two models are both above the ground truth and closer to it than humans, the
1A base model's trend is negative (b = -1.13, p < 1e-20) where the paper has
b = 0.19, p = 0.092, a p that 1000 or more resample PSEs per object cannot
give, and on the deposited aggregated PSEs `fig3c-exp2b-models` would not be
reproduced. The ResNet-50 claims reproduce only with the correct answer among
the SVM's features; without it ResNet-50 fits human responses with R2 0.22. In
the reaction times the correct-trial effect has p = 0.011, not p < 0.001, and in
the high range RT falls with the proportion of falling responses (b = -0.50 to
-1.39), where the paper finds no slope. The children's ages, the adults' order
of 2A and 2B and the height-check trials are not deposited. Round 1 found that
the evidence for the blocks printed columns after a selection and left out the
four knitted analyses, that the trend tolerance was applied on a scale the
paper did not use, that the tolerances of Experiment 2 were checked on the
deposited differences only, that `fig3b-exp2b-object-by-age` hung on type III
means and `fig4ab-vpa-centroid-height` on the seed, that every ResNet-50 result
needed the `fall` column, and that the 1A ground truth was unsettled; in reply
every column and the knitted analyses were printed, the scale was run as a
variant and asked of a reader in `questions/liu-2024-object.yaml` (the author
had asked a reader nothing at first), the tolerances were checked on every
source, `fig3c-exp2b-models` was marked assumed, and four stimulus images were
measured, which settled the 1A geometry. Round 2 found sentences the outputs
did not support, among them object four called a swap, p-values rounded to
0.050 that are 0.04995, and a statement of what `Raw data/Individual plots.pdf`
holds, which were corrected. The author's session ended at about 03:45 UTC,
and the notebook ran in 657 s at first, 425 s after the first revision and
562 s at the end. One development run broke on a `%` in a format string, and
as the entry check rejects `Image.open`, the images were decoded with
`PIL.JpegImagePlugin`.

`labels_adjusted.csv` gives the wrong base and top radii for 1A objects three
and four (critical): base_r 0.6 and top_r 1.0 for both, where the stimulus
images show both on the wide end (top over bottom width 0.59 and 0.80), so
object three has base 1 and top 0.6 and object four base 1 and top 0.8, and the
knitted output prints bottom radius 0.8 for object four. The file's critical
angles (38.55 and 28.36 degrees) are the wide-end-down ones and agree with the
human PSEs, but the paper's base and T/B ratio models are trained on base_r and
top_r and so were given wrong radii for these two objects. The author rated
this major while it was unsettled and critical once the images settled it, and
round 2 kept critical; the 2A cylinder's base_r of 1.41 (its height) against
the radius 1 of its critical angle was not settled. In the paper's code the
ResNet-50 SVM fits on `ob_feats`, a table `Computational_script.py` never
defines, and the deposited 90% table holds the `fall` column, the correct
answer, which the Methods say was appended; only so are the deposited ResNet-50
PSEs reproduced (median difference 0.64 degrees, against 20 and 25 on the 15
components alone), and the record says the paper's ResNet-50 results do not
show what ResNet-50's features support. Experiment 1A has 139 trials per
participant in `human_data_full.csv`, where the design has 176, with nothing to
say why, and the deposited 1A PSE tables were fitted from the same 139 (major).
The dataset holds no children's ages, no order in which the adults did 2A and
2B, and no height-check trials, which blocks three claims (major). The 1B
objects were shown at 30 to 80 degrees (objects one and two) and 15 to 70
(object three), 135 or 136 trials, where the paper gives 20 to 80 in steps of 5
and 156 trials, and in 2A the adults saw 20 to 80 degrees and the children 10
to 90 (minor). One 2A child, participant 303, has 204 trials where every other
has 156, and the deposited PSEs include all 204 (minor). The paper says the
PSEs were bootstrapped with quickpsy, but the deposited PSE tables are logistic
point estimates, reproduced from the trials to 1e-5 degrees; the geometric
models match the deposited PSEs only with C = 1, the default of the script's
second loop; and the SI's corrected p < .001 for t(39) = -2.99 is 0.0095. The
project has no README, its wiki is disabled, and no code or output is deposited
for the PSE fits, ANOVAs, trend analyses, permutation tests or RT analyses.
Four questions are put to the paper's authors: how the trend coefficients were
scaled, whether the mixed ANOVAs used unweighted means, how the permutations of
the variance partitioning were done and on which rows and units the RT ANCOVAs
were run (their residual df of 2677 and 2071 match none tried), and whether the
model differences of Experiment 2 are means of the resample PSEs or differences
of the aggregated PSEs, which give different signs in 2B.

The author's points on the protocol: the PSE bootstrap and the model
retraining feed many claims while seeds are given per claim, so each was seeded
from the first claim that uses it and all five offsets were run; it has no rule
for a dataset that holds the authors' own fitted values, and the deposited PSE
tables served as a check, not a reading; it does not say what outcome to give a
claim that reproduces only by the paper's flawed method, and
`resnet-regression-vpa` was judged on the paper's code with the version without
the answer column shown; some criteria have no partial rule for a middle case,
and the general definition was used; a count from an outside computation, the
15 ResNet-50 components, cannot be checked and was taken from the file; the
severity rule is hard to apply to an inconsistency between files that the data
cannot settle, which was rated major as the cap for an unsettled problem; and
the claims file names no type of sums of squares for the mixed ANOVAs.
