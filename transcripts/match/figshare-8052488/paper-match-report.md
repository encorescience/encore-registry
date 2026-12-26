**10.1098/rsbl.2019.0137** ("Large brains, short life"): `primary`

- **Deciding evidence:** the paper's Data accessibility section says "All data can be found in the electronic supplementary material to this manuscript." This dataset is that supplementary file. Figshare describes it as "All survival data for Kotrschal, Corral & Kolm", with the same title and the same three authors.
- **File:** the verdict is in `papers/match/figshare-8052488.yaml`, which validates (exit 0). It is not committed.

**Problem to fix before the claims step:** the stored paper text contains the dataset.
- **What is exposed:** `paper/10.1098-rsbl.2019.0137.txt` ends with the full supplementary spreadsheet, one row per fish. `paper/10.1098-rsbl.2019.0137.supp-rsbl20190137supp1.xlsx` has the same byte size as the Figshare file (43,757), so it is probably the same file.
- **What I saw:** I printed the whole text file, so the data rows are in this session's output. I did not download or open the Figshare file or the xlsx. The match file and this report contain none of the values.
- **What to do:** a claims reader given `paper/` as it stands would see the data. Remove the "Supplement: rsbl20190137supp1.xlsx" section and the xlsx from the paper store before step 3. Also check that this run's published transcript leaves out the paper text, since I printed it through a shell command.
