I wrote `claims/mayama-2025.yaml` and the quote checker passes it (`claims_check.py` reports 0 problems). Nothing is committed.

**Text read.** The arXiv preprint, from its PDF text, which includes the main text, Methods, data and code statements, and the supplement (Table S1, Figs. S1 to S4, and the Supplementary Note on the Ising model). The file header says v1, but the page stamp reads "v2, 29 Jul 2026", so I recorded it as v2. I opened no figure pages.

**Code read.**
- The paper's analysis code on GitHub (yunipoke/…, commit 17fdaeeb), which includes `SourceData.xlsx`.
- The complex-extraction toolbox the paper links, JunKitazono/BidirectionallyConnectedCores (commit 133c7edb).

**Claims.** 25 in total: 22 findings, 1 link claim and 2 theory claims.
- **Quotes:** 24 claims have one. The link claim has none.
- **Statistics:** 16 claims carry them, 57 values in all.
- **Expected values:** 14 claims, with tolerances from the paper's 95% CIs where it gives one, otherwise 10%.
- **Criteria:** all 25 have one.
- **Data:** 22 use the dandiset alone. The link claim compares the dandiset with the code repo's `SourceData.xlsx`. The two theory claims are derivations from the supplement and use no data.

**Details the paper leaves open, with the readings named:**
- **Preferring electrodes:** (a) the Methods' rule, the sign of the (1,0) minus (0,1) mean response (main reading); (b) the code's rule, which also drops electrodes whose mean response is zero in any session. Every dependent claim is run under both. The link claim and the electrode-count claim can show which one the paper used.
- **Electrodes behind the PSTH in Fig. 2b:** (a) all recorded electrodes; (b) only the preferring electrodes.
- **Negative ΦR edge weights before the min cut:** (a) used as computed; (b) set to 0. The script that feeds the toolbox is not published.
- **"Qualitatively similar" hill at each fixed τ (Fig. 4c):** the paper gives no test. A curve counts as a hill if it peaks at an interior session and ends below the peak, required (a) at all 7 scales or (b) at a majority. The Fig. S4 quadratic test is reported alongside. Fig. 4d (main-complex size) gets the same treatment.
- **Smaller choices set and named as such:**
  - The binomial test of Fig. 3e is not in the code: k is read as the number of sessions where the on-source's surprise is larger, with ties dropped.
  - Sessions whose main complex holds every electrode have no "outside" value; any such session is dropped and counted.
  - For the link claim, the matching thresholds and how experiments are paired are set by me.
  - What "strongest and most consistent" means in Fig. 5 is read as the larger pooled ρ and the smaller τ².

**Missing from the paper.** Nothing a claim needs is missing from the text. Two gaps in the code: the step that turns the spikes into the derivatives the scripts start from is not published, and neither is the script that runs complex extraction. The Methods and code fix their content, except for the open details above. The panel letters inside `Fig4.py` run one ahead of the paper's (its "Fig4c" is the paper's Fig. 4b); I noted this in the file's opening comment.
