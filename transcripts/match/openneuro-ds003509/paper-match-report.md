The one paper linked to ds003509 is `partial`: the dataset is its Simon task data, but not its resting EEG. The match file passes validation.

**doi:10.1016/j.neuropsychologia.2018.05.020, "Mid-frontal theta activity is diminished during cognitive control in Parkinson's disease"**

- **Deciding evidence:** the dataset's README says "EEG published here: 10.1016/j.neuropsychologia.2018.05.020." The task, authors and sample also match: 28 Parkinson's patients seen ON and OFF medication, and 28 controls.
- **What can be tested:** the paper's main findings, on behaviour, response conflict, errors and mid-frontal theta.
- **What is missing:** the archive lists only the Simon task, with no resting EEG recordings. The resting alpha and theta results cannot be tested. Neither can the full classifier behind the abstract's 69% and 72% figures, because it uses resting alpha as a feature.
- **Where the rest is:** the paper says all its data and code are on PRED+CT (www.predictsite.com), so I listed that in `data_in`. I did not check that the resting recordings are there.

**For the claims step:** the archive's file names include analysis scripts and result spreadsheets for the paper's figures, such as `All_POWER_ROI_INFO.xlsx`. I saw only their names and opened no data files. The claims reader should not open them either.
