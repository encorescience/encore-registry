# robinson-2025, Robinson et al. 2025

Thirty claims reproduced on the dataset, two partially and two not reproduced,
and none blocked; the 11 claims that also use the paper's behavioral judgments
(`with_inputs`) and the four on those judgments alone (`data: elsewhere`) are
counted apart, and all 15 reproduced. The judgments come from the paper's
GitHub repository (commit bf4b5d6), as the OSF page the paper names holds only
the stimuli and the preprint. Fifteen outcomes rest on an assumption, among
them that the Methods' split halves come before the code's, that the 48 word
repeats are a simple random draw and that the commonality regression uses the
group mean dissimilarity matrix (RDM). Thirteen are marked seed sensitive. The
first verification round agreed with 41 of the 49 outcomes and gave the other
eight, where two readings of the method disagree, as partially reproduced; the
author kept all eight and stated the rule behind each. The second round agreed
with all 49, and nothing was proposed after it, so there was no third round.
It pins version 1.0.1. The paper, Robinson, Grootswagers, Shatek, Behrmann and
Carlson, "Dynamics of visual object coding within and across the hemispheres:
Objects in the periphery" (Science Advances 11, eadq0889), records EEG from 20
adults who see images and words at 5 Hz in one or both visual fields, and
reports that decoding is stronger and earlier over the contralateral
hemisphere, stronger over the right hemisphere and weaker when a second
stimulus is shown, that the contralateral hemisphere leads the ipsilateral one
by 14 to 38 ms with single stimuli, that the ipsilateral hemisphere holds no
unique information, and that both hemispheres reflect behavior. The claims
were written from the version of record, its supplement and the linked code;
the images of the final Figures 5D and 8C were not available, so those claims
rest on the legends and the Results. Every claim could be tested. With single
stimuli the contralateral peaks are 53.48% (left) and 55.11% (right) against
53.39 and 54.98% in the paper, with onsets of 78 ms in both hemispheres. The
advantage of the right hemisphere is sustained for contralateral stimuli, and
for ipsilateral ones it passes only the pointwise rule, with no effect in one
of five draws. `fig3a-dual-left-hemisphere` is partial because the ipsilateral
peak of 51.03% is 0.01 above its limit and the onset is 117 ms against a limit
of 108.9, and `figs7s8-faces-words-right-numerically-stronger` because words
peak at 51.39% on the right and 51.56% on the left, though three of five draws
reproduce it. `fig5d-single-delay-asymmetry` and
`figs10-objects-only-asymmetry` are not reproduced, and both rest on how the
sequences are halved: with odd and even sequence numbers, as the Methods say,
no delay has a Bayes factor (BF) above 3, while with the code's halves the
second would reproduce and the first has BF > 10 at 22 to 34 ms, or at 13 to
15 and 17 to 39 ms when all 96 word repeats are kept as in the code. The rule
for the halves was set after both sets of results had been seen; it turns two
claims against the paper and four in its favor. Three claims,
`fig4-interference-after-150ms`, `table1-dual-peak-times` and
`table1-onsets-contra-before-ipsi`, reproduce in the deciding draw and are
partial in most of the others. Two more are weak: the concept task's stronger
support in the ipsilateral hemisphere changes order between draws, and its
unique contralateral variance rests on 6 time points with labels permuted, or
63 with cells permuted. Round 1 found that keeping all 96 word repeats tracks
Table 1 more closely than the draws of 48, that no rule was stated for
disagreeing halves, that the header was wrong about which claim's seed is used
and that noise lowers the common share of variance per participant; in reply
the rule was stated, the noise was subtracted in a variant and the data checks
were extended to all 20 participants. Round 2 found seven wrong or overstated
sentences and a list of draw-dependent outcomes that followed no single rule,
which was cut from 16 to 13; numbers it took for stale differ by at most 7
between machines and are now rounded. The author asked a reader no questions.
The notebook ran in 2693 s and 2699 s at first, 43.5 minutes after round 1 and
33 minutes at the end, though the copy read in round 2 took 69 minutes, over
the 60-minute target. During development the author saved files to the
temporary directory against the instruction, among them the authors' code
archive, since deleted, whose derived results were not opened.

The findings on the data are all minor. In the events.tsv files of all 20
participants `istarget` is blank on every trial with a target (203 to 224
trials each), where the sidecar says it gives the side; the events.csv files
beside them, which .bidsignore hides from BIDS tools, have the values. The
duration column is 100, in milliseconds, where BIDS defines it in seconds. The
names of 12 of the 24 word codes end in _it, for italic, but the paper reports
that the italics were not applied, so codes 24 and 25, 26 and 27 and so on are
the same stimulus, which neither the README nor the sidecar says; the sidecar
also describes condition only as "1, 2 or 3" and does not say that in the
single peripheral condition each sequencenumber covers two sequences with the
sides mirrored. The data are otherwise consistent, and the preprocessed files
match the raw recordings in the three stretches of 40 s compared, on every
channel that was not interpolated. The paper and its code differ in two places
that matter. The Methods analyze 48 of the 96 repeats of each word, drawn at
random, while the code keeps all 96; with all 96 the eight onsets of Table 1
are recovered within 1 ms and the eight peak accuracies within 0.12 points,
where draws of 48 miss an onset by up to 9 to 59 ms, which suggests, and does
not prove, that the published figures come from the code. The Methods' halves
are odd or even sequences with sixfold cross-validation, while the code takes
alternate sequences in order of presentation, which with single stimuli gives
7 to 11 folds and puts 2 to 10 of the 12 sequence numbers in both halves. The
commonality analysis of Figure 8C is in neither the Methods nor the code; with
regression per participant the concept task has unique variance in the
ipsilateral hemisphere too, and the common share is larger there in three of
five draws. The code's Bayes factor for the image minus concept difference of
Figure 8B is computed on the undifferenced correlations, so it does not test
the difference, which supports the text when tested. Two of the 21
concept-task files stop after 2 and 3 trials, the Results count 18 nonface
objects where the supplement has 20, and the supplement calls its larger
clusters 12 electrodes and lists 13. The questions put to the paper's authors
are whether 48 or 96 word repeats gave the published figures and how any draw
was made, how the halves of Figure 5 were formed, which regression unit,
permutation and RDMs the commonality analysis used, which Bayes factor rule
backs the statements that one time course is above another, and what counts as
the highest correlations in Figure 5B and whether the right hemisphere
advantage in the Discussion concerns contralateral stimuli.

The author's points on the protocol: seeds are defined per claim though many
claims share one costly decoding, and the seed of the first claim using each
family of draws was taken; it is unclear whether `seed_sensitive` covers only
the adopted reading or all of them; there is no rule for adopting a reading
after results are seen, or for a code variant that recovers the published
result when the Methods do not; the order of Methods before code is written
for readers' claims and reaches the author only by reference; nothing says
whether to start from the raw data or the authors' derivatives, and the
derivatives were used and checked against the raw data; `measured` cannot
express that no such value exists, which Figure 5D needs; the README is part
of the run hash, so a wording fix forces a full 45 minute rerun; `entry.py
lock` adds `python` to `entry.yaml`, and regenerating that file drops the line
without warning; a claim of absence counts as reproduced even when the effect
it is contrasted with is also absent, as with dual stimuli in Figure 5D; and a
tolerance of 0.09 points makes the ipsilateral peak of Figure 3A miss by 0.01
points, which was applied as written.
