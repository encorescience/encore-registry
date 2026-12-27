# buffolo-2021, Buffolo et al. 2021

Two claims reproduced on the dataset, none partially, two not reproduced and 38
blocked, all for missing data. Three of the four tested outcomes rest on an
assumption: `fig1h-neuron-nuclear-bcatenin-up`,
`fig6b-control-excitatory-density-down` and
`fig6b-rest-ko-occludes-excitatory-density` take each deposited value as one
data point, and the two Figure 6b claims also take values headed only "VGLUT
puncta" as VGLUT1/Homer1 double-positive boutons. Both verification rounds
agreed with all 42 outcomes and nothing was proposed, so there was no third
round. It pins version 17805854, the only version. The paper, Buffolo,
Petrosino, Albini et al., "Neuroinflammation induces synaptic scaling through
IL-1β-mediated activation of the transcriptional repressor REST/NRSF" (Cell
Death & Disease 12:180, doi:10.1038/s41419-021-03465-6), exposes N2a cells and
mouse cortical neurons to supernatant from activated T cells, activated
microglia or cytokines, and reports that IL-1β selectively raises REST, that it
lowers mEPSC frequency and amplitude, the density of excitatory synapses and
the frequency of calcium transients while sparing inhibitory synapses, and that
deleting REST abolishes these effects. The claims were written from the version
of record, its supplement and the significance marks in the figures; the paper
prints no means or exact p-values and links no code. Only REST protein and
nuclear β-catenin in neurons treated with T cell supernatant (Figures 1e and
1h) and excitatory synapse density (Figure 6b) could be tested. Nuclear
β-catenin is higher after the supernatant, 1.551 against 1.000 (p = 0.0004), and
in each of the two normalisation blocks alone, but with one mean per block
p = 0.19, a test with almost no power, so the increase holds for the deposited
values and is not shown for independent experiments. REST protein is higher,
1.267 against 1.000 with 6 values per group, and misses significance by little
(Student's t test p = 0.054, Mann-Whitney 0.109 to 0.132), where the paper
prints p < 0.05. In REST-expressing (ΔCre) neurons excitatory synapse density is
lower with IL-1β, 0.518 against 1.203, but not significantly (uncorrected
p = 0.157, Bonferroni 0.31 to 0.94), and no variant of the ANOVA nor Dunn's test
changes this. In REST-knockout neurons the change is not significant either
(uncorrected p = 0.143), so that claim is reproduced by the letter of the
criterion only and does not show occlusion: the decrease it depends on was not
reproduced and the interaction p is 0.754, though the relative decrease is
larger in ΔCre neurons (-57% against -24%), the direction the paper reports.
Five blocked claims have some of their groups deposited, and the comparisons
that could be made are shown and decide nothing: REST mRNA and protein are above
control after 24 h of IL-1β (p = 0.0002 and 0.0035), and REST deletion raises
excitatory density with an uncorrected p of 0.043 and a Bonferroni p of 0.086 to
0.26. Round 1 found that the risk of pseudoreplication in Figure 1h, the failed
dependency of the occlusion claim and the Methods' rule for data that are not
normal were not stated; in reply they were, and an ANOVA with the normalisation
block as an added factor and printouts of every sheet were added. Round 2 found
that the step from "VGLUT puncta" to double-positive boutons was an unstated
assumption and that some sentences went further than the outputs, which were
corrected. Two questions on the Figure 6b criterion went to a reader in
`questions/buffolo-2021.yaml`, whether the legend's "mean number" fixes the data
point as a mean and whether the Methods' rule for data that are not normal
belongs in the criterion. The author's session took about 10 minutes, and the
notebook ran in about 14 s. The publisher's image server returned a 503 error,
so the author relied on the claims file's description of the figures, and one
error in an exploratory script was fixed.

The record is described as the dataset of the paper and is one 15 kB workbook
with the values of five measures, behind parts of Figures 1e, 1h, 3a to 3d and
6b (major). It has no data for the N2a cells, the microglia co-culture, REST4
and nSR100, the REST target genes, Figure 4, the synaptic currents of Figures 4
and 5, inhibitory synapses, calcium imaging or the supplementary figures, and
for Figure 3a to 3d it has only the control and the IL-1β 24 h group. The
paper's data statement offers data on request, and a search of Zenodo found no
other record of the paper. No value is tied to an experiment, preparation,
coverslip or cell, and nothing says what one value is or how it was normalised,
so the record cannot show whether the β-catenin increase holds across
experiments (major). The ΔCre vehicle column of the VGLUT sheet has blank cells
where the normalisation implies further values, consistent with four counts (1,
0, 0 and 0) used for the normalisation and then left out; this is an inference
from the divisors, and without them the control mean is 1.20 in place of 1
(major). Filling them in changes neither tested Figure 6b outcome, but makes the
excitatory half of the blocked `fig6bd-rest-ko-synapse-density-up` significant
under every family of comparisons. The deposited values do not give the p < 0.05
of Figure 6b for IL-1β in ΔCre neurons (major) or that of Figure 1e for REST
protein (minor). The IL-1β and VGLUT sheets are labelled Fig. 2 and Fig. 4,
where the published figures are 3 and 6, and the REST protein columns of the
IL-1β sheet do not name IL-1β (minor). All six REST protein controls of that
sheet are 1 and six of the eight REST mRNA controls are the same number, so
tests against the protein controls understate the variance, and those against
the mRNA controls probably do (minor). In the paper, the Methods call for
Kruskal-Wallis and Dunn's tests when data are not normal, while the Figure 6
legend names a two-way ANOVA; the deposited Figure 6b values fail the plain
Kolmogorov-Smirnov test in one of four groups and the Lilliefors form in three,
and the outcomes are the same by both routes. Three questions are put to the
paper's authors: what one data point of Figures 1h and 6b is and which values
belong to one coverslip or preparation, whether the "VGLUT puncta" values count
boutons positive for both VGLUT1 and Homer1, and whether values were left out of
the ΔCre vehicle group.

The author's points on the protocol: the claims file takes the plotted point as
the unit, but the record has 26 and 30 values where it reads four points per
group, and each value was used with the outcome marked as assumed; the protocol
does not say what to do when only some groups of a claim are deposited, and
those claims were blocked with the possible comparisons shown apart; a claim of
absence counts as reproduced even when the effect it should abolish was not
found, and the criterion was followed with this said in the notes; no finding
kind fits deposited values that miss the printed p-value, and `other` was used;
it does not say how to record a mapping of columns to panels inferred from sheet
headings, which was recorded as a deviation for Figures 1e and 1h; `paper/`
holds only text and the supplement, with no figures; and `docs/design.md` is out
of date, as it describes DANDI only and lists fewer blocking reasons than the
protocol.
