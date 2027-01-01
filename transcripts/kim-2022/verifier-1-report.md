# Verifier report, round 1: Kim et al. 2022

## A. Outcomes

These are my own outcomes for the 25 claims in the claims file: 9 reproduced, 4 partially reproduced, 11 not reproduced, 1 blocked. "Main" means the notebook's primary settings: the footprint with the lower YP, both ROI sides averaged, and `rim30` poles with background removed.

| Claim | Outcome | Reason |
|---|---|---|
| fig2a-uptake-rises-with-field | partially_reproduced | 4 of 5 amplitudes pass, unpaired and paired (cell 11). The 25% condition fails (p = 0.098 and 0.18, n = 3, with one dish at 103 against 596 and 639). |
| fig2a-vertical-scales | not_reproduced | Unipolar mean + s.e.m. is 1028 (limit 1200), but the 75% condition reaches 296 (limit 250). It is over 250 under every reading (265 to 375; cell 13). |
| fig2b-exponential-same-slope | reproduced (fragile) | At 8 kV/cm the exponential beats a line for 4 of 5 amplitudes, and the smallest slope p is 0.32. The 50% margin is trivial (RSS 3276 against 3292), and unipolar itself favours the line. It fails at a 7 kV/cm cutoff, with the mean footprint, and on the lower side alone. |
| fig2c-max-inhibition-50-75 | not_reproduced | The ordering holds at 10 of 10 fields. The percent is 32.4 (a) or 23.0 (b) against 18 to 22, and p < 0.01 holds in only 2 of 20 tests (i) and 11 of 40 tests (ii). |
| fig2c-inhibition-flat-above-8-7 | reproduced (fragile) | No unpaired p is below 0.05 at 8.9 against 15.4 kV/cm; the smallest is 0.066, for 100% (77.5% to 111.3%). It flips with the mean footprint (p = 0.041) and on the upper side alone (p = 0.005). |
| fig2c-weaker-at-6-7 | reproduced (weak) | 82% and 143% exceed every higher field, and pooled reading (ii) gives p ≤ 0.0001. Reading (i) fails: the smallest 50% p is 0.013, and 0.01 is needed at every field. The paired run is only partial. See B4. |
| fig3-uptake-linear-in-pulse-number | not_reproduced | Unipolar ratios are 1.63 and 3.87, bipolar 2.73 and 3.51 (expected 2 ± 0.2 and 3 ± 0.3). All readings and cutoffs fail. |
| fig3d-cancellation-independent-of-number | not_reproduced | 8 of 35 comparisons are below 0.05. Most rest on the single 10-pulse bipolar dish; without it, 1 of 13 remains (p = 0.049). |
| fig4ac-ns-bipolar-20-25pct | not_reproduced | Mean fit ratios are about 30% (300 ns) and 31 to 35% (600 ns), against 18 to 27.5%, under all fits and cutoffs. |
| fig4d-1200ns-tenfold | reproduced (borderline) | Under the adopted fit (c) the lowest ratio is 11.0% at 9.3 kV/cm, on the tolerance edge, and below the 300 and 600 ns ratios. Polynomial gives 10.5%; exponential gives 8.9% and fails. There are two unipolar dishes. |
| fig4eg-us-bipolar-30-50pct | not_reproduced | p < 0.01 holds for no duration (p on the sum 0.078, 0.046, 0.101). Only 100 us with the exponential fit is in range (42.9%). Two of three durations have n = 2 against 2. |
| fig4h-us-stronger-at-low-field | partially_reproduced | Under fit (c), 50 and 500 us show the trend and 100 us does not (147% at low field, 51% at high). All three hold with the exponential fit or the mean footprint. |
| fig5-ns-symmetric-along-aa | not_reproduced | 1 of 24 unpaired tests is below 0.05 (unipolar 600 ns at 1.2 mm, p = 0.03), and the criterion allows none. About one is expected by chance, so this is weak evidence against the claim. |
| fig5-us-anode-stronger | not_reproduced | p < 0.01 for 0 of 3 durations, with either electrode taken as anode. The 1200 ns part holds (6 of 6 distances) if the left electrode is the anode. |
| fig6ad-unipolar-833khz-enhanced | not_reproduced | The fold is in range at 23 of 33 points (1.89 to 6.26). 1 of 22 kHz against 1 Hz tests is below 0.05 (p = 0.046, 100 kHz, lowest field). The 500 kHz part cannot be tested. |
| fig6be-bipolar-khz-less-than-1hz | partially_reproduced | All kHz means are below 1 Hz at the highest field, and the ratio there is 2.48 (in tolerance). The maximum (2.91) falls at the adjacent ROI, 15.2 against 15.4 kV/cm. The criterion defines no partial grade; this one is mine (B7). |
| fig6cf-833khz-thirtyfold | not_reproduced | The ratio is 5.2 to 5.5% against 2.7 to 4.4%, about 19-fold. It is the lowest of all rates, as claimed. |
| fig6cf-cancellation-stronger-at-high-field | reproduced | At 833 kHz the ratio falls from 7.3 to 4.9% (exponential) or 9.4 to 5.1% (polynomial and best) under every variant; dish test p = 0.003. |
| fig7-unipolar-pole-polarization | reproduced | +29.9% and −39.6%, size ratio 1.32, both p < 1e-13, in all six pole readings. Which pole is cathodic is assumed (B5). |
| fig7-charging-time-constant | not_reproduced | Charging is 182 ns and 30.8%, and discharge starts at 31.7%, all in tolerance. Discharge tau is 457 ns against 468 to 572. The outcome depends on the pole region (B2). |
| fig7-later-pulses-same-tau-difference | partially_reproduced | Discharge is slower for all four pulses, but the ratios are 3.8 to 4.4 against 2.25 to 2.75, or within 10% of the first pulse's 2.51. |
| fig7-bipolar-overshoot | reproduced | First phase p = 0.54. Return to rest takes 325 ns against 6325 ns. The minimum is −14.9% (p ≈ 1e-10). All pole readings agree. |
| fig7-bipolar-alternation | reproduced | 5 of 5 pulses, in all pole readings. |
| fig7-summation-without-buildup | reproduced | Peaks are 29.9 to 30.4%, smallest unpaired p 0.86 and paired p 0.15. The trace stays about 8% above rest before each later pulse. |
| fig1e-heating | blocked (data_missing) | I listed all assets of the five published versions. They hold only BPAE monolayer images and CHO strobe recordings, and an archive search for "thermochromic" returns nothing. No part is testable. |

## B. Problems

1. **[affects a conclusion]** `yp_uptake`, cells 1 and 9: footprint choice.
   - The paper takes YP_0 and MB_0 "within the electrodes' footprints" (plural). The notebook uses only the footprint with the lower YP.
   - Its reason, a stained left footprint, applies to microsecond dishes, yet the rule is applied to every nanosecond dish.
   - Using the mean of both changes fig2b (to not reproduced), fig2c-flat (to not reproduced), fig4d under fit (c) (to not reproduced) and fig4h (to reproduced).
   - The assumption needs a justification for nanosecond dishes, or those outcomes need to be reported as dependent on it.

2. **[affects a conclusion]** `POLES`, `pole_signal`, cells 47 to 53: pole region and background.
   - Pole size is not in the paper, and the paper mentions no background subtraction. The main setting is the author's own, and no reason is given for it.
   - For the time constants, the six readings give 1 reproduced (`thin30`, background off: 193 ns, 28.0%, 486 ns, 28.7%), 1 partial and 4 not reproduced.
   - Keeping the background, which is closest to the text, lowers the amplitudes to about 22 to 26%, out of tolerance.
   - The conclusion must state this dependence, or the claim should be considered for methods_underspecified.

3. **[affects a conclusion]** `find_onset`, cells 47 and 51: pulse onset.
   - Onset is fitted from the response to a whole 25 ns frame. One shared value is used although fields differ by one frame. No onset variant is run.
   - In my synthetic test (true tau 200 and 520 ns), a ±12.5 ns onset error moved the fitted charging tau to 176 or 230 ns. The measured 182 ns is 2 ns inside tolerance.
   - Discharge tau barely moved (520 to 526 ns), so its miss is not explained by onset.

4. **[affects a conclusion]** Cell 21: pooled test.
   - Reading (ii) treats 10 ROI per dish as independent, so 5 dishes become 50 values. The claims file allows this pooling, but the "reproduced" outcome rests on it alone.
   - The paired run omits reading (ii). A dish-level test, 6.7 kV/cm against each dish's mean over the higher fields, is missing.

5. **[does not affect a conclusion]** Cells 47 to 59: cathodic pole.
   - The top pole is treated as cathodic because it brightens. The strobe file description printed in cell 73 names no polarity, and the notebook does not state this as an assumption.
   - The mirror-image response is tested; "depolarized at the cathode" is not. The conclusion should say so.

6. **[does not affect a conclusion]** `us_roi`, cell 31: ROI inclusion.
   - The criterion includes every ROI with unipolar mean above its s.e.m. The code stops at the first failure, which leaves 50 us with 6 ROI. The ratio is also not shown at every ROI, as the criterion asks.
   - No duration comes near p < 0.01, so fig4eg is unlikely to change. The fig4h ranges could.

7. **[affects a conclusion]** Cell 41: fig6be grading.
   - The code returns only reproduced or not reproduced. Two of the three criterion parts hold, and the third fails between adjacent ROI whose fields differ by 1%.
   - The code also limits the search for the maximum to 7 kV/cm and above, which the criterion does not say. This does not change the result.

8. **[does not affect a conclusion]** Cells 9, 27 and 39: shared dishes.
   - The 600 ns, 1 Hz dishes of July 2021 serve as the 600 ns condition of Fig. 4 and the 1 Hz condition of Fig. 6. This is stated as an assumption and is reasonable, since 000549 and 000550 lack those files.
   - Both unipolar 833 kHz dishes are from 2021-10-11, so rate is confounded with session. This is not mentioned.

9. **[does not affect a conclusion]** Cell 6: damaged monolayers.
   - `Fig3-Uni5-03`, `Fig3-Uni10-02` and `Fig3-Uni15-01` show detached areas near an electrode. `Fig3-Uni5-03` enters every 5-pulse unipolar 600 ns reference and has the highest centre YP (966 against 573 and 543).
   - It is also one of three dishes behind the only significant fig5 nanosecond comparison. No run without it is shown, so its effect on that claim is unknown.

10. **[does not affect a conclusion]** Low n.
    - Seven conditions have fewer than the paper's minimum of 3 dishes, including one 10-pulse bipolar dish. With n = 2 against 2, p < 0.01 needs |t| > 9.9.
    - The fig4eg and fig5-us conclusions should mention the low power.

11. **[does not affect a conclusion]** Cell 47: cell count.
    - The notebook uses 28 unipolar and 20 bipolar cells; the paper has 18 and 17. The pooled fits give r = 0.71 and 0.62 against 0.93 and 0.85, so the paper's cell or pole selection was different.

12. **[does not affect a conclusion]** Cell 53: extra fit form.
    - "Charging from the level before the pulse" is not in the criterion and should be labelled as an addition. The main outcome is partial under both forms.

**Claims file, reported and not corrected**
- fig7-charging-time-constant reads 425 points as close to 18 × 24 = 432. But 425 is exactly 17 × 25, which suggests 25 points per segment (both ends included) and 17 cells. That reading was not run. In my synthetic test the extra point changed tau by 0 to 16 ns, depending on onset. The measured discharge tau is 11 ns below tolerance, so this could matter.
- It lists the claims on Figs. 3 to 6 under 000489. The data are in 000548, 000549 and 000550. The notebook says so and uses them correctly.
- fig6be and fig6cf-833khz-thirtyfold define no partial outcome.

**Checked and found sound**
- The closed-form field integrates to 1 V between the electrodes. The change within an ROI is under 10% along bb', and about 16% at 1.2 mm and 22% at 1.4 mm along aa', which supports the 1.2 mm limit.
- `student` matches SciPy.
- `measure`, `yp_uptake` and `fit_exp` recovered a synthetic dish: k = 0.195 for a true 0.20, YP within 3 to 9%, electrode centres within about 7 bins (0.05 mm).
- `find_onset` recovered a known onset.
- Replacing the faulty `Fig2-0-03` with its 000548 copy is supported by cell 61, and the as-deposited variant is shown.
- Duplicate files are counted once, and no training and test split is involved.

## C. What I could not check

- **Image-based steps on real data** (electrode fits, segmentation, onset). I did not download the data. Per-dish YP tables along bb' and aa', and per-cell pole traces, would allow recomputation.
- **Whether fig5-ns depends on the damaged dish.** Add the test without `Fig3-Uni5-03`, plus the dish values at 1.2 mm.
- **Whether discharge tau reaches 468 ns under other fit choices.** Add fits with 25 points, with per-field onset, and with onset shifted by ±1 frame, for each pole reading.
- **fig2c-weaker at dish level.** Add the test described in B4.
- **fig4eg and fig4h under the criterion's own ROI rule.** Add the unipolar mean, s.e.m. and ratio at all 21 ROI for each microsecond duration.
- **Electrode polarity.** Neither the file descriptions printed in the notebook nor the dataset descriptions give it, so the anode and cathode labels cannot be confirmed.
- **The paper's figures.** Only its text was available, so I could not compare curves or axis limits.
