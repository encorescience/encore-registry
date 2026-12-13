# feyerabend-2026, Feyerabend et al. 2026

Twelve claims reproduced on the dataset, three partially, thirteen not
reproduced and five blocked, four for missing data and one for insufficient
metadata; the five classifier claims, which also need the Allen Institute
(AIBS) mouse and human cells (`with_inputs`), are counted apart and are all
blocked as `other`, as they were not attempted though nothing in the data
blocks them, and the link claim `etype-labels` is reproduced. 25 outcomes rest
on an assumption, the link and every claim that uses the e-type labels, which
the files do not hold and which were taken from the paper's Source Data by
matching feature values. The first verification round agreed with 31 of the 39
outcomes. It gave `fig4e-exc-surface-correlations`,
`fig5f-residual-burst-correlation`, both `fig6b` dendrite claims and
`fig3e-dendritic-type-by-prediction` as not reproduced where the record had
partially reproduced, and the author took all five; it gave
`table1-fsi-rin-rheobase` as not reproduced, which the author, after changing
the labels, recorded as reproduced; and it gave the two soma depth claims as
blocked for insufficient metadata, where the author kept missing data and
recorded the disagreement. The second round agreed with 37 of the 39 and held
that `table1-exc-rin-rheobase` and `fig4b-exc-length-rin` should be not
reproduced, as their criteria have no partial rule; the author proposed that
change, and a third round reviewed those two claims and agreed. It pins
version 0.261007.1914, the only published version; the paper cites none. The
paper, Feyerabend, Pommer et al., "Intrinsic neuronal diversity as a substrate
for cortical area specialization in primate vision" (Nature Communications,
doi:10.1038/s41467-026-73734-5), records 483 neurons that passed quality
control in LPFC and V1 of 51 marmosets, labels them EXC, FSI or NFSI with a
random forest trained on AIBS mouse cells in a UMAP space, and reports how
each type differs between the areas: in LPFC EXC lower input resistance,
higher rheobase and wider action potentials, in FSI the reverse input
resistance and rheobase difference, higher sag in V1, area differences in
bursting and adaptation, and longer dendrites and deeper somata in LPFC EXC
with larger FSI axons. The claims were written from the version of record and
its Supplementary Information, without the Source Data; the features follow
the authors' MATFX code (commit b825115), and the paper links no code for the
classifier, the statistics or the morphology. The cohort claims reproduce
exactly (33 male and 18 female, median age 5.08 years), and the features
computed from the traces equal the Source Data's per-cell values for most
cells (Rin 81%, rheobase 95%, AP half-width 93%, sag ratio 94%). The wider
action potentials of LPFC EXC and FSI, the NFSI input resistance, the sag
ratio, the FSI and NFSI correlations of Figure 4 and the rheobase model fit
reproduce, as does the FSI input resistance and rheobase difference, though
its Rin test passes at corrected p = 0.047 only because the files place 3 of
the paper's FSI in layer 4 or deeper (0.061 in the paper's 450 cells). The
EXC input resistance and rheobase effects hold in full, but the V1 rheobase
median is 30 against 25 plus or minus 2.5, and the EXC length to Rin tau is
-0.614 against -0.715 plus or minus 0.0715; with the classifier labels of
sheet 'Table 1' both would be reproduced. FSI differ in 6 features against 8,
and the mixed model of AP width gives an adjusted R2 of 0.180 against 0.304.
The FSI burst index difference fails (corrected p = 0.18): the Source Data's
burst indices equal the hero-sweep value for 16% of 382 cells, and a mean over
the sweeps up to the hero sweep, in no source, fits 43% and gives the FSI
result. No reading of adaptation meets `fig5b-adaptation`, but the Source
Data's Figure 5 measure is 1 minus AdaRatB1BLast, on which the claim holds in
full. The rheobase bursts (5 of 20 LPFC FSI against 3), the FSI burst
correlations and the EXC residual correlation fail. With 20 reconstructions
that have an apical dendrite (15 LPFC, 5 V1, against 20 and 11) the LPFC
dendrites are longer with more endings, but at corrected p = 0.051; predicted
NFSI are 45.5% spiny against 20.3%, on Western cells alone. Soma depth, the
FSI morphology and the amplifier effect are blocked. Round 1 found that the
value link accepted pairs that agree on 3 of 9 features, that the paper's own
450 cells went unused, that Vrest, tau and the adaptation measure did not
follow the paper's values, and that the classifier claims were recorded as
blocked when nothing blocks them; in reply the labels of the paper's
cross-area analysis (sheet 'Figure 4') were adopted, the 'Table 1' labels, the
paper's 450 cells and the Supplementary Table 2 definitions became variants,
an identifier check on 7 cells named in their SWC tables was added, and the
adaptation scale went to a reader in `questions/feyerabend-2026.yaml`. Round 2
found sentences the outputs did not support, among them no LPFC FSI
reconstruction where there is one and a stimulus difference under 1 pA where
it is 5.15 pA, and a finding worded wrongly, which were corrected; the label
check it recommended showed the 14 cells made EXC are all spiny, and a second
question went to a reader on whether the claims file misses the rule that
spiny cells are EXC. The author's work took about 1.5 hours, and the notebook
ran in about 6.3 minutes at first, with about 0.5 GB per worker, and 402 s at
the end. Nothing failed in the final run; a one-sample offset in AP width and
latency was fixed during development.

The files do not hold the paper's e-type labels, on which all its cross-area
analyses rest, and no identifier links them to the Source Data (major): the
files' numeric cell_id values appear nowhere in it, only the SWC tables of the
24 reconstructions name their source file, and labels could be attached only
by matching feature values (456 of 464). The histology is missing for most
cells (major): DendriticType is given for 110 of 483 files and SomaLayerLoc
for 131, against 212 dendritic types and 179 layers in the Source Data, and
none of the 278 Göttingen files has either, including 11 with a
reconstruction. The files hold 24 reconstructions (17 PFC, 7 V1) against the
paper's 45, only 3 with an FSI label, and no soma depth or pia position, as
the SWC coordinates are not referenced to the pia (major). In the paper, the
Source Data give 16 cells two e-types, the classifier's in sheet 'Table 1'
and another in sheet 'Figure 4', whose counts Supplementary Table 1 follows,
and the paper does not say it overrode the classifier; its per-cell tau and
Vm follow MATFX, not the definitions of Supplementary Table 2. Three files of
subject M24G give the location as NA (211 V1 cells against 214), one file
gives its layer as 'S', the PyrID column carries the description of
DendriticType, the 147 Göttingen files name their amplifier only as 'Patch
clamp amplifier', and in 105 of them the stimulus sits off zero by up to
433.6 pA, unexplained. The files hold one cell each, with no recording
deposited twice, and the pulse timing matches the traces. Three questions are
put to the paper's authors: how the published burst indices were computed,
which adaptation measure Table 1 reports, and how cells without a layer were
treated.

The author's points on the protocol: the link claim's criterion did not
foresee Source Data with labels but no identifier, and the summary-value route
of author step 1.4 was used and recorded as a deviation and an assumption; it
does not say which `blocked_by` to use for a claim left unrun to save time,
and `other` was used; several criteria define only reproduced, and the
protocol's own definition of partial was applied to them; it does not say
whether reading each whole file into memory counts as streaming, which was
done as opening files remotely took about 28 s each; and it is silent on two
blocked claims sharing one claim tag.

---

The paper's main finding, that each marmoset cell type differs in its intrinsic properties between LPFC and V1, held up in part, with cell types taken from the paper's Source Data as the files carry none. Wider action potentials in LPFC excitatory and fast-spiking cells, the fast-spiking input resistance and rheobase differences, and higher sag in V1 reproduced; the excitatory differences held in direction, with one median outside tolerance. The burst and adaptation differences did not: the published burst values do not follow the stated formula, and adaptation holds only on a measure the paper does not name. Dendrite differences were not significant with 24 of 45 reconstructions deposited; soma depth, axons and the classifier were not tested.
