# Verifier report, round 1: Lohani et al. (2022), DANDI:001172 draft

I read all executed outputs, ran `meso.py` helpers on synthetic data, and read the paper's text, its supplement and the linked code at commit c337686. I also queried the archive. I did not re-run the notebook.

The claims file has 26 claims: 21 tested and 5 treated as blocked. My outcomes for the 21 are 10 reproduced, 8 partially reproduced and 3 not reproduced.

**Reference analysis.** For the sustained-state claims I use all sessions, puffs "code", last quiet period **left out**. This is the only reading that matches Supplemental Table 1 (see B2).

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| allen-parcel-link | partially_reproduced | The mask matches under rot180 only (100% in 31 of 32 movies, best other 98.18%). One calcium movie is at 99.6%, below the 99.9% rule (B4). L-VISp is largest in 2 of 4 mice (3 needed), a left visual parcel is largest in 4 of 4, and left is above right in 4 of 4. |
| fig2a-r2-differs-across-areas | reproduced | Friedman p = 1.9e-6 (ACh) and 4.4e-6 (calcium). |
| fig2b-ap-gradient-inverted | reproduced | ACh rho = -0.716, p = 0.00012; calcium rho = +0.575, p = 0.0041. The paper has -0.871 and +0.574. |
| fig2c-face-best-predictor-ach | reproduced | p = 0.018, face highest in 4 of 4 mice. ΔR² agrees (p = 0.039). |
| fig2c-face-best-predictor-calcium | reproduced, fragile | p = 0.018, face highest in 4 of 4, but by 0.0884 to 0.0883 over wheel in grabAM07. The pooled-R² variant gives 3 of 4. |
| s7-face-onset-transients | partially_reproduced | Both are above 0 (p = 0.009 and 0.006). ACh 0.726 is within tolerance; calcium 0.918 is outside 0.69 ± 0.15. |
| s7-locomotion-onset-transients | partially_reproduced | Both are positive in every mouse. ACh 0.762 is within tolerance but p = 0.068; calcium 1.96 is outside 1.50 ± 0.11. |
| s7-ach-transients-same-across-states | reproduced | Onset type p = 0.868. This is weak evidence of absence: n = 4, and per-mouse differences run from -0.29 to +0.63%. |
| s7-calcium-transients-largest-at-locomotion | partially_reproduced | Locomotion exceeds face in 4 of 4 mice, but p = 0.084. |
| s7-ap-gradient-transients | reproduced | ACh p = 0.003 and 3.5e-5; calcium p = 0.98 and 0.66. |
| fig3c-ach-sustained-face | partially_reproduced | High exceeds low in 4 of 4 mice and both means are within tolerance. In the reference analysis p = 0.065 (criterion's LSD) and 0.076 (the paper's paired t). The notebook's main row passes only on the LSD (0.042; paired t 0.074). |
| fig3c-ach-locomotion-no-further-increase | reproduced | p = 0.23 to 0.50 across the 4-mouse variants. Low power: locomotion is higher by +0.068% on average in the main row. |
| fig3c-calcium-sustained | not_reproduced | The locomotion-above-high ordering fails in grabAM07 (0.046 against 0.125, one epoch). It is partial with 3 mice and puffs "code". The low-to-high half does hold on the paper's test (B1). |
| s7-ap-gradient-sustained | partially_reproduced | ACh rho = -0.79, p < 1e-4. Calcium rho = +0.39, p = 0.063 (main row +0.34, p = 0.11); no variant reaches 0.05. |
| fig3d-ach-frontal-above-visual | partially_reproduced | Frontal exceeds visual in 4 of 4 mice; p = 0.061 left and 0.052 both hemispheres (main row 0.071 and 0.063). It is reproduced only with 3 mice and puffs "code". |
| fig4a-ach-correlations-up-with-face | not_reproduced, unstable | 0 pairs survive with 4 mice. With 3 mice, 48 to 69 pairs survive and it is reproduced. With 100,000 permutations on the main analysis, 8 or 9 pairs survive, all motor-somatosensory (B3). |
| fig4a-ach-correlations-down-with-locomotion | reproduced | 59 to 65% of pairs are down with 4 mice, 0 up, 6 of 6 groups. grabAM07 goes the other way (+0.162). |
| fig4b-calcium-correlations-up-with-face | reproduced | 29 to 41% of pairs are up with 4 mice (25% needed), 0 down, 6 of 6 groups. |
| fig4b-calcium-correlations-down-posterior | reproduced | Reference analysis: 22 to 35 pairs down, 0 up; 23 to 38% of posterior pairs against 3 to 5% of others. |
| fig5-coupling-up-with-face | partially_reproduced | 2 to 10 of 23 parcels are up with 4 mice (12 needed), none down. With 3 mice the outcome flips between seeds. |
| fig5-coupling-down-frontal-with-locomotion | not_reproduced | No parcel survives correction in any 4-mouse run. MOs is -0.22, uncorrected p = 0.051. |
| fig3b-ecog-desynchronization | blocked: data_missing | No ECoG object in the files. |
| fig3e-scopolamine-motor-not-visual | blocked: data_missing | No drug sessions. |
| s2-ach-sensor-validation | blocked: data_missing | No slice or stimulation data. |
| s8-cholinergic-axons | blocked: data_missing | Only grabAM05 to grabAM08 are present. |
| s3-hemodynamic-correction | blocked: data_missing for the GFP/mCherry part | The ACh3.0 part looks testable (B5). |

**Archive check.** The draft has 32 assets: 16 NWB files and 16 AVI videos, for grabAM05 to grabAM08 only. The published version 0.260129.0829 lists the same 16 sessions.

## B. Problems

1. **[affects a conclusion] The claims file misreads the post hoc test (`rm_anova2.lsd`, cells 38, 40, 42).**
   - The criterion uses Fisher's LSD with the pooled state-by-mouse error. The paper's `SustainedStatesAmplitudes.m` runs plain paired t-tests, and the Methods elsewhere say "protected paired t-tests".
   - The paper's own numbers rule out the pooled version. Its calcium means with F(2,10) = 9.251 give a pooled p of about 0.25 for low against high, where the paper reports 0.020.
   - For ACh low against high, no 4-mouse variant passes the paired t (0.058 to 0.082), so "reproduced" rests on the pooled formula.
   - For calcium, the main LSD p = 0.547 hides a paired p of 0.012. It should not be read as "no effect of face movement". The outcome itself does not change.
   - The notebook prints the paired values and says the code uses them, but its outcome column ignores them.

2. **[affects a conclusion] The main reading of the last quiet period contradicts the paper's table (cells 35, 71, `sustained_states`).**
   - Supplemental Table 1 gives grabAM05 epochs of 3, 3, 3. Leaving the period out gives 3, 3, 3; the notebook's main reading gives 4, 3, 3.
   - Durations match in 10 of 10 sessions when it is left out, and in 8 of 10 when it is kept.
   - Under the matching reading, ACh LSD p goes from 0.042 to 0.065, so `fig3c-ach-sustained-face` drops to partial even on the criterion's own test.
   - Across the 24 variants, that claim is "reproduced" in 2 of 12 with 4 mice and 9 of 12 with 3 mice.

3. **[affects a conclusion] One epoch from grabAM07 decides several outcomes (cells 0, 36, 50).**
   - Including 11262019 departs from the claims file. I think it is reasonable: the puff table now exists, and the paper's table lists the session with 27.90 s.
   - That mouse still gets a quarter of the weight from one epoch per state. Its inclusion changes `fig3c-calcium-sustained`, `fig3d` and `fig4a-up`.
   - `fig4a-up` also depends on the permutation floor: at least 16 of 253 pairs must reach 1/10,000 before any passes. Its conclusion should say it is undecided by these data, not that the effect is absent.

4. **[does not affect a conclusion] The mask rule was relaxed after the fact (cell 8).** The criterion asks for a match in the blue and green movies of every session. One movie fails (grabAM08 11232019-spont, calcium, 99.6%). The notebook adds a union-of-movies count that gives 16 of 16. The missing pixels are in right-hemisphere parcels, which the main analyses do not use. A strict reading would make the link claim not reproduced, so the relaxation must be stated.

5. **[affects a conclusion] `s3-hemodynamic-correction` is not fully blocked (cells 0, 65).**
   - The files hold raw ACh, calcium and 395 nm control movies plus 100% contrast gratings in all 4 mice.
   - Supplemental Table 2 (Fig. S3h, S3k) reports exactly this ACh3.0/jRCaMP1b comparison: uncorrected, pixel-wise and spatial.
   - "The claims file sets no criterion" is a gap in the claims file, not missing data.

6. **[does not affect a conclusion] The claims file says the paper does not state which onsets show the transient gradient.** Supplemental Table 2 does: face -0.660 and 0.010; locomotion -0.768 and 0.029 (ACh, calcium). The notebook's values agree.

7. **[does not affect a conclusion] Tolerances are the paper's SEM over 6 mice, applied to 4.** Sessions are also missing: grabAM06 lacks one with 4 matched epochs (24.8 s), and grabAM08 lacks two. Misses in magnitude are weak evidence against the paper.

8. **[does not affect a conclusion] An unexplained 1.0 s boundary difference** between WheelActivation and the ported change-point method in two sessions (cell 5). The notebook discloses it.

**Checks that passed**
- `rm_anova2` agrees with statsmodels, and `fdr_by` with scipy.
- The permutation test gives 5.3% false positives under the null with 10, 2, 1 and 13 epochs.
- `ridge_cv_r2` recovers known R² and standardises on training data only, so I found no leakage.
- State extraction, matching, cross-correlation and the p-value floor follow the MATLAB code.
- Onsets per mouse equal Supplemental Table 1 for the sessions held: face 31, 25, 16, 30; locomotion 17, 39, 68, 25.
- Numbers derive from loaded data. The only typed-in values are the paper's, and they are labelled.

## C. What I could not check

- **Regression against the paper, mouse by mouse.** `meso.py` defines `FIG2_MAT`, but the notebook never uses it. I loaded that file: its first four rows are close to the notebook (ACh full model 0.166, 0.278, 0.126, 0.142 against 0.182, 0.240, 0.140, 0.140). The paper's calcium face-over-wheel margin in the third row is also tiny (0.0783 against 0.0781). A printed comparison would settle this.
- **Which pairs change in Figure 4.** Only counts are printed. A list or matrix of significant pairs, set against Supplemental Table 3, would allow a check of location.
- **How much grabAM07 11262019 drives the permutation results.** A leave-one-mouse-out table would show whether the other mice matter as much.
- **The two 1.0 s wheel differences.** Printing the affected epochs would show whether they touch any matched epoch or onset.
- **The raw-to-ΔF/F frame offset of 499.** The notebook shows that the timestamps are self-consistent and that the visual response peaks at zero shift in 0.5 s steps. A finer shift scan would bound the error more tightly.
