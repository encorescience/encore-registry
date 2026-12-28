# Meng et al. (2026) from dandisets 000020 and 000008

Tests the findings of [Meng et al. (2026)](https://doi.org/10.1016/j.isci.2026.117712) on the two
public Patch-seq datasets the paper reanalyses,
[DANDI:000020](https://dandiarchive.org/dandiset/000020/0.210913.1639) (mouse visual cortex) and
[DANDI:000008](https://dandiarchive.org/dandiset/000008/0.211014.0809) (mouse motor cortex), and
with the paper's model.

| Claim | Outcome |
|---|---|
| The recordings of DANDI:000020 can be matched cell by cell with the T-type labels and transcriptomes of the same cells at NeMO, and the T-type means computed through the match agree with Table S1 | Reproduced |
| The recordings of DANDI:000008 can be matched cell by cell with the transcriptomes and metadata of the same cells in berenslab/mini-atlas, and the labels of the two agree | Reproduced |
| PV cells show little spike rate adaptation over a 1 s current step, while SST cells show strong adaptation | Reproduced |
| PV cells have narrow action potentials and SST cells wider ones | Reproduced |
| The degree of adaptation varies little between sweeps at injected currents above 1.5 times the rheobase | Reproduced |
| PV interneurons have a much higher rheobase than SST interneurons | Reproduced |
| A linear classifier on half-width and dAdap alone separates PV from SST cells, as defined by multi-gene classification, with 95.3% accuracy | Reproduced |
| Classification by the single marker genes Pvalb and Sst agrees with the multi-gene classification for 89.6% of cells, with 189 cells positive for both markers | Partially reproduced |
| The classifier on half-width and dAdap agrees better with the multi-gene classification than classification by the marker genes does | Reproduced |
| The accuracy of the classification by half-width and dAdap does not differ between layers | Partially reproduced |
| The classifier trained on V1 reaches 86.4% accuracy on PV and SST cells of layer 2/3 of mouse somatosensory cortex, and 91.4% once low-confidence cells are left out | Blocked: data missing |
| About 35% of the V1 cells remain after the transcriptomic and electrophysiological quality control | Not reproduced |
| In a reference dataset of dissociated cells every cell has a microglial contamination score below 0.08 | Not reproduced |
| Across single V1 PV and SST cells, higher expression of Kcnc1 (Kv3.1) goes with a smaller half-width | Reproduced |
| Across T-types, Kcnc1 expression is strongly and negatively correlated with half-width | Reproduced |
| The T-type correlation of Kcnc1 with half-width is much the same under no, default and strict quality control of the transcriptomes | Reproduced |
| Expression of Kcnn2 (SK2) is not correlated with dAdap across V1 PV and SST T-types | Reproduced |
| Knocking out Kv3.2 or blocking Kv3 channels with TEA increases both half-width and dAdap in fast-spiking interneurons | Blocked: methods underspecified |
| Half-width and dAdap are positively correlated across V1 PV and SST T-types | Partially reproduced |
| Kcnc1 expression is negatively correlated with dAdap across V1 PV and SST T-types | Reproduced |
| Cacna1b (Cav2.2, a high-voltage-activated calcium channel) expression is positively correlated with dAdap across V1 PV and SST T-types | Reproduced |
| About 10% of V1 SST cells show onset bursting, against 1.1% of PV cells | Partially reproduced |
| Onset-bursting SST cells are concentrated in particular T-types | Reproduced |
| Cacna1g (Cav3.1, a low-voltage-activated calcium channel) is expressed more in SST than in PV cells and is positively correlated with dAdap across T-types | Reproduced |
| Among V1 PV T-types, Pvalb Vipr2 (chandelier cells) has elevated dAdap and strong Cacna1g expression, and includes a cell with onset bursting | Partially reproduced |
| With VIP and SNCG interneurons added to PV and SST, half-width, calcium-influx genes and the low-voltage-activated channel gene remain correlated with dAdap | Not reproduced |
| Kcnn2 expression is not correlated with dAdap across PV, SST, VIP and SNCG T-types | Reproduced |
| VIP and SNCG cells express more Kcnn2 than PV and SST cells | Reproduced |
| VIP and SNCG interneurons adapt more strongly than PV and SST interneurons | Reproduced |
| LAMP5 interneurons have broader action potentials yet less adaptation than SST, VIP and SNCG interneurons, although they express Kcnn2, Kcnc1 and calcium channel genes at levels like those of VIP and SNCG cells | Partially reproduced |
| Of the ion channel genes tested, those of the Nav and Kv3 families are the most strongly correlated with half-width | Reproduced |
| Half-width-related genes (Nav and Kv3) and several calcium channel genes are significantly correlated with dAdap | Reproduced |
| The high-voltage-activated calcium channel genes Cacna1b, Cacna1c and Cacna1e are expressed more in SST than in PV cells | Reproduced |
| None of the SK channel genes (Kcnn1, Kcnn2, Kcnn3) is correlated with dAdap across V1 T-types | Reproduced |
| Cacna1a is strongly expressed in both PV and SST cells but is not correlated with dAdap | Reproduced |
| Ion channel gene expression across T-types falls into two groups, correlated within and anti-correlated between groups, and Kcnn2 and Kcnn3 are anti-correlated | Reproduced |
| The gene correlations with dAdap persist at the single-cell level and when onset-bursting cells or T-types are left out, and Cacna1g stays significant | Reproduced |
| Across PV, SST, VIP and SNCG T-types, multi-gene models explain most of the variance of half-width and dAdap, and the automatically selected models have the higher adjusted R2 | Reproduced |
| Across PV and SST T-types alone, multi-gene models also explain most of the variance, and the cell-type variable is dropped by the automatic selection | Reproduced |
| The candidate gene families together explain over 90% of the variance of half-width and of dAdap | Reproduced |
| Every gene family kept in the selected models contributes to explaining half-width and dAdap, and the low-voltage-activated calcium channel family contributes least | Not reproduced |
| Among the low-voltage-activated calcium channel genes only Cacna1h stays in the selected dAdap models, with a small contribution | Not reproduced |
| The SK family stays in the selected dAdap models with a negative coefficient, against what SK channels would do | Not reproduced |
| 322 genes differ between PV and SST cells and are correlated with dAdap; 269 of them also correlate with half-width and 53 do not | Not reproduced |
| The unsupervised gene filter recovers the hypothesized genes Kcnc1, Kcnc3, Scn1a and Cacna1g | Reproduced |
| Ryr3 is expressed more in SST cells and is positively correlated with dAdap but not with half-width | Reproduced |
| Grm1 and Syt17 are correlated with dAdap | Reproduced |
| Kcnh7, Kcnq5 and Kcnip2 are expressed more in PV cells and are negatively correlated with both half-width and dAdap | Partially reproduced |
| The BK alpha-subunit gene Kcnma1 is weakly correlated with half-width and dAdap, and the beta-subunit genes are not consistently correlated with half-width | Reproduced |
| Hcn1 is differentially expressed between PV and SST cells, more in PV, with a log2 fold change near one | Reproduced |
| Genes for the accessory proteins of the SK channel (calmodulin, CK2, PP2A) are not differentially expressed between PV and SST cells | Reproduced |
| The 322 genes are enriched for ion transmembrane transporter activity, in particular potassium, calcium and sodium channels | Reproduced |
| Half-width and dAdap are positively correlated across RNA types in mouse M1, with pyramidal cells included | Reproduced |
| In M1, dAdap is not correlated with the SK channel genes | Reproduced |
| In M1, Cacna1g expression is positively correlated with dAdap | Reproduced |
| In M1, dAdap is correlated with the half-width-related genes Kcnc1, Kcnc2 and Scn1a and with Cacna1e | Reproduced |
| In M1, half-width is correlated with Kcnc1, Kcnc2, Scn1a and Cacna1e | Partially reproduced |
| In M1 some pyramidal, SST and PV cells show onset bursting, and the fraction of PV cells that do is larger than in V1 | Partially reproduced |
| The amplitude of the fast component of onset-bursting PV cells in M1 is small | Reproduced |
| M1 cells were more often recorded at high multiples of their rheobase than V1 cells | Reproduced |
| In M1 the Pvalb Vipr2 type (putative chandelier cells) is enriched for onset bursting and has high Cacna1g expression | Reproduced |
| The relation of Kcnc1 to half-width in M1 depends on cell class, being negative in interneurons only | Reproduced |
| The relation of Scn1a to half-width in M1 depends on cell class, being negative in interneurons only | Reproduced |
| The relations of Kcnn2 and Cacna1g to dAdap in M1 also depend on cell class | Reproduced |
| None of the Kv3 genes explains the half-width differences among M1 pyramidal cells | Not reproduced |
| BK channel genes show no significant negative correlation with half-width that would explain pyramidal cell differences in M1 | Reproduced |
| Half-width and dAdap are correlated across single macaque neurons from V1, LIP and PFC | Blocked: data missing |
| Within each macaque region, interneurons have a smaller half-width and dAdap than excitatory cells | Blocked: data missing |
| Half-width is larger in PFC than in V1 for macaque interneurons and rises from V1 to PFC in pyramidal cells, while dAdap is higher in PFC without reaching significance | Blocked: data missing |
| A few macaque cells show onset bursting | Blocked: data missing |
| Across macaque cell types and regions, half-width follows the expression of KCNC1 and SCN1B, and dAdap is not explained by KCNN2 but is associated with KCNC1 | Blocked: data missing |
| In macaque pyramidal cells KCNC1, SCN1A and SCN1B are lower in PFC than in V1, the sodium channel genes by more, while KCNQ5 and the SK genes KCNN2 and KCNN3 are higher | Blocked: other |
| In macaque PV interneurons KCNC1, SCN1A and SCN1B are lower in PFC than in V1, while the SK genes do not differ | Blocked: other |
| In the model, fast adaptation at step onset appears when the holding voltage is below -60 mV and is absent when it is above | Reproduced |
| In the model, raising the conductance of the low-voltage-activated calcium channel raises dAdap at a low holding voltage and has no effect at a high one | Reproduced |
| In the model, lowering the sodium conductance widens the action potential and raises dAdap; lowering the SK conductance as well lowers dAdap and leaves the width unchanged | Reproduced |
| In the model, lowering the Kv3 conductance likewise widens the action potential and raises dAdap, and lowering the SK conductance as well lowers dAdap with little change of width | Reproduced |
| In the model, half-width depends on the Kv3 conductance and not on that of the high-voltage-activated calcium channel, while dAdap rises when the first falls or the second rises | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning
and the differences from the paper's method.

The dandisets hold the recordings. The transcriptomes, and for the visual cortex the T-types, come
from the releases of the same cells (NeMO and berenslab/mini-atlas), so most claims use these
outside inputs and depend on two link claims that test the match. Four recordings are deposited
twice under two cells, one in 000020 and three in 000008; the second copy is left out.

The VIP and SNCG cells are more than the paper's, which does not say how it chose them. Four outcomes
that depend on this are marked in the record, and the notebook shows them with the paper's cell numbers.

The half-widths of the motor cortex cells, measured by the rule of the Methods, are wider than those of
Table S5. They agree when sweeps past the one with the most spikes are left out. The motor cortex notebook
shows both, and no outcome changes.

The attempt record, with the reasons, the assumptions and the differences from the paper's method,
is [`attempts/meng-2026-01.yaml`](../../attempts/meng-2026-01.yaml).

- `01-mouse-visual-cortex.ipynb`: dandiset 000020, and the table of all outcomes. It streams about 142 GB.
- `02-mouse-motor-cortex.ipynb`: dandiset 000008, and the claims that compare the two.
- `03-model.ipynb`: the Hodgkin-Huxley model.
- `meng_ephys.py`: reading the files, spikes, half-width, dAdap and onset bursting.
- `meng_rna.py`: transcriptomes, quality control, averages, regressions, DESeq2 and gene ontology.
- `hh_model.py`: the model in Brian2.

Checks shown in the notebooks: the fits against lmfit, T-type means against Table S1 and RNA type means
against Table S5, fold changes against Table S3, and the model against the values printed by the paper's
notebook.
