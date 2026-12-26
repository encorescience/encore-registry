The claims file for `mittag-2022` is ready for an attempt. I marked it `ready: true` and recorded the check at the end of the file.

**Checker result:** `claims/mittag-2022.yaml: 21 claims, 21 quotes, 74 statistical values, 0 problems`

No claim ids, expected values or tolerances changed. Nothing was committed, and I did not look at the dataset's data.

**Changes, by claim**
- **Opening comment:**
  - It now lists all four exclusion reasons from Methods 2.1.
  - It notes that 48 less 17 infants is 31, not the 29 the paper reports at 12 months.
  - It names the direction of the multiple correlation as unclear in the text.
- **`sec32-reliable-assr`:** added that three infants were excluded for lacking a reliable dipole signal, which bears on a claim about every infant.
- **`fig2c-auditory-cortex-maximum`:** corrected the statement that 3-5 Hz includes part of the excluded 2-3 Hz interval. They meet only at 3 Hz.
- **`fig3-theta-reduced-at-risk`:** added "over the entire brain surface", as the paper says, and how that is judged.
- **`disc41-theta-reduced-at-both-ages`:** added the missing outcome rule for reading (a).
- **`fig4-at-risk-left-theta-late-gestures`:** set the comparison gesture correlations to 15 months.
- **`disc43-words-understood-by-age`:** added the paper's "likely" and the months.
- **`disc43-gestures-by-age`, `disc43-combined-words-by-age`:** corrected the labels on the expected ranges.
- **`disc43-combined-words-by-age`:** separated r = -0.464 from p = 0.12. The paper does not pair them, and they do not fit each other at n = 14 to 15.
- **`table1-parents-with-dyslexia-poorer`, `table1-parents-matched`:** changed "ANOVA" to "F test", since Table 1 does not name an ANOVA.
- **`table1-parents-with-dyslexia-poorer`:** also added that verbal IQ is still above average. I read average as 100, which the paper does not define.
- **`methods-infant-groups-matched`:** added that socioeconomic status does not differ between infant ages.

**What remains open**
- The paper sets no measure or threshold for a "reliable" response, so that outcome will rest on an assumption.
- Several details of the locking measure and the model's random effects are not stated, and the paper links no code. The figures were not available to me.
- The sixth significant gesture correlation in control infants is not identified in the Results.
- The "combined words" score is not among the measures the Methods list. Its 24- and 27-month values are printed as identical, possibly a misprint.
- Two secondary remarks in Discussion 4.3, on left and right hemisphere patterns, have no claim of their own. The main findings all have claims.
