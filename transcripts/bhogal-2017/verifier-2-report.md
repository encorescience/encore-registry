**Verifier report, round 2: bhogal-2017-01**

**1. Outcomes**

The claims file has 15 claims and the attempt record has 15 outcomes. I agree with all 15:

| Claim | Outcome | Agree | Evidence (cell) |
|---|---|---|---|
| population-groups | reproduced | yes | 16 |
| table1-mean-sd-spo2 | reproduced | yes | 19 |
| poincare-sd2-greater-than-sd1 | partially_reproduced | yes | 22 |
| fig3-mean-spo2-vs-sd | reproduced | yes | 25 |
| table1-dfa-alpha | reproduced (assumed) | yes | 28 |
| dfa-alpha-not-correlated-with-mean-spo2 | not_reproduced | yes | 31 |
| table1-sample-entropy | not_reproduced | yes | 34 |
| osv-entropy-vs-hrv-rrv | reproduced | yes | 37 |
| fig5-sample-entropy-vs-mean-spo2 | partially_reproduced | yes (changed as I asked) | 40 |
| fig6-mse-increases-with-scale | reproduced | yes | 43 |
| mse-sum-vs-mean-spo2 | reproduced | yes | 46 |
| table2-no-age-difference-spo2-sd-dfa | reproduced | yes | 49 |
| table2-no-age-difference-sample-entropy | reproduced | yes (changed as I asked) | 52 |
| fig7-mse-lower-in-old | reproduced under ANOVA reading (a) | yes | 55 |
| no-sex-difference | reproduced | yes | 58 |

**The one assumption.** Only table1-dfa-alpha carries `assumed: true`.
- It is stated: the deviations say the split comes from `matlab-script.m` (`S(1:24)` and `S(25:end)`, box sizes 4–45 and 49–N/4), and that under the claims file's readings (a) and (b) the claim fails (alpha1 1.416).
- It is reasonable:
  - The authors deposited the script with the data.
  - Table 2's group means and p-values match under reading (c) (0.1018 and 0.7813, cell 49).
  - In cell 28 the two-line fit to the mean log F(n) breaks between box sizes 41 and 45. The participants' own breaks have a median of 47.

**Other outcomes need no assumption.** Each of these gives the same outcome under every reading of the open choice:
- dfa-not-correlated, table2-spo2-sd-dfa and no-sex across all three DFA readings (cells 31, 49, 58).
- fig6, mse-sum and fig7(a) across all four MSE readings (cells 43, 46, 55).

**2. Sentences the printed outputs do not support**

- **Cell 32, "p = 1.5e-05"**, and the attempt record's dfa-alpha-not-correlated notes, **"p = 1.5e-05" and "p = 2.4e-05"**. Cell 31 prints these p-values only to five decimals, as 0.00002, so the stated precision is not shown. The values are plausible and the outcome is unaffected.
- **Cell 38, "(the literature values use m = 2)"**, and the osv-entropy-vs-hrv-rrv notes, **"against literature values computed with m = 2"**.
  - No output shows this.
  - The paper's Discussion (paper line 215) gives no m for Hautala et al. or Raoufy et al.
  - The inputs list does not establish it either.
  - The sentence should be removed or given a source.
- **Cell 56, "the per-scale t-tests are not significant"**. Cell 55 prints per-scale Welch tests only for reading b-i on the deposited series. The attempt record limits this statement to b-i correctly; the conclusion cell does not.
- **Cell 50, "though their group means are outside the tolerances"**. This is imprecise. At least one group mean per reading is outside, but some are inside: under (b), young alpha2 is 0.929 against 0.87 ± 0.11 (cell 49).
- **README paragraph 2, "The deposited script and the PhysioNet programs it calls (dfa.c, mse.c, sampen.m) reproduce the paper's ... values"**, and **Summary (cell 60), "The deposited script, with PhysioNet's programs, reproduces..."**. Neither the script nor those programs was run. The notebook uses Python ports of them in `osv.py`. The wording should say the measures are computed as these programs compute them.

All other numbers in the conclusions, Summary, README and notes match the outputs. Examples:
- 98.88 and 65.34, F(1, 34) of 1.66–2.00 and p of 0.17–0.21 (cell 55).
- 0.112 and 0.877 (cell 34).
- r = −0.689 and −0.782 (cell 40).
- The DFA break at 41/45 (cell 28).
- 8 records above 100 %, with 3.1 % and 1.9 % (cell 9).
- Smallest sex p = 0.216 (cell 58).

**My round-1 reasons in the attempt record.** They are given faithfully and in my terms, and both disagreements (fig5 and table2-sampen) are recorded as `agrees: false`. One round-1 point is not recorded anywhere: section C item 4, that I could not test `series` and `load` on the real data. It does not bear on a conclusion.

**3. Round-1 points**

Resolved:
- The fig5 and table2-sampen outcome disagreements (B1 in part): both outcomes were changed.
- B5: the `mixed_anova` docstring now explains the decomposition (`osv.py:276`).
- C1: the WFDB Toolbox `dfa.m` and `msentropy.m` wrappers are cited at commit 6e81e0d, in the inputs and in `osv.py:24-35`. I cannot read that source here, so I accept the citation.
- C2: a per-participant table was added (cell 14). Comparing it with the figures is still not possible without the figures.
- C3: a mean log F(n) curve with the splits and the two-line fit was added (cell 28).
- B6, B7 and B8: no change was needed, and none was made.

Remaining, as disclosures and not defects in the analysis:
- **B1 (sample entropy).** Every sample entropy number in the paper matches the m = 0 estimate. Under the claims file's m = 2 reading the outcomes stand: table1-sample-entropy not reproduced, fig5 partially reproduced. This is recorded as a `code_mismatch` finding.
- **B2 (DFA split).** table1-dfa-alpha is reproduced only under the script's split, which the claims file does not list. The outcome is correctly marked assumed, and the record raises a reader question on whether the claims file should list that split. This is a gap in the claims file about the dataset's script, not a misreading of the paper.
- **B3 (Poincaré SD1).** The paper's SD1 equals the SD divided by √2. It is recorded as a finding about the paper.
- **B4 (MSE age effect).** The age effect is significant only in the ANOVA on group means. It is not significant with participants as the unit (p of 0.17–0.21, cell 55). This is disclosed in the conclusion, the notes and a finding.

I found no new place where the claims file misreads the paper.

**4. Critical findings**

No finding in the attempt record is rated `critical`.
- Findings 1 and 2 are `minor`:
  - Finding 1, SpO2 above 100 %: shown in cell 9.
  - Finding 2, smoking status written five ways: shown in cells 6 and 10.
- Findings 3–8 concern the paper or its code and carry no severity.

None describes wrong data hidden in the files: cells 4 and 7 show no mislabelling, no duplicated recordings and no clock problems. I would not rate any of them `critical`.
