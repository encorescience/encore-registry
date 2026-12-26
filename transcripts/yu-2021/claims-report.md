I wrote `claims/yu-2021.yaml` with 48 claims, but the paper's supplement was not supplied and I could not read its code. The checker passes the schema and finds every quote. Its one remaining flag is p = 9.3e-05, which the paper prints as "9.30 × 10 −5"; I confirmed it by reading.

## Text read
- **Read:** the version of record (PMC8097024), including main text, Methods, tables and legends.
- **Not supplied:** the Supplementary Information, Source Data, Reporting Summary, peer review file and PDF. I saw no figures.
- **Code not read:** the paper's normalization code is in the same Figshare zip as the data, which I may not open.
- **Why I did not stop:** Figures 2 to 7 have their tests, sample sizes and Methods in the main text. The 9 claims with ids starting `supp` rest on single sentences of the main text. **If you read the stop rule more strictly, hold this file until the supplement is supplied.**

## Claims
| | Claims |
|---|---|
| With a quote | 48 |
| With statistics | 25 (44 entries) |
| With a criterion | 48 |
| With expected values | 11 |

The archive describes the data as 10 rats under isoflurane, with ultrasound at S1 and at the electrode shank at 100% and 43%. That is the Figure 5 experiment.

## Details left open
- **Normalized rate (Figures 5 and 6):** the paper says only "trail-specific baseline" (sic).
  - Windows: 50 ms before onset, 67 ms before onset, or the whole pre-stimulus period.
  - Formulas: ratio over all trials, ratio per trial, or relative change.
  - The deposited code settles this if it fixes the choice.
- **Spike durations:** as deposited, or measured from onset with the baseline at zero or at the mean of the first samples.
- **k-means:** unscaled durations (the MATLAB default) or z-scored.
- **ANOVA main effects:** type I, II or III sums of squares. The highest-order interactions are unaffected.
- **Correlation of rate with PRF (pulse repetition frequency):** Spearman or Pearson on units, or Spearman on group means.
- **Example-unit rates (Figure 3):** first bin from onset, or highest bin during the ultrasound.
- **Shank control PSTHs (Supplementary Fig. 6a to 6d):** example units or class averages.
- **Figure 6e and 6f rates:** normalized as the main reading, spikes/s as the variant.
- **Figure 6b pairs:** the text gives no direction, so both are tested.
- **Inferred from the printed numbers:** units at each PRF are independent groups, and post hoc p-values are uncorrected and judged at 0.005.

## Inconsistencies in the paper
- **Radiation force:** the printed range is ten times what the paper's own formula and parameters give.
- **Figure 7e:** the Results say p < 0.01, but the legend says p = 0.016.
- **CaMKIIa neurons:** the two groups add up to 42, where Figure 7c has 50.

## Missing for specific claims
- **Supplement:** the claims on auditory cortex, field potentials, recovery from anesthesia and deafened animals have no test or numbers in the main text. They are marked underspecified. The deafened-animal result is named in the abstract, so the supplement is worth getting.
- **Figure 5g and 5h:** no p-values are printed in the text.
