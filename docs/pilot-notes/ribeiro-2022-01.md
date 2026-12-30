# ribeiro-2022, Ribeiro et al. 2022

Fifty claims reproduced on the dataset, 20 partially and five not reproduced;
none is blocked. 27 outcomes rest on an assumption, mostly on which independent
components and epochs to remove, which the authors chose by eye and did not
publish, and two are marked seed sensitive. The first verification round agreed
with all 75 outcomes. In reply the artefact window was lengthened to that of
the paper's code and the blink correction replaced by a copy of the paper's
`stublinks.m`, which moved `fig11a-adjustment-increases-cnv-rt-correlation` to
reproduced and `fig12c-explained-variance-higher-in-older` to not reproduced.
The second round agreed with 73, and held that the first of these and
`fig3a-cnv-rt-correlation` were partially reproduced where the record had
reproduced; the author proposed both changes, and a third round reviewed those
two claims and agreed. It pins version 1.0.0, the only version. The paper,
Ribeiro and Castelo-Branco (eLife, doi:10.7554/elife.75722), records EEG and
pupil size in 36 young and 39 older adults during a passive run and cued
reaction time tasks, and reports that the preparatory EEG potential (CNV) and
the pupil dilation response vary less from trial to trial in older adults, that
this goes with flatter spectra and weaker slow fluctuations of the ongoing
signals, and that adjusting for the phase of these fluctuations strengthens the
link of both responses with reaction time. The claims were written from the
version of record and the authors' scripts, without the figure images, so the
electrodes marked in the scalp maps and the r and p values printed in Figure 7
are not tested. Every claim could be tested. CNV variability at FCz is 12.83 uV
in the young and 9.07 uV in the older group (t(72) = 5.64) and pupil response
variability 5.90% and 3.98% (t(71) = 6.31, paper 6.05), and the spectral
exponent and offset are lower in the older group in all 59 EEG channels and in
the pupil. All six interactions of Figure 8 reproduce, but after adjusting for
slow power a CNV difference of 0.80 uV remains (p = 0.037, paper p = 0.331),
and after adjusting for the exponent the pupil difference is no longer
significant (p = 0.266, paper p = 0.017). The models of Figure 10 explain 68.2,
65.9, 74.7 and 68.3% of the variance against 67, 63, 73 and 67%. With the phase
adjustment 49 channels correlate with reaction time against 12 before, and the
pupil response does so too (t(72) = -3.83), but no single channel changes
significantly (CP6, corrected p = 0.053; three of five seeds give reproduced).
The correlation at C5 holds (corrected p = 0.001), but only 7 of the 14
significant channels are left frontocentral. Of the five claims not reproduced,
`fig4a-pd-peak-time` has the pupil peak at 2.55 s where the paper says around 3
s; `fig6s1-pupil-fit-quality-correlates` rests on one participant left out as
an outlier; `fig10a-cnv-time-on-task` gives p = 0.203 (paper p = 0.006), a
balance of opposite effects in the two groups;
`fig12c-explained-variance-higher-in-older` just misses with p = 0.058 (paper p
= 0.016), with the paper's direction in every variant; and
`prestim-eeg-sine-predicts-rt` has the paper's signs but no significant
channel. That the CNV and the pupil response explain more reaction time
variance together than alone is met largely by construction, as ordinary R2
cannot fall when a predictor is added; with adjusted R2 the joint model does
not beat the CNV alone (p = 0.11). Round 1 found that the 200 uV rejection
limit removes almost nothing, that the artefact window was shorter than in the
authors' code, that the blink rule had no check and that several outcomes
depend on the components removed; in reply a 100 uV variant and a second blink
rule were also added. Round 2 found that almost every EEG number in the text
came from an earlier run with another decomposition into components; the
numbers were rewritten, the processor instructions and thread count fixed so
that the fit repeats, and a second fit added, under which 11 of the 47 claims
that use the EEG get another outcome or another result under one reading. The
author asked a reader no questions. An error in the author's first band-pass
filter gave false failures before the clean runs, and all 75 participants were
reprocessed (22 min). The notebook ran in 23 min 10 s at first and in about 40
minutes at the end.

All findings on the data are minor. The passive run of seven participants (AB8,
AB11, AB14, AB15, AB22, AB60 and AB67) is a second recording, made for four of
them at the end of the session because the first was of poor quality, which
only a comment in the export script says, while the README puts the passive run
at the beginning. The pupil channels are uncorrected, with zeros where tracking
was lost (about 5% of samples), and neither the README nor the sidecars say so.
The column `response_time` is n/a in every row, though reaction times can be
computed from the go and button press events. The trial types and values
described in `events.json` do not match the event tables, so a lookup by value
finds no description for most events, and the error tones (values 3, 7 and 11)
are described wrongly or incompletely. The electrode coordinates are in cm
where `coordsystem.json` gives mm. The metadata link two papers of 2019 and not
this one. In the paper's code, the table passed to SPSS holds the residuals of
the simple reaction time task in place of the go/no-go task for the CNV
variability adjusted for offset, and the script for all channels averages slow
power over the wrong pair of runs; neither changes an outcome here. Some
printed degrees of freedom do not fit the stated samples, such as t(70) for the
pupil spectra where 73 participants give 71. The questions put to the paper's
authors are which independent components were removed, which EEG periods and
pupil epochs were rejected, which trials entered the models of Figure 10, where
the Methods and the code differ, which electrodes are marked in Figures 2D, 2F,
3A, 5B and 12A, and whether the 0.977 Hz bin was included in Figure 7, figure
supplement 1.

The author's points on the protocol: the target of under ten minutes does not
fit 23 GB of raw recordings; it does not say how to combine several open
details that multiply, and one main analysis was fixed with the others run as
variants; it is unclear whether `assumed` applies when only a variant differs,
and it was used whenever an open reading could change the outcome; it is
unclear whether `seed_sensitive` applies when only one reading of a region
changes under a seed; it is unclear whether outside code read only for methods
belongs under `inputs`, where it was listed; the seed rule does not cover
algorithms with random internal starts, and the outlier step was made
deterministic; the claims file accepts `errors-total-low` if any one reading
matches, which differs from step 1.6 of the protocol, and the claims file was
followed; it does not say how to quote numbers that shift between runs of the
component analysis, and they were rounded or given as ranges; and it has no
guidance on validating reimplemented toolbox steps, where the author's own
filter error surfaced only through a mismatch with the paper.
