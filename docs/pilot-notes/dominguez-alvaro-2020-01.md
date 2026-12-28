# dominguez-alvaro-2020, Dominguez-Alvaro et al. 2020

Twenty-nine claims reproduced on the dataset, two partially and one not
reproduced; none is blocked. Five outcomes rest on an assumption:
`spatial-random`, that the points and window are those of the orthogonal
counting frame; `targets-layer2` and `joint-type-target-layer2`, that a synapse
without a target tag is on a spine head when its note, or its partner's, says it
shares a spine with a head synapse; and `neck-as-smaller-layer2` and
`target-as-size-similar-layer3`, that the ANOVA is on one mean per case and
target. Both verification rounds agreed with all 32 outcomes and nothing was
proposed after the second, so there was no third round. It pins version v1. The
paper, Dominguez-Alvaro et al., "3D Ultrastructural Study of Synapses in the
Human Entorhinal Cortex" (Cerebral Cortex, doi:10.1093/cercor/bhaa233),
reconstructs synapses in 3D from 24 FIB/SEM image stacks of layers II and III of
the medial entorhinal cortex, from autopsies of four men, and reports their
density, spatial distribution, size, shape and postsynaptic target for
asymmetric (AS, excitatory) and symmetric (SS, inhibitory) synapses. The claims
were written from the full text and the supplement, with the main figures read
from their legends only; the paper links no code. Every claim could be tested
from the deposited segmentation tables. The files hold the paper's 2310 and 2580
reconstructed synapses, with 1690 and 1876 in the counting frame against 1690
and 1877. Density is 0.412 and 0.447 synapses/um3 with the deposited volumes,
SS are 8.00% and 6.90% of synapses, and mean AS area is 110,659 nm2 in layer II
and 124,518 nm2 in layer III (P = 0.029), all as the paper reports within
tolerance. `spatial-random` is partial: the F, G and K functions all fit a random
pattern in 16 of 24 stacks, where the criterion asks for 22, and in 13 to 17 with
the other readings of the counting frame. With all synapses of a stack in the
imaged volume, the reading the claims file finds better supported, 11 fit, which
would be not reproduced. Random patterns would reach 22 stacks with a probability
of only 0.39, but 16 or fewer has a probability of 0.008, so strictness does not
explain the shortfall. `spine-head-multiplicity` is partial because the order of
the combinations holds but at best seven of nine percentages are within
tolerance, when synapses and not heads are counted.
`ss-shape-size-not-significant` is not reproduced: with individual synapses all
four ANOVAs are significant (P of 2.1e-05 or less), and with case means only the
area in layer II is (P = 0.042), which hangs on a single fragmented synapse
(P = 0.086 without it). Some reproduced claims of absence are fragile.
`target-as-size-similar-layer3` has P = 0.895 for area on case means and 4.7e-06
on individual synapses, and rests on one large neck synapse of case AB3;
`as-size-by-shape-layers-similar` would fail with a t-test on fragmented AS
(P = 0.043 for area). With explicit tags only, the two layer II target claims
would be partial. Round 1 found that the spatial outcome depends on the reading,
that the results on SS size and on the unit of the ANOVA are fragile, that the
match with Table 5 is not independent support for the note-based targets and that
the "dos cabezas" (two heads) notes were ignored without saying so; in reply the
readings, variants and counts were added. Round 2 found a density printed as
0.411 for 0.412, statements on spatstat that no output showed, which were
removed, and code that hid any `.seg` archive lacking a single synapse;
correcting it showed a fourth stack that differs from the tables. No outcome
changed in either round. The F, G and K functions are written in Python, as the
locked environment has no R, and no output compares them with spatstat. The
author asked a reader no questions. The notebook ran in 382 s at first and 487 s
at the end, mostly spatial simulations. The data proxy returned HTTP 500 once,
so the loader now retries.

The areas and perimeters of the synaptic apposition surfaces (SAS) and the
counting frame volumes are deposited before the correction for shrinkage, and no
file says so, while the paper states that all measurements were corrected
(major). The deposited case means of AS are 0.93 times the paper's areas and
0.965 to 0.967 times its perimeters, and neither the correction factors (0.90,
0.93 and 0.97) nor the fixation artifact of each stack is in the dataset. The
adaptive-frame `.seg` archives of three stacks hold another version of the
segmentation than the tables and the orthogonal-frame archives (major): 142
synapses against 148 in IF10 layer III stack 1, 6 of them with the other type,
163 against 179 in IF10 layer III stack 2 and 194 against 180 in AB1 layer II
stack 2. In AB1 layer II stack 3 both archives have a synapse 7 where the tables
have a synapse 6. Nothing says which version is final; the tables give the
paper's counts. The other findings on the data are minor. The two tables in the
folder of layer II, case M16, stack 3 are named as layer III and have the same
file names as the real layer III tables, so files gathered by name would be mixed
up or overwritten. Six synapses outside the counting frame have an SAS area
between -2e30 and -1.05e32 and no perimeter, and three others, one of them in the
counting frame, hold the sentence "No SAS has been created". Shape, target and
spine sharing are in one free-text column in Spanish with several spellings and
no definitions. The FIB/SEM images are not in the dataset, so the segmentation,
types and targets cannot be checked against them. In the paper, Supplementary
Table 4 gives 23 SS with a known target for case M16 in layer II where the files
hold 47, which agrees with the 124 of Table 5, and Table 2 gives 130 SS in layer
III where Table 4 and the files give 129. The questions put to the paper's
authors are which synapses, volume, edge correction and rule for a fit were used
for the F, G and K functions, which unit and post hoc test the ANOVAs used, which
test, unit and shapes were used for SS size, how normality and homoscedasticity
were tested, whether the percentages of Figure 7 are of synapses or of heads, and
whether synapses noted as sharing a spine but without a recorded target were
counted on heads.

The author's points on the protocol: it does not say how to weigh the dataset's
documentation against the paper, and the descriptor, which names the orthogonal
counting frame for the spatial analysis, was followed where the claims file
prefers all synapses; "the stack's box" is unclear for an aligned stack, as up to
38% of the enclosing box is blank, and both that box and the imaged volume were
run; the threshold of 22 of 24 stacks is hard to meet, as random patterns would
pass in only 20.9 on average, and it was kept and this reported; it does not say
what to enter under `measured` when no reading matches fully, and the closest
reading was used; it is unclear whether inferring a missing tag counts as a
method assumption, and it was marked as one where it changes the outcome; and
with four cases per layer the exact Mann-Whitney P cannot go below 0.029, so
claims of no difference judged on it are weak tests.
