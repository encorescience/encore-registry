## A. Outcomes

The claims file has 21 claims. The notebook treats all 21 as tested and none as blocked. My outcomes are 20 reproduced and 1 not reproduced.

"T1" means the runs and channel of Table 1. "ALL" means every deposited run.

| Claim | My outcome | Reason |
|---|---|---|
| table1-patient-link | reproduced | Age and sex agree for 30/30. HFO counts agree for 29/30, and the criterion needs 27 (cell 14). Only sub-22 differs (21 against 13). |
| rate-median-all | reproduced | T1, busiest channel: median 0.775, iqr 2.580, both in tolerance (cell 16). With ALL the iqr is 2.268, out of tolerance, which would be partial. |
| fig1b-rate-younger-higher | reproduced | T1, reading a: P = 0.0222, medians 2.39 and 0.64, iqrs 3.79 and 0.53, all in tolerance (cell 18). ALL also passes. |
| rate-focal-generalized | reproduced | P = 0.526 with T1 reading a. No selection or rate reading is significant (cell 20). |
| rate-structural-genetic | reproduced | P = 0.227 with T1 reading a. No reading is significant (cell 22). |
| rate-csws-highest | reproduced | CSWS median 6.07, iqr 4.66, above every comparison group (cell 24). This holds for medians only: one patient without CSWS (6.85) exceeds three of the four CSWS patients. |
| rate-seizure-frequency | reproduced | All patients: P = 0.422. Subgroups: P = 0.554 (n = 11) and 0.871 (n = 16). No reading is significant (cell 26). |
| table2-csws-age | reproduced, fragile | T1, reading a: CSWS 6.56 (P = 3e-6), older −1.44 (P = 0.045) (cell 28). With ALL, the older-group P is 0.0498 to 0.057, so three of four variants would be partial. |
| table2-seizure-frequency-rba | reproduced | Log seizures P = 0.112, RBA P = 0.844 (cell 30). Seizure frequency becomes significant only under rate reading b, which was not adopted. |
| fig2a-reliability-10min | reproduced | ALL, odd interval dropped, pooled, 26 patients: median 100, iqr 50, 15/26 (57.7%), the same for all five seeds (cell 32). Two T1 "odd kept" combinations also meet all three values. |
| fig2b-reliability-10min-age | reproduced, rests on an assumption | Odd interval dropped: 100 (17) against 80 (92), P = 0.208, and no dropped variant is significant (cell 34). With it kept (ALL, pooled), P = 0.039 to 0.058, below 0.05 in four of five seeds. |
| fig2c-reliability-rate | reproduced | r = 0.725, P = 2.8e-5, stable over seeds (cell 36). |
| reliability-5min-age | **not_reproduced**, fragile | With ALL, P < 0.05 in only 1 of 5 seeds pooled and 2 of 5 per pair (cell 38). The usual pooled result is 83 (72) against 33 (47), P = 0.080. The direction matches the paper. The runs that pass depend on the seed, so I do not accept one as the result. |
| reliability-5min-worse-than-10min | reproduced | ALL, dropped, pooled: P = 0.0039, 9 to 10 patients at 100% in every seed (cell 40). Per pair, one seed gives 8 patients, which would be partial. |
| hfo-characteristics-medians | reproduced | T1: all six values are in tolerance (112.6/22.8, 43.5/14.1, 20.5/11.3) (cell 42). They are also in under frequency reading (a). |
| fig3a-frequency-age | reproduced, depends on the measure | T1, mean of stored crest and trough frequency: r = −0.562, P = 0.0015 (cell 44). The two readings named in the criterion fail (r = 0.039 and −0.260). With ALL it is partial (r = −0.493). |
| fig3bc-duration-amplitude-age | reproduced | P = 0.647 and 0.443. ALL agrees (cell 46). |
| snr-rba-medians | reproduced, marginal | T1, more than 3 HFOs, RBA (a): SNR 9.41/5.52, RBA 1.404/0.437 (cell 48). The RBA iqr is 0.037 off, with a tolerance of 0.04. Under ALL the RBA median is out. |
| fig3d-snr-age | reproduced, fragile | T1, n = 29: r = 0.376, P = 0.044 (cell 50). ALL gives r = 0.367, P = 0.0503. With all 30 patients it is not significant. |
| fig3e-rba-age | reproduced | T1, RBA (a), n = 29: r = −0.448, P = 0.015. ALL also passes (−0.424) (cell 52). |
| fig3f-snr-rba | reproduced | T1, RBA (a): r = −0.442 (n = 29) and −0.495 (n = 30), both in tolerance with P < 0.05 (cell 54). With ALL, n = 29, it is not significant (P = 0.077). |

## B. Problems

1. **[affects a conclusion] The 5-min age result depends on the random seed (cell 38).** 2500 products per pair do not fix the outcome. "Reproduced", "partially" and "not" all occur across seeds and selections. Any reported outcome must say this, and must not rest on seed +0 per pair (P = 0.0451).

2. **[affects a conclusion] The choice of runs decides several outcomes (cells 0, 1, 8).**
   - T1 is built by matching Table 1's interval count, HFO count, duration, amplitude and SNR. Agreement of T1 with the paper on those measures is therefore partly circular.
   - The circularity is limited, because 29/30 HFO counts match without any selection of runs.
   - Outcomes that would change under ALL: rate-median-all, table2-csws-age (three of four variants), hfo-characteristics-medians, fig3a, snr-rba-medians, fig3d and fig3f.
   - T1 is reasonable, since the paper reports 1055 min, but each of these must be marked as resting on it.

3. **[affects a conclusion] Different selections are used for different claims (cells 0, 5, 31).**
   - Rates and HFO measures use T1, while reliability uses ALL.
   - The support is real: ALL gives 26 patients with 20 min or more, exactly those with a value in Table 1.
   - It is still an inference made after seeing the data, and the paper never says it used two selections.
   - Under T1 with the adopted "odd dropped" reading, fig2a would be only partial (iqr 36.7).

4. **[affects a conclusion] The first matching set of runs is used without a sensitivity check (`runs_t1 = v[0]`, cell 1).**
   - Six patients have 2 to 8 equally good sets (24, 26, 27, 28, 29, 30).
   - The choice can change RBA, and it changes the T1 reliabilities.
   - Several results sit near a limit: RBA iqr 0.437 (limit 0.44), older-group P = 0.045, and fig3f.

5. **[affects a conclusion] The frequency measure was chosen because it matches Table 1 (cell 5; `load_tables`).**
   - The mean of `fmax_FR` and `Ftrough` is not one of the claims file's two named readings.
   - It is defensible: it fits the wording "crest and trough waves", it is within rounding for all 30 patients, and the header gives stored values priority.
   - Fig3a rests on it entirely.
   - Events with no trough are silently left out of the mean.

6. **[affects a conclusion] The "odd interval dropped" reading was adopted after an amendment prompted by results on the data (claims file header; cell 31).**
   - Under the earlier reading, fig2b would be not reproduced with ALL pooled.
   - I read `getTestReTest.m` at the pinned commit. Its comment does say "event numbers in fix length interval", and its example does pool the percentile.
   - The defined patients also match Table 1 exactly, and 24/26 values agree. I find the reading reasonable, but the dependence must be stated.
   - The claims file's `checks` entry still says Table 1 rules this reading out, which contradicts the header. No later check of the amendment is recorded.

7. **[affects a conclusion, possibly] T1 uses Table 1's channel where it is not the busiest (cell 8).**
   - This applies to sub-14 (15 against 16 HFOs) and sub-25 (24 against 25).
   - The criteria say "channel with the highest rate". T1 runs with their own busiest channel were not run.
   - The rates barely change, but SNR, RBA and frequency for two patients could, and fig3d is at P = 0.044.

8. **[does not affect a conclusion] RBA is above Table 1 in all 30 patients** (median +0.09 µV, cell 5). The paper's exact formula was not recovered. The notebook says so.

9. **[does not affect a conclusion] 534 accepted events (2.8%) overlap an accepted homologous event, although the Methods reject these (cell 12).** The deposited markings are still the right events to use under the claims file.

10. **[does not affect a conclusion] Patient groups for ALL are taken from Table 1's interval counts (`PATIENTS`, cell 32).** By deposited runs, "20 min or more" is 26 patients, not 24, and "more than 20 min" would include sub-30. The adopted group is unaffected.

11. **[does not affect a conclusion] The helper's permutations are not identical to the linked code's (`reliability`).** The code sorts and truncates its permutation bank and compares with no tolerance. On 90 synthetic sparse datasets the difference was no larger than the seed-to-seed difference, and the tolerance changed nothing.

12. **[does not affect a conclusion] The age split at 7 years is exploratory, as the paper says.** The effect is significant at 6 and 7 years but not at 4, 5, 8, 9 or 12. The correlation of rate with age has P = 0.086 (cell 18).

**Checks that passed**
- `signrank` matches scipy. `iqr`, `ols`, `join_intervals` and `reliability` behave correctly on synthetic data. `extrema_frequency` gave 114.6 Hz for a 120 Hz sine, a small bias on a non-adopted reading.
- The archive lists 843 files and 227 runs. All 227 channel tables are identical, with 52 channels, in µV, at 2000 Hz. This confirms the unit left blank in the EDF headers.
- Expected values used in the notebook match the claims file and the paper. I found no quote or expected value in the claims file that misreads the paper.
- There is no training or test split, so no leakage. No claim uses a chance level for a selection.

## C. What I could not check

- **The settled 5-min result.** I did not download the event tables. Needed: cell 38 rerun with far more products per pair (for example 100,000), and the patients whose value flips between seeds.
- **Sensitivity to the matching sets.** Needed: the range of RBA median and iqr, Table 2 P values, and the fig3d to fig3f correlations over all combinations of matching sets.
- **The channel choice for sub-14 and sub-25.** Needed: the HFO measures and fig3 correlations for T1 runs with their own busiest channel.
- **The montage length used for reliability.** `montage` is built from channels that have events, and its length is never printed. Needed: `len(montage)`, which should be 52.
- **The SPSS settings and manual quotation (cell 27).** I did not check the manual. The trimmed and untrimmed results are identical for T1, so the adopted outcome does not depend on it.
- **The figures.** Only the paper's text was available.
