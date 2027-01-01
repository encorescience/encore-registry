**doi:10.1523/jneurosci.0851-20.2020: `partial`**

- **Deciding evidence:** the dataset's README names this paper and says it used "comprehension and production tasks from this dataset + comprehension and production tasks from a cross-sectional dataset".
- **What the dataset holds:** Experiment II, the longitudinal fMRI study of adolescent learners of English. The dataset has 24 subjects scanned in two sessions 3 months apart. The paper analysed 19 and excluded 5 for head motion, which also makes 24. The authors and tasks match too.
- **What it lacks:** Experiment I, the cross-sectional study of adult learners of Basque. Findings that rest on Experiment I, or on comparing the two experiments, cannot be fully tested here.
- **Where the rest is:** `data_in` lists OpenNeuro:ds003542, "Adult language learners". The archive links it to the same paper, and its 34 subjects match the 29 analysed plus 5 excluded in Experiment I.
- **Uncertainty:** ds003542 is my inference. This dataset's README leaves the link to the cross-sectional data as "[add link]", and the stored paper text names no dataset.

`papers/match/openneuro-ds003545.yaml` passes validation. I opened no data files, but the archive metadata query also returned the subjects' ages. They are not in the match file.
