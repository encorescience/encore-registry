I wrote `claims/riefolo-2019.yaml`, and it passes the checker with 0 problems. Nothing was committed.

**Text read**
- I read the version of record with its Supporting Information (S1 to S23), which holds all the Methods. I also opened the PDF pages for Figs. 2 to 6, S2, S4 and S7.
- The paper links no code. It mentions custom ImageJ and R scripts but does not deposit them.
- I did not open any dataset file. The registry record I opened for the description also printed the dataset's three file names. The file's header says so.

**Counts**

| | Claims |
|---|---|
| Total | 38 |
| With quotes | 36 |
| Inferred (Fig. S4.2A at 3 pM, Table S1) | 2 |
| With statistics (11 p-values) | 7 |
| With expected values | 13 |
| With criteria | 35 |

The three claims without a criterion rest on their expected values alone.

**Open details and the readings named**
- **Calcium response size (ΔF/F0):** never defined. The readings are the peak per cell, the mean per cell, or the peak of the average trace. The figures support the peak per cell for Fig. 6c.
- **F0:** either the baseline mean or F/F0 as supplied.
- **Unit in Fig. 3d:** cells or experiments. The large SEMs favour experiments.
- **What counts as a "response" on an average trace:** the paper gives no test. I used a rule based on its mean ± SEM display, marked as the registry's assumption.
- **M1 against M2 cells:** the normalisation, the unit of the test and the number of tails are open.
- **Fig. 6c ANOVA:** the main reading is an ordinary ANOVA with three Sidak pairs. Repeated measures or six pairs are the alternatives.
- **Rats:** an ordinary or repeated-measures ANOVA, and how the two rats with heart block are left out.
- **Tadpoles:** the last 30 s (SI) or the last minute (Fig. 5 legend) of each period, plus which periods are averaged.
- **Vague words:** "noticeable", "relatively stable", "completely" and "nearly as high" have no thresholds in the paper. Each has a stated standard or assumed limit.

**Missing from the paper**
- It gives no test for Fig. 3 and no p-value for the "ns" pair in Fig. 6c.
- It gives no cell numbers for M1 against M2.
- It shows no data for the failed photoswitching in rats.
- Fig. S4.1B has a legend but no panel. Movie S1 was not supplied, and no claim rests on it.

**For the second reader**
- **Dataset link:** the paper never names EBRAINS 9V51-TJT. `papers/match/ebrains-9v51-tjt.yaml` says it does, but the only occurrence in the text is the supplement's file name. The dataset's description does fit the one-photon experiments (Fig. 3).
- **Likely scope:** the description covers one-photon calcium imaging only, so the rat, tadpole, two-photon, chemistry and docking claims may not be testable on it.
- **Inconsistencies in the paper:**
  - The dose axis in Fig. 4 does not match the doses in the text.
  - Fig. 5f shows two stars where its legend prints p < 0.001.
  - By eye, the traces in Fig. S4.2 do not show the stated 50% and 10-fold differences.
