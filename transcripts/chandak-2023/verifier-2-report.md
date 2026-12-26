# Verifier report, round 2: chandak-2023

The claims file has 37 claims. The attempt record has 37 outcomes: 23 reproduced, 10 partially reproduced, 3 not reproduced and 1 blocked. I agree with 36 and disagree with one, `supp6-manifolds-in-behaving-locusts`. Cell numbers are those of the round-2 notebook.

## 1. Outcomes and assumptions

**Disagree: supp6-manifolds-in-behaving-locusts (recorded as partially reproduced).** I would record not reproduced. I agreed with "partially" in round 1 and missed this.
- The Methods give the baseline: "the mean of 1 s baseline prior to odor presentation". The script uses bins 11 to 20 plus an extra five-bin smoothing.
- Cell 0 says that where the two disagree "the Methods give the main result and the code is shown as a variant". Figure 3b was changed on that rule, but this claim was not.
- With the Methods' baseline, the first component before training holds 24.19% (cell 66). The tolerance is 27.6 ± 2.76, so the lower limit is 24.84.
- The OFF separation falls from -3.02 to -11.79 degrees with that baseline, so the separation part fails too. Neither part of the criterion holds.
- If the author keeps "partially", the conclusion must say that it rests on the script's baseline and that the Methods' baseline misses the variance tolerance.

**Agree, changed since round 1**

| Claim | Outcome | Reason |
|---|---|---|
| fig3b-dendrogram-on | not reproduced | Three of nine odorants are misplaced with summed spikes (cell 51), and the criterion's partial outcome allows one. My round-1 "partially" was wrong. |
| fig6b-cross-learning | partially reproduced | The 8 s window gives 5 of 6 (cell 108). The longer window is not among the criterion's readings, and the authors' comment (cell 14, line 61) gives 8 s. |
| fig6cd-reward-timing | partially reproduced | The 8 s window gives 6 of 7 (cell 111), for the same reason. |

**Agree, with a reservation**
- **fig1f-monte-carlo-converges:** the criterion is met only by reading (b), which is hardly a test. The notebook now says so.
- **fig2e-single-pn-valence-correlation:** the criterion has no partial clause, so read strictly it is not reproduced. This is disclosed.
- **supp5a-on-off-strength:** weak support, and this is disclosed.

**Agree, no reservation:** the other 30 outcomes, including the block on supp1d.

**Assumptions (three with `assumed: true`)**
- **supp5a:** stated. It is acceptable only because the criterion lists R and the signed mean as readings.
- **supp6:** the overlap measure is stated and reasonable. The baseline is a second choice that decides the outcome. It is listed as a deviation, but its effect on the outcome is not stated.
- **fig10c:** stated and reasonable. The 2 s baseline fails (cell 132), and this is disclosed.

## 2. Sentences the numbers do not support

**These bear on a conclusion**

1. **The claim that no outcome changes without PNs 53 to 60 is false.**
   - It appears in three places:
     - Cell 143: "no outcome depends on these PNs"
     - Cell 144: "No outcome changes without them"
     - README: "No outcome changes, but some values come closer to their limits or pass them"
   - Cell 142 gives 33.32% for the first three components of Figure 3a. The tolerance is 30 ± 3, so the limit is 33.
   - By the criterion, fig3a then becomes partially reproduced, because a separation holds without the variance.
   - Cell 143 also says the ON trajectories "stay as they were", and it does not report the 33.32%.
   - The outcome with all 89 PNs (32.02%) stands.

2. **Cell 67 and the supp6 notes:** "With the baseline of the Methods the variances are 24.2, 15.7, 25.9 and 21.0%". The numbers are right, but the text omits that 24.2 is outside tolerance.

**These do not change an outcome**

3. **Supplementary Figure 8.**
   - The sentences are:
     - Cell 129: "from a different block for each panel"
     - Cell 144: "come from a different calculation in each panel"
     - Finding 13: "come from different calculations in each panel"
   - Cell 128 shows fewer differences. Panels 1 and 4 fit one calculation (ON template, training odorant's curve: 0.784 and 0.555). Panels 2 and 3 share one block (all bins of both odorants) with different curves.
   - The matches were picked from eight combinations per panel, so "appear to" is the most that can be said.
   - The authors' stored values (0.662, 0.296, 0.784, 0.851) are printed but not discussed. The two for benzaldehyde training match neither the paper's 0.82 and 0.55 nor the matches found here.

4. **Cell 129:** "two of the four values are not the paper's". Against the printed 0.73 ± 0.073, 0.841 also fails, so it is three. "Two" holds only against the legend's 0.78.

5. **Cell 115:** "the 8 s window, frames in all, serves every claim best". Cell 114 shows the longer window doing better on fig6b (6/6) and fig6cd (7/7). The authors' code passes every palp claim.

6. **Record, fig5b notes:** "The same window is used for all palp claims." The `measured` values for fig6a (0, 0, 0.091, 0.045) are from the 4 s window. The 8 s values are 0.048, 0, 0.136 and 0.045 (cell 105).

7. **README:** "Two claims depend on the authors' code."
   - The text that follows covers three claims: fig3b, fig6b and fig6cd.
   - Other printed values also appear only with the authors' code or stored vectors: inhibition in 2d, PN C in 2c, the OFF count in 2e, and 21 and 19 in 8ab.

8. **README:** "The exact fractions of Figure 6b to 6d appear only when palp responses are sought to the end of the recording". The longer window alone gives 0.632 for 0.68 and 0.45 for 0.50, which are within tolerance but not exact. The exact values also need the authors' line-by-line rule, with the threshold cut to a whole number (cells 108 and 111).

9. **Cell 144:** "The 0.42 of Supplementary Figure 5a is an R, not an R2." This is too firm. Cell 63 finds it under one measure and one choice of signs. "Appears to be" would fit.

10. **Cell 143:** the similarity within groups for "Figure 9a to 9d" is said to "stay as they were". The within-group distances do hold, but the two-cluster cut goes from 9 to 14 of 44 on the wrong side (cells 54 and 142).

11. **Finding 6 and cell 144:** the deposit "has no description of its variables". Cell 12 lists two .rtf files as "text files that describe the data", and their contents are not printed. This is unproven.

12. **supp1d notes:** the statements on the publisher's site and Europe PMC are marked as made outside the notebook. No output supports them, and I could not check them.

All other sentences in the conclusions, Summary, README and notes agree with the printed outputs.

**My round-1 reasons.** They are stated faithfully, in my words or close to them, for all 37 claims. One response does not match the record. For fig1f it says "A question to a reader asks whether (b) should count", but no finding or note contains that question.

**Claims file.** I found no misreading of the paper that changes a test. The header still says "eight training paradigms" but lists ten (four ON and six OFF). The supp6 criterion cites the Methods for the baseline without giving its 1 s length.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1, search for supp1d data | Resolved. All arrays, sheets and the pickle are searched (cell 12). |
| B2, fig1f is hardly a test | Resolved (cells 29 and 30). |
| B3, supp5a needs several choices | Resolved in the conclusion. The Summary line is too firm (item 9). |
| B4, supp2a at convergence and the error scale | Resolved (cells 89 and 91). Dividing by 220 gives 0.0121 and 0.0223, the errors found here. |
| B5, code variants deciding outcomes | Resolved for fig2d, fig2f, fig2c and fig3b. Not applied to supp6. |
| B6, one palp window | Resolved by the table in cell 114, apart from items 5 and 6. |
| B7, "or lower" in fig6a | Resolved (cell 105). |
| B8, rerun without PNs 53 to 60 | The rerun is complete, but its conclusion is wrong for fig3a (item 1). |
| B9, regression inputs | Resolved (cells 72 and 75). |
| B10, moving average | Resolved (cells 48 and 128). |
| B11, silent baselines | Resolved (cell 32: 362 to 74 ON, 270 to 30 OFF). |
| B12, NMR labels | Resolved (cell 140). |
| B13, 15% baseline rule | Resolved (Summary and finding 4). |
| B14, "eight training paradigms" | Still in the claims file. No effect on a test. |

**What remains that bears on a conclusion**
1. The supp6 outcome, or at least a statement that it depends on the script's baseline.
2. The statement that no outcome changes without PNs 53 to 60, in cells 143 and 144 and the README.

## 4. Critical findings

One finding is rated `critical`: **number 1**, PNs 53 to 60 with nearly the same hexanol and IAA spike trains.

- **Shown by its cell:** yes. The finding names `finding-hex-iaa-same-spikes`, which is cell 8.
  - Correlations are 0.858 to 0.995.
  - Identical trials are 7 of 10 for PN 56 and 3 of 10 for PN 53.
  - The largest correlation for any other PN and pair of odorants is 0.254, over 20,551 pairs.
- **Parts shown elsewhere:**
  - Cell 5 shows that the deposited spike times match PNs 44 to 52 and 69 to 76 only, so none cover PNs 53 to 60.
  - Cell 142 shows the script's version of Figure 3b misplacing two of nine without these PNs.
- **Inference:** that one array holds the other odorant's recording is a reasonable reading, and it is worded as "appears".
- **Rating:** `critical` is right. Data appear to be filed under the wrong odorant, nothing in the variable names or the files the notebook lists flags it, and it alters results. The finding should add that the Figure 3a variance leaves its tolerance without these PNs.
- **Versions:** the finding gives no `versions` or `fixed_in`. Only version 1 exists.
