I judged the one paper SPARC:537 names to be **primary**. The verdict is in `papers/match/sparc-537.yaml`, which passes validation.

**doi:10.1371/journal.pone.0295297** (vagus nerve stimulation and gastric myoelectric activity in ferrets)
- **Deciding evidence:** the archive's file list has extracted feature tables for seven ferrets and 14 sessions. The paper reports "seven adult male ferrets" and "a total of 14 data acquisition sessions".
- **Supporting evidence:** the dataset has the paper's title. The archive description says it holds the features computed from 1-minute windows, and the paper's classification findings rest on those.

**Things to know before an attempt**
- **Different deposit named:** the paper's data statement names Zenodo 10.5281/zenodo.8421901, not this dataset, which was published in January 2026. The Zenodo record has the same title and is described as "Raw data". I read only its record page and did not open its files.
- **Few signal files:** SPARC:537 lists signal files for only three of the 14 sessions. Claims about preprocessing from the signals can be checked only on those three. The classification claims can use the feature tables for all 14.
- **Session labels:** both sessions for ferret 59-21 are named 10 Hz, while the paper says each animal received both 10 and 30 Hz. I saw this in the file names only and left it out of the match file.
