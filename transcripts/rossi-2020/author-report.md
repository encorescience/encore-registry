# Rossi et al. (2020) on PHYSIONET:mmash 1.0.0: author report

All 24 claims were tested and none is blocked: 7 reproduced, 11 partially reproduced, 6 not reproduced. The entry passes `check` and a clean run, and the handover package is built. Nothing was committed, and I did not verify my own work.

## 1. Outcomes

"A" means the outcome rests on an assumption; "S" means it changes with the random seed.

| Claim | Outcome | Main numbers (paper in brackets) |
|---|---|---|
| `data-5min-windows` | Reproduced | 6154 windows by clock time (6130) |
| `preproc-artifact-fraction` | Partially, A | kamath rule 2.33 ± 4.37% (2.18 ± 1.29) |
| `table1-sdnn-descriptive` | Partially | 5 min 85.0 ± 47.6 ms (72.7 ± 30.2); order holds |
| `table1-sdnn-agreement-no-missing` | Partially | trends hold; 3 of 20 values within tolerance |
| `table1-sdnn-agreement-70-missing` | Partially, A | trends hold; 2 of 20 |
| `table2-rmssd-descriptive` | Partially, A | 5 min 55.0 ± 45.0 ms (42.5 ± 20.8) |
| `table2-rmssd-agreement-no-missing` | Partially | every effect size (ES) trivial; 7 of 20 |
| `table2-rmssd-agreement-70-missing` | Partially, A | trends hold; 3 of 20 |
| `sdnn-2min-small-es` | Partially | largest ES 0.245 (0.38) |
| `sdnn-1min-larger-es` | Not reproduced, A | smallest ES 0.271 (0.45) |
| `sdnn-no-systematic-error` | Reproduced, A, S | 0 of 21 rows significant with n = 22; all 21 with windows as the unit |
| `rmssd-30s-trivial-es` | Reproduced, A, S | met by 2 of 72 combinations; the main reading gives partially |
| `rmssd-no-systematic-error` | Not reproduced | 12 of 33 rows significant with n = 22; all 33 with windows |
| `rmssd-70-short-small-es` | Not reproduced, A | ES 0.133 and 0.176 (0.22 and 0.31) |
| `sdnn-bias-grows-shorter-window` | Reproduced | holds at all 7 missing-value levels |
| `sdnn-window-length-over-missing` | Reproduced | ES rises by at least 0.395 with window length, at most 0.221 with missing values |
| `missing-values-small-effect` | Reproduced | SDNN ES rises by at most 0.198, against a bound of 0.2 |
| `es-change-rmssd-vs-sdnn` | Not reproduced, A | rMSSD 0.061, SDNN 0.100 (0.12, 0.04): order reversed |
| `rmssd-es-increase-50-70` | Partially, A | 0.032 and 0.062 (0.05 and 0.15) |
| `table3-spearman-5min` | Not reproduced, A | SDNN with LF 0.898, above VLF 0.876 |
| `table4-5min-spectrum` | Partially, A | shares match only with windows by summed beat time; powers do not |
| `fig1-ultrashort-lose-vlf` | Reproduced | LF and HF ES at most 0.217 |
| `table4-vlf-totalpower-es` | Partially | ES classes hold; the trivial rows differ |
| `table4-missing-shifts-bands` | Not reproduced | VLF and LF/HF fall, but LF does not at 4 to 2 min |

The weakest "reproduced" outcomes are `sdnn-no-systematic-error`, `rmssd-30s-trivial-es` and `missing-values-small-effect`.

## 2. The dataset, assumptions and questions

**Dataset findings**
- **Major:** the "continuous" RR recordings are not continuous. In all 22, about 26 s of beats are followed by about 7 s with none, every 33 s. The beats cover 15.7 to 19.1 h of recordings that span 23.1 to 25.6 h. Neither the dataset page nor the paper mentions it.
- **Minor:**
  - Users 8 and 9 have day 2 coded as -29.
  - User 18 has age 0; the paper's mean age is that of the other 21.
  - User 21 has no `saliva.csv`.
  - User 4's intervals are irregular without explanation (21% flagged).

**Paper findings**
- Table 4's row for 4 min at 0% is the 5 min spectrum with its lowest frequencies cut: VLF and total power both drop by exactly 357.56.
- The printed means in Tables 1 and 2 do not match the printed bias.

**Main assumptions**
- Intervals still implausible after interpolating timestamps are left missing.
- The systematic error test for SDNN uses participants as the unit.
- Where the paper is silent, the main reading uses the malik rule and clock-aligned windows.

The burst model is not an assumption: its parameters come from the paper's reference 23.

**Questions for the paper's authors** (in the `methods_unavailable` finding)
- Which ectopic rule and library version were used?
- How were long gaps and user 4 handled?
- How were the 5 min windows placed?
- Was rMSSD taken across removed beats?
- How was the periodogram scaled, and on what frequency grid?
- What test, unit and n lie behind "not statistically significant"?
- How was the ES change computed?

I asked a reader no questions.

## 3. Protocol points

1. **Which reading decides.** Criteria say a claim holds under "one combination of readings", but not which reading sets the outcome when none meets it. I used a main reading, fixed after counting windows and before computing any HRV value.
2. **Readings against variants.** The protocol does not say whether a claims file's "variants" can decide. I let only readings decide. I wrote that rule after a first exploratory run; it changes no outcome.
3. **Many readings.** With up to 72 combinations, "any one matches" is lenient. I reported how many match each time.
4. **Partial outcomes.** `preproc-artifact-fraction` has no rule for a partial result. I used partially reproduced because only the mean matches.
5. **Seeds.** One simulation serves many claims, but each claim must have its own seed. I re-ran it per claim, which adds run time.
6. **Seeds and readings.** It is unclear whether `seed_sensitive` refers to the main reading or the final outcome. I used the final outcome and put main-reading flips in the notes.
7. **Absence claims.** The protocol says to judge on the paper's test alone, but the paper names no unit for it. I followed the claims file and step 1.6.
8. **Reference 23.** The claims file header names the wrong journal; it is Sensors 19(14) 3163. I noted it here, as it affects no claim.
9. **Cited methods papers.** The protocol does not say how to record one that was read. I listed it under `inputs`.

## 4. Runtime and failures

- The clean run took 13 minutes. The work was finished by about 14:50 UTC, well before the 17:35 cutoff.
- During development, three notebook runs stopped on my own errors: one wrong function signature and two divisions by zero in near-empty windows. All are fixed.
- The library's acar rule flags 97.8% of beats, because it flags everything after nine missing beats in a row. It is reported but not used further.
- Europe PMC returned a server error for reference 23, so I read it from NCBI and MDPI.

The record is `attempts/rossi-2020-01.yaml`, the entry is `entries/rossi-2020/`, and the handover package is in `executed/rossi-2020/handover/`.
