I wrote both files and changed nothing else. The dataset's entry is in `targets/openneuro.json`, not `targets/dandisets.json`. Its `catalystneuro` field is empty, so the notes do not carry the conversion sentence.

`docs/pilot-notes/mishra-2022-01.md`:

# mishra-2022, Mishra et al. 2022

One claim reproduced on the dataset, none partially, none not reproduced and
14 blocked, all for missing data. The one reproduced, `trials-with-clicks`,
rests on an assumption, that the "three ECG recordings" the paper deleted are
those of three participants. The first verification round agreed with 14 of the
15 outcomes and gave `trials-with-clicks` as reproduced where the record had
partially reproduced; the author took it. The second round agreed with all 15
and nothing was proposed after it, so there was no third round. It pins version
1.0.6, not the 1.0.3 the paper cites; the events and ratings files are identical
in the two. The paper, Mishra, Srinivasan and Tiwary, "Cardiac-Brain Dynamics
Depend on Context Familiarity and Their Interaction Predicts Experience of
Emotional Arousal" (Brain Sciences 12(6), 702), records 128-channel EEG and ECG
in 40 analysed participants who clicked a mouse when they felt an emotion during
film clips, and reports that ECG power at 25-40 Hz is related to EEG power, more
strongly for familiar clips, and that ECG power, right prefrontal gamma power
and familiarity together predict high arousal. The claims were written from the
version of record without the figure images, and the paper links no analysis
code. Only the trial count could be tested; every claim on EEG and ECG power,
the two claims of absence among them, needs signals or ratings that are not in
the dataset. The events files hold 264 emotional trials with a click from 40
participants, against the paper's 235 and an accepted 258.5; leaving out any
three participants gives 237 to 255 trials (median 244) of 37 participants,
inside both tolerances, as long as artefact rejection removes no more than 25
further trials. If three single trials were deleted instead, 261 are left, which
fails. For the other claims 150 of the 235 observations and 16 of the 40
participants cannot be formed, and the power for the paper's effects would be
0.21 to 0.46. The paper's models were run on the 84 observations left for
information only, with stand-ins for the cleaning steps the paper does not
specify: no effect the paper reports is significant under any of the 16
readings, and the ECG main effect reaches p < 0.05 in 21 of 253 further sets of
three participants left out, always with the opposite sign to the paper's. Some
blocked claims would meet their criterion if it were taken alone, such as
stronger coupling with familiarity, which the record calls weak evidence. Round
1 found that the author's rule of blocking below 50% power was not in the claims
file, that the automatic channel rejection was not EEGLAB's calculation, and
that the ICA cleaning, the residuals and the influence of single participants
were not checked; in reply the rule was dropped, the rejections rose from 23 to
167, which changed every number on EEG power, and the checks were added. They
show that the cleaning is unstable on these short signals: started elsewhere, it
moves the powers of six participants by 9% to 96% at the median. In the same
revision the author found that the conclusions did not match the executed copy,
as the ICA solution depends on the processor's linear algebra, and fixed the
OpenBLAS kernel. Round 2 found statements on "any reading" that held only for
the 16 readings, which were corrected. The author asked a reader no questions.
The notebook ran in about 17 minutes at first, 44 minutes after round 1 and
about 33 minutes at the end. Nothing failed in the final run of the first
version.

31 of the 40 signal files (.fdt) hold fewer samples than their headers describe,
seven of them under 3% of the recording, and overall half of the bytes are
there; the files stop part of the way through, so 114 of the 264 emotional
trials with a click have a whole click segment. The checksums are the same in
every snapshot that has the files, so the full recordings have to be uploaded
again (major). Six participants (sub-mit074, 079, 080, 104, 106 and 107) have no
ratings file in any snapshot, which leaves their 36 emotional trials with a
click without arousal and familiarity ratings (major). The stimuli directory,
the feedback sheet and the code directory the README describes, and the manual
rejection sheet the paper says is in the dataset, are in no snapshot, so the
paper's preprocessing cannot be repeated as it was done (major). Snapshots 1.0.0
to 1.0.3, among them the one the paper cites, have no EEG recording for
sub-mit081 and sub-mit108, which 1.0.4 added, that of sub-mit081 incomplete
(major). The other findings on the data are minor. The onset column of the
events files is in samples at 250 Hz, not in seconds as BIDS requires, and no
sidecar says so. The ECG and EMG of sub-mit123 are lost from about 1012 s of a
recording of 1325 s, which nothing in the dataset notes. The clips are named by
number with no key to the films or target emotions of the paper's Table A1.
`participants.tsv` has 55 rows for 40 participants with data, 14 of them people
with no folder and sub-mit081 twice, and five events files have seven or eight
emotional videos in place of nine. The dataset's 264 trials do not match the
paper's 235, and the paper does not say which were left out. In the paper, F(1,
162.41) = 3.58 and F(1, 231.07) = 3.82 correspond to p of about 0.060 and 0.052,
not the printed 0.043 and 0.045, none of the odds printed in Results 3.3 equals
the exponential of its coefficient, REML is named for logistic models, for which
lme4 does not offer it, and Methods 2.2 give a set of 15 clips where Table A1
lists 16. The questions put to the paper's authors are which 235 trials were
analysed, which three ECG recordings were deleted and how 40 subjects remain if
they were participants; how electrodes, samples, eye-blink components and
channels were rejected and whether removed channels were interpolated; and how
power and familiarity were scaled, how the electrodes of a region were combined
and which fixed effects were in the models behind three of the results.

The author's points on the protocol: it says to pin the version the paper cites
(1.0.3) but the task named 1.0.6, which was used after showing that all shared
participant files are identical; it does not say when a surviving subset is too
small to test, and a rule of 50% power was used, later dropped; one reading of
`trials-with-clicks` cannot be counted without the signals, and bounds were
given; that criterion does not define a partial result, and the protocol's
general meaning was used at first; it does not say whether a blocked claim may
show results, and they were shown with each cell linked; the schema forbids
`assumed: true` on a blocked outcome, so the assumptions went in the deviations
and findings; and the paper used lme4 in R, where the models were written in
Python and checked on synthetic data outside the notebook.

`summaries/mishra-2022-01.md`:

None of the paper's main findings could be tested in this data, because most of the EEG and ECG signal files are cut short and six participants have no ratings. That covers the link between cardiac and brain activity growing stronger with familiarity, the negative relation between ECG power and right parietooccipital alpha power, and the prediction of high emotional arousal from ECG power, right prefrontal gamma power and familiarity together. Only 84 of the paper's 235 observations could be analysed, too few to decide either way. The number of trials with an emotional click does match the paper, if the three ECG recordings it deleted were those of three participants.
