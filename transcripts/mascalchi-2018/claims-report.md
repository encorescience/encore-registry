I wrote `claims/mascalchi-2018.yaml` with 16 claims, and the quote checker reports 0 problems. Nothing is committed.

## Text read
- **Main text:** the full text as served by PubMed Central (PMC6042729), with Methods, Table 1 and legends.
- **Supplement:** S1 Appendix, on segmentation.
- **Figures:** no PDF was supplied, so I read Figures 1 to 3 as images on the publisher's site.
- **Dataset:** I read only its title and README on OpenNeuro.
- **Code:** the paper links none. Its "in-house Bash shell scripts" are not shared.

## Claims
All 16 have a criterion, 15 have quotes, 8 have statistics and 11 have expected values. The one without a quote is the lack of a difference in MO (mode of anisotropy) peak location; it is marked `inferred` from Table 1.

| Claims | Number |
|---|---|
| Baseline differences in the brainstem-cerebellum | 7 |
| Baseline absences (MO peak location, whole cerebrum) | 2 |
| MO histogram shape; same pattern at follow-up | 2 |
| Rates of change (MD median differs, the others do not) | 2 |
| No correlation with clinical data | 1 |
| Standardised response mean (SRM) | 2 |

Tolerances are the interquartile ranges in Table 1. They are one histogram bin where the range of a peak location is smaller than that, and 10% for the SRM values.

## Details the paper leaves open
Each reading is run separately.
- **Holm-Bonferroni family, group tests:** the 30 comparisons of one analysis, the 15 of one region, or all 60. This could decide the MD rate-of-change claim.
- **Holm-Bonferroni family, correlations:** 120, 60 per region, or 30 per clinical variable.
- **Cerebral gray matter:** with or without the deep nuclei.
- **Voxels with no diffusion value:** counted or left out. Figure 3b suggests they were counted.
- **Mask interpolation:** nearest neighbour, or trilinear kept at 0.5 or more.
- **RESTORE noise level:** estimated from each subject's images, with an ordinary fit as a check.
- **SRM formula:** the usual definition, on the total change or the yearly rate.
- **Examination shown in Figure 3:** baseline or follow-up.
- **Standard choices, stated as such:** two-sided and exact tests, BET threshold, FLIRT cost function, and values beyond the histogram ends.

Two points for the second reader:
- **Bin positions are my inference.** The legend gives only bin widths; I placed the bins from the figure axes and the peak locations printed in Table 1.
- **One cut-off is mine.** The paper gives no numbers or test for follow-up, so that claim is judged on direction. "Partially reproduced" at 8 to 13 of 14 metrics is my choice, and the file says so.

## Missing from the paper
- **Manual edits:** the hand corrections to the segmentations are not described well enough to repeat.
- **Subject-level data:** the text gives no per-subject scan intervals or clinical scores. The rate, correlation and SRM claims need them from the dataset.
- **S1 Fig:** this example segmentation was not supplied; no claim rests on it.
