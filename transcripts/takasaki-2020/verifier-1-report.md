**Verifier report, round 1: Takasaki, Abbasi-Asl & Waters (2020) on CRCNS pvc-13**

The claims file has 23 claims. The notebook tests 13 of them and treats 10 as blocked. I checked the archive listing through the S3 API myself: it holds only the three experiment tar.gz files, `open_tiff.ipynb` and the docs. I tested the helpers on synthetic inputs (`phase_offset` sign, `match_flags` with the negated offset, `motion_sd`, `block_contrast`, `gamma_blocks`, `px_um`, `ecr`) and they behave as documented.

### A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| dataset-size | reproduced | Cell 19: 3p ROIs that Suite2p classifies as cells total 1226, inside 1030.5–1259.5. The files don't say which mouse or sex each experiment is, so the "two mice" part can't be checked. |
| fig1a-three-photon-deep | blocked (data_missing) | The archive has only the three Slc17a7 experiments, with planes from 220 to 650 µm. |
| three-photon-cubic | blocked (data_missing) | There is no power series in the archive. |
| fig1b-two-photon-contrast-loss | blocked (data_missing) | There are no Emx1 / Figure 1B images in the archive. |
| fig3c-superficial-motion | reproduced | Cell 21: all 16 readings are below 2.2 µm (largest 2.03 µm shallower than 350 µm). |
| fig3d-superficial-roi-count | not_reproduced | Cell 23: no reading has every superficial movie in 45–99. 2p counts reach 311 (all ROIs) or 170 (classified cells) at 250 µm. |
| fig3e-superficial-roi-match | reproduced | Cell 25: under the centroid rule with all ROIs, the lowest superficial value is 80.2% (<350) or 79.9% (≤350), above 72%. The IoU rule with all ROIs fails (59.5%). |
| fig3f-superficial-correlation | reproduced | Cell 27: only the median over IoU-matched ROIs passes, under both registrations (0.782–0.868 and 0.747–0.861). The other 10 of 12 readings fail (lowest values 0.51–0.72). This is a narrow pass. |
| fig3-three-photon-stable | not_reproduced | Cell 32: 0 of 48 combinations hold. The 3p ROI count at 600 µm is 0.46–0.49 of its 200–350 µm mean. This still fails if the suspect 12-ROI movie (expt181003, 600 µm) is dropped (about 0.65–0.70). |
| fig3b-two-photon-contrast-decline | partially_reproduced | Cell 29: the decline (ρ ≈ −0.95) and 2p contrast below 0.1 at 650 µm hold under every reading. "Below a fifth of 3p" holds only for the motion-corrected projections (ratio 0.18; 0.40 on raw). The criterion asks for dark-subtracted images, and dark current was never subtracted (problem 1). |
| fig3c-two-photon-motion-deep | reproduced | Cell 34, row 6 (mean-of-SDs measure, 0.68 µm/pixel, mean of experiments): 2p SD at 650 µm is 27.25 µm and every other bound is met. Row 3 passes only through an `any()` bug (problem 4). The 2p shifts at 650 µm sit at the search limit, so the ~25 µm value is set by the search window. |
| fig3d-few-rois-deep | reproduced | Cell 36: holds for both ROI readings, by wide margins (2p count 0.5–6.5 against 3p 30.7–81.5). |
| fig3ef-match-correlation-decline | reproduced | Cell 38: 3 of 48 reading pairs hold, all with match by centroid on all ROIs (onset 400 µm) and correlation by median over matched ROIs (onset 450 µm). The decline isn't monotonic: under IoU-matched ROIs, the correlation at 600 µm (0.887) is above the superficial values. |
| fig3h-direction-match-superficial | blocked (data_missing) | The archive and tar members hold only TIFF movies (cells 3 and 13), with no stimulus order or times. Confirmed from the bucket listing. |
| fig3g-trial-responses-superficial | blocked (data_missing) | Same reason as fig3h. |
| fig3j-direction-match-decline | blocked (data_missing) | Same reason as fig3h. |
| fig4a-in-focus-decline | reproduced | Cell 40: Spearman ρ is −0.91 to −0.92, p < 2e-9, under all four readings (n = 23 movies). |
| fig4a-balance-depth | partially_reproduced | Cell 43: the crossing is at 477–490 µm with each movie's own registration (inside 360–495), but 498–503 µm when the 2p movie takes the 3p shifts (outside). That puts it at the edge of the window. Dark-current subtraction, which the criterion requires and which would move the crossing, was not done (problem 1). |
| depth-limit-equals-balance-depth | blocked (data_missing) | Two of the three depths can be computed, but the median needs the direction-match depth from fig3j. ROI match gives 350 µm; correlation gives 400–600 µm depending on reading. |
| measures-deteriorate-400-550 | not_reproduced | The notebook marks it blocked, but its own outputs decide it. Cell 23: the 2p ROI count at 350 µm (139.3 all / 76.0 cells) is already below 80% of its 200–350 µm mean (162.1 / 84.6). So the rule "every measure's first deteriorated depth is deeper than 350 µm" fails whatever direction match gives. |
| fig4a-model-prediction | blocked (methods_underspecified) | No recordings are needed. The claims file tells the author to take the equations from Theer and Denk (2006), Eq. 4. The notebook didn't try, so this block is avoidable. |
| fig4a-three-photon-no-background | blocked (methods_underspecified) | Same situation: the claims file points to Xu and Webb (1996), Eq. 7, and no attempt was made. |
| mouse-variability-deep | blocked (data_missing) | The ECR half can be computed. From cell 40 (own registration, partial blocks dropped), the mean range across experiments at 500–650 µm is 0.097, against 0.144 at 350 µm. That fails "at least twice" if single-experiment depths are left out, and passes if they count as range 0. The direction half is missing. |

### B. Problems

1. **[affects a conclusion]** Dark current (`pvc13` docstring, cell 14). The notebook assumes no frame lacks illumination and uses the stored values as they are.
   - The paper says dark current "was measured in each movie" (Methods, Image analysis, paragraph 1).
   - Cell 7 shows identical minimum frame means for the 2p and 3p movies of three planes: expt181003 at 450 µm (97.4 / 97.4) and 600 µm (98.3 / 98.3), and expt180831 at 500 µm (112.6 / 112.5). Lines that alternate on one detector should only agree like this when neither laser is on. That points to blank frames with a dark level near 100 units, against frame means of about 150–390.
   - Cell 14's test (darkest frame against darkest pixel) can't detect this.
   - Block contrast and γ both depend on the offset (synthetic check: contrast 0.50 → 0.67 when an offset of 0.5 is removed). ECR falls as the dark level is subtracted when the 2p movie is brighter (synthetic: 0.47 → 0.40 for a dark level of 100).
   - This touches fig3b, fig4a-balance-depth and the contrast part of fig3-three-photon-stable.
2. **[affects a conclusion]** The same three movies are outliers wherever they appear, and nothing flags them.
   - 3p motion SD: 5.21, 2.87 and 4.05 µm (cell 32).
   - expt181003 at 450 µm: 2p–3p trace r = 0.138 (cell 9) and IoU match 7.1% (cell 25).
   - expt181003 at 600 µm: only 12 3p ROIs (cell 19).
   - Blank or shutter-closed frames left inside the movies would explain all of this. They feed the 3p-stability, motion and decline claims.
3. **[affects a conclusion]** `measures-deteriorate-400-550` is marked blocked although cell 23's outputs already decide it as not_reproduced. `mouse-variability-deep` and `depth-limit-equals-balance-depth` are partly computable, and the notebook doesn't report the parts it could.
4. **[does not affect a conclusion]** Cell 34, "each experiment" reading: the 2p check uses `any()` while the 3p check uses `all()`. Row 3 passes with 2p values of 11.54 and 26.74 µm. The claim still passes through row 6.
5. **[affects a conclusion]** `fig4a-model-prediction` and `fig4a-three-photon-no-background` are blocked as "other". The claims file names where the equations come from, and no data are needed.
6. **[does not affect a conclusion]** `pair_traces` / `phase_offset` accept any offset between the 2p and 3p mean images, with no bound or peak check. Two spurious offsets get through: (33, 56) with peak 0.051 at expt180831 550 µm, and (112, −221) with peak 0.014 at expt181003 650 µm (cell 9). The second moves 81 masks off the image. Because the two movies share their scan geometry, an offset that size can't be real. Both are at depths past the onset, so no verdict changes.
7. **[does not affect a conclusion]** The 2p rigid shifts at 600–650 µm reach the search limit (cell 34: 102 / 102, 96 / 96 pixels). So the 2p SD there, and the registered 2p mean image used in the contrast readings that pass fig3b, reflect a failed registration. The 2p contrast at 650 µm drops from 0.062 raw to 0.042 registered. The claims file allows the registered reading, but fig3b's pass rests on it.
8. **[does not affect a conclusion]** The `maxregshift = 0.4` choice (`suite2p_settings`) rests on an unchecked claim about how Suite2p 1.1.0 scales the search window. Suite2p isn't installed here, so I couldn't verify it. The search limits reported in cell 34 (102 and 96 pixels) do agree with the intended 2019 window.
9. **[does not affect a conclusion]** fig3f passes only under the "median over IoU-matched ROIs" reading. That subset keeps the best-matched, brightest cells and so biases r upward. The reading is allowed, but the result is fragile.

### C. What I could not check, and the output that would have let me

- **Blank frames and a dark level.** A plot or table per movie of the frame-mean time series, plus a count of frames where the 2p and 3p frame means are equal within noise, would settle whether blank frames exist. With that and an estimated dark level, contrast, ECR and the balance depth recomputed after subtraction would settle problems 1 and 2.
- **Suite2p 1.1.0 search window.** A printout of the search window Suite2p 1.1.0 actually used, from its ops or source.
- **Number of ROIs behind each correlation.** Per-depth counts of IoU-matched and centroid-matched ROIs entering the correlation readings in cells 27 and 38. The 600–650 µm correlation values may rest on very few ROIs.
- **Contents of `open_tiff.ipynb`.** I didn't read this 137 KB archive file, to stay within the no-download rule, and the notebook doesn't print it. It could state the frame rate or stimulus timing.
- **Mouse identity and sex per experiment.** Not in the data or its description.
