I wrote `claims/bursley-2016.yaml` with 13 claims. The quote checker reports 0 problems, and nothing was committed.

**Text read**
- I read the version of record (PMC4847934, main text with Methods, legends and Table 1).
- The publisher's XML lists no supplement and links no code, so every method detail comes from the paper.
- I viewed the publisher's images of Figures 2 and 4.
- Of the dataset, I read only the archive title and readme. The readme describes scans from 35 subjects and accuracy scores, but does not mention reaction times.

**Counts**

| | Claims |
|---|---|
| Total | 13 |
| With a quote | 12 |
| Marked `inferred` (Table 1 t-values and cluster sizes) | 1 |
| With statistics | 8 |
| With a criterion | 13 |
| With expected values | 5 |

Six claims are claims of absence, judged on the paper's own test.

**Details the paper leaves open, with the readings named**
- **Combining the two task occurrences:** I use the per-subject mean. Figure 2's half-integer values support this for recall, and the "/ 15" means support it for vocabulary.
- **Reaction time:** all answered trials or correct trials only, and mean or median. The mean over answered trials decides.
- **Localizer:** both functional runs or only the paired-associates run, and instruction, bonus and trivia screens modelled or not. SPM8 defaults fill the unstated settings.
- **Classifier for the vocabulary tasks:**
  - centering per block, over all blocks, or per training and testing set
  - two or four folds
  - d' pooled or averaged over folds
  - SVM cost of C = 1 or a hard margin
- **Classifier applied to encoding:**
  - trained on all blocks or per fold
  - first 4 volumes dropped or kept
  - centered on the encoding volumes' own means or on the training means
- **"Marginally significant":** not defined in the paper; I read it as one-tailed p from 0.05 up to 0.10.
- **Hippocampus:** an atlas mask or each subject's own segmentation. The atlas mask decides.
- **Temporal proximity correlation:** one point per volume, or one correlation per subject. The per-volume reading decides.

**Missing or inconsistent in the paper**
- No Z or P is printed for the right precentral gyrus, the hippocampus, or encoding classification in PrC. Mean d' values appear only in Figure 4, so I read them off by eye.
- The Methods say Wilcoxon signed-rank, but the Results say rank-sum. I followed the Methods and kept rank-sum as a variant.
- The correlation is given as r(33), which means 35 points, but an encoding period has 48 volumes. The paper does not explain this.
- The SVM software and cost, the hippocampal mask source and the correction for extreme d' rates are not given.
