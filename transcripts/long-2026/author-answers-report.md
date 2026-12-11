There was one question, and the reader's answer changes one claim, `dataset-groups-link`. I updated the notebook, attempt record and README to match. The entry is locked, checks pass with 0 errors, the notebook runs in about 17 minutes, and the handover package is written to `executed/long-2026/handover`. Nothing is committed or pushed, and I did not verify my own work.

**Question (claim `dataset-groups-link`).** I asked whether the two lists of trace counts in the Fig. 1 legend are swapped. The legend prints 393, 272, 358 and 435 under panel n (AG sniffs) and 269, 160, 219 and 257 under panel q (non-AG sniffs). But the F tests in the same legend, and in Supplementary File 1, have 901 and 1454 denominator df, which fit 905 AG traces and 1458 non-AG traces. Those totals match the panel q list for AG sniffs and the panel n list for non-AG sniffs.

**What the answer changed.** The reader agreed the lists are swapped and amended the criterion:
- It now expects AG sniff counts within 10% of 269, 160, 219 and 257.
- The counts printed under panel n become a variant.
- No other claim depends on this link claim, so nothing else was re-run. The `n` fields of the two Fig. 1 photometry claims still hold the legend's counts as printed, but no criterion uses them.

| Claim | Earlier outcome | Outcome now |
|---|---|---|
| `dataset-groups-link` | Partially reproduced | Reproduced |

From the re-run:
- **Animals:** all four groups of Fig. 1f are present (WT female 8, MU female 9, WT male 11, MU male 9).
- **AG sniff traces:** 268, 160, 219 and 259, each within 1% of the expected counts.
- **Variant:** against the panel n counts, the AG counts are 32% to 41% lower. The non-AG counts (393, 276, 361, 437) match the panel n counts within 1.5%.
- **Totals:** 906 AG and 1467 non-AG traces, against the 905 and 1458 the paper's df imply.

The claim's notes in the attempt record now say what the answer changed. The summary tables in the notebook and the README totals are updated: 31 reproduced, 10 partially reproduced, 8 not reproduced, 1 blocked. I also corrected the earlier notes, which said the AG counts were 31% to 41% below the panel n counts; the run gives 32% to 41%.
