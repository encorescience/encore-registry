# wang-2020, Wang et al. 2020

Forty-three claims reproduced on the dataset, nine partially, five not
reproduced and four blocked, three for insufficient metadata and one for
missing data. Ten outcomes rest on an assumption about a method the paper
leaves open, among them what the trial count means in the reversal fit, the
scale of the psychometric fit, the baseline of the right choice bias and how
response latency was averaged, and five are marked as depending on the seed.
Both verification rounds agreed with all 61 outcomes and nothing was proposed,
so there was no third round. It pins version 74099. The paper, Wang, Liu and
Yao, "Control of adaptive action selection by secondary motor cortex during
flexible visual categorization" (eLife, doi:10.7554/elife.54474), has freely
moving mice sort stimuli by spatial frequency (SF) while the category boundary
switches uncued between blocks, fits their choices with a dynamic decision
criterion (DC) model, and reports that sensory history guides the reversal of
choice, that chemogenetic inactivation of secondary motor cortex (M2) impairs it
and lowers the sensory history weight gamma2, and that M2 neurons carry choice
and the previous stimulus, more accurately after a switch. The claims were
written from the version of record without its figures or source data files, and
the paper links no code. The behavior of Figure 1 reproduces (61.74 trials per
block against 61.9, 6.91 switches per session, 6.43 trials to reverse against
6.41), as do the parameter tests of Figure 2, most with the paper's p-values,
the correlation of gamma2 with trials to reverse (r = -0.722 against -0.71) and
the fall of gamma2 with M2 inactivation (p = 0.0195 and 0.0137). The model
comparison does not: model 4, without outcome history, is not better than the
full model (p = 0.4922 and 0.7695 against 0.037 and 0.02) and is not the best
model for the most mice in either period or over all trials, and the
reinforcement learning model is worse in the stable period too (p = 0.002 or
0.0371 against 0.32). The best and second best models differ by 0.00003 to 0.0017
log units per trial, and the paper gives no folds, starting points or
reinforcement learning start values. With M2 inactivated the correct rate after
a switch falls (p = 0.0315) but the latency over all trials does not
significantly (p = 0.2012), the means of trials to reverse match (6.83 and 5.43)
with p = 0.1055 against 0.049, and the DC changes more slowly in model 4 only, so
these three are partial; gamma1 rises in the mPFC mice, which makes the
control claim partial. Among the neuronal claims, the correlation of choice with
previous-stimulus preference reproduces (r = -0.830 and -0.872), the correlation
of choice preference between correct and wrong trials is weaker than the paper's
(0.272 and 0.209 against 0.36 and 0.24), and the stimulus two trials back stays
correlated with choice in all 35 bins of both periods, where the paper finds
most not significant. The three claims that need the recorded hemisphere and the
effect of CNO on firing rates could not be tested. Round 1 found that the
decoding p-values count resamples of the same neurons, that the bias claims
depend on the baseline, that some fitted reversal points lie outside the data,
and that choice and the previous stimulus are tied by the task; in reply
shuffled labels, draws of neurons and mice, a choice-only reference and
comparisons at matched trial positions were added. They show that the decoding
advantage for choice after a switch (0.701 against 0.673) could vanish with other
neurons (95% range -0.029 to +0.104), that neurons coding only the choice give a
correlation at least as strong as the recorded one, and that choices with no
history effect meet the criterion of `fig3s7-history-bias-switching` in 100 of 100
draws, so its match is no evidence of one. Round 2 found sentences the numbers
did not support, on Figures 4H and 5L, the duplicate units, the readings run and
the run time, which were corrected, and asked about the simulated stimulus order
and the starting DC; the added variants show that `fig3s2b-simulated-reversal`
would be partially reproduced with the stimulus order of the files, and that
`fig4h-m2-slows-dc` would be reproduced with a start of 30% correct in place of the
paper's 20%. The author asked a reader no questions. The notebook took 1311 s in
the author's final run, 24 minutes after round 1 and 38 minutes after round 2. No
cell failed.

The hemisphere of each recording is not given in the files, their names or the
Readme, which blocks three claims (major); one label per recorded mouse would
settle it. The recordings of M2 neurons before and after a CNO injection in two
mice (24 and 14 cells, Figure 4B) are not in the dataset (major). Under the
paper's selection rule 150 of the 397 tracked units pass for choice and 96 for
the previous stimulus, where the paper has 113 and 72, no other rule tried gives
both numbers, and the files do not mark the units used (major). The rest are
minor. The first two trials after every switch are the reversing stimulus, in all
4865 blocks that follow a switch, which the paper does not describe and which
bears on simulations and on measures of the previous stimulus. Many blocks do
not end by the stated switch criterion: in the Figure 1 mice 28.7% of 760
switches come with fewer than 7 of 10 correct, and fewer than 8 of 10 are correct
at 37.0% of switches in the M2 mice, 14.8% in the EGFP mice and 47.0% in the
recorded mice. Seven of the 13 EGFP control mice were shown SFs of 0.03 to 0.3
cycles per degree, where the Methods give 0.06 to 0.2. The two frequent stimuli
make up 85% to 92% of trials by group, where the paper says 90%. Seven pairs of
units meet the paper's own rule for duplicates, with spike correlations of 0.10
to 0.17, and leaving out one of each pair changes no tested neuronal outcome. The
unit of the response latencies is not stated; the values fit milliseconds. In the
paper, the right choice bias of the switching period is not specific to the
previous stimulus, as trials after a non-reversing SF come later after the
switch; at matched positions it is +0.020 and -0.029 in the Figure 1 mice
(p = 0.0645), but it holds in the recorded mice (p = 0.001). Twelve questions are
put to the paper's authors: what n counts in the reversal fit, the scale and
limits of the psychometric fit, the baseline and trials of the right choice bias,
whether that bias took the position after the switch into account, how latency
was averaged and tested, which effect Figure 4H was judged on, whether the last
block of a session was counted, the reinforcement learning start values with the
starting points and folds of the fits, which trials entered the analysis of two
trials back, whether the simulations began each block with the reversing
stimulus, the DC at the start of a session, and whether the DC of Figure 4H
started at 20% correct.

The author's points on the protocol: `docs/archives/dryad.md` says to read files
under `/tmp/dryad`, which the entry check rejects, so the path was built from
parts and a proper exception is asked for; seeds are set per claim, but many
claims share fits or decodings, which were seeded from the first claim that uses
them; five seeds of 200 runs of 5-fold fits do not fit the ten-minute runtime
target; finding cells that should load only what they need depend here on the
shared loading cell and earlier selections; the rules say both "reproduced under
any reading" and "adopt the best-supported reading", and the first was used only
where the criterion says so; results per session are asked for when units are
tracked across sessions, but no session has enough trials for the paper's rule;
it does not say which reading seed sensitivity applies to when there are several;
and one unit deposited as two is listed as critical, which did not suit pairs
correlated at only 0.10 to 0.17, and they were rated minor.

---

Most of the paper's main findings hold up in this data: mice reverse their choices after an uncued boundary switch, sensory history shapes those choices, and inactivating secondary motor cortex (M2) weakens that influence. Slower reversal under inactivation matched in size but was not significant (p = 0.11), and the paper describes its trial count in two ways. The model without outcome history was not the best, but models differed little and the paper omits fitting details. M2 activity predicted choice and the previous stimulus better after a switch, but the small gain for choice may not extend to other neurons. Hemisphere comparisons and the drug's effect on M2 firing could not be tested for lack of data.
