**doi:10.1371/journal.pone.0262718: `partial`**

- **Deciding evidence:** the paper names this dataset as the EEG recorded in its own experiment: "we are making the EEG data publicly available at this time on the OpenNeuro platform: https://doi.org/10.18112/openneuro.ds001810.v1.1.0". Both the paper and the archive README give 40 participants with complete data.
- **What can be tested:** the paper did not analyse the EEG; its findings are behavioural. The README says the event codes mark each trial's lag and whether T1 and T2 were answered correctly. That should allow tests of the new study's accuracy and attentional blink findings, including the anodal/cathodal correlation.
- **What cannot be tested from this dataset alone:** the findings that compare or pool the new study with the original one (London & Slagter). The original study's data are on OSF (`OSF:y6hsf`, recorded in `data_in`), along with all the data from this study.
- **Uncertain:** I judged the behavioural coverage from the README and did not open any data file. The README also says the cathodal post block of sub-07 could not be converted and is there only as a source file.

`papers/match/openneuro-ds001810.yaml` passes validation. I did not commit anything.
