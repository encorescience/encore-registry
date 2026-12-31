The attempt is recorded and handed over for verification: 19 of 21 claims reproduced, 1 partially reproduced, 1 not reproduced and none blocked. The final `entry.py all` finished with 0 errors. Nothing is committed.

## 1. Outcomes

"Assumed" means the outcome changes with which deposited intervals are used.

| Claim | Outcome | Measured (paper) |
|---|---|---|
| table1-patient-link (added by me) | reproduced | age and sex 30/30, HFO counts 29/30 |
| rate-median-all | reproduced, assumed | 0.775, IQR 2.58 (0.77, 2.6) |
| fig1b-rate-younger-higher | reproduced | 2.39 vs 0.64, P = 0.022 (0.021) |
| rate-focal-generalized | reproduced | P = 0.526 (0.526) |
| rate-structural-genetic | reproduced | P = 0.227 (0.240) |
| rate-csws-highest | reproduced | 6.07 (6.1) |
| rate-seizure-frequency | reproduced | P = 0.42 in all patients; 0.55 and 0.87 in the subgroup readings |
| table2-csws-age | reproduced, assumed | 6.56 and -1.44 (6.5, -1.5) |
| table2-seizure-frequency-rba | reproduced | P = 0.11 and 0.84 |
| fig2a-reliability-10min | **partially reproduced**, assumed | 93%, IQR 50, 13/26 (100%, 50, 15/26) |
| fig2b-reliability-10min-age | **not reproduced**, assumed, seed-sensitive | P = 0.045 (0.208) |
| fig2c-reliability-rate | reproduced | r = 0.743 (0.721) |
| reliability-5min-age | reproduced, assumed, seed-sensitive | 90 vs 33%, P = 0.045 (93 vs 33, 0.023) |
| reliability-5min-worse-than-10min | reproduced | P = 0.0036, 9 patients (0.004, 10) |
| hfo-characteristics-medians | reproduced, assumed | 112.6 Hz, 43.5 ms, 20.5 µV (same) |
| fig3a-frequency-age | reproduced, assumed | r = -0.562 (-0.558) |
| fig3bc-duration-amplitude-age | reproduced | P = 0.65 and 0.44 |
| snr-rba-medians | reproduced, assumed | 9.41 and 1.40 µV (9.4, 1.3) |
| fig3d-snr-age | reproduced, assumed | r = 0.376 (0.37) |
| fig3e-rba-age | reproduced | r = -0.448 (-0.463) |
| fig3f-snr-rba | reproduced, assumed | r = -0.442 (-0.453) |

- **The two reliability shortfalls are probably not the paper's fault.** If an odd last 5-min interval is dropped, both claims give the paper's printed values. The claims file does not let that variant decide.
- **The 5-min age claim is weak.** With the reading that passes, only two of the five seeds give P below 0.05.

## 2. Dataset, assumptions and questions

**Problems in the data**
- **Extra intervals (major):** there are 227 intervals where the paper has 211, with nothing marking the difference. Two of patient 22's extra ones hold large artefacts.
- **Event columns (major):** `fmax_FR` is 300 in every event without a trough, which is undocumented. Two amplitude columns share one description but hold different values.
- **Clinical variables (major):** seizure frequency, epilepsy type, CSWS and aetiology class are only in the paper's Table 1.
- **Minor:**
  - Three pathology entries differ from Table 1.
  - The task JSON gives the wrong sampling rate for two raw recordings.
  - 2.8% of accepted events overlap an accepted event in the matching channel of the other hemisphere, which the paper says were rejected.
  - The dataset does not name its paper.

**Assumptions**
- **Rates and HFO measures** use Table 1's intervals and channel. I inferred the intervals from its counts. Several sets fit for six patients. For patient 22, Table 1's event measures picked the set, so agreement there is partly built in.
- **Reliability** uses all deposited intervals, because only they give the paper's N of 26.

**Questions for the paper's authors**
- Which intervals were used, and why were the others left out?
- How was the reliability computed (intervals, odd last interval, pooling)?
- What are the window and filter for ripple band activity? My values are above Table 1's in every patient, by a median of 0.09 µV.
- Is the HFO frequency the mean of `fmax_FR` and `Ftrough`? That matches Table 1 within 0.5 Hz for all 30 patients.

**Questions for a reader:** one, filed for both fig2a and fig2b: should dropping an odd last interval be allowed to decide?

## 3. Protocol points

1. **Clinical values printed only in the paper:** it is unclear whether they count as outside data. I marked those six claims `with_inputs`, the others `with_labels`, and added a link claim. These edits touch `data` and `depends_on` in the claims file, but no statement, expected value or criterion.
2. **Deposit larger than the paper's sample, unmarked:** there is no rule for this. I ran both selections everywhere and adopted one per group of measures.
3. **A criterion that excludes a variant the data support:** I scored it as written and asked a reader, although this is not strictly a misreading of the paper.
4. **"Reproduced under any reading" against "the outcome all readings give":** these rules conflict. I followed each claim's own criterion.
5. **Seed-sensitive claims near P = 0.05:** the claim's own seed decides, even when most other seeds disagree. I followed that and flagged both claims.
6. **Format of the questions file:** it is not documented. I took the fields from `tools/build_site.py`.

## 4. Runtime and failures

- The notebook takes about 3 minutes, one of them streaming 14 GB. The work ended at 11:22 UTC, well before the limit.
- No analysis failed. Europe PMC returned an error for the paper's XML, so the notebook reads it from NCBI.
- `tools/claims_check.py` only printed its usage text, so the quote check was not re-run. I did not change any quotes.
- For the linear model I used ordinary least squares in place of SPSS. The trimming rule comes from the [IBM SPSS Statistics Base 26 manual](https://public.dhe.ibm.com/software/analytics/spss/documentation/statistics/26.0/en/client/Manuals/IBM_SPSS_Statistics_Base.pdf).
