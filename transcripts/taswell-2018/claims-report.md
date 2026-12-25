I wrote `claims/taswell-2018.yaml` with 53 claims. It passes the schema and `tools/claims_check.py` with 0 problems. I did not commit it.

**Text read:** the version of record (PNAS 115(52):E12398-E12406) with its Methods, plus the one supplement (Figures S1 to S6 and the familiar-block results printed under S1 to S4). I read the figures in the PDFs. The paper links no code. For the dataset, I read only its title and description on the archive.

**Counts**

| Item | Claims |
|---|---|
| Total | 53 |
| With a quote | 53 |
| With statistics | 46 |
| With a criterion | 53 |
| With expected values | 2 |

- **Expected values:** these are the share of choices of a loss cue with zero tokens in each task (12.5, 17.5, 13.2 and 2.6%) and the 57% of sessions best fit by the CUE model. The tolerance is 10%.
- **Data needed:** every claim rests on the paper's own recordings.

**Details the paper leaves open, with the readings named**
- **ANOVA interaction terms:** (a) monkey-by-factor random interactions are included, or (b) they are not. The printed degrees of freedom support (a).
- **Learning t tests:** the correlation of accuracy with trial is computed on each animal's session average, or per session and then averaged. For task 2 (0 vs. -2), task 3 and task 4, mean accuracy against 0.5 is a third reading.
- **Familiar-block tests against chance:** values untransformed or arcsine transformed. For task 3, the correlation with trial is a further reading.
- **Model performance:** fitted choice probabilities, or simulated choices.
- **57% of sessions:** the mean over animals, or all sessions pooled.
- **Zero-token percentages:** of all trials, of trials where a loss cue was chosen, or of trials begun with zero tokens. Each is taken over novel blocks or all blocks, and pooled or per animal.
- **Reaction time:** from image onset to leaving fixation, or to acquiring the chosen image.
- **Post hoc condition set:** the six conditions pooled over tasks as in Figure 7, or the conditions within each task.
- **Familiar vs. novel aborts:** task 4's -1 vs. -4 counts as the loss-loss condition, or it does not.
- **Standard or inferred choices, stated as such:**
  - statistics: arcsin(sqrt(p)), type III sums of squares, Pearson correlation, the usual BIC formula
  - procedure: random-start fitting, aborted trials left out of accuracy

**Missing from the paper**
- It does not report the number of sessions per animal, the optimizer or parameter bounds, or a definition of reaction time.
- These findings have no printed test:
  - the task 4 per-condition group effects
  - the Figure S5 model fits
  - the comparison with a separate inverse temperature for losses
  - the ranking of the best task 1 conditions
  - the Conclusion's statement that deficits were confined to pairs of gains

  Their criteria use the paper's nearest own test, or direction or rank where it has none, and say so.
- The direction of the familiar-block group effects in tasks 2 to 4 is not stated, so the criteria only ask for it to be reported.

**For the second reader and the author**
- The file's opening comment lists three inconsistencies in the paper. One is that the Discussion says the CUE model fit best in all tasks, while the Results give 57% of sessions.
- The dataset also holds data from Taswell et al. (2023) and unpublished data, so the author must first select the seven animals and four tasks of this paper.
