# fischer-2020, Fischer et al. 2020

Two claims reproduced on the dataset, two partially, one not reproduced and 50
blocked, all 50 for missing data. One outcome, `learning-cohort-task-score`,
rests on an assumption, that the first lick is the first of the trial wherever
it falls. The first verification round agreed with 54 of the 55 outcomes and
gave `learning-cohort-task-score` as partially reproduced where the record had
reproduced; the author took it. The second round agreed with all 55, and nothing
was proposed after it, so there was no third round. It pins version 49922, the
only version Dryad lists. The paper, Fischer, Mojica Soto-Albors, Buck and
Harnett, "Representation of visual landmarks in retrosplenial cortex" (eLife
9:e51458), images neurons in the retrosplenial cortex (RSC) of mice that use
visual landmarks to locate reward zones in a virtual corridor, and reports that
most task engaged neurons are aligned to the landmark, that the landmark anchors
the population code for location, that active navigation sharpens this code
compared with decoupled presentation of the same stimuli, that visual and motor
inputs combine supralinearly, that the code is less clear before training, that
suppressing RSC lowers the task score, and that V1 axons in RSC carry similar
signals. The claims were written from the version of record; the paper has no
supplementary text, and its published code holds only the program that ran the
task. Only the claims on the three mice imaged before and after learning, and
the brightness of their recordings, could be tested. Between halves of the
expert session the population correlation at the true location is 0.86 (short
trials) and 0.82 (long), against 0.33 and 0.29 for naive with expert and 0.49
and 0.53 between halves of the naive session, so `fig6cd-naive-code-degraded`
reproduces, though the comparison within sessions is left undecided: with
neurons chosen in the naive session and equal trial numbers the expert halves
are the lower ones. `fig6b-neurons-gain-tuning` reproduces because its criterion
asks only that both kinds of change occur: 24 neurons gain tuning and 4 short
and 5 long responses grow, but 40 neurons lose tuning and 10 short and 12 long
responses shrink, and the counts do not show that training causes the gains.
`fig6f-naive-higher-error` is partial: the naive error is higher on short (9.43
against 4.49 cm) and long trials (15.06 against 5.10 cm), but none of the four
means is within tolerance, and averaging within trials first puts only the
short-trial means inside, under the claim's own seed only. The expert task score
is 44.45 cm with any first lick, 0.16 cm below the accepted range of 44.61 to
49.81, 45.96 cm with the first lick after the landmark, and 51.95 cm with the
definition that fits the authors' deposited plots. `imaging-stable` is not
reproduced, as two of six sessions drift beyond the limit of 0.01, which the
claims file read off the figure, with a fitted fall in brightness of 16% and
17%. Round 1 found that trial number is confounded with training, that the task
score turns on the reading of the first lick, that the gains in tuning had no
chance level, and that the text on the clock offset was wrong; in reply controls
with equal trial numbers, a chance level and a variant with the clock lag
removed were added, and the main analysis now pools all data points in a bin, as
the Methods say, which moved the two short-trial means of Figure 6F out of
tolerance, where the long-trial ones already were. Round 2 found sentences the
outputs did not support, among them the size of the trial-number effect in
Figure 6F, which were corrected. The author asked a reader no questions. The
whole first attempt took about 40 minutes, and the notebook ran in 72 seconds at
first; the final full check took 293 s. The first full check failed on a local
path the entry check rejects and passed after the change.

The dataset holds only two sessions, naive and expert, for each of three mice,
the learning group of Figure 6 (major). The imaging of the 7 main mice, all
decoupled stimulus presentation, the V1 axons, the inactivation sessions and the
expert behaviour of 11 mice are not in it, though the paper says its behaviour
and imaging data are on Dryad, and the second deposit it lists,
doi:10.5061/dryad.6vd388v, is not found by Dryad's API or by doi.org; this
blocks the 50 claims. There is no README or data dictionary: the nine behaviour
columns have no names or units, the world and valve codes are not explained, and
nothing says which session is naive, so the earlier session of each mouse was
taken as the naive one (major). In the three expert sessions the reward zone is
longer than the paper's 20 cm, running from about 320 to 360 and 380 to 440 cm,
where the paper says the reward contingencies were the same in both conditions.
The aligned dF/F does not keep a constant offset from the raw fluorescence and
its time stamps: it shows events up to 0.35 s before the raw signal does, and in
five sessions the offset grows by 0.12 to 0.30 s, though taking it out changes
no outcome. The ROI coordinates are all zero in every session. The naive session
of LF191024_1 has no pupil recording, and the resampled pupil areas fall below
zero in four sessions, down to -671 (all minor). The naive and expert sessions
differ several-fold in trials (12 to 27 against 88 to 123 per type), and the
paper does not say that trial numbers were matched for Figure 6; with expert
trials cut to the naive numbers, the expert error rises from 4.49 to 7.17 cm
(short) and from 5.10 to 8.25 cm (long). The selection of neurons cannot be
repeated from the paper: the base selection gives 46 short and 57 long engaged
neurons where Figure 6C has 81 and 80, and without the activity rule it is 70
and 81. Three questions are put to the paper's authors: over which data the
standard deviation for transients is taken and whether the deposited ROIs were
already filtered for activity, which lick the task score counts as the first,
and whether the Figure 6 comparison was controlled for the number of trials.

The author's points on the protocol: a claim that depends on a blocked claim
must be blocked, which would block all of Figure 6, and those claims were tested
because they need only the blocked claim's method; one rule accepts a reported
number if any reading matches while another asks for the best-supported reading
as an assumption; it does not say whether findings on the 7 main mice may be
tested on these three, and they were blocked; the Dryad page says to read files
under `/tmp/dryad`, but the entry check rejects that path as a plain string; it
gives one seed per claim, but three claims share one neuron selection, and the
seed of the claim that defines the selection was used; and the brightness
criterion does not cover some sessions passing, so 4 of 6 was counted as not
reproduced.
