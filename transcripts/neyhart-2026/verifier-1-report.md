**Verification report: Neyhart et al. 2026 on DANDI:001865 (round 1)**

The claims file has 31 claims. I checked the blocked ones against the archive API (asset keywords, ages and session descriptions for all 245 assets; titles, paths and keywords for DANDI:001176). I tested `ne.find_runs`, `ne.correct`, `ne.cnmf_like`/`oasis_ar1` and `ne.wiener_deconvolve` on synthetic inputs.

### A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| supp1a-uncorrected-run-dip | reproduced | Cell 23: post-onset dip clear of the SEM band (min −0.0153 at 2.7 s, n=981) and an SEM-clear rise after offset. It holds with the raw-speed run rule too (cell 84). |
| supp1a-uncorrected-dilation | reproduced | Cell 25: rise then a larger fall at k=140 and k=70 under most readings. It fails only at k=280 in the header's window. |
| supp1b-artifact-depth | reproduced | Cell 27: reading (b) holds (500 µm dip 0.0349 against 0.0090 at 100 µm); reading (a) fails at 100→200 µm. Weak base: one mouse, 16 distinct runs (paper 44). |
| supp1c-static-fluorophores | reproduced | Cell 29: SEM-clear onset dip in GFP, mApple and NE-mut, and the mean dilation pattern holds. The small rise is not SEM-clear for mApple or NE-mut (problem 9). |
| supp1c-artifact-wavelength | reproduced | Cell 31: dips GFP 0.048 and NE-mut 0.051, both above mApple 0.007. |
| supp1d-ach-artifact-small | partially_reproduced | Cell 74 (DANDI:001176): uncorrected GRAB-ACh and rACh rise at run onset, SEM-clear. The ACh-mut half is blocked (data_missing). The archive confirms no ACh-mut assets in 001176. |
| supp1e-mapple-undercorrection | not_reproduced | Cell 33: (a) the mApple-corrected GRAB-NE does not dip in either regression direction; (b) the mApple dip (0.0072) is larger than the GRAB-NE dip (0.0036). |
| fig1d-corrected-run | partially_reproduced | Cell 35: corrected NE rises, and rNE and NE-mut show run-locked deflections. The return to baseline fails in both directions (+0.0118 ± 0.0037; +0.0186 ± 0.0056 at 20 s). |
| fig1e-corrected-dilation | reproduced | Cell 37: SEM-clear rise in both directions and both quiescence readings at k=140 and k=70. At k=280 there are only 6 dilations. |
| fig2a-regions | not_reproduced | Cell 39: return to baseline fails in all three regions in both directions. The criterion's partial outcome needs the full test to hold in two regions. |
| fig2b-run-duration-scaling | partially_reproduced | Cell 41, peak reading (a): medians rise, 4 of 5 pairs significant (Q2–Q3 not), and Q3–Q4 is significant where the paper's is not. Reading (b): 0 of 5. With raw speed: 2 of 5, so not partial (cell 84). |
| supp2a-scaling-in-uncorrected | not_reproduced | Cell 43: under (a), NE-mut also rises monotonically (Q1–Q4 p=5.9e-5). Under (b), uncorrected rNE is not monotonic. No reading satisfies both halves. |
| fig2c-dilation-scaling | partially_reproduced | Cells 45–46: partial only at k=70 (Q1–Q2 or Q2–Q3 significant); not reproduced at the notebook's own scale, k=140. It depends on an assumed pupil scale (problem 3). |
| supp2b-nemut-no-dilation-scaling | not_reproduced | Cell 48: NE-mut Q1–Q4 is significant with Q4 > Q1 in 7 of 8 combinations of reading and scale. |
| fig2d-sustained-after-offset | partially_reproduced | Cell 50: holds only for quiet-after runs, mean dF/F and sensor-on-control (0.0036→0.0272). The half-decay measure fails in every combination, and so does the other regression direction. |
| fig3b-hemodynamic-model-performance | blocked (metadata_insufficient) | Held-out recordings are not marked (all asset metadata checked), and the intensity-bin traces are absent: 350 series in total, two per dual file. Pooled deposited predictions fall within every tolerance in the paper's order (model3 0.668 > model1 0.629 > model2 0.569 > model0 0.546), but they mix training and test data. |
| fig3c-model-correction-run | reproduced | Cell 54, sensor-on-control: the dip is removed and corrected NE stays above 0 over 0–10 s. Control-on-sensor: above baseline at only 91% of samples. With raw speed it fails (cell 84). |
| fig3d-model-correction-dilation | reproduced | Cell 56: SEM-clear rise in every combination. |
| fig4c-axon-ne-run | partially_reproduced | Cell 58: both traces rise and NE declines after offset. The axon trace is below baseline at offset (−0.009) and falls to −0.068, so it does not return toward baseline. |
| fig4c-ne-lags-axons | reproduced | Cell 60: NE later under (a) (0.80 against 0.00 s) and (b). The axon latency in (b) is censored at −2 s (problem 10). |
| fig4d-offset-decay | partially_reproduced | Cell 62: NE tau 3.1–4.5 s against axon 0.7–0.8 s with a free offset. None is within ±0.05 s. Axon fits without an offset hit the 200 s bound. |
| fig4e-peak-timing | partially_reproduced | Cell 64: NE later, p=4.1e-11. Medians are axon 25.3% (expected 1.1 ± 1) and NE 64.5% (45.4 ± 4.54). Read strictly, the criterion gives not_reproduced. |
| fig4e-peak-timing-by-duration | reproduced | Cell 66: NE medians rise each quartile (1.48→7.82 s); the axon is below NE in each quartile and rises less. Holds in both directions. |
| fig4f-dilation-axon-phasic | reproduced | Cell 68: both rise. NE FWHM is 2.0 s (capped by the window) or 9.95 s, against 0.55–0.60 s for the axon. |
| supp5b-deconvolved-peak-timing | not_reproduced (as run) | Cell 78: NE median is below the axon's (40–42% against 52.3%) or not significant at λ=1. The axon deconvolution is mis-specified (problem 1), so this result should not stand. |
| supp5c-deconvolved-dilation | reproduced (as run) | Cell 80: criterion met in all variants. Same axon deconvolution problem. An axon FWHM of 0.10 s is impossible after a 1 Hz low-pass unless the response peaks before onset, so the width comparison is truncated. |
| supp5d-deconvolved-fast-clearance | partially_reproduced | Cell 82: with T_off assigned by area (the paper's assignment), deconvolved tau is mostly shorter than raw but never ≤0.45 s. Values ≤0.45 s appear only with swapped T_off. |
| fig5b-behavior-model-performance | blocked (other) | Not attempted. The criterion's reading retrains on random splits, which needs no held-out marks, and the inputs are in the files. The notebook's stated reason does not apply. |
| fig5cd-behavior-model-triggered | blocked (other) | Depends on retraining for fig5b, which was not attempted. |
| fig5e-aged-cohort | partially_reproduced | Cell 70, 12-month cohort: median r 0.323 (0.33 ± 0.033) and RMSE 1.591 (1.58 ± 0.158), both within tolerance. The 20-month half is data_missing: all 24 aged assets are keyworded "12 mo", ages 335–457 days. |
| supp6-corrected-ne-model | blocked (other) | Training was not attempted, though the targets (recorded or predicted NE-mut) are present. The aged part cannot be done: no 20-month data and no NE-mut predictions in the aged files. |

### B. Problems

1. **[affects a conclusion] Axon deconvolution (`ne.cnmf_like`, cell 76).**
   - It deconvolves the preprocessed trace, which is already low-passed at 1 Hz. The Methods deconvolve first and then low-pass.
   - It uses OASIS with no sparsity or noise constraint. The claims file names the CaImAn defaults.
   - The estimated AR(1) coefficients (0.96–0.999) come from the low-pass filter, not from GCaMP kinetics. On a synthetic GCaMP8s-like trace the true value is 0.846; it is estimated as 0.838 from the raw trace and 0.971 after the 1 Hz low-pass. The deconvolved output's correlation with the true events falls from 0.98 to 0.76, below the input's 0.80.
   - On the real data the deconvolved axon median peak moves from 25% to 52.3%, which is what noise would give.
   - This undermines supp5b and supp5c.
2. **[affects a conclusion] Run definition (`RUN_MEDIAN_S`=5 s plus 1 Hz low-pass, cell 19).**
   - This is the author's own choice, picked to match the fig2b quartile edges, so the edge agreement in fig2b is by construction.
   - The 5 s median filter deletes runs shorter than about 2.5 s: a synthetic 1.5 s run vanished. This conflicts with the paper's fig4e Q1 edge of 2.60 s (the notebook gets 3.6 s).
   - fig2b and fig3c change outcome under the raw-speed rule (cell 84). The raw-speed variant was not run for fig1d, fig2a, fig2d, supp2a or fig4c.
3. **[affects a conclusion] Pupil scale `PX_PER_MM`=140 (cell 21).**
   - Tuned so one median matches the paper's.
   - It yields 4 to 10 times fewer dilations than the paper (369 against 3,787; 4,758 against 18,382). k=70 is closer.
   - fig2c goes from not_reproduced to partially_reproduced between k=140 and k=70.
   - The 1 Hz low-pass of the pupil radius is also an assumption.
4. **[affects a conclusion] Deconvolution settings (cells 75–82).**
   - The swapped T_off variant rests on file labels (V1 is labelled rNE1.0, SS/MO rNE0.3) that contradict the paper, whose mouse counts per area match the by-area assignment. Only the swapped variant gives tau ≤0.45 s in supp5d.
   - The λ grid (0.01, 0.1, 1) was not centred on the value that minimizes ringing, as the criterion asks.
5. **[affects a conclusion] Block reasons (cells 0, 51, 71).**
   - fig5b, fig5cd and supp6 are blocked as "held-out not marked", but the criterion's reading is to retrain, and the data are present.
   - For fig3b the notebook never states that the intensity-bin traces are missing, which is the real obstacle to retraining the binned and full models. The rNE-only and rNE+behavior models could have been retrained.
6. **[affects a conclusion] Offset selection in fig1d and fig2a (cells 35, 39).** Offset traces include runs followed by more running within 20 s. "Return to baseline" was tested under this selection only, not also under the Figure 4D quiet-after selection, which is an open detail that can change the outcome.
7. **[affects a conclusion] Peak reading (a) in fig2b and supp2a (cells 41, 43).** The onset-to-offset maximum grows with window length: NE-mut "scales" significantly under it. The fig2b partial outcome rests on this reading. This is the claims file's reading, reported here, not corrected.
8. **[does not affect a conclusion] Stale status table (cell 0).** It says supp1d and supp5b/c/d are "blocked, not attempted", but cells 73–82 test them.
9. **[does not affect a conclusion] Dilation pattern in supp1c (`rise_then_fall`, cell 25).** It judges the mean only. Reading (b) is nearly vacuous because traces are baselined to the pre-window mean. The mApple and NE-mut rises are not SEM-clear.
10. **[does not affect a conclusion] 2-SEM latency (`lat_2sem`, cell 60).** It compares traces with different baselines. The axon crosses at the earliest searched sample (−2 s), but the order still holds.
11. **[does not affect a conclusion] supp1b pooling (cell 27).** Same-depth fields of one file count each run three times (34 "runs" from 16), and the clock of the depth files was not established (cell 5: −0.0045 ± 0.0037).
12. **[does not affect a conclusion] `fit_tau` (cell 62).** Bound hits (200 s) are not flagged, and they dominate the per-run mean taus (about 49 s).
13. **[does not affect a conclusion] Correction betas (cell 35).** Some scans have betas of −0.93, −0.10 and 7.13; they were not inspected.
14. **[does not affect a conclusion] fig5e RMSE (cell 70).** Two versions are reported (unscaled 1.59, z-scored prediction 1.16). The unscaled one is defensible but was not fixed in advance.
15. **Places where the claims file misreads the paper (reported, not corrected).**
    - supp1e reading (b) compares mApple with the net GRAB-NE dip, which includes the NE rise, so it does not measure sensitivity to the artifact.
    - The "control on sensor" regression reading followed by subtracting beta times the control is dimensionally inconsistent. On synthetic data it recovers NE at r=0.49, against 0.999 for the other direction.

### C. What I could not check, and the output that would settle it

- **Treadmill units (cm/s) and pupil units:** the unit attributes of `treadmill_velocity` would settle the speed units; for the pupil, only cell 10 shows the unit, from one file.
- **What the dual files' `predicted_NE` is** (raw-NE or corrected-NE model): the correlation of `predicted_NE` with corrected NE against raw rNE in the dual files.
- **Which deposited model is the full one:** this rests on the fit order alone; per-model scores in the legacy scans would add evidence.
- **Return to baseline in fig1d and fig2a:** a rerun with `require_quiet_after=20`.
- **Run-rule dependence:** the raw-speed variant for every run-based claim.
- **Pupil-scale dependence:** k=70 for supp1c and fig4f.
- **Deconvolution claims:** axon deconvolution of the raw, unfiltered axon fluorescence with CaImAn `constrained_foopsi` at its defaults; a per-scan λ chosen to minimize ringing; and the mean deconvolved traces.
- **Clocks:** per-session clock checks for the mApple and depth files.
- **Figure values:** values printed only in the main-figure PDF, which is not under `paper/`.
