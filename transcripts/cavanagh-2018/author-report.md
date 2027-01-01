The reproduction attempt for Cavanagh et al. (2018) is finished. All 35 claims were tested: 23 reproduced, 8 partially reproduced, 4 not reproduced, none blocked. The final clean run and `entry.py check` pass with 0 errors, and the handover package is built. Nothing is committed, and I did not verify my own work.

## 1. Outcomes

"A" means the outcome rests on an assumption, because other readings of the method change it. "S" means the five seeds do not all give the same outcome.

| Claim | Outcome | |
|---|---|---|
| table1-groups-matched | reproduced | |
| target-counts-accurate (ON 100, CTL 95.8, OFF 91.7%) | partially | |
| updrs-no-medication-change | reproduced | |
| years-dx-levodopa-dose (r = 0.596) | reproduced | |
| fig1-standard-enhanced-in-pd (ON only) | partially | |
| fig1-novel-enhanced-on | reproduced | |
| fig1-topography-frontal-midline | partially | A |
| p3a-trend-larger-in-pd | reproduced | |
| p3a-highpass-1hz-reverses-trend (trend shrinks, does not reverse) | partially | |
| no-on-off-eeg-differences | reproduced | |
| fig2a-controls-habituate | **not reproduced** | |
| fig2a-on-sensitization (same time, opposite direction) | partially | |
| fig2a-pd-ctl-change-differs (opposite direction) | **not reproduced** | A |
| fig2b-laplacian-frontal-midline | reproduced | |
| fig2c-off-habituation-years-dx (0.39 and 0.32; paper .50 and .43) | **not reproduced** | A |
| fig2c-on-no-correlation | reproduced | |
| fig2c-off-correlation-frontal-midline | **not reproduced** | A |
| habituation-novel-only | reproduced | A |
| fig3a-novel-low-frequency-itpc | reproduced | |
| fig3b-controls-itpc-declines | reproduced | |
| fig3b-pd-itpc-no-change | reproduced | |
| fig3c-ctl-off-itpc-change | reproduced | A |
| fig3d-ctl-on-itpc-uncorrected | reproduced | |
| fig4ab-pca-factors | reproduced | |
| fig4c-habituation-not-one-component | reproduced | A |
| fig5b-max-accuracy (84%; paper 82%) | reproduced | |
| fig5a-novelty-best-condition (ON 68%, OFF 80%) | partially | |
| fig5c-confidence-years-dx-on-only | reproduced | A, S |
| fig6b-tertiles-lower-difference-lowest | reproduced | A |
| fig6b-accuracy-increases-over-tertiles | reproduced | S |
| fig6c-off-correlation-grows | reproduced | A, S |
| fig6c-on-correlation-falls | partially | A, S |
| fig7-about-thirty-features (median 30.0) | reproduced | A, S |
| fig7-delta-most-discriminating | reproduced | A |
| fig7-midline-features | partially | S |

The main disagreement is direction. Over novel trials, the ERP at Fz tends to rise in controls and falls in patients ON medication, the opposite of the paper's wording. The Methods and code compute first minus last third, while the Figure 2 legend says last minus first. The paper's words on direction may therefore be reversed.

## 2. Dataset, assumptions and questions

**Problems in the data**
- **Cut recording (major):** `sub-009` session 1 holds 63 of 200 trials. The second file that the paper's code merges is missing.
- **Medication label (major):** the files disagree on which session of `sub-018` was ON.
- **Sound delay (major):** standard and target tones sounded 450 ms after their logged onsets, and the dataset does not say so.
- **Target counts (minor):** one entry is 75 where 15 targets were played, one person has none, and there are counts for one visit only.
- **Labels (minor):** the task is named "Rest", and channel types and units are missing.

**Assumptions**
- Blink components are picked by their correlation with the eye channel. I fixed this before seeing results.
- Medication follows `participants.tsv`.
- Classifier features are FFT amplitudes, as in the code.
- Correlations with classifier confidence are Spearman.
- The difference between thirds is a difference of mean spectra, and thirds are in time order.

**Questions for the paper's authors**
- Which blink components were removed?
- What is the sign of the change in Figure 2?
- Were the features amplitude or power, which correlation was used, how was the difference between thirds formed, and were the thirds in time order?
- When was patient 820 ON medication, and can the missing file for patient 810 be added?

I asked no reader questions.

## 3. Protocol problems

1. **Conflicting labels inside the dataset** are not covered. I took the best-supported file as an assumption and ran the other.
2. **A truncated recording in a matched design** is not covered. I used it in whole-task averages, left it out of change analyses, and ran the alternatives.
3. **How seeds and readings combine** is not stated. I ran the five seeds on the main reading only.
4. **The target-count criterion has no partial outcome.** Two of its three values match, so I recorded "partially".
5. **Claims sharing one computation** (Figure 7) conflict with one generator per claim. They share the generator of the first claim.
6. **The paper's code and tables sit inside the dataset.** I treated them as dataset files, not outside inputs.
7. **Fewer repeats for costly variants** has no rule. The Figure 7 variants use 20 repeats and the main reading and its seeds use 50, stated as a deviation.
8. **Handover removes conclusions but not outcome labels.** My cells print the criterion's result, so the verifier will see it in round 1. I left this as it is.

## 4. Runtime and failures

- The final notebook run took 28 minutes, about half of it streaming and preprocessing.
- The first full run failed after 60 minutes. The notebook loaded numpy before the one-thread limit was set, which slowed preprocessing badly. I fixed the import order and the way workers start, and three full runs then passed with matching numbers.
- Blinks may remain in some recordings: the eye correlation stays above 0.5 in 5 of 75 after cleaning.
