Both files are written: `docs/pilot-notes/pavlov-2020-01.md` and `summaries/pavlov-2020-01.md`. I changed nothing else and committed nothing. The dataset's entry is in `targets/openneuro.json`, not `targets/dandisets.json`. Its `catalystneuro` field is empty, so the notes don't open with the CatalystNeuro sentence.

# pavlov-2020, Pavlov et al. 2020

Twenty-two claims reproduced on the dataset and six partially; none is not
reproduced and none is blocked. Twenty-five outcomes rest on an assumption, for
the EEG claims mostly the rule used to remove eye components and artefact trials,
which the paper did by eye, and a baseline averaged over the trials of a
condition, which the paper does not specify. The first verification round agreed
with 27 of the 28 outcomes and gave `figs4-beta-task-load-interaction` as
partially reproduced where the record had not reproduced. The author's first run
had 20 reproduced, seven partially and one not reproduced; the revision after
round 1 changed that claim and `fig4-beta-task-performance-interaction` to
reproduced. The second round agreed with all 28 and withdrew its objection, and
nothing was proposed after it, so there was no third round. It pins version
1.0.2. The paper, Pavlov and Kotchoubey, "The electrophysiological underpinnings
of variation in verbal working memory capacity" (Scientific Reports,
doi:10.1038/s41598-020-72940-5), records EEG in 156 participants who hold 5, 6 or
7 letters in memory as given (Retention) or in alphabetical order (Manipulation),
and reports that theta at Fz and central beta during the delay relate to
performance differently in the two tasks, with opposite signs, while posterior
alpha does not relate to it. The claims were written from the version of record
and the supplement, without the images of Figures 1 to 4, so the mean accuracies
of Figure 1B are not tested; the paper links no code. Every claim could be tested,
on 155 participants, as one recording is in the dataset twice. The behaviour
reproduces, with F 432.1 for Task and 138.0 for Load against 431.8 and 138.8, and
the paper's values come out with all 156 rows. The theta interaction reproduces
at -2.88 (p = 0.0048) against -3.07, but it is fragile: p is under 0.005 in 6 of
16 combinations of amplitude limit and eye cleaning, and 0.005 or more in 50 of
155 fits with one participant left out. The beta interaction is 1.37 (p = 0.0014)
against 1.51, with p under 0.005 in 5 of the 16. The beta index, Manipulation
minus Retention, correlates with performance at rho -0.250 against -0.26, and the
alpha claims of no relation hold. Six claims are partial: the theta index has rho
0.200 (p = 0.012) against 0.24, its residual change score 0.1965 against 0.24, and
the correlations within Manipulation are 0.167 for theta and -0.169 for beta
against 0.2 and -0.23; the beta intercept is -10.19 against -8.95; and the model
with both indices is preferred with a Bayes factor of 54.9 against 135.48. Round 1
found that the rule of always keeping 12 trials per condition let in three trials
of sub-038 between 631 and 1506 microvolts, which decided the two beta outcomes
(p = 0.0056 and 0.17 with them, 0.0014 and 0.0010 without). The rule now keeps no
trial of 500 microvolts or more, a change made with its effect known, as the
record says. Round 1 also found that the baseline had been chosen by comparison
with the paper's tables, so agreement with them is not independent support, and
that outcomes near a threshold depend on the cleaning; in reply the author added
the grid of cleanings, the fits with each participant left out and a reading
without the 12 participants whose marker timing is not established. Round 2 found
sentences the outputs did not support, among them a comparison with a fit in R
that no output showed, and an incomplete list of the outcomes that change with the
cleaning, which were corrected. That the rest of the cleaning rule was fixed
before any claim was computed is shown only by the transcript of the author's
first run. The mixed models were fitted with code written for the entry, as R
cannot be installed in its locked environment. The author asked a reader no
questions. The notebook ran in 469 s at first, 556 s after round 1 and 676 s at
the end. Nothing failed in the first clean run; earlier development runs had
small code errors, which were fixed.

sub-146 and sub-149 are one recording deposited as two participants (critical):
their EEG files have the same checksum, their events files are identical, and
sex, age and all six accuracies are equal, with only `orig_ID` differing (176 and
179), in versions 1.0.0, 1.0.1 and 1.0.2. The dataset so holds 155 distinct
recordings, and as the paper's ANOVA values are obtained exactly with both rows,
the copy was also in its behavioural analysis; which identifier is right, and
whether another participant's data were lost, cannot be told from the files. The
recordings are raw and carry no ICA weights, no list of the eye components
removed and no marks of the rejected epochs, so the paper's trial selection
cannot be recovered, and theta, alpha and beta results near its 0.005 level
change with the rule used in its place (major). The other findings on the data
are minor. 947 of 18719 trials hold more than one response marker and 107 hold
none, and no file says which response counts; the accuracies of
`participants.tsv` follow the last press, with no press counted as incorrect,
and taking the first press changes 304 of 936 values by up to 25 points. sub-060
has the markers of 119 trials, with 19 in Retention of 6 letters where every
other condition has 20, and a gap of 67.5 s between two probes suggests that one
trial was not marked. The events files hold 862 events of type STATUS with values
1, 2 and 3 that are not described, and `events.json` has no entry for the column
`trial_type`. In the paper, the p-value of the main effect of Performance on
alpha is 0.359 in the Results and 0.395 in Supplementary Table S2, whose t of
-0.85 fits 0.395. The questions put to the paper's authors are whether the percent
change used each trial's own baseline or one averaged over trials, where Tables
S1 to S4 fit the average over a condition; which components and epochs were
removed, as in sub-038 only 9 of 20 trials of Manipulation of 5 letters stay under
500 microvolts here while the paper required at least 12 clean ones; and which
pairwise test and correction, Bayes factor prior, residual change score,
Cronbach's alpha items, input of the alpha by load regression, coding of the mixed
models and scoring of missing responses were used.

The author's points on the protocol: its step on readings assumes a short list,
while cleaning by eye leaves unlimited choices, and one rule was fixed before any
claim was computed, with 10 variants shown; it does not say what to do when a rule
set in advance turns out to have a flaw after the results are seen, and in the
first run the rule was kept and the effect disclosed; counting each recording once
conflicts with matching the paper's n when the paper counted the copy, and 155
were used with 156 shown; it does not say whether printed results may be used to
choose a reading, which was done for the baseline and stated, though one of the
values used, the beta intercept, is itself tested by a claim; it gives no guidance
on methods that exist only in R, which were rewritten in Python; listing every
file identifier in the header is impractical for 315 files, and a notebook cell
prints them; and it is unclear on when to set `assumed` if only some readings
differ, and it was set on every EEG claim and on the one behavioural claim whose
readings disagree.

**Summary**

The paper's main findings largely held up in this data: during the memory delay, theta at Fz and central beta relate to performance differently when letters are reordered than when they are only held, and posterior alpha does not relate to it. Both interactions are fragile, as their significance depends on how artefacts are removed, which the paper did by eye without giving a rule. The theta difference between tasks tracked performance more weakly than reported (rho 0.20 against 0.24), most likely for the same reason. The matching beta correlation reproduced, and combining both signals still predicted performance best, though with weaker evidence. The effects of task and memory load on accuracy reproduced closely.
