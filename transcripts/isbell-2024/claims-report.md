I wrote `claims/isbell-2024.yaml` with 24 claims. Nothing the claims needed was missing outright, apart from the code gaps listed below.

**Text read**
- **Paper:** the PLOS ONE version of record, as served by PubMed Central (PMC11335154), with Methods and Tables 1 to 3.
- **Supplement:** S1 Text (Tables A to C, figure legends, Appendix A).
- **Code:** the scripts, READMEs and data dictionary at OSF 43h75. I did not open the project's `.erp` files or its derived analysis table, because they are data.

**Claims**

| | Count |
|---|---|
| Claims | 24 |
| With a quote | 14 |
| With an `inferred` note (values only in tables) | 10 |
| With statistics | 15 |
| With expected values | 14 |
| With a criterion | 24 |

**Checker:** all 14 quotes pass. Run on the main text alone, as you specified, it still exits with 6 unmatched values. All are confidence bounds from supplement Table B. With the supplement added, only -.56 remains, which is printed in Table B as `-.56`, a form the checker does not match.

**Left open, with the readings named**
- **Participants:** either the paper's own sample, using the exclusion flags in the OSF table, or everyone who passes the stated rules. The first is preferred.
- **Frequent tones averaged for the MMN:** either leaving out tones that directly follow a rare tone, or keeping all but the 15 opening tones. Table C's trial counts favour the first.
- **Channels tested for artifacts:** either all 27 scalp channels or only the cluster. The paper's own exclusions favour all 27.
- **Cluster measurement error:** either the error of the averaged cluster or the mean of the single-channel errors.
- **d′:** the replacement for rates of 0 (0.005 or 0.0005), how missed responses count, and whether response-time limits apply.
- **Filter:** the Methods call 0.1 and 40 Hz the -6 dB cutoffs, but the function used treats them as passband edges. The Methods reading is the main one.
- **Standard choices:** Pearson correlation and the ICA random seed.

**Missing from the paper or its code**
- The OSF project lacks the files defining the trial bins, the artifact channel list and any regression script.
- No PDF was supplied, so I did not see the images of Figs 1 to 4. The Fig 4 group comparison, which the paper calls illustrative, has no claim.

**Inconsistencies in the paper, noted in the file**
- Table 3 gives a beta of .87 for parent education in Step 1 of the P3b model. It should be about .26, so I did not use it.
- The reported d′ outlier (z below -3.29) does not fit Table 1, where the minimum d′ has z of about -2.2.
- There are smaller mismatches in mean age, a Table B sign and the Fig 4 group sizes.
