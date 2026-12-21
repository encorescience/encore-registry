I judged the one paper the archive links to OSF:nk5z7 as **primary**. The match file passes `python tools/paper_match.py validate`.

- **doi:10.1038/s41467-026-76247-3** ("Human learning of probability distributions is biased toward moderate structural complexity"): `primary`, `by: agent`.
  - **Deciding evidence:** the paper's Data availability section says "All human behavioral data are available on the OSF platform ( https://doi.org/10.17605/OSF.IO/NK5Z7 )."
  - **Supporting evidence:** the dataset's file list has a single data archive, `data/data_for_release_exp1-8.zip`, which covers all eight of the paper's experiments. The OSF contributors (Teng, Wenliang, Zhang) match the topic.
  - **The other OSF project the paper names (OSF:4shqd)** is only the pre-registration of Experiment 8, not a second data source, so the verdict is not `partial`.

I kept the `checks` block as the script wrote it and did not commit.
