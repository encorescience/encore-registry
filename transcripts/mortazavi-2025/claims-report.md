I wrote `claims/mortazavi-2025.yaml` with 86 claims. It passes the schema, and all 79 quotes match the stored text.

**The supplement was not under `paper/`.** I read it, the article PDF and the analysis code from the OSF project the paper links (osf.io/fvd69). To keep to the stop rule strictly, add `pgaf204_supplementary_data.docx` from that project to `paper/`.

## Text read
- **Main text:** version of record, PMC12230699, with Methods.
- **Supplement:** Figures S1–S12, Tables S1–S13 and Supplemental Methods.
- **PDF:** used for Figures 2–5.
- **Code:** four R Markdown files, identified by md5 in the file header. I did not open the OSF Data folder or any dataset file.

## Claims
| | Count |
|---|---|
| With a quote | 79 (the other 7 have an `inferred` note) |
| With statistics | 50 |
| With expected values | 33 |
| With a criterion | 86 |

| Data the claims rest on | Claims |
|---|---|
| Original sample, both datasets | 43 |
| Replication sample and finances, OSF | 21 |
| ds000005 | 8 |
| ds001734 | 9 |
| Raw replication images, not deposited | 5 |

- **Claims with no `datasets:` field:** the 38 `elsewhere` claims, as in other claims files, and the 5 on undeposited images.
- **Checker:** against the stored text alone it flags four values, in `tables5-rep-task-predictors` and `tables9-mpfc-assets-debt`. They are in supplement tables, and with the supplement included it reports 0 problems.
- **Possible duplicate deposit:** both dataset READMEs describe the same 75 subjects, so the file says to count them once.

## Details left open, with the readings named
- **Anterior insula position:** the Methods print y = −18, which is behind the anterior insula. The figures use the opposite sign convention, so +18 is the main reading and −18 the other.
- **Odds ratio scale:** activity centered in percent signal change (code), or z-scored (Methods).
- **Individual differences sample:** the original 75 (Figure 5 code), or 71 (Tables S6 and S7).
- **SVM classifier:** how classes were balanced, how patterns were scaled, which volumes were used, and how voxels were ranked across folds.
- **VOI regression accuracy (63% and 58%):** class balancing, and which sample trained the replication model.
- **Anterior cingulate region:** no coordinates are given, so either the classifier's cluster or the atlas label.
- **ROC curves:** predictions with or without subject intercepts.
- **Smaller choices:** the ANOVA sphericity correction, response time scale, MPFC cluster region, measure of the insula trend, type of assets–debt correlation, and the volumes used or dropped in ds001734.
- **Bounds I set:** the paper gives no measure for "marginal", "similar" or whether a brain region counts as found. Each is marked in the file as fixed here.

## Missing from the paper
- Raw images for the replication sample.
- Code for preprocessing, whole-brain regression, the SVM and the anterior cingulate analysis. The code for the choice model predates the published one and leaves out MPFC.

The file header also lists inconsistencies within the paper, such as 74 degrees of freedom printed for a sample of 32 and swapped column headings in Table S4.
