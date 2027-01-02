The round 2 revision of `burleigh-2023-01` is finished. The final full run passed with 0 errors in 21 minutes, and nothing has been committed or pushed.

## Outcomes
All 55 verified outcomes stay as they were: 37 reproduced, 5 partially reproduced, 10 not reproduced and 3 blocked. Four skin conductance (SCR) outcomes now carry a `proposed` change, so a third verification round is needed:

| Claim | Now | Proposed |
|---|---|---|
| `scr-visual-acquisition` | partially reproduced | reproduced |
| `scr-no-imagery-to-view-generalization` | not reproduced | reproduced |
| `scr-other-pairs-not-different` | partially reproduced | reproduced |
| `scr-bayes-generalization` | not reproduced | partially reproduced |

- **Reason:** the group's earlier study cites Bush et al. (2018) for its filter, and that paper ran it in one direction only. The main analysis here runs it in both.
- **Caveats, stated in the notebook and the record:**
  - I read that source when the results for both directions were already known.
  - It is still an assumption that this paper filtered its signal at all.
  - Three of the four changes depend on subtracting the starting level before filtering.

## Added or corrected
- **SCR tests:** every test now runs at seven cut-offs in both filter directions.
- **Critical finding (two SCR files that hold another run):** the rating is kept. The notebook now searches every SCR file for the two missing recordings and does not find them.
- **Joined SCR files:** the verifier inferred that sub-12's file begins with another person's recording. It does not: the files match because they start with the same flat line.
- **Insula classifier, imagery to visual:** P is 0.067, but 0.035 if the classifier's offset is set differently for two people. I kept the standard LIBSVM setting, and the notes now say this.
- **Plots:** the ones the verifier asked for are added or redrawn, and I looked at each.
- **Text and record:** I corrected the sentences the verifier found unsupported, several findings and the README. I also filled the gaps it found in the round 1 record.

## Not done
- **Comparison with FSL:** it cannot be installed in the locked environment.
- **Sample sizes:** they stay smaller than the paper's because files are missing from the dataset.
- **Plots for the missing SCR and T1 files:** none added, as the verifier agreed they would add little.
- **Questions for a reader:** none raised, as the verifier reported no misreading of the paper. It did not re-read the paper this round.
