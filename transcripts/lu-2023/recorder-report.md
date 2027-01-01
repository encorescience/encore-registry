I wrote both files and changed nothing else. The brief points to `targets/dandisets.json` for the dataset entry, but ds002718 is listed in `targets/openneuro.json`. Its `catalystneuro` field there is empty, so the notes have no conversion sentence.

`docs/pilot-notes/lu-2023-01.md`:

# lu-2023, Lu et al. 2023

Seven claims reproduced on the dataset, six partially and none not reproduced;
none is blocked. The nine claims that also use the VGG-Face network
(`with_inputs`) are counted apart, with two reproduced, five partially and two
not reproduced, and `layer2-pca-307`, which uses no EEG (`data: elsewhere`), is
not reproduced. Seventeen of the 23 outcomes rest on an assumption and three are
marked seed sensitive. Both verification rounds agreed with all 23 outcomes as
they stood; after the first the author changed three from partially reproduced to
reproduced, the second agreed with these, and nothing was proposed after it, so
there was no third round. It pins version 1.1.0. The paper, Lu and Ku, "Bridging
the gap between EEG and DCNNs reveals a fatigue mechanism of facial repetition
suppression" (iScience 26, doi:10.1016/j.isci.2023.108501), decodes new,
immediately repeated and delayed presentations of familiar, unfamiliar and
scrambled faces from the EEG of 18 participants, compares the EEG with VGG-Face
activations modified by a Fatigue or a Sharpening model, and reports that
repetition suppression weakens with delay and that fatigue is its more likely
mechanism. The claims were written from the full text, the supplement, Figures
1, 2 and 4 and the authors' code. Every claim could be tested, but the scripts
that extract and modify the network's activations are not deposited, so the
Figure 4 claims rest on a network that is not shown to be the paper's. New
against immediate is the most strongly decoded pair for all three face types,
and new against delayed has 13 significant bins of 75 against 64 for familiar
faces, 0 against 66 for unfamiliar and 0 against 49 for scrambled ones. The six
partial outcomes of Figure 2 have windows that overlap the paper's with at least
one edge out of tolerance; familiar faces, new against delayed, are decoded from
660 to 920 ms where the paper's last interval ends at 1160 ms. Familiar faces
show the largest differences by number of significant cells, but by mean accuracy
in only one of three pairs. The three changed outcomes come from the band-pass
filter, which the Methods do not describe: round 1 suspected slow drift, and the
authors' deposited epochs match a filter that keeps nothing outside 0.1 to 30 Hz
(epoch means correlate at 0.953 to 0.997) and not EEGLAB's default (0.605 to
0.966), which the claims file names and the first version used. The choice was
made on the signals but not blind to the outcomes, as round 1 had already shown
two of the three as reproduced on those epochs, and the record says so; with the
default filter all three are partially reproduced. VGG-Face layer 2 gives 214
components against 307, or 286 if the nodes are standardised, which the Methods
do not mention. Fatigue has significant similarity with the EEG in 8 layers and
159 bins and Sharpening in 5 layers and 40 bins, so the paper's conclusion holds
on these counts but not for the pattern of Figure 4A: 124 of the 159 bins lie
before 500 ms, layer 16 is significant from 120 to 460 ms where the paper has
200 to 1320 ms, layers 6 and 8 are significant where the paper shows nothing,
and Sharpening is significant in layers 8 to 16 where the paper has one short
interval in layer 8. With activations taken before the ReLU the conclusion is
not reproduced, and weak Sharpening at layer 16 depends on the ranking of
negative activations and on how the untrained network is set up. Round 1 also
found that the cluster test is liberal, that undefined results were read as not
reproduced and that the decoding is biased below chance; in reply the usual
cluster test was carried through for every claim but `layer2-pca-307`, and with
the adopted readings it changes no outcome. Round 2 found sentences the outputs
did not support and that the record did not say the filter choice was not blind,
which were corrected, and all seven snapshots were then checked. The author
asked a reader no questions. The first full run failed because OSF refused it
with error 429 after hundreds of small requests, and the reader now sends about
20. The final run took 57 minutes at first, and the two notebooks 20 and 49
minutes at the end, on another machine, where the ICA differs slightly and a few
edges moved by one bin with no outcome changed.

In snapshots 1.0.2 to 1.0.5, `electrodes.tsv` gives channel positions for
sub-008 and sub-014 that are rotated by 90 degrees against those of the other 16
participants, up to 12 and 13 cm from the positions in the `.set` files (major);
no README or change log before 1.1.0 names them, and 1.1.0 corrected them. The
other findings on the data are minor. The README of 1.1.0 warns that the
locations in the `.set` files of these two subjects are wrong, but in 1.1.0 the
two sources agree within 0.005 cm, so the warning does not apply. Snapshot 1.1.0
has no `participants.tsv` or `participants.json`, so age and gender must be
taken from an older snapshot. The events dictionary describes a column `value`
that the tables call `trial_value`, gives the onset in milliseconds where the
values are seconds, and does not describe duration, sample or response_time,
which hold no value in any participant. Every participant has 882 to 889 trials
where the paper says 900, with 11 to 18 images shown once and 60 to 84 trials
per repeat condition where the paper says 75, and the authors' own epochs have
the same counts. In the paper's code and deposit, the epochs show no sign of the
ICA the Methods describe: they equal the recordings after a band-pass filter
alone, with a correlation above 0.999 from 1 to 28 Hz, and keep their full rank
of 70. The cluster test the code calls keeps the observed clusters fixed in
every permutation, which the Methods do not say, and finds a cluster in 13.3% of
300 draws without an effect, against 6.3% for the usual test. The Methods state
100 decoding iterations and 5000 permutations and no smoothing, where the
scripts use 10 and 1000 and smooth over 5 x 5 bins. The scripts for Figure 4A
use a t-test per bin without cluster correction where the legend names a cluster
test, and their deposited output is not the published figure. The decoding splits
trials without balancing the conditions, so shuffled labels give a mean accuracy
of 0.473 to 0.489 and not 0.5, which makes the tests conservative. In the paper,
the text ends the decoding of new against immediate scrambled faces at 1500 ms
and Figure 2A at about 1060 ms, Equation 1 and the section on the modified RDMs
give alpha and beta opposite meanings, and ranking layer 16 by value, as
Equation 1 does, gives the Sharpening RDMs blocks that Figure S3 does not show.
The questions put to the paper's authors are whether ICA was applied to the data
behind the figures and by what rule, which filter was applied, which iterations,
permutations and smoothing are behind the published figures, which port of
VGG-Face and image preparation were used and whether the nodes were
standardised, how the untrained network was set up, whether layers 2 to 14 were
taken after the ReLU and all nodes or only active ones counted, how layer 16 was
ranked, which values the Fatigue parameters had, and which test and data made
Figure 4A.

The author's points on the protocol: the entry check rejects any image reader,
though here the images are stimuli, and their bitmap bytes were decoded with
numpy; one seed per claim does not say what to do when claims share a costly
step, and the seed of the first claim that needs it was used; the rule against
downloading files to disk does not say whether temporary caches are allowed
during development, and some were kept in the temporary directory; the 60 minute
limit needed two notebooks, which repeats the preprocessing; the claims file
places the images on OSF, but the dataset holds them and they were read from
there; the claims file's rule for time windows takes the last significant bin,
so a stray late interval moves the offset, and it was followed with the result
for overlapping intervals also shown; `measured` needs one value per expected
value, which is impossible when a window has no interval, and it was left out
for `fig4a-fatigue-layers-10-12`; and any edit to the entry, even to its README,
forces a full rerun, so the conclusions were written before the final run and
then checked against it.

`summaries/lu-2023-01.md`:

The paper's main EEG findings on facial repetition suppression hold up in this data, while its network findings hold only in part. New and immediately repeated faces were the easiest to tell apart, and the effect weakened with delay for familiar, unfamiliar and scrambled faces, though several time windows differed from the paper's. The Fatigue model matched the EEG better than the Sharpening model, with significant similarity in 8 layers against 5. The layers and times of that match differed from the paper's, and the finding that Sharpening shows almost no similarity did not reproduce. The most likely reason is that the network used here differs from the paper's, whose scripts for modifying it are not deposited.
