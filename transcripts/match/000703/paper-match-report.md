**DANDI:000703: one paper judged, `partial`.** The validator passes on `papers/match/000703.yaml` (exit 0). I opened no data files and committed nothing.

**doi:10.1016/j.cub.2025.09.053, "Behavioral and circuit principles of temperature gradient navigation": `partial`**

- **Deciding evidence:** the paper's Key resources table lists "Constant temperature behavior 28 °C", from "This study", at `https://doi.org/10.48324/dandi.000703/0.250814.1914`. That is this exact dataset version.
- **Why not `primary`:** the dataset is one of ten uniform temperature conditions, so only findings on swimming at a uniform 28 °C can be tested on it. The main navigation findings rest on the gradient experiments (DANDI:000707 and DANDI:000708). The neural findings rest on the calcium imaging (DANDI:001337 and DANDI:001339).
- **Other data:** `data_in` lists all 13 other dandisets and 5 Zenodo records the paper names.

**Uncertain:** Table S1 counts 44 experiments at 28 °C, but the archive has 22 files in 22 subject folders, and its summary says 24 subjects. Two fish swam at a time in separate lanes, so each file may hold two experiments, but the metadata do not say so. This is recorded in `reason`.
