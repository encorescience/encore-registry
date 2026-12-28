The attempt on dimitriadis-2018 is finished: of 27 claims, 18 are reproduced, 3 partially reproduced, 2 not reproduced and 4 blocked. The entry passes its checks and ran from a clean environment, and the handover is built. I did not commit anything or verify my own work.

## 1. Outcomes

| Claim | Outcome | Main numbers |
|---|---|---|
| fig7a-survey-18-recordings | reproduced | 18 recordings, 4 penetrations, 5 regions |
| fig7a-13-fold-density | reproduced | 255 electrodes, ratio 12.75 |
| fig7b-adjacent-electrodes | reproduced, assumed | 15 cortex, 17 cerebellum and 15 striatum units, all on 3 or more electrodes |
| fig7b-example-peaks | partial, assumed | 1 panel of 4; random places match one 46 to 48% of the time |
| noise-active-groups | reproduced | 10.15 and 12.01 uV |
| noise-reference-type | reproduced | 11.65 and 12.54 uV |
| noise-in-vivo-similar | reproduced | 11.65 and 10.40 uV |
| fig1-spikes-three-regions | reproduced | 3, 3 and 9 separate sources |
| table1-units-per-session | reproduced | all within 4%, Animals 2 and 3 exact |
| units-seven-regions | reproduced | Animal 2, over 1000 units; only 1 to 3 in the zona incerta |
| chronic-stability-10-days | reproduced | 0.75 and 0.98 |
| probe-reuse-same-quality | reproduced | later animals not consistently lower |
| spike-rate-per-session | reproduced | 3.26 to 8.37 million per hour |
| spike-spread-40-electrodes | not reproduced | none of 17 readings gives both halves |
| fig4-poke-clusters | reproduced, seed sensitive | two-sided reading fails in Animal 3 for one seed of five |
| fig4-poke-time-and-regions | partial | timing holds; Animal 1 has 1 or 2 of 7 regions |
| fig4-order-across-animals | not reproduced | three different orders |
| fig5-density-16-fold-loss | reproduced | factors 6.88 (all units) and 19.05 (single) |
| table2-density-losses | reproduced | 12 of 12 shares within 10% |
| fig6b-self-similar-regions | reproduced, assumed | higher share with the full probe in all animals, slight in Animal 3 |
| fig6c-six-of-72-clusters | reproduced, seed sensitive | 73 clusters, 6 localised (5 or 6 by seed) |
| suppfig4-cluster-spread | reproduced | medians match the figure |
| pca-variance-explained | partial | 23% and 49% by the Methods; 12.8% and 33.5% by the code |
| suppfig5-impedance, ultradense-noise-saline, noise-saline-cmos-vs-passive, probe-recovery-four-of-five | blocked, `data_missing` | no deposit found |

The chronic claims start from the authors' curated sorting and t-SNE embeddings. I did not sort those raw data or run the t-SNE again.

## 2. Data, assumptions and questions

**The paper should be listed on EBRAINS:1YN8-1J4.** That deposit is by the paper's authors, names this paper, and holds all six chronic sessions. It made 15 claims testable.

**Findings on hdr-1**
- It does not say which 16 electrodes are non-functional.
- Recordings last 17 to 32 minutes, not 30.
- The saline recording and the impedances are not in it.

**Findings on the EBRAINS data**
- Its document names a sorting for Animal 1 day 7 that has only 102 labelled units.
- Animal 1 has slightly more units than Table 1.
- Files above about 1 GB are served as lists of pieces.

**Findings on the paper**
- The CMOS scale factor is 1171.87 where a gain of 1000 calls for 1000, so the CMOS noise values look about 17% too high.
- "Sparse long" is a reduction by 4, not 8.

**Assumptions**
- Kilosort4 stands in for Kilosort with manual curation.
- The DBSCAN rule given for the video is applied to the firing rates.

**Questions for the authors**
- What was the gain?
- Which matrix went into the PCA?
- Which units and sorter settings are behind Figure 7B?
- What is the rule for an electrode that shows a spike?
- What are the clustering rule and cut-off for Figure 6?
- How was the order of regions judged?
- How were the 83 and 100 pokes chosen?

I asked no reader questions.

## 3. Protocol points

1. **Unnamed deposit:** the claims file says `data: dataset` but names no deposit for the chronic data. I used the EBRAINS one, listed it under datasets and inputs, and left the claims file unchanged.
2. **No version to pin:** Google Drive files and CRCNS data have none. I recorded file ids and dates for Drive, and MD5 sums for hdr-1.
3. **Archive page:** it describes opening zips in place, but hdr-1 is `.tar.gz`, which can only be read forward. I streamed it.
4. **Curated data:** the protocol does not say whether an authors' curated sorting may replace a new one. I used it and recorded a deviation.
5. **Five seeds:** this is costly for a spike sorter. I ran all five on one recording per region and one seed on the other two.
6. **Variant matches, main method does not:** no outcome is defined for this case (PCA). I chose partial because the ordering holds.
7. **Runtime field:** correcting `runtime_minutes` after a run invalidates that run. It says 35, but the run took 46; please correct it at the next revision.
8. **Re-locking:** `lock` keeps old hashes from an existing lock file, which broke the torch install. I deleted the file and locked again.

## 4. Runtime and failures

- **Final run:** it took 46 minutes. An earlier run failed after 19 minutes when a sorting worker died, probably from lack of memory, so I went from four workers to two.
- **Not covered:** five of the ten candidate Figure 7B recordings were sorted in the notebook, 180 s each.
- **Instruction slip:** early on I saved four 2-minute raw segments to the temporary folder, against the instruction not to download data to disk. I deleted them at once.
- **Slow or failed searches:** listing the EBRAINS files took about an hour, and the Zenodo search for the missing data failed.
