# nwakamma-2024, Nwakamma et al. 2024

Seventeen claims reproduced on the dataset, three partially and five not
reproduced; none is blocked. Nine outcomes rest on an assumption, most often
that both eyes closed rest periods are used, joined, that Welch's method runs
over the joined segments, or that power is taken at whole frequencies. Both
verification rounds agreed with all 25 outcomes and nothing was proposed after
the second, so there was no third round. It pins version 1.1.0. The paper,
Nwakamma, Stillman, Gabard-Durnam, Cavanagh, Hillman and Morris, "Slowing of
Parameterized Resting-State Electroencephalography After Mild Traumatic Brain
Injury" (Neurotrauma Reports 5(1):448-461), fits resting EEG spectra with FOOOF
in 56 people with mild traumatic brain injury (mTBI) and 32 controls, and
reports a slower frontoparietal (FP) alpha peak after mTBI, no aperiodic
difference, lower executive composite and fluency scores, and an alpha
frequency that goes with the change of the composite score over 4 months. The
claims were written from the version of record and the supplement, with Figures
1 to 4 read from their legends only; the paper links no analysis code. Every
claim could be tested, but the EEG claims on 44 mTBI and 26 control
participants, as the other recordings are not in the snapshot. The main finding
reproduces, with FP alpha at 9.837 against 10.476 Hz and p = 0.023 (9.760,
10.476 and 0.02 in the paper), and in eight of nine other readings; with the
second rest period alone p = 0.223. It also depends on the wavelet step, where
MATLAB's closed function was replaced by a published method: with a higher
threshold p = 0.097, through the noisy recording sub-024, and 0.045 without it.
The composite (p = 0.040) and fluency (p = 0.037) scores are lower in mTBI, and
relative theta power is higher (p = 0.023 in both regions). The alpha by time
interaction is partial, 0.023 per session with p = 0.436 against 0.049 and
0.039; one participant, sub-009, is influential, and without them it is 0.087
with p = 0.050. The simple slopes are partial because the one at -1 SD is also
significant (p = 0.034), which rests on sub-009 too, and the FP beta1 decrease
has the right direction with p = 0.480. Of the five failures, `peak-counts` has
one of four means within tolerance, and the whole-brain periodic claim fails on
beta bandwidth alone (p = 0.022, one of six uncorrected tests), which the record
calls weak evidence. The frontal and parietal comparison comes out reversed
(frontal p = 0.161, parietal p = 0.044), but one control, sub-041, decides it,
and without them it would be reproduced. The canonical alpha peak is slower
without reaching significance (p = 0.081 and 0.143), so the claim that its
whole-brain difference disappears after parameterization fails as well; without
sub-024 the first would be partially reproduced and the second reproduced.
Round 1 found that the Welch reading was adopted without a reason, that the
frontal and parietal result was unstable, that the longitudinal outcomes hang on
sub-009 and that the paper's stated inclusion criteria had not been tried; in
reply the assumption was stated, tables of outcomes under every reading and
without key participants were added, and the wavelet step was varied, with no
outcome changed. Round 2 found two sentences on intervals that the outputs did
not support, a p-value that round 1 had wrongly led the author to change from
0.160 to 0.180, and a statement that two participants decide the frontal and
parietal outcome where only sub-041 does; all were corrected. The port was not
compared with HAPPE's or MATLAB's output, as neither was available. The author
asked a reader no questions. The author's final run took 17 minutes, after one
of 33 minutes in which the thread limit was set too late, and the re-runs took
22 minutes and 699 s. During development a filter let the recordings' constant
offset through and inflated the bad channel counts, which was fixed before any
group result was computed.

sub-027 and sub-028 are one recording filed as two participants (critical):
their session 1 EEG files have the same checksum, both rows have Original_ID
3013, and their URSI differ by two swapped digits, so an analysis by
participant_id counts this control twice. In `code/BigAgg_4BIDS.xlsx`,
participants 3020 (mTBI, sub-032) and 3023 (control, sub-031) have the same
eight EXAMINER values at session 1, to six decimals, while their other tests of
that visit differ (critical); the scores of one appear to have been entered for
the other, and the files do not show whose they are. Without both, the
composite and fluency differences remain (p = 0.029 and 0.031). Session 1 EEG is
missing for 14 mTBI and 6 control participants who have scores in the sheet
(major). The other findings on the data are minor. The second rest period lies
between the two halves of the oddball task and not in the last 2 min as the
paper says, so taking the last 2 min of a file would give task data; the
triggers S1 to S4 locate rest correctly. Three session 1 files (sub-063, sub-016
and sub-035) have short eyes closed data. The recording of sub-024 has 38 of 64
channels bad by HAPPE's rules, among them all six FP electrodes, and nothing in
the BIDS files marks it. `channels.tsv` gives n/a for the type and units of
every channel, the EEG sidecar miscounts the channels, `participants.json` does
not say which sex is 1, and the tones have other codes in the session 1 files of
sub-040 and sub-060. All seven findings hold for versions 1.0.0 and 1.1.0. In
the paper, the 56 mTBI participants match the sheet's 58 without 3116 and 3120,
which is not explained, and include eight people outside its stated criteria,
six of whom the sheet lists as excluded. The printed simple slopes (0.10, 0.12
and 0.20) are not equally spaced, as one linear interaction requires, the
abstract says slowing went with improvement where the Results say a higher
frequency did, and three log odds in Table 2 lie outside their own intervals and
equal rows of the supplement's table. The questions put to the paper's authors
are whether both rest periods were used, how Welch's method was run and 1 Hz
resolution reached from a 2 s window, what was done with influential
participants and how time was coded, how the canonical alpha peak was defined
and which electrodes and test were used for the frontal and parietal regions,
whether sub-024 and session 3 of participant 3034, who had a new TBI before it,
were used, and what the right beta values of Table 2 are and how the simple
slopes come from one interaction.

The author's points on the protocol: it takes every seed from the claim, but
HAPPE's code fixes its own random stream, which was used for the main result
with five claim-based seeds beside it; one preprocessing run serves all the EEG
claims, so they share the seeds of the main claim; it says to judge an absence
claim on the paper's test alone while the claims file says to combine readings,
and the main reading was used, marked as an assumption where readings differ;
the claims file's "64 channels as recorded" does not fit files with 63 scalp
channels, VEOG and EKG, and the scalp channels plus VEOG were submitted; it does
not say what to do when scores cover more people than recordings, and everyone
with the needed data was used, with the EEG subset shown; it has no rule for a
MATLAB pipeline that can only be rewritten, and the port and the replaced
wavelet step were recorded as deviations; the archive page wants each file's id
in the notebook header, and with over 200 files they are printed at the end; and
no finding kind fits duplicated recordings or scores, so `metadata_error` and
`other` were used.
