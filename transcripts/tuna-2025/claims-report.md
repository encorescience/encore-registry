I wrote `claims/tuna-2025.yaml` with 56 claims. The quote checker reports 0 problems, and nothing was committed.

**Text read**
- I read the version of record: main text, Methods, Supplementary Results with Figures S1 to S4, and the additional-files description. I opened Figures 1 to 6 and S1 to S4 for axes, blocks and markers.
- I read the paper's code (marenlab repository, commit 87cc6d2) and pMAT, which the Methods use for dF/F (commit 320c349).
- Of the dataset, I read only the archive title, description and summary.

**Counts**

| Item | Claims |
|---|---|
| Total | 56 (5 human fMRI, 22 rat photometry, 29 rat single-unit) |
| With a quote | 55 |
| Marked `inferred` (Figure 3O, P, read from "ns" markers) | 1 |
| With statistics | 48 |
| With a criterion | 56 |
| With expected values | 13 |

**Details the paper leaves open, with the readings named**
- **Cued extinction day:** the first day (best supported, by a variable name in the code), the second, or early trials from day 1 and late trials from day 2.
- **Freezing bouts, photometry rats:** stored bouts or scores, or the code's rule (5% movement, at least 1 s). Bouts are either all used or only those of 2 s or more.
- **CS- and US-evoked calcium:** the baseline is 2 s before the event, 5 s before the CS, or pMAT's median and MAD. The measure is the peak or the mean over 2 s.
- **Unit z-scores:** the baseline is 5 s before each CS, the first 180 s, or all CS-free time. The z-score is taken before or after averaging trials.
- **Firing around freezing termination:** the baseline is the second before freezing starts (Methods) or the window's own first second (code and Figure 6A).
- **"Peak" firing, freezing against non-freezing:** maximum against minimum, largest magnitude, or maximum in both. The figures imply the first, which favors the claimed direction by construction, so the file asks for epoch means as well.
- **Onset of calcium rise (Figure 3N):** three smoothing choices.
- **Smaller points:**
  - what several t and Wilcoxon tests compare
  - whether unit peaks are taken before or after averaging within rats
  - the maximum used to normalize CS and US responses
  - the trials averaged for extinction training freezing
  - the habituation period used in Figure 3A
  - how transitions near CS edges are assigned

**Missing or inconsistent in the paper**
- **Source data:** the Supplementary Data xlsx was not under `paper/`, and I did not read it. No claim needs it, but it could settle some readings.
- **Human fMRI:** available on request only, and the dandiset's description names only rat recordings.
- **Code gaps:** there is no code for unit z-scores, CS-evoked peaks, the third derivative, the fMRI analysis or the statistics.
- **Excluded rats:** the rats left out of the conditioning, Figure 3D, Figure 3N and Figure S2 analyses are not named.
- **Degrees of freedom that do not fit the stated design:** F10,40 (retrieval freezing), F4,59 (stimulus by trials) and t7 with n = 9 (Figure 3N). They are recorded as printed.
- **Signal power (Figure 3Q):** no result is stated for it, so it has no claim.
