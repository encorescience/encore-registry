## A. Outcomes

These are judged on the `Placebo_Sessions.mat` drug order (`mat`) and readings a, b and c of O1. The claims file holds 33 claims. I get 24 reproduced, 3 partially reproduced, 6 not reproduced and 0 blocked.

† marks claims whose stated direction reverses, or whose outcome changes, under the drug order of `participants.tsv` (problem 1).

| Claim | Outcome | Reason |
|---|---|---|
| ospan-final-sample | reproduced | Cell 19: 64.963 / 11.315, N = 25, 67.760 / 5.349, range 54–75. All within tolerance. |
| k-condition-main-effect | reproduced | Cell 21: F = 48.9–63.1, all corrected pairs p ≤ .007, and the three means are within tolerance under a, b and c. |
| distractor-decrement | reproduced | Cell 23: −0.126 to −0.134, corrected p = .002–.007. |
| table1-k-condition-by-drug † | reproduced | Cell 25: 6 of 6 means within tolerance and cabergoline higher in every condition. Under `tsv`, only 2–4 means fit and the order flips. |
| k-no-drug-main-effect | reproduced | Cell 27: p = .259–.489. |
| k-no-condition-by-drug | reproduced | Cell 29: F < 1, p ≥ .704. |
| dprime-same-results † | partially_reproduced | Cell 31: 8 of 9 tests match under a, b and c with both O4 corrections. Ospan with placebo KΔ is significant (p = .018–.043), unlike the paper. |
| omnibus-condition-drug-ospan | reproduced | Cell 33: p = .004–.005. |
| omnibus-ancova-condition-by-drug | reproduced | Cell 35, raw Ospan (assumption O2a): Condition x Drug p = .004–.006, others ≥ .80. With z-scored Ospan, p = .60–.85 and condition is significant. |
| filtering-condition-drug-ospan | reproduced | Cell 37: three-way p = .001; Condition x Drug (z-scored) p = .36–.72. |
| load-no-interactions | reproduced | Cell 39: all p ≥ .55. |
| fig2a-no-drug-difference-by-group | reproduced | Cell 44: smallest p = .054–.061, so none is below .05. This is close, and far from the printed "p > .319". |
| fig4-ospan-k3-cabergoline † | reproduced | Cell 46: r = .434, .451, .421, all p < .05 and within tolerance. |
| table2-ospan-other-cells † | reproduced | Cell 48: all positive and non-significant under a and b. Under c, r(3P) = −.009, which alone would be partial (problem 4). |
| table2-correlations-homogeneous | reproduced | Cell 50: p = .173–.300. |
| kdelta-drug-effect † | reproduced | Cell 52, raw Ospan: means within tolerance, p = .001. This rests on O2a: z-scored p = .36–.72 and paired t p = .47–.77, so the two printed means do not differ. |
| kdelta-drug-by-ospan | reproduced | Cell 54: F = 14.0–15.2, p = .001. Same test as the filtering three-way term. The slope reverses under `tsv`. |
| fig2b-crossover-means † | reproduced | Cell 56, reading a: −.222, .000, −.100, −.220, all within tolerance. |
| fig2b-group-tests-not-significant | not_reproduced | Cell 58: high-Ospan paired t p = .035, .025, .007. The group difference is also significant under b and c. |
| fig3a-ospan-kdelta-placebo | not_reproduced | Cell 60: r = .490–.501, p = .011–.013. |
| fig3b-ospan-kdelta-cabergoline † | reproduced | Cell 62: r = −.481 to −.516, p ≤ .015. |
| fig3ab-correlations-differ † | reproduced | Cell 64: Z = −3.08 to −3.16, and the intervals exclude 0. |
| fig3c-ospan-kdeltadd † | partially_reproduced | Cell 66: r = −.616 to −.630, p = .001, outside −.543 ± .0543. |
| fig4-partial-correlations | not_reproduced | Cell 68: the ranking holds, but no reading has all four values within tolerance (a: −.547 against −.492 ± .049). The criterion gives no partial credit for ranking alone. |
| fa-in-subsample | not_reproduced | Cell 74: 22 people, not 20, under every reading. |
| fa-in-no-drug-effect | reproduced | Cell 76: p = .32–.80. The rates (about .10–.13) do not match .171 / .154 under any O3 reading. |
| fig5a-fa-in-cabergoline-kdeltadd | not_reproduced | Cell 78: r = −.293 to −.347, p = .113–.186. |
| fig5b-fa-in-placebo-kdeltadd | reproduced | Cell 80: p = .175–.674. |
| fig5ab-correlations-differ | not_reproduced | Cell 82: p = .072–.213, and every interval includes 0. |
| table3-ospan-fa-in | reproduced | Cell 84: all p ≥ .225. |
| table3-ospan-kdeltadd-subsample † | partially_reproduced | Cell 86: r = −.586 to −.602, p ≤ .004; r and R² are outside tolerance. |
| table4-fa-in-cabergoline-unique † | reproduced | Cell 88, reading a: ΔR² = .211 (.201 with `8:in`) and .175, p ≤ .016. Weak: N = 22, readings b and c give only partial, and the zero-order correlation (fig5a) is absent. |
| table4-fa-in-placebo-not-unique † | reproduced | Cell 90: all p ≥ .218. |

## B. Problems

1. **[affects a conclusion] Drug order (cells 14–16).**
   - `participants.tsv` and `NSF_Metadata.xlsx` contradict `Placebo_Sessions.mat` for all 27 people. The notebook uses the latter, mainly because it matches the paper's Table 1.
   - That makes the "cabergoline higher" part of table1 circular. The other directional claims (†) are conditional on the same choice.
   - The choice is reasonable for testing the paper's own analysis. The authors' script also uses that file, and the notebook states the assumption and shows both orders.
   - The notebook omits that the dataset README, signed by an author, says "If he got cab first we indicated that in the Sess1_Drug column". That supports `participants.tsv`, so the true drug direction is unresolved and the conclusions must say so.

2. **[affects a conclusion] Scoring of unanswered trials (cells 14, 21–68; `rates`, `o1="task"`).**
   - The paper's numbers are matched to about three decimals only by `WM.m`'s formula, which subtracts one hit for each unanswered target probe. I confirmed this in `WM.m` (`Hit3=sum(CorSeq(...))` with −1 for no answer).
   - This is not a hit rate as M2 defines it, so keeping it as a non-deciding variant is right.
   - It explains the failures of fig3a, fig2b-group-tests and fig4-partial, and the partial result of fig3c. All four would be reproduced under that score. The conclusions should say so.

3. **[affects a conclusion] FA-in probes (cells 70–72).**
   - With the task score and sub-008's open error placed on a distractor, the 12 probes *not* on a distractor give N = 20, .171 / .154, r = −.535 / .363 and the Table 4 values.
   - This strongly suggests the paper's "FA-in" errors are really errors away from distractors. The mechanism is inferred, not shown.
   - The claims are correctly judged on the 13 described probes. The paper's reading about encoding distractor locations is not supported by them.

4. **[does not affect a conclusion] Rule for disagreeing readings (cell 16, `show`).** "Reading (a) when they differ" is the author's own rule and is not in the claims file. It decides only table2-ospan-other-cells, where c gives partial. It should be stated as an assumption.

5. **[does not affect a conclusion] Sub-008's open error (cells 12, 70).** Its probability of being on a distractor is .50. Both placements were run, and no outcome changes.

6. **[does not affect a conclusion] "The 20 people" (cells 74–90).** The FA-in claims are run on 22 people. This follows from M5, but it should be stated beside each outcome, especially table4-fa-in-cabergoline-unique.

7. **[does not affect a conclusion] fig2a (cell 44).** The smallest p is .054–.061, and .069 even with the task score. The printed "p > .319" therefore does not hold for the six tests. The per-group reading (b) comes closer (.336 and .508 with the task score).

8. **[does not affect a conclusion] Claims file.**
   - I found no misreading of the paper in the passages and tables I compared.
   - O1 infers from the denominator of 25 that the scoring was (a) or (b). The task code's score also has that denominator, so the list of readings was incomplete.
   - The fig4-partial criterion has no grade for "pattern holds, sizes differ".

**Checks that passed**
- `within_test` and `rm_anova` match statsmodels MANOVA and paired t.
- `partial_r` and `r2_change` match direct computation.
- `meng_z` has a type I error of .047. It gives −2.681 from the printed r values, against the printed −2.657.
- `rates` is correct under all four scorings.
- `find_shuffles` recovered three planted orders and rejected a random one.
- `distractor_posterior` is roughly calibrated, with few cases in the middle range.
- In the notebook, 49 of 54 sessions match in every comparable trial, and the independent jitter correlates at ≥ .996.
- Swapping the 200/201 labels is justified by `WM.m`.
- I found no hard-coded results. Train/test leakage does not apply.

## C. What I could not check

- **True drug order.** The notebook does not open `Quex_DRUG.mat`, `DR_Genes.mat` or `Blinks.xlsx`, and I did not either. Printing any session or drug coding in them, plus the README sentence, would help. Only the authors can settle it.
- **`NSF_Metadata.xlsx`, column "DRUG SESSION".** The notebook assumes it holds the number of the drug session. Printing the raw column and any legend would confirm this.
- **Trigger parsing on real files.** I did not download the events files. The printed 25 trials per cell in all 54 sessions supports the parsing. One raw excerpt around a missing trigger would confirm it.
- **Per-person values.** K by cell, and the unanswered trials by person, condition and probe type, are not printed. With them I could have recomputed the statistics and seen which people drive the change between scorings.
- **Blocked claims.** The notebook treats none as blocked. From the archive I fetched only the file list, the README, `participants.tsv` and `WM.m`.
