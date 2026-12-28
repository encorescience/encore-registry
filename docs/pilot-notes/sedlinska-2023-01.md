# sedlinska-2023, Sedlinska et al. 2023

Thirteen claims reproduced on the dataset, two partially, one not reproduced
and one, `blinding`, blocked for missing data. Six outcomes rest on an
assumption: `eeg-theta-null` on an EEG pipeline the Methods do not give, and
the five model claims on a fit of the RL model whose hierarchy, transforms and
priors the paper does not give. The first verification round agreed with 16
of the 17 outcomes and gave `sample-exclusions` as partially reproduced where
the record had reproduced, as the rule that excluded the three participants
cannot be checked without their files; the author took it. The second round
agreed with all 17, and nothing was proposed after it, so there was no third
round. It pins the project's state of 2022-12-16, with every file at version
1. The paper, Sedlinska, Bolte, Melsaeter, Mittner and Csifcsak,
"Transcranial direct-current stimulation enhances Pavlovian tendencies during
intermittent loss of control" (Front. Psychiatry,
doi:10.3389/fpsyt.2023.1164208), gives healthy young adults three blocks of an
orthogonalized Go-NoGo card task, with random feedback in block 2 during
active or sham anodal HD-tDCS at Fz, and reports that perceived success and
control fell in block 2, that the Pavlovian performance index (PPI) was higher
under active stimulation in block 2, effects of stimulation on accuracy by
congruence and valence, no effect on mid-frontal theta, and, in a hierarchical
RL model fitted in Stan, changes of the Pavlovian parameter pi, go-bias,
learning rate and temperature with loss of control and stimulation. The claims
were written from the version of record and its supplement as flattened text,
in which the model's equations were lost; the paper links no code, and the
author read the equations from the authors' manuscript deposited in the
project (section 2.6). The ratings, PPI and accuracy ANOVAs reproduce from the
raw task files, and the PPI sums of squares and df show that the paper used
Greenhouse-Geisser. The accuracy d values fall inside the paper's CIs with one
value per participant, as the criteria say, but the paper's printed d values
come out exactly only when each card or block enters as a separate value, and
the Go-to-Win d of 0.824 is outside its tolerance though the criterion holds.
Theta recomputed from the raw EEG of 55 participants (678 of 17,600 epochs
rejected) shows no effect under any baseline reading, but not the paper's
three-way tendency, and correlates 0.40 to 0.55 with the deposited theta, on
which the paper's numbers come out. `model-pi` is not reproduced: under every
reading, seed and hierarchy at most 1 of 4 HDIs holds, pi rises in block 2
(MC 1.669 [0.697, 2.746]) where the paper has a fall, and the fitted pi
correlates at 0.164 with the deposited pi, so neither fit is shown to be the
authors' model. Go-bias gets 2 of 4 parts, learning rate 3 of 3 only with the
go-cost in the reward, and temperature 4 of 4, all three only without
participant-by-block deviations; with them go-bias gets 1 of 4 and learning
rate 2 of 3, and temperature would be partially reproduced. The mixed model of
pi on theta holds under all eight readings (Stimulation x Block p 0.0013 to
0.0046, no theta term with p < 0.05), with estimates outside tolerance (0.0118
against 0.053); on the deposited pi and conflict theta every number of
Supplementary Table 5 comes out. Round 1 found that no reading with
participant-by-block deviations had been run, that the model readings were not
crossed, that the mixed model used the deposited conflict theta and Wald tests
in place of the criterion's readings and Satterthwaite df, that the accuracy d
values need repeated measures stacked, and that the EEG marker timing was not
settled; in reply `model_blockdev.ipynb` was added, the readings were crossed,
the mixed model was run as the criterion says, a new cell showed that the
response marker follows the cue marker by the task file's RT plus 992.8 ms,
and two questions went to a reader in `questions/sedlinska-2023.yaml`, on the
accuracy d values and on the claims file's note on a Supplementary Table 2
row. Round 2 found sentences the outputs did not support, which were
corrected, and in checking one of them the author found the EDF scale finding.
At first `behaviour_eeg.ipynb` ran in 258 s and `model.ipynb` in 2812 s, with
peak memory 1.5 GB; a development batch of eight model fits hung and was
killed at the 60-minute timeout, which cost an hour. In both revisions
`model.ipynb` ran without error but over its 60-minute limit (61 and 66
minutes), so the entry has no clean-run stamp.

The EEG README says the .easy and EDF files "contain identical data", but the
EDF exports, in µV by their header, hold half the amplitude of the .easy files
read as nV: after the same 1 to 30 Hz band-pass the SD ratio is 0.500 on every
channel in 9 of the 10 recordings compared and 0.52 to 0.71 in the tenth, and
which scale is right cannot be read from the files (major). Every EDF is also
942 s long while the .easy recordings differ in length, and the EDF header
records a 0.1 Hz high-pass that the .easy channels, with offsets of -8,215 to
-20,011 µV, do not have. Participant 1 has only EDF exports; recomputed at the
.easy scale, no p of the theta rmANOVA is below 0.05. The end-of-session
guesses of real or sham stimulation are not in the project, which blocks the
blinding test, and the three excluded participants have no files. The EEG
README says participants 27 and 60 were removed for artifacts, but participant
27's EEG files are deposited; that participant keeps 93 of 160 epochs in block
1, below the 5th percentile (129) of the analysed recordings. Three block 3
recordings (participants 25, 37 and 46) hold 152 to 155 of the 160 cue markers
with no note of why. The task files keep the wrong names for the columns
RT_in_frames, reward and won_if_correct, which the README corrects, and their
time column, described only as time since the start of the task script, is not
the cue onset: its intervals differ from those between EEG cue markers by up to
239 ms (median over recordings) and 480 ms (largest). All these are rated
minor but the first. In the paper, the MC values for pi (block 3 -0.389,
HD-tDCS in block 3 +0.273) imply that pi fell in the active group from block 1
to block 3, while the text, Supplementary Table 5 and the deposited pi show it
rising; the Methods give 30 linearly spaced wavelet steps where the named
frequencies (5.17, 5.81 and 6.53 Hz) are logarithmic steps; and the mixed model
of Supplementary Table 5 uses conflict theta, incongruent minus congruent
trials, which the paper does not say. Three questions are put to the paper's
authors: whether the accuracy d values were computed with repeated measures as
separate values, whether the Stan code can be published, with the model's
hierarchy and whether the reward includes the go-cost, and which software and
settings produced the deposited theta.

The author's points on the protocol: it does not say how to check seed
sensitivity when each model fit takes about 6.6 minutes, and the five seeds
were run for the main reading only; it does not say whether deposited
per-participant outputs may settle a method detail the paper leaves open, and
they were used to choose the hierarchy, the transform and the coding, with
those outcomes marked assumed; it does not say what to do when a criterion
passes while an expected value is outside its tolerance, and the criterion was
followed; it does not say whether raw data or deposited intermediate values
should decide a claim, and theta recomputed from the raw EEG decided, with the
deposited values as a variant; and it has no rule for adding conclusions after
a run of about 50 minutes, so the markdown was patched into the executed
copies.
