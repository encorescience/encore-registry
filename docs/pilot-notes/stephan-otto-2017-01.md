# stephan-otto-2017, Stephan-Otto et al. 2017

Sixteen claims reproduced on the dataset, four partially and nine not
reproduced; one, `imagery-lower-than-norm`, is blocked for missing data, as the
scores of the 210 participants it compares with are a personal communication.
Thirteen outcomes rest on an assumption. Both verification rounds agreed with
all 30 outcomes and nothing was proposed after the second, so there was no
third round. It pins version 00001, the only snapshot. The paper, Stephan-Otto
et al., "Visual Imagery and False Memory for Pictures: A Functional Magnetic
Resonance Imaging Study in Healthy Participants" (PLoS ONE,
doi:10.1371/journal.pone.0169551), scans 26 healthy participants while they see
words with or without pictures and later recall which had a picture, and
reports that people with high visual imagery are slower when they falsely
remember pictures and activate the amygdala and other regions more at encoding,
and frontal and parietal regions more at recall, than people with low imagery.
The claims were written from the full text without the images of the two
supplementary figures; the paper links no code and leaves open, among others,
the event duration in the model, the auditory hallucination score used as a
covariate and the rule for matching a map to its regions. Every reading was
run, and where they differ the claims file lets impulse events, SRI24 space and
the sum of the two auditory scores decide. The scores and response times
reproduce: 25.38 pictures and 9.54 words of 45 remembered as pictures, false
memories slower than correct ones (1860 against 1576 ms), and marginal means of
2224 and 1596 ms for false memories in the high and low imagery groups. At
encoding all four regions of pictures over words are found, but words over
pictures fails (cluster FWE p = 0.367) and two of four clusters are found for
remembered words over remembered pictures; with events of 3.5 s in SRI24 space
both of these claims would be reproduced. At recall both caudates are found for
remembered pictures over remembered words, without the calcarine and lingual
cluster; over pictures remembered as words only the right caudate is, one
cluster of five, at p = 0.0495, and small choices move the count from none to
three. None of the five claims of more activation with high imagery reproduces.
Four of the nine failures, `table2-imagery-correct-none`,
`table2-imagery-wp-pp`, `encoding-delusion-none` and `table4-imagery-wp-ww`,
rest on the summed auditory score, which is very probably not the paper's: the
non-verbal score alone matches all 24 values of Table 5 to within 0.01, and
would make the first and third reproduced and the other two partial. With that
score and events of 3.5 s, all five regions of `table4-imagery-wp-ww` are found
by distance to the printed peaks, while no reading finds more than one of the
three regions of `table2-imagery-wp-ww`, the amygdala claim. The author asked a
reader in `questions/stephan-otto-2017.yaml` whether the non-verbal score
should decide; the answer was that the paper does not say and the claims stand,
so the outcomes under each score are shown side by side. SPM8 was replaced by a
Python port of its steps, and an EPI template in SRI24 space was made by
warping SPM8's. Round 1 found that the dependence on the score and the event
duration was understated, that the 4 s shift of the event times was weak at
recall and not explained by the volume counts, and that four pairs of left-out
recall runs were not run; in reply these were run, every image claim was shown
at shifts of -6 to 0 s, and the author found that the clock check had used
events of 3.5 s and not impulses as the text said. Round 2 listed ten sentences
that the outputs did not support or that left something out, all corrected,
among them that -4 s is not the best fit for the impulse model that decides,
and that eight outcomes differ at -3 s; the shift was kept, as changing it then
would have been choosing after seeing the outcomes. The first full run took 58
minutes because parallel processes competed for CPUs, and the second showed
small numerical drift between runs, whose fix changed `encoding-delusion-none`
from reproduced to not reproduced; the final clean run of the first draft took
16 minutes and the later ones 566 s and about 15 minutes. The home page of the
SRI24 atlas blocks scripts, so a public mirror was used.

The event times and the images do not share a clock (critical): with events of
3.5 s the contrast of pictures against words is strongest with the event times
4 s earlier than `events.tsv` gives them (mean T 6.52, against 3.32 as given,
higher in 26 of 26 participants), and so is the response to all trials at
recall (4.31 against 2.69, higher in 24 of 26). With impulses the best shift is
1 to 3 s, so the times are too late but the size of the offset, 1 to 4 s, is
not settled; nothing in the files mentions it, and with the times as given
pictures over words falls from four regions to one and both partial recall
results fall to none. The recall run of sub-02 has 242 volumes and stops before
7 of its 90 trials start, and the other runs have 267 or 265 volumes where the
paper's numbers leave 263, with no word on which were removed (major). The
paper left out one encoding run and two recall runs for machine errors, and the
dataset has all 52 runs and does not mark the three (major); the subgroup sizes
narrow them to sub-20 or sub-23 at encoding and to six pairs at recall, and
sub-23, sub-02 and sub-21 were assumed. The event files hold no response times,
encoding answers or stimulus names, and no file describes their labels; only
average response times per answer type are given, in `participants.tsv`
(major). The other findings on the data are minor. sub-13 has no false memory
but a false memory response time, equal to that of its correct rejections, and
sub-08 and sub-21 also have the same average for two answer types. Trials start
5.84 s apart on average, where the paper gives 6.68 s. The bold sidecar gives
an echo time of 0.40 s where the paper has 40 ms, and its multiband factor of 4
contradicts its 26 different slice times. The recall run of sub-11 has
unexplained steps of about 4% in the whole-head signal. In the paper, 90 trials
at a mean of 6.68 s take about 600 s while 270 volumes take 540 s; contrasts
with false memories can have at most 24 participants at encoding and 23 at
recall, as sub-13 has none, where Tables 1 and 3 give 25 and 24; and the left
medial superior frontal peak of Table 1 misses by 10.5 mm the affine transform
that fits the printed SRI24 and MNI pairs to a median of 0.7 mm, which suggests
a wrong sign or number. Five questions are put to the paper's authors: whether
events were modelled as impulses or with 3.5 s, which auditory score was the
covariate in the fMRI tests, which runs were left out, which template was used,
how SRI24 space was reached and at what voxel size, and whether the 270 volumes
include the seven discarded ones and from which volume the event times count.

The author's points on the protocol: it does not cover data that settle a
reading the claims file decides otherwise, and the file was followed with every
reading shown and a reader asked; it does not say when a claim of absence,
judged once, counts as assumed, and it was marked so where any reading gave a
different outcome; it says nothing on undocumented exclusions, and the runs
were inferred from the subgroup sizes, taken as an assumption and the
alternative run; it has no guidance for software that cannot be installed, such
as SPM8 under MATLAB, and a Python port was written and recorded as a
deviation; its seed rules cover random draws and not rounding, and the fits
were made stable across thread counts and the marginal results reported as
such; and reading files by `urls[0]` returned HTTP 500 for the dataset's
README, which was read with a matching hash from the snapshot address and the
GitHub mirror.
