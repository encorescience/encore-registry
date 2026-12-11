I've finished steps 1 to 6: the entry is at `entries/arbabi-2023`, the record at `attempts/arbabi-2023-02.yaml`, and the handover is built. `python tools/entry.py all` passes (0 check errors, all three notebooks executed), and the executed numbers match the conclusions. Of 30 claims, 20 are reproduced, 2 partially reproduced and 8 blocked; none is not reproduced. I did not come across any earlier attempt's results.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| link-berg-dandi | partially reproduced (the cells are in DANDI:000023, not 000209) |
| link-gouwens-dandi | reproduced |
| fig1eh-mean-contamination-scores, fig2a-donor-differences-human, fig2b-histology-iba1-gfap, fig2c-break-in-time, figs2b-seal-resistance | reproduced |
| fig2d-gouwens-subclass, fig2e-gouwens-ttype, figs3-gouwens-layer, fig2f-gouwens-variance-partition | reproduced |
| figs5a-scala-depth, figs5c-scala-ttype, figs5d-gouwens-scala-matched-types, figs5e-scala-variance-partition, figs7-scala-mixed-models | reproduced |
| fig2f-human-variance-partition | partially reproduced |
| fig4c-human-example-cells, fig4ab-human-frem3-correlations, fig4a-human-variance-explained, fig4g-human-mixed-models | reproduced |
| fig4def-mouse-pvalb-sema3e | reproduced (`assumed`: the firing measure is the criterion's standard choice) |
| fig4g-gouwens-mixed-models, fig4g-gouwens-fi-slope-trend | blocked, `too_large` |
| fig1-umap-clustering-by-contamination, fig3a-patchseq-contamination-signature, fig3a-general-and-distinct-signatures, fig3c-human-enrichment, figs6c-mouse-enrichment-similar | blocked, `not_runnable` (Seurat, DESeq2 and hypeR are R packages) |
| fig1-microglial-markers-in-neurons | blocked, `other` (not attempted in the time; mouse counts not fetched) |

- **fig2f human:** with the Methods' filter (t-types of 20 or more cells), donor explains 18.0% and seal resistance 1.41%, outside tolerance. Without the filter (as the code does), on the cells that have QC values in the paper's table, the paper's numbers come out: 20.28, 9.25, 2.40, 2.16 and 1.66%.
- **fig4ab and fig4a:** these match only under reading F-a (the settings of the paper's own extraction notebook) with log10 input resistance. Under IPFX's defaults (F-b) they do not.

**2. What was found**

Dataset findings:
- **Major (000209):** none of the paper's 278 scored human cells, or the 318 in its Allen metadata sheet, is in DANDI:000209. All of them are in DANDI:000023 (version 0.210914.1900), which I read in its place and listed under `inputs`. The paper should be listed on DANDI:000023.
- **Minor (000020):** four files from one animal hold two amplifier channels for the same sweep, with nothing saying which is the cell. IPFX cannot read them, and the paper's feature table has no values for them either.
- **Checks that passed:** where my features were computed, they match the paper's per-cell IPFX tables: 93.5% of human cells and 98.3% of the 176 mouse cells extracted in full, and seal resistance in all 4,413 mouse cells that have it on both sides. Each subject holds one donor or animal, and the session start time equals IPFX's recording date.

Paper findings:
- **Code mismatch:** the text gives the human example cells scores of 1.00 and 0.06; the paper's own score table gives 0.81 and 0.072.
- **Code mismatch:** only the code's cell set reproduces Figure 2F (human), not the Methods' t-type filter.

Assumptions:
- Pinned versions: both dandisets have only one published version, and the paper cites none.
- The mini-atlas repository (Scala data) is pinned at commit 3bf98a5, the head of the master branch the code reads.

One question for the authors: how the 5.2% and 5.1% (variance in input resistance explained by contamination and by depth) were computed.

Questions to a reader: none.

**3. Protocol points**

1. The claims file says the supplement was missing, but `paper/` now holds it. I left the claims as written.
2. The protocol says outside data must be pinned, but the paper's code reads the Scala data from a branch (`master`), not a commit. I pinned that branch's current head.
3. A notebook cannot reuse expensive results from another notebook. The mouse mixed models need all 4,193 cells, so I blocked them as `too_large`, citing the preparatory timing.
4. The rules for an analysis that cannot run in Python are unclear. I used `not_runnable` for the R-only methods (Seurat, DESeq2, hypeR), which cannot go in the locked Python environment, and said Python ports would test a different method.
5. The rule to show that every data stream shares the trial clock assumes a trial table; patch-clamp files have none. I checked that each cell's input resistance is positive and reported this as consistent with the data, not as proven.
6. Per step 1.4, DANDI:000023 is an outside dataset that holds the paper's data. I listed it under `inputs`, not `datasets`, so findings cannot name it.

**4. Runtime and failures**

- The final run took 16 minutes: human notebook 7 min, mouse 8 min, Scala under 1 min.
- A full-feature extraction of all 4,435 mouse files took 76 minutes in a preparatory run, which is what blocks the two mouse mixed-model claims.
- Nothing else failed. The seal-only reader and the faster file reader both gave values identical to IPFX's own reader.
