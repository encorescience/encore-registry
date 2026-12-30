**`10.1371/journal.pone.0128840`** ("Associative Processing Is Inherent in Scene Perception", Aminoff & Tarr 2015): **`primary`**

- **Deciding evidence:** the publisher's data statement says "Data are available at https://openfmri.org/dataset/ds000149". The stored text in `paper/` lacks this statement, which is why the cheap checks could not settle it.
- **Supporting evidence:** the dataset has the same two authors, links back to the paper, and holds 15 subjects, as the paper does. Each subject has two experimental runs and one n-back localizer run. The paper collected six experimental runs, but "only fMRI data from the first two association runs were analyzed".
- **Limits for the claims reader:**
  - Runs 3 to 6 are not in the dataset, so the supplementary adaptation analysis (Figure S2) cannot be tested.
  - I saw no file for the behavioural learning tests in the file list. The correlations between learning and BOLD, and the learner/non-learner split, may not be testable. I did not open `participants.tsv` or any other data file to check.

The match file passes validation (exit 0). `git status` also shows untracked entries such as `.bashrc`, `.mcp.json` and `scripts`. I did not create these; the dotfiles look like sandbox placeholders. The workflow should stage only `papers/match/openneuro-ds000149.yaml`.
