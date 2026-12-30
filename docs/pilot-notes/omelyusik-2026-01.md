# omelyusik-2026, Omelyusik et al. 2026

Twenty-five claims reproduced on the dataset, 16 partially and 11 not
reproduced, and four blocked for missing data. Six outcomes rest on an
assumption: the two on the phase lag index, that the phase difference is
wrapped as in the definition the paper cites; `figs7a-rmfg-lmtg-raw-rate` and
`figs12-mutual-information`, on the reference levels of the mixed models, the
second also on two estimators that stand in for the paper's undescribed one;
`figs8b-parallel-dynamics`, on the measure of likeness; and
`figs11-top-pbc-performance`, on the ranking and the baseline. Four are marked
seed sensitive. The first verification round agreed with 52 of the 56 outcomes;
the author changed `fig4b-rmtg-beta-period` from reproduced to partially
reproduced, as its criterion asks for the outcome both codings give, and kept
the other three. The second round agreed with 54 and would have rated
`figs9-pbc-bottom-up-performance` reproduced but fragile and
`figs10-pbc-other-rois` partially reproduced; the author kept both, as the
protocol takes the outcome under the claim's own seed, and recorded the
disagreement. Nothing was proposed after it, so there was no third round. It
pins version 1.0.1, where the paper cites 1.0.0. The paper, Omelyusik, Davis,
Nair, Noudoost, Hackett, Smith, Rahimpour, Rolston and Kundu, "Frontotemporal
bursting supports human working memory" (NeuroImage 327, 2026, 121718), records
intracranially from patients with epilepsy who hold three items in memory, and
reports that beta and high gamma bursts in left prefrontal (LMFG) and right
temporal (RMTG) cortex change with the task and with performance, that LMFG
leads RMTG in the delay, and that RMTG high gamma bursts couple to LMFG beta
phase (PBC). The claims were written from the full text, the supplement and the
authors' code, without the images of Figures 1 to 5. The three claims on patient
MU7 and the one on item position could not be tested, `figs18-pbc-by-patient`
only in part, and the performance percentages only on the trials kept after
artifact rejection. Behaviour and the delay burst rates reproduce (1.743 high
gamma and 0.038 beta bursts/s in LMFG against 1.7 and 0.04). In LMFG beta power
falls in encoding and in the delay and the beta burst rate falls in the delay,
but the high gamma increases are not significant (power p = 0.053 over all 4096
sign flips). The RMTG beta burst rate rises through the delay, while its rise in
encoding falls just short (summed |t| 17.1 against 17.4). None of the three
differences in burst rate between correct and incorrect trials in Figure 4a is
significant, and with the phase difference wrapped neither region leads. PBC of
LMFG phase and RMTG bursts rises from 0.0109 in fixation to 0.0235 in the delay
and is higher in correct trials, but it does so as much when phase and bursts
come from different trials, so neither result is evidence of coupling within
trials, and the rise comes from one of two patients, P6. The claim that PBC in
the opposite direction stays at baseline is not reproduced, as it falls over
4600 to 5400 ms. The rule for broadband-modulated channels gives 0.0 and 0.0% of
channels under two readings and 90.3 and 94.4% under the third, against 84 and
83%, so the deposited flags, which give 83.9 and 83.3%, were used for every
later claim. Round 1 found that outcomes hang on how bursts cut by the edge of a
trial are treated, that the paper's code reproduces both phase lag claims, that
PBC is confounded with the number of bursts, that the selection behind Figure
S11 is circular and that one seed decides borderline clusters; in reply the
mismatched-trial control was extended, and exact or finer permutation tests and
a split-half selection were added. Round 2 found that 13 records named a variant
that was not printed and that nine claims, not seven, depend on the null of the
paper's code; the variant was then run, with a control for leaving out channels,
and no outcome changed. The author asked a reader no questions. The author's run
took about 46 minutes, and the notebook ran in 195 s at first and about 8
minutes at the end. No notebook run failed.

Patient MU7, whom the paper analyses in Figures S17 and S18, is not in the
dataset, whose README speaks of 13 subjects where the paper has 14 (major).
Snapshot 1.0.0, the one the paper cites, has no trial numbers, and as each
channel keeps a different set of trials (152 to 229 in P1), trials cannot be
paired across channels, which the coupling analyses need; 1.0.1 adds the
trialids tables and leaves the EDF files unchanged (major). The electrode tables
do not agree with the channel labels (major): of 143 channels, 34 have no row in
electrodes.tsv, all 17 of MU2 among them, MU3 LMTG-124 has -999 for its
coordinates, and 7 of the other 108 have a coordinate in the hemisphere opposite
to their label, all 7 among the modulated channels the paper analyses. P3
LMTG-18 and LMFG-16 are given coordinates about 69 mm apart, yet their signals
correlate at r = -0.70 within trials. Without the 7 channels seven claims on
RMTG have another outcome and an eighth cannot be tested, but leaving out as
many other channels often changes the same outcomes, so this is no evidence that
the labels are wrong, and the files do not settle which of the two is wrong. The
other findings on the data are minor. The position, identity and
category of a trial's items are not given, only whether each of three was
reported correctly. Trials removed as artifacts are not listed, and the Utah
cohort has 1415 trials where the paper's degrees of freedom imply 1469. The
sidecar files give RecordingDuration as 6499 in all 14 recordings, while the
EDFs last 501 to 1547 s, type the intracranial channels as EEG and leave
SoftwareFilters as n/a, and in 1.0.1 the trialids tables of all seven Missouri
recordings list more channels than the EDF holds. In the paper's code, the
cluster test does not form the null of Maris and Oostenveld (2007) that the
Methods cite, and on data without an effect it finds a cluster in 52% (LMFG high
gamma) and 60% (RMTG beta) of tests, against 7% and 2% for the cited method;
nine claims that are not or only partly reproduced here are reproduced with it.
The code also takes the phase lag index from the raw difference of unwrapped
phases, whose sign agrees with that of the wrapped one in 58.5% of cells, and
with it both claims of Figure 5a would be reproduced. The toolbox does not test
the duration of bursts that touch the edge of a trial and filters with order 6
where the Methods give order 5, and nine outcomes depend on these two settings.
The Spearman tests of beta against high gamma burst rates treat samples 1 ms
apart as independent: with one rate shifted in time 73 to 84% of Utah channels
still have p < 0.05, and the average r exceeds that reference in RMTG only. The
13% of non-uniform pairs in Figure 5d is found with the code's correction for 66
times 4500 tests (12.9%) and not with 66 (40.2%). In the paper, the Missouri
RMTG correlation is given as -0.008 in the Results and -0.04 on Figure S15c, and
"not patient-specific" is printed with ps < 0.05, which would mean that patients
differ. The questions put to the paper's authors are which reference levels the
mixed models used, whether the raw phase difference was intended and Figure 5a
holds with the wrapped one, what the mutual information estimator is, what the
rule for modulated channels was, which ranking and baseline Figure S11 used,
which burst detection settings gave the published figures, and how the "~5
partitions" of correct trials were formed, where the dataset gives 2.36.

The author's points on the protocol: it says to pin the version the paper cites,
1.0.0, but the task named 1.0.1, which was used with the reason in the header;
the criteria do not say what to do when a permutation has no cluster, and it was
counted as 0; the claims file does not mention that the toolbox skips the
duration check for bursts at a trial's edge, and the Methods were followed with
the toolbox rule as a variant; one window past the border counts as in the
delay, which alone makes `figs4a-rmfg-power` and `fig3a-rmtg-power` partial;
nothing says whether the paper's printed values may be used to choose between
readings, and 16 printed F values were used, some of them of tested claims; the
criterion of `fig4b-rmtg-beta-period` wants the outcome both codings give, and
they differ, so the assumption rule was used at first; it does not say how to
combine seeds with several readings, and a claim was marked seed sensitive when
its outcome under the adopted or either listed reading changed; `measured` is
not defined when no reading matches, and the first reading listed was recorded;
and "add 1 to the seed" does not cover claims that need a separate generator for
each test, for which fixed offsets were used.
