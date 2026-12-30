I wrote `claims/anjum-2024.yaml` with 37 claims. The quote checker finds 0 problems. I opened no data files from ds004584 and committed nothing.

## Text read
- **Paper:** the version of record from PMC (PMC10764756), including the Methods.
- **Supplement:** Supplementary Tables 1 and 2, Figures 1 to 3, and the video legend.
- **Figures 2 and 3:** there is no main-text PDF in `paper/`, so I read these images from PMC's open-access bucket.
- **Not read:** the Reporting Summary and the video itself. No claim rests on them.

## Claims
| | Count |
|---|---|
| Claims | 37 |
| With a quote | 34 |
| Marked `inferred` (numbers only in Tables 1 and 2) | 3 |
| With statistics (43 p-values, all found in the text) | 26 |
| With expected values | 24 |
| With a criterion | 37 |

## Missing from the paper
- **The paper's code:** the lab site's download for this paper has been deleted, and the author's GitHub account has no code for LEAPD, the paper's EEG index. I used the lab's 2020 LEAPD code, linked from the same page, only where the Methods are silent. It belongs to an earlier paper, and each use is named.
- **The 32 out-of-sample participants:** the paper doesn't say where their data are, and the archive description covers only the 149. Three claims need them.
- **LEAPD parameters:** the filter order is printed only for electrode P8. The number of subspace dimensions is never given, and the frequency bands appear only as bars in Fig. 2d.

## Details left open, with the readings named
- **Spectral power:** energy-normalized series, or the spectrum also divided by its total area.
- **Parameter search:** maximize the age-adjusted or the plain Spearman correlation. Band step and minimum width come from the 2020 code.
- **NIH-Toolbox indices:** scores at the median go to the high or the low group; combine eight electrodes or those marked in Supplementary Figure 2.
- **LEAPD against beta power (z = −4.4):** test unnamed; Steiger's dependent test or Fisher's independent test.
- **Confound models:** which variable is the response, the order of terms, and covariates one at a time or together.
- **Oscillation frequency and amplitude (Fig. 2f):** from spectral peaks or from model poles and residues; the amplitude scale is also open.
- **Balanced groups:** subsample after cross-validation or before it.
- **Shuffled scores:** the paper reports one shuffle with an unknown seed, so I set 100 shuffles judged by the median. This is my choice, not the paper's.

Some thresholds are also mine, where the paper uses words such as "almost all regions", "marginal" or "gradual". The criteria say so in each case.

## For the second reader
- **Parameter selection:** the paper picks electrodes and parameters on the same 149 participants it then tests; the criteria follow that as written.
- **Inconsistencies in the paper:** these are listed in the file's header:
  - Equations 5 and 6 contradict the text on which distance goes on top.
  - Fig. 2d and its legend disagree on the P8 band.
  - The p-value for DCCST (rho = 0.23, p < 0.001) doesn't fit the sample size.
  - The partial eta squared of 0.28 doesn't follow from F = 63.9.
  - The Fig. 3b legend claims significance for the shuffled data, which the Results contradict.
