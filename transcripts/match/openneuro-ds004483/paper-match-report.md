**doi:10.7554/elife.84376** ("Brain-imaging evidence for compression of binary sound sequences in human memory"): `partial`

- **Deciding evidence:** the paper's Data availability section names two datasets it generated. They are "ABSeqMEG OpenNeuro 10.18112/openneuro.ds004483.v1.0.0", which is this one, and "ABSeqfMRI" (ds004482).
- **What this dataset holds:** the MEG experiment. The archive lists 19 subjects with MEG only, matching the paper's "Nineteen participants" in the MEG experiment.
- **What it lacks:** the fMRI experiment, run on a separate group of 23 participants. Those findings rest on OpenNeuro:ds004482, which I listed in `data_in`.

An attempt on this dataset can therefore test the paper's MEG findings but not its fMRI ones.

I used the paper's stored full text and the dataset's entry in `targets/`. I did not open the OpenNeuro page or any data file. The match file `papers/match/openneuro-ds004483.yaml` passes validation.
