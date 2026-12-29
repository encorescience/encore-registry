# Feyerabend, Pommer et al. (2026) from dandiset 001776

Tests the findings of [Feyerabend, Pommer et al. (2026)](https://doi.org/10.1038/s41467-026-73734-5) on
[DANDI:001776](https://dandiarchive.org/dandiset/001776/0.261007.1914), which holds patch-clamp recordings of 483 neurons from the
lateral prefrontal cortex (LPFC) and V1 of 51 marmosets, with 24 reconstructions. EXC are excitatory cells, FSI fast-spiking
interneurons and NFSI other interneurons.

| Claim | Outcome |
|---|---|
| Cells can be given the paper's cell type and area | Partially reproduced (on an assumption) |
| 483 neurons passed quality control, 269 in LPFC and 214 in V1 | Reproduced |
| 33 male and 18 female animals, median age 5.08 years | Reproduced |
| In the shared UMAP, spiny cells lie with mouse EXC and aspiny cells form two groups | Reproduced (on an assumption) |
| UMAP features classify marmoset cells better than raw features | Not reproduced (on an assumption) |
| Raw features classify mouse cells better than UMAP features | Reproduced (on an assumption) |
| Human cells are classified less well, equally by both feature sets | Not reproduced (on an assumption) |
| High predictive value for FSI and EXC, lower for NFSI | Partially reproduced (on an assumption) |
| Predicted FSI are aspiny, EXC spiny, 20% of NFSI spiny | Partially reproduced |
| 450 cells in layers I to III | Reproduced |
| 8, 8 and 5 of 13 features differ between areas in EXC, FSI and NFSI | Not reproduced |
| LPFC EXC have lower input resistance and higher rheobase | Partially reproduced |
| LPFC FSI have higher input resistance and lower rheobase | Partially reproduced |
| V1 NFSI have higher input resistance | Reproduced |
| LPFC EXC have wider action potentials | Reproduced |
| LPFC FSI have wider action potentials | Reproduced |
| NFSI action potential width does not differ | Reproduced |
| EXC dendritic length falls with input resistance | Reproduced |
| EXC dendritic surface rises with action potential width and capacitance | Partially reproduced (on an assumption) |
| Mixed model of EXC action potential width | Reproduced (on an assumption) |
| FSI input resistance and action potential width correlate | Reproduced |
| In NFSI they do not | Reproduced |
| Sag ratio is higher in V1 for all three types | Reproduced |
| Burst index is higher in LPFC for EXC and FSI | Not reproduced |
| Burst index falls from EXC to NFSI to FSI | Partially reproduced |
| Adaptation ratio is higher in LPFC for EXC and in V1 for FSI | Reproduced (on an assumption) |
| Burst index and adaptation correlate in V1 EXC, not in LPFC EXC or in FSI | Partially reproduced |
| 3 of 22 LPFC FSI burst at rheobase, none in V1 | Not reproduced |
| FSI burst index rises with latency and with the trough after the spike | Not reproduced |
| A passive model explains rheobase | Reproduced |
| Its residuals fall with burst index in FSI and rise in EXC | Partially reproduced |
| Seven further area differences of Table 1 | Partially reproduced |
| LPFC EXC have longer dendrites | Not reproduced |
| LPFC EXC have more dendritic endings | Not reproduced |
| LPFC EXC somata lie deeper | Blocked: data missing |
| Soma depth correlates with basal length | Blocked: data missing |
| LPFC FSI have larger axons | Blocked: data missing |
| FSI dendrites do not differ | Blocked: data missing |
| HEKA gives higher action potentials than npi, not wider ones | Reproduced (on an assumption) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

The files name no cell types and no identifier links them to the paper. The labels come from the paper's Source Data, matched to
the files by 18 feature values per cell. The mouse and human cells of the classification also come from there. The attempt record,
with the reasons and the differences from the paper's method, is
[`attempts/feyerabend-2026-02.yaml`](../../attempts/feyerabend-2026-02.yaml).

Checks of the data made in the notebook: counts, sexes and ages; units, sampling rates and pulse lengths; onset and size of the
current pulse in the table against the stimulus trace; the direction of the response to each hyperpolarising step; recordings deposited twice; and, for
each matched cell, area, amplifier, dendritic type and age against the paper's. Two rules of the paper's code are tested on the values as well,
the removal of spikes under 1 ms apart and the limit on the holding current.

Where the paper's supplement and its code define a feature differently (the hero sweep, the time constant, the fast trough), both are run. The mixed model of
AP width is reproduced with the code's time constant and not with the supplement's. The adaptation claim and the claim on its correlation with the burst index
rest on different measures of adaptation. The label match is weak for 7 cells, and the claims are repeated without them: of those on
the matched labels, only the claim on the order of the burst indices would then have another outcome (reproduced). The classification was not repeated without them.

- `reproduce_feyerabend_2026.ipynb`: the analysis. It takes about 30 minutes, most of it for the classification.
- `marmo.py`: streaming the files, the quality control and features of the paper's code, the match to the Source Data, the
  classification, the statistics and the measures of the reconstructions. Other notebooks on this dandiset can import it.
