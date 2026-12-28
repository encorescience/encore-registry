I wrote `claims/ofner-2019.yaml` with 26 claims. The checker passes: 26 quotes, 11 statistical values, 0 problems. I did not look at the dataset's files, only its Zenodo title and description, and I did not commit anything.

## Text read
- **Main text:** the version of record with full Methods, from Europe PMC (PMC6509331).
- **Supplement:** Supplementary Figures 1 and 2 and Tables 1 to 3, as text and PDF.
- **Figures:** no main-paper PDF was supplied, so I read Figures 2 to 6 from Europe PMC's open-access images. Values read from a figure are marked as such.
- **Code:** the paper links to none.

## Claims

| | Count |
|---|---|
| Claims | 26 |
| With quotes | 26 |
| With criteria | 26 |
| With expected values | 12 |
| With statistics | 5 |

Seventeen claims cover the offline study of 10 participants. Nine cover the online proof of concept with P09.

## Open details and the readings named
- **Removed channels and ICA components:** these were chosen by eye and not listed. The readings are the authors' marks if deposited, or inspection under the paper's categories. Removing only AFz is a variant.
- **LDA shrinkage:** either the analytic estimate or cross-validation inside the training folds.
- **The subset of 5 without hand movement:** six participants meet the stated rule (P01, P03, P04, P05, P09, P10). All six ways of leaving one out are named.
- **Time range for the Cz peaks:** either independent extremes over 0 to 3 s, or the minimum after the maximum.
- **Difference topoplots:** open points are the reference (monopolar or common average) and whether a map's time label is the segment's start or centre.
- **Permutation test:** either a mean difference or a paired t statistic.
- **Confusion matrices:** either pooled over trials or averaged over participants.
- **Online classifier:** open points are the placing of the 150 rest epochs, whether the averaged output is from training or held-out trials, and the reference for Figure 6. A 4th order causal filter is assumed.
- **Findings without a stated test or measure:** these include common-joint confusions, lateralization, occipital involvement, the reduced cue positivity and Figures 4d and 6. The criteria use measures or cut-offs I set, and most say so. The second reader should look at these most closely.

## Inconsistencies in the paper
- The "250 s" topoplot segments are read as 250 ms.
- The negative peak "3 s after cue" is read as 3 s after trial start.
- Supplementary Table 2 gives an SD of 1% for the 1.4 s window. The printed confidence interval implies about 7%, so the SD is not a target.

## Missing from the paper
- The five subset participants are not named, nor are the removed channels and components.
- The method and alpha for the Table 4 significance levels are not given.
- No accuracy is given for the 3-class online training classifier.
- The Table 4 results come from detections made during recording. If the dataset lacks them, the criterion has them recomputed and the outcome marked as resting on that.
