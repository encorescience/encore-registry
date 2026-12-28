**Checker result:** `22 claims, 22 quotes, 7 statistical values, 0 problems`, before and after my edits.

I compared the file with the text, and its figure numbers with the published images of Figs 1 to 5 and 8, Table 2, and S1 to S4 and S6 to S9. All expected values, tolerances and statistics match the paper. I found no main finding without a claim, and no claim from outside this paper. No claim ids changed.

**Changes**
- **Opening comment (shared methods):**
  - **Band power (new O12):** the paper calls BP1 to BP3 "relative band power" in Table 1 but "mean value of signal power" in the Methods. Both are now readings. I also added the PMMP definition.
  - **AUC scores (O9):** I added the missing reading the Methods describe, which is true-label fold scores against 1000 label shuffles with no bootstrap. Keeping copies of a resampled sample in one fold is not from the paper, so it is now shown both ways.
  - **Voting (O10):** the vote can use importances (Methods) or normalised ranks (Fig 8). How the sequential selectors are ranked is now named as open.
- **`fig1-feature-clusters`, `fig2-top-features-10hz`, `fig2-selected-set-10hz`, `fig4-top-feature-30hz`, `fig4-selected-set-30hz`:** O12 now applies to all five, and O6 (Welch settings) was added to the last four.
- **`fig4-entropy-frequency-features-30hz`:** the criterion did not test the contrast with 10 Hz that the statement makes. It now compares the entropy and frequency share in both feature sets, and `depends_on` is updated.
- **`fig3-fig5-features-frequency-specific`:** the quote did not state the finding. I replaced it with the Abstract sentence that does; the values still come from Figs 3 and 5.
- **`fig3-auc-selected-10hz`:** it now says the overlap is read from the whiskers of Fig 3.

**Still open (recorded under `checks`)**
- It is unclear which comparison each KS statistic (1.0, 0.872 and 0.948) belongs to. No criterion requires them.
- The paper's window counts fit no reading of the window overlap. Its 19.2% discarded also does not fit 77 of 300 samples.
- The paper links no code, so the entropy, Welch, selector, bootstrap and Optuna settings stay open. Outcomes that depend on them will rest on assumptions.

**Ready:** yes (`ready: true`). Nothing was committed or pushed.
