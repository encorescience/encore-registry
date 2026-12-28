I've judged the one paper for OPENNEURO:ds004398, and `papers/match/openneuro-ds004398.yaml` passes validation.

- **doi:10.1073/pnas.2205211120**, "Distinct replay signatures for prospective decision-making and memory preservation": **`partial`**.
  - **Deciding evidence:** the paper's own data statement says "The raw MEG data are publicly available on OpenNeuro (https://openneuro.org/datasets/ds004398)", and the dataset's four authors are the paper's authors. So this is the paper's own dataset.
  - **Why not `primary`:** the published version (1.0.0) holds only one subject, sub-231, with one MEG recording of about 1.4 GB. The paper analyses MEG from 24 participants ("inclusion of data from 24 participants for behavioral and MEG analyses"). Its group-level replay findings therefore can't be fully tested on this dataset.
  - **Where the rest is:** the paper puts its behavioral data on OSF (`szjxp`), which I recorded in `data_in`. It names nowhere else for the other 23 participants' MEG.

**Worth knowing before an attempt:** the README still reads "[Info to be added]" for all three trigger sections, so the upload looks unfinished.

**Calls a reviewer may want to check:**
- **`partial` versus `other_data`:** I chose `partial` because the dataset is the paper's named MEG deposit, even though one subject out of 24 allows little group-level testing.
- **Subject count source:** I took it from OpenNeuro's public API (summary and top-level file list only). The archive's own metadata in `targets/openneuro.json` also says 1 subject. I did not open any data file.
