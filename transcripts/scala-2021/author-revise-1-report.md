I've worked through every point in the round-1 report, re-ran the entry three times (the last run passes: 000008 in 22 min, 000035 in 5 min) and recorded round 1 under `verifications`. The entry check reports 0 errors.

**Outcomes**
- **ed2-smartseq-similarity: blocked → reproduced.** The verifier asked whether the Zenodo archive holds the seven reference data sets. It does, so I ran the claim with the paper's own mapping code. Patch-seq cells match the single-nucleus Smart-seq2 reference best (median correlation 0.703, the others 0.497 to 0.623). The single-cell Smart-seq2 and 10x v2 assignments agree for 78.6% of the 1,232 cells.
- Every other outcome is unchanged and matches the verifier's.
- **Block reasons kept.** For fig4e, chandelier, l5-pvalb-martinotti and morph-reconstructions the verifier would block as `data_missing`. These claims are `data: elsewhere`, and the protocol (and the entry check) forbids `data_missing` for them. So I kept `methods_underspecified` (the paper gives no measure) and `not_runnable` (the Brain Image Library still refuses connections), and recorded why under `response`.

**Added or corrected**
- **fig4c:** a new cell prints reference cell counts per cluster for each group. Sst Pvalb Calb2 has 0 cells everywhere. Marker genes show no other cluster holding it under another name. Of the seven references, only the Broad 10x v3 nuclei have the type (16 cells). On that reference the analysis has the paper's 50 t-types and 200 pairs, and r is 0.496, still below the tolerance. I strengthened finding 11 to say this.
- **fig5d:** the exact p over all 10,400,600 subsets is 0.04969, just under 0.05. The criterion decides on the random estimate at this size, so the claim stays blocked and seed-sensitive. The exact p is in the notes.
- **fig2-family-features:** fixed the bug where the 13 Sncg cells were pooled with the excitatory cells. The result is the same.
- **Stimulus files starting at −100 pA:** a new cell reads one of them. It holds a real −100 pA step: the 0 pA sweep moves the membrane by −2.4 mV and the −100 pA sweep by −48.0 mV, so there is no offset. Finding 5 now says this.
- **fig5b and ed8:** the paper's k-means call and Leiden loops are now printed beside the notebook's. The code seeds the same way, but the cells are in a different order. Re-running ed8 with the cells in the code's order gives rho 0.242 and p 0.081, so it is still not reproduced.
- **glmnet stand-in:** compared with an independent solver of the same objective. The largest difference is 5.6e-07 on synthetic data and 3.0e-06 on the real data, with the same genes selected.
- **morph-reconstructions:** the paper's morphometric table has 646 cells, 369 inhibitory and 269 excitatory with a t-type, across 73 t-types. These are the claim's four numbers, but they are shown for information only, because the criterion counts the reconstruction files at the Brain Image Library.
- The notebook header, conclusions, summary, README and the record's notes, deviations and inputs are updated to the new numbers.

**Not done**
- glmnet could not be compared directly because it cannot be installed here.
- The fig5b leakage the verifier noted (gene selection uses all cells before cross-validation) is how the paper's code does it, so I left it.
- No reader questions: the verifier reported no place where the claims file misreads the paper.
- No critical-finding review is recorded: that only happens in round 2.

Nothing was committed.
