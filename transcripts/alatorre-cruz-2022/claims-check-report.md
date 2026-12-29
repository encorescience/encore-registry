**Checker result:** `claims/alatorre-cruz-2022.yaml: 28 claims, 27 quotes, 38 statistical values, 0 problems`

I read the file against the full text. There was no PDF, so I have not seen the figures. The recorded statistics, expected values and quotes match the paper, each main finding has a claim, and no claim comes from outside the paper. No ids, expected values or tolerances changed.

**Changes**
- **Opening comment:**
  - Added the missing rule that rejects data with less than 40% artifact-free segments per condition.
  - Corrected a Discussion paragraph reference from 5 to 6.
  - Noted that the WRAT-4 skill effect prints p = 0.003, while its F gives 0.002.
  - Noted that some printed p-values are cut to two decimals, not rounded.
- **`table2-age-ses-no-difference`, `accuracy-no-differences`:** added the absence of a weight by skill interaction, which the Results state, to the statement, quote and criterion.
- **`table4-other-tests-no-difference`:** added the same absence of interaction to the statement, source, note and criterion.
- **`table4-tm-weight`, `table4-wrat-weight`, `fig4a-p300-latency`, `fig4b-n400-latency-right-central`, `fig4b-n400-latency-central`:** the statements say "regardless of math skill level", but the criteria did not test it. They now include the interaction. The paper prints no interaction test for the latencies.
- **`erp-components-present`:** the paper gives no test, so the sign rule used to judge this claim is now marked as an assumption.

**Still open, all named in the file**
- **Central N400 latency:** the printed means contradict the sentence, the Figure 4 legend and the sign of Cohen's d. The direction follows those three, and no means are expected.
- **FDR:** the paper does not say which p-values were corrected together, and the printed ones are uncorrected. Positive ERP claims are judged on uncorrected p-values and claims of absence on corrected ones.
- **Methods the paper leaves out:**
  - how the measurement windows were fixed
  - which trials enter RT
  - how missing responses are scored
  - how the clustering variables were scaled
  - the sLORETA settings

**Ready:** yes. The entry under `checks` has `ready: true`. Nothing was committed or pushed.
