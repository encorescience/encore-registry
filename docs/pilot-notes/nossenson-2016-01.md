# nossenson-2016, Nossenson et al. 2016

Fifteen claims reproduced on the dataset, four partially, six not reproduced
and none blocked. Ten outcomes rest on an assumption, seven of them on the
Kalman gains of the model based detector, which were taken from the paper's
covariance model where the authors' code drops a term of it, and on this
attempt's own settings for the fit; the others are the 90% limit for a
Gaussian-like histogram, the reading of noise as the spread over responses
before onset, and file 5 as the recording meant for the effect of outliers. The
first verification round agreed with 23 of the 25 outcomes and gave
`fig9b-model-better-after-removal` and `gap-large-only-at-low-false-alarm` as
reproduced where the record had partially reproduced. The second round agreed
with 22 and gave those two and `model-better-in-19-of-20` as not reproduced;
the author took all three and proposed nothing further, so there was no third
round. CRCNS has no published version of bst-1, recorded as `unversioned`. The
paper, Nossenson, Magal and Messer, "Detection of stimuli from multi-neuron
activity: Empirical study and theoretical implications" (Neurocomputing), takes
20 multi-unit recordings from the inferior colliculus and pontine nucleus of 8
anesthetized rats during white noise stimuli, describes how the response
variance follows the stimulus, and compares a model based detector built from
Kalman filters with a simple energy detector. It reports that the model based
detector is better in 19 of 20 recordings once outliers are removed, mainly at
very low false alarm probabilities (PFA), and that the energy detector is close
to optimal above that and less affected by outliers. The claims were written
from the version of record and the supplement's text, which is reproduced in
the archive's documentation without its figures; the authors' detector code is
one of the dataset's files, and the author read it for details the paper leaves
open, among them the detector's register range and onset prior. All claims
could be tested. The variance peaks after onset and settles above its earlier
level in 20 of 20 recordings, but the undershoot after offset with a return is
in the data in only 12 of 20, so that claim and the model's fit to the variance
are partial. In file 15 the model based detector reaches 90% detection with no
false alarm among 998,873 stimulus-free samples (paper below 5E-6), and the
Ts/8 energy detector at a PFA of 0.0075 (paper 0.007); with the gains of the
authors' code the first would need 0.0014 and fail.
`fig7-energy-near-optimal-from-one-percent` is partial because the difference
at PFA 0.01 is 0.04399 over the whole recording and 0.04415 after the first 10
stimuli, on either side of the limit of 0.044. In file 5 the outliers cost the
model based detector up to 0.94 of detection probability and the energy
detectors 0.32, 0.58 and 0.19, though the median over the 19 recordings with
outliers does not agree. After outlier removal the model based detector is
better in at most 11 of 20 recordings, and its lead is larger at PFA 1.178E-4
than anywhere from 0.01 up in 10 of 20 (12 after the first 10 stimuli) where 19
are needed; with the code's gains that order holds in 16 of 17, files 10 to 12
being left out of that variant for computing time. In file 5 the detector finds
0.596 of the stimulus time at PFA 1.178E-4 against 0.955 in the paper, as 2105
of its 2125 false alarm samples at 90% detection are in two stretches that
begin 6 ms after removed outliers; setting 5 ms on each side to zero as well,
which the paper does not describe, gives 0.883, within tolerance. The count of
recordings with outliers is 19 against 13, and in recording 1 the curves cross
at 0.70 against 0.5. Round 1 found that the main runs used the code's gains
where the criterion asks for those of the fitted model, that file 20's
likelihood search had stopped at its first step and that six fits had stopped
at the cap of 150 iterations; in reply the paper's gains became the main
analysis for every claim and the search was replaced, which changed five
outcomes, among them `fig7a-model-detector-90-percent` to reproduced and
`fig9b-detection-at-low-false-alarm` to not reproduced. Round 2 found that the
text and the outputs came from different runs, as the likelihood has many local
maxima and the one reached depended on rounding, which differs between
processors; in reply each fit became the best of twelve starts with the
arithmetic pinned, though no run on a second machine was made, and restarts on
file 5 found fits 119 to 222 higher in log likelihood, four of the five, the
highest among them, reversing the order of Figure 9b. The highest maximum is
not shown to be found, and for files 2, 6, 8 and 19 the run that round 2 read
had reached fits 4 to 235 higher than the final ones. The author asked a reader
no questions. The notebook ran in 53 minutes at first, twice, as a wrong number
in one conclusion forced a full rerun, in 47 minutes after round 1 and in 50
minutes at the end.

The headers give the unit of every electrode channel as volt with scale 1, but
the values are 16 bit integers with a constant offset of up to 172 counts; the
conversion (10 V range, gain 10,000) is only in the authors' code, and the
traces of files 15 to 19 have an SD of 1400 to 1530 counts against 243 to 504
in the others, with nothing saying whether their gain was the same (major).
Nothing links the 20 recordings to the paper's 8 rats, and only five source
file names mention a rat number (files 10 to 12, 13 and 20), so results cannot
be broken down by animal (major). Files 7 to 12 hold one electrode channel and
files 13 and 14 hold three, where the documentation says that files 1 to 14
hold four; the finding was rated major and lowered to minor in round 2. The
documentation places the stimulus times in channel 2, titled Tone, but in files
1 to 9 they are in channel 9, titled CS, and in files 1 to 6 channel 2 is an
electrode channel. The recordings are sampled at 10 to 41.7 kHz, where the
paper says 15 kHz, and the headers give the right intervals. Supplement Table 1
lists file 20 as a tetrode recording, but the file has 8 electrode channels,
and its onset intervals are 2.45, 3.08 and 6.45 s where the table gives only
their mean, 5.2236 s (all minor). The authors' code differs from the paper: its
Kalman gains drop a term of the paper's covariance model, it removes outliers
beyond 5 SD of the steady response to the first 10 stimuli and not 6 SD, it
applies stop bands at 150, 250 and 350 Hz to file 20 only and not at 250 and
450 Hz to all, and its top script reads a csv file that is not in the archive
under that name. In the paper, the PFA of 0.035 given for Figure 8 is probably
a misprint for the code's 0.0035, the outlier of file 5 is placed at about 77.5
s and at 77.73 s where the file has it at 77.38 s, and the Methods give 60
stimuli per recording where files 1, 2, 9 and 20 have 56, 43, 47 and 144. Seven
questions are put to the paper's authors: which Kalman gains the detector
behind the figures used, over which PFA range and which part of each recording
the ROC curves were compared, how the noise level of Figure 6 was judged, by
what measure the histograms were judged Gaussian-like, how the 13 files with
outliers were identified, whether more than the samples beyond six SD was set
to zero around an outlier, and how the likelihood search was started and
stopped and what parameters it gave.

The author's points on the protocol: the authors' code is one of the dataset's
files, which the reader of the claims step may not open, so the claims file
leaves open details that the code settles; accepting any matching reading is
stated for reported numbers, while method details need agreement or an
assumption, and some choices are both; the precedence rule does not cover code
that conflicts with the paper's model but not its text; "better at every PFA"
has no tolerance, so reversals of 0.0003 count as failures; some criteria
define no partial outcome, and the general definition was used; the rule for
`measured` does not cover the case where no reading matches; pinning a
published version does not fit CRCNS, and `unversioned` was used with the MD5s
listed in the header; the ten-minute runtime target cannot be reached for this
detector; and any edit of the text forces a full rerun, 53 minutes for one
corrected number.
