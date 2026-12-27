I wrote `claims/yasar-2024.yaml` with 39 claims. The checker reports 0 problems, and nothing was committed.

## Text read
- **Paper:** the version of record from Europe PMC (PMC11156863), with main text, legends and Methods.
- **Supplement:** Supplementary Figs. 1 to 9, Supplementary Table 1 and the video descriptions, read as PDFs.
- **Code:** https://github.com/Neurotechnology-at-ETH-Zurich/UFTE_paper at commit `a00d2728`. It has no script for the rank-sum or Kolmogorov-Smirnov (KS) tests, so those come from the Methods.
- **Dataset:** I used only the title and description. The registry record holding the description also showed one file's size, which I did not use and noted in the file header.

## Counts

| Item | Claims |
|---|---|
| Total | 39 |
| With a quote | 36 |
| `inferred`, from the supplement only | 3 |
| With statistics (13 values) | 10 |
| With expected values | 28 |
| With a criterion | 39 |

## Details left open, and the readings named
- **"Stable" (impedance, mouse SNR):** the paper gives no test. The bound is the change it prints or draws itself; mouse impedance has two readings.
- **In vitro reference for impedance:** the same array before implantation, or the 54 kOhm of Fig. 2b.
- **Tracking durations:** the code's 7-day bins (84, 56, 28 and 7 days), or calendar months.
- **Mouse tracking bars:** cumulative, or separate two-month bins.
- **Unit yield:** all clusters, as the code counts them, or single units only.
- **Same-unit pairs:** consecutive sessions, or all pairs.
- **Per-unit stability test:** the code's t-test, or the rank-sum test.
- **Nearest-neighbour distance:** covariance of the cluster itself, or of its neighbour.
- **SNR against the state of the art:** the overall mean of 14.6, or the weekly means.
- **"Primarily" hippocampal or PrL ensembles:** all members, or more than half.
- **"Several days" silent:** at least one session, or at least two in a row.
- **"Significant" ripple activation:** above 2 s.d. of the ensemble's own trace decides; the Fig. 5f line is only reported.
- **Fig. 5f groups:** both thresholds, as in the legend and code, or one threshold, as in the text.
- **Histology:** "direct vicinity" is the first ring, or the rings within about 100 um. The KS samples are not stated, so I took 1,000 pixels per ring, with variants shown.
- **Significance level:** none is stated, so 0.05 is used, except where a figure marks its own level.

## Conflicts recorded in the file
- **Correlation direction:** the text calls same-unit correlations "significantly lower", but its own numbers show they are higher. The claims follow the numbers.
- **Rat #2 yields:** the code computes them from Rat #1's matrix.
- **Histology code:** it swaps row and column indices and samples 40,000 pixels where the Methods say 1,000.
- **Waveform distance (SMD):** the Methods and code formulas differ by a factor of 2.83.
- **SNR noise band:** it is 300 to 5000 Hz in the Methods and 500 to 5000 Hz in the code.
- **Fig. 5b test:** the code's t-test compares 7 time bins, not the 20,028 events given in the legend.

## Missing
- The Source Data and Supplementary Data files were not under `paper/`. No claim needed them, but the values for Supplementary Figs. 7b, 9a, 9c and 9d are read off the figures.
- `unit_quality_analysis.py`, which computed the nearest-neighbour distances, is not in the repository.
- The paper does not print the SNRs of refs 15 and 16, or the glue and shuttle areas behind the footprint ratios.
