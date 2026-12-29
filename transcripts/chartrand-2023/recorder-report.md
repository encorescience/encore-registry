I wrote the notes in `docs/pilot-notes/chartrand-2023-02.md` and the summary in `summaries/chartrand-2023-02.md`. The attempt, its claims and its entry are unchanged, and nothing is committed. The `catalystneuro` field is empty, so the notes leave out the conversion sentence.

The record lists `fig3d-ephys-species` as blocked, but its reconciliation traces that to an error in this attempt: it used mouse cells from every visual area, not VISp alone. The notes explain this. The summary only says the claim is undecided.

---

# chartrand-2023, Chartrand et al. 2023, second attempt

Nine claims reproduced on the dataset, four partially, none not reproduced and
one blocked; of the seven that also use mouse recordings or other outside data
(`with_inputs`), one reproduced, three partially and three are blocked. The 18
claims on data elsewhere (transcriptomes, reference data, morphology,
cytoarchitecture) are counted apart, with six reproduced, nine partially, one
not reproduced and two blocked, and so are the link claims
`dandiset-cell-link`, reproduced, and `mouse-cell-link`, partially reproduced.
Twenty outcomes rest on an assumption, and
`fig6a-ephys-dprime-subclass-structure` and `fig6d-gmm-subclass-f1` are seed
sensitive. The first verification round agreed with 37 of the 41 outcomes; it
gave `fig1b-three-subclasses`, `figs3a-sag-adaptation` and
`fig4d-mouse-no-rosehip-ephys` as not reproduced and `fig5c-cacna1g` as
reproduced (weak), where the record had partially reproduced, which the author
kept. The second round agreed with all 41 and nothing was proposed after it, so
there was no third round. It pins version 0.230915.2257, the version the paper
cites. The paper, Chartrand et al. (Science 382, eadf0805), compares layer 1
(L1) interneurons of human and mouse neocortex by patch-seq, groups them into
four homology subclasses (LAMP5, MC4R, PAX6 and L1 VIP) and describes their
electrophysiology, morphology and gene expression. The claims were written from
the author manuscript and its supplement, without the Data S1 to S4 tables or
the figures, and from the paper's code at commit 7777857, whose tables give the
cell labels. The human electrophysiology could be tested on features recomputed
from the files, and the mouse claims on the 250 of 272 strict mouse L1 cells
with a file in DANDI 000020; the held-out classifier test, the mouse TEa
comparison and the A-type conductance densities lack their data
(`data_missing`), the tumor claim lacks donor labels (`metadata_insufficient`),
and the passive models could not be built, as the Brain Image Library's
download host did not answer (`not_runnable`). The counts are exact (194 cells;
96, 35, 33, 15 and 15 by subclass), subclasses differ in sag (FDR p = 7.9e-20)
and initial firing rate (3.0e-9), MC4R cells stand out by sag and irregular
firing, and the classifier reaches 84.6% against 82%. With the noise limits of
the Methods' text in place of those of the authors' IPFX fork, the initial rate
(2.3e-6) and the MC4R irregularity (1.5e-4) would miss their thresholds and
fig6a would be reproduced. Among the partial ones, sag misses 0.001 in
`fig2c-lamp5-gradient` (FDR p = 0.0020), `figs3a-sag-adaptation` has the right
direction but R2 = 0.273 against 0.74, `fig4b-adarb2-irregular-firing` fails on
the difference between the two rosehip types (FDR p = 0.11), and in
`fig6b-dprime-correlation` two of four readings are within tolerance of r =
0.59. In mouse, 4 of 18 MC4R cells fire irregularly against 15 of 163 LAMP5
cells, the reverse of fig4d. `fig1a-human-types-separated` is not reproduced
(median d' 3.45 in human, 3.60 in mouse), but the measure is the claims file's,
it is saturated, with an AUC of 1 in 36 of 45 human and 19 of 28 mouse pairs,
and the record calls the question unsettled. `fig3d-ephys-species` is blocked as
`methods_underspecified`: all three differences hold in direction, but spike
height has FDR p = 1.5e-37 under one ANOVA reading, just above the paper's
1e-38. The attempt was blind, and a reconciliation with `chartrand-2023-01`
found ten outcomes that differ. Five come from calling a claim that fails in one
part partially reproduced where its criterion names no partial level, as does
`dandiset-cell-link` from how one file of unknown sex is counted;
`fig1e-subclass-proportions` was blocked before and is now tested on 278 Allen
Institute mouse cells as a substitute; and figs3a changed because a reader,
asked by the author, reversed the direction its criterion asks for, which moved
it from not reproduced. The other two are errors: fig3d was run on mouse cells
of every visual area (185) where the criterion asks for VISp (148), and with
VISp alone both readings miss 1e-38, which supports partially reproduced; and
`fig3b-l1-cytoarchitecture` used the deposited values without the authors'
rescaling, with which the claim still holds but the recorded mouse values and
higher human density do not. Round 1 found that the notebook hid the saturation
of d', that the marker list decides some outcomes, that the ZINB fit departed
from the criterion, that fig6c missed the legend's rule on groups below 10 cells
and that no test had been repeated with the Methods' noise limits; all were
addressed with no change of outcome, and four questions went to a reader in
`questions/chartrand-2023.yaml`, still unanswered after round 2. Round 2 found
sentences the outputs did not support, among them that one subclass always forms
and two wrong numbers in fig6b, which were corrected, and that the derived mouse
marker list has 613 genes against the paper's 4,020; a list of 4,052 was added
and changed no outcome. The entry ran in 22 minutes at first and 28 minutes
after round 2. Two full runs failed before the first complete one, on a GitHub
503 error and on a bug in an added check, and the re-run after the reader's
answer showed that the ANOVA on ranks gave rounding noise where a group has one
cell; those tests are now reported as undefined, with no change of outcome.

In 145 of 210 files, 2587 long square sweeps stop before the end of the current
step and the samples not acquired are stored as zeros with no note, so the
potential jumps to 0 mV, by 82 mV in the median sweep, and in 2568 of them spike
detection finds more spikes than in the recorded part (major). The dataset holds
the Seattle recordings only: the 50 cells of the paper's strict L1 set recorded
in Amsterdam (22) and Szeged (28), used for the LAMP5 gradient and the held-out
test, have no file (major). 38 files hold nucleated-patch sweeps, but no field
gives the patch's diameter or surface area, which the conductance densities of
Fig. 3F need (major). The files do not state the donor's medical condition, and
the paper's public table gives it for 86 of the 194 cells analysed and 20 of the
71 reconstructed ones (major). The other findings on the data are minor. The
files carry no transcriptomic type, subclass, layer or brain region, which can
be joined from the code repository's table through the session id; no field says
which sweeps passed quality control; `bias_current` is stored in pA in all 210
files, where the NWB schema fixes amperes; six files have a date and time in
place of the cell name; one file has units written as b'volts' or b'amperes';
sex is `unknown` in one file where the table gives M; two files give an age of
P0.0D and the species is spelled in two ways; and the description does not say
how the 210 cells were selected. The zeros, the pA unit, the age and species
entries and the selection were not reported by the blind attempt and were added
in the reconciliation, which found 15 of the 16 earlier findings still present;
the other, that the feature code was not released, had been missed in the IPFX
fork. On the paper's side, 22 of the 272 strict mouse cells have no file in
DANDI 000020, the deposit of the mouse TEa recordings is not named, and the
marker gene lists and ZINB fits are not public. The legend of Fig. S3A gives R2
= 0.74 where the authors' saved notebook gives 0.359, and their saved d' matrix
has six pairs of human types below 2.2, not four. The code departs from the
paper in the adaptation ratios, the noise limits (0.3 and 2 mV against 0.2 and
0.5 mV), the ANOVA of Fig. 3D, the mouse areas it compares, the normalization in
the negative binomial d' and the groups below 10 cells in Fig. 6C. Six questions
are put to the paper's authors: which ANOVA gave p < 1e-38 in Fig. 3D, where the
mouse TEa recordings are deposited, whether the patch diameters can be added and
the mouse recordings of Fig. 3F are those in DANDI 000020, whether the medical
condition can be given for every donor, whether the Amsterdam and Szeged
recordings will be deposited, and which d' was taken as high in Fig. 6A.

The author's points on the protocol: the `fig3d-ephys-species` criterion orders
a block when readings disagree while step 1.6 allows a stated assumption, and
the criterion was followed; `fig6d-gmm-subclass-f1` fixes seed 0 while the
protocol takes seeds from the claim name, and both were run; many `elsewhere`
claims have no criterion, so their outcomes rest on the author's rules; the
measure of `fig1a-human-types-separated` saturates with cell number, and it was
applied as written and said to weigh little against the paper; several criteria
define no partial outcome, and the protocol's general definition was used; and
`not_runnable` has to be shown in the notebook, so that section makes a request
to the host that does not answer.

---

The main finding on human layer 1 held up in this data: its interneuron subclasses differ in electrophysiology, notably sag and initial firing rate, and rosehip cells show strong sag and irregular firing. As reported, mouse cells had less sag, smaller spikes and higher rheobase, but this is left undecided because the paper's extreme significance threshold is met or missed depending on the test. Electrical and transcriptomic distinctness of cell types were correlated, but less strongly than reported, with a rebuilt gene list. Whether human types are more distinct in gene expression than mouse types stays unsettled, as the measure saturates. The species difference in A-type potassium conductance could not be tested as patch sizes are missing.
