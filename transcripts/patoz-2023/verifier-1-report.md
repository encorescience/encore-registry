**A. Outcomes**

My count from the claims file is 23 claims: 22 reproduced, 1 partially reproduced, none blocked. `docs/` was not among my materials. I therefore applied "Reader, step 3" only as the claims file paraphrases it: first readings decide claims of absence, and other claims may be met under an allowed reading, one change at a time.

| Claim | My outcome | Reason |
|---|---|---|
| speed-matched-selection | reproduced | Cell 16: mean 1.125 ± 0.214 m/s, with 54 PD and 41 controls (walk 01 speed, bounds excluded). All are within tolerance. There are two controls too many (24 M/17 F against 23/16); the PD sexes match exactly. |
| table1-groups-matched | reproduced | Cell 22: p = 0.13, 0.39, 0.36 and 0.62, with all means in tolerance. |
| table1-timed-up-and-go | reproduced | Cell 24: 10.77 against 9.99, p = 0.031. Six controls have no value. |
| table1-pd-severity | reproduced | Cell 26: Hoehn-Yahr 2.19, UPDRS total 29.9 (n = 53). The motor score of 18.8 is outside tolerance, so the paper means the total. |
| updrs-speed-correlation | reproduced | Cell 28: r = 0.356, p = 0.0089, n = 53 with the total score. The motor score gives 0.279, significant but outside tolerance. |
| strides-per-subject | reproduced, rests on the turn assumption | Cell 34: 79.0 ± 15.9 per foot under O1a and 71.9 ± 15.3 under O1b, against 73 ± 14. |
| table2-shorter-stride-time | reproduced | Cell 38: 1071 against 1108 ms, p = 0.031. It is significant under every pooled variant. |
| higher-cadence | reproduced | Cell 40: 1.834 under (a) and 1.888 under (c). The match is in strides/min; in steps/min it is about 3.7, so the paper's printed unit is wrong. |
| table2-shorter-single-support | reproduced | Cell 42: 379.5 against 395.7 ms, p = 0.025, both in tolerance. It is significant in every pooled variant. |
| table2-relative-times-similar | reproduced | Cell 44: p = 0.36, 0.34 and 0.28, means in tolerance. It is fragile: with the reconstructed 39 controls, stance % gives p = 0.039. |
| table2-double-support-stance-ms-similar | reproduced | Cell 46: p = 0.71 and 0.096, means in tolerance. |
| table2-temporal-variability | **partially_reproduced** | Cell 51: 3 of 6 CVs are significant with pooled feet (O3b) and 0 of 6 with the first reading (O3a). Under O3b, O1b gives 5 of 6 (6 with p rounded) and O2b gives 2 of 6. The direction is always PD > control. |
| table2-stride-variability-similar | reproduced | Cell 53: p = 0.37 (O3a) and 0.41 (O3b), means in tolerance. |
| table3-temporal-asymmetry | reproduced | Cell 55: p = 0.008, 0.006 and 0.016 under O4a. All three are also significant under O4b and every processing variant. |
| table3-stride-symmetry-similar | reproduced, fragile | Cell 57: p = 0.084 under the deciding reading, means in tolerance. The "false contacts removed" variant gives p = 0.049 and O1b gives 0.056. |
| table4-larger-total-peak | reproduced | Cell 61: p = 0.031 over stance and 0.045 over double support, means in tolerance. |
| table4-single-foot-peaks-similar | reproduced | Cell 63: under O5a all six p ≥ 0.25, means in tolerance. Under O5b, which does not decide, time to peak 1 differs (p = 0.022). |
| table4-time-to-total-peak-similar | reproduced | Cell 65: p = 0.33 and 0.76, means in tolerance. |
| table4-weight-transfer-similar | reproduced | Cell 67: p = 0.85, 0.79, 0.72 and 0.14, means in tolerance. |
| table4-force-variability | reproduced under O3b only | Cell 69: p = 0.0009 and 0.0001 with pooled feet. Under O3a, Fz,peak1 is not significant (p = 0.41), which would be partial. |
| table5-force-asymmetry | reproduced | Cell 71: both p ≤ 0.0001 under O4a and O4b, means in tolerance under O5a. |
| fig1-fz-spm-no-difference | reproduced | Cell 75: largest \|t\| 1.41 against a critical 2.93. No variant exceeds the threshold. |
| fig2-fztot-spm-no-difference | reproduced | Cell 77: largest \|t\| 1.95 against 2.94. The largest in any variant is 2.25. |

No claim is treated as blocked. I checked the archive's file list: `SHA256SUMS.txt` has the hash the notebook pins. It lists 306 recordings, with walk 01 for 93 PD and 72 controls. The three duplicate pairs in cell 5 are byte-identical files there.

**B. Problems**

1. **[affects a conclusion] Cells 47–49: the CV reading was chosen after seeing results.** The pooled CV (O3b) is adopted because it lies closer to seven other printed CVs (11% off against 21%).
   - The notebook discloses that the choice came after the results and favours the paper.
   - It does not show that the evidence is weaker on the claims' own CVs. From cells 51, 53 and 69, I get roughly 10% off for (b) and 12% for (a) over the nine CVs.
   - Reading (a) is closer for Fz,peak front, single support %, stance % and stride time.
   - table2-temporal-variability moves from 0 to 3 of 6 on this choice, and table4-force-variability moves from partial to reproduced. Both conclusions must say so.

2. **[affects a conclusion] Interpretation of the variability claims.** Pooling both feet turns a constant left-right difference into "variability".
   - In my synthetic test, a gait with no stride-to-stride variation and a 30 ms stance asymmetry gave a stance CV of 0% under O3a and 2.1% under O3b.
   - PD is more asymmetric (cells 55 and 71), and the within-foot CVs of the temporal variables do not differ (cell 51).
   - The pooled result therefore does not by itself support "more variable from stride to stride". The conclusions should state this.

3. **[affects a conclusion] `find_turns`: only one detector was tested.**
   - The thresholds (`Z_TURN` 5, `Z_EDGE` 3, spacing 0.6) are the author's own. They are declared as an assumption, but never varied.
   - The count of significant temporal CVs depends on turn handling (3 of 6 under O1a, 5 of 6 under O1b), so the partial outcome is sensitive to it.
   - The approach itself is reasonable. In synthetic walks it found all five inserted turns, and almost none in walks without turns.
   - It removes strides because they are irregular, which could reduce the very variability being tested.

4. **[does not affect a conclusion] Cell 32: "so they are turns" is too strong.**
   - Three walks have uneven spacing.
   - The figure in cell 31 shows the start-up disturbance at 0–3 s marked as a turn. It therefore enters the turn counts and spacings in cell 30.
   - The Si spacing of about 37 m conflicts with the paper's 25 m corridor. The notebook reports this but does not explain it.

5. **[does not affect a conclusion] Cells 18–19: the "paper's 39 controls" are inferred, not known.** They come from a search of 5100 subsets against the paper's own table. The match is striking (5 of 5, next best 3), but "the paper left out SiCo14, SiCo16 and SiCo17" should read "probably". The sample is rightly kept as a variant. It gives 6 of 6 temporal CVs under O3b, so the shortfall in that claim may come partly from those controls.

6. **[does not affect a conclusion] JuPt01's file is a control's recording, and one person may appear three times in PD (cells 5–8).** Both are kept in the main analysis and tested as variants. No pooled conclusion changes.

7. **[does not affect a conclusion] Study heterogeneity is large and needs stating.** The shorter stride and single support times come from Ga and Ju. In Si, the largest PD subgroup, the sign reverses (stride +23.5 ms, p = 0.23; single support +16.5 ms, p = 0.057; cells 38 and 42). The pooled tests ignore study.

8. **[does not affect a conclusion] Missing second peaks are under-reported.** Cell 30 counts 1160 of 14,821 strides without one. It does not say that a control is lost entirely (n = 39 for peak 2 against 40 for peak 1, cell 63), or how the losses split by group.

9. **[does not affect a conclusion] Tolerances of one between-subject SD are wide.** For the temporal CVs, both O3 readings pass, so "in tolerance" cannot separate them. This follows the claims file and is not an analysis error.

10. **[does not affect a conclusion] Software version.** The notebook uses spm1d 0.5.1 and the paper used 0.4.6. I confirmed on synthetic curves that `dirn=0` is two-sided and that the t curve equals the equal-variance Student's t.

**Code checks that passed**
- On synthetic gait, `gait.py` returned the exact stride, single support, double support and stance times, and the expected SI.
- Every reported number derives from loaded data; the typed-in constants are the paper's values. Units are consistent.
- There is no training/test split, so leakage does not arise.
- I found no misreading of the paper in the claims file that changes an outcome.

**C. What I could not check**

- **`docs/protocol.md` and the archive page.** Neither was provided, so my handling of outcomes that differ between readings rests on the claims file's wording.
- **Real-data values.** I did not download recordings or re-run the notebook, so its printed outputs are taken as given.
- **Whether turn removal treats the groups equally.** A table by group of turns found, strides removed and share of recording removed would show it.
- **Sensitivity to the turn detector.** The variability and stride-symmetry tests under a few other values of `Z_TURN`, `Z_EDGE` and the spacing would show it.
- **Means and tolerances under O1b with O3b.** Cell 51 prints only differences and p-values there. The full table would show whether the 6 of 6 count with rounded p also meets the tolerances.
- **Second-peak losses.** Counts per participant and group would show whether they bias the peak 2 comparison.
