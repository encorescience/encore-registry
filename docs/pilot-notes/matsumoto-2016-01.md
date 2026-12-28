# matsumoto-2016, Matsumoto et al. 2016

Twenty-six claims reproduced on the dataset, three partially, four not
reproduced and nine blocked, all for missing data. Seven outcomes rest on an
assumption: that predicted air puffs are those after Odor C alone (three
claims), that a neuron is classed by the sign of its response (two), that the
window of Figure 5D is exactly 0 to 1000 ms on the stored spike times, and that
an unpaired t-test compares two odors within a neuron. The first verification
round agreed with 41 of the 42 outcomes and gave
`anticipatory-behaviour-rates` as partially reproduced where the record had
blocked; the author took it. The second round agreed with all 42, and nothing
was proposed after it, so there was no third round. It pins version 258854, the
only version. The paper, Matsumoto, Tian, Uchida and Watabe-Uchida, "Midbrain
dopamine neurons signal aversion in a reward-context-dependent manner" (eLife
5:e17328), records optogenetically identified dopamine neurons in the ventral
tegmental area of mice in four odor conditioning tasks with water and air puff,
and reports that the neurons integrate the values of both, signal prediction
errors for air puff, respond homogeneously, and are inhibited by the air puff
cue more consistently in low than in high reward contexts and, in the low one,
only when the animal blinks in anticipation. The claims were written from the
full text and all legends without the figure images, and the linked code only
extracts the eye area from video. The claims on spikes and licks could be
tested; the eight on blinking alone and the identification of the 72 neurons
among 176 could not. The order of the cue responses in the mixed prediction
task reproduces (air puff below nothing p = 0.0006, reward above nothing
p = 0.031), and so does the share of neurons inhibited by the air puff cue, 13
of 13 in the low and 11 of 17 in the high reward probability task (p = 0.017).
The smaller response to a predicted air puff reproduces (p = 0.019), but not if
air puffs after Odor D also count as predicted (p = 0.18), and the response to
air puff omission (p = 0.036) keeps both its tests in only 84 of the 143 ways
of leaving out the two neurons the paper does not have. By sign, 89% of neurons
are inhibited by the air puff cue but only 63% excited by the reward cue, so
the "vast majority" claim is partial. `fig5cde-high-reward-no-difference` is
not reproduced at p = 0.04945 where the paper prints 0.05 and calls it not
significant; the numbers agree, and with times in whole milliseconds p is
0.0503 to 0.0513. The two claims on the share of neurons that respond less to
the air puff cue than to the nothing cue fail under the t-test the criterion
prefers (p = 0.062 and 0.22); a test chosen by normality gives p = 0.020 and
0.065, and the record says the evidence favours it as the paper's test. In
Figure 6F the response to the reward cue does not differ between trials with
and without anticipatory licking (p = 0.67, ten neurons where the paper has
nine), nor in any nine of the ten. A reader answered two questions before the
first round and added the normality rule as a second reading, which changed no
outcome; a further question, on the weight of the two readings, was still open
at the end. Round 1 also found that the README, the coordinate file and the
file headers had not been read when the text said the files do not mark the
extra neurons, that single sessions depart from the design, and that the
neurons that best match the paper are not independent evidence; in reply these
files were printed, the sessions listed and the caveat added. Round 2 found
sentences the outputs did not support, among them that no test gives the counts
behind the printed chi-square of 4.57, when the normality rule gives them in 90
of the 143 removals, which were corrected. The author's session took about 25
minutes, and the notebook ran in 36 s at first and 41 s at the end. The first
`entry.py all` failed on a path the check rejects and a YAML formatting error,
both fixed, and one shell command was denied by the permission settings.

The eye area and the video behind Figure 6 are not in the dataset, and its
description does not say so, so eight findings on anticipatory blinking and
half of a ninth cannot be tested (major). The other findings on the data are
minor. Only the neurons labelled as identified are deposited, so the
identification cannot be repeated. There are 74 of them where the paper has 72,
one more in the mixed prediction task (27, from mouse hr040) and one more in the
low reward probability task (13), and nothing in the files marks them; leaving
out hr040_2014-08-22_11-12-05_TT6_3 and hr051_2015-08-25_11-21-38_TT2_3 matches
13 of 18 printed statistics against a median of 5, so these are probably the
two. All 74 were kept, and the outcome of
`fig4s1-omission-and-prediction-effect` depends on them. Thirteen outcomes in
five sessions are labelled as free but were not given in an inter-trial
interval: ten waters came during the light pulses after the task, and three
outcomes are 1 s after an odor onset. In hr047_2015-07-22_09-37-55_TT5_2,
odorOff is wrong or missing for 29 of the 80 Odor A trials, and one is missing
in hr053_2015-10-02_10-00-23_TT5_1. For five neurons the stored light-evoked
and spontaneous waveforms correlate at or below 0.9, the paper's cut-off, on all
three measures tried, and in four files checkLaser is an empty array though
they hold latencies of light-evoked spikes. Some sessions depart from the
paper's design: those of mouse hr036 in the mixed prediction task have 5.8 to
12.7% no-odor trials (paper 4%), and in high reward probability task 2 air puff
followed Odor C in 74 to 94% of trials by session (paper 80%). In the paper, the
legend of Figure 4A defines the effect of prediction in the order that gives
r = -0.659 on the data, where the printed r is 0.69. Six questions are put to
the paper's authors: whether air puffs after Odor D counted as predicted, which
test compared two odors within a neuron and how normality was tested, the
unrounded p-value of Figure 5D and how the 1 ms bins were aligned, which nine
neurons are in Figure 6F and by what rule, how a neuron was counted as inhibited
or excited, and why 37 and not 38 neurons are in Figure 4C and Figure 3, figure
supplement 1.

The author's points on the protocol: the Dryad guide has notebooks read staged
files under `/tmp/dryad`, but the entry check rejects any quoted `/tmp/` path,
so the path was built from its parts; it does not say what to do when a dataset
holds more units than the paper and does not mark them, and all were used with
every removal shown; it does not cover a claim testable only in part, and
`anticipatory-behaviour-rates` was first recorded as blocked with the licking
result in the notes; there is no guidance for a claim of absence when the
paper's own p rounds to 0.05, and the criterion was applied literally; step 1.6
covers details the claims file lacks but not ones it fixes where the paper is
open, and the criterion was followed, with variants shown and a reader asked;
and the format of the questions file is described only in
`questions/README.md`, with no schema.
