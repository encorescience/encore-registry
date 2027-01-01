# spisak-2020, Spisak et al. 2020

No claim is counted as reproduced, partially reproduced, not reproduced or
blocked on the dataset alone, as it holds images without the pain measures. The
17 claims that join its images to the authors' tables and series (`with_inputs`)
are counted apart, with five reproduced, three partially and nine not
reproduced, and none is blocked. The link claim `study1-images-link`, which the
author added and which matches all 41 images to the authors' files by number, is
left out of these counts and reproduced. The ten claims on data elsewhere
(`data: elsewhere`) are left out too, with eight reproduced, one partially and
one not reproduced. One outcome rests on an assumption,
`suppfig11-12-prediction-by-modality`, that Study 1 and the model come from the
images while Studies 2 and 3 come from the authors' processed series, and nine
are marked seed sensitive. The first verification round agreed with 24 of the 28
outcomes and differed on `rpn-global-signal`, `supp-table4-bootstrap-weights`,
`fig3-key-nodes` and `table1-study1-largest-effects`. The second round agreed
with all 28, and nothing was proposed after it, so there was no third round. It
pins version 1.0.2. The paper, "Pain-free resting-state functional brain
connectivity predicts individual pain sensitivity" (Nature Communications,
doi:10.1038/s41467-019-13785-z), trains an elastic net on the connectivity of 35
healthy volunteers (Study 1, this dataset) to predict a composite of heat, cold
and mechanical pain thresholds, and reports that the resulting network of 21
connections, the RPN-signature, predicts pain sensitivity in left-out
participants (r = 0.63) and in two independent samples (r = 0.43 and 0.47). The
claims were written from the version of record, the supplement and the authors'
code, without the images of the main figures. Every claim could be tested, but
those on Studies 2 and 3 only on the authors' processed data, as the raw images
of Study 2 (OpenNeuro ds002609) were not read and none were found for Study 3.
FSL and AFNI were replaced by Python equivalents, because an entry is installed
from a Python lock file only. From the images the left-out prediction gives MSE
0.385, 27.8% explained variance and r = 0.54, out of tolerance with both p below
0.05, but when the search for hyperparameters is repeated in shuffled scores, on
the code's short grid, p is 0.485 and 0.505, so the images give no evidence of
prediction beyond what the search itself finds. Only one of the paper's four
strongest connections is in the network from the images, and four of seven key
regions are, no more than chance gives. The authors' own series at the paper's
hyperparameters give r = 0.627 and all four connections in the paper's order, so
the network failures show sensitivity to preprocessing and not that the paper's
result is wrong. Trained and tested on those series, the model reproduces Study
2 (MSE 0.524, r = 0.429) and Study 3 in part (explained variance 15.1% against
17.0%, and only with the scores centred on the Study 3 mean), while the model
trained on the images has r = 0.08 and -0.12 there, across two preprocessings.
`study1-motion-exclusions` fails through the substitute for mcflirt, which
excludes five participants where the authors' motion files give the paper's
four. `table1-study2-no-confounds` fails at p = 0.048 for the MRI to QST delay,
0.048 to 0.052 over five seeds, where the paper has 0.058. The noise claim holds
only for noise on the connectivity features, and it and the drop-out claim hold
through the participants the model was fitted to. Round 1 found that one
registration seed decides several outcomes, that the published permutation test
does not repeat the search, and that the substitute for mcflirt was partly tuned
to the authors' motion values; the copy it read also had other numbers for the
images than the record, from a run on another machine with the same code and
seed. In reply the author fixed the processor kernels, revised the preprocessing
and ran more registration seeds, which changed the numbers of every claim on the
images and five outcomes, among them `fig2b-internal-validation` from reproduced
to partially reproduced and `rpn-21-connections` from reproduced to not
reproduced. Round 2 found sentences the outputs did not support, which were
corrected, and led to two more registration seeds, five in all: the 25
connections behind `rpn-21-connections` come from one seed, and the other four
give 21 to 23, which would be reproduced. The author asked a reader no
questions. The notebook took 51 minutes at first, 37 of them preprocessing, and
the three notebooks 34, 24 and 24 minutes at the end. During development the
first anatomical pipeline was too slow, tissue segmentation failed in
participant 005 and one run timed out, all fixed, and in the first revision a
faulty command hung for an hour, which left time for only three registration
seeds in that round.

The dataset holds images only, with no `participants.tsv` or other table, so the
pain thresholds, age, sex and every other measure of the paper are missing
(major). They are in the authors' GitHub repository (spisakt/RPN-signature) and
can be joined by participant number, but the README, which names the paper and
the project's web page, does not say that they are missing. The other findings
on the data are minor. `task-rest_bold.json` describes a T1 sequence (echo time
0.00207 s, inversion time 0.9 s, flip angle 9) and not the functional scan,
`T1w.json` has the repetition and echo times the paper gives for the scanner of
Study 2 (2300 and 2.07 ms, where Study 1 had 8500 and 3.9 ms), and SliceTiming
is missing, while the repetition time of the functional scan is right; the
finding was rated major and lowered to minor in round 2. The dataset has 41
participants where the paper has 39, and nothing in it says that 010 and 014
were excluded beforehand, as the authors' table marks, nor which 35 were
analysed. In the paper's code, the published Study 3 series are shorter than
their framewise displacement (FD) in all 29 participants and frames are removed
by FD position again, which suggests that frames other than those with high FD
are dropped; the code counts 8 motion exclusions where FD alone gives 5, and the
19 participants analysed depend on it. On the authors' own series the
hyperparameter grid of the Methods selects K 15, ratio 0.1 and alpha 0.01, and
only the code's short grid selects the reported 25, 0.999 and 0.005. The
permutation test of the internal validation does not repeat that search; with
the short grid searched again in 500 shuffles the authors' series give p = 0.058
for MSE and 0.080 for r, where the test as published gives p below 0.001, though
a nested search on the same series still predicts (r 0.561, p 0.0004), and the
external validation is not affected. In the paper, the mean absolute errors of
Supplementary Table 1 (0.271, 0.553 and 0.248) fit median absolute errors, and
Supplementary Note 2 says that noise was added to the regional time series where
its code adds it to the connectivity features. The questions put to the paper's
authors are whether the Study 3 scores were centred on their own mean for the
printed MSE and p, how the share of variance of the four strongest connections
was computed, which parcels are the dlPFC and the habenula, whether 6 CompCor
components were used (Methods) or 5 (code), and how the two Study 1 participants
without a heat pain threshold were scored.

The author's points on the protocol: it does not say whether to substitute
software that cannot be pinned, here FSL and AFNI, or to block the claims, and
it was substituted and recorded; the five-seed rule does not cover a 37-minute
preprocessing step that many claims share, and one seed was used at first with
seven claims marked seed sensitive; some criteria fix seed 0 or 1 while the
protocol derives the seed from the claim, and the criterion was followed with
1000 to 4000 added; it is unclear whether the author may change the `data`
field, and `data`, `where` and `depends_on` were changed on some claims but no
statement, expected value or criterion; it does not say whether the authors'
processed series may stand in for raw images, and the images were used for Study
1 and the series for Studies 2 and 3, with variants shown; and the 60-minute
limit leaves little room for fMRI preprocessing, which is why the raw images of
Study 2 were not used.

---

The paper's central finding, that resting-state connectivity predicts individual pain sensitivity, held up only in part in these images. Predicted and measured sensitivity correlated in left-out participants (r = 0.54 against 0.63), but no better than a similar model search achieves on shuffled scores. Prediction in two independent samples held in one and partly in the other, tested only on the authors' processed data. The predictive network did not reproduce, most likely because substitutes replaced the paper's preprocessing software; the authors' own processed series do return its strongest connections. The predicted score was also associated with warmth detection and a heat pain measure, where the paper reports no such associations.
