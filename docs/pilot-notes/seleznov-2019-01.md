# seleznov-2019, Seleznov et al. 2019

Two claims reproduced on the dataset, seven partially and six not reproduced;
eleven are blocked as `methods_underspecified`. Fourteen outcomes rest on an
assumption, that group B (task difficult) is the 12 subjects with the fewest
subtractions, and `count-psd-g-beta1` also on the choice of 10 s Hamming
segments and raw power. The first verification round agreed with 18 of the 26
outcomes: it gave the seven claims then blocked as not reproduced and
`dfa-g-stronger-theta-right` as partially reproduced where the record had not
reproduced. The author kept the seven blocked and, as the verifier had found
the handling inconsistent, blocked the other four claims on detrended
fluctuation analysis (DFA) too. The second round agreed with all 26 and nothing
was proposed after it, so there was no third round. It pins version 1.0.0. The
paper, Seleznov, Zyma, Kiyono, Tukaev, Popov, Chernykh and Shpenkov, "Detrended
Fluctuation, Coherence, and Spectral Power Analysis of Activation Rearrangement
in EEG Dynamics During Cognitive Workload" (Frontiers in Human Neuroscience
13:270), records 19-channel EEG in 36 students at rest and during serial
subtraction, and describes how theta and beta power, coherence and DFA
exponents differ between the states in those who managed the task (G, 24) and
those who found it difficult (B, 12). The claims were written from the version
of record; the paper has no supplement and links no code, and it gives most
topographic findings only as maps, so the rule for how many sites must agree is
the claims file's. The power, coherence and behaviour claims could be tested
and the DFA claims could not: the pipeline of the Methods, read as 10 s windows
advanced by 0.1 s, gives exponents near 2 for white noise (about 1.4 to 1.5
with DFA windows up to half of the series), where the paper gives 0.5 for an
uncorrelated signal and reports 0.5 to 0.85, and a literal 0.1 s overlap leaves
6 frames per minute. The group sizes, means and SDs reproduce under the
assumed grouping (7.16 and 3.76 for B, 22.84 and 7.13 for G), and coherence is
similar between the groups, with at most 3 of 171 pairs differing per band. G
does not have higher resting beta power than B. During the task, theta1 power
in G rises at 3 of 8 named sites, and theta2 power falls at 13 of 19 sites,
significantly at 7, but is not reproduced because it rises at Fp1 (p = 0.018).
The partial outcome of `count-psd-g-beta1` is the weakest: it rests on T5,
where the group median rises but 16 of 24 subjects fall, so no paired evidence
supports it. `count-psd-b-theta` is partial only when read as group G, by 3 of
11 sites against 2 of 8. The theta1 coherence increases in G centre on C4, O1
and F3, not on T3 and O2, and no beta1 pair increases; frontal theta2 coherence
falls in both groups, without the reported part of T5. Round 1 also found that
taking the best of many readings inflated partial outcomes, and in reply the
power claims adopt one reading where the readings differ. Round 2 found ten
sentences or groups of sentences that the outputs did not support, which were
corrected, and asked for the paired direction at T5; no outcome changed. Two
questions went to a reader in `questions/seleznov-2019.yaml`, on the reading of
the DFA step and on the theta2 criterion, which has no partial outcome for a
stronger but mixed result. The notebook ran in 20.2 minutes at first, with peak
memory 1.6 GB, and in 685 s at the end. Nothing failed in the first run; in the
first revision physionet.org timed out throughout, so the files were read from
PhysioNet's open-data bucket on S3 and checked against the version's SHA-256
list.

The `Count quality` column labels 10 subjects as group B and 26 as G, where the
README and the paper give 12 and 24 (major). Taking the 12 subjects with the
fewest subtractions gives the paper's sizes, means and SDs and moves Subject16
and Subject35 from G to B, but which subjects the paper put in group B cannot
be read from the files, and three outcomes change with the grouping
(`groups-task-performance`, `count-psd-g-beta1` and `count-coh-b-beta`). The
other findings on the data are minor. The README says a high-pass filter with a
30 Hz cut-off was used, which would remove the theta and beta1 bands, while the
EDF headers give 0.5 to 45 Hz and a 50 Hz notch, and 94% to 99% of the 1 to 45
Hz power lies below 30 Hz in all 72 analysed minutes. It says all recordings
last 60 seconds, but the count files hold 62 s and the rest files 182 s, except
Subject04 (170 s), Subject10 (188 s) and Subject31 (80 s, shorter than the 3
min rest the paper describes), and it names the subject table
`subjects_info.xlsx` where the file is `subject-info.csv`. `Number of
subtractions` is per 4 minutes in the README and per minute in the paper, and
24 of 36 values are not whole numbers, with no description of how they were
computed. The files carry no events, so task onset cannot be checked, and the
last 60 s of rest and first 60 s of the count were taken as the analysed
minutes. In the paper, the Methods apply a Bonferroni correction to the
coherence tests (0.05 divided by 4), while the Figure 5 legend gives p < 0.05;
the Fp1-Fz beta2 decrease of the Results has p = 0.018 here, significant only at
the uncorrected level. The questions put to the paper's authors are which window
step, series length, window sizes and crossover fit gave the DFA exponents and
whether the 0.5 reference was checked on uncorrelated input, which 12 subjects
formed group B, which segment lengths were used for the Welch spectra and the
coherence (the SciPy default of 256 samples puts no bin inside either theta
band), what form the surrogate t-test took and how coherences that failed it
entered the group test, which median was classed into the low, middle and high
ranges, and which test, if any, compared the groups.

The author's points on the protocol: the rule on chance levels is written for
selection procedures, and it was applied to the DFA reference for uncorrelated
input, at first only for the claims on exponent levels; seeds are set per claim
but one computation of coherence surrogates feeds seven claims, and the seed of
the first coherence claim was used for all, with four extra seeds run; it does
not say how to handle an assumption that applies to every claim, here the
grouping, and each was marked `assumed: true` with the effect of the label
grouping in its notes; some readings the claims file offers cannot be computed,
such as theta with 256-sample segments, and only the workable ones were run;
the claims header lists readings without saying that a match under any of them
counts, and the best outcome over the listed readings was taken; and the check
that files share a clock has no events to work with here, so lower occipital
alpha during the count than at rest, in 29 of 36 subjects, was used and
reported as consistent with the state labels, not as proof.
