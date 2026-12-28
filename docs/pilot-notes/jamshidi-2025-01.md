# jamshidi-2025, Jamshidi et al. 2025

No claim reproduced on the dataset and none partially, with eight not reproduced
and eight blocked, all eight for missing data. Three outcomes,
`fig1f-truncation-top5`, `oos-five-channel-accuracy` and
`fig2cd-oos-five-channel-auc`, rest on an assumption, that electrodes are taken
by their place in the file, so that PO4 is the electrode named I2 in 86 of 94
recordings; all three come out the same without PO4. Both verification rounds
agreed with all 16 outcomes, and nothing was proposed after the second, so there
was no third round. It pins version 1.0.0. The paper, Jamshidi et al., "Linear
predictive coding electroencephalography algorithms predict mortality in
Parkinson's disease" (doi:10.1016/j.prdoa.2025.100409), applies LEAPD, which
compares the linear predictive coding coefficients of a resting EEG channel with
a hyperplane for each group, to 94 patients with Parkinson's disease, 72 living
and 22 deceased at chart review, and reports near-perfect leave-one-out
classification at single channels in a balanced set of 44, performance that
holds as the recordings are shortened, 83% accuracy (AUC 0.80) out of sample
with five channels, and an index that correlates with the time from EEG to
death. The classification claims could be tested; the three on clinical
differences between the groups and the five on the correlation with time to
death could not. The claims were written from the published article and its three
supplementary files, without the figures. The paper's own code was not found, so
the code of the earlier 2020 LEAPD paper was read for details, and seven are
left open (O1 to O7), among them which patients form the 44 and the training 30,
the steps of the search grid and the two minutes used; results are medians over
random draws of patients. The lowest of 59 channels has a leave-one-out accuracy
of 75.0% against 93.182%, and no channel is at 100% in the median draw, where
the paper has 39. The search takes the best of 21,600 settings on the same 44
patients, and groups drawn without regard to the label reach the same median
channel, 79.5%. With the reported settings FCz gives 47.7 to 52.3% and P5 50.0%
over the four recording lengths, against 100% for both at full length, and the
area for P5 is 0.47 to 0.50. The five-channel classifier gives 52.7% and an area
of 0.57 out of sample with settings searched on each training set, and 49.0% and
0.49 with the reported ones. A few single splits do reach the paper's area of
0.80 (2 of 100 with searched settings), so one particular selection of patients
cannot be excluded. The classifier separates simulated groups at 100%. Round 1
found that the wide search grid, run by a shortcut for the filter, had its lowest
channel one patient short of the bound (81.8% against 83.9%), that no run without
PO4 was shown, that the spread over tied settings was incomplete and that only
one reading of the filter had been run; in reply these runs were added, and
groups drawn without regard to the label also gave 81.8% on the wide grid. The
author also found that the record quoted out-of-sample values from an earlier run
on another type of processor, which were corrected. Round 2 found that the
Summary's sentence that no draw came near the paper's values was false for the
out-of-sample claims, which was corrected, and in reply 8 channels were filtered
exactly in all 5,040 bands of the wide grid, which puts its lowest channel at no
more than 81.8% in the median draw. The first submitted run took 38 and 23
minutes for its two notebooks, and the run after round 1 took 39, 32 and 41
minutes for three. The full run of the second revision did not complete: it hit a
2-hour limit on a single command, and the main notebook failed in it on a naming
clash, since fixed, and passed when run separately. The new notebook,
`wide_grid_exact.ipynb`, had run once in full as a script but not yet as a
notebook when the author finished; no outcome depends on it.

The dataset holds only the living or deceased label, with no age, sex, disease
duration, Hoehn-Yahr stage, UPDRS III, LEDD, MoCA or days from EEG to death, as
its README says, which blocks eight claims (major). It does not mark which 22
living patients form the balanced 44, which 30 patients form the training set, or
which two minutes of recordings of 121 to 343 s were analysed, and every
classification result of the paper rests on these choices (major). In 86 of the
94 recordings, 17 of the 22 deceased among them, electrodes I1, I2 and Iz stand
where the other 8 have PO3, PO4 and FT9, and the signals fit these names (median
correlation with Oz 0.91 for Iz and 0.23 for FT9), while the paper reports PO3
and PO4 in all patients and uses PO4 in its five-channel classifier (major). The
deceased were recorded earlier (area under the curve 0.78 for the date alone) and
for longer (0.65), which could help a classifier separate the groups. The README
says the dataset contains age-matched healthy controls, but there are none. All
63 EEG channels of all 94 recordings have the status good, though four recordings
have channels with a standard deviation above 1 mV, 57 of the 59 channels the
paper keeps in sub-PD1861 (all minor). The analysis code the paper promises on
the lab's site and OpenNeuro was in neither on 2026-12-26. In the paper, the
lowest single-channel accuracy is 93.33% in the Results and 93.182% in Table A1,
and only the second is possible with 44 patients; P6 has 100% in the Results and
95.455% in Table A1; and the class is called death within three years, though the
median time to death of the 22 deceased is 45 months. Questions are put to the
paper's authors: which patients form the 44 and the training 30, which two
minutes were used, the steps of the search and the accuracy maximized in
training, whether the tested patient was left out of both hyperplanes and how
this was done in the truncation analysis, what FASTER and pop_rejchan removed and
whether any other filter or re-referencing was applied, and which electrodes are
the paper's PO3 and PO4 in the 86 recordings.

The author's points on the protocol: listing the id of every file read in the
header is impractical for 94 recordings, and a cell after loading prints them for
the recordings and `participants.tsv` only; it does not say whether random draws
that the criterion prescribes count as an assumption, and they were recorded as
deviations only; a claim whose readings span two notebooks does not fit the
single `notebook` field, so the record names the main one and the notes the
other; conclusions need the numbers first, so text edits force a full re-run, and
the hour-long run was done twice; exact filtering of the wide search grid would
take about three hours, so its extra bands were computed from the signal's
spectrum and 60 of them compared with exact filtering; with each vector's own
mean removed the paper's FC5 setting has no defined index, so that variant uses
four channels; and the optional variant that chooses the five channels again on
each training set was not run.
