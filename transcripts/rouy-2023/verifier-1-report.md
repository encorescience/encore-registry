# Verification report, round 1: Rouy et al. 2023 (ds004367 / ds004368, both 1.0.2)

**Independence.** The author's summary was not fully removed. Cell 84 still holds the full outcome table and the author's findings, and I saw it while reading the notebook. The outcomes below are derived from the numeric outputs and the criteria, but they are not blind. `docs/protocol.md` and `docs/archives/` were not in my directory, so I followed your message instead.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| table1-groups-matched | blocked (data_missing) | Education and premorbid IQ are in neither dataset. Age alone is testable and agrees: 43.6 vs 38.3 years, Welch p = 0.205 (cell 23). |
| table1-depression-insight | blocked (data_missing) | No Calgary or BCIS data. `participants.tsv` holds only Gender, Age and Group, and there is no phenotype folder. |
| excluded-onsets-more-in-ssd | reproduced | 7.1% vs 15.5%, Welch p = 0.017, both within tolerance (cell 25). This uses response time for the 6 s limit; see B2. |
| changes-of-mind-similar | reproduced | D-c: p = 0.557 and 0.993, all four means within tolerance. The D-a and D-b lower bounds agree (cell 27). |
| accuracy-matched | reproduced | T-c: 0.728 vs 0.737, p = 0.292, both within tolerance. T-b is outside tolerance, but one reading is enough (cell 30). |
| motion-variance-lower-in-ssd | reproduced | 1.532 vs 2.038, p = 0.0008, under both T-c and T-b (cell 32). |
| confidence-level-and-variability-similar | reproduced | T-c with SD (V-a): p = 0.939 and 0.730, all values within tolerance. Variance (V-b) does not fit (cell 34). |
| movement-onset-similar | reproduced | p = 0.713 and 0.602, all four means within tolerance (cell 36). |
| response-side-bias-ssd | not_reproduced | The group difference is significant (p = 0.016), but SSD participants lean right: 60.2% right clicks, 12 of 14 participants. The printed size returns with the formula as coded (-0.316), so the word "left" is what fails (cell 38). |
| fig1b-mratio-similar | reproduced | T-c: 0.604 and 0.529, BF 0.241 (seeds 0.229 to 0.243), below 0.33. T-b gives 0.439, so this depends on the reading (cell 40). |
| fig1c-confidence-falls-with-onset | reproduced | M-a, T-c: -0.037 and -0.012, evidence ratios infinite and 173. All four reading combinations pass (cell 42). |
| fig1c-onset-less-predictive-in-ssd | reproduced | M-a, T-c: 0.020, ratio 19.7; triple interaction ratio 1.69. The interval [-0.004, 0.045] includes zero, unlike the paper's. T-b fails on the triple interaction (cell 44). |
| figs1-confidence-history | reproduced | History 0.197 to 0.217 with ratios of 1999 or more. Group interaction BF01 is 5.6 to 13.7 across all readings (cell 46). |
| correctness-electrodes | reproduced | Exactly C1, Cz and C2 under F-a/S-a and F-c/S-a (cell 49). |
| fig2-correctness-effect | partially_reproduced | Runs 8–125 and 188–305 ms, ratio 51.6, four values within tolerance. The peak is at 102 ms, not 266 ms (cell 51). |
| fig2-no-blunted-ern | reproduced | BF01 51.4, estimate 0.015 (cell 53). |
| fig2-no-group-effect | reproduced | BF01 11.3, estimate 0.030 (cell 55). |
| correct-trials-share-similar | reproduced | T-c: 73.65% vs 72.76%, p = 0.292, within tolerance (cell 57). |
| confidence-electrodes | partially_reproduced | All eleven are found, but never exactly. The closest, F-c/S-a, adds C4 (cell 60). |
| fig3-confidence-effect | partially_reproduced | Start and end match (-39 to 227 ms), ratio 17.3. The peak (266 ms) and the amplitude there (0.113 µV) are outside tolerance (cell 62). |
| fig3-confidence-no-group-interaction | reproduced | BF01 7.59 (seeds 7.08 to 7.59) (cell 64). |
| fig3-confidence-no-group-effect | reproduced, marginal | BF01 3.19 (seeds 3.06 to 3.27). Single chains fall to 2.85 (cell 66). |
| onset-electrodes | reproduced | Exactly the ten under F-a/S-b/I-a, for both baselines (cell 69). |
| fig4-onset-effect | partially_reproduced | Start, peak (133 ms) and size (0.581 µV) match, ratio 285 to 443. The end is 641 ms, not 742 ms (cell 71). |
| fig4-early-interaction | partially_reproduced | Run -47 to 133 ms, smaller in SSD (0.250 vs 0.690 µV), ratio 10.9 or more with the Methods' trials and priors. The end misses 289 ms (cell 73). |
| fig4-late-interaction | partially_reproduced, weak | Run 492–547 ms with a steeper slope in SSD, H-a ratio 6.2 to 8.4. The end is outside tolerance. The direction rests on the slope; see B1. |
| fig4-confidence-covariate | partially_reproduced | Run -23 to 227 ms: the start is within tolerance, the end is not (133 ms). Ratio 10.4 to 17.3 (cell 77). |
| figs2-timefreq-confidence-no-group-difference | reproduced | No point survives FDR: smallest adjusted p 0.130, or 0.099 with the code's trials (cell 81). |
| figs3-timefreq-correctness-no-group-difference | reproduced | Smallest adjusted p 0.9995, or 0.281 with the code's trials (cell 83). |

**Blocked claims, checked on the archive.** I listed both snapshots (208 files each). Each has only EEG, channel and event files per subject, plus the participant table. Only the age part of `table1-groups-matched` can be tested.

## B. Problems

1. **[affects a conclusion] Cell 75, `interaction("late", …)`: the direction of the late interaction depends on the measure.**
   - The criterion takes group effects at the largest interaction F after 300 ms. That is 914 ms, far outside the run, where the effect is smaller in SSD (-0.153 vs 0.152 µV).
   - The "within the run" peak is the author's addition for this claim. There the two groups are equal (0.253 vs 0.258 µV).
   - Only the model slopes (-0.220 vs 0.010) and the run average (0.321 vs 0.292 µV) favour SSD. Per-participant slopes do not differ (p = 0.181).
   - "Partially reproduced" holds only if "direction" means the sign of the interaction in the run. Read literally at 914 ms, the claim is not reproduced. The conclusion must say so.

2. **[does not affect a conclusion] Cell 25: the 6 s limit and the denominator.**
   - The limit on movement onset itself cannot be computed, so the response-time limit stands in for it. With early onsets only, Welch p = 0.055.
   - The code divides by 300 for everyone, but S42 had only 216 trials.
   - Using trials presented, I get p = 0.013 for early or late and p = 0.046 for early only. I summed the two lists from the cell 5 table and ignored overlap. The outcome holds.

3. **[does not affect a conclusion] Cell 7: the mixed-model check covers F only.**
   - Degrees of freedom and p-values are not checked there, and only one sample is used.
   - My synthetic tests gave false-positive rates near 5% for the one-level model. Degrees of freedom were about 31 to 33 for group and in the thousands for within-participant effects, as expected.

4. **[does not affect a conclusion] Steps 1 and 2: the paper's own model gives p-values that are too small.**
   - It has no random slopes and treats electrodes sharing trial noise as independent.
   - With shared trial noise in synthetic data, `reml` flagged 50 to 60% of null within-participant effects. This used 8 electrodes and 40 outcomes, so it is only indicative.
   - The notebook follows the paper correctly, but should state this when interpreting significant runs, especially the 55 ms late one.

5. **[does not affect a conclusion] Cells 16 to 20: joined runs.**
   - Models (4) and (5) average from the first to the last overlapping run, including non-significant gaps (q up to 0.168 for correctness). This is the author's choice, and it is stated.
   - For correctness, each run alone also gives a ratio above 3. No such check is shown for the onset model.

6. **[does not affect a conclusion] Confidence rounding before the 50% limit.**
   - It is absent from the claims file but cited to `load_data.R`.
   - Without rounding, confidence gives one run of -39 to 227 ms, the paper's period. The peak stays at 266 ms (cell 62).
   - The electrode scans and Bayesian models were not rerun without rounding.

7. **[does not affect a conclusion] Priors behind the "no difference" claims.** BF01 for `fig2-no-blunted-ern` is large partly because the prior (mean -1, SD 1) is wide against a posterior SD near 0.03. This comes from the paper but deserves a sentence.

8. **[does not affect a conclusion] Cell 11: channel labels.**
   - The notebook compares only channels 35 and 43, yet says no claim electrode is affected.
   - I compared all 63 labels in all 39 recordings. Differences occur only at channels 17, 35, 43 and 63, and channel 30 is Cz throughout. The statement is correct for the labels.

**Pattern worth reporting.** The peaks found for correctness (102 ms) and confidence (266 ms) are the paper's two values swapped. The paper's covariate period (-47 to 133 ms) equals the early interaction run found here. Both suggest reporting slips in the paper, but neither is proven.

**Helper tests on synthetic data.**
- `bh` matched statsmodels.
- `ntile` and `runs` behaved as documented.
- `nested_bayes` agreed with a two-stage estimate, and `single_bayes` with a statsmodels mixed model.
- `hmetad` recovered M-ratios of 0.6 and 1.0 (estimates 0.57 and 1.03).
- The time-frequency code placed a 20 Hz signal at 20 Hz.

**Claims file.** I found no misreading of the paper or supplement. The late-interaction criterion is ambiguous about what "direction" is measured on (B1).

I found no leakage between training and test data, since no claim uses a predictive model, and no unit errors.

## C. What I could not check

- **The authors' repository.** It was not supplied, so every "code" citation is taken on trust. This covers the priors, rounding, hand exclusions, left/right coding and EEGLAB settings. Printing the cited lines would help, above all those defining `dir` and `click`, because the response-bias outcome rests on them.
- **Movement onsets later than 6 s.** They are not stored separately. A per-participant count, if recoverable, would settle B2.
- **Reading T-a (all trials).** It cannot be run, because behaviour exists only for trials kept after EEG cleaning.
- **The brms, JAGS and EEGLAB ports against the originals.** A side-by-side result for one model and one channel would allow it.
- **Runs near the 50 ms limit.** Printing q per sample for 450 to 700 ms would show how fragile the late interaction is.
- **Real data.** As instructed, I did not download the recordings or rerun the notebook.
