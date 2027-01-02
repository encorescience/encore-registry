**doi:10.1073/pnas.2401317121, "Deciphering the neural responses to a naturalistic persuasive message": `primary`**

- **Deciding evidence:** the paper's data availability section says "The data reported in this manuscript are available at an online repository, https://openneuro.org/datasets/ds005518/versions/1.0.0". The registry targets version 1.0.1 of the same dataset.
- **Supporting evidence:** the archive entry has the same title, 50 subjects and fMRI during the healthy eating call, and it asks users to cite this paper.
- **OSF links:** the script flagged two OSF links (6ewy5 and 894mk). They hold the product images and the English translation of the narrative, not recordings.

**For whoever writes the claims:**
- **Behavioral data:** the authors' GitHub repository (intoumanis/fMRI_persuasion) says it holds the behavioral data. The persuaded and unpersuaded groups are defined from the bids, so an attempt may need it. I did not check whether the dataset also includes the bids.
- **Bidding-task scans:** the archive lists only one task, "Narrative", with one functional scan per subject. The paper also scanned the bidding task. I think each scan covers the whole session, because the archive's file sizes fit the paper's average of 1,239 volumes, but I did not open any data file to confirm this.

`papers/match/openneuro-ds005518.yaml` passes validation, and I did not commit or push anything.
