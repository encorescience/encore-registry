I've written `claims/pimentel-2017.yaml`, and the checker reports 0 problems. The paper's supplement was missing, and one claim depends on it.

**Text read**
- I read the version of record (PubMed Central PMC6051482): main text, Methods, Table I and legends. Figures 2 to 4 I viewed as images on the PubMed Central page, because the PDF would not render here.
- The supplement is not under `paper/` or on PubMed Central; the paper points to IEEE Xplore for it. The main text cites it once, for "no difference between controlled and spontaneous breathing". The other claims rest on the main text, so I went ahead.
- The paper links no code, and its data link now leads to a department page. I looked at a co-author's RRest toolbox, which the archive page names. Its settings differ from the paper's, so no criterion uses it.

**Claims: 33**

| | Count |
|---|---|
| Tested on `bidmc` | 18 |
| Tested on CapnoBase (`data: elsewhere`) | 15 |
| With a quote | 26 |
| `inferred` (Table I numbers no sentence states) | 7 |
| With statistics | 13 |
| With expected values | 13 |
| With a criterion | 33 |

**Details the paper leaves open, with the readings named**
- **RIIV signal:** PPG peaks (text and Figure 2a) or troughs (the formula).
- **Autoregressive spectrum scale:** without the noise term (as written) or scaled by noise variance.
- **Lower rate limit:** 4 breaths per minute (text) or about 3.3 (visible in Figure 4). What to do when no peak lies in the range is also open.
- **Signal quality index:**
  - The flat-line threshold has no value; the readings are no change at all, or 1% and 5% of range (my values).
  - The 150 ms window is total or either side.
  - Beats are matched at troughs or at peaks.
- **Karlen:** FFT with or without zero padding.
- **Fleming:** filtered PPG or the RIIV series. The filter settings are only in the cited paper.
- **Shelley:** Hann window over each analysis window, or the original 82 s.
- **Nilsson:** the original counted breaths by eye. The readings are peak intervals or the spectral peak, filtering the whole recording or each window.
- **Percentage retained:** three possible denominators on `bidmc`, two on CapnoBase.
- **Post-hoc p-values:** printed before or after Bonferroni correction.

**Points for the second reader**
- **Thresholds set by me:** the paper gives no test for the underestimation claim, its low-frequency cause, the noise weighting of spectra, or the largest errors at low rates. Each criterion says so. Smaller allowances, such as the bands for partial reproduction, are also mine.
- **Inconsistencies in the paper:**
  - Lower error with larger windows "for all methods" has one exception per dataset in Table I.
  - Nilsson's 10.5 on CapnoBase conflicts with the 10.2 implied by the difference column and Figure 3.
  - Two confidence intervals at 64 s exclude zero although the post-hoc test finds no difference.

**Missing**
- **Supplement:** `controlled-vs-spontaneous-no-difference` needs it. Its test and dataset are assumed from the main text until it is supplied.
- **Fleming order-11 comparison:** the paper says these results are not included, so those two claims have no numbers to match.
- **CapnoBase:** it is public (Borealis doi:10.5683/SP2/NLB8IT) but is not listed in `papers/datasets/pimentel-2017.yaml`.
