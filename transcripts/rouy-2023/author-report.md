The attempt on rouy-2023 is finished and handed over. Of its 29 claims, 19 reproduced, 7 partially reproduced, 1 did not and 2 are blocked. The final clean run and the entry's check gave 0 errors. I did not verify my own work, and nothing is committed or pushed.

## 1. Outcomes

Measured values are followed by the paper's in brackets where they matter.

| Claim | Outcome | Main result |
|---|---|---|
| table1-groups-matched | blocked (data_missing) | education and IQ not shared; age agrees |
| table1-depression-insight | blocked (data_missing) | questionnaire scores not shared |
| excluded-onsets-more-in-ssd | reproduced | 7.1% in controls, 15.5% in SSD, p = 0.017 |
| changes-of-mind-similar | reproduced | 8.3 and 10.5% before the response, 10.8 and 10.7% after |
| accuracy-matched | reproduced | 0.728 and 0.737 |
| motion-variance-lower-in-ssd | reproduced | 1.53 and 2.04, p = 0.0008 |
| confidence-level-and-variability-similar | reproduced | means 0.709 and 0.712 |
| movement-onset-similar | reproduced | p = 0.71 (correct), 0.60 (incorrect) |
| response-side-bias-ssd | **not reproduced** | same size, opposite side: 60.2% right clicks in SSD |
| fig1b-mratio-similar | reproduced | 0.604 and 0.529, BF 0.24 |
| fig1c-confidence-falls-with-onset | reproduced | slope -0.037 |
| fig1c-onset-less-predictive-in-ssd | reproduced | interaction 0.020, evidence ratio 18 |
| figs1-confidence-history | reproduced | effect 0.196, no group difference |
| correctness-electrodes | reproduced | exactly Cz, C1 and C2 |
| fig2-correctness-effect | partial | peak at 102 ms (266); other values within tolerance |
| fig2-no-blunted-ern | reproduced | BF01 = 50 |
| fig2-no-group-effect | reproduced | BF01 = 10.8 |
| correct-trials-share-similar | reproduced | 73.7 and 72.8% |
| confidence-electrodes | partial | all eleven found, plus C4 |
| fig3-confidence-effect | partial | period matches; peak at 266 ms (102), amplitude there 0.11 µV, outside tolerance |
| fig3-confidence-no-group-interaction | reproduced | BF01 = 7.3 |
| fig3-confidence-no-group-effect | reproduced, seed-sensitive | BF01 3.16; one of five seeds gives 2.995, under the limit of 3 |
| onset-electrodes | reproduced | exactly the ten electrodes |
| fig4-onset-effect | partial | ends at 641 ms (742) |
| fig4-early-interaction | partial | ends at 133 ms (289) |
| fig4-late-interaction | partial, with an assumption | ends at 547 ms (688) |
| fig4-confidence-covariate | partial | ends at 227 ms (133) |
| figs2-timefreq-confidence-no-group-difference | reproduced | smallest adjusted p 0.13 |
| figs3-timefreq-correctness-no-group-difference | reproduced | smallest adjusted p 0.9995 |

## 2. Dataset, assumptions and questions

**Critical problems, all in ds004368**
- S25 is stored twice, as two identical sessions.
- The behaviour stored for S16 is shifted by 34 trials.
- The labels of channels 35 and 43 are wrong in all 17 patients.

**Major:** the behaviour of trials removed in EEG cleaning (1,729 of 11,580), the mouse trajectories and the questionnaire scores are in neither dataset.

**Minor**
- 50 Hz noise remains in the epochs and shifts some peaks and period limits.
- The trial table and the raw event codes are not described.
- There are errors in raw onset times, channel names and one age.
- Participant counts differ from the README.

**Paper and code**
- The "left" bias in the paper is a bias to the right; its -0.32 comes from a formula in the code that counts left as positive.
- The correctness and confidence peak times look interchanged, and two of the Figure 4 periods may be too. The authors' own figures agree with their text, so a slip would predate the figures.
- The Methods and the code differ on trial selection, priors and the Figure 4 baseline.

**Assumption:** for the late interaction, group effects are read inside the significant cluster. The code's rule puts the peak at 914 ms, outside it, where the claimed direction would not hold.

**Questions for the paper's authors**
1. Could the significant periods contain non-significant samples, and what was the rule for choosing electrodes?
2. When were the late-interaction effects (0.38 and 0.34 µV) measured, and was the peak search limited to the cluster?
3. Was behaviour computed only on trials kept after EEG cleaning, and which priors and standardisation did the confidence history model use?
4. Were the peak times and periods above interchanged?

I asked a reader no questions.

## 3. Protocol points

1. **Bounded quantities.** There is no rule for a value the data can only bound (late onsets). I tested with the available limit and reported the bounds.
2. **Several significant runs.** "The significant period" is undefined when there is more than one. I used the span from first start to last end and listed each run.
3. **Peak outside the cluster.** Nothing says where to read an effect in that case. I recorded the assumption above.
4. **Several fits per claim.** The seed rule covers one fit. I used the claim's seed for all of its fits.
5. **Seeds that straddle a threshold.** The case of one seed in five crossing is not clearly covered. I judged on the claim's own seed and flagged it seed-sensitive.
6. **Duplicated recordings.** No finding kind fits, so I used `other`.
7. **Severity.** It is unclear for a fault that shifts results but is easily filtered out (mains noise). I chose minor.
8. **File ids in the header.** Listing every file there is impractical. I printed them in a cell.
9. **Code meanings from the task script.** No data label covers this. I listed the script as an input.
10. **Text-only edits.** They require a full rerun, about 25 minutes here. I did it.

I read only the first part of `docs/design.md`, not all of it.

## 4. Runtime and failures

- **Runtime:** the final run took 1,466 s (about 24 minutes) and ended at 17:10 UTC.
- **Repeatability:** apart from timings and one corrected line, its output matches the previous full run. All 32 plots are byte-identical to the ones I opened and checked from that run.
- **Model fits:** 34 fits, with 0 to 2 divergences each and R-hat at most 1.008.
- **Fixed along the way:** a dropped download connection (retries added), a singular matrix in the mixed models (optimiser bounds added), my first trial numbering, and overlapping plot labels.
- **Not finished:** nothing failed in the final run, and no claim was stopped for time.
