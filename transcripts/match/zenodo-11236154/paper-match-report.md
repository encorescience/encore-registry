**doi:10.1038/s41467-024-49226-9: `partial`** (`by: agent`). The match file passes validation. I read no data files, and nothing is committed.

**Deciding evidence:** the paper's Data availability section names this record ("Additional data is deposited to the Zenodo repository at: https://zenodo.org/records/11236154"). The archive describes it as only "some of the raw and preprocessed data presented in the manuscript".

- **What the dataset holds, by its description:**
  - electrode impedances (Fig. 2b, 4c, Supplementary Fig. 7)
  - histology images and intensity samples (Fig. 4g)
  - the Figure 5 ensemble data
  - mouse impedances, single-unit SNRs and lifetimes (Supplementary Fig. 9)
- **What is elsewhere:** the archive says the rest of the data supporting the figures is in the article's Source File and Supplementary Data files. The paper's code record, Zenodo:11246326, also holds "some preprocessed data", so I listed it in `data_in`. My one request to that record's metadata did not return usable JSON, so this rests on the paper's Code availability statement.
- **Uncertain:** the metadata does not show how much of the ensemble analysis `Figure_5_data.mat` covers. The file's `reason` says so.
