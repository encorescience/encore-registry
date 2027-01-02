`claims/kamps-2025.yaml` is written: 53 claims, and nothing the claims needed was missing enough to stop the run.

## Text and code read
- **Article:** the full text with Methods, as served by PubMed Central (PMC12319941). No article PDF was supplied, so I viewed Figures 2 to 6 on PubMed Central.
- **Supplement:** the 6-page PDF.
- **Code:** OSF 6yehp/6mbrc, which has three R statistics scripts, the stimulus script, the data dictionary and the amended preregistration. No preprocessing, GLM, ROI or distance code is there.
- **Not opened:** the per-participant result tables on OSF and anything in the dataset beyond its title and description.

## Claims
- All 53 claims have a quote, statistics (102 p-values) and a criterion. 43 come from the main text and 10 from the supplement.
- `expected` is left out because the paper prints only test results, not effect sizes or means.
- **Quote check:** there are 0 problems when the article text and text extracted from the supplement PDF are checked together. Against the article text alone, the checker reports 14 problems, all from supplement claims, because the supplement exists only as a PDF.

## Details left open, with the readings named
| Detail | Readings |
|---|---|
| Hand-drawn ROI clusters | nearest cluster above threshold; or voxels above threshold in an enlarged parcel |
| Ranking of the top 50 voxels | t or z statistic; or beta |
| Smoothing | 6 mm on preprocessed BOLD; or the ICA-AROMA output |
| Motion regressors | six parameters; or framewise displacement |
| Event duration | 2.5 s; or 3 s |
| One-back repeats | modelled with their condition; or separately |
| EVC search area | V1; or V1 to V3 |
| Room texture responses | trials of the 10 main conditions; or all 14 |
| Within-pairs for consistent vs inconsistent turns | with or without a condition paired with itself |

Two more points had a single defensible reading. The "120 Hz" high-pass filter is read as 120 s. Where the degrees of freedom disagree on PPA and MPA participants, the Methods are followed.

## For the author and second reader
- **Condition numbers conflict.** Figure 2, the preregistration and the stimulus script number the conditions differently from the Methods and Results. The criteria name conditions by content, and the opening comment has the mapping. Check which numbering the event codes use.
- **Wrong accession in the paper.** It prints ds005374, an unrelated aging study. ds005783 carries this paper's title and authors, but its description says 17 participants and the paper says 16.
- **Likely misprints**, noted in the criteria:
  - p = 6.13 for PPA against MPA.
  - p < 0.001 for F(2,26) = 6.67, which gives about 0.005.
  - A missing minus sign on the EVC turn t-value.

## Missing from the paper
The ROI masks, and the GLM and ROI code. Results that depend on ROI definition will rest on an assumption.
