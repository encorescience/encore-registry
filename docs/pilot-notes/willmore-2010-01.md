# willmore-2010, Willmore et al. 2010

Six claims reproduced on the dataset, eight partially, seven not reproduced and
twelve blocked, all twelve for missing data. All 21 tested outcomes rest on an
assumption, the first reading of each detail of the model fitting that the
paper leaves open, and eight of them change with which tenths of the data are
held back from fitting, over five random draws. The first verification round
agreed with 30 of the 33 outcomes and gave `jackknife-excitation-index` as not
reproduced where the record had blocked, and `fig4-subclusters` and
`fig7-suppression-by-subcluster` as partially reproduced where it had
reproduced; the author took all three, and also moved
`cluster-a-single-channel` from partially reproduced to not reproduced, as the
round had objected that the more favourable of its two readings was used. The
second round agreed with all 33, and nothing was proposed after it, so there
was no third round. CRCNS gives v2-1 no version, recorded as `unversioned`. The
paper, Willmore, Prenger and Gallant, "Neural Representation of Natural Images
in Visual Area V2" (Journal of Neuroscience 30(6):2102-2114), fits
spatiotemporal receptive fields (STRFs) in a wavelet basis to the responses of
46 V1 and 96 V2 neurons of awake macaques to rapid sequences of natural images,
and reports that about half of the V2 neurons resemble V1 neurons while the
other half have strong tuned suppression, that this is not an artifact of the
model, and that suppression makes neurons more selective. The claims were
written from the version of record as text, without its figures or displayed
equations, so the formula of the excitation index E is inferred from a legend;
the paper links no code. Every test uses the 96 V2 neurons alone, and the
twelve claims that compare V1 with V2 or need V1 neurons are blocked, among
them the stronger suppression in V2, the share of each area in the two clusters
and the greater selectivity of suppressed neurons. The median correlation
between predicted and actual responses is 0.324 against about 0.3, but the mean
proportion of explainable variance is 0.164 and the median 0.122 against the
paper's 0.30, so `strf-prediction-accuracy` is partial only if that number is
read as a correlation; the paper's formula (David and Gallant 2005) could not
be obtained. Over the 50 V2 neurons scored, no alternative model of Table 1
does better than the main one by more than 10%, and the linear model does
worst. The STRFs divide into two clusters (0 of 1000 reshuffles as large) of 13
and 83 neurons against the paper's 41 and 55, but the same test calls 38 of 40
samples from a single normal distribution two clusters, and ten of the 13
neurons of cluster A have STRFs of six or fewer weights, so it may not be the
paper's cluster A. Without V1, A is named by its higher E, so the stronger
suppression of cluster B (median E 0.31 against 1.00) is partly built in. The
V2 distribution of E is non-unimodal (p = 0.003), but not without the 12
neurons that have no suppressive weight (p = 0.907). Suppression lies mainly
inside the classical receptive field in 18 of 74 neurons, where the paper has
most, and the claims that cluster A is dominated by a single channel, that
cluster B has more suppressive than excitatory channels (26 of 83, or 52 of 83
under the other reading) and that suppression is diverse are not reproduced.
The jackknife mean of E in V2 is 0.35 to 0.41 against 0.25, outside the
tolerance, which decides `jackknife-excitation-index` without V1. The example
neuron of Figure 5b and the frequency pooling of Figure 10 are judged as
existence only. Round 1 also found that the bimodality comes from ties at E =
1, that the rules for the existence claims are easy to meet, and that E at the
peak latency was not run; in reply chance levels, simulations and the
peak-latency tests were added. Round 2 found sentences the outputs did not
support, among them that the difference between A and B is largely by
construction, which were corrected. The author first held back the last two
tenths and changed to a seeded draw after results had been seen, which the
record discloses. The notebook took about 44 minutes at first and 58 in the
first revision; in the second the first full reruns went over the 60-minute
limit, so the Table 1 models were moved to `alternative_models.ipynb`, and the
two notebooks ran in 46 and 27 minutes. That run was on another processor,
where rounding changed some numbers but no outcome.

The paper's 46 V1 neurons are not in the dataset: all 326 natural image runs
are from V2, and CRCNS pvc-4, to which the description points for V1 cells,
holds natural image runs of 23 V1 cells at 72 Hz with no repeated 600 image
set, so they are not the paper's sample (major). Of the 96 V2 neurons, 23 have
no 60 Hz validation run and 23 more have some validation images shown fewer
than 10 times, where the paper says all 600 were shown at least 10 times to
each neuron, so prediction scores can be computed for 50 neurons at most
(major). The other findings are minor. Nothing marks which of the 129 cells
with natural image runs are the paper's 96, though two rules from the Methods,
a new image in every 16.7 ms frame and patches of 2 to 4 CRF diameters, leave
exactly 96 neurons from three animals. For 73 of the 96 the files hold
responses to fewer than 8000 training images, the paper's minimum, down to 1693
for e0101. Three neurons (e0073, e0083 and r0318) were shown the same training
movie in two runs, which nothing in the summaries marks, so held-out parts of
the training data can share images with the rest. For 10 of the 73 neurons with
a validation run, one of the 600 validation images also occurs in the training
movie, where the paper says none does; leaving it out changes a neuron's
correlation by 0.004 at most. One 30 Hz movie of r0336 stops at the 2 GB limit,
32 frames and part of one short of the 32800 its header states, and a run of
e0119 has a CRF ratio of 0; neither is used. In the paper, the chi-square of
Figure 4 has n = 139 for 142 neurons, the text gives p < 0.01 for models of
which Table 1 prints one at p = 0.014, the Table 1 legend says seven other
models where the rows give nine, and ten lags of 16.7 ms end at 150 ms, not at
167.8 ms. Four groups of questions are put to the paper's authors: how the fits
were made (the reserved tenths, the stopping rule, one fit or a jackknife mean,
the lags and the resampling of images), whether explainable variance is a
squared correlation or a correlation and a mean or a median, what was
reshuffled in the cluster tests and how the classes were formed, and how the
measures of Figures 6f and 7, the channel counts and the diversity of
suppression were computed, with the filter sizes, the logistic fit and the
cells shown in Figures 5, 9 and 10.

The author's points on the protocol: it does not say how to judge a criterion
that covers two areas when one is absent, and partial was used when the V2 half
held, with claims that compare the areas blocked; seeds are set per claim but
all claims share the same fits, so the seed of `strf-prediction-accuracy` was
used; refitting every alternative model under five seeds would not fit in 60
minutes, so the two Table 1 claims rest on one draw; CRCNS has no versions, so
`unversioned` was recorded and the notebook prints the MD5 checksums;
`measured` cannot mark a missing value when only half the expected values can
be computed, and it was left out; and adopting the best supported reading is
hard to do neutrally once results are known, so each such outcome is marked
`assumed` with all readings shown.
