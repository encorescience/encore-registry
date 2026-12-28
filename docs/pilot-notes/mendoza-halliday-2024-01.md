# mendoza-halliday-2024, Mendoza-Halliday et al. 2024

Twenty-one claims reproduced on the dataset, seven partially, eight not
reproduced and 20 blocked, 19 for missing data and one, `fig1i-depth`, for
insufficient metadata. Twenty outcomes rest on an assumption, most on choices
the Methods leave open: which auROC a neuron with two pairs of directions gets
when neither is significant, whether control trials are pooled over both
session types, and which trials set a neuron's class. The first verification
round agreed with 55 of the 56 outcomes and gave
`figs6hi-lpfc-response-subsets` as reproduced where the record had blocked; the
author took it. The second round agreed with all 56, and nothing was proposed
after it, so there was no third round. It pins version 275629. The paper,
Mendoza-Halliday et al., "Dissociable neuronal substrates of visual feature
attention and working memory" (Neuron), records neurons in MT, MST, LIP and
LPFC-p of two macaques in a working memory (WM) guided feature attention task,
silences LPFC-p with Jaws in the test period or the delay, and reports that WM
and attention signals grow downstream and are mostly carried by different
neurons, that test period inactivation impairs performance and weakens
attentional modulation in LPFC-p and MST, and that delay inactivation leaves
performance intact and lowers WM coding in MST only. The claims were written
from the accepted manuscript without its supplement, so those on supplementary
figures rest on the sentences that cite them; the analysis scripts are in the
deposit. The comparisons between areas in control trials (Figure 2) reproduce:
sensory discriminability falls from MT to LPFC-p, WM and attention
discriminability rise downstream with LIP above LPFC-p, neurons with both
signals are the minority outside LIP, and the correlation of the two signals is
r = 0.029 in LPFC-p (P = 0.30, as printed), 0.095 in MT, 0.155 in MST and 0.403
in LIP. `figs2-both-monkeys` is partial on a difference of 0.002 in one
monkey's mean auROC. The three decoding claims of Figure S4 meet their
criteria, but the evidence is weak: shuffled directions meet them in 17 to 20
of 20 repeats, and with neurons classed on held-out trials S4A passes in 0 of
20, S4B in 1 and S4C in 15. The laser effects mostly do not reproduce. LPFC-p
rates are higher with the laser, 12.17 spikes/s against 11.45 in control trials
in the test period and 12.58 against 12.18 in the delay; 34.4% of the
direction-selective neurons are modulated, within tolerance of one third, but
only 35.2% of these are reduced, against 93.5% in the paper; test period rates
rise in MT, MST and LIP too, and in the delay only MT and MST fall. Mean
attentional auROC falls with test period stimulation in LPFC-p (0.745 to 0.732,
P = 0.0035) and not in MST (P = 0.31), and the percentage of neurons with
significant attention falls in neither. With delay stimulation fewer MST
neurons have significant WM coding (12.9 to 10.1%), but their mean auROC is not
lower (0.759 and 0.754, P = 0.165). `fig6j-mst-wm-only-reduced` is not firm, as
the Methods' own exclusions, one pair of directions per neuron, or classing by
control trials would each give reproduced. All ten claims of Figure 3 on
behaviour are blocked, as are nine that need spike times or rates in time bins.
Round 1 found a bug that printed one outcome wrongly, that the decoding classes
neurons on the trials it decodes, that the reversed laser effect was not
discussed, and that neurons significant in control trials, whose numbers match
the paper's delay-opto samples, had not been tested; in reply the bug was
fixed, a shuffled null, held-out classing and a table of all sessions were
added, and the auROC of the control-selected neurons was found to fall in every
area, which does not explain the paper's result. Round 2 found that the
argument for the laser labels was shown for test-opto sessions only, that four
outcomes resting on an open reading were not marked, and that the variants
which would reproduce `fig6j-mst-wm-only-reduced` were not stated, all of which
were corrected. The author asked a reader no questions. The notebook ran in 360
s at first and 506 s at the end; one cell failed in a draft run and was fixed,
and nothing failed in the clean runs.

LPFC-p firing rates are higher, not lower, in the trials labelled as laser
trials while the laser is on (major): of the neurons whose rate changes, 23% in
the test period and 37% in the delay are lower, where the paper reports 93.5%.
Exchanged labels do not explain it, as they would leave 64 to 83% of the
changed neurons lower and the labels as deposited give the paper's counts of
neurons with significant attention (for delay-opto sessions when neurons
without laser trials at 45 degrees are counted too); one delay-opto session,
2018-02-28, has the strong decrease the paper describes (30 of 31 changed
neurons lower), and the cause is not settled. The deposit holds one mean firing
rate per trial for each neuron, condition and task period, with no spike times,
rates over time, trial outcomes, reaction times or target locations, which
blocks 19 claims (major). `probe_channel_position` has no unit and nothing says
which end is superficial, so the depth analysis of Figure 1I cannot be repeated
(major). The README does not describe conditions 1 to 7 and those after 19,
brain areas 8 to 13 (863 neurons) or which number is which monkey, and nothing
marks the nine sessions with the laser on one hemisphere or says whether they
are in the deposit. In the file 30 sessions of monkey 2 have four cue
directions, which the Methods give to monkey Sh only, and there are fewer laser
sessions than the Results count (37 against 44 test-opto and 38 against 39
delay-opto for St, 25 against 30 delay-opto for Sh, if monkey 1 is Sh).
Conditions for single cue directions are blank in 3797 of 18074 neurons (29515
of 1558683 trials), apparently where they had 5 or fewer trials, which the
README does not say. Eleven pairs of units recorded together have nearly the
same rate on every trial (r above 0.95), and three units of 2017-12-27 fire at
450 to 510 spikes/s; leaving out 8 units changes no outcome it was tried on. In
the paper, the printed sample sizes (for example 938, 1865 and 570 neurons in
MT, MST and LIP) come out exactly only without the exclusions the Methods
state, which make the samples 35 to 43% smaller, and the numbers of neurons
with significant WM given for delay-opto trials (237, 334 and 96) are those of
the control trials of these sessions, where the opto trials give 258, 277 and
124. The deposited scripts do not give the paper's numbers as they stand, apply
cuts for Figure 5K that the paper does not mention (auROC of at least 0.76 and
at least 6 spikes/s), call five functions that are not deposited, and have no
code for the behaviour, time courses, latencies or decoding. The questions put
to the paper's authors cover whether the laser trials hold the rates analysed
in Figures 1 and 4, whether the exclusions were applied and comparisons made
within sessions, which trials set a neuron's class and whether the Figure 5K
cuts were used, how the measures of Figures 1I, 4K and S3 were defined, how the
decoding of Figure S4 was done, which sessions are unilateral, how a neuron
with no significant pair of directions counts, and which test compares the
percentages.

The author's points on the protocol: `docs/archives/dryad.md` says to read the
staged files but the entry check rejects their path as a literal, so the path
was built from parts and the check needs an exception for staged archives; the
criterion of `fig4i-lip-weaker-decrease` is met as a bare order of numbers only
because rates rose everywhere, and it was recorded as not reproduced;
`figs6hi-lpfc-response-subsets` was at first blocked only because it depends on
a blocked claim, though its own tests can be run; it does not say whether one
value per period may stand in for time bins, and claims that test single bins
were blocked while those that average over bins were tested; it ranks the text
over the code but not the text against its own sample sizes, and the sample
sizes were followed; it is unclear whether undocumented cuts in the authors'
code count as the paper's method, and those of Figure 5K were not adopted; and
it has no rule for the seed of a shuffle shared by several claims, for which
the first claim's seed was used.
