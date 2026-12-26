# Verifier report, round 2: martinez-2022-01

The claims file and the attempt record both hold 74 claims, with matching ids. The record has 51 reproduced, 12 partially reproduced, 7 not reproduced and 4 blocked. The README table and the notebook Summary (cell 236) match it. Cell indices are those of the current notebook, unless marked round 1.

## 1. Outcomes and assumptions

I agree with 73 of the 74 outcomes. I would mark two of those 73 as assumed.

**Disagree**
- **figs2-2-faster-decrease-with-cutoff** (reproduced, assumed). I would rate it not reproduced.
  - The first reading in the claims file is sessions 6 and 7. With the notebook's main curve, the area there is larger with the cutoff: 1.04 or 0.94 against 0.63 (cell 86).
  - The outcome rests on the second reading, late sessions: 1.07 against 1.14, p = 0.29.
  - The sentence in the paper cites Figure 2, supplement 2, whose panel G shows the third and seventh sessions.
  - The reason given for the switch is fair (only 3 comparison sessions, from rats 11 and 12). It shows a weak test, not support for the claim. The assumption is stated openly.

**Agree, but `assumed: true` is missing**
- **fig7n-steeper-initiation-curve** and **fig7n-share-by-5s**.
  - Both criteria ask for curves of 8-lick trials. Cell 17 now shows that the deposited curves hold all trials.
  - With 8-lick trials, available for 10 of 20 adolescent sessions, p2 is 0.571 (633 to 0.773 × 10⁰ expected, that is 0.633 to 0.773) and the adolescent share is 60.7% (63 to 77 expected). Both would be partial (cells 215 and 218).
  - Using all-trial curves is reasonable, because the deposited curves of the same 10 sessions give a similar 0.562. The outcomes still rest on that choice.

**Assumptions already marked**

| Claim | Stated | Reasonable |
|---|---|---|
| figs2-2-faster-decrease-with-cutoff | yes | weak, see above |
| fig4k-task-by-wait-interaction | yes | yes; a ratio per unit is unstable when the mean is near zero |
| fig5g-expected-no-reward-discriminates-best | yes | yes; it is the first reading, and the second fails (p = 0.11) |
| fig7k-outcome-activity-no-age-effect | yes | yes, but fragile: the second reading gives p = 0.080 |
| figs7-4dh-nonimplanted-regressions | yes | yes, see below |

**Changed since round 1**
- **fig7o-slopes-correlate**: I now agree with not reproduced. With 8-lick trials p is 0.068 to 0.30. The main unit class also fails with all trials (p = 0.097 to 0.16, cell 221).
- **figs7-4dh-nonimplanted-regressions**: I now agree with reproduced (assumed). The README text on NA is printed in cell 230. Without the NA sessions, the adolescent R2 of 0.4856 and F of 82.13 are very close to the paper's 0.4850 and 82.88.

**Claims file:** I found no misreading that changes an outcome. It places the authors' code in the Dryad deposit, as the paper does. The code is in a linked Zenodo record.

## 2. Sentences the outputs do not support

**Wrong or contradicted**
1. "The README and the paper say that multi-units were left out." (cell 236, README, finding 2; the paper half is repeated in the deviations of fig7j, figs7-3f and fig7l)
   - The paper text I was given never mentions multi-units. It says only "units". Its totals (867 and 876) fit the single-unit counts, which implies it but does not say it.
   - The dataset README's wording on this is not printed in any cell.
2. "so the column labelled 1.18 s holds waits below 451 ms" (cell 236, README, finding 25)
   - Cell 11 shows that this row holds 10 to 28% of a session's trials, where the waiting time file has 0.5 to 3%. Finding 6 says the same. The row is the one stored as 0 to 451 ms, but its content is not only such waits.
3. "Joined on that column, 197 of 539 adolescent rows get another cluster's identity" (cell 236, README, finding 5)
   - Cell 8 counts rows whose response class disagrees. A wrong cluster can share the class by chance, so 197 is a lower bound.
4. "The two main effects are the paper's to two decimals." (cell 30, fig1f note)
   - The stage effect is F = 19.86, and the paper has 19.85. Only the second effect (19.91) matches.
5. "Corrected, they give the paper's 15 and 7 pairs." (cell 236, finding 15)
   - True for the 15. The 7 pairs are also there with the labels as deposited (cell 224), so the rat 16 correction changes nothing.
6. "The two valid tests give the paper's t values." (figs2-1cde note)
   - The variation test that matches (t = -0.135) uses the misplaced rows of rat 33. The corrected test gives t = 0.94 (cell 71).
7. "The effect of task has p = 0.003 to 0.11 by reading" (fig4k note)
   - Cell 128 prints values up to 0.51. The range holds only for all trials, units classified on correct trials, and without the per-unit ratio.
8. "In rat 29 alone the interaction is significant." (fig4b note)
   - True among the five rats. Rat 41 also has p = 0.026 (cell 104).

**Not shown by any output**
- "The histograms are flat near the peak" (fig4a note).
- "12 empty and 2 of clusters without a file" (cell 236, README, finding 5). Cell 3 supports only the total of 14.
- "the files' SHA-256 are those Dryad lists" (README, cell 0). Cell 3 prints the hashes but does not compare them.
- Everything taken from the authors' scripts, including line numbers and "The lists support the two label corrections" (cell 0, finding 26). I did not re-check the code this round.

**Unclear or incomplete**
- "No reading gives a matching peak for both trial types." (cell 108). Several rows of cell 107 have both peaks at 0.40 s. It should say that no reading puts both within tolerance.
- "These problems are not visible in the files" (README heading). The multi-unit flag is in neuronID.xlsx.
- "The panels in Figure 2, figure supplement 1D and 1E, and Figure 7, figure supplement 1E and 1F, show these measures." This can be read as saying that the published panels carry the errors. The printed latency and sequence statistics do not match the faulty sheets (0.683 against 0.25; 0.066 against 0.0003; 0.231 against 0.030). Only supplement 1E of Figure 2 does.
- The fig7n-steeper note omits a contrary result. With early and late 8-lick curves together, adolescents are less steep (0.355 against 0.375, p = 0.02, cell 215).
- The fig7e note omits that the differenced deposited curve for rats 21, 25 and 26 peaks at 2.15 s, before the criterion (cell 164).
- The fig7o note says all fits converged. One activity slope is 27.04 (rat 47, 8-lick trials, units classified on all trials), which is not a usable estimate (cell 221).
- Finding 22 says the response matrix gives the 235 and 124 neurons of Figure 7M. Cell 23 gets 235 only by dropping units active in the lick window, and it does not do so for the adults (263 without that step).

The other result figures I compared with the outputs agree with them.

**Round-1 reasons in the record:** all 74 begin with my own table text. The added section B points are fair shortenings, and the 72 agreements and 2 disagreements are correct. The cell numbers in them refer to the round-1 notebook and no longer match. The record should say so.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 authors' code | Resolved. Cited and used. |
| B2 order of smoothing and scaling | Resolved as analysis: five ways are shown. It exposed the weakness of figs2-2-faster-decrease. |
| B3 wrong measures in session sheets | Resolved. The invalid tests are not counted. |
| B4 grouping of the port exit array | Resolved. Cell 11 shows the previous exit moving from 3.4 to 8.9 s back, and refitted shares give p = 0.15 and 0.37 (cell 119). |
| B5 intervals and trials in fig7m and fig7o | Resolved as far as the data allow. The eleven intervals are not in the deposit, and this is stated. |
| B6 meaning of code 1 | Resolved. 14 of 15 rats support premature (cell 10). |
| B7 multi-unit rows | Resolved. Stated in the conclusions. |
| B8 premature percentages | Explained for six of eight rats. Rats 21 and 25 remain open. |
| B9 trials in the deposited curves | Resolved: all trials. This creates the missing assumption on fig7n. |
| B10 8-lick variants | Run. The deposit's 8-lick flag is doubtful, and this is stated. |
| B11, B12, B13 | Resolved. |

**What remains that bears on a conclusion**
1. figs2-2-faster-decrease-with-cutoff depends on which sessions are used.
2. The two fig7n outcomes need `assumed: true`, and the contrary early-and-late result should be reported.
3. fig7m and fig7o take the 8-lick layer as the main run, although its flag looks misplaced. Neither outcome changes with all trials and the main unit class.
4. figs7-1d depends on using computed percentages, and the listed ones are unexplained for rats 21 and 25.
5. The latency tests in figs2-1cde and the sequence test in figs7-1efg cannot be completed from this deposit.

## 4. Findings rated critical

Six findings are rated critical. None gives `versions` or `fixed_in`. Cell 0 says that the other version (161133) was not read. Each finding names a cell.

| No. | Cell | Does the output show it? | Rating |
|---|---|---|---|
| 1, timing codes reversed | 10 | Yes. Code 2 matches timely histograms at 0.88 and 0.92, code 1 at 0.43 and 0.30. Used as labelled, the effect reverses. | Critical is right. |
| 2, adolescent rows are multi-unit | 9 | The counts, yes: 539 of 539, 515 of 515, 70 of 194, 258 of 416. What the README and the paper say is not shown, and the paper does not say it. | I would rate it major. The flag in neuronID.xlsx reveals it, and the main effects hold in single units where they can be tested (cells 191 and 203). |
| 3, exit sheets are shifted entry traces | 5 | Yes: 402 and 412 of 815 trials, on all three axes. The remark on the authors' script is not in this output. | Critical is right. |
| 4, session means hold another measure | 7 | Yes, including the 40 copied rows, rats 33 and 34, and the latencies of rats 45, 47 and 49. | Critical is right. |
| 5, neuron IDs are file positions | 8 | Yes for the offsets of 1, 2 and 14 and for the 342 of 539 class matches. The 197 is a lower bound, and the split into 12 and 2 is not shown. | Critical is right. |
| 25, waiting time columns one interval off | 23 | Yes. All 769 neurons match rows 1 to 10 and none matches rows 2 to 11. The previous-exit times support the row order. The p values of 0.037 and 0.062 are shown. "Holds waits below 451 ms" needs the qualification in section 2. | Critical is right. |
