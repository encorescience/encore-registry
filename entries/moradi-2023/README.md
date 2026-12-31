# Moradi et al. (2023) from OpenNeuro ds004598

Tests the findings of [Moradi et al. (2023)](https://doi.org/10.1016/j.isci.2023.107454) on
[OpenNeuro ds004598](https://openneuro.org/datasets/ds004598/versions/1.0.0), snapshot 1.0.0, which holds hippocampal
recordings of 5 TgF344-AD (TG) and 4 wild-type (WT) rats on a linear track. The spike trains are not in the dataset, so the
recordings are sorted again here with the paper's sorter.

| Claim | Outcome |
|---|---|
| Gamma power separates the genotypes; delta and theta overlap (`fig1-gamma-separates-groups`) | Reproduced |
| Lower normalized power across the spectrum in TG (`fig2-broadband-trend`) | Reproduced |
| Delta power does not differ (`fig2-delta-no-difference`) | Not reproduced |
| Theta power does not differ (`fig2-theta-no-difference`) | Reproduced |
| Slow gamma power is lower in TG (`fig2-slow-gamma-reduced`) | Partially reproduced |
| Fast gamma power is lower in TG (`fig2-fast-gamma-reduced`) | Partially reproduced |
| Theta to fast gamma coupling is lower in TG (`fig3c-fast-gamma-mi-reduced`) | Partially reproduced |
| Theta to slow gamma coupling is lower in TG (`fig3c-slow-gamma-mi-reduced`) | Partially reproduced |
| Gamma is largest from the peak to the falling phase of theta in WT (`fig3b-gamma-phase`) | Partially reproduced |
| Over channels, the index is higher in WT (`figs2-channel-mi-higher-in-wt`) | Reproduced |
| All four bands classify best, and accuracy drops without gamma (`fig4-all-bands-best-gamma-removal-drops`) | Reproduced |
| Theta and delta alone classify close to chance (`disc-theta-delta-near-chance`) | Reproduced |
| The classifiers are similar on average, and RF is highest (`disc-lfs-rf-highest`) | Reproduced |
| Gamma bands have the highest importance (`fig4d-gamma-importance`) | Reproduced |
| RF on band power: 94.44% of sessions (`table1-lfs-rf-accuracy`) | Partially reproduced |
| One session per rat still classifies every rat (`figs5-one-session-per-rat`) | Reproduced |
| 36 TG and 19 WT units, 29 and 18 after the limits (`methods-unit-counts`) | Not reproduced |
| Van Rossum distances: small in WT, inconsistent in TG (`fig5-vrd-tg-inconsistent`) | Reproduced |
| ISI and event synchronization distances are similar (`fig5-isi-es-similar`) | Partially reproduced |
| Variance explained by three components (`methods-pca-variance`) | Partially reproduced |
| WT units cluster apart from TG units for the van Rossum distance only (`fig6-vrd-wt-cluster`) | Reproduced |
| Van Rossum distance classifies best, ISI distance worst (`fig7a-vrd-best-isi-worst`) | Partially reproduced |
| WT accuracy: van Rossum 100%, ISI very poor, event synchronization between (`fig7c-wt-accuracy`) | Not reproduced |
| TG maximum accuracy is lower than WT and comparable across distances (`fig7b-tg-accuracy`) | Reproduced |
| ISI distance: accurate for TG, poor for WT (`disc-isi-genotype-dissociation`) | Reproduced |
| Van Rossum above 80% in total, the others near chance (`disc-vrd-over-80-others-chance`) | Reproduced |
| RF on van Rossum distance: 91.70% (80.23% in the text) (`table1-hfs-rf-accuracy`) | Partially reproduced |
| Stacking the two models classifies every session (`table1-stacked-perfect`) | Partially reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Most low-frequency findings hold, with some means outside the paper's SEM. Two do not hold as stated: delta power differs between the
genotypes here (p = 0.044, where the paper has 0.069), and slow gamma is not largest in the phase of theta that the paper gives. The claims from `methods-unit-counts` down rest on a
new spike sorting whose settings the paper does not give, and are weak evidence, those marked reproduced included. It keeps 24 units,
where the paper has 47, and nine of those 12 outcomes change with the seed of the sorter. Two of the 24 units are probably noise, and carry
much of the van Rossum results. The peak detector that the Methods name leaves 2 TG units, too few to test the claims, under two of five
seeds, the claim's own among them, so the one the sorter chooses is used. Six sorts with the Methods' detector stopped with an error in the sorter; this is worked
around here (`_repair` in `tgf344.py`), and it is not what makes the units too few under those two seeds. The claims on accuracy also use a PCA fitted to each genotype apart, which gives high accuracy
even when genotypes are dealt at random. All of this is shown in the notebook. The reasons and the differences from the paper's method are in
[`attempts/moradi-2023-01.yaml`](../../attempts/moradi-2023-01.yaml).

Checks made on the data: signals, sampling rate, units and converter limits of all 20 recordings; the link between the
dataset's subjects and the paper's rats, through the durations in Table S1 (18 of 18 agree); genotypes; recordings deposited
twice (none); the SD of every channel; `channels.tsv` against the EDF headers; the recording dates; noise that
starts within a recording (TG2_D2, one channel from about 360 s and one from about 1020 s). Each session also has a video, which is not read.

- `reproduce_moradi_2023.ipynb`: the analysis. Most of its time goes to streaming the recordings and sorting spikes, with four
  recordings at a time.
- `tgf344.py`: reading the recordings, band power, theta-gamma coupling, spike sorting, spike-train distances and classifiers.
  Other notebooks on this dataset can import it.

The entry runs on Python 3.10, because the sorter (Tridesclous 1.6.8 through SpikeInterface 0.97.1) needs NumPy below 1.25.
