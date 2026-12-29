## A. Outcomes

The claims file has 21 claims: 20 tested and 1 blocked. The Figure 5–7 rows use the two-sided test and regression reading (a). I judged them on the 32-tap wavelet, which is the one the cited source specifies (B1). The notebook's main run uses a 16-tap wavelet. The two runs differ on two claims, marked †.

| Claim | My outcome | Reason |
|---|---|---|
| table1-sex-by-age | reproduced | chi2 = 41.2, p = 8.5e-08. All six female shares are within tolerance (cell 18). |
| table1-bmi | reproduced | 12 of 12 means are within 10%, and 18-29 is lowest in both sexes (cell 20). |
| fig2-surrogate-similarity | blocked: methods_underspecified | The paper names no subject and gives no measure of similarity. The criterion requires this outcome. |
| fig3-hr-no-age-difference | reproduced | 0 of 10 comparisons are significant. The smallest adjusted p is 0.24 (cell 28). |
| fig3-sdnn-rmssd-lower | partially_reproduced | 15 of 20 are lower with adjusted p < 0.05. The misses are women 30-39 (both indices), women 70+ (RMSSD) and men 70+ (both) (cell 30). |
| fig3-few-sex-differences | partially_reproduced | 8 of 24 differ under the deciding Bonferroni reading (a); the limit is 6. Reading (b) gives 5 of 24, which would be reproduced (cell 32). |
| table2-age-main-effect | partially_reproduced | 5 of 6 are significant. HR has p = 0.063 with type III sums of squares, against 0.021 in the paper; type II gives 0.018 (cell 34). |
| table2-sex-main-effect | reproduced | 6 of 6 fall on the paper's side; DET has p = 0.017 (cell 36). It is partial (5 of 6) with a Theiler window equal to the delay. |
| table2-no-interaction | not_reproduced | LF/HF p = 0.010, DET p = 0.038 and LAM p = 0.009 (cell 38). At least two of six are significant in every row of cell 25. |
| fig4-det-few-differences | partially_reproduced | 8 of 16 differ, the upper limit for partial. The outcome is unstable: 9 of 16 with false-neighbour criterion 10, and 3 of 16 with a Theiler window equal to the delay (B2). |
| fig4-lam-higher-older | partially_reproduced | 5 of 6 are higher. Men 50-59 have adjusted p = 0.087 (cell 42). |
| fig4-lam-higher-males | reproduced | 4 of 4 are higher, and 50-59 does not differ (p = 0.29) (cell 44). Bonferroni (b) and the 3 Hz series give partial. |
| fig5-more-nonlinear-females | reproduced | Main run: DET 67.6 vs 47.0%, LAM 46.1 vs 35.9%, p ≤ 0.0012 on all five seeds (cell 54). The 32-tap run agrees. |
| fig5-fewer-nonlinear-older † | not_reproduced (provisional) | The 32-tap run gives N (cell 50). The main run gives partial, with exactly the minimum 6 of 10 comparisons at p < 0.05 on every seed. "Reproduced" is ruled out in every run. |
| fig6-lower-bmi-nonlinear † | partially_reproduced (provisional) | The 32-tap run gives P (cell 50). The main run gives reproduced on all five seeds, with LAM p from 0.0017 to 0.018 (cell 59). |
| fig6-lower-hr-nonlinear | reproduced | HR is lower for DET and LAM, p ≤ 0.0016 on all seeds (cell 61). The 32-tap run agrees. |
| fig7-det-age | reproduced (fragile) | All five odds ratios are below 1; 70+ has p = 0.032 (cell 65). It is partial on one of five seeds, with the maximum norm, with a Theiler window equal to the delay, and under regression reading (b). |
| fig7-det-bmi-hr | partially_reproduced | HR has OR 0.96, p = 5e-9. BMI has OR 0.996, p = 0.80 (cell 67). Reading (b) gives reproduced. |
| fig7-female-sex | reproduced | OR is 2.43 for DET and 1.55 for LAM, both p ≤ 0.0013 (cell 69). |
| fig7-lam-age | partially_reproduced | Only 60-69 is significantly below 1 (OR 0.40, p = 0.018), and 40-49 is not significant (cell 71). |
| fig7-lam-bmi-hr | not_reproduced | HR is significant for LAM: OR 0.977, p = 0.0004, and p < 0.001 on all seeds (cells 63 and 73). |

**Blocked claim.** I checked the project page. The archive cannot resolve fig2, because what is missing is the subject's identity and a similarity measure, and both would have to come from the paper. No part can be scored under the criterion.

## B. Problems

1. **[affects a conclusion] Wrong wavelet in the main surrogate run** (`gwr`, module docstring, cells 46 and 50).
   - The criterion says to take the filter from Keylock's papers if they can be read. Keylock (2010) states "16 vanishing moments" and a centre frequency of 0.6774.
   - I computed the centre frequencies in PyWavelets: `sym16` (32 taps) gives 0.6774 and `sym8` (16 taps) gives 0.6667. This contradicts the author's assumption that the 16-tap filter was meant.
   - The `sym16` run should be the main one. It changes fig5-fewer-nonlinear-older from P to N and fig6-lower-bmi-nonlinear from R to P.
   - Cell 52 says which readings "change few outcomes" but does not mention this variant or these two changes.
   - The `sym16` run has one seed and no printed proportions or p-values, so I cannot tell a wavelet effect from surrogate noise.

2. **[affects a conclusion] Theiler window equal to the delay is treated only as a variant** (cells 25, 26 and 50).
   - The paper cites reference 14 for its recurrence-plot approach, and I confirmed that reference 14 states "Theiler window = τ".
   - That is stronger evidence than a toolbox default. The claims file sets the window to 1 and does not list this as an open reading, which is a gap in the claims file.
   - It would move fig4-det-few-differences to reproduced (3 of 16), and table2-sex-main-effect and fig7-det-age to partial.

3. **[affects a conclusion] fig5-fewer-nonlinear-older sits exactly on its threshold** (cell 56). Exactly 6 of 10 comparisons pass on all five seeds. The segment-rule variants and the "both duplicates left out" variant were run only for the index claims (cell 25), not for Figures 5–7, so their effect here is unknown.

4. **[affects a conclusion] The Figure 5–7 outcomes depend on test direction and input series** (cells 50 and 52).
   - One-sided tests give N for fig5-fewer-nonlinear-older in every setting. The "above" direction gives R for fig7-lam-bmi-hr with the beat series.
   - The two-sided choice is reasonable: I confirmed reference 14's wording, "two-sided α error of 0.01".
   - The 3 Hz series removes most effects. The notebook discloses both dependencies.

5. **[does not affect a conclusion] High false-positive rate for DET on a linear narrow-band process** (cell 48).
   - The notebook finds 60.5% where about 5% is expected. In my 60 simulated series, `gwr` gave 40% and plain IAAFT from the same module gave 45%.
   - The problem is therefore not specific to the wavelet step. DET "nonlinearity" may partly reflect narrow-band rhythms, so differences by age, sex or HR may not mean nonlinearity.

6. **[does not affect a conclusion, as far as shown] The segment rule can keep irregular rhythms** (`abnormal`, `segment`, cell 13).
   - It has no test for sustained irregularity. Of 200 synthetic records with random RR intervals (SD 150 ms), it kept 10.
   - Subject 0686 (male, 70+) was kept with RMSSD 281 ms and SDNN 177 ms, which suggests an arrhythmia the paper would have excluded.
   - The notebook keeps 1053 subjects against the paper's 1026, including 26 women of 70+ against 17.
   - Without the 70+ group, the DET and LAM interactions lose significance (p = 0.092 and 0.26). LF/HF stays at p = 0.017, so table2-no-interaction remains not reproduced.
   - The HR age effect (p = 0.063) could also depend on these inclusions.

7. **[does not affect a conclusion, not tested] Only one orientation of vertical lines was run for LAM** (`det_lam`). The claims file fixes this as an assumption. With a fixed number of neighbours the plot is asymmetric, and on one synthetic series LAM was 0.785 one way and 0.829 the other.

8. **[does not affect a conclusion] The 3 Hz surrogates stop at 100 IAAFT iterations, not at convergence** (`_surrogate_job`). This is disclosed, with a median spectrum error of 0.008. It affects only that reading.

9. **[does not affect a conclusion] Cell 52 overstates reference 14 on the norm.** That paper calls the Euclidean norm "probably the most common" and then reports using "the FAN norm". It does not clearly say Euclidean distance ranked the neighbours.

**Checks that passed**
- All numbers trace to loaded data, and the pinned `SHA256SUMS.txt` hash matches the live file.
- Age and sex codes match the project page, and the duplicate pairs are handled sensibly.
- MODWT reconstruction is exact to 7e-12, and surrogates keep the original values.
- Recurrence rows have the right count, and DET and LAM match a separate run-length count.
- LF/HF is close to the expected value on a two-tone signal.
- By reading the code, the rank p-values, chi-squared tests, pooled-error comparisons and grading rules follow the criteria. There is no train/test split, so leakage does not apply.
- I found no misquoted number in the claims file.

## C. What I could not check

- **Why the `sym16` run changes two claims.** Cells 54, 56, 59 and 63 repeated for `sym16` over the five seeds would settle both provisional outcomes.
- **Figures 5–7 under other selections.** The surrogate claims rerun with the segment-rule variants and with both duplicates left out would show this.
- **Whether arrhythmic recordings were kept.** ECG and RR plots for high-RMSSD subjects, starting with 0686, and Table 2 without them would show this. I did not download recordings.
- **LAM along the other axis.** A row in cell 25 and one in cell 50 with vertical lines along i at fixed j would show whether this matters.
- **Agreement with the original software.** The CRP Toolbox and Keylock's code were not available to the author or to me.
- **Values and marks shown only in Figures 3–7.** No figure images were supplied.
- **Protocol, archive notes and attempt record.** `docs/protocol.md`, `docs/archives/` and the attempt record were not in the directory. I followed your message and took claim counts from the claims file.
