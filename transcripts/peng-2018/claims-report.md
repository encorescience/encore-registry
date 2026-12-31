`claims/peng-2018.yaml` is written with 30 claims. The checker finds all 27 quotes, all 9 p-values and no schema problems. Nothing was committed, and I did not look at the dataset's data or file list.

**Text read**
- **Main text:** the version of record from PubMed Central (PMC6186992), including Methods and legends.
- **Supplement:** `Data_Sheet_1.docx`, with Figures S1 to S21 and Table S1. I read its text and the panels the claims use.
- **Main figures:** the stored text has none and no PDF was supplied, so I read Figures 1 to 9 from the publisher's open PDF.
- **Code:** the paper links no analysis code. It only names HOMER2, nirs10 and G*Power.

**Claims**

| Part | Claims |
|---|---|
| Quote | 27 |
| Inferred, from supplementary figures (HbT and HbR) | 3 |
| Statistics | 7 (9 tests) |
| Expected values | 3 |
| Criterion | 30 |

Bar heights read off figures are marked approximate and never decide a claim.

**Details the paper leaves open, with the readings named**
- **O1, artifact detection:** HOMER2 default thresholds by region, the same by channel, or the authors' own exclusion marks if the data carry them.
- **O2, HRF magnitude:** the window mean (7 to 10 s for BA 10, 5 to 7 s for S1), or the nadir or peak.
- **O3, normalizing extreme:** the larger absolute deviation, or the nadir for BA 10 and the peak for S1.
- **O4, combining the two pre-scans:** one joint estimate, or the mean of the two visits.
- **O5, the area for t extremes:** pixels among the region's eight channels, the eight channels themselves, or only the selected channels.
- **O6, the between-visit HRF test:** a one-tailed or a two-tailed paired t-test.
- **O7, which 11 of 14 subjects:** those that marks in the data or the Table 1 counts identify, or all subjects.
- **O8, GLM degrees of freedom:** effective (precoloring) or ordinary.
- **Single claims:** these have their own readings:
  - the nadir measure in Figure 3A
  - what counts as a "clear" S1 response, and the S1 channel ranking
  - the tail of the power analysis and of the 60 min t-score test
  - the outlier left out of Figure S15

For the VAS test, the scan compared is not stated. I set 60 min as deciding and show the others as variants.

**Missing from the paper**
- The identities of the three discarded subjects, the five who gave ratings and the Figure S15 outlier.
- Where the VAS ratings are deposited; three claims need them or the raters' identities.
- The interpolation kernel for the t-maps.
- Peng et al. (2018b), cited for HRF details, was not supplied and I did not read it.

**Inconsistencies in the paper, recorded in the file**
- The text gives 247 innocuous placebo stimuli, but Table 1 sums to 248.
- The Figure 6 legend says S1 for BA 10 data.
- The Figure S4 legend says "right view" for frontal maps.
- The Figure S15 panel titles conflict with its legend.
