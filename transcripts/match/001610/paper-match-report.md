I judged the one paper the archive names, doi:10.1038/s41586-025-09778-2 ("Integrator dynamics in the cortico-basal ganglia loop for flexible motor timing"), as **primary**.

- **Deciding evidence:** the paper's Data availability section says "The recording data in NWB format is available at the DANDI archive (ID 001610)."
- **Why the checks didn't settle it:** the script did not find this dataset named in the paper, and it flagged Zenodo:17343841 as another dataset. That Zenodo record is the paper's code archive, given under Code availability, so it is not data.
- **Supporting evidence:** the archive metadata says the dataset is "Data from" this paper (Yang et al., Inagaki lab). It covers 48 mice with ALM and striatum recordings (165 ALM files, 96 striatum files). The paper reports multi-region recordings in the frontal cortex and striatum of mice and lists a group of 48 mice.

The verdict is written to `papers/match/001610.yaml` with `by: agent`, and `python tools/paper_match.py validate` passes (exit 0).
