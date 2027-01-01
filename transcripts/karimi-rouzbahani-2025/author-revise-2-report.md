The round-2 revision is done and no outcome changed: 14 claims reproduced, 6 partially reproduced and 15 not reproduced. The verifier agreed with all 35, so I proposed no changes. The final full run and the entry checks pass. Its printed results are identical to the run before it, apart from timings. Nothing is committed.

**Corrected**
- **Finding 5 (HUP157) was our mistake.** The verifier asked for evidence behind one sentence, and checking it showed that the paper's Table S1 has HUP158's values in HUP157's place. The dataset is not at fault. The finding keeps its number but is now about the paper, with no severity.
- **Count of seizure recordings.** Our explanation was wrong. The paper's code uses three of the five ictal recordings for HUP070 and for HUP074, and all five for HUP111. It therefore counts the duplicated seizure twice. That gives 203 recordings, or 204 with HUP158.
- **AUC wording.** The three claims that depend on it now quote the Methods' "threshold-free", which favours class scores. I still follow the code, which uses predicted classes, and say why. From class scores, `figs4-no-demographic-effects` would be not reproduced, and `figs5-epochs-above-chance` and `fig6-separate-windows-better` partially reproduced.
- **Finding 1 (HUP111, critical).** The verifier agreed with the rating. The statement now gives the exact place where the two files differ, shown for all 104 channels.
- **Summary and README.** The summary now lists every choice that changes an outcome. The README adds path lengths, the AUC and the two seed-sensitive claims.

**Added**
- All claims were repeated with the 203 recordings the paper's code names, and no outcome changes.
- The remaining combinations of open readings were run for single time windows, also with no change.
- The notebook now prints the seizure onset labels of the paired contacts. In HUP144, one signal carries both labels.
- Both forms of the single-window test are now given. The interictal gain shows only in the paired form.
- The plots in cells 17, 44 and 47 were redrawn, and I looked at each.
- There is a new question for a reader about the AUC wording, and the earlier question on the insular patient now cites the Table S1 slip.

**Not done**
- PySpi's kernel estimator was not run (estimated at about 13 hours), and the classifier still uses 10 repeats where the paper used 1,000.
- The notebook does not show the earlier 0.05 error in the spectral measures, or the two preparatory runs that differed slightly. It now says so for the runs, and the record says both come from work outside the notebook.
- How the matrices were oriented, which path lengths were used and how first passage time was averaged can only be settled by the paper's authors.
