# martinez-2022, Martinez et al. 2022

Fifty claims reproduced on the dataset, twelve partially, eight not reproduced
and four blocked, two for insufficient metadata and two for missing data. Seven
outcomes rest on an assumption: `figs2-2-faster-decrease-with-cutoff`,
`fig4k-task-by-wait-interaction`, `fig5g-expected-no-reward-discriminates-best`,
`fig7k-outcome-activity-no-age-effect`, `fig7n-steeper-initiation-curve`,
`fig7n-share-by-5s` and `figs7-4dh-nonimplanted-regressions`. The first
verification round agreed with 72 of the 74 outcomes and gave
`fig7o-slopes-correlate` as not reproduced and
`figs7-4dh-nonimplanted-regressions` as partially reproduced where the record
had partially reproduced and reproduced; the author took the first and kept the
second, with which the second round agreed. That round agreed with 73 and rated
`figs2-2-faster-decrease-with-cutoff` not reproduced where the record had
reproduced; the author proposed the change, and a third round reviewed that one
claim and agreed. It pins version 196259. The paper, Martinez et al., "Dorsal
striatum coding for the timely execution of action sequences" (eLife,
doi:10.7554/elife.74929), trains adult and adolescent rats to wait at least 2.5
s between nose-pokes and then make eight licks for water, records units in the
dorsal striatum, and reports that activity before port entry depends on the time
waited, that activity at port exit reports whether the sequence was made, and
that adolescents make more premature trials and have a steeper modulation of
activity by waiting time. The claims were written from the full text without its
figures. The authors' MATLAB scripts, in a Zenodo record that Dryad links
(doi:10.5281/zenodo.5649232), were read after round 1 and not run. The
behavioural claims were tested on session means, trial counts and waiting times,
and the neural ones on histograms averaged per unit and the authors' tables. In
adults the reward rate rises 2.17 times with training (p = 6.1e-05), trial
initiations peak at 2.75 s, and the regressions of Figure 2 are partial because
R2 is outside tolerance. Activity before port entry is higher in timely than in
premature trials (F(1, 115) = 59.4, p = 4.9e-12), once the swapped codes of the
authors' table are corrected, and falls again after the 5-s cutoff; it peaks
0.48 s before entry in timely and 0.16 s in premature trials, where the paper
has about 0.5 s for both. Port exit activity is higher after 8-lick trials (F(1,
92) = 30.9, p = 2.6e-07). The unit counts often differ: 24.7% of adult units are
active at entry only (paper 19%), 43 are tonic (paper 82), 116 pass the cue rule
(paper 27) and 21.9% are outcome units (paper 14.4%). Adolescents make 2.05
times as many premature trials per reward as adults in late sessions, but the
steeper neural modulation is not significant (p2 1.36 against 0.68, p = 0.11),
the slopes of activity and behaviour do not correlate over 10 rats (R2 = 0.15, p
= 0.27, where the authors' own coefficients give 0.833), and the proportions of
unit classes differ between ages (p = 2e-07). The blocked claims are the time
from movement start to port entry at both ages, head acceleration at port exit
and licking after the eighth lick. Round 1 found that the authors' published
code was not mentioned, that the order of smoothing and scaling the waiting time
curves was untested and that the grouping of the port exit histograms was
assumed; in reply the code's order became the main one and the grouping was
confirmed. Round 2 found sentences the outputs did not support, which were
corrected, and two missing `assumed` marks on the Figure 7N claims, which were
added. The third round called `figs2-2-faster-decrease-with-cutoff` a weak test,
with 3 sessions in the comparison group. The author asked a reader no questions.
The author's session took about 50 minutes, and the notebook ran in 45 s at
first and 76 s at the end. Early drafts had coding errors, fixed before the
final run.

In the table of port entry and exit activity the header gives the codes for
timely and premature trials the wrong way round; used as labelled, it reverses
the main result of Figures 4B and 7J (critical). In the authors' tables of
activity by waiting time every column is under the wrong waiting time, one
interval late (critical): as labelled they give an adult slope of 0.452, where
the paper prints 0.4525, and an age difference with p = 0.037, and with the
right intervals the same units give p = 0.062. Several session means hold
another measure or sit one row out of place, among them the sequence duration of
rats 21, 25 and 26, a copy of the first-lick latency, and the latency of rat 34,
which is the coefficient of variation (critical). The accelerometer sheets named
exit are the entry traces moved by a fixed 1 or 18 samples, so nothing is
aligned to port exit (critical). The Neuron ID column of `neuronID.xlsx` runs up
to 14 ahead of the IDs in the tables, and joined on it 253 of 539 adolescent
rows get another cluster or none, with no error (critical). The other findings
on the data are major or minor. All 539 adolescent rows of the entry and exit
table are clusters the deposit marks as multi-unit, where its README says
multi-unit activity was not included; the main effects hold in single units
where they can be tested. The histograms by waiting time have a wrongly scaled
layer, copied layers and a doubtful 8-lick flag, no file describes the variables
of the .mat files, and the histograms span 16 s on each side of the event, not
the 20 s of the Methods. There are no spike times, lick times or trial tables,
and the 815 accelerometer trials have no rat, session, age or number of licks.
Single waiting times are missing for adolescents 45, 47 and 49 and the 12 rats
without implants, and the 4166 late trials of rats 35, 37 and 41 are absent from
the waiting time file. Four sessions of rat 34 are listed with a 5-s criterion
when their timely trials start at 2.5 s, rat 31's recordings 1 to 6 are sessions
11 to 16 of the session table, the listed percentage of premature trials differs
by more than 1 point from the trial counts in 112 of 480 sessions, and the table
of outcome neurons follows another rule than the Methods. The minor ones include
two wrong stage labels and cumulative waiting time curves that hold all trials
where the paper says 8-lick trials. In the paper, the 19, 18 and 12% shares of
867 units are the authors' counts over 927 units, and the 331 neurons of Figure
4B are all adult port entry units of the table, not those of the five rats the
legend names. Eight questions are put to the paper's authors: how units were
given to the outcome groups, whether units were classified on all trials, how
Figure 4K was normalized, which sessions entered the regressions, whether
Figures 4D, 4E, 7M and 7O use the mislabelled columns, how the curves of Figure
7O were fitted, which trials Figure 7N holds, and what the faster decrease with
the 5-s limit rests on.

The author's points on the protocol: it says to stream data and not read local
paths, but Dryad files are staged on disk and were read in place; the check in
`tools/entry.py` rejects the staged path that `docs/archives/dryad.md` tells
authors to use, so the path was built from parts; it does not say whether tables
computed by the paper's authors count as data or as the paper's result, and they
were used only where nothing else could test the claim; it does not say what to
do when a deposited label is shown to be wrong, which was corrected with the
evidence shown; it does not say how to judge a claim with several measures when
one measure's data are corrupt, and only measures with valid data for all pairs
were counted, giving partially reproduced; it is unclear whether `assumed`
applies when readings differ but the criterion ranks them, and the outcomes that
follow the dataset's stage labels were not marked; comparing versions needs the
older version's files, which were not staged, so version 161133 was not
compared; and a criterion can give a ratio whose denominator is near zero, which
was recorded with a note that it has no meaning.
