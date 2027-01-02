**Verifier report, round 1: Hristova et al. 2025, DANDI:001888/0.261119.1736**

My outcomes for the 34 claims are 18 reproduced, 4 partially reproduced, 4 not reproduced and 8 blocked.

## A. Outcomes

"c" is the cell index in the executed notebook. "As stored" means the GRIN2B-424 SWD event times without the 1.024 factor.

| Claim | Outcome | Reason |
|---|---|---|
| fig2b-swd-hourly | partially_reproduced | c19: genotype F = 57.87, p < .0001, Het higher; interaction p = .22. Hour has p = .0485 (type III) and .0002 (type II), and the criterion makes a significant hour effect partial. This is fragile: type III gives p = .077 as stored and .173 without GRIN2B-132. |
| fig2c-swd-number | reproduced | c21: W = 4.5, p = .00019, the paper's W; 715 against 31 per day. |
| fig2c-swd-mean-duration | reproduced | c23: 4.58 against 1.38 s, t = -4.31, p = .0003, with 2 WT without SWDs left out. Counting them as 0 s gives t = -5.23, close to the paper's -5.26 with df = 22. |
| fig2c-swd-total-duration | reproduced | c25: W = 5.0, p = .0002. |
| disc-het-swd-minutes | reproduced | c27: Het 59.95 min (expected 59.97 ± 6.0), WT 0.79 min. |
| figs5a-swd-light-dark | reproduced | c29: phase p = .21 (type II .13), genotype p < .0001, Het higher. |
| figs8-swd-sex | reproduced | c31: sex p = .57, .97 and .98. The paper's model with interaction gives .58, .97 and .98. |
| fig2d-swd-spectrum-peak | reproduced | c35: f0 and harmonic in 17 of 17 animals, 3 of them WT. With all epochs it is 17 of 18; GRIN2B-401 fails. |
| fig2e-swd-delta-power | not_reproduced | c37: delta Het-WT = -0.009, Tukey p = 1.0. The interaction (p = .023) comes from beta and gamma, where the paper finds no difference. Only 3 WT enter (paper: 6). |
| fig3d-rem-hourly | reproduced | c41: F = 6.77, p = .016, Het lower; interaction p = .53. |
| fig3g-rem-total | reproduced | c43: 47.4 against 65.4 min, p = .016. |
| fig3g-rem-bouts | reproduced | c45: 40.3 against 67.1, p = .0013. |
| fig3g-rem-bout-duration | reproduced | c47: W = 32, p = .035, Het longer. Depends on the 424 repair: as stored, p = .064 (partial). |
| fig3h-nrem-total | reproduced | c49: p = .51. |
| fig3h-nrem-bouts | reproduced | c51: fewer (p = .030) and longer (p = .0035). Depends on the 424 repair: as stored, the bout count has p = .064 (partial). |
| fig3i-wake-total | reproduced | c53: 821 against 926 min, p = .0019. The difference exists only once SWD epochs are taken out of wake (p = .97 otherwise). |
| fig3i-wake-bouts | reproduced | c55: more (p = .0001) and shorter (p < .0001). With SWD epochs left in wake, both directions reverse. |
| fig4a-rem-spectrum | not_reproduced | c58: genotype p < .0001, interaction p = .026, Het lower. The stored spectra and the linear slope rule on the scorer's channel give no difference. |
| fig4b-nrem-beta | not_reproduced | c60: beta Het-WT = -0.038, interaction p = .96. On the scorer's channel beta is higher in Het (+0.149) with p = .87, which would be partial. |
| fig4c-wake-power | not_reproduced | c62: Het are not lower on the criterion's channel (+0.037, p = .42). This depends on the channel: on the scorer's channel Het are lower (-0.064, p = .009), and without 131 and 139 also (-0.061, p = .007). Both would be reproduced. |
| fig5a-swd-state-distribution | partially_reproduced | c66: reading (a) gives 95.5 / 4.31 / 0.20%. Wake and NREM are within tolerance, REM is not (0.5 ± 0.05), and no reading meets all three. |
| fig5a-het-more-nrem-swds | reproduced | c68: interaction p = .00001, Tukey NREM .0086 and wake .0047, in the paper's direction. The criterion states no outcome thresholds; I used p < .05 in the paper's direction. |
| fig5c-transition-swds | partially_reproduced | c70: 14 of 15 Het and 1 of 9 WT, p = .0001. GRIN2B-228, with 2 SWDs, has none, so "every Het" fails. |
| figs5b-transition-percent | reproduced | c72: reading (i) gives 22.9% (expected 24.2 ± 2.42). This covers the Het value only. The similarity to WT is untested, as one WT qualifies (100%; paper: 3 WT, 22.39%). See B3. |
| fig5f-swd-wake-correlation | reproduced | c75: R = -.75, p = .0013. With SWD epochs left in wake, R = -.23, p = .41, so much of the correlation may come from the subtraction. |
| fig5def-no-other-correlations | partially_reproduced | c77: two of eight have p < .05, wake bouts (.024) and wake bout duration (.016). |
| fig1c, fig1df | blocked: data_missing | No western blot data in the files. |
| figs4-normal-development | blocked: data_missing | No survival, weight or reflex data. |
| figs1-scorer-agreement | blocked: data_missing | Automated scores are present, visual scores are not. |
| fig6b, fig6c, fig6d, fig7c | blocked: data_missing | No drug or infusion recordings. |

**Blocked claims, archive check.** I queried the API. The version has 24 assets, one ecephys NWB file per animal. The description lists only baseline EEG/EMG, sleep states, SWD events and labels, hourly counts and spectra. No part of the eight blocked claims can be tested.

## B. Problems

1. **[affects a conclusion] Spectral channel (c11, c37, c56, claims file).** c11 says the paper names `S1_Tr_R` for the spectra; c37 and c56 say the paper does not name a channel. The second is right: the Supplementary Methods give that electrode for SWD detection only. The claims file makes the same misattribution. The result for fig4c changes with the channel, and fig4b changes from not reproduced to partial. Both should be reported as channel-dependent.

2. **[affects a conclusion] Repair of GRIN2B-424 (c5, c8, c10, `EVENT_CLOCK`).**
   - The factor itself is well supported, by EEG power and by detector overlap, and it equals 256/250.
   - A remaining constant offset was never tested, although `event_power` has a `shift` argument.
   - After repair the fit is still weaker than in other animals: overlap 0.45 to 0.53, against 0.73 to 0.94 on the scorer's channel. In the c8 example the discharge seems to start about 2 s before the repaired event.
   - The repair decides fig3g-rem-bout-duration, fig3h-nrem-bouts and the type III hour effect in fig2b.

3. **[affects a conclusion] figs5b criterion changed after its result was seen (claims file, opening comment).** The first NREM rule gave 36.3% and failed; the replacement gave 22.9% and passed. The new rule does match the Supplementary Methods and the Figure S5B legend, but the test is not blind. Here the old rule gives 36.7% (c72).

4. **[affects a conclusion] Slope and offset exclusion (c32, c33).** The claims file omits this step of the Supplementary Methods, and the main analysis does not apply it.
   - The notebook tests two readings: one drops nothing, the other drops 35 to 86% of epochs.
   - A slope of log power against log frequency, a common meaning of "spectral slope", was not tried.
   - Under the linear rule on the scorer's channel, fig4a would be reproduced (genotype p = .35).

5. **[affects a conclusion] Normalization read one way only (`state_spectra`).** The baseline pools all epochs, so wake dominates it. "Average spectral power across REM, NREM, and wake" also allows the mean of the three state means. The claims file fixes the pooled form, but the alternative was not run. It could change fig2e and fig4a-c.

6. **[affects a conclusion] Noisy `S1_Tr_R` in two Het (c16, c62).** In GRIN2B-139, 15.9% of epochs exceed 3000 uV on this channel, against 0.05% on the scorer's. GRIN2B-131 has 3.2%. Leaving both out reverses the sign in fig4c.

7. **[affects a conclusion] Claims file is out of date for this version.** It describes 17 rats, 2 WT, and GRIN2B-132 without genotype. The archive has 24 rats (15 Het, 9 WT).
   - The notebook states this and uses 132 as a WT, which is reasonable, but it departs from the written rule to leave 132 out.
   - Following that rule would make fig2b reproduced under type III (hour p = .173), though not under type II (.0005).
   - The remarks on figs8 (both WT female) and on the smallest reachable p no longer apply.

8. **[does not affect a conclusion] Spectra run without 132 are missing (`SPECTRAL`, c33).** That variant exists for the sleep and SWD measures only. Rat 132 has the second-highest sample loss (16.9%).

9. **[does not affect a conclusion] Group sizes in Figures 2E and 4.** The paper used 14 Het; the notebook uses 15 in Figure 4 and does not comment on it. Figure 2E has 3 WT against the paper's 6, and the 5-epoch minimum was not varied. I could not establish whether either changes an outcome.

10. **[does not affect a conclusion] State before an SWD (`swd_context`).** It uses the stored score even when that epoch is itself an SWD epoch. This follows the claims file, but how often it happens is not reported. It could move the small NREM and REM shares in fig5a.

11. **[does not affect a conclusion] Lost samples (`epoch_spectra`, `detect_swds`).** They are located on the first channel read and assumed to be the same on the others. This is not checked.

12. **[does not affect a conclusion] Archive description conflicts with its files (c12).** It says 23 animals, with 424 to be added later, yet 424 is present and lacks its `swd_epochs` table. The notebook prints this without discussing that the file may be provisional.

13. **[does not affect a conclusion] Genotype coding (`load_tables`).** Any genotype other than "WT" counts as Het. The c4 table shows only two values and the paper's group sizes, so this is safe here.

**Checks that passed.** On synthetic input, these helpers gave the expected results:
- `swd_epoch_mask`, `swd_context` and `window_mask` (4.8 h per animal)
- `state_spectra` and the Welch settings (units)
- `split_plot`, whose type III terms match a statsmodels mixed model

`two_way` and `rank_sum` ran, but I did not compare them with an independent implementation. I found no hard-coded results: tested values derive from the loaded data, and the paper's numbers are used only for comparison. There is no training/test split and the paper gives no chance level, so neither check applies.

## C. What I could not check

- **Residual offset in GRIN2B-424.** Needs a joint scan of factor and shift, per day, and the three affected claims re-run at the best pair.
- **Normalization.** Needs fig2e and fig4a-c with the baseline as the mean of the three state means, on both channels.
- **Slope rule.** Needs a log-log fit with the share of epochs dropped, and the resulting tests.
- **The Het missing from the paper's Figure 4.** Needs a leave-one-Het-out table for fig4a-c.
- **WT count in Figure 2E.** Needs usable SWD epochs per WT over both days, and the test with a minimum of 1 epoch.
- **SWD epochs before SWDs.** Needs the percentage of SWDs whose preceding epoch is an SWD epoch, and fig5a using the last non-SWD epoch.
- **Lost samples on other channels.** Needs a count of lost codes on the scorer's channel that are not lost on `S1_Tr_R`.
- **Raw-data steps.** I did not download data or re-run the notebook, so the streamed spectra, detector output and clock scans are taken from the saved outputs. I did not compare the detector port with the lab's code.
