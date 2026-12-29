# gonzalez-2024, Gonzalez et al. 2024

Sixteen claims reproduced, seven partially, none not reproduced and seven
blocked, two for missing data and five as `other` because the attempt did not
complete the analysis; one outcome, `fig1-switch-performance`, rests on an
assumption, the claims file's 10-point threshold for "similar". The first
verification round agreed with 26 of the 30 outcomes and the second with all
30; the author then tested two blocked claims, `fig7g-hd-cluster-remaps-more`
and `fig7h-hd-cluster-encoder-scores`, and proposed them as partial, and a
third round reviewed those two and agreed. The dandiset has no published
version, so the attempt pins the draft as modified on 2023-06-20. The paper,
Gonzalez and Giocomo, "Parahippocampal neurons encode task-relevant
information for goal-directed navigation" (eLife 12:RP85646), records units in
five rats, mostly in MEC with some in PaS and PrS, on a cued Tree-Maze and in
open-field foraging, and reports that cue and reward remap spatial firing,
that this remapping is stronger in sessions with better performance, and that
units coding for head direction in the open field remap more. The claims were
written from the Europe PMC full text and the paper's code at commit 6f93593,
which the attempt ports. Reproduced are the cue and reward error coding, the
cue and reward remapping scores (-0.540 against -0.67 and -1.022 against
-1.03), the relation of cue remapping to performance for single units, that of
cue and reward remapping at the population and subject levels, all the
controls, the rate-remapping encoders (mean R2 0.123 against 0.12 for the
cue), the open-field aggregate model and the three supplementary analyses of
cue and reward coding. Two of these are fragile:
`fig4s6-incorrect-coding-overlap` depends on the seed, and two of the four
tests of `fig4s7-error-signal-persists` have p = 0.044 and 0.042. Partial are
the task performance (accuracy 73.0% against 72.6%, but 152 trials per session
against 110), the Switch trials (69 against 54), the session-level cue slope
(-0.385 against -0.22), the reward remapping and performance values (both
tests hold, two of four values outside tolerance), the look-ahead encoder
(highest mean R2 on isolated units, but not better than the encoder without
lag at p < 0.05) and the two Figure 7 claims. On the paper's own unit matches
and clusters, the head-direction cluster has the most negative mean remapping
scores and the highest mean encoder score (0.178 against 0.086 and 0.063), but
the interaction has p = 0.057 and the encoder test p = 0.13, and one rat, Li,
supplies 74 of the cluster's 113 rows. Blocked for missing data are the
training sessions before surgery and the waveform matching of units; the three
decoder claims of Figure 3 and the clustering and tuning claims of Figure 7
were not run for lack of time, though the decoders' data are in the dandiset
and the Figure 7 claims can be tested on the paper's matches. Round 1 found
that four of the five Figure 7 claims had been wrongly blocked for missing
data, disagreed on `fig4s6-incorrect-coding-overlap` and
`methods-lookahead-encoder-best`, which round 2 accepted as they stood, and
asked for pairwise model tests. The first revision could not re-run the entry:
a development run failed and a waiting loop held the session until the 2-hour
command timeout, so the new code was taken out and the entry stayed as it was;
the second revision ran the pairwise tests and the two Figure 7 claims. The
author's first run took from 23:04 to 01:34, and the notebook ran in 28.5 min
at first and 36 min at the end.

The files hold smoothed firing rates in 20 ms bins, with no spike times,
waveforms or electrode tables, so units cannot be matched across sessions or
sorted again. Twelve Tree-Maze sessions with units that the repository's
session table lists are not in the dandiset; they hold 224 units, 65 of them
isolated, and the attempt has 510 isolated units where the paper counts 565.
Seven of them hold the Tree-Maze units of 32 of the 306 rows of the paper's
unit match table; the units of the other 274 rows, and all 306 open-field
units, have the same name, uuid and session in the dandiset. No column of the
trial, event or unit tables has a description, and the trial markers, such as
tE_2 and tR, which are needed to cut outbound and inbound runs, are defined
only in the paper's code. In Tree-Maze files `track_data` is described as x, y
and hd but holds a clock, x, y and head angle, starts one sample after the
firing rates and gives the sample period, 0.02, as its rate; the firing rates
are labelled "uv" but are in spikes per second, and open-field tracking is
labelled mm but holds cm. Every session_start_time is in year 0018 or 0019.
Cl_T3g_121418_0 is a second recording of the same day as Cl_T3g_121418; the
paper's code leaves it out as invalid, which the dandiset does not say, and
the last trial of Ca_T3g_040119 starts after the end of the file. Otherwise
the files check out: trial and unit counts of all 143 Tree-Maze sessions match
the repository's tables, and the alignment of rates and tracking could be
shown in 114 of 124 sessions. In the paper, the 110 trials and 54 Switch
trials per session disagree with the repository's own `perf_table.csv`, which
gives 152 and 69 as the dandiset does; the code counts change-of-mind trials
as incorrect in the Switch accuracy only; the Figure 4d paragraph and the
Methods balance the reward null differently; and the match table has 60 units
in cluster 2 where the paper gives 59. One question is put to the paper's
authors, which comparison they meant by "similar" Switch and non-Switch
performance, and one to a reader, in `questions/gonzalez-2024.yaml`, on how
the 110 trials were aggregated.

The author's points on the protocol: it assumes a published version, and the
draft was used with its modification time recorded; it does not say what to do
when the claims file gives a seed, and seeds derived from the claim were used
with the code's seed 0 as a variant; it does not say whose seed applies to
scores shared by several claims, and that of the defining claim was used; the
control scores were run under one seed only, to save time, as a deviation from
the five-seed rule; no block reason fits an analysis not written in time, and
`other` was used; a criterion that defines only reproduced does not cover one
of two values out of tolerance, and partial was chosen; its clock check
assumes spike trains, and zone maps of even and odd trials with the rates
shifted by 5 s were used; and it is silent on model fits that do not converge,
and one test with a negative likelihood ratio was refitted with Powell's
method.
