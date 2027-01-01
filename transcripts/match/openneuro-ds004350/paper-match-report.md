**doi:10.3389/fnhum.2020.00246: `partial`**

- **Deciding evidence:** the dataset's README cites this paper as the original experiment. It says "Two sessions of each task were conducted on the first and last day of the neurofeedback experiment with 24 participants". That matches the paper's executive functioning battery: n-back, SART and local-global tasks with EEG, before and after training, in 24 participants.
- **Testable on this dataset:** the findings on those three tasks, including faster n-back reaction times after training and no significant SART or local-global effects.
- **Not testable:** the frontal theta findings. They rest on the eight days of neurofeedback training recordings, and the dataset's task list and file names show only the three tasks.

**Uncertain points**
- **Location of the training data:** the paper's data statement links OpenNeuro ds001787. That dataset's metadata describe a separate meditation study by the same authors, with 24 subjects interrupted about every 2 minutes. The link looks like a mistake, so I left out `data_in` and explained why in `reason`.
- **Group labels:** I did not check whether the dataset says who received sham feedback, because that meant opening its files. The group comparisons depend on it.

`papers/match/openneuro-ds004350.yaml` passes validation.
