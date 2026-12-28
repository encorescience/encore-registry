# connolly-2024-seizure, Connolly et al. 2024

One claim reproduced on the dataset, four partially, none not reproduced and 17
blocked, all for insufficient metadata. All five tested outcomes rest on
assumptions: the seizures are marked again with a rule of the entry, the
electrodes are inferred from channel numbers and signal size, and the
normalization, tapers and form of Dunnett's test, which the paper leaves open,
are run under every reading the claims file names. The first verification round
agreed with 21 of the 22 outcomes and gave `fig2e-sn-power-offset` as partially
reproduced where the record had reproduced; the author took it. The second round
agreed with all 22, and nothing was proposed after it, so there was no third
round. It pins version 0.240621.2139, the only published one. The paper,
Connolly et al., "Seizure onset and offset pattern determine the entrainment of
the cortex and substantia nigra in the nonhuman primate model of focal temporal
lobe seizures" (PLOS ONE, doi:10.1371/journal.pone.0307906), records LFP in the
hippocampus (HPC) and substantia nigra (SN) of two rhesus macaques during 73
penicillin-induced seizures, and in NHP 2 also over the somatosensory cortex
(SI), and reports that power and HPC/SN coherence change at seizure onset and
offset in ways that depend on the onset pattern (LAF, HAS) and offset pattern
(ARR, RHY, BS). The claims were written from the version of record, its
supplement and the figures; the paper links no code. Only the five claims on all
seizures combined could be tested, on 14 seizures of NHP 1 and 39 of NHP 2.
Every claim on the patterns is blocked, as the labels were given by hand with no
numerical rule, and the seven on SI also lack the identity of the ECoG contacts;
`seizure-counts` rests on the authors' own marks. HPC power rises at onset in
all six animal and band pairs (p = 0.0061 or lower) and under all 32 readings on
ranks, but at 1-7 Hz in NHP 2 the mean falls (0.0209 to 0.0189) while 29 of 39
seizures rise, and starts 2 s earlier or more do not reproduce the claim. At
offset the three increases hold but 1-7 Hz is still raised in NHP 2 (p =
0.0013), and the rises in NHP 1 are partly built into the marks, which are made
on an HPC contact. SN power rises at onset at 8-12 and 13-25 Hz in both animals,
weakly in NHP 1 (p = 0.035 and 0.015), but 1-7 Hz changes too. At offset the SN
rise persists in NHP 2 only with the test on ranks, and that it is no longer
significant in NHP 1 holds with a z-score over the recording and fails with one
over each seizure's extract. HPC/SN coherence at 13-25 Hz rises at onset in NHP
2 (0.483 to 0.615, p = 1.7e-06) and not significantly in NHP 1 (0.516 to 0.572,
p = 0.51); all four means are within tolerance, which is weak evidence, as
independent noise gives 0.406 with the same tapers, and with every stored
contact kept and the 12-contact electrode in NHP 2 the claim is not reproduced.
Post-ictal HPC power in NHP 1 falls to 0.03 to 0.07 of the pre-ictal level,
where S1 Table has 0.86, 3.8 and 18, and this is not fully explained. Round 1
found that the choice of a main reading decided the SN offset claim, that the
coherence outcome reverses when all contacts are kept, that the marks can come
late and that chan5, taken as the chronic lead, may be an ECoG contact; in reply
the variant with all contacts was run over all 16 settings, shifted starts and a
noise floor were added, and the statement that the main reading was fixed before
the tests was removed, as no output can show it. Round 2 found sentences the
outputs did not support, among them that the marks are not late by whole
seconds, and omitted results, which were corrected. The author asked a reader no
questions. The author's work took about 25 minutes, and the notebook ran in
about 1 minute at first; the final run of the entry took 93 s. An early
exploratory script overwrote some of its own results through a naming error and
was run again, with no effect on the entry; no entry run failed.

No file holds the seizure start and end times or the onset and offset pattern
labels on which the paper's analysis rests; each has one ElectricalSeries and no
intervals, events or processed data, and 17 of the 22 claims cannot be tested
for lack of them (major). The location of every electrode is "unknown", all
channels are in one electrode group and the channels are not described, so the
files do not say which are in the HPC, the SN or over the SI, which belong to
the chronic lead, or which ring and segment a contact is (major). The files of
sub-Dory, taken as NHP 2, cover one recording day, 2021-05-19, and a new count
finds 40 seizures (39 to 43 under other marking rules) where the paper reports
59, so about 19 seem not to be deposited; for sub-KP, taken as NHP 1, the same
rule finds the paper's 14 (major). The other findings on the data are minor. The
files of sub-KP hold 9 neural channels where the paper describes two 12-contact
electrodes, so the average over the three segments of a ring cannot be repeated.
Some channels do not record with the other contacts of their electrode and
nothing marks them as unusable: chan42 and chan52 in the 2019-07-22 files of
sub-KP, chan33 and chan51 in 2019-10-21-002 and chan51 in 2019-10-21-003, and 8
or 9 of the 24 channels from chan33 to chan56 in sub-Dory. The dandiset's
metadata does not name the paper, the session descriptions are empty, and
nothing says which subject is NHP 1 and which NHP 2. The paper does not say how
each contact was normalized, which tapers were used, whether Dunnett's test was
run on ranks or on values, how the start and end of a seizure were set, or
whether unusable contacts were left out, and it names Dunnett's test in the
Methods and the captions of S1 and S2 Tables but Tukey's in the legends of
Figures 2 and 3. The questions put to the paper's authors are whether contacts
were normalized over the whole recording or over each seizure, which
time-bandwidth product and number of tapers were used, how Dunnett's test was
applied after Friedman's, whether the seizure times, the pattern labels and the
channel map can be shared, and which contacts were used in each session.

The author's points on the protocol: step 1.6 covers missing method details but
not missing marks or channel labels, and both were rebuilt as assumptions for
the five claims on all seizures, while the claims on the authors' own labels
were blocked; `seizure-counts` has two reasons to block, as both the marks and
some recordings are missing, and `metadata_insufficient` was used with the other
in the notes; it does not say how to choose a main reading when the open
details give 64 combinations, and one was chosen and the rest tallied; neither
it nor the criterion says whether "above" in a rank test means by mean or by
rank, and rank was used with the one case where they differ disclosed; for
claims of absence it says to use the paper's test alone, but that test is itself
open here, and the main reading was applied; and it gives no guidance on rating
a finding that rests on an inference, so the missing seizures were worded as
"seem not to be deposited" and rated major.
