I judged the one paper the archive names for PHYSIONET:sleep-edfx as `partial`. The match file passes validation.

**doi:10.1093/pnasnexus/pgag108**, "Aging disrupts the temporal organization of slow oscillations beyond density reduction": `partial`

- **Deciding evidence:** the Methods section says the data for the paper's dataset 3 "were obtained from the publicly available 'Sleep-EDF Database Expanded' PSG dataset hosted on PhysioNet", using the Sleep Cassette Study. The archive's description of that study (healthy adults aged 25 to 101) matches.
- **What can be tested:** dataset 3 covers 40 of the paper's 108 subjects (19 young, 21 elderly). The paper also ran its analyses within each dataset, so the dataset 3 results can be tested here.
- **What cannot be tested:** the main pooled results also need datasets 1 and 2, which are listed in `data_in`:
  - Dataset 1, elderly adults: OSF:b6afs.
  - Dataset 1, young adults: experiment 3 of Forcato et al. 2020, doi:10.1038/s42003-020-01457-4.
  - Dataset 2: OpenNeuro:ds005555, the Bitbrain Open Access Sleep Dataset.
- **Uncertain for the attempt:** the paper selected its dataset 3 subjects by age and, for the elderly group, by whether they reached slow-wave sleep. The main text I read does not list subject identifiers. I did not open the supplementary PDF, so check there for a list.

The script's `names_this: false` is a miss: the paper gives the dataset's title in the text, and its reference list gives the DOI (10.13026/C2X676). I left the `checks` block as the script wrote it. I opened no data files.
