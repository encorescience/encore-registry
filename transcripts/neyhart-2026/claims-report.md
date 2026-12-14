I wrote `claims/neyhart-2026.yaml`: 31 claims, all with word-for-word quotes, and the quote checker reports 0 problems. Nothing is committed.

**Text read.** The bioRxiv preprint, version 2 (April 20, 2026), as the PubMed Central text (main text, Methods, legends of Figures 1 to 5), plus the one supplement PDF (Supplemental Figures 1 to 6). I opened supplement pages 3 and 6 only to read the quartile edges and the printed medians. The paper links no code and has no data or code availability statement, so no code was read.

**Counts.** 31 claims, all quoted, none inferred. 4 have statistics (14 p-values in all: the six pairwise tests each for Figures 2B and 2C, and the Kruskal-Wallis tests for Figure 4E and Supplemental Figure 5B). 6 have expected values (Figure 3B and 5B performance, the Figure 4D decay times, Figure 4E peak timing, the Figure 5E aged cohort, Supplemental Figure 6). All 31 have criteria. One claim, Supplemental Figure 1D (ACh), is marked as data elsewhere: the paper reuses that panel from its reference 23 (Neyhart et al. 2024) and gives no archive identifier.

**Details the paper leaves open, with the readings named:**
- **Regression direction in the correction:** the sensor regressed on the control, or the control on the sensor. The final low-pass cutoff is taken as 1 Hz.
- **"Outside running" for dilations:** dilations not inside a run, or also excluding the 5 s before and 15 s after each run.
- **Event windows:** the main figures' axes could not be read. The readings come from the axes of Supplemental Figure 6C and 6D: about 5 s before to 10 s after onset, 0 to 20 s after offset, and ±2 s around dilation.
- **Figure 2B and 2C tests:** the Results say Mann-Whitney and the legends say Kruskal-Wallis, so both are named. It is also open whether the printed p-values are already Bonferroni corrected, so both thresholds are named. The peak window is either the event period or the fixed post-event window.
- **Figure 2C contradiction:** the legend says only Q1 vs Q2 is not significant, but it prints p=0.062 for Q2 vs Q3 as well. The Results sentence, which names both pairs, is followed. Dilation magnitude is read as either radius or diameter.
- **Figure 2D:** which runs are included (those with no running after offset, or all runs), and how "sustained" is measured (mean over the window, or time to half decay).
- **Figure 4D decay fit:** a 10 s or 20 s window, fit to the mean trace or per run, with or without a free offset. What the ±0.05 s is (fit error or SEM) is not said.
- **Figure 4E:** the axon tolerance is 1 percentage point instead of 10% of 1.1%. The reason is given in the claim: 10% is below the time resolution of one frame.
- **Measures the paper never gives**, each with readings in the claim: the axon-to-NE lag, the "phasic vs sustained" width, "near-instantaneous" decay, and "close agreement" in Figures 5C and 5D.
- **Model training:** which recordings were held out and the random seeds are open. The readings are to retrain over several splits and seeds, or to score the dataset's deposited predictions if it marks which recordings were held out.
- **Deconvolution:** the regularization λ was chosen per scan by eye, and the CNMF parameters are not given.

**Missing from the paper.**
- The main-text PDF is not under `paper/`. Because of that, the per-quartile medians "noted in plot" in Figure 2B and 2C could not be read and have no expected values.
- The supplement medians were read from the figure, since no sentence states them.
- Mouse counts per cohort differ between the Methods and the legends; this is noted in the file's header.
- The dataset description does not mention the aged, GFP, mApple or ACh recordings, so some claims may rest on data the dataset does not hold. That is for the author to check.
