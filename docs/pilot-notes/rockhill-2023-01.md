# rockhill-2023, Rockhill et al. 2023

Twenty-four claims reproduced on the dataset, nine partially and two not
reproduced; none is blocked. Ten outcomes rest on an assumption, mostly a
threshold or measure for a comparison the paper makes by eye, and ten are marked
seed sensitive. The first verification round agreed with 34 of the 35 outcomes
and did not accept `too_large` as the reason for blocking
`pca-optimal-components`; the author ran the search, which gave not reproduced.
The second round agreed with 33 and would have rated `pca-optimal-components`
and `fig11-cue-locked-more-smeared` reproduced; the author kept both, as not
reproduced and partially reproduced, with the disagreement recorded, and there
was no third round. It pins version 1.0.2. The paper, "Stereo-EEG recordings
extend known distributions of canonical movement-related oscillations" (J.
Neural Eng., doi:10.1088/1741-2552/acae0a), classifies sEEG spectrograms of
movement against the inter-trial interval, contact by contact, in eight epilepsy
patients who answered arrow cues with a key press, and maps where the beta,
alpha, gamma and delta changes behind the classification lie. The claims were
written from the full text and the authors' code, without the figures. Every
claim could be tested, though the code's choice between several anatomical
labels could not be run, as the template brain is not in the dataset. Mean
accuracy is 0.616 for movement and 0.507 for the null over 925 contacts (p =
3e-142), and it is highest in sensorimotor contacts (0.812, from 12 contacts in
three patients), then frontal (0.644) and temporal ones (0.590). Beta falls
before the keypress, beta and gamma rise after it, delta rises, and
pre-movement alpha rises in about as many contacts as it falls. The share of
significant contacts is 37.2% (344 of 925) against 41.5%, two contacts short of
the tolerance, and 42.3% on the trials the code keeps. The SVM and cluster maps
correlate at 0.829, 0.658 and 0.535, short of the 0.9 assumed for "almost
exact". In the CSP decoding four patients have a beta cell and five an alpha
cell where the paper has five and four, under an assumed threshold of 0.75. The
gamma increase is more frontal than the beta decrease but not less temporal, and
the contacts without a label are 41 or 43 against 48, where the lower bound is
43.2. The component search peaks at 58 components, outside the 45 to 55 allowed,
on a curve within 0.01 of its highest value from 14 to 130, and the cue-locked
map is wider by one of two measures only, close to a tie. In reply to round 1
the PCA was changed from exact components to the randomized solver the claims
file names, which moved `fig8-svm-clusters-agree` from not reproduced to
partially reproduced and `fig11-cue-locked-more-smeared` from reproduced to
partially reproduced. Round 2 found conclusions that quoted numbers from another
execution, because linear-algebra rounding differs between processors; the
kernels were then fixed, everything was run again and no outcome changed. The
author asked a reader no questions at first, and four were added to
`questions/rockhill-2023.yaml` in the two revisions. The first full run was
stopped at a two-hour limit, as the notebooks loaded numpy before its threads
were limited, and the component search was cut off and left out until round 1.
The full run took 110 min after round 1 and 94 min after round 2, and after each
the conclusion of `bipolar_reference.ipynb` was corrected by hand.

In the behavioral table of Subject 1 the column `correct` is 1 when the right
arrow key was pressed and 0 when the left one was, whatever the arrow, so none
of the 137 left trials answered with the right key in time is marked correct
(major); `keypressed` and `left_or_right` show the error. In the other seven
patients late presses count as wrong, which the description does not say. Trials
without a key press have a response time of 0 (1, 12, 8, 7 and 72 trials in
Subjects 2, 5, 9, 10 and 11), and 27 of them have a `Response` event at the
sample of the Go Cue, so averages and epochs include them unless they are
removed (major); trials with a wrong key are not marked in `events.tsv`, and the
last 72 trials of Subject 11 have no key recorded and no reason given. The other
findings on the data are minor. The authors' stored results were made with 46
principal components and hold 978 contacts, where the paper states 50 and 979.
Channels typed SEEG and marked good have no entry in the electrode files (LOFC10
of Subject 1; C127 and C128 of Subjects 5, 9 and 10), and LAH10 of Subject 10, a
bad channel, is listed without coordinates. The reference, the power line
frequency, the manufacturer and the filters are n/a for all eight recordings. In
the paper's code, trials with a wrong key or no key are not excluded, though the
Methods say they were, and the Events Used of Table 1 equal the number of trials
with photodiode timing in all eight patients, 4 to 23 per patient too many by
the Methods' own rule. In the paper, the mean response time of 0.595 s for
Subject 11 is over 225 rows, 72 of them with a response time of 0, where the 153
trials with a key give 0.875 s; Subject 5 has 12 missed trials and 291 events
used of 300; and 979 contacts, 977 degrees of freedom and 924 for the same test
are not explained, where the code leaves out 53 of 978 contacts as
epileptogenic, which the paper does not mention. The questions put to the
paper's authors are by what rule a CSP band was important or a patient not
classified effectively, and which patients are meant for beta and alpha; what
was meant by the comparisons made by eye, and what the numbers were with a
bipolar reference; which trials entered the classification, whether the key was
to be pressed within the cue period and whether the null threshold of the SVM
coefficients was taken per time-frequency point or over all points; and whether
the 50 components come from another run than the stored search, whose maximum is
at 46.

The author's points on the protocol: it wants one seed per claim, but one set of
maps serves about 25 claims, and the seeds were shared and this was stated; the
claims file makes the paper's own split (`random_state=99`) the main one, which
is not a claim seed, and it was used as seed 0 with claim seeds for the other
four; it does not cover authors' stored results in the dataset, which were used
for comparison only; where the Methods and the code differ on the trials, the
Methods were followed and the code's trials run as a variant; a wrong column
that another column contradicts could be critical or major, and major was
chosen; near misses such as 43 against 43.2 and 0.498 against 0.5 have no rule,
and the criteria were applied as written; no block reason means that time ran
out, and `too_large` was used; and `entry.py run` stops any single cell after
3600 s, which the protocol does not mention.
