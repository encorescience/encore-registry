The attempt is finished: 23 of 30 claims reproduced, 6 partially reproduced, 1 blocked. The record is `attempts/yang-2026-flexible-02.yaml`, the entry is in `entries/yang-2026-flexible/`, `python tools/entry.py check` reports 0 errors, the last `all` run passed (50 min), and the handover is built. I did not come across any earlier attempt's results.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| join-link | partially reproduced (long-pulse membership agrees for 98.1%; the criterion asks 99%) |
| cohort-label-join | reproduced |
| table1-phenotype-spaces | reproduced (long-pulse 4,424 cells and k80 10 against 4,344 and 11; both within tolerance) |
| pc1-long-pulse-loadings | reproduced |
| fig1b-distance-correlation | reproduced |
| fig1-fixed-five-pcs-ordering | reproduced |
| fig1c-knn-jaccard | reproduced |
| knn-scale-sweep | reproduced |
| split-half-reliability | partially reproduced (2 of 3 same-pool values and the random-split count are out of tolerance) |
| fig2c-eta2-ttype-over-cre | reproduced |
| table2-alignment-ttype | partially reproduced (A_t 0.035, 0.028, 0.014 against 0.021, 0.025, 0.021; all above the null) |
| ttype-beyond-cre | partially reproduced (residual A_t above the null, but no value within tolerance) |
| fig2d-knn-type-enrichment | reproduced |
| fig2ab-ttype-structure-within-cre | reproduced |
| fig3a-type-map-concordance | reproduced |
| shared-map-model-call | reproduced |
| subclass-map-concordance | reproduced |
| equal-n-centroid-robustness | reproduced |
| within-regime-type-map-reliability | reproduced |
| fig3b-pair-tags | reproduced |
| pair-tag-threshold-sensitivity | reproduced |
| type-level-exceeds-cell-level | reproduced |
| fig4ab-rna-tracks-shared-map | partially reproduced (rank-range rho 0.095 against 0.083) |
| fig4-alternative-panels | partially reproduced (both rank-range values out of tolerance) |
| fig4c-joint-excitability-modules | reproduced |
| fig4c-kv3-strongest | reproduced |
| fig4c-no-module-tracks-rank-range | reproduced |
| pvalb-marker-control | reproduced |
| mobility-distribution | reproduced |
| wgcna-mobility-within-type | blocked, `not_runnable` (needs the R package WGCNA; no R in the locked environment) |

No outcome changes across the five seeds.

## 2. Dataset, assumptions, questions

**Version.** I pinned 0.210913.1639. It is the version the paper cites and the only published one.

**What was found about the dataset.**
- **One recording deposited twice (rated critical).** `sub-673135474_ses-680563483` (Vip-IRES-Cre) and `sub-673135516_ses-680897463` (Ndnf/Slc32a1) have the same session start time, and all 24 of their acquisition series are byte-identical. It is shown in the cell tagged `finding-duplicate-recording`.
- **Long-square sweeps stopped mid-stimulus (rated major).** 1,956 of 4,424 cells have at least one; nothing in the files marks them, and IPFX's long-square analysis fails on any cell that has one.
- **Four unreadable files (rated minor).** The files of subject 636828314 give sweep 1 two response series, so IPFX cannot read them.
- **Checks that passed.** Every processed file agrees with the paper's join on session, subject and genotype. IPFX's spike times match the spike times stored in the files within 2 ms, and do not after a time shift or on another sweep.

**My own error.** My helper raised an error on 3 files that lack one type of sweep. The paper processed them; I did not, so 4,427 of 4,430 joined files were used. This moves each count by at most 3 cells, and it is recorded as a deviation.

**Assumptions** (marked `assumed: true` on the outcomes that rest on them):
- I read the Methods' "usable stimulus window" as leaving out sweeps whose stimulus has no offset. Under the code's literal filter, IPFX would fail on 1,956 long-pulse cells.
- `extract_ok` = 1 when any of the three stimulus types extracts.

**Questions for the paper's author** (filed as a `methods_unavailable` finding): which sweeps were excluded, what `extract_ok` requires, and which IPFX version was used. Long-pulse k80 is 10 here even on the paper's own 4,341 long-pulse cells.

**Questions to a reader:** none.

## 3. Where the protocol was unclear or did not fit

1. **Notebook time limit.** The dataset is 142 GB, and the feature extraction alone takes about 47 minutes. Results cannot pass between notebooks without local files, so the work could not be split. I wrote a faster file reader that gives identical features (checked against IPFX's own reader on 24 files) and kept a single 50-minute notebook.
2. **Any README change forces a full re-run.** `entry_hash` includes `README.md`, so adding it made the saved run stale. I re-ran the whole entry (50 min); the outputs were identical.
3. **A reproduced condition that leaves out some expected values** (fig4-alternative-panels). The criterion's reproduced condition names only the mean-S correlations, while the rank-range values are also expected values. I applied the partial clause.
4. **A criterion with no partial clause** (fig4ab-rna-tracks-shared-map). The effect holds but one value is just outside its tolerance; I chose partially reproduced.
5. **How to check for recordings deposited twice.** The protocol gives no method for a dataset of 4,435 single-cell files. I compared blobs, sessions and identical feature vectors, then confirmed the one match on the raw data.
6. **Severity of the stopped sweeps.** Stopping a sweep early is normal acquisition behaviour, but it is undocumented and breaks the standard tool. I rated it major.

## 4. Runtime and failures

- **Runtime.** The notebook takes about 50 minutes; worker processes peak at about 3 GB of memory. I ran the full entry three times: the first run, a re-run to add output cells, and the re-run after the README change.
- **Failures.** Apart from the 3-file helper error above, one action was denied: removing an empty `.claude/.cc-writes` folder that the session's tooling created inside the entry. It holds no files and does not affect the entry's hash, but you may want to delete it before committing.
- Nothing was committed or pushed.
