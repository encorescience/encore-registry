# fuentes-guerra-2026, Fuentes-Guerra Toral et al. 2026

Two claims reproduced on the dataset, none partially, none not reproduced and
none blocked; the five decoding claims, which also take the animacy of the cued
image from the trial tables in the paper's OSF project (e3gxj, `with_inputs`),
are counted apart, with two reproduced, two partially and one not reproduced.
Left out of these counts are the five behavioural claims, tested on the OSF
tables alone (`data: elsewhere`), with three reproduced and two partially, and
the link claim `behaviour-eeg-link`, which the author added to show that those
tables describe the recorded trials, and which reproduced: all 25 participants
have 804 trials in both, and every trial agrees in 24 of them and 800 of 804 in
sub-05. The seven outcomes of the paper's EEG claims rest on an assumption: the
authors removed eye components and trials by eye and give no list, so rules
stand in for them, with the trial threshold set to leave the paper's mean
numbers of trials. The first verification round gave the same outcomes as the
record then had, though two conclusions on the potentials had been left in the
notebook by mistake, so it was not blind for those. The author then changed
`fig2ef-drift-rate` from partially reproduced to reproduced; the second round
agreed with that and with the other 12 outcomes, and nothing was proposed after
it, so there was no third round. It pins version 1.0.0. The paper,
Fuentes-Guerra Toral et al., "Exogenously Driven Neural Reactivation of
Spatially Matching Visual Working-Memory Contents" (eNeuro,
doi:10.1523/eneuro.0076-26.2026), records 63-channel EEG in 25 participants who
hold an animate and an inanimate image in memory while a retro-cue marks one
location, and reports faster responses and a higher drift rate when the probe
tests the item at the cued location, no significant change in accuracy,
decoding of that item's animacy from posterior electrodes 128 to 520 ms after
the cue, and two clusters of smaller posterior positivity to congruent probes.
The claims were written from the full text, with the figures read through their
legends only, and from the OSF scripts. Every claim could be tested. Responses
are 38.10 ms faster on congruent trials (paper 37), in 25 of 25 participants.
The absence of an effect on accuracy is fragile (p = 0.0575 against 0.145), and
BF10 is 0.051 against 0.28, strong evidence for the null model by convention
where the paper reports moderate. The drift effect is 0.337 against 0.313 plus
or minus 0.028, 0.004 inside the bound; this comes from chains given extra moves
between the two modes of the posterior, made after the first outcome was known,
as HDDM's own sampler does not reach the R-hat asked for and gives 0.345, which
would be partial. The drift-only model has the DIC closest to zero, as in Table
1, but all three DICs are about 1,100 lower than the paper's, which is
unexplained. The animacy cluster runs from 168 to 520 ms, so its start is 40 ms
late; which trials are drawn for balancing decides the start, and curves
averaged over 100 draws give 128 to 504 ms, which would be reproduced. The mean
from 0 to 250 ms is above zero without significance (p = 0.0701 against
0.0398), a borderline result that is not evidence of no effect: 39% of 100
draws are significant. With the two cue sides decoded separately there are
three clusters between 88 and 1,000 ms where the paper has one from 200 to
1,000 ms, and the test from 0 to 250 ms reproduces (p = 0.0331) but is seed
sensitive, significant under three of five seeds. The searchlight is highest at
posterior electrodes, by a measure that the claims file chose because the paper
gives none. The two clusters on the probe run from 136 to 276 ms and 544 to 768
ms (paper 136 to 284 and 536 to 756); they hold at rejection thresholds from 5
to 15 (robust z) and are lost at 30 and more or with no rejection. Round 1 found
that the drift models had not converged, that the trials did not match the
paper's BIC, that the null result for accuracy was fragile and that the EEG
outcomes depend on the rejection rule; in reply the author found that the
paper's script also reads practice trials, and added the 100 draws and more
variants. Round 2 found sentences the outputs did not support, among them that
decoding holds within each cue side, which had not been shown, and that the
order of the DICs changes when trials at the 1.2 s deadline are kept, which came
from chains that had not converged; the models were fitted again and the order
holds. The author asked a reader no questions. HDDM and R could not be
installed, so their models were written out in Python. The first runs took about
30 minutes for behaviour and 8 for EEG, and the last 47 and 19 minutes; in the
first revision the full run hit a one-hour command limit after the behaviour
notebook, and the EEG notebook was run separately.

The dataset holds no responses, response times or accuracy, and does not say
which image was shown on which side, so neither the behaviour nor the decoding
of animacy can be analysed from it alone (major); the tables are in the paper's
OSF project and match the triggers trial by trial. The trigger codes 11 to 126
in the events files have no key (major): neither the README nor the sidecars say
which are encoding, cue, probe or catch trials, which are congruent, incongruent
or neutral, or which are left or right, and the key is only in the OSF scripts.
Code 255, three times in each of the 25 recordings, is explained nowhere. The
other two findings on the dataset are minor. The EEG sidecars name the amplifier
BrainAmp and the stimulus software Presentation, where the Methods name an
actiCHamp and PsychoPy v2021.2.3. By the triggers the cue to probe interval is
264 to 426 ms, over 350 ms in 20.5% of regular trials, and the encoding to cue
interval about 1,532 ms, where the Methods give 250 to 350 ms and 1,500 ms. The
OSF trial tables have irregular values, among them a response accuracy of 11 in
one trial of participant 27 and, in participants 5, 12 and 27, a stored correct
key opposite to the responses scored correct. In the paper's code, the mixed
models include practice trials of participants 31 to 35, although the Methods
say the practice was "without retro-cues"; with them the paper's means, SDs and
SE for response times are recovered, on 12,720 correct trials against 12,595,
and without them the test on accuracy gives p = 0.058 in place of 0.145. In the
paper, the drift-only model is selected because its DIC is closest to zero, but
the DICs are negative, so it is the highest and the worst of the three, and the
authors' script picks the lowest; in the model with both effects the effect on
drift is -0.004 (HDI -0.071 to 0.068) and that on nondecision time 39 ms. The
BF10 of 0.28 does not follow from the reported chi-square of 2.12 and 14,000
trials, which give about 0.024. The questions put to the paper's authors are
which components and trials were removed, what measure is behind "predominantly"
posterior, over which window the supplementary cluster test was run, what the
smoothing width of 3 means, how the BF10 was computed, whether the practice
trials were meant to be analysed and were given to HDDM, whether all drift
parameters reached the R-hat of 1.05 and the HDDM table and traces could be
shared, whether the reversed keys are intended, and whether replacing only FT9
of the three channels listed as noisy in participant 28 was.

The author's points on the protocol: it is unclear whether the author may set
`data`, `where` and `depends_on` in the claims file, and they were added; the
author's right to add a link claim is only implied; the OSF project is both the
paper's own data and outside the dataset, and was treated as `elsewhere` for
behaviour, `with_inputs` for decoding and `with_labels` for the potentials; the
five-seed rule does not fit long MCMC runs, and the four extra seeds got shorter
chains; it does not cover deterministic steps such as an ICA with a fixed start,
which was not reseeded; `assumed` can be read as not needed when all readings
agree, and it was set wherever an unpublished choice by eye underlies the
result; the claim's own seed decides even when only three of five agree, which
was followed with the flag set; `fig2ef-drift-rate` has two expected values with
different tolerances for one quantity, and the narrower one decides; it does not
say which of several clusters to give as `measured`, and the strongest was
given; there is no guidance for software that cannot be installed, here R and
HDDM; it is unclear whether the rule of no files on disk covers development,
where temporary copies of the OSF files were kept outside the repository; and
correcting notebook prose changes the entry's hash and forces a full re-run,
which cost 38 minutes.
