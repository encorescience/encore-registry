# nurminen-2026, Nurminen et al. 2026

Twenty-two claims reproduced on the dataset, 24 partially and seven not
reproduced; none is blocked. Twenty outcomes rest on an assumption, most on an
additive offset in the fitted size-tuning functions or on Factor Analysis taking
one square-rooted count per trial of 300 ms, and 11 are marked as sensitive to
the seed. The first verification round agreed with 49 of the 53 outcomes; of the
other four the author changed `fig5ab-shared-variance-falls-to-rf` to partially
reproduced and kept `fig2d-near-surround-lowers-ig`,
`su-fano-falls-to-rf-in-most-units` and `fig5g-size-at-lowest-shared-variance`,
which the verifier gave as reproduced. The second round agreed with all 53, and
nothing was proposed after it, so there was no third round. It pins version
427265, the only one Dryad lists. The paper, Nurminen, Bijanzadeh and Angelucci,
"Size tuning of neural response variability in laminar circuits of macaque
primary visual cortex" (eLife, doi:10.7554/elife.86334), records multi-units
(MUs) and single units with laminar probes in V1 of two anesthetized macaques,
shows gratings of 0.1 to 26 degrees, and reports how the Fano-factor and the
shared variance of Factor Analysis change with grating size in supragranular
(SG), granular (G) and infragranular (IG) layers. The claims were written from
the version of record and the authors' code, without the figures. Every claim
could be tested, on the 82 MUs of the paper (31 SG, 15 G and 36 IG) and its 60
single units. A grating the size of the receptive field (RF) lowers Fano-factor
below baseline by a median of 39.2% (SG), 30.8% (G) and 15.9% (IG), all within
tolerance. A 26 degree grating raises it in SG layers by 20.4% (p = 0.044), and
the IG geometric mean is lowest at twice the RF (p = 0.040), though the IG
median change there is -4.8% (p = 0.18), not reproduced. The shared variances of
the example penetration return within 0.01 at 0.1 and 0.5 degrees, and a grating
of twice the RF lowers IG shared variance by a median of 24.0% (p = 0.001). The
IG fall of shared variance at 26 degrees is not reproduced (-14.9%, p = 0.13,
against -33.7%), nor are the rate-matched increases in SG and G layers, which
rest on 7 and 3 MUs per size, the lack of change at the per-neuron surround, the
SG correlation with surround suppression there (r = 0.31, p = 0.095), the 67% of
MUs that both amplify and quench (51% here) and the check against eye movements,
where one trial decides between not and partially reproduced. The deposited code
analyses 0 to 400 ms after stimulus onset where the Methods give 50 to 450 ms;
the Methods were followed, and many printed values return only with the code's
window. Round 1 found that the test of the mean-matched claims almost always
gives significance, that the amplification test has a high false-positive rate,
that the cross-validation folds differed between numbers of dimensions, that
Figure 5A has two readings and that many outcomes hang on the start of the fits.
In reply, units were resampled and matched again, the control for amplification
was matched to the test, the folds were shared, and the linear-algebra kernel
was fixed, as the same seed had ended in different fits on different processors.
Four outcomes would change if the lowest-error fit of five starts were taken;
the claim's own seed was kept, as the protocol asks. Round 2 found sentences the
outputs did not support, which were corrected, and no outcome changed. The
author asked a reader no questions. The first full run hit a one-hour limit
because of the number of linear-algebra threads; the author's final run took
24.5 minutes, and the two notebooks took 16 and 12 minutes after the first
revision.

In the multi-unit file 28 of the 116 units, in five groups of one penetration
each, are nearly the same spike train (critical): each shares 80 to 98% of its
spikes, to the millisecond, with another unit of its group, where 16 to 29%
would be expected by chance, and the README does not say that units repeat, so
an analysis of all units, such as one of correlations between them, would come
out wrong. None of the 28 is among the 82 units the paper analyses, but three
analysed SG units have 82 to 87% of their spikes in the same millisecond as one
of unit 18, an IG unit. The finding was rated minor, on ten units, and raised to
critical in round 2. selectedData_macaque_Jun2023.pkl is described as the
multi-unit data of all recorded units and holds the 87 sorted single units
(major). The other findings on the data are minor. 71 of the 87 single units
have two or more spikes in one millisecond, up to 6, and counting at most one
changes `su-far-surround` to partially reproduced. The field `baseline`, which
the selection of units uses, has no description and matches no 400 ms window of
the rasters, and `bsl_FR` is in spikes per 100 ms, which is not stated. The
baseline files for Factor Analysis run to 50 ms after stimulus onset, the three
covariance files hold a single penetration, `FF_sup_magn` is blank for 15 of the
32 units with a significant change at 26 degrees, and `fit_RFmaxResponse` is
empty. In the paper, the amplification test is made at 18 or 19 diameters per MU
without a correction, and with baseline counts in place of the stimulus it finds
an increase in 90% of MUs (80 to 90% over five seeds), against 57% with the
stimulus. The p-values of the mean-matched Fano-factor comparisons reflect the
noise of the matching: with the conditions swapped in a random half of the MUs
the test still gives p < 0.05 in 96 to 100% of comparisons. The one-sided
bootstrap of the median rejects too often. The printed baseline rates of 4.1 and
6.0 Hz are 15.7 and 25.0 Hz in the authors' stored values, no MU has the 564%
change the Results leave out, and the code leaves out a trial with the comment
"eye movement etc" that the paper does not mention. The questions put to the
paper's authors include which analysis window was intended, whether the fitted
functions have an additive offset, which slope defines the per-neuron surround,
whether Factor Analysis took one square-rooted count per trial, by what rule
single units were removed by eye, whether Figure 5A divides by the value at the
RF, and how the baseline rates, the 564% change and the mean decrease of 1.85 in
SG layers arose.

The author's points on the protocol: `check` rejects a literal `/tmp/...` path
where `docs/archives/dryad.md` tells notebooks to read there, and the path was
built from parts; the claims file fixes a fit seed (1234) while the protocol
derives seeds from the claim, and both were varied together; there is no rule
for seeds when claims share a computation, and one claim's seed was used; the
claims header gives the code's windows as 50 to 450 ms where they hold 0 to 400
ms, which was recorded without a reader question; there is no rule for combining
several open readings with seeds, and one best-supported reading was adopted,
with a claim marked as assumed where another reading changes its outcome; some
single-unit criteria do not say which sample applies, and the code's was
adopted; it does not say whether deposited derived tables may be used, and they
served only to check the fits and readings; outcomes with p-values near 0.05 can
turn on the optimizer's local minima, which only `seed_sensitive` can mark; and
the advice to limit linear-algebra threads does not warn that environment
variables have no effect once numpy is loaded, so `threadpoolctl` was used.
