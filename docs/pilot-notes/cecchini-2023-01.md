# cecchini-2023, Cecchini et al. 2023

Twenty-seven claims reproduced on the dataset and two blocked,
`figs1b-nonlearners-order` as `methods_underspecified` and
`questionnaire-strategies` for missing data; the three claims that fit the
paper's model to the participants (`with_inputs`, the model code on GitHub) are
counted apart, with two partially reproduced and one not reproduced, as are the
six on model simulations alone (`data: elsewhere`), with five reproduced and one
partially. Twelve outcomes rest on an assumption, most on the reading of the
learning rule or on how trials and episodes are numbered in the mixed models.
Both verification rounds agreed with all 38 outcomes; round 1 called the three
fit outcomes provisional until one more stimulus scaling was run, and nothing
was proposed after round 2, so there was no third round. It pins version v1. The
paper, Cecchini et al., "Cognitive mechanisms of learning in sequential
decision-making under uncertainty: an experimental and theoretical approach"
(Front. Behav. Neurosci. 18:1399394), has 28 participants choose between two
bars in episodes of one to three dependent trials (horizons nH 0, 1 and 2),
where taking the smaller bar raises the mean of the next trial, and reports who
learns the strategy and how fast, how choices and reaction times (RT) depend on
trial, horizon, episode and stimulus difference, and a three-layer model with a
learning rule that is fitted to each participant. The claims were written from
the version of record and its supplement; the linked code holds the model and
three stimulus lists but no analysis, mixed-model or fitting code, so the model
was rewritten in Python and the open details were run as readings. The
behavioural claims reproduce, often with the printed values: 26 participants
learned nH 0 and 22 learned nH 1 or 2, the sample participants learned at
episodes 8 and 15 and not at all, all six initial biases match, and the median
learning times are 53 and 7 episodes in nH 1 and 74 and 18 in nH 2 for those who
did that horizon first or second. RT is 558 ms before the last trial and 374 ms
in the last trials of nH 1 and 2, longer in 26 of 28 participants. With RT,
episode and stimulus difference standardised, which the paper does not say, all
12 RT estimates and t values of Table 2 are matched; the group difference in
optimal choices and the RT effect of horizon rest on the last trial being coded
1, the coding that matches Table 2. `figs3a-nh0-order` is weak, with tied
medians and means of 1.71 against 1.63. `table1-model-parameters` is not
reproduced: participant 1 has the highest learning rate in all 64 readings, but
at most 3 of the 9 values match, and one simulated block per grid point leaves
tau and beta poorly determined, so the failure reflects this as well as any
difference from the paper. `fig9d-fit-quality` matches 8 of 9 values,
participant 2's initial performance being fitted better than printed (0.78
against 0.62), and `fig10-fit-all-participants` two of three medians, with
initial performance at 0.852 against a limit of 0.864; the second block matches
all three, but under three of five seeds. `figs5-parameter-recovery` gives
correlations of 0.912, 0.869 and 0.792 against 0.994, 0.9941 and 0.9104, under a
design the paper does not state and that was settled after others had been
tried. `figs1b-nonlearners-order` is blocked because the paper does not say how
a trial is assigned to a strategy. Round 1 found that the claims file misreads
the scale of the RT model, that the fits had not been run with alpha tied to
beta as in the linked code, that the first fitting step is unstable, and that
the RTs piled up at the end of the second stimulus were not followed through; in
reply these runs were added, with a new notebook,
`all-participants-checks.ipynb`, no outcome changed, and the main reason for the
block of `figs1b-nonlearners-order` moved from `metadata_insufficient` to
`methods_underspecified`. Round 2 found sentences the outputs did not support,
which were corrected. Three questions went to a reader in
`questions/cecchini-2023.yaml`, two on the scale of the RT model and one on
whether learning time is the number of the episode. The author opened another
paper's entry and attempt record (`fouke-2025`) to see the record format,
against its instructions, and reports taking no method or result from them. The
author's final run took about 43 minutes over four notebooks; an earlier re-run
was cut off by the author's own time limit, and the first full re-run of the
second revision hit a one-hour command limit and was started again.

The descriptor calls events 4 to 7 the presentation and end of the first and
second stimulus, but they are the left and the right stimulus (major): in 27
participants event 4 comes after event 6 in 46 to 53% of the trials, so an
analysis of presentation order that trusts the labels tests side instead, and in
subj_069 event 4 is always the earlier one and the order shown cannot be told.
In 28 of 168 blocks, in 14 participants, more than 10% of the trials have a
movement onset exactly at the end of the second stimulus, 183 ms before the GO
signal (major); this is 8.2% of all trials and 57% of the negative RTs, and the
cause could not be settled, as the raw mouse traces are not deposited. The t
values of the RT model in Table 2 are matched only with these blocks included,
while Figure 3C shows hardly any negative RT for participant 1 in nH 1, where
77% are negative in the data. Performance is stored as 0 in the last episode of
an nH 1 block and the first of nH 0 in many participants, also when every choice
was optimal (major); 54 episodes differ from the value recomputed from the
stimuli and choices, and the paper's F of 59 for performance against difficulty
is matched with recomputed values (59.7) and not with the stored ones (51.0).
Six aborted trials are marked as decisions with no stimuli and no choice, and
subj_069 stores 0 for both stimuli in its 18 error trials; the descriptor leaves
out that subj_079 has eye data and that all variables carry the suffix _s, and
one eye variable of subj_095 has a different shape; and the questionnaire
answers are not in the dataset (all minor). In the paper, the learning rates of
participants 1 and 3 are 2.6 and 0.2 in the text and 2.8 and 0.4 in Table 1, and
the linked code scales the stimuli and defines the reward term differently from
the text. Supplementary Figure 2 agrees with the data in 150 of 168 blocks
placed in the order performed, as its legend says, and in 157 placed by block
number, and simulated RTs are about 1.3 times those of Supplementary Figure 4,
for no known reason. Five questions are put to the paper's authors: the details
of the learning rule, the coding of trial and episode and the scale of the
variables in the mixed models, how trials are assigned to strategies (with the
order shown to subj_069), the scaling, time-shift bounds, grid, reward term and
block of the fit, and the design of the parameter recovery.

The author's points on the protocol: it has no complete example of an attempt or
entry; the archive page writes EBRAINS ids in upper case where the registry uses
lower case and the check is case-sensitive; it does not say whether the four
extra seeds apply to every reading, and they were run on the adopted one only;
it has no seed rule for parallel simulations; one rule counts a match under any
reading where another says to adopt one; two claims, `figs2-nested-learning` and
`questionnaire-strategies`, have no criterion; "falls with k" is undefined for
noisy means and `figs5-parameter-recovery` has no rule for a partial result; and
a wrong value that is silent but rare fits neither critical nor major well, and
major was chosen.
