I judged the one paper linked to PHYSIONET:wctecgdb, and `papers/match/physionet-wctecgdb.yaml` passes `python tools/paper_match.py validate`.

**doi:10.3390/s20113275**, "WCTECGdb: A 12-Lead Electrocardiography Dataset…": **primary** (`by: agent`).
- **Deciding evidence:** the abstract describes the same recordings as the archive. The paper says "This dataset, comprises of 540 ten second segments recorded from 92 patients at Campbelltown Hospital, NSW Australia, and is now available for download from the Physionet platform." The archive's description says "The dataset comprises of 540 ten-second segments recorded from 92 patients."
- **Its findings use only this data:** the paper reports the WCT amplitude, the limb potentials and the leads rebuilt from the unipolar signals, all measured on these 92 patients.
- **Why the checks missed it:** the cheap checks marked `names_this: false`. The paper names the dataset only as "WCTECGdb" with reference numbers, and the stored text has no reference list or DOI for the checks to match.

No dataset other than this one holds the paper's data.
