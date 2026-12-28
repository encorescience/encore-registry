I wrote `claims/anderson-2025.yaml` with 28 claims. The checker reports 0 problems: every quote was found, and so was every recorded p-value. Nothing is committed.

**Text read**
- I read the version of record (PMC12151342): main text, Methods and all legends.
- `paper/*.txt` lacks the equations and the Data Availability statement, so I took both from the article's XML at Europe PMC.
- The PDF in `paper/` is only a reviewer's report, so I viewed Figures 1 to 4 and S1 and S2 Figs at the publisher.
- I read the analysis code, `haesemeyer/plaid_pub`, at commit `5622720`.
- I saw the archive titles and descriptions. The same listing also showed asset counts, which the file discloses. I opened no data or file listings.

**Counts**

| | Claims |
|---|---|
| With a quote | 28 |
| With a criterion | 28 |
| With statistics | 14 |
| With expected values | 7 |

**Datasets:** 26 claims rest on 000888 (Plaid), 000889 (Replay) or both. The two hyperparameter claims (S1B and S1C) rest on 000485 and 000486.

**Where the paper and code conflict or are silent**
- **Edge exclusion:** the Methods drop swims within 4 mm of the edge, but the code does not. The Methods are the main reading. Also open are where the edge lies, which swim position counts, and whether interbout intervals are computed before or after the exclusion.
- **Input history:** 1 s (Results, S2, code) is the main reading. 10 s (Figure 3 legend, Methods) is the variant.
- **Training epochs:** 100 (S1C) is the main reading. 10 (code) is the variant.
- **Code-only steps, followed:** a 5 min burn-in, and keeping only swims of 80 to 300 ms.
- **Control rotation and Figure 3E resamples:** the Methods and code differ, and the Methods are followed.

**No measure given in the paper:** each criterion names its readings or a stated margin.
- how closely temperature follows position, and how the temperature extremes are taken
- the share of intervals under 1 s
- S1A lags, which I read by eye, and S1D calibration
- receptive field magnitude and transition sharpness
- "better than chance" and "match" in Figure 4D
- the rules for choosing the penalty and the number of epochs

**Missing or unclear**
- There is no reported test for "no difference" in Replay (Figure 1E). I applied the panel's rank sum test.
- The script that ran the neuron models is not in the repository. The three Figure 4 claims need outside inputs: the 2023 model weights or Zenodo 13935648.
- S1B and S1C appear to disagree for what should be the same fits (about 0.688 against 0.674), so I set no expected AUC values there.
