**doi:10.1371/journal.pone.0255894** ("The effect of age on the heart rate variability of healthy subjects"): `partial`

- **Deciding evidence:** the dataset page says its time series "are presented as supporting information for [7]", and [7] is this paper. The recruitment, normality criteria, recorders and age range (1 month to 55 years) also match. The paper's data statement says only that details of the time series "were sent for publication to physionet".
- **Why not `primary`:** the paper analysed 195 time series. Of these, 154 came from its own volunteers, and the dataset holds 147 individuals. The other 41 (ages 20 to 74) come from two other PhysioNet databases, `nsr2db` and `nsrdb`, which I listed in `data_in`. The paper also compares its results with published studies.
- **What can be tested:** the age and gender findings up to 55 years. Only 10 of the 147 individuals are over 18, so adult coverage is thin, and findings at older ages need the other two databases.
- **Uncertain:** neither source explains why the dataset has 147 individuals and the paper 154.

The match file passes validation (exit 0). I did not open or download any data files, and nothing was committed.
