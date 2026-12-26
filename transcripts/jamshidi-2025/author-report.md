# Attempt jamshidi-2025-01: report

The attempt is finished: 8 of the 16 claims were tested and none was reproduced; the other 8 are blocked. The entry passes its checks, both notebooks ran from a clean environment, and the handover package is built. I have not verified my own work.

## 1. Outcomes

| Claim | Outcome | Measured (paper) |
|---|---|---|
| fig1e-single-channel-loocv | not reproduced | lowest channel 75.0% (93.2); 0 of 59 channels at 100% (39) |
| fig1f-truncation-top5 | not reproduced, assumed | medians 47.7 to 56.8% (65.4% needed) |
| fig1f-fcz-truncation | not reproduced | 47.7, 47.7, 47.7, 52.3% (100, 97.7, 84.1, 81.8) |
| fig1f-p5-truncation | not reproduced | 50% at all four lengths (100, 100, 81.8, 72.7) |
| fig2ab-p5-truncation-auc | not reproduced | 0.47, 0.47, 0.50, 0.48 (1.00, 1.00, 0.89, 0.74) |
| oos-five-channel-accuracy | not reproduced, assumed | 52.7% (83) |
| fig2cd-oos-five-channel-auc | not reproduced, assumed | 0.57 (0.80) |
| corr-channels-loocv-accuracy | not reproduced | 79.5 to 81.8% (97.7 to 100) |
| table1 (3 claims) | blocked, `data_missing` | no clinical data |
| corr-top5, corr-all-channels, corr-out-of-sample, corr-adjusted, corr-five-channel-set | blocked, `data_missing` | no time to death |

- **Same outcome throughout:** every reading I ran and all five seeds give these outcomes. The closest is the wide search grid, whose lowest channel is at 81.8%, one patient short of the bound.
- **Chance level:** groups drawn without regard to the label give the same median-channel accuracy as the true labels (79.5%).
- **Controls:** the classifier separates simulated groups at 100%. It tells electrode sites apart with a best accuracy of 89 to 98%.

## 2. Dataset, assumptions and questions

**Found about the data**
- There are no clinical scores and no days to death.
- 86 of 94 recordings have electrodes I1, I2 and Iz where the paper has PO3, PO4 and FT9. The signals fit the file's names.
- The balanced 44, the training 30 and the two minutes analysed are not marked.
- The deceased were recorded earlier (AUC 0.78 for date alone) and for longer (0.65).
- The README mentions healthy controls, but there are none.
- Channels with large artefacts are marked "good".

**Not in the record, for you to decide:** the files carry full recording dates and times, all on weekdays, while the README calls the data fully de-identified. I could not tell whether the dates were shifted. You may want to raise this with the data owner privately.

**Assumption:** channels are taken by their place in the file, so PO4 is the electrode named I2 in 86 recordings. This affects the three claims marked "assumed". The top-five claim fails without PO4 too.

**Questions for the paper's authors** (in the findings):
- Which patients form the 44 and the 30, and which two minutes were used?
- What were the search steps, and which accuracy was maximized in training?
- Was the tested patient left out of both hyperplanes, and how was that done in the truncation analysis?
- What artefact handling was applied?
- Which electrodes are the paper's PO3 and PO4?

**Questions to a reader:** none.

## 3. Protocol points

1. **File ids in the header.** Listing the `id` of every file read is impractical for 94 recordings. A cell after loading prints the ids of the recordings and `participants.tsv`; ids of the small header files are not listed.
2. **When to set `assumed`.** The protocol does not say whether random draws prescribed by the criterion count as an assumption. I treated them as deviations only.
3. **One notebook per outcome.** A claim whose readings span two notebooks does not fit the single `notebook` field. The record points to the main one and the notes name the other.
4. **Text edits force a full re-run.** Conclusions need the numbers first, so the hour-long run was done twice.
5. **Wide search grid.** Exact filtering would take about three hours. I computed the extra bands from the signal's spectrum and compared 60 of them with exact filtering. The median and lowest accuracies matched, but single channels differ (SD 3.5 points).
6. **Undefined case.** With each vector's own mean removed, the paper's FC5 setting has no defined index, so that variant uses four channels.
7. **Optional variant not run.** Choosing the five channels again on each training set was skipped, and the record says so.

## 4. Runtime and failures

- The final run took 38 and 23 minutes for the two notebooks. Its results matched the first full run exactly.
- An early version of the classifier lost precision in narrow low-frequency bands. I found this before any full run and replaced it with a proper SVD, checked against LAPACK and a brute-force search.
- `git status` shows sandbox placeholders at the repository root (`.bashrc`, `.mcp.json`, `scripts` and others). They are not mine and should not be committed. The files to commit are `entries/jamshidi-2025/` and `attempts/jamshidi-2025-01.yaml`.
