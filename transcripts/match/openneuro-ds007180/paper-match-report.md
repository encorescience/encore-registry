**doi:10.1523/eneuro.0076-26.2026: `primary`**

- **Deciding evidence:** the paper's "Data and code availability" section names this dataset as its data: "Raw data, task design scripts, and analysis' scripts for this experiment can be found at https://openneuro.org/datasets/ds007180 and https://osf.io/e3gxj/…, respectively."
- **Metadata agrees:** the archive lists 25 subjects with BrainVision EEG and one task, `exo`. The paper reports a final sample of 25 participants, recorded with a 63-channel BrainVision system.
- **The other identifier:** the script check left this paper undecided because it also names OSF:e3gxj. I read the "respectively" as placing the scripts on OSF and the raw data on OpenNeuro, so I added no `data_in`. I did not open the OSF project to confirm this.

The verdict is written to `papers/match/openneuro-ds007180.yaml`, and the file passes validation. I opened no data files and made no commits.
