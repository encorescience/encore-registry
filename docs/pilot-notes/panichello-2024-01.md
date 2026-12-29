# panichello-2024, Panichello et al. 2024

Twenty claims reproduced on the dataset, eight partially, seven not reproduced
and nine blocked, eight of them for missing data and `fig5d-example-session`
for insufficient metadata, as the paper does not name the session. Eighteen
outcomes rest on an assumption, most on how the On and Off states are labelled
and how the cross-correlograms (CCGs) are counted, and
`edfig5b-component-modes` depends on the seed. The first verification round
agreed with 42 of the 44 outcomes. It gave `fig1b-performance` as partially
reproduced where the record had reproduced, which the author took, and
`fig3-confidence-lapses` as reproduced where the record had partially
reproduced, which the author kept, since the claim holds in full only under the
two-sided Off threshold and the other Off claims are judged on the one-sided
one. The second round agreed with all 44 and nothing was proposed after it, so
there was no third round. It pins version 475316. The paper, Panichello,
Jonikaitis, Oh, Zhu, Trepka and Moore, "Intermittent rate coding and
cue-specific ensembles support working memory" (Nature,
doi:10.1038/s41586-024-08139-9), records from lateral prefrontal cortex of
three monkeys with Neuropixels probes during spatial working memory tasks, and
reports that decoding of the remembered location on single trials switches
between On and Off states, that firing rates lose their tuning and return to
spontaneous levels in Off states, and that ensembles of functionally connected
units stay specific to the location in Off states. The claims were written from
the version of record and the Peer Review File without the plots of Figs 1 to
6, and eleven shared method details are left open (O1 to O11). The paper's code
has no decoder; its functions for the On states, the beta mixtures and the CCGs
were rewritten in Python. The claims on decoding, states, tuning and ensembles
could be tested; those on reaction time, accuracy by state at the go cue,
microsaccades, the local field potential, background noise and distance between
units could not. Decoding is above chance at all 91 time points of the delay,
with session accuracies of 55.5 to 88.0% (paper 59 to 89%), and a two-state
model beats a one-state model in 25 of 25 sessions (paper 19). Tuning spans
0.248 s.d. in On states and 0.031 in Off states, and the interaction is
significant in each monkey, but cue location explains 8.76 and 1.20% of the
variance, a ratio of 7.3 against 12. There are 2.29 On states per trial, within
tolerance of 2.35, and 3.02 Off states against 3.74, and both kinds are shorter
than in the paper (165.0 and 121.9 ms against 192.4 and 146.1 ms). Rates do not
rise above baseline in On states (-1.30 s.d., P = 0.199) and are not lower in
Off than in On states; in monkey A On rates are below baseline in all 10
sessions. Ensembles differ between locations over the whole delay (mean z 4.11,
P = 2e-05) and in Off states (8.74, P = 1.4e-05) and not significantly in On
states (7.13, P = 0.12), which is weak evidence of absence, as the effect is
significant when the CCG peak is sought only within 10 ms of zero (P = 0.0049).
Pairs that respond to a cue and are connected for it are on average 1.81 times
as frequent as expected (median 0.63, P = 0.75), against 2.5. The results on On
states depend on the decoder's solver: in the same five sessions there are 2.92
per trial with the documented default and 0.09 with a converged fit, which was
not run on the On and Off ensembles. Round 1 found that the pair count behind
`ccg-prevalence` was not printed, that unequal time in a state across locations
can by itself raise z, and that the split-half claims rested on one halving; in
reply the pair count of 47,340 moved that claim from partially reproduced to
reproduced, On states were run with the paper's 25 shuffles, more halvings were
run in a new notebook, and a control with time matched was added, in which the
Off effect falls to a mean z of 4.17 and stays above zero (P = 0.00073). Round
2 found that some text quoted an earlier run than the printed outputs and that
one seed fails both readings of `edfig5b-component-modes`; the notebooks were
run again and the text corrected. For time, the delay and Off ensembles kept 12
shuffles in place of 50 and 25, and the graphs a limit of 25,000 pairs per
session. The author's session took 3 h 47 min, an hour of it lost to a timing
script in an endless loop, and the two notebooks ran in 73 minutes at first. At
the end the three ran one at a time, in 37, 56 and 49 minutes, as together they
exceed the two hours one command may run.

The files hold spike rasters, cue location, trial outcome and stop condition,
and lack the task of each trial, fixation offset, reaction time, eye position,
local field potential, action potential band and unit depth, and the rasters
end 1,450 ms after cue onset, before the fixation offset of most trials
(major). This blocks eight claims and keeps performance from being tested by
task, so `fig1b-performance` is partial: monkey H is at 0.867 with both tasks
pooled, which does not show that each reaches 0.73, the claims file's bound.
The other findings on the data are minor. No file names the monkey it was
recorded from; sessions were assigned from the three date blocks (2021, 2022,
2024) and the paper's counts per monkey. The legend of Fig 2a gives 480 units
to a session of monkey A, but the only file with 480 units, 221019, falls in
monkey H's block, and no session of 2021 has more than 160. The seven sessions
of 2024, taken to be monkey J's, hold no trial that ended in a fixation break
or target break, where the other two monkeys have 245 and 1,016 fixation
breaks. 54 of the 8,225 units have no spike in any trial, 52 of them in session
240216, and the paper's exclusion of units with fewer than 1,000 spikes cannot
be confirmed, as the rasters cover 12 to 31 min of each session. All 25 session
files have different digests in the earlier version 313111, which was not read,
so a change in the data cannot be excluded as a cause of mismatches. In the
paper, the number of units is 8,225 in the main text and 8,255 in Statistics
and reproducibility, and the Methods write separate parameters for the two
components of the beta mixture where the code shares one concentration. The
questions put to the paper's authors include which solver the decoder used,
whether a label shuffle was kept over the time points of a trial, which trials
make up the 1,653 behind the state counts and whether the Off threshold was
one-sided, how the 1.36% of connected pairs was counted, whether time in a
state was matched between locations, how the variance explained, the demixed
PCA, the rates of Fig 4e and the ratio of Fig 6d were computed, how the
locations of Extended Data Fig 9 are numbered, which session Fig 5d shows and
which monkey session 221019 is from.

The author's points on the protocol: conclusions need the run's numbers, but
editing them invalidates the run stamp, so a heavy entry needs two full runs;
five seeds for every reading do not fit analyses with 50 shuffles in the time
limit; it does not say when fewer shuffles than the paper's are acceptable; the
criterion of `fig3-confidence-lapses` has no outcome for 24 of 25 sessions with
the median met; one passage says that a match under any reading counts and
another that the best-supported reading is adopted; claims of absence are
exempt from the rule on several readings, yet these change with the reading,
and they were judged on reading (a) and marked as assumed; there is no block
reason for an unnamed session; it gives no guidance on claims split by a label
the files lack, and bounds were used for `fig1b-performance`; the entry check
rejects a literal `/tmp` path although the data are staged there; and the place
for file digests does not suit 25 files, which were printed in the data check.
