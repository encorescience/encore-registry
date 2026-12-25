**`primary`: doi:10.7554/elife.17328**, "Midbrain dopamine neurons signal aversion in a reward-context-dependent manner"

**Deciding evidence:** the dataset's file names match the paper's recordings task by task. The number of mice in each task is identical, 14 in total. I matched file labels to tasks from these counts, because the metadata does not define the labels.

| File label | Task in the paper | Mice | Units in files | Neurons in paper |
|---|---|---|---|---|
| `Mixed` | mixed prediction | 3 | 27 | 26 |
| `HighR` | high reward probability | 4 | 17 | 17 |
| `HighR2` | high reward probability 2 | 4 | 17 | 17 |
| `LowR` | low reward probability | 3 | 13 | 12 |
| Total | | 14 | 74 | 72 |

The archive abstract also describes the same preparation: optogenetically identified dopamine neurons in the lateral VTA of mice, recorded in four variations of a classical conditioning task with water reward and air puff.

**Uncertain points:**
- **No dataset named:** the paper's text names no dataset, so the match rests on this correspondence and the archive's `primary_article` relation. The Dryad deposit dates from 2023.
- **Two extra units:** the files hold one more `Mixed` unit and one more `LowR` unit than the paper reports, and the metadata does not explain them.
- **Eye video:** the metadata does not say whether the eye-area data behind the blinking analysis (Figure 6) are included, so those claims may not be testable.

`papers/match/dryad-8cz8w9gxj.yaml` passes validation. I did not open or download any data files, and nothing was committed.
