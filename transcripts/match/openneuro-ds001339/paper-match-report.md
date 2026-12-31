**doi:10.1371/journal.pone.0196503 (Tso et al. 2018): `partial`**

- **Deciding evidence:** the Data Availability statement on the publisher's page says "Data of the independent study is available from https://openneuro.org/datasets/ds001339/versions/00001". The stored text in `paper/` leaves that section out, which is why the cheap checks could not settle it.
- **Supporting evidence:** the paper analysed 14 participants, and the dataset has 14 subjects and one task, `iaps`. The dataset also asks users to cite this paper.
- **Why not `primary`:** the same statement places the meta-analysis data at NeuroSynth (http://neurosynth.org/analyses/terms/social/). The meta-analysis findings rest on that map, and so do the 11 regions used in the ROI and conjunction analyses. I listed it in `data_in`.
- **What can be tested:** the whole-brain social versus non-social findings can be tested on this dataset alone. The ROI and conjunction findings also need the NeuroSynth map.
- **Uncertain:** the archive lists 68 functional runs, where 14 participants with 5 runs each would give 70. The paper mentions discarding only one run, and the metadata does not explain the difference.

The dataset has a usable paper, so an attempt can go ahead. The match file passes validation, and I opened no data files.
