I wrote `claims/murris-2021.yaml` with 37 claims. All quotes pass the checker and there are no schema errors. Its last run still exits non-zero, with four "confirm by reading" flags. These are values the PDF text garbles (p = 1.57e-8, 8.10e-7 and 3.55e-3, and the interval bound -1.33); I confirmed each by reading.

**Text read**
- I read the version of record: main text, STAR Methods, figure legends, and the supplement (Figures S1 to S6, Tables S1 to S6). The second supplement PDF only repeats the same text.
- PDF pages could not be rendered here, so I read no figure beyond its legend. Minus signs on the Table 1 coordinates and Figure 4B positions are inferred from a garbled glyph.
- I read no code. The paper's scripts are deposited with the data, which I did not open.
- The archive title and description came from the DOI's DataCite record, because the EBRAINS page did not respond.

**Counts**

| | Claims |
|---|---|
| Total | 37 |
| With a quote | 37 |
| With statistics | 31 |
| With expected values | 18 |
| With a criterion | 37 |

**Details the paper leaves open, with the readings named**
- **Profile task models:**
  - Random effects: round only, monkey by round, or crossed.
  - Hit or false alarm rates of 0 or 1: dropped, replaced by 1/(2N), or a 0.5 correction.
  - 400-trial bins: per category or across both.
  - Reaction times: all answered trials or correct trials only.
- **SNR threshold fit:** lapse rate free or fixed at 0.
- **Visual field tests in the color task:** with or without the no-cue condition. The printed F, df and p disagree.
- **fMRI clusters:** Results or Methods thresholds, and minimum-statistic or global-null conjunction.
- **Figure 4B:** voxels or per-run means as observations.
- **Table S5B:** row labels as the Results assign them, or swapped.
- **Temporal SNR:** all brain voxels or category patches.
- **Classifier:** folds by image or by identity, and "close to perfect" as at least 95% or at least 90%.
- **Standard choices, not separate readings:** the bootstrap type for the fMRI linear models, voxel connectivity and AlexNet z-scoring.
- **My own judging rules, marked as such in the file:** how clusters match Table 1 peaks, and the 1 mm margin and position count for Figure 4B. The second reader should check these.

**Inconsistencies in the paper, listed in the opening comment**
- The high-SNR cue effect is printed as F = 1.37 in the Results. Table S1 gives 4.63, which I used as the expected value.
- The M1 post and M2 pre fMRI run counts (63 and 51) are swapped between the figure legends and the Methods. Table S6 agrees with the Methods.
- The Figure 1E run counts look swapped between its two panels.
- Two interval bounds differ slightly between the Results and Table S3.

**Missing from the paper**
- The category and visual field paired with VTA stimulation in rounds 2 to 5. The profile task claims need this from the dataset.
- A sign for each cluster in Table 1.
- Where the 2019 fMRI maps needed for the Figure 6 claim are deposited.
