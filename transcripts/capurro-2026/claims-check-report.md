**Checker:** `57 claims, 57 quotes, 117 statistical values, 0 problems`. This needs the supplement's text, which I extracted from the PDF. With only the main `.txt` it reports 66 problems, all supplement quotes and values that the main text does not contain.

I compared every claim's statement, source, statistics and expected values with the main text and with supplement Tables S1 to S15. The numbers already in the file matched the paper. I also checked the slow-wave detection function in YASA 0.6.5 and the cited references.

**Changes by claim**
- **`sws-isolated-higher`, `sws-shorter-trains` (new O13):** two elderly adults without SOs in SWS were averaged as zeros (Fig. S2D; the Table S5 elderly means add up to 0.96). The file said this never happened. Both readings are now named.
- **All claims on datasets 1 and 2, including pooled (new O12):** the choice of C3 or C4 is now named as open everywhere.
- **`ds3-threshold-robust`, `pooled-threshold-robust`, `stages-threshold-robust`:** the comparison now starts at 1 s, not 1.5 s, following the Results and Fig. S2G and S2H. The steepness measure is marked as this file's own choice.
- **`ds1-threshold-robust`, `ds2-threshold-robust`:** added, because the paper reports this result for all three datasets.
- **`pooled-isoi-distributions-differ`:** the required difference in medians is not in the paper, so it no longer decides. I added a partial grade.
- **`density-group-dataset-interaction`:** the statement now gives the two tested interactions, not an interpretation.
- **`ds1-shorter-trains`, `so-delta-power-reduced`, `sws-isoi`:** the paper's means or sigmas were added as expected values.
- **`so-count-density-lower`:** SO count tests by stage were added.
- **Header:** the tolerance rule for an SEM printed as 0.0 now agrees with the claim that uses it.

**Still open (recorded in the file)**
- The paper does not say which Sleep Cassette night was analysed; the second is better supported.
- The artifacts rejected by eye are not listed.
- The structure of the beta regression, and how it treats proportions of 0 and 1, are not given.
- The text and Table S3 disagree on which train lengths differ after randomization (2 and 3, or 3 and 4).
- No image of main Figures 2 to 4 was available, so those panels rest on legends and text.

**Ready:** yes, `ready: true`. The check entry is at the end of `claims/capurro-2026.yaml`. Nothing was committed or pushed.
