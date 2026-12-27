# peterson-2020, Peterson et al. 2020

Six claims reproduced on the dataset, one partially, four not reproduced and
three blocked, all three for missing data; `comparable-to-clinical-grade`, which
also needs the Ant Neuro recordings of the paper's reference 26 (`with_inputs`),
is counted apart and is blocked for missing data, and `emg-one-subject-excluded`,
on EMG files in the GitHub repository the paper links (`data: elsewhere`), is
blocked as `metadata_insufficient`. Ten outcomes rest on an assumption, five on
the reading adopted for the accuracy claims: each 2-s window is cut and then
filtered forward and backward, features are variances, folds are stratified by
class, and the GSDA settings come from the example in the first author's code.
Both verification rounds agreed with all 16 outcomes, no outcome changed, and
there was no third round. It pins version 2.0.2. The paper, Peterson, Galván,
Hernández and Spies, "A feasibility study of a complete low-cost consumer-grade
brain-computer interface system" (Heliyon 6(3):e03425), records 15-channel EEG
with OpenBCI boards while subjects imagine grasping with the dominant hand or
rest, and reports average accuracies over 10 subjects of 73.15% with CSP, 77.21%
with a filter bank in one time window (PFBCSP) and 83.80% with a filter bank in
several windows (PTFBCSP), comparable to a clinical-grade system. The claims were
written from the version of record without its figures; the paper has no
supplement, and the repository it links has no code for the classification, the
maps or the KVIQ correlation. The trial counts and accuracy thresholds, the
removal of 50 Hz noise by the 1 to 40 Hz filter, the size of that noise, the
PFBCSP accuracy (75.63%, within tolerance in 19 of 32 readings) and the lack of a
difference between clean and noisy signals reproduce. The separation of the
conditions by CSP variance reproduces narrowly, in 6 of 10 subjects under five of
eight combinations of readings and in 5 of 10 under the adopted one. The CSP
accuracy is 75.59%, higher than the paper's, and the nearest of 16 readings
misses the upper bound of 75.27% by 0.05 points. PTFBCSP gives 74.07%, and 72.84
to 80.34% over 32 readings, below the lower bound of 80.72% under every reading
and seed. It is 1.53 points below CSP under the adopted reading and above it in
13 of 32 readings, 2 of 16 with variance and 11 of 16 with log variance, so the
failure of `fig9-time-frequency-improves` rests on taking the variance, as the
paper's text says. Subject 9 reaches 57.50 to 60.94% with CSP, above the 56.25%
threshold in all 16 readings under the claim's seed; one reading under one other
seed is below it. The Figure 10 maps are partial: the PFBCSP pattern
peaks at C3 or a neighbour in up to 70 of 100 training sets, but in 25 under the
adopted reading, and the CSP pattern in at most 30. The KVIQ-10 correlation, the
cost and the communication failures could not be tested, as the scores, the
prices and any log or count are missing. In the EMG claim, S13, the subject the
repository names as excluded, has 36 to 56% of trials contaminated under cue
times borrowed from other runs, as its own are not public. Round 1 found that
three spatial filters in all, another reading of "The number of spatial filters
in CSP was set to 3", and the signals as recorded had not been run, and that the
Figure 8 and Figure 10 outcomes hold only under readings other than the adopted
one; in reply both variants were run and the limits stated. With three filters
in all the CSP accuracy is within tolerance in 8, 8 and 15 of 16 readings,
depending on which three, and Subject 9 is below the threshold in 8 to 12 of 16;
on the signals as recorded these are 2 and 6 of 16, and PTFBCSP stays below its
bound. The claims file fixes 3 pairs, so the outcomes stay, and the reading went
to a reader in `questions/peterson-2020.yaml`. Round 2 found sentences the
outputs did not support, among them a flat statement that the gain from several
time windows is not found, which were corrected. References 26 and 28, which may
settle the GSDA settings and the number of filters, could not be read. The
author's session ran from 09:33 to 11:06 UTC, and the notebook ran in 13 minutes
at first and 1,483 s at the end. The first full run took 27 minutes because of
linear-algebra thread oversubscription and the second failed on a string error
in one cell, both fixed.

The KVIQ-10 scores, the EMG recordings and the recordings of the two subjects the
paper excluded are not in the dataset, and the README says that the EMG was
acquired but not where it is (major). All five runs of sub-09 and sub-10, and run
0 of sub-03, hold a narrow line at 31.25 Hz, a quarter of the sampling rate, of
17 to 37 uV RMS, larger than the whole 1 to 30 Hz signal in most of them; it is
inside the band the paper keeps and neither the files nor the paper mention it,
but removing it changes the average accuracies by at most 0.50 points (minor).
The run with 30 trials is run 3 of sub-02, where the paper says RUN4 of Subject 1
(minor). There are no events.tsv files, and the cues are EDF annotations named
OVTK_GDF_Right (imagery) and OVTK_GDF_Tongue (rest), which only
task-MIvsRest_events.json and the demo notebook explain; the EDF files give no
unit, and the EEG sidecars give SoftwareFilters as n/a though the README states a
0.5 to 45 Hz filter at acquisition (minor). The start dates in all 50 EDF headers
are 3 November 2021, after the paper was published (minor). Outside the dataset,
the epochs the authors released in Database-MIOpenBCI are described as filtered 1
to 40 Hz but are the signal as recorded, within 0.35 uV except in 21 of 1590
trials that are cut one sample apart. The EMG file of RUN0 of S09 in the linked
repository starts about 14 s after the EEG, with nothing there giving the offset.
The paper counts 12 subjects and loses two, where the repository has identifiers
up to S13 and dismisses three; both keep the same 10. The questions put to the
paper's authors are how the Figure 9 accuracies were computed (whether the CSP
filters were learned within the training folds, the features, the order and
direction of filtering, the GSDA penalties and prior information, and the folds),
how the 50 Hz ratio, the Figure 8 example, the most significant feature of Figure
10 and the comparison of clean and noisy signals were defined, and whether 3
spatial filters means 3 pairs and the accuracies used filtered signals.

The author's points on the protocol: some criteria accept a match under any one
reading while step 1.6 adopts a single one, and the criterion was followed with
the disagreement noted; it does not say how seed sensitivity applies over many
readings, and the whole criterion was applied under each seed; it does not cover
a blocked `elsewhere` claim with a partial analysis, and the EMG results were
kept in the notebook; no blocking reason fits claims that recordings cannot test,
such as cost and communication, and `data_missing` was used; its rules on outside
data cover claims only, and the released epochs, used only as a check, were
listed under `inputs`; no seed is defined for data checks, and the same formula
was used with the name `sanity`; the use of `assumed` on a not-reproduced outcome
is unclear when every reading fails, and it was set where the recorded value
comes from the adopted reading; and changing only markdown forces a full re-run,
which cost 13 minutes.
