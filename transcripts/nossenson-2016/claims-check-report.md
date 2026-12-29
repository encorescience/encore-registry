**Checker:** `claims/nossenson-2016.yaml: 25 claims, 25 quotes, 0 statistical values, 0 problems`

**Ready:** yes, the file is fit for an attempt (`ready: true`). The claims that need the model based detector depend on the cited 2011 article or the dataset's code. Without either, they become `methods_underspecified`, as the file says.

I checked the statements, sources and numbers against the text, and Figures 5 to 9 on the PDF pages. No expected value or tolerance needed changing.

## Changes, by claim
- **Header M6 (model based detector):** the number of Kalman filters was called open. Footnote 3 gives N chained filters, N being the target signal duration, so this is now stated.
- **Header M2, `fig9b-model-better-after-removal`, `model-better-in-19-of-20`:** I removed the reading in which the energy detectors run on the raw signal, because Figures 8b and 9b contradict it. It stays as a variant that does not decide the outcome.
- **`energy-detector-less-affected-by-outliers` (new):** the energy detector's resilience to outliers is a main finding in the abstract, Introduction and section 4.2. No claim compared the size of the effect on the two detectors.
- **`fig6b-shapes-after-onset`:** "emphasized onset" is now "emphasized stimulus edges", as the paper says.
- **`fig6b-likelihood-ratio-drops-at-offset`:** the criterion now tests that the energy statistics fall more slowly than the likelihood ratio.
- **`fig8-outlier-saturates-model-detector`:** the criterion now tests the extreme likelihood ratio. The outlier's time is a window of 77 to 78 s, since the paper's own times disagree.
- **`model-better-in-19-of-20`:** I added that supplement Figure 5 shows files 3 to 20 only up to a false alarm probability of 0.015 (0.002 for file 12).
- **`recording-1-mixed-result`:** one unclear sentence is reworded, with the same meaning.

## What remains open
- **Detector details:** the filters' state dimension, register offset ranges, prior weights and stopping rule are not in this paper.
- **Supplement figures:** they were not available as images, so what the claims say about all 20 files rests on the text and legends.
- **Figure 8a:** its stated false alarm probability of 0.035 does not fit Figure 9a. The file keeps 0.0035 as a second reading, which is a guess at a misprint.
- **Unquantified words:** "very close", "joins", "less steep", "milder" and "lower" have no measure in the paper. Each criterion says that its measure is a reading.
- **Section 4.4:** the conjecture about neural tissue has no claim, because it rests on other authors' published results.

Nothing was committed. To view the figures I installed a PDF reader in the temporary directory, outside the repository.
