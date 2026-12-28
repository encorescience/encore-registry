## Verifier report, round 2: Morea et al. 2025 (OSF 4rn7p)

The claims file has 24 claims and the attempt record has 24 outcomes: 20 reproduced, 3 partially reproduced and 1 not reproduced. One outcome is marked `assumed: true`. The cell numbers have changed since round 1. The cells cited below are those of the re-executed notebook.

### 1. Outcomes

I agree with all 24 stated outcomes. Each one follows from its claim's criterion and the printed outputs:

- **exp1:**
  - exp1-crowding-160ms: cell 13.
  - exp1-interaction: cell 16.
  - exp1-uncrowding-160ms: cell 20.
  - exp1-crowding-20ms, partially reproduced: cell 23.
  - exp1-no-difference-20ms: cell 26.
  - exp1-duration-effect: cell 29.
  - exp1-model: cell 32.
  - exp1-model-segmentation: cell 35.
- **exp2:**
  - exp2-crowding-20ms: cell 40.
  - exp2-interaction, partially reproduced: cell 43.
  - exp2-cubes-preview-uncrowding: cell 46.
  - exp2-lines-preview-no-effect: cell 49.
  - exp2-postview-no-effect: cell 52.
  - exp2-preview-comparable-to-160ms: cell 55.
  - exp2-model: cell 58.
- **exp3:**
  - exp3-isi-effect, partially reproduced: cell 63.
  - exp3-preview-up-to-1000ms: cell 66.
  - exp3-model: cell 69.
- **exp4:**
  - exp4-flanker-effect: cell 74.
  - exp4-cubes-rectangles-uncrowd: cell 78.
  - exp4-gestalt-uncrowd: cell 81.
  - exp4-scrambled-lines-no-uncrowd, not reproduced: cell 84. Scrambled Cubes has adjusted p = 0.0471 under the main reading (a).
  - exp4-table1-pairwise: cell 87, 20 of 21 pairs.
  - exp4-model: cell 90.

**The one assumed outcome, exp2-preview-comparable-to-160ms.** The assumption is stated in the outcome's deviations and is reasonable. The paper gives no measure of "comparable", and both of the claims file's readings agree: a ratio of 1.04 and a Welch p of 0.846 (cell 55).

**Assumptions not marked `assumed`.** Three label mappings are stated as deviations and are reasonable:
- `Square` is taken as the paper's Central-Rectangle, and Table 1's values confirm it (cell 87).
- `Vernier` is taken as the 20 ms unflanked vernier.
- ISI `0` is taken as the no-preview baseline. Version 1 of EXP3.csv lacks this level, which supports the reading (cell 3).

### 2. Sentences the printed numbers do not support

- **Cell 21, and the exp1-uncrowding-160ms notes:** "The degrees of freedom and t values match the paper's to the printed precision" / "The df and t match the paper's." The paper prints Lines vs Rectangles as t(51.8) = **4.04**, but cell 20 gives 4.02. Lines vs Cubes d is 1.29 against the printed 1.28. Both are within tolerance, so the outcome stands, but "to the printed precision" is not true.
- **Cell 30, and the exp1-duration-effect notes:** "All as printed." Lines d is 0.106 (cell 29), which rounds to 0.11, against the printed 0.10. This is trivial.
- **Cell 82:** "Central-Rectangle t(11) = 3.11, d = 0.90, as printed." The paper prints d = 0.89; cell 81 gives 0.898. The attempt record states this one correctly, without "as printed".
- **Cell 6:** the quoted code comment ("A bit after vernier onset to maximize integration") does not appear in any printed output. Cell 5 prints only the `templateTime` lines.
- **Cell 0:** the version dates of EXP3.csv (2024-10-23 and 2025-01-24) are not printed by any cell. Cell 3 shows only the row and ISI comparison.

Everything else is supported by the cells it cites, including the following:
- the Summary (cell 95);
- the log-threshold section (cells 93–94);
- the README;
- the attempt record's notes and findings, for example the 14 values above 1,600 with 8 at exactly 2,000 (cell 7), the 13 reversed signs out of 21 (cell 87), and the 21 + 3 evidence windows (cell 5).

The README's "under a minute" matches the cell execution timestamps, which span about 13 s.

**My round-1 reasons in the attempt record.** The record gives them accurately, nearly verbatim, with each problem number attached to its claim. Problems 9 and 12 and my "Not checked" items appear in the `reviewed` text.

### 3. Round-1 points

**Resolved:**
- **Problem 2:** exp4-scrambled is now not reproduced under the strict rule, and the clash between the criterion's two clauses has gone to a reader.
- **Problem 3:** the helper now computes df2 from the data (63) and checks that the data are complete. The notebook says that readings (a) and (b) are one test on these data.
- **Problems 5, 10 and 11:** each is now stated in its cell and in the notes.
- **Problem 9:** a log-threshold variant was added (cells 93–94), and the conclusions about significance are unchanged.
- **Problems 4, 6, 7, 8 and 12:** these were already covered, which I accept.
- **Not checked, GIF scale:** resolved. Cell 5 prints line 517 (`maxBoundary = amax(...)` over the whole sequence) and line 611 (each layer divided by it).
- **Not checked, evidence windows:** resolved. Cell 5 prints the window of each of the 24 conditions.

**Still open and bearing on a conclusion:**
- **exp4-scrambled-lines-no-uncrowd:** the outcome still depends on how the claims file's internally conflicting criterion is read, which is pending a reader. Under the lenient clause it would be reproduced.
- **exp2-interaction:** the partial outcome rests on the claims file taking the printed F = 25.26 at face value. The claims file does not flag that this F contradicts the printed partial η² of 0.63; that is now a question for a reader.
- **exp3-isi-effect:** the model behind F(7, 64) is still unknown, and the deposit holds no analysis script. The outcome is partial under every reading in the claims file. Only a between-subjects ANOVA, which is outside the claims file, comes close to the printed values.

### 4. Critical findings

No finding in the attempt record's `findings` is rated `critical`. The four data findings (1–4) are rated `minor`, and that rating is right. The remaining findings concern the paper or the code and carry no severity.
