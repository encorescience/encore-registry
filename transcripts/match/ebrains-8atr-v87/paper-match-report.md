**10.1101/2024.09.20.613901: `partial`**

- **Deciding evidence:** the paper's Data availability statement names this dataset ("available at https://doi.org/10.25493/8ATR-V87"). The archive metadata describe only four adult male Long-Evans rats, while the Methods use those four rats and sixteen mice.
- **Testable on the dataset:** the rat findings, which are the DISSeCT pipeline's development and validation, and its comparison with Keypoint-MoSeq.
- **Not testable on it:** the Parkinson's disease and levodopa findings in mice (Figs 7 and 8). The paper names no other deposit for the mouse recordings, so I left out `data_in`.

**Other points**
- **Published version:** the stored text is the PLoS Biology paper (10.1371/journal.pbio.3003431), which has a new title. That is why the title check failed. `papers/triage.yaml` may need the published DOI in place of the preprint; I did not change it.
- **Other records named:** the two Zenodo records the checks flagged are software (DISSeCT and INSpECT), not data.
- **What I could not check:** the EBRAINS dataset page timed out, so I did not see its file list. I used the entry in `targets/ebrains.json` and the DataCite record, whose descriptions match. The absence of mouse data therefore rests on the metadata, not on file names.

`papers/match/ebrains-8atr-v87.yaml` passes validation, and its status is `matched`. Nothing was committed.
