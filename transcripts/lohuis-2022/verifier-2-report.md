**Round 2 verifier report: lohuis-2022-01**

Counts are from the claims file and the attempt record: 25 claims, 25 outcomes. That is 5 reproduced, 4 partially reproduced, 1 not reproduced, 7 blocked as too large and 8 blocked by missing data. Cell numbers below refer to the current notebook.

**1. Outcomes**

| Claim | Agree? | Comment |
|---|---|---|
| behavior-reaction-times | Yes | Cell 15: 334.6/437.8 ms (a) and 330.1/443.2 ms (b), all within tolerance. No hit is under 100 ms. |
| behavior-lateralized-licks | Yes | Cell 18: no reading has either value within tolerance. |
| fig1a | Yes, blocked | Cell 9: no trained-mouse session has more than two levels. The 4-level sessions belong to 2028, 2029, 2034, 2035 and 2033. |
| fig1e-more-responsive | Yes, partial | Cell 21: three fractions are within tolerance. NE visual is 5.6–10.3% against 5 ± 0.5. |
| fig1e-chi2-tests | Yes | Cell 24: holds only at r = 1. That is a reading the claims file names, so no `assumed` flag is needed. |
| fig1f | Yes | Cell 27: 4 of 4 sets under every reading. |
| fig2 | Yes, partial | Cell 30: 5 of 6 chi-square results hold, and the BFs are 0.37–0.55. The criterion has no partial clause. |
| fig3, fig3d, fig3e, fig3h | Yes, blocked | Cell 45: 51 min for one seed and 4.2 h for five. One seed plus the notebook's 10.3 min is about 61 min, a borderline overrun; five seeds are clearly over. |
| fig4, fig4i; table1 as dependent | Yes | The observed accuracies are information only (cell 45). |
| fig5 | Yes, partial and seed-sensitive (I said not_reproduced in round 1) | Cell 42: at the claim's seed no reading passes, and only the visual fraction fails (25–33%). The whole criterion is met at seed+2000 under both nonnegative CP readings and at seed+3000 under nonnegative CP with the mean threshold. With `seed_sensitive: true`, partial describes this fairly. |
| fig6 | Yes, blocked | Cell 45: 40 PPC units against 134. |
| fig7a-v1 | Yes, reproduced (assumed) | See below. |
| fig7a-ppc, fig7d, fig7f, fig8, fig9d-h, fig10 | Yes, blocked | Cells 3 and 9: 4 PPC sessions with 128 photostimulated trials. |
| fig9b | Yes, partial (I said not_reproduced in round 1) | See below. |
| fig9c | Yes | Cell 39: all six signs hold. |

- **fig7a-v1, the assumption.** The outcome rests on the authors' deposited script, which sets response rates of 0 and 1 to 1/50 and 49/50 and supplies selection (ii). The record states this in the deviations and it is reasonable, since it is the authors' own code.
  - Under the claims file's readings alone, selection (i) still meets the criterion with maximum likelihood at r = 1 (cell 33, `cells` rows). Selection (ii) meets it under every fit and prior.
  - The maximal-change Cohen's d is below tolerance under every reading (0.882–1.041). The criterion's rule does not use the expected values, so reproduced stands, and the record discloses this.
- **fig9b, why I now accept partial.** The fit is now verified (cell 36: scikit-learn 1.10.0, 0 convergence warnings in 20160 fits; the warnings are recorded with `catch_warnings`). The one part that fails every seed is sensory history. The paper's own Results say choice was influenced "not [by] sensory history" (paper text, line 1733), while its Figure 9B legend says models 2–6 all beat the null.
  - Not-reproduced remains defensible, and I record that. All five Cohen's d are well out of tolerance. The criterion has no partial clause. Reward and choice history fall below BF 3 at some seeds (2.2 and 1.5).
- **Claims file.** The fig9b statement and criterion follow the Figure 9B legend and do not note that the paper contradicts itself on sensory history. This is an omission, not a misreading.

**2. Sentences the numbers do not support**

- **Cell 14 and the cell 16 conclusion:** "The dataset holds only the recording sessions…, not the behaviour-only sessions". Cell 3 shows MST sessions without spikes; mouse 2004, for example, has 2 sessions and 0 with spikes. This is my round-1 Problem 6. The record's deviation was fixed, but these two cells were not.
- **Cell 43:** "Under the seed plus 2000 and plus 3000, the nonnegative readings meet the whole criterion". At +3000 only nonnegative CP with the mean threshold passes; with the 10% threshold, visual is 0.417 (cell 42). The record's notes state this correctly.
- **Cell 37 and the fig9b notes:** sensory history fails "under either penalty reading and every seed (BF 0.26 to 0.99)". That BF range is for reading (a) only. Reading (b) BFs are printed only for the claim's seed. The conclusion is very likely right (d at most 0.49), but the range is not shown for (b).
- **fig7a-v1 notes:** "within tolerance … under selection (i) (1.120) and outside under (ii) (1.014)". This holds only for maximum likelihood with rates clamped. Under (ii), least squares gives 1.126 and 1.137, both within tolerance (cell 33). Cell 34 qualifies the sentence; the record drops the qualifier.
- **Finding 1:** "Eleven of the paper's claims cannot be tested on it". The record has 8 claims blocked by missing data.
- **Finding 3:** "Mice 2037, 2044 and 2045 (31 sessions, 25 with spikes)". Cells 3 and 7 show 23 sessions (5 + 8 + 10), of which 16 have spikes.
- **fig3 notes and README:** "11 minutes" / "about eleven minutes". Cell 45 prints 10.3 min. The verification response says 10.5, which is not printed anywhere.
- **fig3 notes:** "pupil area for 14 of the 22 sessions". No output shows this for the 22 recording sessions; cell 3 counts video per mouse over all sessions.
- **Cell 19:** "the dataset holds no psychometric sessions" should say "of trained mice". Cell 9 shows 25 four-level sessions from other cohorts.

Everything else checks against the outputs: the other conclusions, the Summary (cell 46), the README and the remaining notes, including the counts 25/28/24 sessions, 448 fits, 21 of 1854 trials, 5–15 mW, the decoding medians and the fig6 numbers.

My round-1 reasons appear in the record in my own words, mostly verbatim. The grouped data_missing rows are paraphrased accurately.

**3. Round-1 points**

Resolved:
- B1, V1 selection: selection (ii) and the rate clamp are implemented.
- B2, outlier fits: the 8.21 comes from one least-squares fit and does not enter the maximum-likelihood results; the table is printed.
- B3, choice-model fit: verified, as above.
- B4: the 31% data share is now stated next to the result.
- B8: `bf_ttest_t` with "less" now uses symmetry.
- B9: no hit is under 100 ms.
- B10: the observed accuracies and the fig6 parts are shown as information; the block is kept because the claim depends on fig4.
- All C items: runtime, light timing, power, the d' table, the crosstab, and the unit counts per session.

Partly resolved: B6 (the notebook text, cells 14 and 16) and B5 (penalties now counted; 3-fold noise is inherent).

What remains that bears on a conclusion:
- fig9b: partial or not reproduced is a judgement call (above).
- fig7a-v1: depends on the deposited script; the paper's 19-session set is unidentified; maximal d is out of tolerance.
- fig1e-chi2: rests on r = 1 alone.
- fig5: depends on the seed.
- The unexplained shortfall of 25 MST and 4 NE units, which could move the NE visual fraction for fig1e.

**4. Critical findings**

No finding is rated `critical`. Finding 1 (data_missing) is correctly rated `major` and is shown in cell 9, apart from its count of eleven claims, which should be eight.
