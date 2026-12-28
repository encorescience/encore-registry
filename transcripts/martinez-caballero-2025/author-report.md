I tested 21 of the paper's 23 claims on ZENODO:23645920: 20 are reproduced and one is partially reproduced. The other two are blocked because their data are not in the record. The entry passes `check` with 0 errors, runs in 14 s from a clean environment, and the handover package is built. Nothing is committed.

## 1. Outcomes

† marks an outcome that rests on the assumption about the Bonferroni tests (section 2).

| Claim | Outcome |
|---|---|
| fig2a-visd-reduces-open-arm-time | Partially reproduced † |
| fig2a-exercise-stress-not-different | Reproduced |
| table1-closed-and-total-entries-increase | Reproduced |
| epm-closed-arm-latency-welch | Reproduced |
| fig2b-visd-shortens-dip-latency | Reproduced † |
| fig2b-exercise-prevents-dip-latency-effect | Reproduced † |
| fig2c-fewer-dips-exercise-stress | Reproduced |
| dip-frequency-anova-no-effect | Reproduced |
| fig2d-grooming-frequency-main-effects | Reproduced |
| fig2d-visd-or-running-alone-reduce-grooming | Reproduced † |
| fig2d-exercise-prevents-grooming-reduction | Reproduced |
| fig2d-exercise-stress-grooming-like-non-stressed | Reproduced |
| fig2e-exercise-increases-grooming-time | Reproduced |
| fig2e-exercise-stress-groom-longer | Reproduced |
| grooming-latency-no-effect | Reproduced |
| fig2f-visd-or-running-alone-raise-di | Reproduced † |
| fig2f-exercise-prevents-di-increase | Reproduced † |
| fig2f-exercise-stress-di-like-control | Reproduced |
| tables2-new-object-explored-more | Blocked, `data_missing` |
| tables2-latency-only-visd | Blocked, `data_missing` |
| figs1-social-interaction-no-effect | Reproduced |
| fig3-cpp-days-effect | Reproduced |
| fig3-cpp-only-running-group | Reproduced |

- **The partial outcome:** the interaction is F(1,45) = 3.911, exactly the paper's value, but its p is 0.054 and the paper states p < 0.05.
- **Weak absence claim:** the "no effect on dip frequency" result depends on the sums of squares. Exercise has p = 0.047 under Type II.
- **Weak group contrast:** "only the running group acquires place preference" holds by the criterion. However, VWR+VISD has p = 0.063, and p = 0.030 in a paired t test.

## 2. Dataset, assumptions and questions

**Dataset**
- It is the table the paper analysed. Every F the paper prints for the tested claims comes back to three decimals, with outliers already removed.
- The object exploration times, frequencies and latencies are missing (major finding).
- The minor findings are:
  - The 11 measures tested have 27 unexplained blanks, against ten outliers listed in Table S1.
  - Table S1 puts one grooming outlier in VWR+VISD, but the blank is in Control+VISD.
  - The readme does not describe `DIPS` and gives no units.
  - The table has no mouse identifiers.

**Assumption**
- I assumed the Bonferroni tests compare groups within one level of the other factor, which leaves p unchanged.
- This gives the paper's significance level for all nine pairs it reports. Correcting over all six pairs gives it for two.
- Under the six-pair reading, the six marked outcomes would be weaker.

**Question for the paper's authors:** which comparisons does the Bonferroni correction cover?

**Questions to a reader:** none.

## 3. Points where the protocol was unclear

1. **Several readings of an absence claim.** The protocol says the several-readings rule does not apply to absence claims, but the claims file names Type II as another reading for main effects. I judged on Type III, which alone matches the paper's main-effect F values, and showed Type II.
2. **Choices settled by the data.** The protocol covers choices settled by the paper or assumed, but not ones shown by reproducing the paper's exact F values. I treated the outlier reading and Type III as established, not as assumptions.
3. **Mismatch between Table S1 and the file.** This could be a finding about the paper or about the data. I followed the rule that a mismatch between files and paper is about the data, and said Table S1 may be the mistake.
4. **Severity of unexplained blanks.** The table does not clearly cover values removed before deposit. I rated it minor, because the paper's results still come back.
5. **Reference values from the paper.** "No embedded numbers" does not say whether the paper's published statistics may be typed in for comparison. I included them only as labelled reference values; they enter no computed result.
6. **Blocked claims.** The protocol does not say whether a blocked claim should point to a notebook cell. I pointed both to the cell that shows the missing columns.

## 4. Runtime and failures

- The work took about 8 minutes, from 13:11 to 13:19 UTC.
- One development script failed on a type error in my outcome function. I fixed it before the notebook was built.
- The body of Table 1 is not in the paper text supplied, so its F values could not be compared.
