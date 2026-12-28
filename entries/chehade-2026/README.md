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
| Event frequency lower in non-reach epochs, by stated percentages (Fig. 2N) | Partially reproduced (assumed) |
| Event frequency lower in reach epochs, by stated percentages (Fig. 2O) | Not reproduced (assumed) |
| Event AUC unchanged (Supp. Fig. 2B-C) | Reproduced (assumed) |
| CSp and IT frequency unchanged in non-reach epochs; IT unchanged in reach epochs (Fig. 3C, G, H) | Reproduced (assumed) |
| CSp frequency declines in reach epochs by 22, 45 and 88% (Fig. 3D) | Not reproduced (assumed) |
| Subtype AUC unchanged (Supp. Fig. 2D-G) | Reproduced (assumed) |
| Pairwise correlations unchanged (Supp. Fig. 3) | Reproduced (assumed) |
| Fewer modulated neurons in MitoPark mice (Fig. 4D) | Reproduced |
| Larger up-modulation magnitude at 18 and 20 weeks (Fig. 4E) | Reproduced |
| Larger down-modulation magnitude at all ages (Fig. 4F) | Partially reproduced |
| Larger variability, up- and down-modulated (Fig. 4G, 4H) | Not reproduced |
| Fewer modulated CSp neurons (Fig. 4L) | Reproduced |
| CSp magnitude and variability not robustly changed (Supp. Fig. 4, two claims) | Reproduced |
| Longitudinal stability of CSp categories (Fig. 5, two claims) | Blocked: data missing |
| Seven functional clusters (Fig. 6A) | Reproduced (seed sensitive) |
| Clusters overlap modulation categories (Supp. Fig. 5E) | Reproduced |
| Cluster proportions differ in 4 of 7 clusters at 20 weeks (Fig. 6F-I) | Partially reproduced |
| Logistic regression decodes reaches with high balanced accuracy (Fig. 7A) | Reproduced |
| Balanced accuracy does not differ between groups (Fig. 7A) | Reproduced |
| MitoPark activity needs more PCs for 85% variance (Fig. 7B) | Reproduced |
| Cluster weights diverge (Fig. 7C) | Not reproduced (assumed) |
| Weight SD across folds does not differ (Supp. Fig. 6A) | Not reproduced (assumed) |
| Striatal TH loss; lens positions matched (Supp. Fig. 1I, 1D-F) | Blocked: not runnable |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The paper leaves some method details open: which SD the event threshold uses and which periods
supply the non-reach segments of the logistic regression. Each was run under every reading, and
outcomes marked "assumed" rest on the reading adopted. The statistic of the IDEAS peri-event
workflow is taken from its public source. The mixed models are fitted by REML with Satterthwaite
df, the closest to the paper's Kenward-Roger df that can be computed without R. The quantile
mixed models of Supp. Fig. 3 and the GAMM of Fig. 7C are replaced by stated substitutes. The
Firth fit of the logistic regression did not converge in the notebook the second verifier
reviewed, so its balanced accuracies depended on floating-point rounding; the corrected fit gives
0.82 to 0.90. A third verification round agreed with the three changes of outcome that followed from
this and from a reading of the Fig. 2N criterion. The
attempt record, with the reasons and the differences from the paper's method, is [`attempts/chehade-2026-01.yaml`](../../attempts/chehade-2026-01.yaml).

Checks made in the notebook: every trace file links to one DANDI file with the same frame count;
the DANDI genotype and cell type agree with the deposit's mouse table for all 103 sessions; the
cell lists match the trace headers in name and status; the frame interval is 0.04996 s (20.02 Hz)
in every file and the DANDI rate is 20.015 to 20.017 Hz; the traces and reach times share a clock
(on average 33.6% and 37.9% of cells modulated at the true reach times, in the two reach
sources, against 7.5% and 7.2% with the reaches moved 30 s; true above shifted in 93 of 94 sessions);
the deposited traces are scaled to unit noise SD (median 0.99 in every cohort, group and
recording year), so their units are the same across sessions; the REML fits match statsmodels
MixedLM on simulated data, and the noise estimate gives 1.985 for white noise of SD 2.

- `reproduce_chehade_2026.ipynb`: the analysis. It takes about 30 minutes, most of it streaming
  2.3 GB of traces from Zenodo.
- `chehade.py`: loading from DANDI and Zenodo, the epochs, the event detection, the peri-event
  classification, RUSBoost, the logistic regression, spectral clustering and the mixed models.
  Other notebooks on this dataset can import it.
