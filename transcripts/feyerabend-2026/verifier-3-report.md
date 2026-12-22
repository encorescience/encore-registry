**Verifier report, round 3: Feyerabend, Pommer et al. 2026 on DANDI:001776 (0.261007.1914)**

The claims file holds 39 claims. In the attempt record, 2 outcomes carry a `proposed` change: `table1-exc-rin-rheobase` and `fig4b-exc-length-rin`. I reviewed only these two.

| Claim | Verified outcome | Proposed outcome | Agree? | My outcome if different | Reason |
|---|---|---|---|---|---|
| table1-exc-rin-rheobase | partially_reproduced | not_reproduced | Yes | — | See below. |
| fig4b-exc-length-rin | partially_reproduced | not_reproduced | Yes | — | See below. |

**table1-exc-rin-rheobase (cells 42–43)**
- **Numbers derive from the data.** Cell 42 prints the medians from the computed features with the paper's own test: RinHD 207.1 against 471.7 MOhm, RinSS 172.9 against 390.8, rheobase 90 against 30 pA. These come from 93 LPFC and 97 V1 EXC cells, with corrected p < 1e-4 in the stated directions.
- **The criterion fails as written.** It requires, under one Rin reading, all four medians within tolerance. Rheobase does not depend on the Rin reading, so the V1 median of 30 against 25 ± 2.5 fails under both RinHD and RinSS.
- **No other reading rescues it.** The paper's-450 variant gives the same 30.
- **No partial rule.** The criterion has none, so the result is not reproduced. This matches how the record treated `fig5f-residual-burst-correlation`, which is not_reproduced.
- **The label choice was not made to reach the result.** The "Figure 4" labels were adopted in round 2 because their counts equal Supplementary Table 1 and the Methods make spiny cells EXC. That choice lowers this claim's outcome rather than raising it.
- **What the gap comes from.** With these same labels, the paper's own per-cell values give 25 (cell 42, 99 V1 cells). So the gap comes from the computed rheobase and the 2 unlinked cells, not from the labels.

**fig4b-exc-length-rin (cells 66, 69–70)**
- **Numbers derive from the data.** Cell 69 computes Kendall's tau from SWC lengths and the computed Rin: −0.614 with RinHD (p 1.1e-4; 2.8e-4 after BH over the Figure 4 correlations) and −0.591 with RinSS, over 19 EXC cells.
- **Every reading fails.** None of the 19 cells is in a deep layer, so both of the criterion's cell-set readings give these same values. Every combination of cell set and Rin reading lies outside −0.715 ± 0.0715.
- **No partial rule.** As above, the result is not reproduced.
- **A cell worth noting, not a ground for a different outcome.** Cell 66 shows that the 19 include the A19W cell, whose reconstruction has no apical dendrite. Cell 67 notes it matches no Source Data Figure 4B row. The criterion's reading is "all reconstructed EXC cells with Rin", so including it is correct as written. The record could say that the paper's 23 cells exclude it.

**Shared caveat, a claims-file issue to report and not to correct.** Both outcomes rest on the label source, as the record and cells 43 and 70 already say.
- The claims file's opening comment specifies "each with its majority e-type label (Figure 3E legend)". Per the record, that is sheet "Table 1".
- With those labels both claims meet their criteria:
  - EXC Rin and rheobase: 199.9, 464.5, 90 and 27 (cell 42).
  - fig4b: tau −0.662, p 8.2e-5, n 17 (cell 69).
- The attempt departs from that label as a stated assumption (`assumed: true`), and I accepted the departure in round 2. That comment appears to miss the paper's rule that spiny cells are EXC, which is why the paper's cross-area counts follow the "Figure 4" labels.
- So **not_reproduced** is correct under the labels the paper's own analysis used. It should stay marked as assumed and as dependent on the label source.
