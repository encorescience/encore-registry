I wrote `claims/valerio-2024.yaml` with 46 claims. It passes the schema, but the quote checker reports 10 quotes as not found when run on the stored text. The quotes are word for word; the cause is a checker bug, described below. Nothing was committed.

**Text read**
- I read the version of record (Europe PMC JATS, PMC10776000): main text, legends and Methods. I also read the supplement (Figures S1 to S7, Table S1), with some pages as images.
- The paper links no analysis code of its own. I read the one toolbox it links, CSDplotter at commit `ea083be8`, and it settles no open choice.
- I read the Dryad title and description. The description includes a column guide by figure panel, but I opened no file and saw no values.

**Claims**

| Claims | Quotes | Inferred | Statistics | Expected values | Criteria |
|---|---|---|---|---|---|
| 46 | 44 | 2 (Table S1 coefficients) | 31 | 5 | 46 |

**Quote checker**
- `tools/claims_check.py` reads "(<P20), whereas … P >" as one markup tag and drops 6,790 characters of the Results.
- With that single "<" escaped in a temporary copy, the unmodified checker finds all 44 quotes and 93 statistical values, with 0 problems.
- I kept the quotes and left the tool alone; the file header explains this. The second reader will see the same 10 reports.

**Left open, with the readings named**
- **CSI from spikes:** standards averaged within each sequence, or over all 825.
- **Holm-Sidak family:** all pairs, or only the pairs the claim names.
- **Bandwidth unit:** octaves or kHz.
- **SI summary (S2A):** median or mean.
- **BF distance (S3C):** from each deviant, or from the nearer one.
- **Adaptation speed (2A):** size of the early decrease, or the fitted time constant.
- **Steady-state gap (2A):** averaged over ages, or at each age.
- **Exponential fits (S4):** units or tones resampled.
- **Figures 2C and 2D:** what counts as an increase (2C), which test shows no change (2D), and the order of averaging (both).
- **Layer ANOVA (5D):** six groups or four ages; for exposure effects, t test or Holm-Sidak.
- **Cell types (5F, 5G):** P50 against every younger age, or against P40 only.
- **"Younger control mice" (4E):** P40, or P20 to P40 pooled.
- **Optogenetics:** SI above 0 in light off only or in both conditions (6C); the test behind "not significant" (ΔCSI: ANOVA or Pearson); the rate window (S6B: 0 to 60 ms or the 400 ms light periods).
- **Movement (S7):** tones or sessions as the unit; the ear's windows are assumed for pupil and snout.
- **No reading possible from the text:** the "significant response" test, the spontaneous activity window, the high-pass cutoff for ear movement, and the exponential fit's bounds and starting values.

**Conflicts within the paper, flagged in the file**
- The text says CSI does not correlate with spontaneous activity, bandwidth or threshold, but Table S1 has significant correlations for each. Data matching the table would therefore give "not reproduced" for those three claims.
- Five Table S1 rows disagree with themselves, notably A1 P50 bandwidth and oddball-exposed A1 bandwidth.
- The printed df do not match the unit counts in Figures 1I (P20), 5D (input layer), 5G and 6D.
- Figure 4C prints "n.s., P < 0.05". The age pairs in the Figure 4H legend conflict with Figures 1H and 4E.

**Missing from the paper**
- No main-text PDF was supplied, so I did not see the main figures. The legends do not say which pairs carry the marks in Figures 1I, 5D, 5F and 5G.
- Figure S3D is cited in the Methods but is not in the supplement.
- No r² values are printed for the fits, and no data are shown for pupil or snout.
