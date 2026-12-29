# jernigan-2026, Jernigan et al. 2026, second attempt (blind repeat of jernigan-2026-01)

Ten claims reproduced on the dataset, seven partially, six not reproduced and 15
blocked, all 15 as `metadata_insufficient`; the six claims that also use face
distances recomputed from the stimulus images (`with_inputs`) are counted apart,
with two reproduced, one partially and three not reproduced. The link claim
`data-s1-unit-link` is left out of these counts and is partially reproduced.
Eleven outcomes rest on an assumption: the six `with_inputs` claims on the
facial pattern space computed here, `fig2g-localization-set1` and
`wasp-cell-count` on the rule for linking units, `lmm-face-population` on that
rule and on the peak window, `figs5-tip-of-shank` on which end of the shank is
the tip, and `figs6b-scramble-lateral` on the reading of "within 10%". The first
verification round agreed with 40 of the 45 outcomes and gave the other five as
partially reproduced, which the author took; the second agreed with 44 and held
that `fig4d-scramble-si-declines` was reproduced where the record had partially;
the author proposed the change, and a third round reviewed that one claim and
agreed. It pins version 0.261027.1550, the only published one. The paper,
Jernigan et al., "Neural correlates of facial recognition in a social wasp"
(Cell, 2026), records 1616 visually responsive units from 31 *Polistes fuscatus*
wasps shown four stimulus sets, and reports "wasp cells" in the lateral
protocerebrum that are selective for front-facing wasps, vary more across faces
than across bodies and as a population follow the similarity of facial patterns.
The claims were written from the author manuscript and five tables of the
preprint, without the Cell supplement or the paper's R script. Units of stimulus
sets 1 and 2 could be selected and located only by matching the preprint's
selectivity indices (SI), which links 1061 units; the units of sets 3 and 4
cannot be selected or located, which blocks the counts over all sets, the
co-selectivity counts and every claim on facial features, pigment and scramble
size. In set 1, 45 units are selective for front wasps, 33 of them in the
lateral protocerebrum and 11 in the mushroom bodies, against 47, 35 and 11,
which shows that the spikes give the published indices and is not an independent
count; a variant link rule gives 42, 30 and 11, the first two outside tolerance.
The face over body result is not found: the coefficient of variation (CV) is
higher across faces in 13 of 33 wasp cells against 35 of 35, with paired t =
-1.852 (p = 0.0733) against 9.175, and one cell passes the F-test against 12.
The strongest single trial is a front wasp in 15 of 33 cells against 30 of 35.
Population activity differs among faces (F = 2.456 against 2.568) with a 0 to
600 ms window; with a 200 ms window or without two doubtful cells F is outside
tolerance but still significant. The distances between faces in neural and
facial pattern space do not correlate (R = 0.025, p 0.379, against 0.28 and p =
0.002), and none of 108 tests over 18 face distance matrices has p < 0.05; the
two reported absences of a correlation therefore show little. The different face
preferences of single cells reproduce with weak support, as shuffled trials meet
the criterion in about 90% of cases. The scramble SI falls below both others
from 100 to 540 ms, but from 580 ms on is above the silhouette SI in 12 of 13
bins, and only 4 of 33 cells show the pattern alone. Round 1 found the wrong end
of the shank taken as the tip, a weak link rule, a facial pattern space of the
author's own and a bias in the paper's F-test; in reply the space was rebuilt by
the procedure the Methods cite, body labels were checked against the images and
two questions went to a reader in `questions/jernigan-2026.yaml`, on the shank
tip and on the index that selects the body context population. Round 2 found
sentences the outputs did not support, which were corrected, and asked that
`figs5-tip-of-shank` be marked as assumed; its set 1 part holds because of wasp
3 alone. Against the first attempt, which had no verification rounds, eight
outcomes differ, six by how the same evidence was labelled and two by a reading;
nine of its ten findings are still present, and the tenth, spikes ending early
in one file, was that attempt's mistake. The author's session took about 1 h 20
min; the notebook ran in 282 s at first, with peak memory 8.1 GB, and in 1017 s
in the last clean run.

The units table holds spike times only (major): it does not mark the visually
responsive units (8072 sorted units against 1616) or give a unit's channel,
depth or neuropil. Unit ids run from 0 to n-1 in each file and are not the
paper's numbers (major): of the set 1 table units whose number exists as an id,
41.4% agree on the front wasp SI, and unit 365 of wasp 3 is beyond the file's
largest id. In wasp 19's file (sub-EXP2-4-18), 2463 of 2464 stimulus onsets are
the same time, 4489.76 s, after the end of the recording, so the responses of
its 708 units cannot be aligned (major). In seven set 1 files (wasps 2, 3, 4, 8,
9, 11 and 13) the electrodes' location and position do not go together: the
location changes 20 to 42 times along the shank and agrees with the published
neuropil for 38 to 93% of units, against 100% in the nine other set 1 files with
locations (major). The other findings on the data are minor. In all 17 set 1
files the scrambles of face_649_side_edit are named after face_659_side_edit, as
colour counts compared in wasp 4's file show. The four set 4 files describe
their stimulus table as set 3; the set 2 files pool side wasps and side
silhouettes in one category, `body`, and hold three undescribed categories;
onsets in sets 3 and 4 are 1.4 s apart, which leaves 800 ms of grey where the
Methods state 1200 ms; the files of wasps 3 and 11 lack some trials; and four
set 1 files hold the head-only faces the Methods describe for one wasp cell, in
a category that also holds other stimuli. In the paper, the body CVs of the
preprint's Table S2 cannot be recomputed from the dataset (median 0.387 against
0.822, none within 0.01) while 26 of 33 face CVs can; the dataset's body labels
match its images, and the table's values are at the level of shuffled labels
(0.431). The F-test of faces against bodies favours faces when neither matters,
as a face mean averages 10 trials and a body mean 30: shuffled trials give a
median ratio near 3.2, against 3.75 in Table S2. The Results select the body
context population by the front wasp SI, which gives 20 units and does not
match, while 53 units with a front silhouette SI above 0.2 match all three F
values, a population tried after the first result. The preprint's tables also
hold a recording (08Mar2022) and a wasp (Wasp 10) that are not in the dataset.
Five questions are put to the paper's authors: how the body means of Table S2
were formed, whether the face over body result holds with trials per mean
matched, which index selected the body context units, whether the peak windows
and the set 3 and set 4 unit lists with each unit's channel can be published,
and whether the face distance matrix can be deposited.

The author's points on the protocol: the rule that a claim depending on a
blocked claim is blocked does not fit a dependency that can be tested in part,
and claims needing only set 1 wasp cells used the set 1 result; the link claim
fixes matching by unit number and no claim lists it as a dependency, so it was
judged as written and the index match used for the others; it does not say how
strict such a match must be, and both rules were run; it is unclear whether a
blocked claim may point at an output cell, and those with partial counts do;
`measured` allows no null entries when only some values can be computed, and was
left out; the absence claims are judged under the reading that reproduces
`fig5f-mantel-neural-face`, which none does, so all readings were used; it is
unclear whether reimplementing an outside R procedure is an assumption or
`not_runnable`, and an assumption was chosen; when a published table disagrees
with data that are consistent with themselves, it is unclear whether the finding
is about the paper or the data, and it was filed under the paper; the notebook
reads the preprint's tables from `paper/`, and they are listed as an input under
the preprint's DOI; and events on different clocks are listed as critical, but
wasp 19's onsets were rated major, as the values show the problem plainly.
