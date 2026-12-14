**A. Outcomes** (54 claims in the claims file. My tally: 4 reproduced, 3 partially reproduced, 41 not reproduced, 6 blocked)

| Claim | Outcome | Reason |
|---|---|---|
| fig1e-bli-follows-inhaled-o2 | not_reproduced | BLI +103.7 / +51.5 / −21.7%, all three outside tolerance. The 10–30 and 30–40 Tukey pairs are not significant (reproduce cell 11). Only 5 of the paper's 9 trials are in the dataset. |
| fig1e-electrode-po2 | not_reproduced | +45.8 (out), +19.6 (in), −3.7 mmHg (out). This rests on an electrode/camera alignment that was never checked (problem 2). |
| fig1f-bli-linear-in-po2 | not_reproduced | r² 0.711 over 15 points; the band is 0.738–0.902. |
| figs3b-onset-no-lag | not_reproduced | At the 40% step the electrode onset is later under both readings (p = 0.042 and 0.043). The 30% and 10% tests are broken (problem 3), and the 40% result could come from a clock offset (problem 2). |
| figs3d-bli-peaks-earlier-on-increase | reproduced | Electrode later by 29.4 s (p = 0.0004) at 40% and 24.8 s (p = 0.006) at 30%; at 10%, p = 0.59. This is on 5 trials, and the electrode peaks fall at 54–59 s, the end of the window. |
| figs4-ph-unchanged-by-o2 | blocked (data_missing) | All 87 assets are imaging NWB files (checked on the API). There is no photometry. |
| fig1i-whisker-raises-bli-awake | blocked (metadata_insufficient) | Puff times exist in only 1 of 16 files; the other 15 were given assumed onsets. The notebook's own check (cell 20) shows no response at those onsets in 3–4 of 8 awake mice, so a failure cannot be told apart from a wrong clock. As run: 4/8 mice under reading (a), 7/8 under (b). |
| figs5-bli-matches-electrode-whisker | blocked (data_missing) | The notebook does not address it. I found no whisker recording with an electrode. One unexamined candidate: nm190910-01001, an electrode session of 684 frames with no O2 steps (pO2 range 9.7 mmHg). |
| figs6-hyperemia-larger-awake | blocked (metadata_insufficient) | Time to peak depends directly on the assumed onsets, the same problem as fig1i. As run: KX minus awake 0.88 s against an expected 5.125 ± 0.718 s. |
| fig2i-pockets-per-recording | not_reproduced | 499 or 380 pockets per recording; 329–475 per mm² under the other normalizations; expected 200 ± 22. |
| fig2jk-density-and-coverage | not_reproduced | 2.65–3.82 pockets per mm² and 0.90–0.94% covered. The Methods active area is wrong (problem 1), and fixing it could change both numbers. |
| fig2lm-size-and-duration | not_reproduced | Size 1883 µm² is in tolerance (code reading); duration 9.3 s is not (expected 48.2). Duration reading D7(b) was not run. |
| fig2n-amplitude | not_reproduced | Mean decrease 2.9–6.7% against 27.2%. |
| fig2op-diameter-and-shape | not_reproduced | Diameter 45.95 µm is in tolerance; circularity 0.661 is not (needs ≥0.716). A perimeter bias could account for the gap (problem 7). |
| fig2qrs-recurring-regions | not_reproduced | ROIs per recording 70.2 (in), but pockets per ROI 7.11 or 4.46 and 0.359 or 0.233 per ROI per minute (out). |
| figs8a-pockets-as-deep-as-hypoxia | not_reproduced | The 10% O2 change is 21.7% (tolerance 29.2 ± 2.9), and the t test gives p = 0.0007–0.004. |
| figs8b-hypoxic-threshold | not_reproduced | Prediction −21.4% is in tolerance, but r² is 0.004 against 0.4 (n = 5). |
| figs9-no-pockets-in-mneongreen | partially_reproduced | Reading (a) holds under Methods detection (ratio 0.03) and fails under code detection (0.14). Reading (b) was not run. There is a pixel-size confound (problem 8). |
| figs10-closer-to-venules | not_reproduced | 63.0 / 98.2 µm against 28.1 / 48.0 µm; venules closer at p < 1e-80. Image registration was assumed (problem 9). |
| figs11-low-hemoglobin-events | not_reproduced | 0.07–0.27 events per mm² per s, 5.5–6.3 s, 5947–6200 µm², all out of tolerance. |
| fig3d-hypercapnia-raises-po2 | reproduced | Increase 17.9 points (band 16.6–20.2), both post hocs p ≈ 0, after-period 101.0. |
| fig3e-hypercapnia-fewer-pockets | partially_reproduced | In every reading the count falls during CO2 and recovers, with both post hocs p < 0.05. The four values are never all in tolerance (code/area reading: before 4.18 and after 4.45 in; during 1.53 and 63.5% reduction out). |
| fig3f-hypercapnia-less-area | not_reproduced | The 56.4% reduction is in tolerance; before 0.39% and during 0.17% are not. |
| fig3g-hypercapnia-amplitude | reproduced | Code reading, minimum amplitude: 3.86 points smaller during CO2, and after (5.62) is below before (6.22). This is fragile (problem 10). |
| fig3h-hypercapnia-shorter | not_reproduced | Shorter by 1.1 or 3.5 s against 17 s. |
| fig3i-hypercapnia-smaller | not_reproduced | Size change −23.7% or +39.2% against −65%. |
| figs12-ph-falls-in-hypercapnia | blocked (data_missing) | No photometry files in the archive. |
| figs13c-isoflurane-fewer-pockets | not_reproduced | The 69.4% reduction is in tolerance, but 1.51 and 0.46 per mm² are not. Four of the 7 isoflurane files give 0–6 events under Methods detection. |
| figs13d-isoflurane-less-area | not_reproduced | 0.418 points; 74.9% or 52.7% relative. Neither expected value is met. |
| figs13e-isoflurane-amplitude | not_reproduced | Differences of 2.8–3.8 points (43–60% relative) against 21. |
| figs13f-isoflurane-shorter | not_reproduced | 0.0 or 0.1 s against 15 s. |
| figs13g-isoflurane-smaller | not_reproduced | 37% or 28% against 13%. |
| figs14d-hyperoxia-raises-po2 | not_reproduced | 43.6 against 55 ± 5.5. Readings (a) and (b) give the same number once the trace is normalized to the 20% period. |
| figs14e-hyperoxia-few-fewer | not_reproduced | 0.10–1.34 per mm²; reduction 59–66% against 11%, so far larger than claimed. |
| figs14f-hyperoxia-amplitude | not_reproduced | 2.2–4.2 points against 15.9. |
| figs14g-hyperoxia-shorter | not_reproduced | 7.4 / 6.0 s or 9.1 / 7.1 s against 41.5 / 28.5 s. |
| figs14h-hyperoxia-larger | not_reproduced | +0.5% or +28.9% against +13%. |
| fig3n-microspheres-fewer-pockets | not_reproduced | Control 2.65–3.82, microspheres 0.61–1.80 per mm²; expected 8.2 and 5.9. |
| fig3o-microspheres-more-area | not_reproduced | +19% or +4% against +146%. |
| fig3p-microspheres-amplitude-unchanged | not_reproduced | This is a claim of absence, and the LME finds a difference (p = 0.0002–0.005). |
| fig3-microspheres-shorter | not_reproduced | −0.5 or 0.1 s against 11 s. |
| fig3-microspheres-larger | not_reproduced | +344% or +358% against 445 ± 44.5%. |
| fig3tx-microsphere-triggers-dip | blocked (other: not attempted) | The notebook gives no output. All 5 microsphere files hold both a 580 nm microsphere series and a BLI series, so the claim is testable. |
| fig4d-awake-fewer-than-kx | not_reproduced | Only the code/kappa reading lands in tolerance (18.3%), and there the KX–awake post hoc gives p = 0.094. |
| fig4h-awake-shorter-than-kx | not_reproduced | Shorter by 1.8 or 2.7 s against 8 s. The amplitude post hoc gives p = 0.015 (Methods) or 0.36 (code). |
| fig4j-awake-larger-than-kx | not_reproduced | +34.9% or +63.7% against +41 ± 4.1%. |
| fig4dg-running-fewer-and-less-area | not_reproduced | No value in tolerance, and the awake–running post hocs give p = 0.25–0.61. |
| fig4h-running-shorter | not_reproduced | 0.8 or 0.2 s against 7 s. |
| fig4i-running-lower-amplitude | not_reproduced | 0.55–1.04 points, or 7.5–20.6% relative; neither reading reaches 10.4 ± 1.04. |
| fig4j-running-smaller | not_reproduced | 9.2% or 21.2% against 26 ± 2.6%. |
| fig4k-recurrence-unchanged | partially_reproduced | Pockets per ROI per minute: group p = 0.26 under code detection, p = 0.0003 under Methods (main) detection. |
| fig4m-burden-lower-when-running | reproduced | Methods reading: 51.0% (minimum amplitude) and 54.6% (mean amplitude) against 52 ± 5.2%. The code reading gives 26% and 36%, and the parts of the burden do not match the paper (problem 11). |
| figs15-whisker-stimulation-fewer-pockets | not_reproduced | The 20–29 s bin falls 27.8% or 56.4% (p < 0.05) against 35 ± 3.5%. |
| figs15-stimulation-like-running | not_reproduced | This is a claim of absence; amplitude (p < 1e-6) and size (p ≈ 0.04) differ under both readings. |

**B. Problems**

1. [affects a conclusion] `hypoxia.active_area` is called on the detrended stack in `analyse`. A per-pixel polynomial fit removes each pixel's mean, so every pixel sits above the frame mean about half the time and the 25% rule keeps everything. The real data show this: the Methods active area equals the full field in every recording (for example 1.448 mm² = 1203.2² µm², pockets cell 1). A synthetic test confirms it: a bright disk covering 17% of the frame gives a mask of 1.0 on detrended data and 0.171 on raw data.
   - The Methods' purpose ("account for variability in the field of view") points to the raw images.
   - Every per-mm² and area-covered value under the Methods reading is affected (fig2i, fig2jk, fig3e/f, figs13c/d, figs14e, fig3n/o, fig4d/dg, figs9, figs11).
   - For fig2jk, an active fraction of about 34–36% would put both values in tolerance, so this could change the outcome.
   - The 98th percentile is also taken over the clipped frame, where the Methods say within the active area.
2. [affects a conclusion] `calibration_trials` places the electrode on the camera clock by assuming both start at t = 0 (`np.interp(np.arange(n)+0.5, ts, o2)`). Every electrode recording runs 13–71 s longer than its BLI, and the cross-correlation lags (5–28 s, reproduce cell 9) are each smaller than that excess. That fits an unknown start offset. It was never checked, and the timestamps or trigger channels were never inspected. Affected: fig1e-electrode, fig1f, figs3b, figs3d, figs8b.
3. [affects a conclusion] `onset_peak` (reproduce cell 15) uses `np.argmax(w > thr)`, which returns 0 when the threshold is never crossed. The electrode reading (b) onset at 30% is 0 in all 5 trials. Reading (a) at 10% is 0 everywhere, so t is NaN. The 60 s baseline also includes the decay from the previous step. The 30% and 10% tests in figs3b carry no information.
4. [affects a conclusion] Detection readings the claims header requires were not run. The header says "each analysis runs all of them".
   - D5(b), the code's automatic filters (minimum gap, correlation merging, amplitude above 2.5).
   - D7(b), the code's start and end of an event.
   - D3 (denoised input) was never checked against the dataset.
   - D1, D2 and D4 are bundled into one "code" reading.

   Durations of 5–9 s against about 48 s, amplitudes of 3–7% against 27%, and 4.5 or 7 pockets per ROI against 2.8 all point at exactly these steps. This weakens every "not reproduced" on pocket counts, durations, amplitudes and ROIs.
5. [affects a conclusion] Whisker onsets (reproduce cells 18–24): 15 of 16 files have no puff TTL, and the notebook assumes onsets at 60 + 60k s. Its own shifted-onset check shows no response for nm200109, nm200113, nm200330 and nm200417 (awake). Reading (b) compares a 20-sample maximum with a baseline mean, which is positive by construction even in noise, so "7 of 8" is not evidence (nm200113: b_up 10 while a_mean is −0.09).
6. [affects a conclusion] Two claims were not attempted although the data exist. fig3tx: the microsphere and BLI series are both in each file. figs5: nm190910-01001 is a possible whisker-with-electrode session that was not opened.
7. [affects a conclusion] `circularity` uses scikit-image's perimeter. A digital disk scores 0.89–0.93 with it, where Matlab's regionprops gives about 1. Removing that roughly 10% bias would lift the code reading's 0.661 to about 0.73, inside tolerance for fig2op. The helper calls the two perimeters "close", which was not tested.
8. [affects a conclusion] figs9: the mNeonGreen recording is at 6.75 µm per pixel and the comparison KX BLI at 1.58–2.35. The 100-pixel minimum is therefore 4556 µm² for fluorescence, larger than a mean KX pocket, and the 21-pixel filter spans 142 µm. BLI recordings at 6.75 µm (FB2356 to FB2360) were available as a fairer comparison.
9. [affects a conclusion] figs10 (pockets cell 18): the vessel PNGs (1638 to 4267 pixels square) are resized to 512 × 512 on the assumption that they cover the same field and are registered to it. No overlay or check is shown, and 2 of 8 mice have arterioles closer.
10. [affects a conclusion] fig3g and the other hypercapnia amplitudes: D6 uses the raw trace while whole-field BLI rises about 18%. The mean decrease during CO2 is negative (−1.30 and −0.51), so the before-minus-during difference that "reproduces" partly measures the global trend.
11. [affects a conclusion] fig4m passes only under the Methods reading. The absolute burdens (about 14k–39k against 132k–277k) and their parts (duration, amplitude) are far from the paper, so the matching ratio is weak support.
12. [does not affect a conclusion] figs11 counts event starts per mm² per s, while fig3e, figs13c and figs14e use pockets present per frame. Converting with rate × duration gives 0.44–1.53, still outside 0.81–0.99.
13. [does not affect a conclusion] `calibration_trials` takes the larger electrode rise as the 40% step, which selects on the outcome. In nm190819 this puts 40% at level 3, against the protocol order.
14. [does not affect a conclusion] The comment in reproduce cell 8 says "5 trials from 4 mice"; the output in cell 7 says 5 from 5. In figs15, FB2319 has 1323 frame triggers for 1200 frames, and that alignment was not checked. The microsphere metadata says 1 µm where the paper says 4 µm (the notebook notes this).
15. [does not affect a conclusion] The helper code otherwise behaves on synthetic data. A 30% dip lasting 30 frames is found with the right duration and an amplitude of −30%. Pure noise gives no events. The `rm_anova` Greenhouse–Geisser correction and the LME Wald and Tukey code look correct.

**C. What I could not check, and the output that would settle it**

- Electrode and camera alignment: print the image series' starting_time or timestamps and every non-image acquisition in the calibration files (for example `Cal_ID_Sensor3_Analog`), and re-run the level means and onsets with each trial's lag removed.
- Active area: the active fraction per recording with the mask computed on raw motion-corrected frames, and fig2jk recomputed with it.
- D5(b) and D7(b): counts, durations and amplitudes for KX under the code's filters and the code's event boundaries.
- Whisker timing: the acquisition keys of all 16 files, and the per-file phase of the 60 s periodic response.
- figs10: an overlay of each resized vessel mask on the mean BLI frame.
- Circularity: values from Matlab-style perimeters (or regionprops) on a sample of regions.
- nm190910-01001: its channels and trace, to see whether it is the fig. S5 session.
- fig3tx: any analysis of the microsphere and BLI series.
- figs9: the same detection on a 6.75 µm BLI recording.

I ran nothing on the real data. All judgements above come from the stored notebook outputs, the API metadata and synthetic tests of `hypoxia.py`.
