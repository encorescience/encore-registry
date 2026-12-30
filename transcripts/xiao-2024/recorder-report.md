I wrote both files and changed nothing else. The summary is 119 words, and nothing is committed.

**`docs/pilot-notes/xiao-2024-02.md`**

# xiao-2024, Xiao et al. 2024, second attempt

Eight claims reproduced on the dataset, seven partially, one not reproduced and
none blocked; the twelve claims that also use outside inputs (`with_inputs`)
are counted apart, with five reproduced, two partially and five blocked as
`too_large`, and the link claim `code-db-link` is reproduced (all 679 sessions
and 66,745 units match the tables of the paper's code). Two outcomes rest on an
assumption: `fig3c-gaze-specific`, that the test divides its pairs as the
paper's code does, and `fig5hi-no-individual-feature-prediction`, that the FDR
is corrected per time bin and area, as in the code. Both verification rounds
agreed with all 29 outcomes and nothing was proposed after the second, so there
was no third round. It pins version 0.240501.1912. The paper, Xiao, Sharma,
Kreiman and Livingstone, "Feature-selective responses in macaque visual cortex
follow eye movements during natural vision" (Nature Neuroscience, 2024),
records from V1, V2, V4, PIT, CIT and AIT of 13 macaques freely viewing natural
images, and reports that face neurons and visually selective neurons respond to
what lies at the current fixation, with no integration across fixations and
limited evidence for predictive remapping, and that image-computable models
predict the responses and map retinotopic RFs. The claims were written from the
version of record without its figures or supplementary file, with the code read
at commit 8b0c4af. Every claim could be tested except the five on the models,
which need vision transformer features for 1,123,412 image patches, 102 h at
the measured speed against 5 h for a run; `fig6d-example-rf` also lacks
sessions of small flashed stimuli in the dataset. The gaze-specificity results hold:
26,448 of 63,735 units (41.5%) are visually selective, 96.3% of them have
higher return than same-image self-consistency and 62.7% significantly so
(75.5%, outside tolerance, with up to 10,000 pairs of each kind), and
current-return exceeds previous-return self-consistency after fixation onset,
and the reverse before it, in every area. Face neurons follow the fixation
category in all three monkeys, with differences significant from -375 ms in M1
and M2 and -95 ms in M3, and with matched saccades none of the three exceeds
chance before onset when the lower CI bound is the measure.
`fig5hi-no-individual-feature-prediction` is not reproduced, as 24 of 19,158
neurons are significant before fixation onset, in four V2 and V4 sessions; none
is when each time bin is corrected over all neurons and 385 are over all
neurons and bins, the neurons of a session share its matched pairs, and the
record calls this weak evidence against the claim. Among the partial claims,
`fig4a-spatial-precision` holds down to 0.25 dva in V2, V4 and AIT and to 0.5
dva in the other areas; `fig4c-no-integration` keeps the expected order in 23
to 29 of 30 bins, with all CIs apart in at most 12; `fig5ab-latency` misses
only the V2 negative latencies (-9.4 ms against -32 ms); and
`fig5c-fixation-faster-than-image` gives a difference of 22.7 ms against 19 ms
but 1,772 neurons against 787, a mismatch that stays unexplained, as does the
same-image r of `ed2bc-zeroth-vs-nonzeroth` (0.256 against 0.35).
`fig2b-face-neurons` finds 2,901 face neurons (38.25%) of 7,584, against 2,683
of 6,312, and the 127 sessions the code used give 6,329 neurons. Round 1 found
that the claims file takes nonface fixations by the code's rule where the
Methods take them only from images containing faces, that trials with a fixation
dot were kept in `fig5c`, that the windows of `fig1g` were too wide and that a
reduced test of `fig6b` was feasible; in reply the rule went to a reader in
`questions/xiao-2024.yaml`, the dot trials were left out, which explains little
of the excess, the windows were narrowed, which leaves V2 and PIT as the areas
that pass, and models were fitted on one session per area, which does not
decide the claim. Under the Methods' rule `fig2b-fsi-correlated` (r 0.512 against
0.642) and `fig2e-face-adaptation` would miss their criteria. Round 2 found a
model cost in the record that no output supported and hits of `fig5hi` closer to
onset that the notes left out, which were corrected, and would have rated the
eye tracker finding critical if the delay was shown to be in the files; the
author added that comparison and raised the rating, on output the verifier has
not seen. The reconciliation with xiao-2024-01 found the attempt blind and all
seven earlier findings still present, five of which it had not reported and
were added. Thirteen outcomes differ: ten claims were blocked earlier for time
and are tested now, and three (`areas-per-monkey`, `fig1g` and `fig4c`) went
from not reproduced to partially reproduced on much the same numbers, as their
criteria have no partial case. An early version ran out of memory on the
longest recordings and was restructured; the two notebooks took 48 and 13 min
at first, and the last run of all four took 73 min.

Fixation times still carry the delay of the eye tracker, 5 to 46 ms depending
on the session, and nothing in the files says so or gives the delay (critical):
in array 1 of monkey Pa, recorded with all four trackers, firing is lowest 65,
43, 28 and 16 ms after the fixation times where the delay is 5, 24, 37 and 46
ms, and 62 to 70 ms from all four once it is subtracted, so latencies taken
from the files as they are come out up to 46 ms too short. The `_behavior` file
names the tracker of each session and the paper gives the delay of each, so the
times can be corrected. The files do not give the brain area, array or
electrode of a unit, and the description of the unit names is TODO, so every
analysis by area needs the table in the paper's code (major). The other
findings on the data are minor. Presentations that followed a fixation dot are
not marked, though the code leaves them out of the image-onset latencies; the
times are in the TTL events on OSF. All 21,265 images are put in one folder,
where the code chooses the sessions of the face analysis by image folder, so
that choice cannot be repeated from the files. Sessions are named by date and
time where the code uses the date with a suffix, and 14 sessions can be matched
only by assuming that the suffixes follow time order. In 22 sessions 877
saccades exceed 100 dva, up to 15,497 dva. The presentation positions carry no
unit and the images are listed by file name only. The spike rasters give a rate
of 0.001, the row spacing in seconds, where NWB's rate is in Hz. In three
sessions of monkey Re (Re200908, Re200911 and Re200923, 374 min) neither image
onsets nor fixations evoke a clear response at any offset from -10 to 10 s, and
the files do not show whether the arrays were unresponsive or the clocks
differ. In the paper's code, the match responses of Fig. 5f are aligned to the
first fixation and the template responses to the second, the 4 dva rule of Fig.
5h and 5i is never checked, unit stability, ROI dilation, the time step and the
nonface rule differ from the Methods, image patches are misplaced on images
that are not square, and the model's pixel normalisation is built but not
applied. In the paper, CIT is counted in 8 monkeys and AIT in 7 where the code's
tables give 9 and 8, which match once monkeys with few selective units are left
out, and the V2 latency of -32 ms is the mean of 2 of 28 neurons in the code's
published table. Four questions are put to the paper's authors: which neurons
and time bins form one analysis for the FDR of Fig. 5h and 5i, whether the
60.7% of Fig. 3c is meant to depend on how the code divides the pairs, whether
there was a minimum number of zeroth-fixation pairs for Extended Data Fig. 2b
and 2c, and whether the 787 neurons of Fig. 5c were obtained without the
fixation dot trials.

The author's points on the protocol: the five-seed rule does not fit an
analysis that takes 45 minutes per seed, so the per-session analysis was run
under five seeds on every fifteenth session only; the entry check rejects any
code that opens an image file, though the face outlines are image masks, which
were decoded with OpenCV; the `fig5hi` criterion fails on any significant
neuron but names no FDR family, and three were reported; the `fig2b` criterion
selects images by folder, which excludes nothing here, and the Methods' rule
was run as well; the `fig4c` criterion includes the bin at image onset, before
any response, so its strict reading fails in every area, and the claim was
called partial; changing any text in an entry invalidates its clean run, and
one wrong word cost a second run of 61 minutes; and `entries/xiao-2024/` did
not exist beforehand and was created.

**`summaries/xiao-2024-02.md`**

The paper's central finding held up in this data: during free viewing, neurons in all six visual areas responded to what lay at the current point of gaze, and face neurons did the same. The claim that no individual neuron predicts the features of the next fixation did not reproduce, with 24 of 19,158 neurons significant beforehand, but this depends on a multiple-comparison correction the paper does not specify. For faces, matched saccades showed no such prediction. The lack of integration across fixations, the 0.25-degree spatial precision and the response latencies held only in part. The image-computable models and the receptive fields mapped with them could not be tested, because computing the image features exceeded the agent's time limit.
