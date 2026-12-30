# polonenko-2025, Polonenko et al. 2025

Twenty claims reproduced on the dataset and four partially, with none not
reproduced and none blocked; the three correlation claims of Figure 6, which
also use behavioral files from the paper's code repository (`with_inputs`), are
counted apart and all reproduced, as did `fig2-peaky-thresholds-same`, on those
files alone (`data: elsewhere`), and the link claim `behavior-participant-link`,
which the author added after listing the recording dates. Three outcomes rest on
an assumption: that a clear response means a waveform SNR above 0 dB, that wave
III can be judged by two simple measures on the grand average, and that "highly
related" is judged with Pearson's r. Both verification rounds agreed with all 29
outcomes and nothing was proposed after the second, so there was no third round.
It pins version 1.0.1, where the paper cites 1.0.0; by checksum only `CHANGES`,
`README` and `dataset_description.json` differ. The paper, Polonenko and Maddox,
"The Effect of Speech Masking on the Human Subcortical Response to Continuous
Speech" (eNeuro 12(4), ENEURO.0561-24.2025), records two-channel EEG in 25
participants hearing peaky speech from one, two, three or five talkers (clean,
0, -3 and -6 dB SNR), and reports that wave V of the auditory brainstem response
(ABR) shrinks and slows with masking, that responses are quick to record at
every SNR, and that their change with SNR does not correlate with
speech-in-noise thresholds. The claims were written from the full text and the
authors' code (commit 0973db8), without the figure images. Every claim could be
tested, except that waves I and III are present in most participants, a part of
`fig3-waves-i-and-iii-visible` for which the paper gives no rule. Mean wave V
amplitude is 0.144, 0.103, 0.079 and 0.049 uV against 0.15, 0.10, 0.08 and 0.05,
read from the ABR at the picked latencies; read from the 500 Hz low-passed
waveform none of the four is within tolerance. It falls in 25 of 25
participants. The four partial outcomes are three on latency and
`inner-snrs-predict-poorly`, where the inner conditions explain 5.3% of the
variance of the latency slopes against 8%. By the Methods the mean latencies are
7.348, 7.416, 7.452 and 7.664 ms, rising at each step but the first three 0.22
to 0.25 ms below the paper's, and the effect of SNR has p = 0.034 with intercept
and slope outside tolerance; participant 6's pick at -6 dB, on the later of two
nearly equal peaks, doubles the slope. The deposited code's picking gives the
paper's four means and F = 33.84, but the claims file holds it as a variant, so
it does not decide. It does not explain `fig4c-latency-rises-every-participant`:
24 of 25 slopes are positive by the Methods and 22 of 25 by the code. The three
recording-time claims rest on the code's extrapolation from 30 min and would not
hold with responses from growing numbers of trials, where the -6 dB median is
3.0 min. The Figure 6 correlations are r = 0.024, -0.064 and 0.002, with
intervals that do not exclude a moderate one. Round 1 asked that the latency
outcomes be attributed to the Methods and the code disagreeing and that the
dependence on extrapolation be stated, and called four picks at the 6.8 ms edge
limits, which a wider window showed to be true peaks. Round 2 found that the
attribution does not cover the rise in every participant and was incomplete for
the SNR effect. In reply the author found an error of its own that the verifier
had not caught, a search window 0.1 ms too late in the variant with the code's
picking; corrected, it gives the paper's means with no pick moved, a question
about a pick moved by hand was withdrawn, and no outcome changed, but no
verifier has seen the new numbers. R was not available, so the mixed models are
a Python implementation not compared with lmerTest's output. The author asked a
reader no questions. The notebook streams 16 GB and ran in 4.4 min at first and
235 s at the end. During development the trigger decoding failed on click trials
and a mixed-model fit hit a singular matrix, both fixed.

The behavioral speech reception thresholds of Figures 2 and 6 are not in the
dataset, though the paper says all experimental data are there; the raw files
are in the paper's code repository (major). The other findings on the data are
minor. Participant 19 has 179 trials at -3 dB where the others have 180, and one
-6 dB trial is cut after 5.5 s by the end of the recording. In participant 23,
10 of 780 start-to-end trigger intervals are outside 99801 to 99804 samples, one
of them 40 samples (4 ms) short, and the first file has two extra New Segment
markers within its last trial. From participant 7 on, 360 of the 720 speech
trials were played with inverted polarity, which `events.tsv` and the README do
not say. The onsets in `events.tsv` are 0.8 ms after the raw triggers, where the
paper states a tube delay of 0.9 ms. Participants 11 and 18 have identical
hearing thresholds at all ten ear and frequency combinations, as do participants
2 and 25; for the first pair a copying error is possible, and the files cannot
settle it. The paper counts 20 of 25 participants aged 19 to 25 and
`participants.tsv` has 19. In the paper's code, wave V is picked with a 150 to
500 Hz bandpass from 7 to 10.8 ms on ABRs filtered at 150 to 1500 Hz with a 0.8
ms delay, where the Methods give a 500 Hz low-pass, 6.8 to 11.5 ms, 150 to 2000
Hz and 0.9 ms, and the printed latencies are the code's; for Figure 6B the code
correlates the intercept of the normalized fit where the text says the slope,
and neither correlation is significant here. The repository holds two complete
behavioral files for each of participants 1 and 2 with no word on which was
used, and participant 2's differ by about 5 dB. In the paper, the partial eta
squared printed for gender in the normalized model (9 x 10^-14 and 7 x 10^-14)
does not fit the printed F values, the error of the threshold difference (0.18
+/- 0.02 dB) does not fit t(24) = -0.92, and thresholds are said to have been
tested before the EEG, while participant 3's behavioral file is from two days
after it. The questions put to the paper's authors are whether the latencies
were picked with the code's settings and how all 25 participants were found to
rise, which amplitude, lmer formula and type of ANOVA the models used, how clear
responses, waves I and III in most participants, wave III's change and the
relation of clean amplitude to slope were judged, and how the recording times of
Figure 5A were found.

The author's points on the protocol: it says to pin the version the paper cites
(1.0.0) while the task pinned 1.0.1, which was used with the differing files
shown; it does not say how to handle a link claim's criterion written after
seeing the data, and the record says that the dates had already been listed; the
claims file makes the 0.9 ms tube delay the main result but forbids a second
correction of onsets already corrected by 0.8 ms, so 0.9 ms was applied once to
the raw triggers; it is unclear what `measured` should hold when only a later
reading matches or the first has more values than expected, and the matching
reading or the single pooled value was recorded; the OpenNeuro guide wants the
`id` of every file read, about 2,000 here, so a cell prints those of the
recordings and top-level files and one digest over all files; it does not say
whether an R method may be rewritten in Python, and the lme4 and lmerTest tests
were rewritten and checked against ordinary tests on balanced data; and it gives
only an upper limit for the severity of a suspicion that cannot be settled, so
the identical audiograms were rated minor.
