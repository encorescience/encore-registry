I wrote `claims/aydin-2022.yaml` with 26 claims. The quote checker reports 0 problems, and I have not committed anything.

**Text read**
- I read the open-access full text from Europe PMC (PMC9169103), including the Methods. I also read the one-page SI Appendix (Fig. 1 and its legend), as text and as the PDF page.
- I read all of the paper's figure scripts and functions (GitHub `alike-aydin/InitialDip_AydinEtAl`, commit `d87d825`). I did not open the dataset or its files.

**Claims**
- All 26 have a quote and a criterion.
- 11 have statistics (18 p-values), and 9 have expected values.

**Details the paper leaves open, with the readings named**

| Detail | Readings |
|---|---|
| Baseline values pooled in the bootstrap for a mean over mice | Per-mouse averages (code), or the mean trace alone (legend) |
| Threshold for "7 of 14 mice" | 2.5th percentile, 5th percentile, or the Bonferroni level found only in the code |
| Resting values: what counts as n | Sessions as in the code, or one value per mouse |
| "Decreased by 50%" | Change of the group means, or mean of each mouse's change |
| Peak of 2.5 SD | Peak of the mean trace, or mean of the peaks |
| Response size (Figs. 1B/D, 4A/F) | Maximum, or area under the curve |
| "Slowed down slightly" | Time to peak, or onset |
| "No obvious dip" (Fig. 1E/F) | Bins against the lowest baseline bin, or against zero |
| "Only responding glomerulus" (Fig. 1A); tissue pO2 "increases" | Two readings each; the thresholds are mine and are not in the paper |
| Calcium "identical" after the lesion | The R² measure of Fig. 1C, borrowed as an assumption, on two sets of glomeruli |

**Where the code and paper disagree**
- **Bootstrap:** the code uses a 1 to 10 s baseline and about 90 values per draw. The Methods say the first 10 s and 40 values. The criteria follow the Methods, with the code's version as a variant.
- **SI Fig. 1D:** the code appears to assign mice to the wrong dip and no-dip groups.
- **Fig. 4E:** for one mouse, the code mixes a with-oxygen session into the without-oxygen average.
- **Fig. 5B calcium:** the code overwrites one glomerulus and loads another twice.

**Missing from the paper**
- **Hemoglobin saturation (73% to 42%):** neither the Methods nor the code gives the pO2-to-saturation conversion. The criterion sends the author to ref. 38 (`doi:10.7554/eLife.12024`, which I found through Crossref), and otherwise marks the claim as underspecified.
- **Main-text PDF:** none was supplied, so I did not see Figures 1 to 5. The only effect is on Fig. 4E, where it is unclear which p-value belongs to velocity and which to flow.
- **Awake mice:** the odor concentration is not stated.

**For the second reader:** the flow-to-pO2 delay has a tolerance of 0.5 s, not 10%, because the paper prints it only as "≈ 1 s".
