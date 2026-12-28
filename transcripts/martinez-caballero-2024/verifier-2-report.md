# Verifier report, round 2

The claims file has 27 claims and the attempt record has 27 outcomes, with the same ids: 23 reproduced, 4 partially reproduced, none blocked. I did not download the data or re-run the notebook. Cell indices start at 0 in the round-2 notebook.

## 1. Outcomes and assumptions

I agree with all 27 stated outcomes. Each follows from its criterion and the printed outputs. The notebook summary and the README table match the record, including the four outcomes marked as assumptions.

| Outcome with `assumed: true` | Stated? | Reasonable? |
|---|---|---|
| `fig1b-open-arm-entries-percent` (partial) | Yes: `PEOA` as deposited, and Bonferroni over six pairs | Yes. `PEOA` gives the printed r = 0.342 and the recomputed column gives 0.308 (cell 41). As deposited, the claim is partial under both families. It would be reproduced only with recomputed values and three pairs. |
| `epm-latency-total-entries-ns` (reproduced) | Yes: `TOTALE` as deposited | Yes, but the outcome is fragile. p = 0.064 as deposited, 0.017 with both implied totals, 0.029 or 0.034 with one changed, and 0.10 without the two mice (cell 50). The paper's non-significant result fits the deposited totals better, but does not show that they are correct. |
| `fig2-social-interaction` (partial) | Yes: six pairs | Yes, but not decisive. Vehicle against control is p = 0.097 over six pairs and 0.049 over three (cell 54). The record, notebook and README all say the outcome depends on this. |
| `table3-open-arm-measures-intercorrelated` (reproduced) | Yes: `PEOA` as deposited | Yes, and well supported. All six r are within 0.0005 of print. The recomputed column gives 0.912 for one pair, outside tolerance (cell 103). |

No other outcome needs the flag. The CPP outcomes hold with 39 and 37 mice, and the deposited `PREC` gives the paper's F values. `fig1a` is partial under both families.

I found no place where the analysis departs from the claims file, and no misreading of the paper in the claims file.

## 2. Text against outputs

The numbers in the "Result" conclusions, Summary, README and record notes match the outputs. The sentences below are inaccurate or go beyond what is printed. None changes an outcome.

- **Cell 5:** "Four problems follow, each in a cell of its own." Six cells follow with problems (6, 8, 10, 11, 12 and 14), and the Summary lists six.
- **Cell 17:** "Results under both readings are given for every claim." Cells 63 and 74 give corrected p over six pairs only, as their criteria require. The correlation and absence-by-ANOVA claims have no Bonferroni family.
- **Cell 111:** "The paper's F values for entries and social interaction, and its table value for attack, are found exactly." This is true of entry counts. The fourth partial claim, the percentage of entries, has F = 5.256 against a printed 5.526 (cell 41), and the Summary does not say so.
- **README:** "repeated rows and columns". Cell 3 checks repeated rows. Cell 6 compares columns only between the two 7-NI groups. No general check for repeated columns is printed.
- **Cell 110 and finding 12:** "The SEMs of Table 1 are the SD divided by the square root of n - 1." Cell 109 tests four vehicle SEMs. Others I worked out from the printed SDs also agree, so the statement is probably right, but the notebook shows only four.
- **Finding 12:** it names cell 109, which does not print r = 0.426 or 0.479. Those are in cells 85 and 97.
- **Cell 51, the `epm-latency-total-entries-ns` deviation and finding 3:** these say what the readme gives for `TOTALE`, and that it is silent on the filled-in splash values. The notebook does not print the readme text. Cell 14 shows only that `TOTALE` is listed.

One omission: neither cell 61 nor the `fig3b-tst-latency` notes say that p = 0.0024 misses the printed p < 0.002. The criterion does not require that bound.

**Round-1 reasons.** All 27 are in my own words. 24 are verbatim. The other three (`fig1b`, `epm-latency-total-entries-ns`, `fig2`) are verbatim with accurate quotations from B1 to B3 added, and "Reproduced, insecure" moved in from my outcome column. All outcomes and `agrees` values are recorded correctly. The author's responses describe changes that are present in the files.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1, total entries in two mice | Resolved as far as the files allow. Cell 50 has the variants I asked for and cell 8 lists all 44 mice. The caveat is in the conclusion, Summary, README and notes. The exact p for changing the second mouse alone is 0.034; my 0.035 came from rounded summaries. |
| B2, choice of Bonferroni family | Resolved. The dependence is stated wherever the `fig2` outcome is discussed. |
| B3, families also differ for the recomputed percentage | Resolved (cells 15, 17, 42 and 111, and the notes). |
| B4, F of 5.256 against 5.526 | Resolved. Exchanged digits are now called possible, not shown. |
| B5, dependence on the post-hoc test | Resolved (cells 42, 55 and 111, and finding 7). |
| B6, 33% to 66% rule on one compartment | No change was needed. The limit is stated and the outcomes hold both ways. |
| B7, Welch p = 0.045 for open arm latency | Resolved. It is stated in cell 51 and the notes. |
| B8, wording in cells 4 and 5 | Resolved. Both errors are corrected. Cell 5 still has the wrong count of problems given above. |

B6, B7 and B8 have no explicit response in the record.

**What remains that bears on a conclusion**

1. Whether `TOTALE` or `PEOA` is wrong in the two mice. This decides `epm-latency-total-entries-ns`, and bears on `fig1b` together with the choice of family.
2. Which Bonferroni family, or which other post-hoc test, the paper used. This decides `fig2`, and bears on `fig1b`.

Both need an answer from the authors, and both are recorded as questions. No further analysis of these files would settle them.

## 4. Critical findings

One finding is rated `critical`: number 1 in the list.

**Finding 1, `LDIPS` copied between the 7-NI groups**

- **Does the output show it?** Yes. The finding names `finding-ldips-copied`, which is cell 6. That cell prints the same 12 values in the same order for both groups, and reports 12 of 12 equal rows for `LDIPS` against at most 1 in any other column.
- **What is inferred?** That one group's data are missing and the other's stand in their place. This is the sensible reading, since 12 ordered matches by chance are not credible. The output cannot show which group is wrong. The statement that the files do not say so rests on the readme, which is not printed.
- **Is `critical` right?** Yes. One group's values are filed under another group, each value looks plausible, and no flag marks the problem. Any comparison using hole-board latency in these groups would be wrong. No claim uses the column, so no outcome is affected.
- **Versions:** the finding gives no `versions` or `fixed_in`, so there is nothing to check.

I would not raise any other finding to `critical`. Finding 2 (`PEOA` against `TOTALE`) is correctly `major`: the mismatch can be seen from the deposited columns, and it changes a main analysis.
