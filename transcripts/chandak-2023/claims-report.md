I wrote `claims/chandak-2023.yaml`. It passes the schema and quote checks with 0 problems, and nothing was committed.

## Text read
- **Main paper:** version of record (PMC10404252), with main text, Methods and legends.
- **Supplement:** Supplementary Information, text and figure pages for Supplementary Figs. 1 to 8.
- **Peer review file:** I read most of it, not all, and opened the pages with the figures I use. It gives early versions of several main panels.
- **Code:** not read. The paper keeps it inside the Figshare deposit, which I did not open. The author should read it first, as it may settle many of the open details below.

I installed a PDF renderer in the temp directory to view the figure pages. I also requested seven main-text figure images from the publisher's site, but got only 503 errors.

## Counts
There are 37 claims. All have quotes and criteria, 4 record statistics (5 p-values) and 22 have expected values. Two claims need outside data: vapor pressures, and NMR/IR spectra.

## Where the paper contradicts itself
- **Preference index:** the Methods subtract the median, but the printed values fit the mean. Both are readings.
- **Conditioning group sizes:** the benzaldehyde and citral group sizes look swapped in the peer review heatmap.
- **Supplementary Fig. 8a:** the legend prints R² = 0.78, the figure R = 0.73.
- **Fig. 7b:** the legend says 158 time points, but the p-values fit 100.
- **Fig. 6a:** the legend says no locust responded, but the peer review heatmap shows small non-zero fractions.

## Details left open, with the readings named
| Claims | Open detail | Readings |
|---|---|---|
| Fig. 1f | order of averaging | R² per subset, or R² of the averaged index |
| Fig. 2c, d, f | baseline; "similar tuning"; valence trend | per trial or pooled; two tuning rules; correlation or group means |
| Fig. 2e | "above 0.75" | signed or absolute |
| Fig. 3a | trajectory overlap | net angle, or a separating plane |
| Fig. 4, Supp. 2 | gradient descent settings; shuffles; error measured | zero or random start, counts or rates; one or 1000 shuffles; left-out or training error |
| Figs. 5, 6 | response window; 30 frames | odor only or odor plus 4 s; consecutive or not |
| Supp. 4 | 50% level; t-test variances | raw or baseline-subtracted; equal or unequal |
| Figs. 7, 8 | activity units; palp baseline; Fig. 8c window | Hz or two bin counts; raw or subtracted; ON or ON plus OFF |
| Fig. 9b | cluster purity | cut into two or into four |
| Fig. 9c, d | mean response | raw or baseline-subtracted |
| Supp. 5a | single PCA value | mean of three components, or the first |
| Fig. 10 | neuron ranking; threshold; update; input units | mean or peak; just above or 10% above maximum; sum or mean; counts or Hz |
| Supp. 8 | time bin | 100 or 50 ms |

**Choices the second reader should check:** these measures or cut-offs are mine, built from values or methods the paper uses elsewhere:
- "stable" and "weak" weights in Fig. 4d and 4e
- "poor" R² for vapor pressure and spectra
- repeat consistency in Supp. 1d
- manifold overlap in Supp. 6
- the training template in Supp. 8

## Missing from the paper
- **Main-text figures:** none were supplied. The Fig. 6 and 7b values therefore come from the peer review file, and the published panels may differ. The Fig. 7b table there exists only in the page's hidden text layer.
- **Values with no number in the supplied text:** R² for Fig. 1d and the correlations in Fig. 4d and 4e.
- **Outside inputs:** the vapor pressure values are not tabulated, and the source and sampling of the spectra are not given.
- **Reporting Summary:** no extractable text, so not read. No claim rests on it.
