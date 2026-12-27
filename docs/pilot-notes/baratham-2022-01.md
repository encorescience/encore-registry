# baratham-2022, Baratham et al. 2022

Sixteen claims reproduced, nine partially, six not reproduced and seven
blocked, five for missing data and two, `fig2c-tonotopy` and
`fig3c-dv-exceeds-ap`, for insufficient metadata. Ten outcomes rest on an
assumption, most on readings the paper leaves open: the multiunit (tMuA)
threshold, the boundary of the response areas, the tuning shuffle, the
definition of best frequency, the regressors of the linear models and the sound
level. The first verification round agreed with 37 of the 38 outcomes and gave
`fig3ab-tmua-weights-smaller` as partially reproduced where the record had
reproduced; the author took it. The second round agreed with all 38, and
nothing was proposed after it, so there was no third round. CRCNS gives no
version to pin, so the record gives `unversioned` and the notebook header holds
MD5 sums. The paper, Baratham et al., "Columnar Localization and Laminar Origin
of Cortical Surface Electrical Potentials" (J Neurosci), records tone responses
from rat auditory cortex with 128-channel uECoG grids and simulates the surface
potential of one cortical column, and reports that evoked responses peak in
high gamma, are tuned to tone frequency and are localized to about one column,
that the simulation gives similar spectra, and that the signal originates
mainly in layers V and VI, 800 to 1400 um below the surface. The claims were
written from the version of record as text, without its figures; the paper
cites no supplement, and its code (BouchardLab/OriginsOfECoG) covers the column
model and the spectra but not the response areas, the tuning test, the linear
models or the multiunit threshold. In the recordings the mean spectrum over 267
electrodes peaks at 94.5 Hz (z 8.47), all seven bins from 500 to 1100 Hz exceed
baseline by 11 to 18 SE, and best frequencies correlate across components at a
median R of 0.947. The median best frequency is 9.12 kHz against 8.5, but
response areas with shuffled entries give 7.97 kHz, also within tolerance, and
the median bandwidth of 1.40 octaves pools four recordings of which only one is
within tolerance. High gamma does not have the most tuned electrodes under any
reading (266 against 287 for gamma), and the boundaries of the components
differ by up to 18.4 dB. The linear models give a median R2 of 0.954 to 0.999
for four components but 0.585 for tMuA, where the paper has R2 above 0.9 for
all fits, and the mean share of weight at the four positions 200 um away is
85.3, 100 or 59.2% by pooling against 70%, though an even spread would leave
0.9%. The simulated spectrum peaks at 47.2 Hz where the paper gives about 100
Hz for both. Its correlation with the recorded spectra is 0.775 mean-normalized
and 0.839 z-scored, against 0.91 and 0.70; with the baseline the paper's code
uses the values at 0 dB are 0.901 and 0.785, both within tolerance, but at -10
dB, the level the code selects, only the z-scored one is. In the simulation
layers V and VI make the largest signals, removing layer V lowers high gamma
most, and the slices from 800 to 1400 um give 56.8% of the response at 94 Hz
against 56%; the layer shares are 56.3, 29.9 and 13.8% against 51, 35 and 14%,
which is partial. The rise of magnitude and peak frequency with input is
partial in both the simulations and the recordings. `fig4f-peak-near-100hz` is
given as partial although its criterion defines no partial outcome; read
strictly, it is not reproduced. The totals of tuned electrodes cannot be
compared with one placement missing, and the layer spike times, the segment
counts and the two regressions on number, synchrony and depth need simulation
data that are not deposited. Round 1 found that electrodes never offered to a
model were given weight 0, that the two spectrum correlations hinge on the
simulated baseline, that the paper's text gives the likely long axis of the 8 x
16 grid, and that the Figure 5 result depends on the 35 Hz file; in reply those
weights became missing values, which left high gamma larger than tMuA at two of
four positions and changed the one outcome, and controls for chance were added.
Round 2 found sentences the outputs did not support, among them that the
difference from the paper in the mean-normalized correlation most likely comes
from the baseline, which were corrected, and rated the drifting sound clock
critical where the record had major; the author took that rating. The author
asked a reader no questions. `pyuoi` does not install on this Python, so UoI
Lasso was written out with that package's default settings. The author's clean
run took 40 minutes, about 20 of them for the linear models, and the notebook
ran in 42 minutes at the end, under the 60-minute limit.

In R32_B7 the clock of the played sound (`raw_stimulus`, 96 kHz) drifts against
the recording by 11.7 ms per 1000 s, about 17 ms over the session, and nothing
in the file mentions it (critical): responses aligned to the sound would be
misplaced by up to about 15 ms late in the session, while the marks and the
trials table agree and are safe to use. R6_B10 and R6_B16 have no trials table,
though the description gives one for every file; they hold the times of the
4800 marks but not which tone was played, and the sequence shared by the other
two files fits both (split-half correlation of the response areas 0.88 and
0.65, about 0 when shifted) and was used (major). The dataset has four
recordings from three rats, three of them with 64 channels, and 20
presentations of each tone, where the paper has five placements of a
128-channel grid in four rats and 25 presentations (major). Nothing gives the
orientation of the electrode grid, so the claims about the anteroposterior and
dorsoventral axes cannot be settled (major). The simulation files hold the
surface potential by layer and slice only; the spike times, somatic membrane
potentials, and numbers and depths of neurons and segments are in neither the
dataset nor the code repository (major). The 35 Hz simulation has a background
3.7 to 4.9 times that of the seven other runs, with no explanation, and the
files state volt for values up to 3.4, which fit millivolts (major). In R32_B7
five pairs of ECoG channels carry almost the same signal (raw r 0.9999 or
higher), one pair 800 um apart (major). The minor findings are that
`recorded_stim` in R6_B16 and R18_B12 is a copy of `recorded_mark`; that
session_description is "foo" and pharmacology "TODO" in every recording, no
file describes its subject, and the start dates of R6_B10 and R6_B16, one rat
in an acute experiment, are 2019 and 2021; that in three of the four recordings
almost every tuned electrode responds most to the same tone, 6608 Hz, with no
calibration of the sound system given; that R32_B7 has line noise at 60 Hz,
which makes a false peak at 47 Hz in its z-scored spectrum; and that two series
in the simulation files, ECoG_i and Poly, are not described. The paper's code
selects amplitude code 7 for the best-tone figures, which is -10 dB in the
deposited files, and takes the simulated baseline from the 0.3 s before each
stimulus where the Methods take the silence after it. Six questions are put to
the paper's authors: the threshold and band of tMuA, how the inflection point
and the scaling of the boundary are set, how the tuning test shuffles, which
best frequency Figures 2c, 2d and 5c use and how Eq. 6 is read, the regressors,
response, settings and pooling of the linear models, and which attenuation
Figures 1, 4f and 4g use. One is put to the data's owners: which way x and y
run on the brain.

The author's points on the protocol: an unversioned archive gives no version to
pin; seeds are per claim where five claims share one set of models, and the
adopted reading was fitted under each claim's own seeds; it is unclear when a
match under any reading is enough and when the outcome all readings give is
needed, and "any" was used for reported numbers and the adopted reading
elsewhere; it is unclear whether `assumed` covers cut-offs the claims file
itself calls assumptions, and those were not marked; some criteria define only
"reproduced", and the protocol's general wording was used for
`fig4f-peak-near-100hz`; the criterion and the published code use different
simulation baselines, and the criterion was followed with the other as a
variant; the severity table lists different clocks as critical, though the
correct times are in the same file; and finding cells on neural responses need
the loaded data, so some do not run on their own.
