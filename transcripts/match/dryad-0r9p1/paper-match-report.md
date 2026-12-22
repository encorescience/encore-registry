**10.1371/journal.pcbi.1005171**, "Catecholaminergic Regulation of Learning Rate in a Dynamic Environment": `primary`.

- **Deciding evidence:** the paper's Data Availability statement says "The single-trial behavioral and P3 amplitude data can be found at the Dryad repository, doi: 10.5061/dryad.0r9p1". The stored text in `paper/` leaves this statement out, which is why the script's check found no mention of the dataset. I read it in the Europe PMC full text (PMC5085041).
- **Supporting evidence:** the archive describes a "MATLAB file with single-trial behavioral/task data and P3 amplitudes", and its title and abstract match the paper's.
- **Limit for the claims step:** the archive lists only one 0.7 MB `.mat` file and a README, with no raw EEG. Findings that need the EEG waveforms or scalp maps probably can't be tested from it.

`papers/match/dryad-0r9p1.yaml` passes validation. I didn't open or download any data files or the README, and nothing was committed.
