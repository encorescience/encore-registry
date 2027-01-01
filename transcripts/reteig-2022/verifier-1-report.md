**Claims tested:** 27 in the claims file. My outcomes are 26 reproduced, 1 partially_reproduced, 0 not_reproduced and 0 blocked.

## A. Outcomes

"Cell n" is the notebook cell index, counting from 0. Unless noted, values come from the dataset's event codes.

| Claim id | Outcome | Reason |
|---|---|---|
| trial-counts | reproduced | Means are 129.62 and 64.98 over 240 blocks, against 130 ± 13 and 65 ± 6.5 (cell 17). SDs are 17.48 and 8.71; ranges are 78–162 and 39–86. |
| table1-t2-accuracy | reproduced | 24 of 24 means are within 10%; the largest difference is 0.0022 (cell 19). |
| t2-lag-effect | reproduced | F(1,38) = 432.55, p = 2e-22; accuracy is 0.830 at lag 8 and 0.445 at lag 3 (cell 23). |
| t2-no-group-tdcs-effect | reproduced | F(1.75, 66.64) = 2.66, corrected p = .084, so ≥ .05 (cell 25). |
| t2-four-way-interaction | reproduced | F = 7.11, corrected p = .0024 (cell 27). |
| t2-learning-across-sessions | reproduced | The interaction has p = .0195. Under reading (b), baseline only, lag 3 rises by 0.067 and lag 8 falls by 0.0028 (cell 29). The lag 8 part is fragile: 19 of 40 participants go down, and under reading (a) lag 8 rises by 0.005. |
| t2-learning-stronger-anodal-first | reproduced | Three of the four measure and block combinations show a larger change in the anodal-first group. For both measures the largest anodal–cathodal difference is at baseline (cell 31). AB magnitude over three blocks goes the other way (-0.024 against -0.032). |
| t2-session-order-by-stimulation | reproduced | The interaction has p = .023. Main effects are Session order p = .568, Block p = .378 and Stimulation p = .119 (cell 33). |
| t1-mean-accuracy | reproduced | 81.88%, against 82 ± 8.2 (cell 35). |
| t1-lag-effect | reproduced | F = 28.62, p = 4e-6; 0.807 at lag 3 is below 0.830 at lag 8 (cell 37). |
| t1-block-effect | reproduced | Corrected p = .0031; means fall at each step, 0.833, 0.814, 0.809 (cell 39). |
| t1-decrease-across-sessions | reproduced | p = .0019; accuracy goes from 0.8365 to 0.8011 (cell 41). |
| t1-no-group-tdcs-effect | reproduced | Block x Stimulation p = .776 and the three-way term p = .724, both ≥ .05 (cell 43). |
| t1-order-block-stimulation | reproduced | F = 10.05, p = .00017 (cell 45). |
| fig4-no-correlation-tdcs | reproduced | r(37) = .073, p = .661, CI -.249 to .379; within ± .32 and positive (cell 47). It does not round to the printed .02. The task logs give .023. |
| fig4-no-correlation-post | reproduced | r = .091, p = .582 (cell 49). It rounds to .09, not the printed .08. |
| no-signal-inconsistent | reproduced | The CI -.249 to .379 includes 0 and excludes -.45 (cell 51). |
| study1-negative-correlation | reproduced | r(31) = -.4454, p = .0094, CI -.684 to -.120, from the OSF data (cell 53). |
| equivalence-inferiority | reproduced | r33% = .2673 and one-sided p = .0188; p = .0187 with n = 34 and 40 (cell 55). The paper prints p = .038. |
| prediction-interval | reproduced | The interval is -.8243 to -.0520, both bounds within tolerance, and r = .073 lies outside it (cell 57). |
| replication-bayes-factor | **partially_reproduced** | BF0r = 13.60 (14.61 with n = 34 and 40), outside 8.69–10.63 but above 3 (cell 59). The task logs give 9.81, but they are not the dataset and cannot decide the outcome. |
| meta-analysis | reproduced | r = -.176, CI -.396 to .063, p = .148 (cell 61). |
| pooled-correlation | reproduced | r(71) = -.156, CI -.372 to .077, which includes 0 (cell 63). It rounds to -.16, not the printed -.18. |
| pooled-lag3-comparable | reproduced | Only under reading (b), both lags together: 0.654 and 0.637 (cell 65). At lag 3 alone the means are 0.428 and 0.445, so the paper's numbers are not lag 3 accuracies. The studies are still comparable there, differing by 0.017. |
| fig5-larger-spread-study1 | reproduced | SD and range are both larger in study 1 for both sessions, e.g. SD 0.110 against 0.085 and 0.103 against 0.079 (cell 67). |
| overall-not-replicated | reproduced | All six decisions hold (cell 69). |
| s1-side-effects | reproduced | Tingling counts are 35 and 38, the highest in both sessions. Nausea, pain and dizziness are the three lowest (cell 71). |

**Blocked claims:** the notebook treats none as blocked. I queried the snapshot's file list. It has 3012 files and 263 `_events.tsv` files, as the notebook says. The block with no BIDS files (sub-07, cathodal post) is present as `sourcedata/S07/S07_2D_post.bdf`. The README's event codes and the polarity key in `sourcedata/README` match the helper module.

## B. Problems

I found no problem that changes an outcome.

1. **[does not affect a conclusion] Missing trials in the event codes (cells 6, 8, 9, 47).**
   - The codes hold 293 fewer answered trials than the task logs, out of 46,998. Of these, 37 are the start of sub-39's anodal baseline.
   - This shifts the study 2 correlation from .023 to .073, and everything derived from it.
   - It accounts for the Bayes factor missing its tolerance, since the same code gives 9.81 on the logs. The *partially_reproduced* outcome therefore reflects the archived data, not a failure of the paper's analysis, and the write-up should say so.

2. **[does not affect a conclusion] The "0 conflicts" count is weaker than cell 7 says (cell 6).**
   - Differences are counted only inside `SequenceMatcher` "replace" runs, and incomplete trials in such a run are used to excuse mismatches.
   - A miscoded trial aligned as an insertion plus a deletion would be counted as "codes only" and "log only" instead.
   - The effect must be small: log-only trials occur in two blocks (39 trials) and codes-only streams number 20. All 24 Table 1 means also match to three decimals on the logs.

3. **[does not affect a conclusion] An explanation is stated but not shown (cell 6).** The 20 codes-only streams are described as cut off by a crash or stop. The notebook does not print whether they are incomplete or where they fall in the block.

4. **[does not affect a conclusion] Study 1 column and order coding is not sourced (`study1_cells`, cells 53 and 63).**
   - The mappings v/t/n to blocks, b/d to anodal/cathodal, and `First_Session` 1 = anodal first are used without a citation or a stated assumption.
   - The order coding matters only for the pooled correlation. There the logs variant gives -.1755 with CI -.390 to .057, matching the printed -.18 and -.39 to .06, which supports it.

5. **[does not affect a conclusion] The "T1 codes" variant adds nothing for T2|T1 (cells 23–33).** T2|T1 needs both codes, so those lines repeat the main analysis. Cell 14 says this, but the lines should not be read as a robustness check.

6. **[does not affect a conclusion] Sample description differs slightly from the paper (cells 3 and 12).**
   - The paper says six people were excluded for low T1 accuracy after the first session. Only five people in the dataset fall below 0.63 (3, 29, 38, 43, 46). S14, on the code's exclusion list, is absent.
   - sub-03 has both visits, although the paper says exclusions came after the first.
   - The final 40 match the paper's code, session orders, sex and age.

7. **[does not affect a conclusion] Missing p-value note (cell 21 and `show_terms`).** Values printed as "< .001" appear as "p = 0.001" in the per-claim lines. The explanation is given only under the tables.

**Claims file against the paper:** I found no misreading that changes a test.
- It correctly flags the 0.64 "lag 3" inconsistency and the lag 8 "decline" ambiguity.
- The t2-learning-across-sessions criterion accepts any fall at lag 8, however small. The claim passes on -0.0028.

**Checks that passed:**
- **Synthetic tests:** `trials`, `cells`, `anova` and `partial_correlation` behaved correctly. For `anova` I hand-checked the Lag, Session order, Session order x Lag, Block and Session order x Block F values with unequal groups, plus the Greenhouse-Geisser degrees of freedom for the two Block terms.
- **Bayes factor:** `replication_bf0r` agrees with an independent Fisher-z approximation (13.45 against 13.61 at r = .0726).
- **Formulas:** by reading, the power, inferiority, prediction-interval and meta-analysis functions follow the formulas in the claims file.
- **Data flow:** printed paper values are used only for comparison, apart from the original r = -.45 used as the claims specify. There is no model training, so leakage does not arise.

## C. What I could not check

1. **The paper's R code and the OSF functions.** They were not in my materials, so I took the claims file's account of them (n - 1 sample sizes, uniform prior, afex defaults, exclusion list). A quoted excerpt with line numbers for each would have let me check.
2. **The values printed only in the figures** (Figure 4 right panel r = .08 and p = .616; Figure 5 and 6 intervals). The figures were not supplied. An image of each beside the notebook's plot would settle it.
3. **The protocol and archive pages** (`docs/protocol.md`, `docs/archives/`). They were not in the directory, so I worked from your instructions.
4. **The study 1 coding in problem 4.** Printing the OSF file's column names with their codebook, and the pooled r with the order codes swapped, would have let me check it.
5. **The log comparison in problems 2 and 3.** A listing of all non-equal alignment segments, with each stream's position and completeness, would have let me check it.
6. **The raw event files.** I did not re-extract trials from them, as downloading was out of scope. The parser was checked only on synthetic codes and through the notebook's own log comparison.
