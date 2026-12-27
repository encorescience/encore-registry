**Verification report, round 1: doi:10.1111/ejn.13855, Zenodo 1158410**

`docs/protocol.md`, `docs/archives/` and the attempt record were not among my files. I followed the instructions in the request and the claims file. Where readings disagree, I took the outcome from the main reading (O1a and reading (a) of the rest).

The claims file has 28 claims. My outcomes are 19 reproduced, 1 partially reproduced, 1 not reproduced and 7 blocked.

## A. Outcomes

| Claim id | Outcome | Reason |
|---|---|---|
| behaviour-dprime-lower-2back | blocked (data_missing) | The files have 70 channels and a condition code, with no button presses (cells 3, 8; Zenodo description). |
| behaviour-dprime-no-noise-effect | blocked (data_missing) | Same. |
| behaviour-2back-declines-over-trial | blocked (data_missing) | Same. |
| pupil-dilation-time-course | blocked (data_missing) | No pupil channel or file. |
| pupil-larger-2back | blocked (data_missing) | Same. |
| pupil-no-noise-effect | blocked (data_missing) | Same. |
| alpha-oz-decreases-2back | reproduced | F(1,18) = 11.11, p = 0.0037, lower in 2-back; holds in 16 of 16 readings (cell 16). The paper's F is 30.15. |
| alpha-nback-cluster | reproduced | One negative cluster of 39 electrodes, P = 0.0016, with 16 posterior and 14 central. P < 0.01 in every reading and seed (cell 24). |
| theta-afz-increases-2back | reproduced | F = 10.88, p = 0.0040, higher in 2-back; 16 of 16 readings (cell 20). |
| theta-rises-at-trial-start | reproduced | The first window (0.856 / 0.870) is below every comparison window for both levels, under all O1a readings (cell 28). It fails under O1b with the window centred on onset. See B4. |
| theta-no-clusters | reproduced | Smallest n-back cluster P is 0.021 to 0.026 over seeds, and there is no noise cluster (cell 26). Under O1b a noise cluster appears in every reading (P = 0.0014 to 0.0058). Rests on O1a. |
| alpha-no-noise-effect | reproduced | F = 0.69, p = 0.42; 16 of 16 readings (cell 18). |
| theta-no-noise-effect | reproduced | F = 0.00, p = 0.96. All 8 O1b readings show a significant noise effect (p = 0.001 to 0.005) (cell 22). Rests on O1a. |
| no-2back-specific-decline-in-power-or-pupil | reproduced, EEG part only | No measure falls more in 2-back; smallest p of 32 is 0.137 (cell 30). The pupil part is blocked, and the test rests on an assumption, as the criterion says. |
| trf-late-positive-peak | reproduced | A positive local maximum in all four conditions; 156.2 ms (a) and 168.7 ms (b), both within 153 to 187 (cell 34). |
| trf-peak-latency-noise | reproduced | +18.3 ms, F = 7.17, p = 0.015; 8 of 8 readings (cell 36). |
| trf-peak-amplitude-noise | reproduced | F = 19.08, p = 0.0004, smaller in high noise; 8 of 8 readings (cell 38). |
| trf-peak-no-nback-effect | reproduced | Amplitude p = 0.27, latency p = 0.59 (cell 40). Amplitude becomes significant (p = 0.026, 0.028) with the identity penalty plus averaged TRFs, which would make it partial. |
| entrainment-topography | reproduced | Mean r is 0.0727 at the 12 electrodes and 0.0487 at the other 52, higher in 19 of 19 subjects (cell 42). |
| broadband-entrainment-decreases-nback | reproduced | F = 16.06, p = 0.0008; 16 of 16 readings (cell 44). |
| broadband-entrainment-decreases-noise | reproduced | F = 12.26, p = 0.0025; 16 of 16 readings (cell 48). See B5. |
| broadband-entrainment-interaction | not_reproduced | F = 0.23, p = 0.64; 0 of 16 readings. The difference has the claimed sign, but its 95% CI is -0.0078 to 0.0124 (cell 50). |
| band-entrainment-above-noise-floor | partially_reproduced | Under the group-mean floor (O7a), alpha (0.0143) is above it (0.0031), as are delta and theta, in all 16 readings (cell 52). The pooled floor compared per condition gives "reproduced" in all 16. Rests on O7. |
| delta-entrainment-decreases-noise | reproduced | F = 14.81, p = 0.0012; 16 of 16 readings (cell 54). |
| delta-entrainment-decreases-nback | reproduced, fragile | F = 4.94, p = 0.039, but only 4 of 16 readings hold. It fails for joined r (O6b, p = 0.052 to 0.061) and for all of O1b (cell 56). |
| theta-entrainment-decreases-noise | reproduced, fragile | F = 4.67, p = 0.0445; 10 of 16 readings hold. Six of the 8 O1a readings fail, as does the 80 uV threshold (p = 0.18) (cell 58). |
| theta-entrainment-decreases-nback | reproduced | F = 7.02, p = 0.016; 16 of 16 readings (cell 60). |
| clean-envelope-predicts-better-than-noisy | blocked (data_missing) | Only the clean envelope is deposited. The noise differed on every trial and is absent. |

**Blocked claims, archive check.** The API lists one file, `DATA.zip` (3,233,215,648 bytes, same MD5 as the notebook). The description names only EEG, mastoids, EOG, clean envelopes and condition codes. I found no part of the seven blocked claims that could be tested. A Zenodo author search returned five other records, and none has a title or file name suggesting this study's behaviour, pupil or noise data.

## B. Problems

1. **[affects a conclusion]** Cleaning rules, `nback.py` (`BAD_*`, `EOG_R`, `MUSCLE_RATIO`, `REJECT_UV`) and cell 12.
   - The thresholds are the author's own, tuned to the paper's counts. This is stated, allowed by O1a and reasonable.
   - The outcomes of theta-no-noise-effect, theta-no-clusters and delta-entrainment-decreases-nback depend on O1a against O1b. They must be marked as resting on an assumption.
2. **[affects a conclusion]** Noise-floor level, cell 52. The paper does not define it, and O7a and O7b give different outcomes. Under O7b with the mean of four conditions, alpha sits on the boundary: 0.0143 against 0.0140 to 0.0143. The verdict there flips between the 5000-draw and 1000-draw runs of the same reading.
3. **[affects a conclusion]** Averaging and joining of trials (O5, O6), cells 56 and 58. The delta n-back and theta noise effects cross p = 0.05 with these choices. Neither should be reported as robust.
4. **[does not affect a conclusion]** Cell 28 labels the first value "window before the noise". That window spans -3.5 to +1.5 s, so it includes the noise onset at -1.5 s. Its theta (1.16 / 1.12) is higher than the 5 to 45 s mean, so theta falls sharply before it "rises". The criterion is met, but this should be stated beside the outcome.
5. **[does not affect a conclusion]** Speech list and noise level are fully confounded (cells 10, 46). The notebook discloses this. Its list-level test (p = 0.00011) shows consistency across lists but cannot separate noise from list content.
6. **[does not affect a conclusion]** Fewer trials are rejected in 2-back than in 1-back (p = 0.02, cell 12), unlike the paper. The notebook discloses this. More 2-back training trials should, if anything, work against the entrainment decrease.
7. **[does not affect a conclusion]** Cell 52 compares joined r (O6b) with a floor built from trial-averaged r. The cell says so, but those rows are not like for like. The main reading is unaffected.
8. **[does not affect a conclusion]** Cell 30 omits the whole-epoch divisor (O3 ii), although cell 0 says every reading is run. It only rescales each subject's values, and the smallest p is 0.137.
9. **[does not affect a conclusion]** At 40 mm the template gives 3.8 neighbours, where the paper reports 7.6 (cell 24). The 60 mm variant (8.1) gives the same decisions.
10. **[does not affect a conclusion]** The latency differences are clearly non-normal (Shapiro-Wilk p = 0.00025, cell 36), and no rank test is given. The effect holds in all 8 readings, and only 3 of 19 subjects go the other way.
11. **[does not affect a conclusion]** Cell 3 finds a correlation of 0.821 between two trials and only notes that a duplicate would give 1. The pair is not identified or explained.
12. **[does not affect a conclusion]** Cell 61 states that a Zenodo search was made, but shows no output for it. My own search agrees with it.

**Code checks that passed**
- On synthetic data, `lagged`, `moments`, `fit`, `loo_weights` and `pearson` (O6a) match a direct fit to about 1e-13. O6b agrees to about 3e-5.
- `anova2x2` matches statsmodels.
- The filters have the stated passbands, with half amplitude at the band edges.
- `cluster_test` finds a planted cluster. Its false-positive rate on null data is about 2% at P < 0.01, as expected when each sign is tested separately.
- I found no leakage by reading the code. The held-out trial is excluded from fitting, and each list occurs once per condition.
- The numbers I traced derive from the loaded data.

**Claims file.** The EEG statistics and method quotes I compared with the paper match, and I found no misreading. The entrainment-topography criterion is lenient, since the 12 electrodes include no temporal site.

## C. What I could not check

- **Real-data preprocessing** (ICA components, bad channels, rejected trials). Component maps and spectra, plus before-and-after traces for a few subjects, would allow it. Subjects 4, 9, 13 and 19, with 6 to 8 muscle components each, matter most.
- **Which three subjects the paper excluded.** The deposit does not say. A leave-one-subject-out or alternative-exclusion table for the delta n-back and theta noise effects would show how much this matters.
- **Whether the n-back codes are right.** Nothing in the files confirms them independently, as the notebook says.
- **Whether lambda = 2^12 is on the accuracy plateau here**, as the paper reports. A short lambda sweep would show this and help choose between the O4 penalties.
- **The 0.821 trial pair.** Printing the subject and trial numbers would settle it.
- **The paper's figures**, including the noise floor drawn in Figure 4E. Only the text was supplied, so O7 cannot be resolved from it.
- **The linked toolbox code** (default penalty, trial averaging). I relied on the claims file's description of it.
