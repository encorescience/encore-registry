# Feyerabend, Pommer et al. (2026) from dandiset 001776

Tests the findings of [Feyerabend, Pommer et al. (2026)](https://doi.org/10.1038/s41467-026-73734-5)
on [DANDI:001776](https://dandiarchive.org/dandiset/001776/0.261007.1914), which holds whole-cell
current-clamp recordings of 483 neurons from 51 marmosets, in lateral prefrontal cortex (LPFC) and
V1, with histology for some cells and 24 reconstructions. The electrophysiological features are
computed from the traces following the paper's MATFX code. The e-type labels (EXC, FSI, NFSI) are not
in the files; they come from the paper's Source Data, linked to the files through the cells' feature
values.

| Claim | Outcome |
|---|---|
| The paper's e-type labels can be linked to the files (link) | Reproduced (assumed) |
| Cohort: 483 cells, 269 LPFC and 214 V1, 51 marmosets; their sex and age | Reproduced |
| 450 cells in layers I to III for the cross-area analysis | Reproduced |
| Numbers of features that differ between areas per e-type | Not reproduced |
| EXC: lower Rin and higher rheobase in LPFC | Not reproduced (assumed; reproduced with the "Table 1" labels) |
| FSI: higher Rin and lower rheobase in LPFC | Reproduced (assumed) |
| NFSI: higher Rin in V1 | Reproduced |
| Wider APs in LPFC for EXC and FSI, no difference for NFSI | Reproduced |
| Sag ratio higher in V1 for all e-types | Reproduced |
| Other Table 1 differences (rates, fI-slope, latency, RMP, DFR) | Partially reproduced |
| Dendritic length against Rin in EXC | Not reproduced (assumed; reproduced with the "Table 1" labels) |
| Rin against AP width in FSI; none in NFSI | Reproduced |
| Dendritic surface against AP width and capacitance | Not reproduced |
| Mixed model of AP width on capacitance, area and amplifier | Not reproduced |
| Burst index higher in LPFC for EXC and FSI | Not reproduced |
| Burst index order EXC, NFSI, FSI | Partially reproduced |
| Adaptation by area | Not reproduced (holds on 1 minus AdaRatB1BLast, asked of a reader) |
| Burst and adaptation correlation | Partially reproduced |
| FSI bursts at rheobase; FSI burst against latency and AHP | Not reproduced |
| Passive model of rheobase | Reproduced |
| Rheobase residuals against burst index | Not reproduced |
| Longer dendrites and more endings in LPFC EXC | Not reproduced |
| Dendritic type of the predicted e-types | Not reproduced (assumed) |
| Soma depth (two claims) and FSI morphology (two claims) | Blocked: data missing |
| AP height by amplifier in aspiny cells | Blocked: metadata insufficient |
| Cross-species UMAP and classifier (five claims) | Not attempted (recorded as blocked, other) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Checks made on the data: one cell per file and no recording deposited twice; subjects, sex and age
against the paper; the 1 s pulse and its timing in the recordings table against the voltage traces;
the table's current amplitudes against the stimulus series; units and ranges of every feature; the
features computed here against the paper's per-cell Source Data values; the SWC coordinates against
the paper's soma depths. What was found: the area is missing in 3 files; the histology is missing for
most cells and for all the Göttingen cells; 24 reconstructions are present against the paper's 45
(18 matched by length to the cells of Figure 4B and 20 to those of Figure 6; the 3 FSI and one cell
without an apical dendrite are not checked), with no soma depth or pia position; the stimulus series of
105 Göttingen files sit off zero before the pulse, which their description does not explain; the e-type labels are absent and no identifier in the metadata links the
files to the paper's per-cell data (the SWC file names give one for 7 cells); one amplifier is
unnamed. About the paper: its Source Data give 16 cells different e-types in two sheets (the
14 made EXC are all spiny, as the Methods' rule for spiny cells would make them), and its
tau, burst index and adaptation ratio follow definitions other than those its text gives.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/feyerabend-2026-01.yaml`](../../attempts/feyerabend-2026-01.yaml).
