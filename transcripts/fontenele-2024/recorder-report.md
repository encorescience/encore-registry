# fontenele-2024, Fontenele et al. 2024

Twenty-three claims reproduced on the dataset, six partially and seven not
reproduced; the two claims that also use the paper's simulation code (Figshare
24530434, `with_inputs`) are counted apart and both reproduced, and of the six
on data elsewhere, five on the model alone and one on Table S1 of the
supplement, four reproduced and two partially. No claim is blocked. 31 outcomes
rest on an assumption, in most cases the exponents the power-law fit allows (0.9
to 3.5, with more than 20 events), which the paper does not give and which were
taken from a later routine by the same authors, `plfit2023.m`. The first
verification round agreed with 38 of the 44 outcomes; the author changed four of
the other six to partially reproduced (`fig1g-crackling-noise`,
`figs3-discard-top-loadings`, `fig3gh-isi-units-more-consistent` and
`tables1-previous-studies`, first blocked because the table is a picture and now
read by character recognition) and kept `fig1ei-five-pcs-keep-criticality` as
reproduced and `figs3-discard-half` as not reproduced. The second round agreed
with all 44, and nothing was proposed after it, so there was no third round. It
pins version 1, the only version. The paper, Fontenele, Sooter, Norman, Gautam
and Shew (Science Advances, eadj9303), records up to 247 units in the motor
cortex of awake mice and reports that avalanches of the population activity
follow power laws and the crackling noise scaling law, that this critical
dynamics lies in a subspace of a few leading principal components (PCs), that it
shows only when spikes are counted in coarse enough time bins, that a
desynchronized subspace coexists with it, and that a near-critical Hawkes model
gives the same results. The claims were written from the version of record and
its supplement. Every claim on the recordings was tested on the 11 deposited of
the paper's 19, so the 208-unit example of Figure 1 could not be tested and its
claims were judged on all recordings; the number of mice and the split of single
and multi-units could not be tested either. The size and duration ranges of the
full population sum are at least 1.5 decades in 10 of 11 recordings, the first
PCs keep that range and removing them ends it by 13 PCs in 10 of 11, and the
size range stays below 2 decades for bins under 10 ms and reaches 3.32 above.
The critical subspace has larger variance (11 of 11), skewness, correlation time
(0.25 s against 0.05 s) and pairwise correlations than the desynchronized one,
though the latter is close to Gaussian in only a minority of recordings, and
`fig4g-wheel-speed` meets its criterion with medians of 0.003 and 0.001 under the
paper's filter, so its support is the unfiltered result (0.096 against 0.037).
The critical dimension is not reproduced: the largest is 17 against 13, and 7 of
11 recordings exceed 3. Activity rebuilt from PC 6 up falls below 1.5 decades in
size in 4 of 11 recordings, so `fig1ef-rest-not-power-law` is not reproduced.
The unit counts, the mean rate (1.79 Hz against about 3), the PCs needed for 95%
of the variance (51.0% against 45%) and the variability of the spike count do
not match, which the record does not take as clean evidence against the paper, as
the deposit is not the paper's sample. `fig1g-crackling-noise` turns on whether
whole-number sizes get a continuous or a discrete likelihood,
`fig1ei-five-pcs-keep-criticality` holds in 6 of 11 recordings, the sixth at
9.94% against a 10% limit, and `figs3-discard-half` misses 0.8 with 0.798 under
the claim's seed, while the mean over five seeds is 0.802. The bounds of ref.
38, the method the paper says it built on (0.7 to 2.0), would change seven
outcomes, among them fig1g, fig1ef-rest and the critical dimension. The model
claims reproduce with a baseline rate of 6 shared by the whole network, as the
paper's code has it, except `figs6-model-subsampling`, which is partial. Round 1
found that the choice of bounds decided several outcomes, that the authors'
routine had not been run whole, that exponents sitting on a bound were averaged
as estimates, that the wheel's alignment with the spikes was not established and
that Table S1 was wrongly blocked; in reply a port of the whole routine, a fit
with every pair of cut-offs, counts without the exponents on a bound and
correlations at shifts from -30 to +30 s were added. Round 2 found sentences the
outputs did not support, among them repeats with ref. 38's critical dimension
that had not been run and an incomplete list of the outcomes its bounds change;
the repeats were run and the text corrected, and no outcome changed. The author
asked a reader no questions. The two notebooks ran in 5.9 and 6.1 min at first
and about 7 and 6 min at the end. Before the handover a cache in the author's
scratch scripts was found to have reused the wrong simulations for one model
claim, whose text was corrected with no change of outcome.

47 pairs of units within a recording share more than half of the smaller unit's
spikes within 0.5 ms, where chance is below 1% (critical): 6 pairs share every
spike and 18 at least 95%, recording 5 has 17 pairs and recording 3 has 8, and
only recording 6 has none. The smaller unit appears to hold another unit's
spikes, which inflates unit counts (by 16 of 127 in recording 5); leaving these
units out changes two critical dimensions but not the outcomes of
`fig1k-critical-dimension` and `fig1c-pcs-for-95-percent`, the only ones checked.
Printing all 47 pairs in round 2 corrected the finding, which had said that unit
253 of recording 5 shares all its spikes (it shares 3969 of 3973) and that
pairwise correlations are inflated in general (a recording's mean changes by less
than 0.001). The deposit holds 11 of the paper's 19 recordings, without the
208-unit example and the one with 247 units, and none of the analysis code the
paper says is there (major). Every one of the 1251 units has at least 100 spikes
and none fires above 10.0007 Hz, which looks like a selection that neither the
README nor the paper mentions (major). No file says which of the 4 mice a
recording comes from, when it was made, or which units are single and which
multi-units (major). Wheel speed has no unit, and each wheel file ends 18.8 to
18.9 s before the last spike; the correlations do not support an offset start of
that size, but alignment could not be established in recordings 1 and 2 (minor).
As the Methods word it, the goodness-of-fit rule accepts exponential data over 4
decades, and with no bounds on the exponent no recording has a critical
dimension. The model's equation gives every unit a baseline rate of 6 where the
code divides that number by the number of units, a factor of 10^4, and only the
code's version reproduces the findings. In `mhpSim.m` the branch for local
connectivity does not appear to give the simulations of Fig. S7 as deposited,
from reading the code, and the function it calls, `getLocCon.m`, is only in
version 2 of that deposit, while the paper cites version 1. The Fig. S3 legend
says 23 neurons were excluded as the top 4 for each of 5 PCs, which is at most
20. The questions put to the paper's authors are the bounds on the exponent and
the least number of events, whether the likelihoods were discrete or continuous,
whether the scaling slope was fitted to single avalanches or to mean sizes,
whether the critical dimension is the first drop below 1.5 decades, how many
neurons were excluded per PC, what the extremes of the coefficients of variation
are taken over, whether engaged neurons were found from their original counts,
how consistency across recordings was judged, and whether the activity was
filtered before it was correlated with wheel speed.

The author's points on the protocol: it does not say which source to prefer when
the authors' later code and the paper's cited method give different bounds, and
the later code was used with both reported; it does not say how to pick the main
reading of an open detail when readings disagree, and it was fixed before the
outcomes were seen; counts out of 19 had to be scaled as shares of 11
recordings; `measured` cannot mark an expected value that cannot be tested, and
it was left out for `recordings-and-units`; no blocking reason fits a table that
exists only as a picture, and `data_unreadable` was used at first; a criterion
can pass on a negligible effect, as `fig4g-wheel-speed` does with a correlation
of 0.003; an outcome can be decided by the claim's own seed alone, as for
`figs3-discard-half`; and the claims file cites version 1 of the simulation code,
which lacks the connectivity function, so version 2 was used and listed as an
input.

---

In the 11 of 19 recordings deposited, much of the paper's main picture held up: neuronal avalanches follow power laws, the leading principal components carry them, and they need coarse enough time bins. The contrast with a desynchronized subspace and the match to a near-critical model also held up, though a clear link to wheel speed appeared only without the paper's filter. The critical subspace was not as low-dimensional as reported, and activity without the first five components kept a wide range of avalanche sizes in most recordings. Both results are sensitive to the power-law fit's exponent limits, which the paper does not state. The crackling noise scaling law held only in part, depending on unstated details.
