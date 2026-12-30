I've updated `claims/gillespie-2024.yaml` to pilot-20 for both datasets. It needs a second-reader check before an attempt: the last `checks` entry (2026-11-26, `ready: true`) covers the old version. I kept that entry as history, and the header says so.

**Text read:** the eLife version of record, with main text, Methods, all legends including figure supplements, reviews and author response. No supplement is missing. No PDF was supplied, so no value comes from a figure. I also read the paper's code and the public 2021 code it builds on. For the datasets I saw only titles, descriptions and version numbers.

**Counts**

| | Claims |
|---|---|
| Total | 36 (2 of them link claims) |
| With a quote | 35 (the other, `fig4g-control-replay-glm`, is `inferred`) |
| With statistics | 19 |
| With a criterion | 36 |
| With expected values | 8 |
| On both datasets / 000629 only / 000115 only | 18 / 9 / 9 |

The checker finds every quote. It still exits with 6 "value not found" reports, all p-values printed with trailing zeros (such as 6.790 × 10⁻⁷). I confirmed each one in the text.

**What changed**
- **Ids:** all 35 are kept. `trialwise-rate-dwell-correlation` is new; the last check had listed it as missing.
- **Datasets:** the neurofeedback cohort's claims were "data elsewhere" and now rest on 000629, alone or with 000115.
- **Replay:** there is now one rule instead of two readings, because the 2021 code shows how the 0.8 threshold is applied.
- **SWR (sharp-wave ripple) threshold:** it is taken over the whole epoch, as the Methods say. The version using immobile times only is now a variant.
- **Invented limits:** these are gone from six claims (`fig2s1a`, `fig2s1b`, `fig2b-manipulation-timecourse`, `fig2s1g`, `trialwise-pre-post-correlation`, `fig4g-manipulation-replay-glm`). Each now cites the paper or code, or names its readings.
- **Figure 5:** search, redundant, repeat and error trials are now defined from the Results and code.

**Left open by the paper, with the readings named**
- **Stable period, if the files don't mark it:** from the first day at maximum threshold, or the last 7 to 10 training days.
- **Control epochs, if unmarked:** all full delay-task epochs, or those minus forage-assist and no-delay epochs.
- **Head speed:** the dataset's own speed, or one computed from LED position; a rat's mean speed is the median or the mean over trials.
- **Predicted wait (`fig2s1b`):** the rate of that size bin, or of that size and larger; early training is the first 7 days, or the "early" phase.
- **"Approximately twice" (`fig2c`):** three ways of taking the ratio.
- **Post-reward cohort comparison (`fig2b`):** each rat's valid bins or shared bins; cohort means or every rat.
- **"No extended suppression" (`fig2s1g`):** compared with the delay-trial pre-reward rate, or with the later part of the same curve.
- **Upcoming-arm replay (`fig4g`, neurofeedback cohort):** in every rat, or on average.

**Missing from the paper**
- The SWR detector, position-processing and trial-parser code is not public.
- There are no values for the rate and dwell-time correlations.
- There are no tests or limits for "much faster", "rarely", "stable", "substantially" or "approximately matched".

**For the next reader:** `questions/gillespie-2024.yaml` has an unanswered question on `fig1s1c-prereward-dwell-matched`, and it quotes a measured result (10.2% against a 10% limit). I saw that value, so I left the claim's measure and limit unchanged and said so in the file. A reader who has not seen the value should answer it.
