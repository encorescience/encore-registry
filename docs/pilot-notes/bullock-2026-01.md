# bullock-2026, Bullock et al. 2026

Eight claims reproduced on the dataset, five partially, ten not reproduced and
28 blocked, 27 for missing data and one, `fig3e-lfp-independent`, because no LFP
site is noise-modulated and its test is not defined; the link claim
`participant-target-link`, which the author added, that each participant's DBS
target can be taken from the subject table in the paper's code repository, is
counted apart and reproduced. Six outcomes rest on an assumption, five of them on
what one observation of the sliding-window test is, with the channel model or
the test that types the units also assumed in four of these, and
`fig4-secondary-components` on the number of cross-validation repetitions. The
first verification round agreed with 46 of the 52 outcomes; the author changed
the other six, five to not reproduced and `fig2d-gp-lfp-peaks-later` to partially
reproduced, going further than the verifier on `fig2c-su-stimulus-modulation`,
which it gave as partially reproduced. The second round agreed with all 52, and
nothing was proposed after it, so there was no third round. It pins version 1,
the only version. The paper, Bullock, Vissani, Bush et al., "Independent basal
ganglia neural populations encode speech production and ambient-noise levels"
(Nature Communications, doi:10.1038/s41467-026-77937-8), records LFP broadband
gamma activity and single units in the STN or GP of 23 patients who repeat
sentences aloud in quiet or in multitalker babble during DBS surgery, and
reports that they speak louder in noise, that both nuclei are active in speech
with GP peaking later, that noise raises gamma activity in GP only, that speech
and noise modulate separate populations, with noise coding more common in units
(31% against 10% of LFP sites), and that noise can be decoded from units at 77%.
The claims were written from the version of record without its supplement,
Source Data files or figures, and the paper's code was read. The behavioural
claims that could be tested reproduce, on three participants: voice intensity
(p = 0.0138), F0 (p = 0.0179, over all voiced speech and not vowels), the epoch
durations and the effect of time warping. Task-active LFP sites show no
decreases, and gamma activity over the 10 site-runs is raised in the middle
(p = 0.017) and last third (p = 0.030) of speech but not before it (p = 0.61), a
partial outcome. STN exceeds GP in 15 of 20 bins after stimulus offset, but the GP
side is one contact of one participant in two runs; the peaks fall at 0.38 s in
STN and 0.77 s in GP against 0.85 and 1.3 s, and the interval of their difference
(0.39 s) includes 0. No LFP site is noise-modulated against the paper's 10%, noise
decoding from the four units is 52.5%, and the first noise component explains
15.1% of the variance in LFP and 4.7% in units, the reverse of the paper's order.
`fig4e-lfp-encoding-independent` meets its criterion (p = 0.073), but the record
says that with 10 sites this does not show independence. The record says of
several of these outcomes that they say little about the paper's cohort. The
effects of noise in GP and STN, the spatial clustering, every comparison that
needs a GP unit and the shares of modulated units are blocked. Round 1 found that
the published code's sliding-window test, which treats every 10 ms sample as
independent, is not calibrated, that the peak-time bootstrap drew 20 sites from
two or three, that the dPCA lambda changed with the seed and that the blocking
rule was applied unevenly; in reply the false alarm rate was measured on the data
with the response removed (41% of LFP sites and 69% of units typed as
responding), one mean per trial was adopted except where STN is compared with GP,
the lambda search was raised to 2000 repetitions, and two blocked claims were
tested. Round 2 found that the choice of the t-test over the bootstrap for typing
units was not stated as an assumption and that decoding at the paper's lambda was
recorded but had not been run; the first was added and the second run, with no
change of outcome. The notebook ran in 57 s at first, and the final entry run took
344 s. No analysis failed in the author's final run; the first `entry.yaml` was
malformed and was regenerated, and 503 errors from the paper's code host in the
first revision led to retries in the helper.

The item holds 3 of the paper's 23 participants (1 of 11 GP, 2 of 12 STN), 10 LFP
site-runs of 100 and 4 usable units of 58, with no electrode coordinates, vowel
timing, formants, respiration, raw LFP or audio recording, and its description
says 3 subjects without saying that this is a part of the paper's data; 27 of 51
findings cannot be tested for want of data (major). The deposit the paper names
(DABI U01NS117836) gives an anonymous request an empty page. Both unit columns of
DM1015's firing-rate file hold no value in any of 72000 rows; the file is run 2
and the columns are named run03, so the units appear to belong to run 3, whose
rates are not deposited, and as they are the only GP units no finding on GP units
can be tested (major). No file, column or description says whether a participant's
contacts and units are in STN or GP, which can be learned only from the code
repository (major). In the firing-rate files the zero of time_t0 is 25 to 45 ms
after the annotated stimulus onset and varies between trials, while in the LFP
files it is at the onset (minor). No column has a description, and each table is a
stack of overlapping windows around stimulus onsets, so 1695 to 3377 rows of each
file repeat a run, trial and time, and 11042 to 41924 rows of each belong to a
neighbouring trial (minor). The clock of DM1037's neural signals could not be
confirmed. The paper's published code differs from its Methods: it searches
dPCA's lambda from 1e-4 to 10, which does not contain the 6.95e-5 reported for
units, and sets 500 permutations where the Methods say 1000. Four questions are
put to the paper's authors: whether one observation of the sliding-window t-test
is a trial's window mean or a 10 ms sample, whether a site was called significant
by its coefficient or by its F-statistic, how many channels went into a bootstrap
sample for the peak times, and whether units were typed by the t-test or by the
bootstrap.

The author's points on the protocol: it has no rule for samples too small to give
more than one answer, and such claims were blocked; "reproduced under any
reading" conflicts with adopting the best-supported reading; a criterion can be
met on almost no data, and the weakness was put in the notes; some criteria name
no partial outcome; `seed_sensitive` does not cover a seed under which the test
cannot run; authors may add only link claims, yet `data: with_labels` and
`depends_on` must then go on existing claims, and both were added to 21 claims; it
is unclear whether a restricted archive counts as public, and DABI was treated as
not public; and a claim that depends on a blocked claim is blocked even when part
of it could be shown.
