I wrote `claims/wright-2025.yaml` with 34 claims, and the checker reports 0 problems.

**Text read**
- I read the version of record (3 February 2025): main text, Methods, legends and Tables 1 to 5. I opened PDF pages 4 to 11 for the figures and tables.
- The paper mentions no supplement and links no analysis code.
- For the datasets, I saw only the titles and descriptions on the archive.

**Counts**

| | Claims |
|---|---|
| With a quote | 34 |
| With statistics | 25 (85 p-values) |
| With a criterion | 34 |
| With expected values | 5 |
| Resting on 002175 only | 21 |
| Resting on 002037 only | 8 |
| Resting on both | 5 |

**Settled from the paper's own numbers**
- **Unit of the behavior tests:** the paper does not state it. The printed p and η² fit one value per mouse and age in the chronic protocol (N = 165). In the acute protocol they fit one baseline and one post value per mouse (N = 58). The other units I tried do not fit.
- **Chronic baseline:** the Methods say seven days from p45. Figure 1A and the "sixteen previous" sessions imply a single p45 session, which the criteria use.

**Left open, with the readings named**
- **Startle per session:** median or mean over trials.
- **Combining a week's sessions:** mean or median.
- **p-values:** normal approximation or exact. This matters most for the acute groups of 6 to 9 mice.
- **Plaque measures:** sections summed or averaged, and deep layers pooled or averaged.
- **Acute "p120" behavior:** mean of the 7 post-injection sessions (supported by the figures) or the p120 session alone.
- **Auditory cortex layers in the correlations:** all layers (supported by the Figure 6 axes) or layers 5a to 6b.
- **Wording with no stated threshold or test:** "progressive reduction", "comparable" and "trended". The body weight tests also have no printed results, so the criterion uses the tests the Methods prescribe.
- **Power analysis:** method, power and alpha are not given.

**Missing from the paper**
- There is no test behind the statement that ketamine did not change the strength of the correlations. The claim offers two possible tests and flags it as possibly `methods_underspecified`.
- There is no threshold for calling a plaque; outlining was manual. The description of 002037 mentions raw images of 5XFAD mice only, with no plaque counts, outlines or wild-type sections. The histology and correlation claims may be hard to test from it.

**Inconsistencies noted in the file**
- The Figure 1 legend calls the WT startle difference significant; the Results say it is not after correction.
- Figure 5A prints n = 8 for chronic 5XFAD-Sal, against 7 elsewhere.
- Table 4 fits 12 mice better than the stated 13.
- The acute 5XFAD-Ket 4 ms effect size does not fit its p-value.
- The η² of 0.18 at p120 corresponds to p of about 0.11, although the text calls the difference significant.
- The archive describes 10 acute histology mice; the paper reports 13.
