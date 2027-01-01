**`doi:10.1162/imag_a_00273`** ("Reliability of task-based fMRI in the dorsal horn of the human spinal cord") is **`primary`**.

- **Deciding evidence:** the paper's Data and Code Availability section names this dataset: "The underlying data and code are openly available via OpenNeuro ( https://openneuro.org/datasets/ds004926 )".
- **Design match:** the paper describes 40 healthy volunteers scanned with heat-pain spinal cord fMRI on 2 consecutive days. The dataset's README describes the same design, and cites the paper's bioRxiv preprint.
- **Why the checks left it open:** they also found `OSF:a58h9`. That is the study's preregistration, not another dataset.
- **Missing runs:** the dataset leaves out the short-TR runs, but the paper says those "were not included in this study", so its findings do not depend on them.

The verdict is in `papers/match/openneuro-ds004926.yaml`, which passes validation. I opened no data files and committed nothing.
