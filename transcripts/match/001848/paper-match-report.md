I judged the one paper on DANDI:001848 as **primary**, and `papers/match/001848.yaml` passes validation.

- **doi:10.1038/s41467-026-74869-1** (Majumder et al. 2026, "Complementary roles of cell-type-specific plasticity…"): **primary** (`by: agent`).
  - **Deciding evidence:** the paper's Data availability section says "The recording data in NWB format is available at the DANDI archive (ID 001848".
  - **Supporting evidence:** the dataset holds 199 ALM recordings combining electrophysiology and optogenetics from 46 mice, which matches the silicon-probe recordings in the Methods. The archive describes the dataset as "Data collected for/analyzed in Majumder et al (2026)".
  - **The other DOI the checks found:** Zenodo 20314082 is the paper's analysis code, not data, so it doesn't make this a partial match.
  - **One caveat:** the paper puts its behavioral learning data in its own Source Data file. I didn't count that as a separate dataset, because the paper names this dataset for its recordings and names no other dataset. I didn't open any data file, so I don't know whether the recordings also contain that behavior. If they don't, the claims about learning can't be tested from this dataset. Change the verdict to `partial` if you think that should count against it.
