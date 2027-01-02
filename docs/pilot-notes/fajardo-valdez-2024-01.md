# fajardo-valdez-2024, Fajardo-Valdez et al. 2024

Four claims reproduced on the dataset, ten partially and 15 not reproduced, and
eight blocked for missing data. Thirteen outcomes rest on an assumption, mostly
the choice of resting-state pipeline, the order of terms in the score models or
the period covered by the task's load regressors, which the paper leaves open.
The first verification round saw an entry whose task notebook had no executed
copy, and after the revision that followed six of the 37 outcomes still
differed from the verifier's, four of them because the images or code had been
corrected in between. The second round agreed with all 37 and nothing was
proposed after it, so there was no third round. It pins version 1.2.0. The
paper, "Functional correlates of cognitive performance and working memory in
temporal lobe epilepsy: Insights from task-based and resting-state fMRI" (PLOS
ONE, doi:10.1371/journal.pone.0295142), compares 31 patients with temporal lobe
epilepsy (TLE) and 35 controls on nine cognitive indexes, resting-state
connectivity between 21 regions of the default mode (DMN) and task-positive
(TPN) networks, and activity in the retention phase of a Sternberg task. The
claims were written from the full text, the figures on the journal's site and
the authors' repository, which holds maps and matrices but no analysis code.
The eight claims on accuracy and reaction time could not be tested; the others
were, with ANTs and code written for the attempt in place of C-PAC, FSL and
fMRIPrep, and with a three-stage approximation of the task model. All nine
scores are lower in TLE at uncorrected p < 0.05, and the 18 group means are
within 1.08 points of those read from Figure 2, but of the eight indexes that
should survive Bonferroni correction six do by t-test and seven by Mann-Whitney
U. No network component is significant over the whole matrix: the DMN one has p
= 0.068, and passes only within the DMN block (p = 0.0034 by intensity), which
would count as reproduced. Of the paper's 53 pairs of an edge and a score 14
are among the 64 found, and of its eight group interactions none is among the
14 found, where about 10 are expected by chance in each case. The authors' own
matrices, joined to the dataset's scores, return all 53 and all eight, which
the author takes as pointing to preprocessing as the source of the differences.
`ihipp-iprg-fc-negative` is partial on a p-value at the threshold (0.00549
against 0.0055). Of the seed maps only the ipsilateral hippocampus gives lower
connectivity in TLE, in 46 voxels, 27 of them in the contralateral hippocampus.
The retention map reproduces in all ten regions. The ipsilateral insula is less
active in TLE (FDR p = 0.004) and the precentral gyrus misses (0.063 by t-test)
at the Table 1 coordinates, while both pass at the maxima of the authors' map;
TLE patients moved more, and with motion as a covariate the insula has FDR p =
0.066. That controls are higher in all nine task regions is fragile, as the
other ten readings give seven or eight. Round 1 found a wrongly weighted task
contrast, pipelines computed but not carried to the claims, and readings that
had not been run, and asked for a check of alignment per subject; that check
showed the functional images too low against the T1 in most runs, which a
second alignment pass fixed, and the author also found a sorting error in the
cluster-enhancement code that had produced the single voxel behind the first
insula seed outcome. Round 2 found numbers in the record that came from another
run, traced to OpenBLAS using other kernels on another processor, and the entry
now fixes the kernels; in reply the author found that 11 of the 46 resting runs
have no degrees of freedom left in the side pipeline `joint`, on which no
outcome rests. The author asked a reader no questions. The author's clean run
hit its 100-minute limit, with the first notebook finished in 75 minutes and
the task notebook cut off, so the handover failed and seven task claims were
first recorded as blocked; at the end the two notebooks ran in 38 and 20
minutes.

The Sternberg events files hold only onset, duration and trial type, so the
number of digits, the responses, their correctness and the reaction times are
nowhere in the dataset; this blocks the behavioural claims, and the paper's
load and error regressors cannot be built (major). `participants.json`
describes `hasMTS` as 0 = yes and 1 = no, and the values say the reverse
(major): all 35 controls have 0, and 10 of 16 patients with code 1 and
hippocampal volumes have a hippocampus more than 10% smaller on the side of the
focus, against none of 12 with code 0. The finding was first rated critical and
lowered in round 2, as the files themselves show the error. The other findings
on the data are minor. The resting runs of sub-27872, sub-27934, sub-27960 and
sub-27974 have 130 volumes where the paper states 200, and sub-27960 is in the
paper's resting-state sample; runs also have 32 to 34 slices, 1.87 mm in-plane
voxels and slices of 3.0 to 3.6 mm, where the paper states 34 slices of 2 x 2 x
3 mm. `participants.tsv` has 74 rows while 66 participants have images, with
the other eight not marked, its column Treatements has no description because
the sidecar spells it Treatments, sub-32907 has no resting run, and sub-04166,
sub-04202 and sub-36387 have no task run. In the paper's repository, the
connectivity array has no description of its order, which was recovered by
matching with the dataset. In the paper, the p-values of Figure 2 are called
Bonferroni-corrected but come back to the printed digits with the step-wise
Holm correction; the corrected p below 5e-6 for the two edges of Figure 3 is
0.0032 from the authors' matrices; and the statement that no edge passes FDR
with covariates does not hold with those matrices, where two edges pass in
three of the models. The C-PAC version it names, 1.1.8, has no release tag. The
questions put to the paper's authors are which framewise displacement was used
and whether filtering came before the regression; whether connectivity and BOLD
were entered before group; whether NBS size was intensity or extent and over
which edges; which onset value controls got; what period the load regressors
covered, with which smoothing and high-pass cut-off; how missed trials were
scored; where the spheres of Figure 5C lay; and whether the interaction of
Figure 6B was tested on voxels or region means.

The author's points on the protocol: it has no outcome category for an analysis
that is written but has no executed copy, and `blocked` with `other` was used;
the handover needs every notebook executed and allows no partial one, so it was
left undone; any edit of the text invalidates the executed copies, so
correcting a conclusion after a long run means running it again; some criteria
name readings without ranking them, and the plainest or the one the paper best
supports was taken with the others shown; it sets no number of permutations for
five seeds of a costly test, and 5000 were used for the claim's seed and 200
for each of the other four; and a single voxel meets the seed-map criterion,
which was applied as written with the evidence called weak.
