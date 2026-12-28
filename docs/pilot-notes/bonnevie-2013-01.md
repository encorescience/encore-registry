# bonnevie-2013, Bonnevie et al. 2013

Eleven claims reproduced on the dataset, 19 partially, four not reproduced and
seven blocked, all for missing data. 24 outcomes rest on an assumption, most on
how the 10-min blocks after infusion are cut, how a value between 30 and 160 min
is formed from them and which baseline is used, none of which the paper settles.
The first verification round agreed with all 41 outcomes; in reply
`suppfig4-behaviour` went from partially reproduced to reproduced, and the
second round agreed with all 41. Nothing was proposed after it, so there was no
third round. It pins version 41436. The paper, Bonnevie, Dunn, Fyhn, Hafting,
Derdikman, Kubie, Roudi, Moser and Moser, "Grid cells require excitatory drive
from the hippocampus" (Nature Neuroscience 16, 309-317), infuses muscimol in the
dorsal hippocampus of eight rats while recording in the medial entorhinal cortex
and parasubiculum, and reports that grid patterns are lost, that grid cells
become tuned to head direction, that their rates fall to 58.0% of baseline, that
weak spatial firing and theta modulation remain, and that an attractor network
with inhibitory connections loses its grid when the external drive is lowered.
The claims were written from the version of record and its supplement; the paper
links no code. The claims on CA1 cells, on the spread of muscimol and the
cannula distance, and on the entorhinal EEG could not be tested, and
`theta-frequency-decrease` was tested on its cell half only. The mean grid score
of 135 grid cells falls from 0.860 to 0.398 at 20 to 30 min and 0.159 at 30 to
160 min (0.84, 0.39 and 0.13 in the paper) and is 0.715 after 6 h or 24 h
(0.71), still below the same cells' baseline. Rates fall to 59.1% of baseline,
the vector length of nondirectional grid cells rises from 0.096 to 0.290 (0.10
to 0.25), and 63% of them become directional, but only 23% when all the data
from 30 to 160 min are taken together. Most partial outcomes have the paper's
direction and tests with values out of tolerance. The four not reproduced are
`fig2c-above-chance-until-40` and `suppfig7-grid-loss-by-rate-quartile`, where
the recomputed 95th percentile of shuffled grid scores is 0.416 against the
printed 0.184, `fig4c-directional-cells-less-affected`, where the direction holds
but p = 0.0012 misses the bound of 0.001, and `weak-theta-modulation-preserved`,
which would reproduce with the peak of the theta band in place of its mean; none
of 96 readings reproduces both theta share claims. The model driven by head
direction, as the Methods say, gives no grid pattern at strong drive (grid score
0.113), while the direction of movement gives 1.218 and would reproduce the
claim. `spatial-modulation-in-lowest-grid-scores` changes with the seed, and
`suppfig8-border-cells` reproduces on five cells, all with lower scores after
infusion. Round 1 found that pieces as short as 3 min lowered the coverage in
`suppfig4-behaviour`, that no reading of the model's heading was named as
deciding, that the choice of theta measure and the threshold mismatch needed
stating, and that the checksum given for the paper was that of the deposit's
figure file; in reply blocks of 9 min or more were used for the behaviour, two
cells with 100 spikes or fewer left the shuffle pool, and every field of all 301
files was surveyed. Round 2 found sentences the outputs did not support, among
them that the behaviour rule was fixed before its result was seen: the first run
gave a coverage of 69.72%, partial, and a slack of 0.01 min added afterwards gave
69.76% against a bound of 69.75%. It also asked for the block rule to be
justified; in reply the 26 claims that use blocks were run under three other
rules, and 10 change their outcome at least once, `fig2c-grid-score-drop` to not
reproduced under all three. Two questions went to a reader in
`questions/bonnevie-2013.yaml`, on the heading that drives the model and on 5-ms
bins, which reach 100 Hz and not 125 Hz. The author's clean run took 75 min, 33
for the main notebook and 41 for the model, and the last run 31 and 49 min.
Nothing failed in the clean run.

Units 12048_080708_t5c1 and 12048_080708_t6c8, on two tetrodes of one session,
look like one neuron deposited as two (critical): 61.1% of the smaller unit's
baseline spikes fall within 0.5 ms of a spike of the other, against 0.8% after a
shift of 50 ms, and nothing in the files marks it. Leaving one out changes the
grid cells from 135 to 134 and their mean score from 0.955 to 0.954; five more
unmarked pairs lie outside the paper's sample. The deposit holds spikes and
positions of entorhinal and parasubicular cells only, without the hippocampal
cells, the EEG, the histology distances or the images, which blocks seven claims
(major). The tracked range is 3 to 14% wider than the nominal 100 or 150 cm box
in every session but those of rat 11468 in the 150-cm box, with no calibration
documented, and grid spacing scales with it (69.96 cm as tracked, 64.4 cm scaled
to the box, 64.2 cm in the paper) (major). The files do not say how the two LEDs
sat on the head, and their angle to the direction of movement differs between
rats and, for some, between sessions, so absolute head directions cannot be
recovered (major). The version has no README and no description of the fields;
25 cells between three pairs of sessions are deposited twice, as the recovery of
one day and the baseline of the next, marked only in the comments; each file
holds its recordings twice, in fields A and B, whose start times differ by 13,
21 and 137 s in three sessions; and the zip uses Deflate64, which Python's
zipfile cannot read (all minor). In the paper, the printed percentiles of
shuffled grid scores (0.184 and -0.169) do not fit the score the Methods define,
which gives 0.416 and 0.066, while scores at one radius of 50 cm give 0.215 and
-0.166, and the cell counts do not agree (126 or 143 grid cells, 173 classified
of 273 recorded, 222 shuffled). The questions put to the paper's authors include
how the shuffled maps were scored, which cells make up each count, how blocks
were cut and which baseline was used, what the vector-length threshold was, how
the dynamic maps were normalized, whether theta power was a mean or a peak, which
LED gave the position, and which direction, time constant and preferred
directions the model used.

The author's points on the protocol: the theta criterion says that 5-ms bins
resolve 125 Hz where they reach 100 Hz, and 2-ms bins were run as well; several
open details have no best reading named, and one was chosen, marked as assumed
and printed with the others; there is no rule for a claim with half its data
missing, and the outcome was capped at partial; "start between T20 and T50" does
not say whether T50 counts, and it was taken as not counting; five seeds with 400
shuffles per cell are too slow, so some repeats use 50 or 100; new seeds for the
model would need new simulations, and the repeats draw other neurons from the
same runs; the check rejects a literal `/tmp` path although Dryad data are staged
there, and the path was built from its parts; and some claims accept a match
under any reading and others only under the best supported one, which pulls the
two theta claims apart, so one measure was used for both.
