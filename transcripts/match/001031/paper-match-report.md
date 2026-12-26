**doi:10.1016/j.xcrp.2025.102660: `partial`**

- **What decided it:** the paper's Data and code availability section names this dataset: "Raw images have been deposited at the DANDI Archive (DANDI: 001030, 001031, 001032, ... and 001274)". The nine other dandisets it lists are in `data_in`. The checks missed the match because the list writes the number without the `DANDI:` prefix.
- **Why not `primary`:** this dataset holds only 10 files, recordings of neurons under 2 s of 100 kHz rectangular bipolar pulses. The paper's findings rest on 2 to 20 kHz sine waves and 2 µs pulses, and those data are in the other dandisets.
- **Main uncertainty:** I found no 100 kHz experiment anywhere in the paper text or supplement. At most, this dataset can test the general finding that firing rises with field strength and then gives way to a block. An attempt here has a real chance of finding no directly testable claim, so a person may want to look before one is run.
- **Species mismatch:** the archive metadata lists mouse, while the paper used rat neurons. This is not recorded in the match file.

**Another match file to check:** `papers/match/001030.yaml` has a checks verdict of `primary` because "the paper names DANDI:001030 and no other dataset". That reason is wrong, since the paper names ten. I left that file unchanged because it is outside this run.

`papers/match/001031.yaml` passes validation. I did not open any data files, and nothing was committed.
