I've written both files and changed nothing else.

- **CatalystNeuro sentence:** I left it out because `ds005594` has no entry in `targets/dandisets.json`. It is an OpenNeuro dataset, listed in `targets/openneuro.json` without a `catalystneuro` field.
- **Unconfirmed results:** the values from the paper's own font appear in no executed output. The notes describe those ten proposals but don't give their numbers.

`docs/pilot-notes/taylor-2025-01.md`:

# taylor-2025, Taylor et al. 2025

Thirteen claims reproduced on the dataset, four partially and six not
reproduced, and none blocked; the ten claims that also use other inputs or no
EEG (`with_inputs`) are counted apart, with four reproduced, one partially, one
not reproduced and four blocked. Twenty-four outcomes rest on an assumption, in
all but one of them that Arimo, an open font made lighter to match the ink of
Supplementary Figure 8, stands in for the paper's Arial Light, which is not in
the dataset. The first two verification rounds each agreed with all 33
outcomes, but seven changed between them, when the author took a closer
stand-in font and aligned the letters at 250 pixels as round 1 asked. After
round 2 the author proposed ten further changes, and a third round agreed with
none: they came from a run in which the authors' GIN repository served the real
font and the network RDMs, and the server refused the re-execution (HTTP 403),
so no executed output shows them. The verifier called this a lack of evidence,
not evidence that the changes are wrong; the verified outcomes stand and the
ten proposals stay in the record. It pins version 1.0.3. The paper, Taylor,
Sinn, Iaia and Fiebach, "Beyond Letters: Optimal Transport as a Model for
Sub-Letter Orthographic Processing" (Neurobiology of Language,
doi:10.1162/nol.a.19), compares the EEG responses of 15 participants to 30
German letters with two measures of letter shape, and reports that Wasserstein
distance predicts the neural dissimilarities at 150 to 225 ms better than
Jaccard distance, and about as well as the best layers of ResNet-50 and
CORnet-Z. The claims were written from the published article, its supplement
and the authors' code, which was read but not run. The three claims on Figure 8
are blocked because the RDMs of the six networks are only on the GIN server,
and `supp-g-ann-letter-accuracy` because the trained networks were not found
anywhere. The Wasserstein correlation reproduces (median 0.036 against 0.035,
Bayes factor 508), but its advantage over Jaccard distance in the planned window
does not: the Jaccard median is 0.040 against 0.014, and the Bayes factors for
the difference are 0.54 against 23.37. The Methods concatenate the samples of
the window and the code, as the claims file describes it, averages them; with
averaging the Bayes factors are 34 with the main font and 8.1 to 1,332 with four
others. The font matters too, as the main stand-in is the only one of five that
puts Jaccard above Wasserstein distance with concatenated samples. The time
course reproduces better, with peaks of 0.156 at 100 ms and 0.1205 at 110 ms,
the second only 0.0005 inside its limit, and an advantage of Wasserstein
distance that is largest at 140 ms. `fig7-wasserstein-outperforms-jaccard` holds
in 10 of 16 pairs over both windows but in 4 of 8 in the planned one, and
`fig7-invariance-no-gain-poi` fails because one Jaccard variant lies about 0.006
above the default. `preprocessing-epochs-kept` fails on a mean of 8.67 excluded
epochs against 7.47. Round 1 found the font weak, the letters drawn too small
for the Wasserstein distance and the marginal outcomes untested; in reply four
other fonts, more seeds and a partial look at Figure 8 with two public networks
were added. Round 2 found sentences the outputs did not support, among them
some that blamed the paper's text and code where the font alone could explain a
failure, which were corrected. The author asked a reader no questions. The
first clean run took 57.9 minutes and the three notebooks of the first revision
35, 28 and 45 minutes; two development runs failed, one killed for memory and
one hung for 40 minutes, and in the second revision the full run did not fit the
2-hour limit of one command, so its four notebooks were run separately.

The snapshot holds no stimulus images and no font file, only each letter's
identity and the font names, and no electrode positions, so no comparison with
letter shape can be made from the dataset alone as the paper made it (major).
The other findings on the data are minor. The README says that the join of
sub-01's two recordings is marked with a boundary event, but neither events.tsv
nor the .vmrk file has one; 869 of 918 trials are present, with 82 in block 10
and 1 in block 11, so block numbers around the join are not reliable. Rows of
type "BAD incorrect" repeat the stimulus, accuracy and block of the trial they
follow, so selecting by stimulus counts these letter trials twice (25 rows in 11
recordings), and events.json does not describe the type. The 28 targets without
a response have accuracy 0 where events.json says n/a. In the paper's code, the
averaging over time departs from the Methods, and the noise ceiling, which uses
no model and no font, points to it as the source of the printed numbers: 0.094
to 0.302 with averaging and 0.235 to 0.387 with concatenation, against about
0.085 to 0.297 in Figure 4. Two further findings on the code are not confirmed
by an executed output: four letters (the sharp s and the three umlauts) may be
mislabelled in the authors' neural RDMs, which would concern 110 of the 435
pairs, and the stored Jaccard distances with translation may compare letters in
two different fonts. In the paper, the largest number of excluded epochs, 43,
equals the letter trials missing from sub-01's recording, while the stated rule
on key presses gives 45. The questions put to the paper's authors are whether
the averaging was intended and the Methods should say so, whether letter trials
with a key press were excluded, how the ERPs after the two ICA filters were
judged "almost identical", whether the letter images, model RDMs and network
RDMs can be deposited with the dataset, whether the labels of the four letters
can be confirmed, and whether the variants of Figure 7 used Arial Light for both
letters.

The author's points on the protocol: no block reason fits data that are public
but refused to automated clients, and `not_runnable` was used at first for
Figure 8; five seeds for every random result are not affordable for ICA, and one
extra seed was run for the 32-component fits only; running every reading for
every claim was too costly, and the second response rule was at first run only
for the epoch count, the exclusions and Figure 4; the criterion of
`fig5b-partial-peaks` defines no partial outcome, and the protocol's general
definition was used; the README sits in the entry directory and lists outcomes,
so it was written from development results before the clean run; and the default
run limit is 60 minutes where the protocol allows 80 for the verifier, and 75
was passed.

`summaries/taylor-2025-01.md`:

The paper's main findings hold up only in part in this data. Wasserstein distance, a measure of how far one letter's ink must move to form another, did predict differences between the EEG responses to letters, with an early peak near 100 ms. Its advantage over simple pixel overlap (Jaccard distance) did not reproduce in the planned 150 to 225 ms window (Bayes factor 0.54 against 23.37), most likely because the paper's code averages time samples that its Methods say are concatenated. In the time course, that advantage did appear, mostly before and at the start of the window. The comparison with neural networks could not be tested, because the authors' server refused access to the network data.
