I wrote `claims/nossenson-2016.yaml` with 24 claims. The quote and schema checker reports 0 problems, and nothing is committed.

**Text read**
- **Main text:** the version of record with its Methods, plus the PDF pages for Figures 3 and 5 to 9.
- **Supplement:** it is not a separate file under `paper/`. Its text (preprint of 2015-11-07) is inside `paper/bst-1.data-description.txt`. I read it there as the paper's supplement, for its legends and Table 1, and did not treat it as missing. That is a judgement for the second reader to confirm. Its figures were not available as images. All quotes are from the main text.

**Counts**

| | Claims |
|---|---|
| With a quote | 24 |
| With a criterion | 24 |
| With expected values | 7 |
| With statistics | 0 (the paper reports no tests, p-values or intervals) |

**Details left open, with the readings named in the file**
- **Six-SD outlier threshold:** SD from all stimuli or the first 10 only. The paper does not say the 13 outlier files were counted with this rule.
- **Response delay (`toffset`):** no value is given, so it is taken from the variance fit.
- **Part of the recording scored:** all of it, or all after the first 10 stimuli.
- **Signal given to the energy detectors:** cleaned or raw.
- **"Every" false alarm probability:** the full range, or 0 to 0.015.
- **18.27% energy detector value (Figure 9b):** Ts/32 or Ts/8.
- **Variance levels:** from the fitted curve, or from windows read off Figure 5.
- **False alarm rate in Figure 8:** printed as 0.035, but Figure 9a suggests 0.0035. Both are run.
- **Vague terms:** "noise level", "steepness" and "joins" have named readings. For "very close", "very low" and "lower performance" I took single limits from the paper's figures and worked examples.
- **Gaussian shape of the histograms:** the paper gives no measure and allows no named reading. The author must state an assumption or block the claim.

**Missing for the claims**
- **Model-based detector:** the paper gives only an overview. Filter dimension and number, prior weights and the stopping rule are open with no readings to name. They must come from Nossenson & Messer (2011) or the code; otherwise the claims that need this detector are `methods_underspecified`.
- **Detector code:** the paper links none. It is distributed inside the dataset (`MUA_detector_code.zip`), so I did not open it.

**Inconsistencies noted in the file**
- The Methods say 60 stimuli per recording, but supplement Table 1 lists other counts for files 1, 2, 9 and 20.
- Files 1, 2, 10 and 13 use different energy detector memory lengths from the rest.

I left out the neural-tissue conjecture and the computational cost remarks, because they are not findings from these recordings.

Cleanup of my temporary files (a PDF renderer and page images in `/tmp/claude-1001`) was blocked, so they remain there, outside the repository.
