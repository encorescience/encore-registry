I wrote `claims/elfers-2023.yaml` with 39 claims. The quote checker reports 0 problems, and nothing was committed.

**Text read**
- I read the Europe PMC open-access full text (PMC10101454): main text, Methods, Table 1 and figure legends.
- No PDF was supplied, so I saw no figures.
- The supplement is one photograph and two videos, known only from their legends. No reported number rests on it.
- The only code the paper links is the syringe pump program (SPARC:68 v1, `pressure11.txt`). It has no analysis code or experiment settings, so it settles no method detail.
- For the dataset, I looked only at its archive record (title, description and other summary fields).

**Claims**

| | Count |
|---|---|
| Claims | 39 (25 human, 12 porcine, 2 comparing species) |
| With a quote | 39 |
| With statistics | 29 |
| With expected values | 28 |
| With a criterion | 39 |

The dataset's title names human tissue only, and the paper names no archive for the porcine data. The 14 porcine and species claims may therefore not be testable on SPARC:330.

**Details the paper leaves open, with the readings named**
- **Response amplitude:** the peak after pressure onset, or the current at the end of the 60 s. The baseline window is not given, so I set a standard 10 s.
- **Repeated distensions of one tissue:** the first, the mean, or every one counted.
- **Pairing for drug tests:** the same tissue, or the same patient or animal across chambers.
- **Shapiro-Wilk test:** run on the paired differences, or on each condition.
- **Per cent reduction:** from group medians, group means, the median of pairs, or the mean of pairs.
- **Response duration:** starts at pressure onset or at the first rise. No threshold is given for the return to baseline, so this rests on an assumption.
- **Correlations in human tissue:** one point per pressure level (median or mean), or one per tissue and pressure. The pressure levels are not listed.
- **Regions:** all pooled where the paper does not say. "Sigmoid" is read with or without the rectum.
- **Fig 2A regional test:** serosal responses only, or both sides pooled.
- **Dunn's test:** which set of pairs is corrected for.
- **18.6% TTX effect after piroxicam:** relative to the piroxicam response, or in points of the control response.
- **Filter experiments in human tissue:** how several chambers from one person are combined.

**Missing from the paper text**
- **Exact p-values and many n:** these are printed only inside Figures 2 to 8. Where the text says only "significant", "n.s." or similar, I recorded the paper's threshold (p < 0.05 or > 0.05).
- **TTX median for mucosal pressure in human colon:** only the quartiles are printed, so that claim has no expected value.

**Inconsistencies in the paper, noted in the file**
- The abstract and Results disagree on TTX sensitivity in human tissue.
- The abstract says proximal responses were larger than distal, while the Figure 2 legend singles out the transverse colon.
- The porcine piroxicam effect is given as both 52% and 49.4%.
- The porcine response peaks at 48 s, before the pressure is released, although the text says the current kept rising after release.
- The Discussion cites a piroxicam effect after TTX that the Results never report, so I wrote no claim for it.
