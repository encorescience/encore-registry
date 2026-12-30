`claims/cavanagh-2021.yaml` is **ready** for an attempt. The new `checks` entry has `ready: true`, and nothing was committed.

**Checker**
- **With the supplement:** `41 claims, 40 quotes, 88 statistical values, 0 problems`. I extracted the supplement's text from the `.docx` to a temporary file for this.
- **Main text only (the command you gave):** `5 problems`, exit code 1. All five are quotes that appear only in the supplement: `plt-human-punishment-theta`, `plt-mouse-punishment-theta-sex`, `plt-mouse-accuracy-theta-correlation`, `plt-mouse-accuracy-delta-correlation` and `srt-mouse-hit-rate-duration`.

**Changes by claim**
- **`cpt-mouse-behavior-no-sex-effect` (added):** the Results state that sex had no effect on mouse 5C-CPT behaviour, with ten tests in Table 2, and no claim covered it.
- **`srt-mouse-hit-rate-duration`:**
  - Figure S1 shows six stages, so the five-stage reading is gone.
  - The direction is now "both 2 s stages below 20 s", because the figure shows no fall from 20 to 8 s.
  - The case where neither sex effect holds now has an outcome.
- **`plt-mouse-eeg-cohort-above-chance`:** t(13) means 14 mice, which matches the punishment analysis (14) and not the reward analysis (13). Both cohorts are now named as readings.
- **`plt-mouse-cohort2-accuracy`:** "well above chance" is now "above chance".
- **`prbt-mouse-alpha-breakpoint-groups`:** the criterion now says that reading "alpha power" as the alpha difference is an interpretation.
- **Opening comment:**
  - It now lists Figure S1 as read, the mouse PLT design and the 14 punishment mice.
  - The notes on the frequency grid and on Figures S3G and S3H are corrected.
  - Four more inconsistencies in the paper are listed. One is F(1,9) = 19.03 printed with p < 0.001, where that F gives about 0.002.

**Still open**
- **Figures 2 to 4:** there is no PDF, so I checked these citations against the legends and text only.
- **Matlab code:** it is deposited with the dataset and was not read. It may settle the open EEG details (E1 to E6), the bias formula, the d prime correction and the time-lock for nontarget trials.
- **PLT accuracy F values (Table 2):** the paper does not say which two probability conditions, or which test against chance, they come from.
- **"rho":** the paper never names the correlation. The file assumes Spearman's.
- **Other pre-training measures in the supplement:** they have no claims, as I judged them not to be main findings.
