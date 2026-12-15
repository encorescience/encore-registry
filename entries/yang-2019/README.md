# Yang, Günter, Qi, Radnikow & Feldmeyer (2020) from EBRAINS 10.25493/93YQ-6QM

Tests the findings of [Yang et al. (2020)](https://doi.org/10.1093/cercor/bhz324) that can be
tested on EBRAINS [10.25493/93YQ-6QM](https://doi.org/10.25493/93YQ-6QM) (version v1), the lab's
folder of patch-clamp recordings from layer 6 of rat barrel cortex. The dataset holds the authors'
Igor analysis files, summary workbooks, per-cell lab notebooks and raw HEKA recordings, with no
index that ties them to the paper's figures. This attempt tests the claims whose analysis files can
be tied to an experiment: the nicotinic responses (Figure 3), the dose-response curves (Figures 1J
and 3C), the mEPSC changes (Figure 4, Supplementary Figure 4) and the paired recordings (Figures 5 to 7 and Supplementary
Table 1).

| Claim | Outcome |
|---|---|
| Muscarinic EC50s of hyperpolarizing and depolarizing PCs (Fig 1I,J) | Reproduced |
| 30 uM ACh in atropine has no effect on CC or CT PCs (Fig 3A) | Reproduced |
| 1 mM ACh in atropine depolarizes CT PCs by 7.7 mV (Fig 3B) | Reproduced |
| 1 mM ACh in atropine has no effect on CC PCs (Fig 3B) | Reproduced |
| Nicotinic EC50 of 1.2 mM (Fig 3C) | Reproduced |
| DHbE blocks the nicotinic depolarization (Fig 3D) | Reproduced |
| ACh lowers mEPSC frequency of CC PCs, reversed by TRO (Fig 4B) | Reproduced |
| mEPSC amplitude of CC PCs unchanged (Fig 4C) | Reproduced |
| ACh raises mEPSC frequency of CT PCs, reversed by DHbE (Fig 4E) | Reproduced |
| mEPSC amplitude of CT PCs unchanged by ACh and DHbE (Fig 4F) | Not reproduced |
| DHbE lowers mEPSC frequency of CC PCs in ACh and TRO (Supp Fig 4) | Reproduced, on an assumption |
| ACh lowers uEPSP amplitude at CC-presynaptic connections (Fig 5) | Reproduced |
| ACh raises PPR at CC-presynaptic connections (Fig 5) | Reproduced, on an assumption |
| ACh raises CV and failure rate (Fig 5E) | Reproduced, on an assumption |
| Rise time, latency and decay time unchanged (Supp Table 1) | Reproduced |
| ACh enhances CT-presynaptic connections (Fig 6) | Partially reproduced (a change to reproduced is proposed) |
| TRO reverses the ACh effect at CC-presynaptic connections (Fig 7A,B) | Reproduced, on an assumption |
| PPR with ACh and TRO below control (Fig 7B) | Reproduced, on an assumption |
| One CC-CT pair recovers with PIR and TRO, not PIR alone (Supp Fig 5) | Reproduced |
| Morphology, class counts and the response-span correlation (Fig 2A,B,D); FoxP2 staining (Supp Fig 3) | Blocked: data missing |
| Responses of CC and CT PCs to 30 uM ACh (Fig 2C) | Blocked: metadata insufficient |
| Figure 1 single-cell experiments, intrinsic properties (Supp Fig 2) | Blocked: metadata insufficient |
| Atropine on mEPSCs, DHbE at CT-presynaptic pairs (Fig 7C) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Checks made on the data: the nicotinic traces' sampling (10 kHz, volts) and application lengths
(50 to 70 s); the agreement of the membrane potentials measured here with the values the authors
stored in each file and in the summary files; the agreement of the uEPSP amplitudes and PPRs
recomputed from the sweeps with the summary workbook (amplitudes match closely; CV and failure
rate less so); the agreement of the folder's several mEPSC summary files with each other and with the Numbers sheets; the counts of cells and connections against the paper; and inventories of the FoxP2 folder and of the conditions and kinds of recording named in the lab notebooks beside the raw recordings. Several experiments hold
fewer cells or connections than the paper, there are no morphological reconstructions, the cell
classes are given only in file names, a workbook column and lab notebooks, and the workbook's TRO
column holds the values of ACh with PIR and TRO for two connections, with the other columns of that condition headed "washout". No file has a name that identifies it as an immunofluorescence image (FoxP2, M4, Alexa, fluorescence or staining). The CT mEPSC amplitudes give P values that differ from those printed for Figure 4F, the folder's EPSP analysis files hold the average as their first sweep, and four files whose names contain "?" cannot be fetched.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/yang-2019-01.yaml`](../../attempts/yang-2019-01.yaml).

- `reproduce_yang_2019.ipynb`: the analysis. It takes about 15 minutes, most of it streaming
  about 2 GB of analysis files from the EBRAINS data proxy.
- `l6ach.py`: listing and streaming the dataset's files, reading Igor packed experiments and Apple Numbers files, the
  membrane-potential, Hill-fit and uEPSP measures, and the map from the paired-recording workbook to
  the analysis files. Other notebooks on this dataset can import it.
