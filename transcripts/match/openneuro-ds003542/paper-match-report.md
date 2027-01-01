**10.1523/jneurosci.0851-20.2020: `partial`.** ds003542 is the paper's Experiment I, the cross-sectional comparison of adult Spanish speakers learning Basque.

- **Deciding evidence:** the dataset's own page says the paper used the "comprehension and production tasks from this dataset + comprehension and production tasks from a longitudinal dataset".
- **Subject count:** the dataset has 34 subjects. The paper analysed 29 in Experiment I and discarded five more for head motion.
- **What is missing:** Experiment II, the longitudinal study of adolescents learning English. OpenNeuro ds003545, "Adolescent language learners", matches it: 24 subjects (the paper's 19 plus five discarded) over two sessions. I put it in `data_in`. The paper's stored text names no dataset, so this link rests on the archive metadata and matching counts.
- **Consequence:** findings on Experiment I can be tested here. Findings on Experiment II or on replication across the two experiments also need ds003545.

**A second paper to consider for triage:** the dataset's page also lists Gurunandan et al. 2019, NeuroImage, doi:10.1016/j.neuroimage.2019.116040, as using this dataset's comprehension task. `targets/openneuro.json` does not list it for this dataset, so it has no verdict. From the page's description it could be a `primary` match, but I have not read it.

The match file passes validation. I opened no imaging, events or participants files. The dataset page's README does summarise the 2019 and 2020 papers' questions, and says the derivatives folder holds the laterality index data for Experiment I. I left that detail out of the match file.
