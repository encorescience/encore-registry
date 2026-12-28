I wrote `claims/lenz-2023.yaml` with 26 claims. The quote checker reports 0 problems, and nothing was committed.

**Text read**
- **Main text:** the open access full text (PMC10130538, from Europe PMC), including the Methods and all figure legends.
- **Supplement:** for Tables S1 to S5 I read only the listing of sheets, columns and row counts, not the spreadsheets. That listing's row counts already equal the Figure 4C gene counts plus a header row.
- **Dryad:** I read only the title, abstract and methods description, not the files.
- **Code:** the paper links no analysis code. It cites one ImageJ plugin, Dendritic Spine Counter v1.4.1 (commit `8960c57`). I read its README, file list and density-output lines. It counts spines and settles none of the open choices.

**Counts**

| Field | Claims |
|---|---|
| Quote | 26 (none inferred) |
| Statistics | 19 (20 p-values) |
| Criterion | 26 |
| Expected values | 2 |

Four claims, the g:Profiler enrichments, are marked `with_inputs`.

**Details the paper leaves open, with the readings named**
- **Dunn's test:** either all three pairs of groups, or each lesion against control only. Absence claims use all pairs.
- **Figure 2 measure:** either the number of degenerating boutons per image, or their share of synapses. Absence claims use the number.
- **Figure 3C densities:** raw or normalized to day 0, for both the paired and endpoint tests.
- **Figure 3C "slight increase" in str. oriens:** either a significant increase, or only a higher mean.
- **Figure 4C genes filtered out of one comparison:** either not regulated there, or outside the comparison. The base mean filter can also come before or after DESeq2.
- **Enrichment:**
  - Terms can be those the figure shows or all significant ones.
  - The background can be the g:Profiler default or the tested genes.
  - The paper does not define "synapse-related" or "oxidative" terms, so I match them by name.
- **Figure 6 amplitude/frequency plots:** no bin width is given, so the test needs the bins in the source data. For the EC claim, Sidak's variance can be pooled or per bin.
- **Figure 7 fluorescence:** normalized to control or raw. "All layers" is read as oriens, radiatum and lacunosum-moleculare.

**Missing from what I was given**
- **Supplementary Figure S1:** I did not stop for this, because only one secondary claim, `figs1-synapse-terms-both`, depends on it. That claim rests on the Results sentence citing the figure, and its criterion says the legend was unavailable.
- **PDF and figure images:** I could not read which significance stars belong to which comparison. Apart from the one printed value (p = 0.02, Figure 3C), the recorded p-values are bounds from the Methods threshold or the legend's star key.
