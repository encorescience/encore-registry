The claims file for `day-2011` is **ready for an attempt**. I corrected 10 criteria and the header. No statement, quote, expected value, statistic or claim id changed.

**Checker:** `claims/day-2011.yaml: 22 claims, 21 quotes, 2 statistical values, 2 problems`

The two problems are P < 1.5e-6 (fig9c) and P < 2.1e-7 (fig9d). The text extraction loses their signs, but PDF page 9 prints both as recorded. To read the garbled symbols and the figures I installed PyMuPDF in the temp directory, outside the repository.

**Changes**
- **Header, `fig4-hvcra-burst-captured`:** the spike threshold is mean + 4 SD in the PDF, not +/- 4 SD. The trace polarity is now named as open.
- **`results-hvcra-burst-rate`:** the 5 and 10 ms burst limits are now tied to intervals measured in Figs. 3 and 4 and marked as the file's choices. A 5 ms limit allows no rate below 200 Hz, which fits poorly with 248 +/- 121 Hz.
- **`fig5b-collision`:** the 3 SD window is marked as not from the paper, and the shaded band of Fig. 5 decides if the two disagree.
- **`fig6ab-hvcra-cluster-isolated`:** I removed a reading that left out the derivative of energy, which the paper does not support. I also added the missing citation, Jackson et al. 2006.
- **`fig7-three-hvcx-simultaneous`:** added that the three units passed the cluster criteria.
- **`fig8-unit-prefers-bos`:** the unit was picked by its response alone. I added channel information from Fig. 8E and F, and the number of candidate units must now be reported.
- **`fig8-hvcx-precise-to-bos`, `fig9ab-active-in-population-bursts`:** the thresholds are marked as assumptions.
- **`fig9c-hvcx-conditional-probability`, applied by fig9d:** added the protocol's rule for readings that disagree.
- **`fig9cd-probability-values`:** corrected the reason for the 0.001 tolerance. I remeasured the bar heights and they agree with the expected values.

**Still open, because the paper does not say**
- What counts as a single-unit burst or a population burst.
- The exact form of the conditional probability, which train was shuffled, and how many times.
- Which 12 units and 12 sessions make up the final sample.
- The stimulation current for the Fig. 5A unit, given as 110 uA in the Results and 42 uA in the legend.

**Coverage:** every main finding has a claim, and I found none that comes from outside the paper. The remark that collision-tested units had variabilities of up to 119 us has no claim of its own, but `fig5a-example-latency` tests that value.
