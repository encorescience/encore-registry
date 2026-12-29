# Chartrand et al. (2023) from dandiset 000630

Tests the findings of [Chartrand et al. (2023)](https://doi.org/10.1126/science.adf0805) on
[DANDI:000630](https://dandiarchive.org/dandiset/000630/0.230915.2257), the patch-clamp recordings of
210 human layer 1 interneurons. Mouse recordings come from
[DANDI:000020](https://dandiarchive.org/dandiset/000020/0.210913.1639). Labels, morphology features
and transcriptomes come from the paper's code repository and the Allen Institute's references.

| Claim | Outcome |
|---|---|
| The dandiset's files match the paper's per-cell table one to one | Reproduced |
| The files of DANDI 000020 match the paper's strict mouse L1 cells | Partially reproduced |
| 194 human cells with electrophysiology, by subclass | Reproduced |
| Subclasses differ in sag and initial firing rate | Reproduced |
| Sag and initial rate profiles of the subclasses | Reproduced |
| Spike adaptation is inversely related to sag, R2 = 0.74 | Partially reproduced |
| Sag and initial rate fall from NMBR to DBP to LCP2 | Partially reproduced |
| No electrophysiological feature differs with donor condition, sex or age | Reproduced |
| Input resistance varies with brain region | Reproduced |
| Rosehip (MC4R) cells have strong sag and irregular firing | Reproduced |
| Only ADARB2 MC4R fires irregularly, with stronger and faster sag | Partially reproduced |
| Mouse MC4R has moderate sag but no irregular firing | Partially reproduced |
| PAX6 TNFAIP8L3 cells burst at rheobase and have an ADP | Reproduced |
| Mouse Lamp5 Krt73 cells fire doublets and show a hump | Partially reproduced |
| Mouse cells have less sag, lower spikes and higher rheobase | Blocked: methods underspecified |
| Human and mouse subclasses vary along different features | Reproduced |
| The species differences hold against mouse TEa | Blocked: data missing |
| Mouse nucleated patches have higher A-type K+ conductance | Blocked: data missing |
| Morphology explains input resistance in human, not mouse | Blocked: not runnable |
| Subclasses differ in axon and dendrite shape | Partially reproduced |
| Cells from tumor patients have more branched dendrites | Blocked: metadata insufficient |
| Human L1 is thicker, not less dense, with smaller cell bodies | Reproduced |
| Human neurites are more tortuous, mouse dendrites more branched | Reproduced |
| Human neurons are slightly wider, with no vertical difference | Partially reproduced |
| Rosehip axons differ in path distance and branch frequency | Partially reproduced |
| PAX6 TNFAIP8L3 dendrites are wide and branched | Partially reproduced |
| Human L1 t-types are better separated than mouse ones | Not reproduced |
| Ten human and eight mouse t-types, three subclasses | Partially reproduced |
| Mouse types match four human subclasses | Reproduced |
| Subclass proportions differ between species except L1 VIP | Partially reproduced |
| Patch-seq samples fewer SST BAGE2, more PAX6 CDH12 and VIP TSPAN12 | Reproduced |
| Marker expression correlates between patch-seq and snRNA-seq, r = 0.84 | Reproduced |
| HTR1F marks rosehip cells; GRM5 and RELN are lower in ADARB2 | Partially reproduced |
| Both PAX6 t-types match the alpha7 signature and express CACNA1G | Partially reproduced |
| A-type K+ channel genes are higher in mouse and follow AP features | Reproduced |
| Electrophysiological d' follows the subclasses | Partially reproduced |
| Electrophysiological and transcriptomic d' correlate, r = 0.59 | Partially reproduced |
| Subclasses are more distinct in human transcriptomes; mouse VIP in all modalities | Partially reproduced |
| Two-cluster mixtures recover the subclasses | Reproduced |
| A classifier assigns subclasses with 82% accuracy | Reproduced |
| The classifier reaches 81% on cells from other sites | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning
and the differences from the paper's method.

Checks made on the data: every file against the paper's per-cell table (session, donor, sex, age,
cell name, recording date), recordings deposited twice, units and ranges, the response against the injected current,
and every electrophysiology feature against the paper's published value for the same cell. The
problems found are in the cells tagged `finding-...`. The attempt record, with the reasons and the
differences from the paper's method, is
[`attempts/chartrand-2023-02.yaml`](../../attempts/chartrand-2023-02.yaml).

- `reproduce_chartrand_2023.ipynb`: the analysis. It takes up to about 30 minutes, 5 of them streaming
  the 460 recordings. With a slow connection to the archive the streaming alone has taken 40 minutes.
- `earlier_findings.ipynb`: checks of the findings of the earlier attempt `chartrand-2023-01` that this one did
  not report, for the record's `reconciliation`. It takes about 7 minutes.
- `l1ephys.py`: reading the NWB files, sweep QC and all electrophysiology features. Other notebooks
  on either dandiset can import it.
- `l1stats.py`: the paper's cell tables, and the statistics, discriminants, mixtures and classifier.
- `l1tx.py`: the Allen Institute's reference matrices, marker genes, and the negative binomial
  discriminants.
