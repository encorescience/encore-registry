# meshulam-2021, Meshulam et al. 2021

Thirteen claims reproduced on the dataset, seven partially and nine not
reproduced; none is blocked. Thirteen outcomes rest on an assumption: twelve
that the students' question times in the exam must be moved by 10 TRs, and
`suppfig1b-hippocampus-accumulation` that the 12 s the Methods leave out are
the first 12 s of the deposited runs. Two are marked seed sensitive,
`table2-lectures-roi` and `suppfig3-knowledge-experts-searchlight-null`. The
first verification round agreed with all 29 outcomes as they then stood (14, 7
and 8) and said that cutting the first 12 s of each video would turn
`suppfig1b-hippocampus-accumulation` to not reproduced; the author made the cut
the main result and changed that outcome. The second round agreed with all 29,
with `table2-knowledge-class` on the condition that its averaging without
Fisher's z be listed as a deviation, which was done, and nothing was proposed
after it, so there was no third round. It pins version 1.2.1, where the paper
cites 1.2.0; no image differs between the two. The paper, Meshulam et al.,
"Neural alignment predicts learning outcomes in students taking an introduction
to computer science course" (Nature Communications,
doi:10.1038/s41467-021-22202-3), scans 20 students with fMRI during lecture
videos, recap videos and a final exam, and 5 experts during the recaps and the
exam, and reports that students whose activity patterns are closer to the class
average in lectures score higher in the exam, that alignment to the class and
to the experts go together, and that answers with better aligned patterns or
knowledge structure score higher, with effects shared across tasks in default
mode regions. The claims were written from the version of record, the
supplement and the authors' code (commit 318c793), whose notebooks print scores
and correlations that the reader saw. Every claim could be tested, with
preprocessing in Python in place of FSL and AFNI, which cannot be installed in
the locked environment; no run was compared with FSL, and the first verifier
held that this could explain part of the mismatches in r and the empty lecture
map. In the lectures all seven listed ROIs correlate positively with exam score
(0.32 to 0.62) but four are significant after correction, the hippocampus is
fourth and not first, and no searchlight survives correction in any variant
(smallest FDR p 0.088 in the main result), which also empties the intersection
of Figure 6a. Alignment to the class and to the experts correlate in all eight
ROIs in both the recaps and the exam, partial only because r is outside
tolerance in six and three of them, and the maps cover 84% and 89% of the
searchlights. For single exam questions three of four ROIs reproduce for
alignment to the class, the hippocampus failing (0.07 against 0.16), and all
three are significant for alignment to the experts. `table2-knowledge-class`
reproduces only with the averaging of the authors' code: with Fisher's z, as
the Methods ask, the angular gyrus is 0.152 against a bound of 0.153 and the
claim would be partial. The two nulls for knowledge structure and experts are
not reproduced for the test as the Methods write it, which gives four
significant ROIs and 1160 searchlights, while the comparison in the authors'
code gives no significant ROI, as the paper reports.
`supptable2-exam-length-control` fails on a side statement, as the correlation
holds in all eight ROIs but its mean is not higher (0.532 against 0.549).
`fig4d-same-question-searchlight`, `suppfig2ab-same-question-length-control`
and `fig6b-same-question-intersection` need the shift of exactly 10 TRs, since
at 9 TRs, or with each student's own shift, the map for the experts is empty,
and a region counts as shown with one surviving voxel, a lenient rule of the
claims file. Round 1 also found the amygdala result at the threshold, too few
shuffles for the Supplementary Figure 3 map and no maps at 9 TRs; in reply more
shuffles, the maps and a check of the shift against the paper's Source Data
were added. Round 2 found sentences the outputs did not support, among them
that the lecture effect is where the paper has it, which were corrected. The
author asked a reader one question, whether the s.d. of the experts' scores
takes n in the denominator; the reader changed the criterion to n from the
paper's printed values, which moved `expert-exam-scores` from partially
reproduced to reproduced (14.16 against 14.2, where n - 1 gives 16.35), and the
record says that the question was asked after both values had been seen. The
notebook ran in 2139 s at first and 2793 s at the end. The motion fit reached
its step limit in 614 of 139,759 volumes, which were kept.

The students' question times in `sourcedata/exam_timing.tsv` do not fit their
deposited exam runs (critical, in 1.2.0 and 1.2.1): they count from a start
about 10 TRs (20 s) before the first deposited volume, while the experts' times
fit, and nothing in the files says so. The students' runs end 0 to 3 TRs after
the last answer and the experts' 11 or 12, the authors' notebook prints 446 TRs
for a run of s102 that has 436 in the dataset, all 19 students match the
experts' patterns better at -10 TRs than at 0, and the visual response peaks 3
TRs after a question in students only after the move. That the shift is exactly
10 is inferred from one student's run length and from the Source Data, whose
values for the ACC fit best at 10 TRs (r 0.89 to 0.98), while the match to the
experts peaks at -9 (range -12 to -7). With the times as given most of the
paper's exam correlations are absent or reversed. The other findings on the
data are minor. The lecture and recap runs still hold the first 12 s of each
video, which the paper leaves out, and neither the README nor any of the 689
JSON sidecars says so; dropping them changes the stable prediction index of the
hippocampus from 5 to 17 and the amygdala's correlation with exam score from
0.43 to -0.03. The column `response_onset_TR` holds the start of the question
and not of the answer, sub-s112 has no T1 image in session wk6, 113 of the 123
T1 sidecars carry the slice times of a functional image, `sourcedata/.txt` is a
copy of the timing file, and the pretest scores, all zero in the paper, are not
in the dataset. The paper's code departs from its Methods in the comparison of
knowledge structure with the experts, which decides the paper's null, in using
a nonlinear warp where the Methods say affine, and in averaging without
Fisher's z, and its slice order differs from the sidecars. The repository lacks
the code of the lecture searchlight, the prediction index, the control for
answer length and the intersection maps. In the paper, the Results list the
early visual ROI as significant for the same question where Table 2 marks it
not significant, Table 2 marks the ACC in the lectures p < 0.01 where the
notebook prints an FDR p of 0.020, the threshold of the prediction index is
given as p < 0.01 but the figure's index of 5 fits p < 0.05, and the Source
Data hold 6 bins for the fifth recap, where the deposited run less 12 s has
room for 5, and fit a cut of 8 s best. The questions put to the paper's authors
are whether 10 TRs were cut from the students' exam runs, from which point of
each video the analysed runs start, whether voxels were z-scored before or
after the fillers were removed, how many students and experts are in the maps
and in the recap average, how answer length is measured, whether the score
residual is true minus predicted, which knowledge structure comparison was
intended, whether the students' matrices were averaged with Fisher's z, and
whether the missing code can be shared.

The author's points on the protocol: it says to pin the version the paper cites
(1.2.0) while the instructions said 1.2.1, which was pinned with the images
shown to be identical; it does not say what to do when a deposited file is
wrong but can be corrected, and the correction was treated as an assumption
with the uncorrected result shown; `expert-exam-scores` had no rule for a
partial match, and four of five values were called partial; it is unclear
whether `assumed` applies when the outcome is the same without the assumption,
and it was set only where the outcome depends on it;
`supptable2-exam-length-control` fails on a side statement though its main
point holds, and the criterion was applied as written; the one-voxel rule for
map regions is lenient, and it was followed with the voxel counts reported;
there is no format for the pinned id of files outside the dataset, and S3
object versions and a repository commit were used; and `questions/README.md`
does not show the file's top-level layout, for which a `questions:` list was
used.
