**doi:10.1371/journal.pone.0307406: `primary`**

- **Deciding evidence:** the dataset's README says its EEG tasks were "adapted from these tasks (Isbell et al., 2024)", which is this paper. The dataset holds both tasks the paper analyses (passive auditory and active visual oddball) and the childhood socioeconomic status (SES) reports. The age range (18 to 30) also matches, and all three of the paper's authors are among the dataset's four.
- **What is uncertain:** the paper does not name this dataset, which was published later. It analyses 86 adults and the dataset has 127. That all 86 are among the 127 is my inference, and the reason in the file says so.
- **The other source the paper names:** the paper points to OSF:43h75 for its scripts and the data file used in its analyses. The OSF listing shows a CSV table, a data dictionary, and two folders (MMN and P3b). I did not open the folders or any data file, so I did not confirm whether they hold any EEG recordings.

The verdict is in `papers/match/openneuro-ds005863.yaml`, and the file passes validation. Nothing was committed.
