# li-2020, Li et al. 2020

Twelve claims reproduced on the dataset, four partially and eight not
reproduced, and one blocked for insufficient metadata; the image reconstruction
claim `fig8-11-image-peak-windows`, which also uses a head atlas and AtlasViewer
(`with_inputs`), is counted apart and is blocked for missing data. Twenty-two
outcomes rest on an assumption, chiefly that trials marked -1 in the SNIRF files
are left out of the GLM and that all 21 participants enter the tests. Both
verification rounds agreed with all 26 outcomes as they stood, but six outcomes
changed between them. The first version used all 35 trials of each run, a choice
the author made before seeing results, and had 8 claims reproduced, 7 partially
and 9 not reproduced. Round 1 found it the weaker-supported choice, as the
HOMER2 function the paper names skips such trials, and asked that the six
outcomes be stated as undetermined by the paper; the author changed the base
with both sets of results known, which moved four outcomes towards the paper and
two away. Nothing was proposed after the second round, so there was no third. It
pins version 1.0.0, the only one. The paper, Li, Krol, Jahani, Boas,
Tager-Flusberg and Yucel, "Brain correlates of motor complexity during observed
and executed actions" (Scientific Reports, doi:10.1038/s41598-020-67327-5),
records fNIRS in 21 adults who watch or perform a simple and a complex hand
action, and reports that HbO rises more for the complex action in right IFG/PMv,
right IPL and bilateral M1 during execution and in right IFG/PMv and bilateral
M1 during observation, and that HbO peaks earlier in execution. The claims were
written from the version of record and its supplement, with Figures 8 to 11 read
through their legends and the Results; the paper links no analysis code. All
region, channel and peak-time claims could be tested, but not the image
reconstruction or the analysis without the two left-handed participants. In
execution the right IPL effect holds in all twelve readings (corrected p 0.036),
though in 641 of the 1330 sets of 18 participants it does not, and the paper may
have left three out. Right IFG/PMv passes (0.036) but fails with all 35 trials
(0.133), M1 passes on the right only (0.047, left 0.063), and right MOG does not
pass in any reading. In observation against the visual control right IFG/PMv
passes (0.031, and 0.189 with all trials), while right M1 (0.202) and right IPL
(0.067) do not. Observation of the complex against the simple action gives no
corrected difference in right IFG/PMv (0.406) or in M1 (left 0.128, right
0.460), where left M1 passes with all trials (0.005). The other three outcomes
that turn on the marked trials are `fig4-exec-left-not-significant` and
`figs3-obs-complex-against-baseline`, now reproduced, and
`hbr-lags-hbo-in-execution`, now not reproduced with a lag of 0.38 s against
about 3 s. HbO peaks at 7.66 s in execution and 10.45 s in observation (p
0.003), in 12 of 18 readings. `figs6-control-against-baseline-none` is not
reproduced because channel 4, over right MOG, rises during the control video
(0.009). Round 1 also asked about the unnamed participants, trials cut off by
the end of a run and an outlier in right MOG; the checks added in reply show
that keeping the cut-off trials turns `fig4a-exec-right-ifg-pmv`,
`fig5a-obs-control-right-ifg-pmv` and `hbo-peaks-earlier-in-execution` into not
reproduced, and that right MOG fails with or without the outlier, sub-6107.
Round 2 found statements the outputs did not support, among them a pooled
comparison of motion given as a within-run one, which were corrected. The ported
steps were compared with HOMER's functions in GNU Octave on three recordings and
matched to rounding error, but outside the notebook, so the verifier could not
check it. The author asked a reader no questions. The first attempt took about
50 minutes and its final notebook run 106 s; an earlier full run took 505 s
because the maths threads competed for the CPUs, and a bug that gave the Figure
7 claim as partial was fixed.

Recording run-3 of sub-6110 is a copy of run-2 without its first 0.96 s and its
last 1 s, with all 120 columns and the events identical, and nothing in the
files says so, so an analysis of all runs counts it twice (critical); it was
left out. The event times of sub-6101 run-1 are not on the clock of the
recording: they run from 1.04 s after the trigger pulses in `aux1` at the start
to 0.36 s before them at the end (critical, raised from major in round 2), and
taking the times from the pulses changes no outcome. 197 of 2240 trials, in 34
recordings of 15 participants, are marked -1 in the SNIRF files, while
`events.tsv` gives 1 for every trial and no file explains the mark (major);
within a run, the chance that a marked trial has more flagged motion than
another is 0.86. Age, sex and handedness are missing, which blocks the analysis
without left-handed participants (major). The digitized optode positions are
missing too, as all 21 `optodes.tsv` files are the same flat drawing of the
probe, which blocks the image reconstruction and leaves the three participants
whose digitization the paper excluded unnamed (major). The other findings on the
data are minor: three channels hold corrupt values, up to 1e245 in size;
`events.tsv` gives trials a duration of 5 s where the paper says 4 s; each of
the 64 SNIRF files holds every stimulus group twice, so a reader that loads all
groups counts each trial twice, and carries a measurement date of 2020-08-04,
after the paper was published; and there is no README, so the channel numbers
and the match of the Easy and Difficult conditions to simple and complex had to
be inferred. In the paper, the Results give corrected p below 0.05 for right M1
and right IPL in observation against control, where Table S3 prints 0.05 for
both. Three questions are put to the paper's authors: whether the trials marked
-1 were left out of the GLM, which settings were passed to the HOMER2 functions
and how the runs were combined, and which region, conditions and search interval
give the peak times, with whether the three participants without usable
digitization were left out of the region tests.

The author's points on the protocol: it does not say how to pick the base for a
reading that only the data reveals, such as the trials marked -1, and could
require fixing it before results are seen; the claims file changes one reading
at a time, and this one was crossed with all the others because it matters most;
the reading with 18 participants cannot be run as the three are not identified,
so all 1330 ways of leaving three out were run and an outcome was marked as
assumed when any of them changed it, which marks almost everything, and the
protocol should say whether that is intended; "six-order Butterworth" is
ambiguous even within one named reading, and a further reading was added; the
10 log10 reading of the signal limits excludes every channel, so that detail was
treated as settled; the severity table lists different clocks as critical, but
the author rated the one affected recording major as it changes no result; it
does not say whether a blocked claim may carry an output, and the right-handed
claim was given one; and no finding kind fits a duplicated recording or a clock
error, so `other` was used.

---

The paper's main findings hold up only in part in this data. When people performed the hand action, the complex version raised oxygenated hemoglobin more than the simple one in right inferior parietal and frontal/premotor cortex, but in motor cortex only on the right. When they watched it, this effect did not reproduce: right frontal/premotor cortex showed none under any processing choice tried, and left motor cortex only when trials the dataset marks without explanation were kept. The frontal/premotor result during execution needs those trials left out, and the paper does not say whether they were used. Responses peaked earlier in execution than observation, as reported, but brain image reconstructions could not be tested without digitized sensor positions.
