# balakrishnan-2025, Balakrishnan et al. 2025

Sixty claims reproduced on the dataset, 12 partially, five not reproduced and
one, `fig3g-trigeminal-projection`, blocked for missing data. 22 outcomes rest
on an assumption, 21 of them on a clustering cutoff of 0.71 where the Methods
print 0.5, and 17 are marked as depending on the seed. The first verification
round agreed with 77 of the 78 outcomes and gave `fig3hi-three-trigeminal-types`
as partially reproduced where the record had reproduced; the author kept it with
new runs at the code's cutoffs, and the second round then agreed. Eleven outcomes
changed after round 1, eight with a new selection of temperature neurons and
three on a rerun of the same code. The second round agreed with 77 and gave
`fig4c-decode-temperature` as not reproduced where the record had partially; the
author proposed that change and one of `fig4b-tg-novel-clustered` from partially
reproduced to reproduced, and a third round reviewed the two and agreed with
both. It pins the published version of each of the 14 dandisets, 0.250814.1908
to 0.250814.1917. The paper, Balakrishnan and Haesemeyer, "Behavioral and
circuit principles of temperature gradient navigation" (Current Biology), tracks
larval zebrafish in temperature gradients and at uniform temperatures, fits a
Markov model of persistent, reversal and general swim modes whose transitions
depend on the stimulus, and images the medulla and trigeminal ganglion, and
reports that hot avoidance follows largely from swim kinematics while cold
avoidance needs the modes, and that seven medulla response types predict the
model's transitions. The claims were written from the version of record, its
supplement and the four code repositories, without the images of the main
figures, so significance marks and KL values shown only there were not compared.
All 36 bout counts of Table S1 are within 10%, the largest deviation 1.06%, and
the gradient behavior mostly reproduces, with persistence longest in the cold
toward increasing temperatures (7.34 bouts) and reversals started more often in
worsening context on both sides of the preference. `fig1fg-occupancy` is partial
because a bin next to 28 °C reaches 0.219 of the peak against a fifth,
`fig2g-reversal-trends` because the fall is 2.5003-fold against a limit of 2.5,
and `figs1de-temperature-change-range` is not reproduced, with a 99th percentile
of 0.270 °C per bout and 1.320 °C/s against 0.2 and 1.0. The model was sampled
with an independence Metropolis sampler in place of Stan. With constant
transitions simulated fish accumulate in the cold (KL divergence 0.3132 against
0.2111 for a uniform distribution); stimulus control lowers it to 0.2400, still
above uniform under the claim's seed, though three of the four other seeds are
significantly below it, so `fig6c-stimulus-gives-cold-avoidance` is partial. The
gain in hot avoidance is significant under three of five seeds.
`fig5f-persistence-contrast` has the printed size with the direction reversed,
which points to a misprint. In the medulla the 0.71 cutoff gives seven clusters
and 0.5 gives five, but redraws of the neuron selection give 6, 5, 6 and 7, and
the steady cold type is not found, so the record calls the match weak evidence.
Temperature is decoded with a median R2 of 0.877 and 0.861 against more than 0.9,
which one of four redraws and the 0.5 cutoff pass; four of seven types are
predicted with a correlation of at least 0.795; 0.022 of clustered neurons are
linear against 10%; and the hot trigeminal type comes from 7 fish, not one,
which the missing ganglion mask may explain. The response types predict
persistence best (R2 0.8353 against 0.78), but no single split of the data gives
both `fig7a-general-least-predicted` and `fig7b-types-beat-stimulus`. Full fits
of the MINE network to all 68,873 neurons would take about 10 hours, so a ridge
score decides most neurons and the network only 3,329 near the cutoff. Round 1
found that this selection, then with 40-epoch fits, was the author's shortcut,
that the seven types were not stable, that one ganglion cutoff was never run and
that the decoding of temperature change and context passes only with a split
that leaks between neighbouring frames; in reply the borderline neurons got
full-length fits and the ganglion its own notebook. Round 2 found sentences the
outputs did not support, which were corrected, and that one hot cluster was read
as two different types, which led to the `fig4b-tg-novel-clustered` proposal. The
three outcomes that moved on a rerun probably did so because of the last digit of the
smoothing weights, which differs between processors, and the weights are now
computed the same way on each. The author asked a reader no questions. The
first full run took 58 minutes, 53 of them for imaging; in the third
revision the imaging notebook took 61.5 minutes and failed the 60-minute limit,
so the final run used a limit of 80.

One 28 °C recording in DANDI:000703 is deposited as two files with session dates
three months apart, 2023-06-15 and 2023-09-13, with the same tracks sample by
sample in both swim lanes, so the dataset holds 42 different fish, not 44, and
Table S1 counts the two twice (critical). Ten behavior files (20 fish) in eight
dandisets hold one extra frame, 180,001 in all, and the timestamp of a single
frame lies 6 to 56 days before its neighbours, which breaks an analysis that uses
the timestamps as they are (major). DANDI:001339 holds planes of 15 animals where
the paper reports 10 fish, with nothing saying which ten were used (major), and
lacks the anatomical mask of the ganglion, so the paper's 31 neurons per fish
cannot be repeated (46.9 without the mask, 32.7 with the code's stricter cutoff)
(major). In DANDI:001337 and DANDI:001339 `subject_id` names an imaging plane, not
an animal, giving 223 and 82 subjects for 13 and 15 animals, and the session
start dates are months after the experiment dates in the ids (major). The stacks
of photoactivated GFP behind Figure 3G are in no deposit the paper lists (major).
Five behavior files run 45 or 60 minutes where the Methods give 30, and two lanes
at 18 °C have no position for most frames; the imaging stimulus, described as
fixed, differs in timing between fish by up to 25 s; and the imaging files store
the start of stimulus and fluorescence as 0, while the stimulus lasts 1.1 to
11.7 s longer, so a constant offset cannot be excluded (all minor). In the paper,
the Results say predicted persistence in the cold is longer for cooling, against
Figure 2F, and the legends give 72 cold regime fish where Table S1 and the
recordings have 67 passing the filter. The Methods and code differ on where a
bout ends, and only the code's rule gives the totals of Table S1 to within one
bout; the Stan code also selects its data differently from the Methods and adds
priors the paper does not mention. Three questions are put to the paper's
authors: which cutoff clustered the neurons, which cutoffs selected temperature
neurons in the ganglion, and whether the KL divergence takes averaged fish or
pooled frames.

The author's points on the protocol: five seeds are not practical for expensive
fits, and the neuron selection was redrawn four times using the measured spread
between fits; some claims and intervals ran under one seed only, and some extra
seeds with fewer shuffles or training frames; for a full fit that takes too long
it offers only `too_large`, and a screen with a calibration was used; it does not
say how to weigh a claim of absence that depends on the seed; no rule covers
claims that depend on a type the paper names but the data do not yield; it is
unclear when to set `assumed` if the criterion itself allows several readings;
the handover removes result cells and summaries but leaves method notes, a few of
which mention results; and any late edit to a notebook's text forces a full
rerun.
