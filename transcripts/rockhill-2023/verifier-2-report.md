**Round 2 verification, rockhill-2023-01**

**Main problem.** Some conclusions were not written from the outputs in these notebooks. They quote numbers from a different execution. For two claims the printed outcome differs from the stated one. For a third, a seed result is misreported.

I did not re-run anything. `docs/protocol.md` and `questions/rockhill-2023.yaml` were not supplied, so I could not check them. Cell numbers are positions in the supplied notebooks, counted from 0.

## 1. Outcomes

The claims file has 35 claims and the record has 35 outcomes: 24 reproduced, 9 partially reproduced, 2 not reproduced. I agree with 33 and disagree with 2.

| Claim | Record | Printed output | My outcome |
|---|---|---|---|
| pca-optimal-components | not_reproduced, 65 | `component_search` cell 6: "seed 0 (every number): reproduced, highest at 54", inside 45 to 55. The plot title also says 54. | **reproduced**, seed-sensitive |
| fig11-cue-locked-more-smeared | partially_reproduced | Main cell 124: "seed 0: reproduced", (a) cue 454 against movement 446, (b) 771 against 756 | **reproduced**, seed-sensitive |

- **pca-optimal-components.**
  - By seed the maximum is at 54, 67, 28, 67 and 46, so seeds 1 to 3 fail and seed 4 passes.
  - It needs `seed_sensitive: true`. Thinned to every third number, seed 0 peaks at 43, which is outside the tolerance.
  - A likely cause is in `seeg._leading`. It draws the random start in the eigenvector basis, and the signs of those vectors depend on the linear-algebra library. The seed then does not fix the result on another machine. Drawing in trial coordinates, as `_randomized` does, would remove this.
- **fig11.** The margins are 8 and 15 samples. Seeds 1 and 2 give not reproduced, seed 3 reproduced and seed 4 partial.

I agree with the other 33. These are fragile:
- **fig3-significant-contacts:** 344 of 925, two contacts short.
- **fig8-svm-clusters-agree:** third correlation 0.534. Seeds 1, 2 and 4 would give not reproduced.
- **bipolar-reference-similar-count:** reproduced, at −6.3%. Split 3 gives partial.
- **fig9-gamma-more-frontal-less-temporal:** seeds 3 and 4 print "differ", with two of four readings not reproduced. It is not marked `seed_sensitive`, and the summary says "yes" under "Same under all five seeds". It should be marked or qualified.

**Assumptions.** Ten outcomes carry `assumed: true`: the dip test, CSP beta, CSP alpha, CSP Subjects 11 and 12, CSP feature match, fig8 agreement, alpha direction, delta areas, fig11 and bipolar. All are stated and reasonable. The weakest are the 0.75 CSP threshold and the 90% for delta, which passes at 28 of 31 labels. The summary marks the same ten.

**Claims file.** These points misread or omit something, and they were not changed:
- O1 explains 925 as 979 − 54. The files give 978 − 53 (cell 19).
- table1-response-times calls reading (a) "as the code has it". The code averages every row.
- Its list of inconsistencies omits that Table 1's Events Used contradicts the stated exclusions.
- The two fig9-gamma measures cannot disagree.

## 2. Sentences the outputs do not support

**`component_search.ipynb`, cell 7 (output in cell 6)**
- "highest at 65 components, outside the 45 to 55 allowed". Printed: 54, inside.
- "Four other draws give 25, 37, 37 and 40, also outside". Printed: 67, 28, 67 and 46, and 46 is inside.
- "From 14 to 126 components". Printed: 15 to 121.
- "at 50 it is 0.002 below it". Printed: 0.0006.
- "between 18 and 111 for the claim's draw". Printed: 18 to 102.
- The cell 8 table says not reproduced.

**`bipolar_reference.ipynb`, cell 7 (output in cell 6)**
- "258 of 769 channels (33.6%)". Printed: 268 (34.9%).
- "343 of 925 (37.1%)". Printed: 344 (37.2%).
- "9.5% lower, just within the 10% allowed, and 6.2% lower". Printed: 6.3% and 1.4%.
- "The count is 25% lower". Printed: 22.1%.
- "-9.5, -9.2, +0.4, -26.1 and +1.5%, so one split gives not reproduced". Printed: −6.3, −8.6, +0.7, −24.3 and +1.1%. Split 3 is **partially** reproduced and none is not reproduced.
- "The main notebook has 344 with the average reference, as rounding…". Both notebooks now print 344.

**Main notebook**

| Cell | Sentence | Printed |
|---|---|---|
| 125 | "the cue map is no wider in time than the movement map (446 samples in both)" | 454 and 446 (cell 124) |
| 125 | "769 against 756"; "by 7 and 29 samples" | 771 against 756; 14 and 30 |
| 38 | "five random states … give 37.1 to 41.0%, three of them within tolerance" | 36.9 to 38.8%, two within (cell 37) |
| 38 | "exact components give 36.2%" | 36.4% |
| 38 | "407 contacts (44.0%)"; "43.6%"; "33.7%" | 408 (44.1%); 43.5%; 33.8% |
| 126 | "(37.1 to 41.0% on the paper's split)" | 36.9 to 38.8% |
| 126 | Rows for pca-optimal-components (not reproduced, same under all seeds) and fig11 (partial) | See section 1 |
| 41 | "p = 0.96 and 1.00" | 0.92 and 1.00 (cell 40) |
| 35 | Subject 12 "p = 0.74" | 0.71 (cell 34) |
| 82 | "0.535"; "0.429 to 0.464" | 0.534; 0.431 to 0.462 (cell 81) |
| 88 | "0.78 against 0.64 in map a" | 0.65 (cell 87) |
| 63 | "p = 7.0e-04" | 7.1e-04 (cell 62) |
| 10 | "gives scikit-learn's accuracy … for each random state" | Seed 4: 0.9000 against 0.8875 (cell 8) |
| 7 | "No recording is deposited twice, as the most alike channels are neighbours…" | The test compares channels within one recording, so it cannot show this. Subject 9's pair, LACIN2 and LTPO3, is on two electrodes. |

The distinct file sizes and checksums in cell 5 are better evidence that no recording is duplicated. The differences in cells 35, 63, 82 and 88 are trivial.

**README**
- The rows for components ("Not reproduced") and Figure 11 ("Partially reproduced") are wrong on these outputs.
- "nine change with the random split…" becomes at least ten with the component search.
- The listed check for "recordings deposited twice" has the cell 7 problem.
- The other 33 rows match the record.

**Attempt record**
- The notes repeat the errors above for pca-optimal-components (also `measured: 65`), fig3-accuracy-above-null, fig3-significant-contacts, the distribution claim, fig6-csp-svm-correlation, fig8-svm-clusters-agree, fig8ab-alpha-most-contacts, fig11 and bipolar.
- fig3-significant-contacts: "37.2, 38.6, 37.8, 37.1 and 41.0%" should be 37.2, 38.6, 36.9, 37.1 and 38.8%.
- Distribution claim: "dip test p 0.85 or more" should be 0.77 or more.
- fig11: the per-seed differences should be about 8, −15, −17, 105 and −19 for (a), and 15, −3, −35, 1 and 36 for (b).
- fig3-accuracy-above-null and fig6-csp-svm-correlation: the seed ranges, and some per-seed figures elsewhere, are off in the last digit.
- These responses to round 1 are wrong on these outputs:
  - PCA: "The maximum is at 65".
  - Solver: "37.1 to 41.0%" and "36.2%".
  - fig11: "wider by measure (b) only".
  - Bipolar: "9.5% below" and "One split gives not reproduced and none partial".
- "moved … two outcomes" is now one, fig8.

**My round-1 reasons.** The table reasons are quoted exactly for all 35 claims. The added "(Problem n)" text is a fair condensation of my points.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Blocked component search | Search run and the stored search opened. **The conclusion contradicts its output.** |
| 2. Exact PCA | Resolved in method. **The solver figures quoted are wrong.** |
| 3. Trial set | Resolved, stated with 42.3% |
| 4. fig8 threshold | Resolved, marked as fragile |
| 5. Seed dependence | Mostly resolved. Missing for the component search and fig9-gamma. |
| 6. Table 1 criterion | Resolved in the notes |
| 7. Label choice | Resolved by bounds (cell 103). The code's own choice is not run, and this is stated. |
| 8. fig9-gamma measures | Resolved |
| 9. O1 arithmetic | Correct in the notebook, unchanged in the claims file. No effect. |
| 10. Subject 12 clock | Resolved, stated |
| 11. Electrode positions | Resolved, 0.0000 mm in all patients (cell 9) |

**What remains that bears on a conclusion**
1. Correct the outcomes of pca-optimal-components and fig11 in the notebooks, summary, README and record.
2. Rewrite the numbers in the fig3-significant-contacts and bipolar conclusions.
3. Make the component search independent of the machine, or state that its seed does not fix the result.
4. Mark pca-optimal-components as seed-sensitive, and mark or qualify fig9-gamma.

## 4. Critical findings

No finding is rated `critical`, and I would not raise any to it. I also checked the two `major` ones:

- **Finding 1, `correct` column (cell 12).** Shown: 0 of 137 left and 138 of 138 right trials are marked correct in Subject 1. In the other patients `correct` matches the right key pressed in time with no exceptions. `major` is right, because `keypressed` and `left_or_right` reveal the error.
- **Finding 2, no key press (cell 13).** Shown: 1, 12, 8, 7 and 72 trials with RT 0, and 27 `Response` events at the cue sample. `major` is right. The cell does not show that wrong-key trials are unmarked in `events.tsv`, or the code comment about Subject 11's hands.

The three `minor` findings are shown by cells 14, 15 and 16. No finding gives `versions` or `fixed_in`.

## 5. Plots

I opened all 40 images. Every claim and both major findings have a plot, and the plots agree with the printed numbers. Cells 12 and 13 show their problems clearly. Three plots contradict the text beside them:
- **`component_search` cell 6** is titled "highest at 54", against 65 in the text.
- **Main cell 37** shows two of the four other solver seeds below the tolerance band and none near 41%.
- **Bipolar cell 6** shows the printed shares, not those in the text. It has no 10% band.

Plots that mislead or are hard to read (main notebook):
- **Cell 109:** shows counts, so gamma looks less frontal than beta (8 against 15). The claim rests on shares (0.42 against 0.33), and the bar labels use a different denominator.
- **Cell 124:** shows both maps but not the spread per row, so the small difference that decides cannot be seen.
- **Cell 96:** the log count axis starts above 1, so bins with one contact vanish. The deciding shares (0.485 and 0.553) are not shown.
- **Cells 19, 53, 56 and 99:** bars on cut axes. The axes are labelled, but cell 99 exaggerates margins as small as 0.004.
- **Cell 49:** 43 cannot be told from the 43.2 limit.
- **Cell 53:** Subject 9 cannot be told from 0.75.
- **Cell 72:** the voltage row, which carries one of the five parts, is too thin to read.
- **Cell 65:** the boxes are not named.
- **Cell 28:** the legend covers the error bars of Subjects 10 and 11.
- **Cell 22:** reading (c) is missing.
- **Cell 46:** shows contact counts only, not accuracy or the significant share.
- **Cell 6 (data check):** the title says the clock is shared, but Subject 12's two curves nearly coincide.
