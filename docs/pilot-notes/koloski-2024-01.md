# koloski-2024, Koloski et al. 2024

Seventeen claims reproduced on the dataset, seven partially, five not reproduced
and four blocked, all four for missing data; the two link claims the author
added are counted apart, with `event-code-link` reproduced (200 of 205 sessions)
and `channel-site-link` partially reproduced, as the signals support the
grouping of the frontal channels but cannot confirm any one name. Eight outcomes
rest on an assumption: the Results' gamma bands (`fig2b-trial-type-effect`,
`fig2b-gamma-generic-increase`), free trials only (`fig2c-delay-by-trial-type`),
Bonferroni correction within a delay (`fig2c-lofc-crossover`), no upper bound on
the discount rate (`exponential-model-best`, `fig4a-parameter-recovery` and
`fig4b-posterior-predictive`, the last also seed-sensitive) and a slope per rat
(`fig5b-every-subject-positive`). The first verification round agreed with 32 of
the 35 outcomes and gave `fig2b-trial-type-effect` as reproduced where the
record had not reproduced, and `fig2b-gamma-generic-increase` and
`fig5b-every-subject-positive` as partially reproduced where it had reproduced;
the author took all three. The second round agreed with all 35, and nothing was
proposed after it, so there was no third round. It pins version 0.240731.1609.
The paper, Koloski et al., "Cortico-striatal beta oscillations as a
reward-related signal" (doi:10.3758/s13415-024-01208-6), records LFP at 12 sites
in 12 male rats choosing between a small reward and a large one delayed by 0.5
to 20 s, and reports that beta power in lateral orbitofrontal cortex (lOFC) at
reward is higher for large rewards, falls with their delay and follows the
subjective value of an exponential discounting model, that beta connectivity
goes with large-reward choice, and that 20 Hz stimulation raises that choice in
six other rats. The claims were written from the version of record without its
figures or supplement; the paper's code was read, but it lacks the computational
model, the SPSS models and the stimulation analysis. The four stimulation claims
of Figure 6 are blocked, as those sessions are not in the dandiset. The four
behavioral claims reproduce, with large choices falling from 83.4% at 0.5 s to
23.7% at 20 s (paper 86.5% and 22.0%). Beta is the only band that differs
between rewards at equal delays, but by 2.11 against the paper's 5.19 +/- 1.78,
so `fig2b-beta-large-greater` is partial. lOFC beta at the large reward falls
from 4.18 at short delays to 0.97 at long, and all 12 electrodes show the
crossover; in lOFC all five signs match, but the difference is significant only
at 0.5 and 10 s. The delay main effect just passes (p = 0.0488), and would miss
with the trials of the paper's code (p = 0.0667). The slope of lOFC beta on
subjective value is 0.106 (paper 0.11) with one value per rat and delay; 9 of 11
rats have a positive slope, ALM is significant where the paper has it as the one
exception, and the value model is best but accounts for at most 39.3% of the
variance against 93.69%. Beta connectivity is positive in all 66 pairs at 0.5 s
and in none at 20 s, but its relation to choice is not reproduced: 6 pairs are
significant against 25, three of them negative, and none includes nucleus
accumbens. The linear discounting model has the lowest AIC with no bound on its
rate, where its value falls as low as -371,864; with the rate at or below 1/20
the paper's order returns, a bound the paper does not state and that was found
only after the result was known. With every rate at or below 1 and the rats' own
values, `fig4a-parameter-recovery` would be partially reproduced. Round 1 found
that bound, that recovery had been run only without one, that three outcomes
turned on which reading was used with no rule stated, and that the power measure
grows with the number of trials averaged; in reply the rule was stated, after
the results were seen, and the missing analyses were run. With equal numbers of
trials for both choices the beta difference at 0.5 s falls from 2.11 to 0.23 (p
= 0.60) and the slope on value from 0.142 to 0.049 per session, while the delay
by trial type interaction over the 12 electrodes remains; the outcomes follow
the paper's method and did not change. Round 2 found sentences the outputs did
not support, among them that no outcome changes without R222 and R223, which
were corrected. With only the 95 of 142 recordings whose clock a second check
confirms, `fig2b-trial-type-effect` (p = 0.107) and `fig2c-lofc-crossover` would
not be reproduced. The author's clean run took 11.4 minutes, 8.5 of them
streaming LFP, and the revised notebook ran in 566 s and then 497 s. No notebook
cell failed in the clean run; earlier script errors were fixed before it.

The LFP and the events do not share a clock in some recordings, and the files do
not mark it (critical): the LFP has a start time and a rate of 1000 Hz but no
timestamps, and samples were lost during recording. 48 of 157 recordings with
LFP and events have a length that is not a multiple of 300 samples, and in 35 of
these the events run more than 5 s past the end of the LFP. The activity after
port entries gives a shift of 9 to 1418 s in 18 recordings, 15 of them confirmed
by a second measure, and in 13 more no clock could be established, so they were
left out. The LFP's 35 columns have no description, electrodes table, channel
names or locations, so the paper's 12 sites can be named only from channel
numbers in its code (major). Two sessions, sub-222_ses-20201203 and
sub-226_ses-20201216, do not look like the discounting task, and nothing in the
files sets them apart (major). The 12 rats have 61 different `subject_id`
values, as many carry a session suffix (major). R136 has no LFP in any of its 19
files and R142 has it in 6 of 20 (major). The dandiset holds 209 usable
sessions, 155 with LFP, where the paper reports 148 and 124, and neither the
files nor the paper say which were analyzed (major). Some recordings hold
stretches in which the median channel repeats one value, 79% of
sub-125_ses-20201016 (major). All 216 files are described as a "Probabilistic
reversal learning task", the event codes have no description, the LFP unit is
given as Hz where the values look like microvolts, four sessions are broken or
incomplete, and on forced trials the reward follows the response by a median of
0.044 s where the Methods say 500 ms (all minor). In the paper, t(34) = 2.14 for
the beta difference does not fit the printed p = 0.006, and in its code
`rewLExtraction_DD_v3.m` labels small choices the reverse of the Methods. Six
questions are put to the paper's authors: the gamma bands and random effects of
the first mixed model, the comparisons the Bonferroni correction covers, whether
slopes varied by rat in Figure 5B and what an observation was, how the AIC was
combined and the discounting parameters bounded and simulated, the period of the
z-score, and whether forced trials were left out and the second mixed model held
a session effect.

The author's points on the protocol: it does not say plainly whether the author
may add `data` and `depends_on` to existing claims; it does not say when the
criteria of link claims must be fixed, and these were written after the data
were seen; it gives no guidance for a name map the data can only partly support,
and `channel-site-link` was capped at partial; it has no rule for repairing a
clock before testing, and the repaired clock was used with the file's own as a
variant; for a paper whose Results and Methods disagree, the author section only
points to the reader's order of sources; it does not cover an outcome near a
threshold that three of four readings would reverse; it is unclear whether the
seed-sensitive flag applies when only a secondary reading changes, and it was
set; and the schema rejects `inferred` on link claims, which the protocol does
not mention.
