# burleigh-2023, Burleigh et al. 2023

Thirty-six claims reproduced on the dataset, four partially and three not
reproduced, and three blocked for missing data; the nine claims that also use
the right anterior insula map of Greening et al. (2022) (`with_inputs`) are
counted apart, with four reproduced and five not reproduced. Twenty-one
outcomes rest on an assumption, 13 of them the skin conductance (SCR) claims,
for which the paper names no filter. The first two verification rounds agreed
with all 55 outcomes as they stood; the author changed four SCR outcomes after
the first and proposed four more changes after the second, and a third round
reviewed those four and agreed. It pins version 1.0.4. The paper, "Fear in the
mind's eye: the neural correlates of differential fear acquisition to imagined
conditioned stimuli" (Social Cognitive and Affective Neuroscience,
doi:10.1093/scan/nsac063), pairs shock with viewing one Gabor patch in one
phase and with imagining another in a second phase, in 31 healthy adults in the
scanner, and reports that fear is acquired to imagined as to viewed stimuli in
self-report, SCR and right anterior insula activity, that it generalizes
between the two in self-report and insula activity but not in SCR, and that
classifiers in the insula and amygdala carry over between imagery and viewing.
The claims were written from the full text and the supplement, without the main
figures, and the paper links no code. The ratings, SCR, activation and
classifier claims could be tested, the last three in fewer people than in the
paper (21 to 23 of 27 for SCR, 24 to 28 of 31 for imaging); the conjunction of
imagery in the habituation runs and the two visual cortex claims that take
their region from it could not. All 21 claims on ratings reproduce, with the
paper's F and t values, once sub-05, sub-07, sub-19 and sub-28 are left out.
The paper does not name its four exclusions, and these are the only four whose
removal gives all 32 means and SDs of Supplementary Table S2, so the agreement
of the means is partly built in. In SCR the CS+ exceeds the CS- for imagined (p
= 0.012) and viewed stimuli (p = 0.0062), with the means within tolerance. The
absence of generalization from imagery to viewing is weak evidence (p = 0.078,
23 people), as the same filter run in both directions gives p = 0.040. The
partial SCR claims are the two on Bayes factors, whose sizes are outside
tolerance, and the larger response to the conditioned CS+ within each phase,
which holds in the visual phase (p = 0.0019) and not in the imagery phase (p =
0.072). The insula is active for the CS+ in both acquisition contrasts (224 and
133 voxels), but no voxel passes z = 2.3 for generalization in either direction
in the main model; with motion regressors, which the paper does not name, the
imagery-to-view contrast has a cluster of 154 voxels and would be reproduced.
The whole-brain map for viewing is partial, with two of five regions found, and
four of five with motion regressors. None of the five classifier results the
paper reports as above chance reproduces: in the insula 53.47% (P = 0.067) from
imagery to viewing and 52.08% (P = 0.20) the other way, and in the amygdala
50.35%, 50.45% and 48.56%. A classifier the paper reports at chance, from
imagery to viewing in the imagery phase, is above it here (53.87%, P = 0.022).
Round 1 found that the author's 1 Hz SCR filter had no source; it was replaced
by the 0.01 to 5 Hz band-pass of Burleigh et al. (2022). Round 2 found that the
direction of that filter decides four outcomes, and the author then read Bush
et al. (2018), which that paper cites, and proposed running it forwards only.
That source was read when the results of both directions were known, and the
third verifier could not rule out that the results prompted the search but
accepted the choice, as it has an outside source and is applied to all 13 SCR
claims. FSL cannot be installed in the locked environment and PyMVPA does not
build in a clean one, so their steps were written again in Python, and the
imaging steps were not compared with FSL. The author asked a reader no
questions. The notebook ran in 27 minutes at first and 29 at the end; in the
last revision the first full run failed after 25 minutes on a dropped network
connection, and retries were added to the downloads.

Two SCR files hold another run's recording (critical): sub-03 imagery run 2 is
identical to run 3 and sub-14 visual run 3 to run 4, and the recordings that
belong under those names were not found in the dataset. The acquisition events
of eight person-phases among the 31 people analysed are missing, as their files
hold the design of the habituation runs, which leaves 28 people in the imagery
phase, 26 in the visual phase and 24 in both (major). The 384 habituation BOLD
runs have no events files of their own, so those of 28 of 31 people in the
imagery phase and 26 of 31 in the visual phase cannot be analysed, which blocks
three claims (major). In the visual phase the trial codes give two viewed and
four imagined CS- trials per run, where the paper says four viewed and two
imagined, and the occipital response fits the codes (major). Four SCR files
hold several runs one after another, with the named run last, so an analysis
that starts at the top reads the wrong run or no signal (major). SCR files are
missing for sub-28, 30, 31 and 32 and for sub-25 imagery run 1, and 31 of the
32 T1 images cannot be downloaded, as the version the snapshot points to
returns 404 (both major). The other findings on the data are minor. The SCR
sidecar calls six columns unused, but four of them are triggers, which agree
with the events files in all 3636 trials compared. The SCR files hold the
unfiltered signal with scanner noise, which the sidecar does not say, and the
paper's peak measure on the signal as stored follows the noise (r = 0.99 across
people). The BOLD files have 36 slices (38 in one person) and 112 or 76 volumes
per run, where the paper says 76 slices and 109 or 73 volumes, and no slice
order or times are given, so slice-timing correction cannot be repeated. In
`participants.tsv` a phase label is garbled, two ages are missing and the
youngest person is 17, where the paper says 18 to 33, and the README describes
shock and orientation columns that the events files do not have. In the paper,
the text says no other effect on fear was significant where Table S3 has a main
effect of percept (p = 0.005), the direction of one difference in imagery
effort is the reverse of Table S2, and two effect sizes do not follow from
their t values. The questions put to the paper's authors are whether and how
the SCR was filtered, and in which direction; whether motion parameters,
temporal derivatives or volume censoring were in the first-level models; what
duration the events were given; how the trial estimates were normalized, in
which space the voxels were taken and which signal ranked the amygdala voxels;
which four people were left out; whether the doubled CS- trials of the visual
phase were viewed or imagined; and where the right anterior insula mask is.

The author's points on the protocol: it says to pin the version the paper
cites, but 1.0.0 lacks the ratings, so 1.0.4 was pinned and the differences
shown; it does not say whether a claim of absence is marked `assumed` when
readings disagree, and the main model decided and the claims were marked; it
does not cover a main reading that proves unusable, as the unfiltered SCR did,
and the filtered signal was used with every SCR outcome marked; it has no rule
for identifying left-out people from a published table, which was recorded as a
deviation; it does not say when rewriting a method is acceptable in place of
`not_runnable` if the software cannot be locked; it does not cover inputs
without a DOI or commit, such as the NeuroVault and TemplateFlow files, which
were recorded by address and image number; it does not cover restoring missing
events from another data stream, which was shown for two people as a variant
that decides nothing; and a finding may concern both data and paper, as the
visual-phase design does, which was filed under the data with the question
under the paper.
