I wrote `claims/meng-2026.yaml` with 75 claims and did not commit it. All 75 quotes match the paper word for word and the file passes the schema.

The checker still exits non-zero because it cannot find 37 of the 85 statistical values. They are printed only in spreadsheets that are not copied into the text file, or in garbled figure text. I confirmed them against the supplementary tables and figures.

## Text read
- **Paper:** the version of record (Europe PMC, PMC13676982) with STAR Methods, Document S1 (Figures S1 to S12) and Tables S1 to S7.
- **Code:** github.com/johnhongyumeng/Patchseq at commit ca91850.

## Claims

| | Count |
|---|---|
| Claims, all with a quote and a criterion | 75 |
| With statistics | 36 |
| With expected values | 29 |
| Resting on 000020 only | 42 |
| Resting on 000008 only | 11 |
| Resting on both | 3 |
| No `datasets:` field | 19 |

- **Why 19 have no `datasets:` field:** 13 are `elsewhere` (public transcriptomes, published values or the model simulation). The other six rest on recordings that are not public.
- **Transcriptomes:** 44 claims are `with_inputs`, because the archive descriptions present both datasets as electrophysiology only. The 12 `with_labels` claims need only the published cell-type labels.

## Details the paper leaves open
- **M1 sweep rule:** the code uses a 0.6 s current step, so the Methods' rule of a last spike after 0.8 s cannot be met. The readings are the code's rules (0.5 s, 6 spikes, adaptation at 0.6 s) or the Methods' where possible (0.5 s, 10 spikes, extrapolated to 1 s).
- **Classifier:** the readings cover training or test accuracy, which cells are used, and whether features are standardized. The repository has no classifier script.
- **35% of cells remaining:** three denominators are named. Table S1 against the recordings the code lists gives 28%.
- **Marker-gene agreement:** the readings cover how double-positive cells are scored and which cells are pooled.
- **Layer comparison:** no test is named, so a chi-squared test is used as a standard choice. The classifier is trained on all layers or within each layer.
- **SK gene term:** expression is summed either before or after the log.
- **Smaller choices:**
  - whether onset-bursting cells are included (Figure 1A)
  - which VIP and SNCG cells are used (Figure S4G)
  - what the M1 bursting amplitude is "small" against
  - which cells enter the M1 against V1 current comparison
- **Limits set by me:** where the paper gives only words such as "varies little", the criterion says that the limit or test is mine.

## Inconsistencies in the paper, noted in the claims
- The text and legend of Figure 2I name different genes.
- The p-values in Figures S4D and S4E do not fit their R² values.
- The class p-value in Figure S9E equals the overall one in Table S6, and Figure S9G prints the values for Kcnc2.
- The text and legend of Figure 6B disagree on adaptation in macaque PFC interneurons.
- The Kcnn2 result in M1 has p = 0.019, so "not correlated" holds only at the paper's 0.01 line.

## Missing
- **Main figure images:** these were not available, so values printed only on them come from the tables or the figure scripts. The p-value of Figure 6A was not read.
- **Equations:** they are absent from the text. The code supplies them, except for the SK term.
- **Code:** there is no half-width script for M1, and the microglia marker list is not in the repository.
- **Recordings:** the mouse S1 and macaque recordings have no archive identifier.
