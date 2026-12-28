# Azcorra, Gaertner et al. (2023) from dandiset 001038

Tests the findings of [Azcorra, Gaertner et al. (2023)](https://doi.org/10.1038/s41593-023-01401-9)
on [DANDI:001038](https://dandiarchive.org/dandiset/001038/0.261209.0921), version 0.261209.0921, which
holds fiber photometry of five genetic groups of dopamine neurons in mice on a treadmill. Two claims on
single-nucleus RNA-seq use the paper's deposit, GEO GSE222558.

| Claim | Outcome | Here |
|---|---|---|
| Striatal recordings that pass the locomotion criteria: 42, 22, 47, 74, 75 (`recording-counts-locomotion`) | Partially reproduced | 42, 22, 43, 64, 73; the files' stored values give 42, 22, 47, 74, 75 |
| Striatal recordings in the reward and air puff analyses (`recording-counts-stimuli`) | Reproduced | all eight counts equal the paper's |
| Vglut2 and Calb1 signals follow decelerations, Anxa1 signals accelerations (`fig2f-xcorr-direction`) | Reproduced | integrals -0.034, -0.031, +0.017 |
| The trough is earlier in Calb1 (0.17 s) than in Vglut2 (0.42 s) (`fig2i-trough-lag`) | Partially reproduced | 0.152 and 0.414 s; Calb1 just outside tolerance |
| PC1 and PC2 explain 64.2% and 20.1% of the variance (`fig2jk-pca-variance`) | Reproduced | 61.0% and 20.3% |
| PC angles separate the subtypes: 141, 208 and 239 degrees (`fig2l-pc-angles`) | Reproduced | 138, 207 and 234 degrees |
| 135 accelerations and 138 decelerations per recording (`fig2g-event-counts`) | Reproduced | 135.3 and 136.9 |
| dF/F rises after 62.4%, 62.3% and 57.5% of events (`ed7f-prob-transient-after-event`) | Reproduced | 62.5%, 62.2% and 57.8% |
| Peak after decelerations at 0.35 s (Vglut2) and 0.23 s (Calb1) (`ed6f-dec-peak-timing`) | Partially reproduced | 0.460 and 0.315 s; the order holds; the paper may have exchanged these means with the next panel's |
| Transients scale with the event: 214%, 243%, 206% (`fig5ab-transient-scaling`) | Reproduced | 214%, 243%, 197% |
| Reward responses: Vglut2 7.9, Calb1 12.4, DAT 5.9 (`fig4g-reward-response`) | Partially reproduced | 8.8, 13.7, 6.7; with the code's windows 7.9, 12.4, 5.9 |
| No reward response in Anxa1 (`fig4g-anxa1-no-reward`) | Reproduced | mean -0.42, p = 0.12 |
| Air puffs: Vglut2 15.8, Calb1 5.3, Anxa1 -3.7, DAT 5.3 (`fig4g-airpuff-response`) | Partially reproduced | 16.8, 5.4, -3.7, 2.7; DAT is half the printed value |
| Vglut2 prefers air puffs, Calb1 rewards (`fig4h-reward-vs-airpuff`) | Reproduced | differences +8.0 and -8.3 |
| Calb1 (3.9) and DAT (1.9) respond more to large rewards (`fig4i-reward-size`) | Partially reproduced | 4.5 and 2.4; with the code's windows 4.0 and 1.9 |
| Reward responses are the same at rest (`ed8f-rest-reward-same`) | Reproduced | p = 1 for both, 8 recordings each |
| k-means finds the subtypes with 91% accuracy (`fig6c-kmeans`) | Reproduced | 90.0% |
| Somas and axons correlate within subtypes (0.65, 0.67, 0.58) more than in DAT (0.37) (`fig7f-soma-axon-correlation`) | Reproduced | 0.650, 0.672, 0.540 against 0.365 |
| Vglut2 and Calb1 somas respond to rewards and air puffs, Anxa1 somas not to rewards (`ed9c-snc-stimulus-responses`) | Reproduced | all five parts hold |
| Striatal PCs explain 77.6% of the SNc variance (`ed9k-snc-variance-explained`) | Reproduced, on an assumption | 74.5% in the three pure subtypes; with all five groups 72.2%, and the split does not match |
| Aldh1a1 signals turn from acceleration to deceleration with depth (`ed1h-aldh1a1-depth`) | Reproduced | rho -0.61; the signal is lost with depth, and a reversal is not shown (4 recordings below 3 mm) |
| In Aldh1a1, larger reward responses go with deceleration signals (`ed1i-aldh1a1-reward-locomotion`) | Reproduced | rho -0.52; the mean integral of large responders is still positive |
| Calb1 and Anxa1 differ where their axons overlap, locomotion (`fig3a-overlap-locomotion`) | Reproduced | -0.027 against +0.024; recording counts differ from the legend's |
| Calb1 and Anxa1 differ where their axons overlap, stimuli (`fig4l-overlap-stimuli`) | Reproduced | rewards +14.3 against +0.9 |
| 12,065 nuclei, 3,435 UMIs and 1,683 genes each (`snrna-nuclei-qc`) | Reproduced | 12,065, 3,436 and 1,684 |
| Anxa1 is limited to a subset of Aldh1a1 neurons (`snrna-anxa1-within-aldh1a1`) | Reproduced | odds ratio 8.2; 77% and 11% |
| 15 clusters, one enriched for Anxa1 (`snrna-clusters`) | Blocked: not runnable | needs Seurat 4.0.2 and SCTransform V2 in R |
| Eight clusters across four published datasets (`scrna-meta-integration`) | Blocked: not runnable | needs Seurat 3.2.0, SCTransform and LIGER in R |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

The locomotion selection follows the rule the claims file sets, that of the paper's code. A reader answered a
question on it (`questions/azcorra-2023.yaml`) and left the rule as it was. The Methods' rule is run as a variant: it
gives 50, 28, 81, 93 and 85 recordings, and of the claims that use the selection it would change the outcome of
`recording-counts-locomotion` (not reproduced) and `fig5ab-transient-scaling` (partially reproduced). The published
artifact code does not reproduce the flags stored in the files, because its noise bound differs from the
Methods and its edge conditions are inverted against the code's own comment.

The means printed for the peak after decelerations (Extended Data Figure 6f) and for the deceleration before
transients (6g) fit this attempt's values when they are exchanged. The notebook computes both measures. The outcome stays
partial, since the claim is judged by the means printed for its own panel.

The two blocked claims are blocked by the environment, which has no R. The paper gives their methods. The counts for
`snrna-clusters` are public on GEO. Of the four datasets that `scrna-meta-integration` combines, two are on GEO
(GSE116138 and GSE115070). The paper gives dropviz.org and the Bioconductor package scRNAseq as the sources of the other
two, whose files were not opened here. Tests across mice, where the paper's tests take recordings as independent, are
in the notebook before its summary; several Calb1 effects do not reach p = 0.05 there.

Checks made on the data: the stored acceleration, movement bouts, acceleration onsets, running time,
405 nm cross-correlation and signal-to-noise ratio against values recomputed from the traces; the events against licking and
acceleration; and the processed traces against the raw fluorescence, which found 18 files whose raw and
processed series are on different clocks. The problems found and the differences from the paper's method
are in the attempt record,
[`attempts/azcorra-2023-02.yaml`](../../attempts/azcorra-2023-02.yaml).

- `reproduce_azcorra_2023.ipynb`: the analysis. It takes about five minutes, most of it streaming files.
- `earlier_findings.ipynb`: the findings of the attempt before this one, `azcorra-2023-01`, checked on this version
  after this attempt was finished. It tests no claim. It takes about two minutes.
- `earlier_checks.py`: the reader for that notebook.
- `photometry.py`: loading the files and Python ports of the paper's MATLAB procedures. Other notebooks
  on this dandiset can import it.
- `snrna.py`: loading the count matrices from GEO.
