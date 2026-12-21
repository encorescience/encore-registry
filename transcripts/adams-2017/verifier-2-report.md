**Verifier report, round 2: Adams (2017) on PhysioNet tappy 1.0.0**

The claims file has 15 claims, and the attempt record has 15 outcomes: 4 reproduced (table3-all-participants, table3-analysis-subset, fig7, fig9), 10 not reproduced and 1 blocked (group-b-subset). My round-1 header said "3 reproduced, 11 not reproduced". That was a counting slip on my part: my own round-1 table lists the same 4 / 10 / 1.

### 1. Outcomes and assumptions

I agree with all 15 stated outcomes.

- **table3-all-participants, reproduced.** Cell 16: 217 / 162 / 55, Mild 64, Medium 70, Severe 24, all within tolerance.
- **table3-analysis-subset, reproduced, `assumed: true`.** Cell 19: 53 / 20 / 33, 26 M / 27 F, 10 with tremors, sidedness 7 / 8 / 5. Without the assumption the count is 52 and sidedness "None" is 4, outside tolerance. The assumption (an empty Impact field counts as Mild) is stated in the deviations and is reasonable, since Table 3's 68 = 64 + 4.
- **table7, not reproduced.** Cells 25 and 26: 0 of 192 combinations under all 5 claim seeds and seeds 0–9.
- **fig7, reproduced, `seed_sensitive: true`.** Cell 32: 4 of 384 readings match, and the count is 4 / 2 / 4 / 0 / 20 over the five seeds. I agree only as the letter of the criterion. Every match is grouped by predicted class, which is circular: cell 29 shows 118 of 120 readings on noise features reach p < 0.01 this way. The record, the result text and the README all say the match is not evidence.
- **fig9, reproduced, `seed_sensitive: false`.** Cell 62: 9 matches, and 4–9 under every seed. The same caveat applies (cell 63: 20 of 20 noise draws reach p < 0.01 grouped by predicted class). The matches also use 54 or 61 subjects, not 50.
- **latency (cell 35), ensemble (cell 38), LDA (cell 41), weight (cell 44): not reproduced.** The record's counts match the outputs.
- **individual-features-unreliable, not reproduced, `assumed: true`.** Cell 47. The assumption is stated: O1 a with O3 a, O4 a, O5 a and cleaned rows, the defaults the claims file names for the 400-words claim. It is reasonable. The comparison still cannot discriminate (the ensemble scores 43.4%, below the 62.3% majority class), and the record says so.
- **group-b-subset, blocked (metadata_insufficient).** Cell 55: there are no medication columns, and the readme has 0 mentions of dopa, medication, drug or treatment.
- **table8 (cell 59), table9 (cell 66), abstract (cell 69): not reproduced.**
- **under-400-words-sufficient, not reproduced, `assumed: true`.** Cell 50. The assumption is stated: file order, cleaned rows, space keys counted. It is reasonable, and the variant using letter keys in time order gives the same outcome.

### 2. Sentences the printed outputs do not support

- **Cell 12:** "6 are negative, four of them about minus one day". Cell 11 prints 5 values below −8.6e7 ms. Finding 2 correctly says 5.
- **Cell 8:** "The UPDRS field is 'Don't know' for 211 of 217 users". Cell 7 prints 209 among the 217 users with keystrokes (219 among all 227). Finding 4 repeats the 211.
- **Cell 12 and finding 2:** "differ by 30 ms or more in half the rows". Cell 11 prints only the quartiles (−32.1 and +26.9 ms) and the share within 20 ms (0.379). That implies somewhat fewer than half differ by 30 ms or more; no printed value gives "half". Cell 12's "by up to 160 ms at the 5th and 95th percentiles" also understates the asymmetry (−164.8 and +86.3).
- **Cell 30 and the table7 notes:** random features under O1 a, e-a and d give "52% to 53%". Cell 29 prints medians of 51.9, 51.3 and 52.6, so the range is 51% to 53%.
- **table7 notes:** "Over all combinations sensitivity is at most 75%". This holds under the claim seed only. Under seeds 0–9, cell 26 prints a maximum sensitivity of 95 (seed 4). Cell 30 correctly says "under the claim seed".
- **Finding 1:** "one user (VCFUOTMSKT) has 3,233 repeats in 6,864 rows". This is not in the output of cell 9 (the `finding-repeated-rows` cell), which prints only the top 6 users.
- **table8 deviations:** "press time near −1.4e9 s" and "a latency of about 1.4e12 ms" in the first round. Neither value is printed. Cell 54 prints only the count (819 rows in 78 files).
- **README:** "It takes about 14 minutes on 4 CPUs". Cell 72 prints 24.3 min.

Everything else checks out against the outputs:

- The other "**Result:**" sentences (cells 17, 20, 30, 33, 36, 39, 42, 45, 48, 51, 56, 60, 64, 67, 70).
- The Summary (cell 71).
- The rest of the README and of the record's notes.

**My round-1 reasons in the record:** the `verifications` entries give them faithfully and in substance in my own wording. That includes `agrees: false` with "blocked" for group-b-subset, and the items from section C.

### 3. Round-1 points

**Resolved:**
- **B2:** the noise-feature baseline is in cell 29 and the text in cell 30.
- **B3:** the claim is now blocked, the readme is quoted in cell 55, and reading (ii) is marked as the attempt's assumption.
- **B4:** the 24-of-27 count is printed in cell 47, with text in cell 48.
- **B5:** the 4 readings are listed in cell 38.
- **B6:** the text in cell 42 now says the no-LDA arm is in effect a 7-model ensemble.
- **B8:** cell 60, with the 10.3% printed in cell 54.
- **B9:** the time-order variant is in cell 50.
- **Section C:**
  - The Group B conversion check is now printed in cell 54. It exposed rows with negative press times, which are now dropped.
  - The readme is quoted.
  - Fold-level fit failures are printed (0 with LDA, cells 23 and 41).
  - The predicted-group sizes and noise baselines are printed (cells 32 and 63).
- **B7 and B10:** these needed no change.

**Partly resolved:** the O3 b reading (2017 scikit-learn defaults). The gaps are now stated, but there was no run under 0.19. This does not bear on any outcome.

**Remaining that bears on a conclusion:** B1 only. The fig7 and fig9 "reproduced" outcomes rest on a criterion that also counts the predicted-class grouping, which is significant by construction (cells 29, 32 and 63). The criterion follows the paper's own wording (paper line 619), so this is not a misreading by the claims file. But a reader should treat both outcomes as uninformative, and the attempt has put that question to one. Under the true-status grouping, the only one that is not circular, Group B never reaches p < 0.01 (cell 62), and Group A does only under the upward-biased schemes O1 b, e-b and c (cells 32 and 29).

### 4. Critical findings

No finding in the attempt record is rated `critical`.

The two data findings rated `major` both describe problems that are visible in the files themselves, so neither would be critical:
- **Finding 1 (repeated rows):** these are exact repeats, visible from the values and easily dropped, and the outcomes do not change under `clean`. By the definitions, `minor` fits better than `major`.
- **Finding 2 (timing columns that disagree):** this is detectable by comparing the columns. `major` is defensible.
