**10.1038/s41598-022-10687-x: `primary`**

- **Deciding evidence:** the paper's Data availability section says "The raw and pre-processed data are available via OpenNeuro ( https://openneuro.org/datasets/ds004043 )".
- **Agreement with the archive:** the paper describes one EEG experiment with twenty participants. The dataset lists 20 subjects, EEG and a "Temporal expectation" task, and its title is the same as the paper's.
- **Why the cheap checks left it open:** the paper also names an OSF record (5B8K6). The paper says that record holds the analysis code, so none of its data are elsewhere.

I used the stored paper text and the dataset's entry in `targets/openneuro.json`, and opened no data files. `papers/match/openneuro-ds004043.yaml` passes validation, and nothing was committed.
