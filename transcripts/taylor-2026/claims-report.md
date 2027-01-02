I wrote `claims/taylor-2026.yaml`. It has 32 claims, and the quote checker reports 0 problems.

**Text read**
- **Paper:** the PubMed Central full text (PMC13200069), with Methods, legends and Table 1.
- **Supplement:** the 12-page PDF, with Supplemental Figures 1 and 2 and Tables 1 to 4.
- **Code:** two R scripts, the imaging pipeline diagram and the readme from OSF `nujm3`, pinned by sha256. I did not open the dataset, the behavioural data or the rendered HTML reports.

**Claims**

| | Count |
|---|---|
| Claims with a quote | 32 |
| Claims with a criterion | 32 |
| Claims with statistics | 27 |
| Claims with expected values | 18 |

- **By data source:** 9 claims use the dataset alone, and 5 also need the region of interest (ROI) masks on OSF. The other 18 rest on behavioural data that the paper places on OSF.

**Details left open, with the readings named**
- **Box-car duration:** one per trial or one per block.
- **Excluded runs:** they are not identified, so movement over 2 mm is read per axis or as Euclidean length. The participant who slept is not named either.
- **Combining runs:** contrasts averaged or summed when runs are missing.
- **Grey matter masks:** applied or not. The pipeline diagram favours not.
- **ROI value:** the mean of the contrast images, or a model refitted to the ROI time course.
- **Test accuracy and d-prime:** outlier trials kept or dropped. The Methods and the code differ.
- **In-scanner behaviour:** all runs, or only those used for imaging.
- **Wording:** "bilateral", "deactivated", "early in training" and "very similar" each have readings in their claims.

**Inconsistencies for the second reader**
- **Accuracy interactions:** the paper says the logographic system improved more slowly in reading aloud and comprehension. The printed coefficients (-0.34 and -0.11) mean the opposite on the logit scale. Those claims are judged on the coefficients.
- **Table 1 p-values:** they are labelled Bonferroni corrected, but .005 and the anterior fusiform < .001 match uncorrected one-sided values.
- **`Sem` in the code:** it indexes system and pseudoword frame, not the word's meaning. The criteria follow the code, with meaning as a variant.
- **Symbol sets:** the OSF readme ties each symbol set to one system, while the Methods say they were counterbalanced.

**Missing from the paper**
- There is no script for the first-level, group or ROI imaging analysis.
- The images of Figures 1 to 4 were not supplied; no claim needed a value from them.
- The three search tasks have no numbers in the paper, so their claims are judged on direction and significance.
