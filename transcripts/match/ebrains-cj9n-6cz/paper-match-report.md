**10.1101/2021.10.04.463064** (Bellet et al., Cell Reports 2024): **`partial`**, `by: agent`

- **Deciding evidence:** The paper names Figshare 24311767 as its "PFC data from local-global experiment". That record's four data files have the same names and byte sizes as the four in this dataset. The two animals (A11 and H07) and the first author, second author and corresponding author also match. I compared file listings only and opened no data file.
- **Why not `primary`:** Figure 6, which tests deviance detection against stimulus-specific adaptation, rests on a separate two-session control experiment in monkey A. The paper deposits it as Figshare 24311929, and nothing in this dataset's file list or description covers it.
- **For the attempt:** The main local-global findings can be tested on this dataset, but the Figure 6 findings cannot. Both Figshare records are listed in `data_in`.

**Uncertainties**
- The EBRAINS description says the dataset includes parietal recordings as well as prefrontal ones. The Figshare description of the same-sized files mentions only prefrontal spike times. This does not affect the verdict.
- The EBRAINS page itself timed out, so the archive metadata comes from `targets/ebrains.json` and the DOI record.

`papers/match/ebrains-cj9n-6cz.yaml` passes validation (exit 0). I have not committed anything.
