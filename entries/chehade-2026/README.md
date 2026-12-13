# Chehade et al. (2026) from DANDI:002042 and the paper's Zenodo deposit

Tests the findings of [Chehade et al. (2026)](https://doi.org/10.64898/2026.05.29.728524) on M1
calcium imaging in MitoPark mice and littermate controls.
[DANDI:002042](https://dandiarchive.org/dandiset/002042/0.261028.2212) holds the raw one-photon
videos of 103 sessions of 28 mice and nothing derived from them, so the analysis runs on the CNMF-E
traces, cell lists and reach times of the paper's Zenodo deposit (records
[20213678](https://doi.org/10.5281/zenodo.20213678) and
[24798336](https://doi.org/10.5281/zenodo.24798336)). Each of the 103 trace files is linked to a
DANDI file by subject and age, and its row count equals the video's frame count.

| Claim | Outcome |
|---|---|
| Reaching at 14 weeks, and its decline from 16 weeks (Fig. 1B-C, two claims) | Blocked: data missing |
| RUSBoost decodes reaches above shuffled data (Fig. 2J-K) | Reproduced |
| Reach epochs shorten in MitoPark mice (Fig. 2M) | Reproduced |
| Event frequency lower in non-reach and reach epochs, by stated percentages (Fig. 2N, 2O) | Not reproduced (assumed) |
| Event AUC unchanged (Supp. Fig. 2B-C) | Reproduced (assumed) |
| CSp and IT frequency unchanged in non-reach epochs; IT unchanged in reach epochs (Fig. 3C, G, H) | Reproduced (assumed) |
| CSp frequency declines in reach epochs by 22, 45 and 88% (Fig. 3D) | Not reproduced (assumed) |
| Subtype AUC unchanged (Supp. Fig. 2D-G) | Reproduced (assumed) |
| Pairwise correlations unchanged (Supp. Fig. 3) | Blocked: not runnable |
| Fewer modulated neurons in MitoPark mice (Fig. 4D) | Reproduced (assumed) |
| Larger up-modulation magnitude at 18 and 20 weeks (Fig. 4E) | Reproduced (assumed) |
| Larger down-modulation magnitude at all ages (Fig. 4F) | Partially reproduced (assumed) |
| Larger variability, up- and down-modulated (Fig. 4G, 4H) | Not reproduced (assumed) |
| Fewer modulated CSp neurons (Fig. 4L) | Reproduced (assumed) |
| CSp magnitude and variability not robustly changed (Supp. Fig. 4, two claims) | Reproduced (assumed) |
| Longitudinal stability of CSp categories (Fig. 5, two claims) | Blocked: data missing |
| Seven functional clusters (Fig. 6A) | Reproduced (seed sensitive) |
| Clusters overlap modulation categories (Supp. Fig. 5E) | Reproduced (assumed) |
| Cluster proportions differ in 4 of 7 clusters at 20 weeks (Fig. 6F-I) | Partially reproduced |
| Logistic regression decodes reaches with high balanced accuracy (Fig. 7A) | Partially reproduced (assumed) |
| Balanced accuracy does not differ between groups (Fig. 7A) | Reproduced (assumed) |
| MitoPark activity needs more PCs for 85% variance (Fig. 7B) | Reproduced |
| Cluster weights diverge (Fig. 7C) | Blocked: not runnable |
| Weight SD across folds does not differ (Supp. Fig. 6A) | Reproduced |
| Striatal TH loss; lens positions matched (Supp. Fig. 1I, 1D-F) | Blocked: not runnable |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The paper leaves several method details open: which SD the event threshold uses, which statistic
the IDEAS peri-event workflow tests against its shuffles, and which periods supply the non-reach
segments of the logistic regression. Each was run under every reading, and outcomes marked
"assumed" rest on the reading adopted. The mixed models are statsmodels MixedLM with Wald z tests,
not lmerTest with Kenward-Roger df. The attempt record, with the reasons and the differences from
the paper's method, is [`attempts/chehade-2026-01.yaml`](../../attempts/chehade-2026-01.yaml).

Checks made in the notebook: every trace file links to one DANDI file with the same frame count;
the DANDI genotype and cell type agree with the deposit's mouse table for all 103 sessions; the
cell lists match the trace headers in name and status; the frame interval is 0.04996 s (20.02 Hz)
in every file and the DANDI rate is 20.015 to 20.017 Hz; the traces and reach times share a clock
(on average 33.6% and 37.9% of cells modulated at the true reach times, in the two reach
sources, against 7.5% and 7.2% with the reaches moved 30 s; true above shifted in 93 of 94 sessions).

- `reproduce_chehade_2026.ipynb`: the analysis. It takes about 25 minutes, most of it streaming
  2.3 GB of traces from Zenodo.
- `chehade.py`: loading from DANDI and Zenodo, the epochs, the event detection, the peri-event
  classification, RUSBoost, the logistic regression, spectral clustering and the mixed models.
  Other notebooks on this dataset can import it.
