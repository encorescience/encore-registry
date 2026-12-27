I wrote `claims/baden-2016.yaml` with 44 claims, and the quote checker reports 0 problems. The Supplementary Information was missing and I went ahead without it; please confirm that call.

## Text read
- **Paper:** the version of record (PMC4724341), with main text, Methods and the legends of Figs 1–5 and Extended Data Figs E1–E10. There was no PDF, so I saw no figures.
- **Supplement:** SI Data 1 and 2, SI Tables 1 and 2, the SI Discussion and the SI Videos were not supplied. Europe PMC returned an empty file, and PMC and Nature did not serve it.
- **Why I continued:** every number used in the claims is printed in the text I had. The gap is recorded in the file's opening comment.
- **Code:** the three Matlab plotting scripts the authors link. They settle the tuning and staining cut-offs, the stimulus event times and the group numbering. No code for clustering, receptive fields, coverage factor or statistics was among them.
- **Dataset:** I read only its title and description on Dryad.

## Counts

| | Claims |
|---|---|
| Total | 44 |
| With a quote | 43 (the other is marked `inferred`) |
| With statistics | 2 |
| With expected values | 18 |
| With a criterion | 41 (the other 3 rest on expected values alone) |

## Details the paper leaves open
Readings are named in each criterion unless noted.
- **Clustering:**
  - optimum taken as the BIC minimum or by the Bayes factor rule
  - all cells or only those passing the quality criterion
  - sparse PCA penalty and the range of cluster numbers searched (no readings to offer)
- **GAD67 cluster counts:** clusters before or after the alpha cells were re-clustered.
- **Coverage factor:**
  - how the 29%, 8% and 34.8% corrections are applied
  - the direction of the receptive field quality index, where the wording and formula disagree
  - how the Gaussian is fitted
- **Mini alpha receptive fields:** all cells or only those passing the quality criterion.
- **SMI-32 regression:** one model per pair or one joint model.
- **Orientation-selective cells:** with or without cells that are also direction-selective.
- **PV and Pcp2 counts:** all positive cells or grouped cells only; RGC groups, all groups or clusters.
- **Depth map:** peak or centre of mass, how the rank is taken, and which ChAT band is meant.
- **Preferred directions:** which cells enter. The map from retina to visual space is only in Fig. 4c, so I used standard eye optics.
- **No measure or threshold given:** uniformity across space, consistency across experiments, independent mosaics, and how closely predicted Ca²⁺ matches measured.

Two criteria use a 10% cut-off that is the registry's convention, not the paper's: `dsi-does-not-separate-ds` and `ds-groups-several-directions`. Both say so. Some other pass rules, such as comparing medians or requiring more than half, are my readings where the paper gives no test.

## Missing from the paper
- The sets of groups in Fig. E3e.
- The dendritic arbour sizes.
- The sparse PCA feature set that the Fig. E10 indices refer to by number.
- The calculation behind "as high as 40" types. That claim tests only its premises.
