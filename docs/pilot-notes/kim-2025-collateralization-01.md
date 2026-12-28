# kim-2025-collateralization, Kim et al. 2025

Thirteen claims reproduced on the dataset, eight partially and eleven not
reproduced, and two blocked, `third-stream-cell-distribution` as `other` and
`figs1-serotype-somatic-labeling` for missing data. All 32 tested outcomes rest
on assumptions, as the paper says neither how fibres and cells were detected
nor how regions were outlined. The first verification round agreed with 33 of
the 34 outcomes and gave `vmh-intermediate-labeling` as partially reproduced
where the record had reproduced; the author took it, and also lowered
`fig5g-vmh-cea-labeling` to partially reproduced after tracing the stria
terminalis on the labeled bundle. The second round agreed with all 34 and
nothing was proposed after it, so there was no third round. It pins version
0.250712.1457, the version the paper cites. The paper, Kim, Huerta-Ocampo,
Urena, Yamamoto and Pare, "Collateralization patterns of principal basolateral
amygdala neurons delineate distinct output streams" (iScience 28, 113089),
traces the axon collaterals of basolateral amygdala (BLA) neurons in 20 rats
with intersectional viral infusions and 9 with retrograde tracers. It reports
that neurons projecting to the mPFC, anterior insula (AIC) or dorsal striatum
(dStr) share a common array of targets, that those projecting to the VMH
collateralize to the mediodorsal thalamus (MD) and anterior BNST, and that
those projecting to the ventral subiculum or hippocampus (vSBC/vHip) have few
collaterals. The claims were written from the full text and the supplement,
without the images of Figures 1 to 8; the paper has no code. The serotype
comparison could not be tested because its rats are missing, nor the
distribution of the third stream's cells, because their bodies cannot be told
from solid label and fibres at 4X. The seven common targets are above the four
unlabeled regions at each of the three sites in 19 of 20 readings, which shows
lower labeling in those regions and not absence. After vSBC/vHip infusions all
nine first-stream regions are below every first-stream group, and after VMH
infusions MD (25.5%) and the medial BNST (41.8%) are above the little-labeled
regions (12.8%) in all 20 readings. That VMH infusions label less than the
first stream is not established, with 16.2% against 16.4% for the mPFC group,
and whether collaterals are weaker than the infusion site depends on the
measure: the 12 readings by area give a partial result and the six by gray
value the claim in full. In the mixed ANOVA location and the interaction are
significant and infusion site is not (F(4,13) = 1.83, p = 0.18, against F =
4.08 in the paper); 9 regions of 18 depend on infusion site against 12, and 2
against 7 after correction. Midline thalamic neurons, which the paper does not
see with the second viral strategy, are present in three of six rats, and the
outcome rests on filled neurons in two of them. Neurons with one, two and three
tracers are found above chance, but no claim on an overlap percentage
reproduces: 48.6% against 25% for `fig7a-nlot-mpfc-nac`, 41.6% against 28% for
the pooled IPAC cells, 17.3% against 35% for `fig7e-vmh-bnst`, and 1 of the 18
values of Table 1 within tolerance. The record takes this as a disagreement
between the detector and the paper for the two VMH rats, where the red channel
is weak, and not as an error in the paper's counts. `fig7b-nlot-mpfc-dstr` is
the least secure outcome, 46.0% at the cell threshold fixed beforehand and
37.4%, within tolerance of the paper's 41%, at the one adopted later. Round 1
found that the cell detector had not been validated, that the strip used for
the stria missed the bundle, that a check on bead colour excluded nothing and
that the pixel size was unsettled; in reply 396 cells were marked by eye and
the threshold went from 5 to 8, with `fig7b-nlot-mpfc-dstr` still judged at 5
and no outcome changed by it, the colour check was withdrawn, eight misplaced
mirror circles were corrected and cell diameters were found to support the TIFF
tags. Round 2 found that a figure drew 74 thalamic bodies where its table
counted 113, as the two gave the detector different image crops, and some
statements with no printed output, which were corrected. Two corrections made
after the first results were seen, to the section background and to the
hippocampal circles, moved three claims to reproduced; both versions are shown.
The regions were placed by one observer who saw the label. The author asked a
reader no questions. The author's work ran from 04:56 to 06:35 UTC, and the
notebook ran in 7.2 minutes at first and 669 s at the end. During development
the cell detector crashed on channels with zeroed backgrounds, which was fixed.

No section has an antero-posterior level, and no region outline, density or
count is in the files, so the levels and outlines that every measure of the
paper needs had to be set by eye (major). 14 of 248 epifluorescence slides
(sub-ATI3 S01 to S08 and S11 to S13, sub-OU24I8 S01 to S03) are 7,891 to 9,261
pixels wide where the other slides of the same rats are 25,051 to 27,792, and
all state 1.887 um per pixel; their scale is about 5.66 um, so lengths read
from the sidecar are three times too small (major). The confocal sidecars state
0.478 um per pixel for all nine rats, while the TIFF tags give 0.621 um for six
of them, a factor of 1.3, and cell diameters support the tags; five files carry
tags that are no usable scale (major). The rats with the AAV9 reporter and
those of the 4.5 and 6 week survival comparison are not in the dandiset
(major). The other findings on the data are minor. Each confocal file is one
flattened page, so the paper's rules by z level cannot be applied, and some
fields of five rats come from 2, 4 or 5 slices where three are stated.
`participants.tsv` lists 8 of the 29 rats and gives sub-ATI3 as male where the
README has female, and `dataset_description.json` is missing. Field S9a of
sub-OU24R12 has no acq-3 image, which affects no count. sub-ATImPFC1 and
sub-IH23R21 are labeled in the BLA of both hemispheres, which is not stated.
sub-CL5 has no section at the levels of Ent-L and vSBC, and the hypothalamic
base of sub-AD24 is torn off, without the VMH. In the paper, F = 4.08 for five
sites and 20 rats gives p = 0.020 where 0.028 is printed, H = 30.29 for
infusion site is above the maximum of 19 for one value per rat, 91.49 is above
the maximum of 85 for a Friedman test with the five sites as blocks, and
"Bonferroni-Hochberg" names no single procedure. The Methods give green
retrobeads, where the legend of Figure 1 gives green for the first strategy and
red for the second. The questions put to the paper's authors are which ImageJ
function, threshold, normalization, weighting and region outlines gave the axon
density, how cells were detected and two tracers judged to share a soma, what
the units and blocks of the tests were and how 0.0052 was obtained, and which
beads the strategy 2 rats received.

The author's points on the protocol: it assumes NWB files, and parts of the
TIFFs were streamed by range request; it has no rules for annotation by hand,
and the placements were put in their own file, marked as assumptions; it does
not say how to handle errors found after results are seen, which were corrected
and disclosed with both results kept; it does not say when to block an outcome
that depends on a parameter the paper does not name, and the claims were judged
on a choice fixed in advance with the full grid shown; "the outcome they all
give" conflicts with criteria that say "under one reading", and the criterion
was followed; no `blocked_by` value covers objects that cannot be resolved in
readable images, and `other` was used; it gives no guidance on false positives
for claims of absence, where several thresholds, label colour and inspection
were used; and neither it nor the claims file covers rats without a region,
where complete rats were used and two alternatives shown.
