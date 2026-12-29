The attempt on Feyerabend, Pommer et al. (2026) is finished and ready for the verifier. Of 39 claims, 17 are reproduced, 15 partially reproduced, 3 not reproduced and 4 blocked. The registry check gives 0 errors, the final clean run passed, and the handover is built. Nothing was committed or pushed, and I came across no earlier attempt's results.

## 1. Outcomes

(A) marks an outcome that rests on a stated assumption. Pairs are LPFC / V1 unless noted.

| Claim | Outcome | Main numbers |
|---|---|---|
| etype-labels | Partial (A) | All 464 paper cells matched by feature values; a new classification misses the FSI counts |
| cohort-qc | Reproduced | 483 cells; 269 / 211, plus 3 with no area |
| cohort-subjects | Reproduced | 33 male, 18 female; median age 5.08 years |
| fig2b-aspiny-two-clusters | Reproduced (A) | 75% of spiny cells near mouse EXC (57.5 to 75% over seeds); aspiny cells split 50/50 |
| fig3b-marmoset-umap-better | **Not reproduced** (A) | UMAP 84.3%, raw 88.6%: the order is reversed |
| fig3b-mouse-features-better | Reproduced (A) | UMAP 89.4%, raw 96.0% |
| sfig4c-human-accuracy | Partial (A) | UMAP 75.0%, raw 80.9%; the difference is significant |
| fig3d-ppv | Partial (A), seed-sensitive | FSI 99.4%, EXC 93.8%, NFSI 67.4%; EXC share of predicted NFSI 24.5% (limit 24.1%) |
| fig3e-dendritic-type-by-prediction | Partial | 10 of 22 predicted NFSI are spiny (paper: 15 of 74) |
| layer-selection-450 | Reproduced | 465, counting the 353 cells with no usable layer |
| table1-feature-counts | **Not reproduced** | EXC 8, FSI 6, NFSI 5 (paper: 8, 8, 5) |
| table1-exc-rin-rheobase | Partial | V1 rheobase 30 pA (paper: 25) |
| table1-fsi-rin-rheobase | Partial | Rin corrected p = 0.060; rheobase difference holds |
| table1-nfsi-rin | Reproduced | 490 / 612 MOhm |
| fig4c-exc-ap-width | Reproduced | 0.92 / 0.80 ms |
| fig4f-fsi-ap-width | Reproduced | 0.34 / 0.26 ms |
| fig4f-nfsi-ap-width-no-difference | Reproduced | p = 0.095 |
| fig4b-exc-length-rin | Reproduced | tau -0.653, n = 20 |
| fig4e-exc-surface-correlations | Partial | Both taus fit; one p is 0.0011 (needs < 0.001) |
| fig4d-ap-width-mixed-model | Reproduced (A) | All coefficients and R2 within tolerance |
| fig4h-fsi-rin-ap-width | Reproduced | tau 0.436 |
| fig4g-nfsi-rin-ap-width-no-correlation | Reproduced | p = 0.58 |
| table1-sag-ratio-v1-higher | Reproduced | All three types |
| fig5a-burst-index | **Not reproduced** | EXC holds; FSI p = 0.17 |
| fig5a-burst-order | Partial | Order holds; V1 NFSI median just outside tolerance |
| fig5b-adaptation | Reproduced (A) | EXC 0.775 / 0.68; FSI 0.46 / 0.585 |
| fig5d-burst-adaptation-correlation | Partial | EXC pattern holds; LPFC FSI is significant |
| fig5c-lpfc-fsi-rheobase-bursts | Partial | 6 of 22 / 0 of 16 (paper: 3 LPFC cells, none in V1) |
| fsi-burst-latency-ahp | Partial | rho 0.337 and 0.314, weaker than the paper |
| fig5f-rheobase-model-fit | Reproduced | R2 0.729 (EXC), 0.739 (FSI) |
| fig5f-residual-burst-correlation | Partial | FSI p = 0.011 (needs < 0.008) |
| table1-other-area-differences | Partial | 6 of 7 comparisons hold |
| fig6b-exc-dendrite-length | Partial | Right direction; corrected p = 0.052 |
| fig6b-exc-dendrite-endings | Partial | Right direction; corrected p = 0.052 |
| fig6b-exc-soma-depth | Blocked | `data_missing` |
| fig6c-soma-depth-basal-length | Blocked | `data_missing` |
| fig6f-fsi-axon | Blocked | `data_missing` |
| fig6e-fsi-dendrite-no-difference | Blocked | `data_missing` |
| sfig2-amplifier-ap-height | Reproduced (A) | HEKA 74.7 mV, npi 59.5 mV |

## 2. Dataset, assumptions and questions

**Dataset problems** (none critical)
- **Major:**
  - All 278 Göttingen files lack dendritic type and layer.
  - 21 of the paper's 45 reconstructions are missing.
  - The files have no cell type and no identifier that links to the paper.
  - Soma depth is missing.
- **Minor:**
  - Three files have no area.
  - Some reconstruction type codes are unexplained.
  - Bridge balance and holding current use different units between institutions.
  - Stimulus traces from one institute include the holding current.
  - Five sweeps in one file have current values about 1000 times too large.
  - There are small errors in the metadata.

**Assumptions**
- The random forest uses library defaults with 100 trees.
- Marmoset test cells are defined by dendritic type and the paper's label.
- Adaptation is 1 minus the last-to-first-bin ratio.
- The mixed model's 9 amplifier levels are device crossed with experimenter.
- The nearest-neighbour rule (fig2b) and the effect size (sfig2) are the criteria's own assumptions.

**Questions for the paper's authors**
1. Which burst index do Figure 5 and Table 1 show? The Source Data hold an average over sweeps, not the index the Methods define. With the average, the FSI difference is significant and that claim would be partial.
2. Is adaptation 1 minus the ratio?
3. By what rule were 16 classifier labels changed for Figures 4 and 5?
4. Can the classification code and settings be shared?
5. What are the 9 amplifier levels?
6. What counts as a burst at rheobase?
7. Can the manual test-pulse flags be shared?

**Question for a reader:** one, on `fig5b-adaptation`. None of the three listed readings can give the paper's values.

## 3. Where the protocol was unclear

1. **Linking cells.** The link criterion allows only an identifier or a new classification, while the protocol also allows matching on published values. I judged the claim by the criterion, used the matched labels for the other claims, and showed the new labels as a variant.
2. **"Partial" is defined twice.** Some criteria define it more narrowly than the protocol. I followed the criterion where it had a rule (this makes `fig5a-burst-index` not reproduced) and the protocol elsewhere.
3. **Source Data that contradict the Methods.** The protocol doesn't rank the paper's Source Data. I followed the Methods and showed the other version.
4. **No fitting reading.** The protocol doesn't say what to do when none of a criterion's readings can give the expected values. I adopted a fourth as an assumption and asked a reader.
5. **`data_missing` for supplement-only data.** Soma depth is public in the supplement but not in the dataset. I blocked those claims and showed the supplement's values without judging on them.
6. **Labels that make a test circular.** For `fig3e-dendritic-type-by-prediction`, filling the missing types from the paper mostly rebuilds the paper's own table. I judged on the dataset's types alone.
7. **Five seeds for a slow analysis.** I ran 500 repetitions for the main seed and 50 for each of the other four.
8. **One simulation behind several claims.** Seeds are defined per claim, so I used one claim's seed for all four classifier claims.

## 4. Runtime and failures

- The notebook takes 27 minutes: about 6 to stream the files and 18 for the classification. Two clean runs gave the same numbers.
- The publisher's site returned 503 errors, so the Source Data come from PubMed Central's copy.
- An early sampling-rate mistake of mine was found and fixed before any result was recorded.
- No claim was blocked for time.

The record is `attempts/feyerabend-2026-02.yaml`, the entry is `entries/feyerabend-2026`, and the reader question is in `questions/feyerabend-2026.yaml`.
