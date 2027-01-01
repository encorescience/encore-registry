# martinez-saito-2019, Martinez-Saito et al. 2019

Eighteen claims reproduced on the dataset, four partially and six not
reproduced, and none blocked; the four claims that also use other inputs
(`with_inputs`) are counted apart, with `dl-simulation-resembles-human-bids` and
`fig5b-region-by-signal` reproduced, `fig2b-dl-learns-faster` partially
reproduced and `prerecorded-buyers-indistinguishable` blocked as
`methods_underspecified`, as the paper names no measure or test. Five outcomes
rest on an assumption: `lottery-no-market-difference`,
`fig4a-other-market-contrasts-null` and `fig5b-region-by-signal`, on atlas
labels in place of the paper's regions and masks, `bms-dl-over-rl`, on those and
on an approximation of SPM's log evidence, and `fig4b-pbv-ppc`, on an EPI
readout time of -30 ms. One is marked seed sensitive. The first verification
round agreed with 30 of the 32 outcomes; the author took its other two,
`reaction-times-similar` from reproduced to not reproduced and
`fig4a-ppc-not-value` from partially reproduced to reproduced. The second agreed
with 31 and held that `fig4b-pbv-ppc` was reproduced by the letter of its
criterion; the author proposed that change, and a third round reviewed that one
claim and agreed. It pins version 1.0.4. The paper, Martinez-Saito, Konovalov,
Piradov, Shestakova, Gutkin and Klucharev, "Action in auctions: neural and
computational mechanisms of bidding behaviour" (Eur J Neurosci 50, 3327), scans
27 buyers with fMRI in double auctions with seller competition (SC), no
competition (NC) or buyer competition (BC), and reports that directional
learning (DL) fits their bids better than reinforcement learning (RL), that
parietal cortex responds to competition and to the preferred bid, and that the
striatum carries both a binary directional signal (DS) and a pseudo reward
prediction error. The claims were written from the version of record, its
peer-review file and the authors' code, without the figure images; the code
holds the learning models but nothing for the fMRI. Every claim but the blocked
one could be tested, though for BC minus NC `fig4a-ppc-not-value` had no effect
to retain. The behaviour and the models reproduce closely: bids change by
-0.0263 MU per trial in SC and 0.0848 in BC, all six BICs of Table 1 come within
0.2 with 29 subjects, and market discrimination correlates with profit at r =
0.524, p = 0.0035. The bids fix the learning rate only loosely, and the lowest
BIC found is at 0.585, just above the limit of 0.583. `dl-compliance-rate`
misses one lower bound by 0.05 points (71.71% against 71.76%), most of it owed
to a likely misprint in the paper. `reaction-times-similar` fails because the
criterion takes the CHOICE stage (3.81, 3.76 and 4.49 s), while the authors'
`rt` column, from the lottery screen, gives the paper's means. The simulated DL
agent earns less than the RL one (2.943 against 3.095 per trial), and the
likeness of its bids to the human ones is fragile. In the images both putamina
follow DS at FWE 0.05 (T 8.09 and 7.72), only with DS taken as accepted against
rejected, but the caudate does not, nor the accumbens the pseudo-RPE. Superior
parietal cortex shows SC minus NC with 5 voxels and no extent threshold, and BC
minus NC not at all (largest T 1.61). `fig4b-pbv-ppc` rests on one voxel (T
3.56, threshold 3.43), about 35 mm from the paper's peak and with the sign
opposite to Table 2, which the record calls close to no evidence. The prefrontal
effect of market discrimination is not found, with a largest T of 3.38 against
3.45 once the pooled pseudo-RPE modulator is dropped, and of the two claims on
the next bid the one after acceptance rests on 2 voxels and the one after
rejection fails. SPM12 needs MATLAB, so its steps were rebuilt in Python, and
the result was not compared with SPM12's own output. Round 1 asked for onsets
one volume early, the missing models of the prefrontal claim, the effect of the
approximated evidence and a report of the boxcar results, which the paper says
add nothing and which here do; all were added, and the clock check it prompted
exposed the critical finding below. With onsets one volume early the striatal
effects fall below threshold, but visual cortex fits the unshifted times. Round
2 found that the text described another fit (learning rate 0.529) than the one
printed (0.545), because the fit depended on the processor's linear-algebra
kernels, which are now fixed, and that the seed check varied nothing, so it was
replaced by one over learning rates of 0.50 to 0.61, in which every imaging
outcome holds. One question went to a reader in
`questions/martinez-saito-2019.yaml`, where reaction time starts. In the
author's run the behaviour notebook took 82 s and the imaging notebook 20 min
with four processes; one full run failed on a syntax error in a figure title,
which was fixed and everything re-run.

In the three sessions of 30 May 2015 (sub-20, sub-21 and sub-22) the event files
run on another clock than the images (critical): the scanner pulses come every
2.2773 s, against 2.2800 s in the other 26 sessions and a RepetitionTime of 2.28
s, so events taken as given are 3.5 to 3.6 s early by the end of the run, if the
rate of the 90 logged pulses holds. Nothing in the files mentions it, and they
cannot say which clock was off; with the log's own times only `fig4b-pbv-ppc`
would change. The merged BOLD files carry a wrong affine in all 29 subjects,
which moves the brain 117 to 168 mm from where the single volumes in
`sourcedata` place it (major). The merged file of sub-01 is cut short, with 189
of its 1231 volumes readable (major), and volume 5 of that run is missing there
and in `sourcedata`, which puts the merged file one TR early against the events
from then on (major). The event files name no market, stage, bid or outcome, and
their onsets count from the start of the experiment, 7.3 to 47.2 s before the
first volume (major). The sidecars lack slice timing, phase-encoding direction
and readout time, so field-map correction needs an assumption (major). The `rt`
column of the authors' table has no definition and includes the lottery and the
jitter, a median 7.0 s more than the CHOICE stage (major). The paper's
behavioural counts come from 47 subjects and the dataset holds 29, the last 29
of the table in the code repository (major). The other findings on the data are
minor: the authors' table has no data dictionary and codes lost lotteries of
opponents as a price of 100; `participants.tsv` has a malformed row for sub-13
and lists 8 men among the 27 subjects kept, where the Methods say nine; and it
holds the full date of birth of all 29 subjects, which the owner may want to
remove. In the paper, 1133/1421 (79.73%) compliant trials after an acceptance
should likely read 1133/1521 (74.49%), the subjects are 27, 29 or 47 depending
on the passage, and the data are said to be in OpenNeuro ds001966. The printed
delta rule differs from the code's and gives a learning rate of 0 when fitted.
Table 1 compares densities for DL with probabilities for RL; on one scale the
best DL model still wins (188.4), but the naive one (212.7) is worse than every
RL model (204.1 to 207.9). The committed simulation script uses other agents
than those of Table 1 and another rule for accepting BC bids. Seven questions
are put to the paper's authors: which definition of DS was used, what the
readout time and phase-encoding direction were, whether reaction time counts
from the lottery screen, whether the masks can be shared and what the ANOVA's
error term and the evidence summary were, which test compared the prerecorded
buyers, how the expected reward was regressed out and what the outcome
modulators attached to, and how the regions of interest were defined.

The author's points on the protocol: step 1.6 takes the outcome that all
readings give, but most criteria say "under one reading", and the criteria were
followed; it does not say whether the five-seed rule reaches claims that only
use a fitted model, and the first-level models were re-run for all five seeds;
`not_runnable` could have applied to every imaging claim, as SPM12 needs MATLAB,
and the steps were rebuilt in Python and listed as a deviation; it covers
blocked dependencies but not a claim that depends on an effect that was not
found, as `fig4a-ppc-not-value` does; the severity scale has no place for
privacy problems, and the birth dates were rated minor; it is unclear whether a
problem visible only in another file is critical or major, and major was used;
and any edit to the entry, even to the README, forces a new run of 20 minutes,
so a small error in the README's memory figure was left.
