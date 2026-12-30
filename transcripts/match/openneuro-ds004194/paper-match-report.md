**Verdict for `10.1371/journal.pcbi.1012161`: `primary`**

- **Deciding evidence:** the Data Availability statement on the PLOS page says "Raw and processed iEEG data are publicly available as part of the 'Visual ECoG dataset' on OpenNeuro", and links ds004194. It names no other dataset.
- **Why the script left it open:** the text in `paper/` lacks that statement, so the check recorded `names_this: false`. I kept the script's `checks` as written.
- **Supporting evidence:** the paper's four New York participants are p11 to p14. The dataset's README says sub-p11 to sub-p14 saw the six-category colour images. The archive also asks users of that task's data to cite Brands et al. (2024), the bioRxiv preprint of this paper.

**Other papers behind the dataset:** the README also names Groen et al. 2022 (`10.1523/JNEUROSCI.1812-21.2022`) and Yuasa et al. 2023 (`10.7554/eLife.90387.1`) as papers behind its other tasks. Neither was on the list to judge, so I gave them no verdict. You may want to add them in `papers/triage.yaml`.

`papers/match/openneuro-ds004194.yaml` passes validation. I read only the paper, the archive metadata and the README, and opened no data files. Nothing was committed.
