The round 1 revision is done, except that one conclusion was corrected after the final clean run. That run (`entry.py all`) passed in 110 min, with every notebook under 60. Reading its output showed that the text for `bipolar-reference-similar-count` still had development numbers, so I fixed the notebook and the record.

**Before round 2:** that prose edit means the run stamp no longer matches the entry. The executed copy of `bipolar_reference.ipynb` still shows the old sentence, though its printed numbers are right. The next `run` will execute everything again, and there was no time left for that here. No code changed, and `entry.py check` gives 0 errors.

## Outcomes
The record now has 24 reproduced, 9 partially reproduced, 2 not reproduced and 0 blocked. Three outcomes changed:

| Claim | Before | Now | Why |
|---|---|---|---|
| `pca-optimal-components` | blocked | not reproduced | The search was run. Accuracy peaks at 65 components, not 50, on a nearly flat curve. |
| `fig8-svm-clusters-agree` | not reproduced | partially reproduced | The PCA solver changed. Three of four other seeds would give not reproduced. |
| `fig11-cue-locked-more-smeared` | reproduced | partially reproduced | The PCA solver changed. The counts are 446 v 446 and 769 v 756. |

The last two follow from using the randomized PCA that M5 in the claims file names, in place of exact components.

The bipolar claim stays reproduced, but narrowly: 33.6% of channels against 37.1%, which is 9.5% lower with a limit of 10%. One of the five splits gives not reproduced. This notebook counts 343 average-reference contacts and the main one 344, because rounding in the PCA changes single predictions. I confirmed that rounding effect on one patient.

## Added or corrected
- **Component search:** a new notebook, `component_search.ipynb`.
- **PCA solver:** a comparison of solver seeds and exact components over all contacts.
- **Electrode positions:** a check against the authors' files, which agree in all 8 patients.
- **Labels:** a count of contacts with more than one gray matter label.
- **Bipolar notebook:** it now uses one linear-algebra thread per process, like the main one.
- **Record:** round 1 is recorded with a response for each of the 35 claims, and there is one new finding, a question on the number of components.
- **Questions file:** `questions/rockhill-2023.yaml` has one question, on `table1-response-times`. No claim was changed.

## Not done
- **Label tie-break on the template brain:** its segmentation is not in the dataset. I bounded the effect instead: 144 of 925 contacts have more than one gray label, and no outcome I checked changes.
- **Full component grid for seeds 1 to 4:** these use every third component number, to save time.
- **Question on O1's 979 - 54:** I did not ask one, as it does not misread the paper or affect an outcome.

Nothing was committed or pushed.
