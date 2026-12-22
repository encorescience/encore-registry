# mackevicius-2020, Mackevicius et al. 2020

Nine claims reproduced on the dataset and nine partially; the claim that also
uses the HVC recordings of Okubo et al. 2015 (CRCNS am-3, `with_inputs`),
`fig3cd-nif-earlier-tighter-than-hvc`, is counted apart and reproduced, and
the four model claims, run on Supplementary Code 1 (`data: elsewhere`), are
counted apart, with two reproduced and two partially reproduced. No claim is
blocked or not reproduced. Four outcomes rest on an assumption: the HVC
latency measure and neuron selection of the am-3 comparison, the set of
Figure 4f taken from the paper's code, the split rule of Figure 8a and the
failure kinds of Figure 9; four are seed-sensitive. The first verification
round agreed with 15 of the 23 outcomes; it gave `fig3c-latencies-before-onset`
as partially reproduced where the record had reproduced and
`methods-isolate-vs-raised` as partially reproduced where it had not
reproduced, and the author took both; it held that the am-3 claim and the
four model claims were blocked only because they were not run, and the
author tested all five; and it gave `figs4-no-offset-response` as
reproduced, which the author kept partially reproduced, as the claim's own
seed finds 1 unit where the other four find 2. The second round agreed with
all 23, and nothing was proposed after it, so there was no third round. CRCNS
data sets carry no version, so the record gives `unversioned` and pins the
data by DOI and MD5 sums. The paper, Mackevicius, Happ and Fee, "An avian
cortical circuit for chunking tutor song syllables into simple vocal-motor
units" (Nature Communications 11, 5029), records single units in Nucleus
Interface (NIf) of juvenile zebra finches, 89 while singing and 103 while a
tutor sings, 29 of each antidromically identified HVC projectors and 24
recorded in both, and reports that NIf neurons burst at syllable onsets in
both contexts, from subsong on, earlier and more tightly than HVC neurons,
and are selective for syllable type, and that a model of NIf learns
syllable ensembles from tutoring. The claims were written from the version
of record and its supplement legends; the paper's MATLAB analysis and figure
code ships in the data set (`code.zip`) and was read, not run, for the
details the Methods leave open, among them the 19-bin boxcar smoothing and
the +-500 ms PSTH extent. The single-unit locking counts, latencies,
non-identified population peak, subsong bursts, syllable selectivity in
singing and tutoring and the Figure 4e example (F = 83.7 against 83.6)
reproduce, and the author's per-unit results agree with the spreadsheet's
for 189 of 192 tests. The projectors' population peaks fall short of the
stated bounds under the Methods' shifts of -100 to +100 ms (p about 3.7 x
10^-6 singing and 2.9 x 10^-4 tutoring under the every-value reading) and
meet them only under the code's shuffle over the plotted range. Figure 3c's
protosyllable share is 89% against 79 +- 7.9 under the code's smoothing;
the isolate and position claims match their numbers, but the groups differ
(Fisher p = 0.022) and latency correlates with position (Pearson p =
0.030); the tutoring increase is +33.8 to +34.3 Hz against +22 +- 2.2; the
overlap projector's tutoring latency is 13 ms where the spreadsheet and the
paper give +26, a difference of the latency computation; and the Figure 6d
example has F = 14.4 against 8.5, with none of 36 variants within
tolerance. NIf is earlier and tighter than HVC in 32 of 32 combinations, but
in the protosyllable stage the medians differ by 1 ms and NIf is the earlier
in only 51% of resamples. The model
claims rest on a Python port that matches the saved runs to 2.7 x 10^-13.
Three questions went to a reader before round 1, on the subsong rule, the
Figure 4e example and what the population peak is compared with; the
answers moved `fig3-subsong-onset-bursts` and `fig4e-example-neuron-singing`
to reproduced and left both population claims partial. Round 1 found that
the control histograms were stored as float32, which dropped ties and made
p too small (6.6% of unlocked synthetic units at p <= 0.01 at 5 Hz); in
reply every test was rerun in float64, which moved counts but no outcome,
and the shift-range disagreement became a finding. Round 2 found sentences
the outputs did not support, among them stale pre-fix numbers in the README
and a finding, and asked whether rows 52 and 53 and rows 296 and 297 were one
unit deposited twice; a cross-correlogram check showed each pair is two
units. The notebook ran in 44 min at first, about 15 of them streaming the
16.7 GB archive, with peak memory 0.7 GB; the run after the reader's answers
took 64 min, over the 60-minute limit, so `entry.py all` failed and was not
rerun before the session's end, and the final runs took 2619 s and 1179 s
for the analysis and model notebooks. The five MATLAB 7.3 annotation files
first broke `scipy.io.loadmat`, and an h5py reader was added.

The spreadsheet `NIfUnits1.xlsx` lacks the columns SONG_INCLUDE_KS and
TUTOR_INCLUDE_KS, which `Figure2_revised.m` and `Figure3_revised.m` select
on, and "maybe Syl selective?", which `CalculatingSignificanceNeuronByNeuron.m`
reads, so the figure scripts for Figs. 2e and 3c cannot run on the posted
data; the selection can be rebuilt from SONGSIG. The unit the paper's code
plots as the example NIfHVC neuron of Fig. 4d,e (row 31) has "Put Proj?" 0
and antidromic hash 1 in the spreadsheet, so by the data set's labels it is
not a putative projector. The 55 analysed units of rows 246 on (the second
rig) have recording-site positions and histology confidence of [0 0 0], so
they cannot enter the position analysis of Supplementary Fig. 3, and eight
singing units have no song stage label. Five annotation files (rows 21, 26,
243, 288, 309) are in MATLAB 7.3 (HDF5) format, each beside an
`analysis_old.mat` the data description does not mention, and the folder of
row 311 holds 24 neural files for 12 audio files, from two channels. All
five data findings are minor. In the paper, the Methods shift each unit's
PSTH by -100 to +100 ms for the population controls while
`Figure5_revised.m` shifts it over the whole plotted range, and only the
code's shifts meet the stated bounds; a peak above all 5 x 10^6 controls is
reported as p < 2 x 10^-6, where 1 in 5 x 10^6 is 2 x 10^-7; and the six
subsong neurons of the Results are the units the data set labels "subsong",
two at 57 dph, while the Fig. 3c legend defines subsong as 50 dph or younger,
which covers 17 singing units. In am-3, the HVC counts by stage (39, 137 and
570) are not the Fig. 3d legend's 19, 104 and 814, and one neuron is listed
twice. Four questions are put to the paper's authors: how the ANOVA of Fig.
6d was computed, which test found no difference between isolate and
parent-raised birds, which HVC neurons entered Fig. 3d and how their latency
was measured, and the success rule of the model runs and whether the
rhythmic case had 250 runs.

The author's points on the protocol: the CRCNS archive notes cover zip only,
and the tar.gz was streamed with `tarfile` over fsspec; a 15-minute streaming
pass made development on the live stream impractical, so reduced copies of
the annotation files were cached for development only; single-unit tests
that feed many claims do not fit one generator per claim, and one seed
family per context was used; "take from the code" and "the criterion binds"
conflict when the code names an example unit the criterion excludes, and the
criterion was followed with a question to a reader; the README is part of the
run hash, so writing it after the run forced a third full run; the rule that
gives each data finding its own tagged cell is easy to miss and cost a
re-run; and the `dataset` key of the questions file is not specified for a
CRCNS data set, and `crcns:am-4` was used.
