I've finished steps 1 to 6 for chehade-2026: the entry is locked, `check` reports 0 errors, `all` passes (two clean runs of 24 min each with identical outputs), and the handover is built. Nothing is committed.

## 1. Outcomes (33 claims)

| Outcome | Claims |
|---|---|
| Reproduced (6) | fig2jk-rusboost-decodes-reaches, fig2m-reach-epoch-duration, fig6-seven-functional-clusters (seed sensitive), fig7b-more-pcs-for-85-percent, supp6a-weight-variability-no-difference |
| Reproduced, resting on an assumption (12) | supp2bc, fig3cg, fig3h, supp2dg, fig4d, fig4e, fig4l, both supp4 claims, supp5e, fig7a-accuracy-no-group-difference |
| Partially reproduced (3) | fig6fi (the same 4 clusters as the paper differ at 20 weeks, but the "stable across ages" part fails); fig4f (assumed; 2 of 4 ages); fig7a-reach-decoding-accurate (assumed; accuracy 0.51 to 0.61 against the paper's 0.75 to 0.83) |
| Not reproduced, all assumed (5) | fig2n, fig2o, fig3d, fig4g, fig4h |
| Blocked, data_missing (4) | both fig1 claims (no deposit has every reach with its outcome); both fig5 claims (no cross-session cell registration anywhere) |
| Blocked, not_runnable (4) | supp3 (needs R qgam), fig7c (needs R mgcv gamm with AR1), supp1i (TH regions must be placed by eye), supp1df (QuickNII/VisuAlign registration) |

fig6 is seed sensitive: the silhouette peaks at K = 7 under the claim's seed and seed + 1000, and at K = 5 under the other three.

## 2. The dataset, assumptions and questions

**What DANDI:002042 holds.** I pinned 0.261028.2212, the only published version. Its 103 files hold only raw videos and subject metadata, so no claim can be tested from it alone (finding, major). The analysis runs on the paper's own Zenodo deposit, which has the CNMF-E traces, cell labels and reach times. I linked each trace file to a DANDI file by subject and age: all 103 match in frame count, genotype and cell type. Traces and reach times share a clock: 34 to 38% of cells are modulated at the true reach times against about 7% with reaches shifted 30 s.

**Which Zenodo records were used.**
- Record 20213678 is the one the paper's Key Resource Table cites; I used its traces, cell lists, mouse table and the CSp cohort's reaches.
- In that record, 50 of the 96 reach files (49 of them IT-cohort sessions) are one identical 10-reach placeholder.
- The newest record, 24798336, replaces them, but its files hold only reaches more than about 1 s after the previous one; the Methods say 2 s. I took the IT cohort's reaches from it, as a deviation.
- Four DANDI session IDs name the wrong mouse or age (minor).

**Assumptions, each run under every reading.**
- Event threshold: I adopted the SD of the baseline-subtracted trace where the two readings disagree. This changes only supp2bc.
- Peri-event classification: I adopted "post minus pre". It reproduces the paper's Source Data proportions, and the paper measures modulation magnitude the same way. This changes fig4d to fig4h, fig4l and supp4.
- Logistic-regression non-reach segments: I adopted "any window outside reach segments". It changes both fig7a claims.

These three are filed as `methods_unavailable` findings with questions for the paper's authors. I asked a reader nothing.

**Zenodo records to list.** The paper should be listed on ZENODO:20213678 and ZENODO:24798336 (concept 18295485). I recorded them under `inputs` and `related`, not under `datasets`.

## 3. Where the protocol was unclear or did not fit

1. Nearly all the testable data are in a Zenodo deposit by the paper's authors, which the protocol says to put under `inputs` only. Its problems then have no dataset page to go to, so I filed them as `kind: other, about: paper`.
2. The paper cites two Zenodo versions: the Key Resource Table names one record, and the availability statement's concept DOI resolves to the newest. No single version is usable on its own. I used 20213678 for everything except the IT cohort's reaches, which come from 24798336.
3. The five-seed rule did not fit the time limit for RUSBoost and the logistic regression. Those ran under the claim's seed only (recorded as a deviation); the peri-event shuffles and clustering ran all five.
4. The registry has no route for R-only statistics (Kenward-Roger df, qgam, mgcv). I used Wald z tests for the mixed models and blocked the qgam and gamm claims as `not_runnable`.
5. Editing README.md changes the entry hash, so I had to re-run the whole 24-minute notebook. It would help if documentation files were left out of the hash.
6. The meaning of "lowest age" in fig4d's expected values is unclear. I recorded the lowest and highest control proportions.

## 4. Runtime and failures

About 3 h 15 min in all (20:57 to about 00:13 UTC). The notebook takes 24 min, mostly streaming 2.3 GB from Zenodo, which serves about 1 MB/s per connection; I used 16 parallel range requests. Peak memory was 2.6 GB.

- One subset test hit a 50-minute timeout because the RUSBoost and logistic fits were too slow. That is why the extra seeds were cut.
- imblearn's RUSBoost aborts on shuffled data, so I wrote my own implementation.
- Some statsmodels nested mixed models were singular; one model in the final run was refitted without the mouse:age term, and the notebook prints it.
- `scripts` and some dotfiles at the repository root are untracked; they were not made by this run.
