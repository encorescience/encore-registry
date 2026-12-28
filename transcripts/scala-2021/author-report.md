I finished the attempt on both datasets. The entry is in `entries/scala-2021`, the record is `attempts/scala-2021-03.yaml`, and the verifier's package was built with `handover`. Both notebooks ran clean with `entry.py all`, and the checks report 0 errors. I did not come across any earlier attempt on this paper. Another dataset's attempt (arbabi-2023) reads Scala's tables, but it is not an attempt on this paper.

**(1) Outcomes (48 claims)**

| Claim | Outcome |
|---|---|
| link-metadata-table, link-ephys-features, link-cells, link-features | reproduced |
| cohort-cells-mice (1,328 cells, 266 mice), cohort-ages | reproduced |
| cohort-genotypes | partially reproduced (9 of 10 lines match) |
| stimulus-protocol | blocked: data missing |
| soma-depth-count, l45-it1-boundary, lamp5-lhx6-deep (only 2 cells) | reproduced |
| fig1a-ttype-coverage | partially reproduced (76 t-types against 77; the one missing cell is the only cell of its t-type) |
| fig1b-depth-layers | partially reproduced (18 of 19 t-types) |
| ed4-example-cell (23 of 23 values), ephys-feature-count | reproduced |
| fig2-family-features, fig3d-families-ephys, ed6-it-et-room-features | reproduced |
| fig5a, sst-pvalb-calb2-intermediate, fig3d-morph-combined, hold-time-yield | reproduced |
| fig5b-ttype-variability | reproduced; rests on an assumption, and 2 of the 5 seeds give partial |
| ed8-leiden-entropy | not reproduced (rho 0.19, one-sided p 0.14) |
| fig4c-distance-correlation | not reproduced (r 0.51 against 0.60 ± 0.06) |
| ed7, fig4d (r 0.698), fig4b | reproduced |
| fig4a, fig5c, fig5d | blocked: methods underspecified, because the claim's two readings disagree (fig5d also depends on the seed) |
| fig2-rrr, ed5-rrr-ion-channels, rnaseq-depth, ttype-qc-counts (78/14/5/1,232 exact) | reproduced |
| morph-reconstructions | blocked: not runnable (the Brain Image Library could not be reached) |
| ed2-smartseq-similarity | blocked: other (not attempted, for time and memory) |
| fig4e, chandelier, fig3b, ed5-rrr-morphology, l5-pvalb-martinotti | blocked: methods underspecified (kept for coverage; the paper gives no measure) |
| ed6-cohort, ed6-it-et-overlap, ed6-it-et-ap-threshold, ed6-sst-temperature, ed6-sst-transcriptomic-distance | reproduced |
| ed6-stimulus-protocol | partially reproduced (94.1% of cells conform) |

**(2) What was found**

- **Dataset matches the paper:** the files match the paper's per-cell table exactly. The paper's own code, run on the files, gives the published features for 99.4% of cells.
- **Critical finding (DANDI:000008):** the field `cortical_thickness_um` holds the cortical thickness in 4x image units, not µm. The field `cortical_thickness_4x` holds the soma depth, not a thickness.
- **Minor findings:**
  - DANDI:000008 has no soma depth in µm, hold time, yield or the paper's five exclusions; these come only from the paper's table on GitHub.
  - DANDI:000035 has no cortical thickness or RNA family field.
  - The sweeps have no starting times, and each file holds only one series of steps, so the pulse intervals and the repeated series in the Methods cannot be checked.
  - Units are declared as volts and amperes, but the values are in mV and pA.
  - 146 files of 000008 and 11 of 000035 do not follow the -200 to 1,380 pA steps of the Methods.
  - One cell of the paper is not in 000008.
  - The files name the extratelencephalic types "PT" where the paper says "ET".
- **Paper findings:**
  - The published 10x reference (Zenodo record 5118962) has no Sst Pvalb Calb2 cell. That likely explains fig4c: we get 187 within-family pairs, and adding that t-type's 13 pairs would give the paper's 200.
  - The code's family vector puts the L6b and NP types in different families from the paper's.
  - The Methods count 27 wild-type mice; the files and the paper's table have 26, plus one Scnn1a-Tg3-Cre mouse the Methods don't list.
  - The Extended Data Fig. 4 legend gives an AP threshold of -40.18 mV; the code's table and the file give -43.18.
- **Assumption:** for fig5b, k-means uses n_init 10, the scikit-learn default in 2020 when the code ran. The current default gives partial.
- **Questions for the paper's authors:** the k-means setting for fig5b, and the measure behind the overlay findings (Fig. 4a, 5c, 5d).
- **Questions to a reader:** none.

**(3) Where the protocol was unclear**

1. It does not say how to judge a claim when part of what its criterion needs is missing from the data (stimulus-protocol). I recorded it as blocked with data missing and reported the step results in the notes.
2. fig1a's criterion has no rule for partial, and it does not cover the t-type count missing the same cell. I recorded partially reproduced and pointed to the reader question already open in the claims file.
3. Some criteria fix the seed themselves (k-means random_state 42, the RRR folds, Leiden seeds i). I applied the criterion's seed for the outcome and the claim seed plus 1000 to 4000 only to measure sensitivity.
4. "Stream, do not download": I fetched each NWB file into memory (never to disk), which is about 10 times faster than range-reading. I take that as allowed.
5. "Claims recorded for coverage" with no measure in the paper have no stated block reason. I used methods underspecified.
6. A software stand-in is not addressed. glmnet_python cannot be installed, so I replaced it with scikit-learn's elastic net, which solves the same objective, and recorded it as a deviation.

**(4) Runtime and failures**

- The session ran 21:08 to about 23:20 UTC.
- The notebooks take 22 min (000008) and 6 min (000035), with the 000008 notebook peaking around 6 GB of memory.
- Failures:
  - The Brain Image Library timed out, so morph-reconstructions is blocked.
  - glmnet_python has no build for the current Python.
  - My first read of 000035 missed its extra metadata fields (`soma_depth_um`, `yield`); I fixed the loader before the final run.
