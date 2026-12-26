**The claims file is ready for an attempt** (`ready: true`).

**Checker:** `28 claims, 27 quotes, 23 statistical values, 7 problems`. All seven problems are p-values printed in forms the checker does not recognise (2.90 × 10⁻³ twice, 1.13E-03, 1.21E-03 twice, 4.08E-03 and 2.86E-02). I confirmed each in the text. The file validates and every quote matches.

**Changes, by claim**
- **Header, human data:** now says four ganglia from three donors. The old wording read as three samples.
- **Header, D5:** now records that the legend of Supplementary Table 3 says adjusted p < 0.01, while four of its six rows exceed that. The readings are unchanged.
- **`table2-sympathetic-markers-high`:** Snap25, like Th, is in the printed top 30 of Wistar only; added.
- **`adrenergic-genes-high`:** now says the median cut-off is the reader's own, because the paper gives no threshold for "high".
- **`go-phosphoric-ester-hydrolase`:** the statement calls this group second in significance, but the criterion did not test that. It now does.
- **`go-cellular-component`:** the quote named none of the five groups. I replaced it with an `inferred` note pointing to Supplementary Table 2, which is why there is one quote fewer.

No expected value, tolerance or claim id changed. I found no main finding without a claim, and no claim from outside this paper.

**Still open, all recorded under `checks`**
- **p < 0.05 for named genes:** in `ligand-gated-channel-genes-changed`, `pde-genes-changed` and `cgmp-pkg-genes-down`, this is the Methods' significance level, as the paper prints no p-value for these genes. I kept it because each gene's significance is the finding.
- **Table 2 markers:** the bold marking is lost in the text, so the full marker list is unknown. The claim rests on the four genes the paper names.
- **Main figures:** the images were not supplied, so values shown only in Figs. 2b, 4b, 4c and 5b have no expected numbers.
- **Unresolved in the paper:** it contradicts itself on the up/down split of the 776 genes, and it does not name the test comparing mapping rates. The criteria name the possible readings for both.

Only `claims/bardsley-2018.yaml` was edited; nothing was committed or pushed.
