# dominguez-alvaro-2019, Dominguez-Alvaro et al. 2019

Fifteen claims reproduced on the dataset, three partially, none not reproduced
and 23 blocked, all for missing data; the cross-species claim
`table6-cross-species-pattern`, which also uses the values for monkey, cat and
rat printed in the paper's Table 6 (`with_inputs`), is counted apart and
reproduced. Two outcomes, `table2-control-ss-targets` and
`table3-control-sas-by-target`, rest on an assumption, that a symmetric synapse
tagged as on both a spine neck and a spiny shaft (Symmetric 35 of M16 stack 3)
is counted on the shaft. Both verification rounds agreed with all 42 outcomes
and nothing was proposed after the second, so there was no third round. It pins
version v1, the only published version. The paper, Dominguez-Alvaro et al., "3D
Electron Microscopy Study of Synaptic Organization of the Normal Human
Transentorhinal Cortex and Its Possible Alterations in Alzheimer's Disease"
(eNeuro, doi:10.1523/eneuro.0140-19.2019), reconstructs synapses in FIB/SEM
stacks of Layer II from five control cases and five cases with Alzheimer's
disease (AD), and reports that asymmetric synapses (AS) prefer spine heads and
symmetric ones (SS) dendritic shafts, and that in AD fewer AS are on spine
heads, more are on shafts and more are fragmented, with no difference in
synapse size. The claims were written from the full text and the four extended
data tables, without the figure images; the paper links no analysis code. The
claims on the control cases could be tested, from the authors' own tags for
shape and target, as the image stacks are not in the dataset and the
classification could not be repeated; every claim on the AD cases or on the
comparison with them could not. Of 1392 AS with a known target (paper 1396),
58.9% are on spine heads and 40.6% on shafts, against 59.1% and 40.4%, and
92.0% of 112 SS are on shafts. Synapse type and target are associated
(chi-square 116.20, paper 117.06), AS are more curved on heads than on shafts
(0.052 against 0.041), and macular AS are smaller than the other shapes in
area, perimeter and curvature. All 18 mean sizes by target and all 21 by shape
are within tolerance. The tests pool the synapses of five people as
independent, as the paper does; by case, the preference of AS for heads holds
in all five, but the difference in curvature is clear only in AB1 and M16. The
assumed place of Symmetric 35 was chosen from the paper's own Extended Data
Table 2-1, so the agreement with Table 2 is partly circular, though the size of
the one SS left on a neck (19,189 nm2, paper 19,199) supports it independently;
on a neck both claims would be partially reproduced.
`fig5-control-single-multiple` is partial because pairs of two AS on one head
are 4.3% and multiple synapses 6.6%, against 3.6% and 5.5%; all four of its
values pass only if the notes of M16 stack 3 alone are left out, and three of
four if the whole Notes column is. `table4-control-ss-shapes` and
`fig1c-control-type-share-by-shape` are partial because of a single synapse,
tagged perforated where the paper's Table 4 counts it as horseshoe-shaped. The
criteria of these three do not define a partial outcome, and the record says
that it is a judgement. Round 1 found that the Figure 5 outcome hangs on which
annotations are used, that the circularity of the assumption was not stated,
that the inclusion flags had not been checked against the geometry of the
counting frames and that only one of the 15 EspINA sessions had been compared
with its spreadsheets; in reply all 27 groups of synapses sharing a head were
printed, the flags were checked, and the comparison of all 15 sessions added a
finding. Round 2 found that leaving out the whole Notes column, the more
natural rule, keeps the Figure 5 claim partial, that seven of the 65 synapses
included only in the Espacial sheets were not shown to be explained by the
frames, and that some statements, among them the searches for AD data, had no
printed output; these were corrected, and the searches of EBRAINS and DataCite
now run in the notebook and find no deposit of the AD stacks. No outcome
changed in either round. The author asked a reader no questions. The author's
session took under half an hour, and the notebook ran in 26 s at first and 39 s
at the end. The first full run failed on a syntax error in one cell, which was
fixed.

The dataset holds the five control cases and none of the five AD cases (IF1,
IF2, IF6, VK11 and VK22), as its title and description say, though it is linked
to a paper whose main result compares the two groups, and 23 of the paper's 42
claims cannot be tested (major). The two spreadsheets of each stack have a
column with the same heading, Inc. Global CF, that marks different synapses:
they disagree for 805 of the 3423 synapses found in both, with 2700 included in
Morfologia y Post and 1989 in Espacial (major). Espacial follows the orthogonal
counting frame (91% of centroids agree) and Morfologia y Post the adaptive one
(90%, checked in 14 of the 15 stacks); the data descriptor does not mention
that there are two, and counts or densities that mix a sheet with the other
frame's volume come out wrong. Espacial also lacks 54 synapses of the other
sheet and has 17 that the other lacks. The other findings on the data are
minor. Shape, target and spine sharing are free-text tags in Spanish that the
descriptor does not define, with spelling variants, and in M16 stacks 2 and 3
spine sharing is in a separate Notes column; the size columns have no units and
are not said to be uncorrected for shrinkage, and SAS Area Ratio is not said to
be the paper's curvature. Inside the counting frame twelve asymmetric synapses
have no shape tag, one synapse has two targets, one is tagged as the same
synapse as another and both are counted, two are tagged duplicated and four
have no size. The tags give slightly different counts from the paper's, in 4 of
40 counts by case for shape, by one synapse each, and 3 of 40 for target, by up
to four. The descriptor's methods say the stacks come from "the temporal cortex
(layer 3)", while its title and abstract, the file names and the paper say
Layer II of the transentorhinal cortex, and it lists .csv files that are .txt
files. Two of the 15 EspINA sessions do not hold what their spreadsheets do:
that of AB1 stack 1 has a shape for one of the 117 included synapses that have
one in the spreadsheet, and that of AB1 stack 2 notes one more pair sharing a
spine. In the paper, Table 4 and the Results count 5 perforated and 16
horseshoe-shaped SS in controls, but the means of Table 5 fit 6 and 15, as the
deposited tags have them. The questions put to the paper's authors are whether
Symmetric 35 was counted on a spiny shaft, and whether that is the rule for a
synapse at the base of a spine, and whether the three pairs noted in M16 stack
3, the pair noted in the session of AB1 stack 2 and the head with three AS in
AB2 stack 1 were left out of Figure 5, where the deposited annotations have 18
pairs of two AS and the printed 3.6% fits 15.

The author's points on the protocol: it does not say whether a reading may be
chosen because it matches the paper's own table, and this was done, marked as
an assumption and shown with the other reading; several criteria say only when
a claim is reproduced, and partially reproduced was used where the main pattern
held and some values missed; a tolerance of 10% on a 3.9% share is less than
one synapse, so two partial outcomes rest on a single synapse, and the criteria
were applied as written; it has no outcome for a claim that is half testable,
and the comparisons of controls with AD were blocked, with the control half
given in the notes where useful; the species values of Table 6 have no separate
source to pin, so the paper's table was listed as the input and the values
typed into the notebook; and the newest entry pointed to for formats follows
pilot-5 and lacks finding severity and tagged finding cells, so the protocol
text and the schema were followed.
