I wrote `claims/mendoza-halliday-2024.yaml` with 56 claims, and the checker reports 0 problems. I didn't commit anything or open the dataset's files.

**Text read:** the full PubMed Central text (PMC10939754): main text, STAR Methods and the legends of Figures 1 to 6. Its header says "version of record", but it ends with an accepted-manuscript notice. The file records this.

**Counts:** all 56 claims have a quote and a criterion, 27 have statistics and 7 have expected values.

## Missing
- **Supplement (Figures S1 to S6, Table S1):** not supplied. I went ahead because the main figures, their tests and the Methods are all in the main text, as earlier claims files have done. Nine claims rest wholly or mainly on sentences citing Figures S2 to S6; their criteria say so, except `fig6f-mst-effect-temporary`, which also cites Figure 6F.
- **PDF:** none, so values only drawn in the figures (such as the percentages in 2B, 5K and 6I) have no expected values.
- **Analysis code:** it is in the same Dryad deposit as the data, so I did not read it. It may settle several of the open details below, and the file tells the author to look there first.
- **Reference list:** empty in the text, so the ROC function the Methods cite is not identified.

## Details left open, with the readings named
- **Significance of an auROC:** the ROC function's P value, or a label shuffle. The alpha is not stated, so 0.05 is assumed.
- **Neuron sample for Figure 2:** the counts in the Results or those in the Methods. The P values printed for Figure 2G fit the Results counts.
- **Monkey Sh's four directions:** which pair to use when neither is significant, and how all four enter the ANOVA and the decoding.
- **auROC over time:** the shape of the 200 ms kernel, and which time bins are tested.
- **Percentages in 5K, 6I and 6L:** the test is not named and the denominator is unclear.
- **Chi-square tests in 2F:** the denominator and the number of Bonferroni comparisons.
- **Neuron classes in 5L and 6J:** which trials define the class, and which control sample is used.
- **"One third modulated" and the 19 ms latency:** the test, the sample, and how a latency window is timed.
- **Vague wording:** "progressively", "high", "near chance", "shifted" and similar words have no test behind them, so the criteria judge by order or majority.
- **Smaller points:** the control for unilateral sessions, the trials behind the 8% and 28% distractor figures, and the neurons used for S6J.

## Contradictions within the paper
- **Session counts:** test-opto is 22 and 44 in the Results but 23 and 43 in the Methods; delay-opto for monkey Sh is 30 or 32.
- **Figure 3F test:** a paired t-test in the Results, a rank sum test in the Methods. The Methods decide.
- **Contralateral reaction time:** the tail of the test is worded in opposite directions. The Results' direction decides, because it matches the claim.
- **Figure 4K neurons:** the legend and the Methods select different neurons. The legend decides.
- **Cue-response test:** unpaired in one place and paired in another. Both are run.
