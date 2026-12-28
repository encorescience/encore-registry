The one paper the archive links to this dataset is the paper behind its data. I wrote the verdict to `papers/match/ebrains-a2kp-fkd.yaml` and the file passes validation.

- **doi:10.1038/s41598-020-72362-3**, "Disruption of NREM sleep and sleep-related spatial memory consolidation in mice lacking adult hippocampal neurogenesis": **primary**.
  - **Deciding evidence:** the paper's Data availability section says its data are "available in the EBRAINS repository https://kg.ebrains.eu/search/instances/Dataset/830f33f1-cb6e-45ac-9203-11f23e97c273". That ID is this dataset's own EBRAINS Knowledge Graph entry.
  - **Supporting evidence:** the paper's final groups were 10 Cyclin D2 knockout mice and 10 wild-type mice, tested over three days in a water maze with 24 h EEG and muscle (EMG) recordings. The dataset description lists the same.
  - **Why the checks missed it:** the cheap checks reported `names_this: false` because the paper cites the dataset by that ID, not by its DOI (10.25493/A2KP-FKD).
  - **One caveat:** the paper also reports counts of dividing cells (Ki67-stained) from brain tissue. The dataset description does not mention these, so findings that use the cell counts may not be testable from this dataset. I put this in the verdict's reason.
