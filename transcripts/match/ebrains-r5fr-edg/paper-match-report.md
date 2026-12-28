I marked both papers `partial`, but with low confidence. Neither is the paper behind this dataset. That paper is Vollan et al. 2025, "Left-right-alternating theta sweeps in entorhinal-hippocampal maps of space" (doi:10.1038/s41586-024-08527-1). Its data availability statement reads "The datasets generated during the current study will be available after publication at EBRAINS, 10.25493/R5FR-EDG." The archive does not list it. Both linked papers are earlier studies from the same lab, and Vollan et al. cite both. The match file passes validation.

- **doi:10.1038/s41586-021-04268-7** (Gardner et al. 2022, toroidal topology): `partial`, uncertain.
  - **Deciding evidence:** its data statement names its own figshare deposit (figshare 16764508) as its data.
  - **Why partial:** its rats Q, R and S were recorded with Neuropixels probes in the medial entorhinal cortex, in the open field, on the wagon-wheel track and in sleep. This dataset holds those same three tasks from that region.
  - **Uncertain:** no source links rats Q, R and S to this dataset's rat IDs.

- **doi:10.1016/j.neuron.2022.03.011** (Waaga et al. 2022, grid-module coordination): `partial`, uncertain.
  - **Deciding evidence:** its data statement names Zenodo 6200517 as its data. That deposit holds five dark-then-light sessions from rats 25843, 26018, 26820 and 26718.
  - **Why partial:** this dataset holds sessions from rats 25843, 26018 and 26820. One of them, `navigation/of_novel/25843_5.mat`, is a circular arena in darkness followed by a lights-on session. That matches Waaga's protocol.
  - **Uncertain:** at most a subset of the five sessions overlaps, and the match is not confirmed.

I chose `partial` over `other_data` because the instructions say to do so when evidence is mixed. If either paper is attempted from this dataset, the attempt would first need to confirm that its sessions are in the dataset. Otherwise the data are in each paper's own deposit (figshare 16764508 for Gardner, Zenodo 6200517 for Waaga), and an attempt on this dataset would be wasted.
