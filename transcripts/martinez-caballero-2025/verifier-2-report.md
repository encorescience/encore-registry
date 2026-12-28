**Round 2 verification: doi:10.1007/s00213-025-06927-3 on ZENODO:23645920**

I read the printed outputs and did not re-run the notebook or download the data. Cell numbers count from 0. The claims file has 23 claims. The attempt record has 23 outcomes: 20 reproduced, 1 partially reproduced and 2 blocked.

## 1. Outcomes and assumptions

**I agree with all 23 outcomes.** Each follows from its criterion and the printed values.

| Claim | Agree | Outcome | Marked `assumed` |
|---|---|---|---|
| fig2a-visd-reduces-open-arm-time | yes | partially_reproduced | yes, Bonferroni family |
| fig2a-exercise-stress-not-different | yes | reproduced | no |
| table1-closed-and-total-entries-increase | yes | reproduced | no |
| epm-closed-arm-latency-welch | yes | reproduced | no |
| fig2b-visd-shortens-dip-latency | yes | reproduced | yes, Bonferroni family |
| fig2b-exercise-prevents-dip-latency-effect | yes | reproduced | yes, Bonferroni family |
| fig2c-fewer-dips-exercise-stress | yes | reproduced | no |
| dip-frequency-anova-no-effect | yes | reproduced | yes, Type III |
| fig2d-grooming-frequency-main-effects | yes | reproduced | no |
| fig2d-visd-or-running-alone-reduce-grooming | yes | reproduced | yes, Bonferroni family |
| fig2d-exercise-prevents-grooming-reduction | yes | reproduced | no |
| fig2d-exercise-stress-grooming-like-non-stressed | yes | reproduced | no |
| fig2e-exercise-increases-grooming-time | yes | reproduced | no |
| fig2e-exercise-stress-groom-longer | yes | reproduced | no |
| grooming-latency-no-effect | yes | reproduced | no |
| fig2f-visd-or-running-alone-raise-di | yes | reproduced | yes, Bonferroni family |
| fig2f-exercise-prevents-di-increase | yes | reproduced | yes, Bonferroni family |
| fig2f-exercise-stress-di-like-control | yes | reproduced | no |
| tables2-new-object-explored-more | yes | blocked (data_missing) | no |
| tables2-latency-only-visd | yes | blocked (data_missing) | no |
| figs1-social-interaction-no-effect | yes | reproduced | no |
| fig3-cpp-days-effect | yes | reproduced | no |
| fig3-cpp-only-running-group | yes | reproduced | no |

**The seven assumptions are stated and reasonable.**
- **Bonferroni family (six outcomes).** These are exactly the six that change under M3b in cell 9. The record says the p-values are in effect uncorrected, and that the match with the paper's significance levels is not independent support.
- **Type III (dip-frequency-anova-no-effect).** It is the only outcome that changes under Type II in cell 9. Type III is the SPSS default and the only type that gives the paper's main effects (cell 6).

**Outcomes left unmarked are acceptable.**
- **fig3-cpp-only-running-group** depends on the pooled error. The criterion prescribes that error, and it returns the paper's F of 6.562. The paired t test is only a variant.
- **table1-closed-and-total-entries-increase** holds under both readings on the deposited values. Its dependence on the family once the blank total is restored is disclosed in cell 26.

**Claims file against the paper.** All quotes are in the paper's text, and I found no misreading that changes a test. One supporting statement in M3 is too broad: "every pair they report is of this kind".
- It holds for the Bonferroni pairs in the Results.
- The Discussion also compares VWR+VISD with Control+Expl, which crosses both factors, for open-arm time and for the discrimination index.
- This slightly weakens the textual case for reading (a), but reading (a) remains the better supported.

## 2. Sentences against the outputs

**"Result:" conclusions.** Every number in the 21 conclusions matches its output, and I found no unsupported sentence. Two omit a fragility that cell 9 shows, when values are screened with z over all mice (`M1d_all`):
- Cell 20: fig2a-visd-reduces-open-arm-time becomes not reproduced.
- Cell 26: table1-closed-and-total-entries-increase becomes partially reproduced.

**Summary (cell 93)**
- "It is the table the paper analysed: the F values the paper prints come back from it." This is too broad. The body of Table 1 was not available, so its F values were never compared. Cell 6 covers only the F values printed in the text. Cells 5 and 7 have the same overstatement ("every F the paper prints", "Every F agrees").
- "The grooming frequency outlier that Table S1 places in VWR+VISD is blank in Control+VISD." Cell 91 shows a blank in Control+VISD and none in VWR+VISD. It does not show that they are the same mouse. Finding 3 words this correctly.
- "Comparisons within a level of the other factor are assumed, because they give the paper's significance level for all nine pairs". The counts are right, but the caveat of cell 13, that this is not independent support, is missing here.

**Other notebook text**
- Cell 10: reading (d) "does not give its F values or degrees of freedom." No F under (d) is printed. Cell 9 also shows that (d) within group removes nothing from PTOA, TGR, DI or ISI, so for those it gives the same F and df. The sentence can hold only for LDIPS, FGR, LCA and DIPS.
- Cell 13: "every pair they report shares a level of one factor." This is untrue as worded. The Games-Howell pair VWR+VISD against Control+Expl (dips) crosses both factors. It should say "every Bonferroni pair in the Results".
- Cell 9: the `TypeII` column repeats the main result for the two CPP claims, because `judge` does not apply Type II to them. Only a code comment in `visd.py` says so. From the printed group means, I get Type II interactions with Days of F = 2.35, 0.05 and 0.52, so no outcome would change.

**README.** The outcome table, the count of seven assumptions and the run time are supported. Two parts of the "Checks made on the data" paragraph are not:
- "ranges against the length of each test": the notebook compares only the plus maze and place preference with a test length (cells 3 and 4). The paper gives no length for the splash test.
- "every F value the paper prints for these measures against the F from the table. All of these passed": this is not so for the closed-arm and total entries, whose F values are in the unread Table 1. The CPP simple effect also has 43 error df against the paper's 44.

**Attempt record notes and responses.** The numbers match, with these exceptions:
- **fig2d-exercise-stress-grooming-like-non-stressed:** "grooms 2.0 times fewer than Control+Expl … and 1.7 times more than VWR+Expl" reads as ratios. Cell 54 shows differences of −2.0 and +1.7 bouts. Cell 55 words it correctly.
- **table1-closed-and-total-entries-increase, first deviation:** "The paper prints no F for this test" is unsupported and conflicts with the third deviation, which says Table 1's F values "could not be compared". It should say the F values were not available.
- **fig3-cpp-days-effect, response:** "It removes no mouse" is not shown by any output. Cell 9 prints only the outcome of screening over all mice, not the number of mice.
- **table1-closed-and-total-entries-increase, response:** I cannot check the 503 error from the publisher's page.

**Round-1 reasons.** All 23 are in my own words, identical to my report apart from formatting. The summary under `reviewed` is a fair account.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 Bonferroni family | Resolved. The caveat is missing only from the Summary. |
| B2 Type III for dips | Resolved: marked as assumed, with a finding and a question to the authors. |
| B3 "Only VWR+Expl" | Resolved in cell 88 and the notes. |
| B4 Table S1 match | Resolved in cells 8 and 10. |
| B5 `M1d_all` for CPP | Resolved in the code. The number of mice removed is not printed. |
| B6 Second screening | Resolved in cell 10, apart from the sentence quoted above. |
| B7 Restored total | Resolved in cell 26 and the notes. |
| B8 Blanks and the grooming outlier | Resolved as findings 2 and 3. |
| B9 44 against 43 error df | Resolved as finding 7. |
| C1 Table 1 body | Open. |
| C2 Means against the figures | Open. |
| C3 Group codes in the readme | Resolved. Cell 3 prints them and they match the labels. |
| C4, C5 Blanks, CPP threshold, original z-scores | Open. They need the authors' unscreened data. |

**What remains that bears on a conclusion.** None of these is an error in the analysis:
1. Six outcomes depend on the unstated Bonferroni family, and one on Type III. Only the authors can settle this.
2. Table 1 is unread, so the reading behind table1-closed-and-total-entries-increase is unconfirmed. Both readings give reproduced on the deposited values.

The wording problems in section 2 should be corrected, but none changes an outcome.

## 4. Critical findings

**No finding is rated `critical`, and I would not raise any to it.** The outputs show no mislabelled, duplicated or misfiled data. Group codes and sizes match, derived columns agree with their parts, no rows are identical (cell 3), and the text's F values are recovered (cell 6).

The ratings given are right: finding 1 `major`, findings 2 to 5 `minor`. Two of them state things their named cell does not show:
- **Finding 2** names cell 90, but the restored total of 36 and z = 2.73 are printed in cell 25.
- **Finding 4** names cell 92, which does not print that the readme "refers to the article's Methods for details". That the article does not describe the tail suspension and defeat-session measures is true of the supplied text, but it is not an output.
