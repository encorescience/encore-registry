I've written the notes and the summary and changed no other file. Nothing is committed.

This dataset has no entry in `targets/dandisets.json`. It is listed in `targets/openneuro.json`, where the `catalystneuro` field is empty, so the notes leave out the conversion sentence. I also took the paper's title from that file.

**`docs/pilot-notes/holtze-2021-01.md`**

# holtze-2021, Holtze et al. 2021

Twenty-four claims reproduced on the dataset and one blocked,
`content-questionnaire`, for missing data; none is partially reproduced or not
reproduced. Two outcomes rest on an assumption: `fig4-ignored-peak`, that the
two EOG electrodes do not count when each hemisphere's channels are divided into
halves, and `figs2-increase-in-both-conditions`, that "an increase" means a
median change above zero. Both verification rounds agreed with all 25 outcomes,
and nothing was proposed after the second, so there was no third round. It pins
version 1.1.3; the paper cites 1.1.0, and every file analysed is the same in
both. The paper, Holtze, Jaeger, Debener, Adiloglu and Mirkovic, "Are They
Calling My Name? Attention Capture Is Reflected in the Neural Tracking of
Attended and Ignored Speech" (Frontiers in Neuroscience 15:643705), records EEG
from 21 analysed participants who attend to one of two concurrent narratives
while their first name occurs in the ignored one, and reports a P3 to the name,
an increase in the neural tracking of both the ignored and, against the authors'
hypothesis, the attended speech envelope after it, a correlation of the P3 with
both increases, and fewer detected names with a smaller and later P3 when the
name is less intelligible. All of these could be tested; the share of content
questions answered correctly (88.66%) could not. The claims were written from
the published article, its supplement and the authors' MATLAB code, which was
read for parameters. The ICA was not run again, as its components were chosen by
eye, and the deposited weights and rejected components were used. The name gives
a larger amplitude at Pz than the control words (Z = 3.68, paper 3.79) with a
grand-average latency of 760 ms, as in the paper; tracking rises after the name
for the ignored (Z = 3.67, as in the paper) and the attended envelope (Z = 2.73,
paper 2.69); and the P3 correlates with the two changes at r = 0.538 and 0.465
(paper 0.54 and 0.48). `fig3b-detected-names-p3-amplitude` is only just inside
the tolerance (rho = 0.404, paper 0.37), and the paper's "non-significant" does
not hold under the Methods' epoch rejection rule (p = 0.035), only under the
code's (p = 0.054). `fig4-ignored-peak` would be partially reproduced if the EOG
electrodes were counted and the middle channel put in the outer half, and its
peak at 50 ms is prominent only from 0 to 100 ms, as the function is slightly
higher at 400 ms. In `figs2-increase-in-both-conditions` the attended envelope
in the lower intelligibility condition does not increase significantly (p =
0.16). Round 1 found that these three limits had to be stated in the
conclusions, that the check of the 102 ms marker delay rested on the paper's own
latencies, and that the tracking tests had not been run with the envelope the
Methods describe; in reply the conclusions were changed, two checks of the delay
that use none of the paper's values, scalp maps and a variant with a 15 Hz
envelope were added, and the 0.60 correlation between two recordings was traced
to slow drift. Round 2 found sentences the outputs did not support, among them
that five outcomes would change with the 15 Hz envelope where six would, which
were corrected. The author asked a reader no questions. The clean run took about
2 minutes at first, streaming 6.7 GB at about 1.2 GB of memory in each of four
processes, and 290 s at the end; the first full run failed because OpenNeuro
returned a 500 error for the 1.1.0 README, and the second passed.

The deposited speech envelopes were not low-passed at 15 Hz before the
derivative, as the paper says (major): in all five blocks they follow the audio
of version 1.1.0 passed through the filter of order 4 in the paper's
`extract_envelope.m` (r = 0.95 to 0.98), which at 32 kHz passes 200 Hz with a
gain of 0.999, and not a 15 Hz low-pass (r = 0.13 to 0.16), and they keep 10 to
21% of their power above 50 Hz. The paper's tracking results follow the code,
and the outcomes here rest on the deposited envelopes, as the criteria say. With
a true 15 Hz low-pass, for which one filter length was tried as the Methods give
none, six outcomes would change: the ignored peak moves from 50 to 80 ms, the
increases of the two envelopes differ (p = 0.046), the correlation of the P3
with the attended change falls from 0.465 to 0.271 and with the ignored change
rises to 0.615, above the tolerance, the correlation of the two changes falls to
0.252, and the median attended change in the lower condition is -0.0003.
Tracking still exceeds the control, attended still exceeds ignored, and both
still rise after the name. Version 1.1.3 no longer holds the audio needed to
make the envelopes again. The answers to the content questionnaire are in no
file or column (major). The 14 files under `stimuli/` have no description, so
which envelope is the left or right narrative, what the fields of `name_quest`
mean and which participants the rows of `rand_array` are come from the paper's
code (major). The dataset does not say whether the 102 ms delay between EEG and
event markers is already corrected; the response at the vertex to the start of
the sound comes 113 to 124 ms after it in the five blocks, which shows that it
is. The boundary events were moved with the other events, so the EEG jumps 102
ms before the boundary event in 84 of 105 block starts, and a filter that stops
at the boundary events runs over the jump there; ending the filters at the joins
changes no outcome. The README says the name occurred 10 times in each block,
but block 1 has none, and `participants.json` describes the level incl as
excluded participants where it marks the 21 included ones. 2 of 36 gaps between
names in story 1 and 3 of 72 between control words are under the 30 s the paper
states, the shortest 23.2 s and 24.4 s (these four all minor). In the paper, the
Methods reject an epoch with more than two bad channels where the code rejects
it from two on, and the printed counts (16 epochs rejected, a single channel
interpolated in 15) are exactly those of the code's rule; and the code's Figure
3B plots the names detected in the higher intelligibility condition where the
Methods use the average of the two. Two questions are put to the paper's
authors: which channels they call fronto-central, and whether E02 is one, and
what the separate tests of each intelligibility condition gave.

The author's points on the protocol: it says to pin the version the paper cites
(1.1.0) where the prompt named 1.1.3, which was used; it does not say whether an
older version may be read for a check, and the audio of 1.1.0 was read and
listed under `inputs`; it has no route for a claims file header that repeats a
description in the paper which the files contradict, and a finding was recorded;
step 1.6 covers details the paper leaves open but not those a criterion leaves
open, such as how to split the channels, and they were treated the same way; it
does not say whether findings about the paper should name a notebook cell, and
one was named for each; and the archive guide says not to download whole files
where filtering needs the full recording, which was read into memory only.

**`summaries/holtze-2021-01.md`**

The paper's main findings hold up in this data. Hearing one's own name in the ignored narrative evoked a P3, and neural tracking of both the ignored and the attended speech increased afterwards, more so in participants with a larger P3. When the name was less intelligible, fewer names were detected and the P3 was smaller and later. The link between the P3 and attended-speech tracking depends on the deposited speech envelopes, which were not low-passed at 15 Hz as the paper describes; with such a filter it was no longer significant. How well participants answered questions about the attended narrative could not be tested, because their answers are not in the dataset.
