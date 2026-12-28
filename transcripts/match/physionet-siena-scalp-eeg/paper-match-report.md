**doi:10.1162/netn_a_00367** ("Impaired brain-heart axis in focal epilepsy"): `primary`

- **Deciding evidence:** the Methods name this dataset as the paper's data: "In this study, the publicly available Siena Scalp EEG Database (...) was utilized."
- **Supporting match:** the paper and the archive agree on 14 subjects (9 male, 5 female), 47 seizures, about 128 hours, and EEG with ECG at 512 Hz.
- **No other data:** the paper re-analyses the dataset. The two extra analyses in its Supporting Information also use the Siena data, and other datasets come up only as future work.

The script had recorded `names_this: false`, probably because the paper cites the database by name and not by its PhysioNet identifier. I left its `checks` as they were.

The dataset page gives a different paper as the original publication: Detti et al. 2020, Processes 8(7):846, doi:10.3390/pr8070846. It is not among the papers I was given, so I did not judge it, but it may be worth adding in triage.

The verdict is in `papers/match/physionet-siena-scalp-eeg.yaml`, and the file passes validation. I did not open any data files.
