**doi:10.1371/journal.pone.0234695: `partial`**

- **Deciding evidence:** the paper gives its data as Zenodo:3881470, not this record. That record lists the same three zips (`Lang.zip`, `TimeRev.zip`, `LangxTimeRev.zip`), with sizes and MD5 checksums identical to those in 4575702. The two records hold the same data, so the different DOI does not make this `other_data`.
- **What it holds:** the archive describes "SPM analyses for the contrasts of interest described in the paper". Judging by the file names, these are the paper's language, rendering mode and interaction contrasts.
- **Why not `primary`:** the paper also reports preliminary and follow-up behavioural experiments and an all-stimuli contrast. Neither record lists files for these, and neither describes raw fMRI images.
- **Uncertain:** I did not open the zips, so I can't say whether they hold per-participant images or only group-level results. If they hold only group-level results, an attempt could check the reported maps but could not redo the group analysis from its inputs.

`data_in` lists Zenodo:3881470. If that record is also a target, it would be a duplicate of this one.

`targets/` has no separate folder for this dataset, so I used the live Zenodo record for its metadata. The match file passes validation. I committed nothing.
