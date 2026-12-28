# kanitscheider-2015, Kanitscheider et al. 2015

Fifteen claims reproduced, two partially, one not reproduced and nine
blocked, all nine for missing data. Three outcomes rest on an assumption:
`fig6-decoder-gap-7deg` and `fig1b-decoder-underestimates`, on the scale of
the decoder's random start, which the paper does not give, and
`s5-shuffle-diag-cortical`, on how the I_diag decoder's training value and
ground truth are read. Two are seed sensitive: `fig6-bc-100-trials-7deg`,
where seeds +3000 and +4000 give 75 trials, and `fig5-idiag`, where seed
+1000 gives an I_shuffle error of 5.95%. The first verification round agreed
with all 27 outcomes but raised problems that bore on them; in reply no
outcome changed. The second round agreed with all 27, and nothing was
proposed after it, so there was no third round. CRCNS does not version data
sets, so it pins the one published copy (`unversioned`, DOI
10.6080/K0PK0D3B). The paper, Kanitscheider, Coen-Cagli, Kohn and Pouget,
"Measuring Fisher Information Accurately in Correlated Neural Populations"
(PLoS Comput Biol 11(6) e1004218), compares a bias-corrected direct estimator
of linear Fisher information (Eq 2) with cross-validated decoding by early
stopping, on a model of N = 50 Gabor filter neurons and on 52 units recorded
with a Utah array in V1 of an anesthetized macaque shown gratings at -7, 0
and 14 deg with and without pixel noise, 900 trials each. It reports that the
decoder underestimates unless trials far outnumber neurons, that the direct
estimator is unbiased and more accurate, also for I_shuffle and I_diag, and
that in V1 it comes within 10% of its asymptote with 50 to 150 trials while
the decoder's bounds stay apart, robustly at low spike counts. The claims
were written from the version of record and its supplement, with the
equations from the Europe PMC XML and the figure axes from the images; the
deposited MATLAB code was not read for the claims, and the author ported it
to Python. The Fig 6 claims reproduce: the T = 900 decoder gap is 18.01% of
the asymptote, the direct estimate is first within 10% at T = 100, the
asymptote lies between the bounds only with the mean of 100 decoder runs
(131.13 < 145.82 < 157.40), and percent correct is 77.0%, 60.8%, 92.4% and
69.8%. S4 reproduces, and S5 only on its test (ii) in one condition; by MSE
the direct estimator is not the more reliable one for I_diag on these data.
On the deposited model, Figs 1C, 1D, 2A (MSE), 4 and 5 reproduce. In Fig 1B
the decoder reaches 90% of the truth at T/N = 21.26, outside 22.5 to 27.5;
the zero start gives 20.55 and a large start 30.61, so a scale between the
small and the large start could give reproduced. `fig2a-relative-error-250`
is not reproduced, with a bias-corrected error of 12.14% against 11 +- 1.1;
with all 100,000 deposited trials as truth (215.30 against the deposited
213.66) it is 12.08%, inside, but the claims file fixes the deposited truth.
`fig7ab-low-counts-model` is partial, as only the g = 30 count (11.196) can be
tested, and S7 reproduces as a range check on Python ports (log10 run time
ratios 1.22 to 1.97). The three Fig 7C claims and the six claims on other
simulations (Fig 2B-D, Fig 3, S1, S2, S3 and S6 Figs) are blocked;
regenerating the model, which the claims file allows, was not run, as a new
population would test a re-implementation and Table 2's LogNormal(0.25) does
not say which parameter 0.25 is. Round 1 found that the decoder started from
zero, as the code does, where the Methods say random, that the S5 I_diag
training value measured I_shuffle, that the one testable part of Fig 7C fails
unrecorded, that the seed fragility was not flagged, and that the S7 timings
are of Python ports; in reply the main runs start from small random weights,
with the zero and a large start as variants for every decoder claim, the S5
training value became the shuffle-trained weights on the original training
trials, and the rest were stated or printed. Round 2 found that
`fig1b-decoder-underestimates` should be marked assumed, which it now is,
stale S7 timings, an overstated question to the authors and two code findings
that named no cell, which were corrected; it held that time is not a reason to
skip the simulations, and that reason was removed. The author's first report
opens with 3 partially reproduced and 8 blocked, where its own table and the
record give 2 and 9. The entry runs in about 78 minutes, 22, 28 and 27 for the
three notebooks, with peak memory about 7 GB on four processes. Nothing
failed.

The V1 file holds one spike count per unit and trial, with no spike times and
no stated count window, so the 50 to 200 ms windows of Fig 7C cannot be formed
(major). The only synthetic data deposited are the N = 50, g = 30 responses of
Figs 1, 2A, 4 and 5; the simulations behind Fig 2B-D, Fig 3, Fig 7A-B and S1,
S2, S3 and S6 Figs are not in the data set, though the Data Availability
statement points to it for all relevant data (major). The V1 arrays have 51
units where the paper reports 52 (minor). 7 of the 1800 trials of the Fig 6
top-left condition (0.39%) have no spike in any unit, where the paper gives
0.07% for the 250 ms window, and no denominator gives 0.07% (0.41% over the
no-noise stimuli, 0.20% over all trials) (minor). Neither the data descriptor
nor the file gives the count window, the trial order or which orientation
offsets ORI0 to ORI2 are, though their values match the paper's -7, 0 and 14
deg in radians (minor). In the deposited code, EarlyStopping.m and
EarlyStoppingShufDiag.m start from zero weights where the Methods say random;
`FI2Pcorrect.m` says its dtheta is in radians where its formula takes degrees,
while `Pcorrect2FI.m` takes radians; and the I_diag section of
`main_CompareEstimators_V1Data.m` plots the I_shuffle variables, so the code
does not draw the I_diag panels of S5 Fig. A label-shuffle check gives BC 8 to
146 rad^-2 against about 0 with labels shuffled, and there are no duplicate
conditions or units. One question is put to the paper's authors: how the direct
and decoder estimates of I_diag were compared on the V1 data in S5 Fig, with
the scale of the decoder's random start.

The author's points on the protocol: one set of decoder runs serves several
claims where seeds are per claim, and the V1 runs were seeded from
`fig6-decoder-gap-all-conditions` and the model runs from
`fig1b-decoder-underestimates`, recorded as a deviation; it does not say
whether to regenerate simulated data that were never deposited, and those
claims were blocked as data_missing; the check of data clocks cannot apply to
counts with no times, and the counts were shown to carry the stimulus labels
against a label-shuffled control; it asks for the range over five seeds but
not how to fit them in the time, and they ran in parallel, up to 28 minutes
per notebook; the README changes the run's hash, so writing it after the run
forces a full re-run; and a conclusion that quotes run times cannot be
reproduced exactly, so the S7 conclusion gives the range only.
