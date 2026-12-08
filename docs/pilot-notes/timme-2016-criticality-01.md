# timme-2016-criticality, Timme et al. 2016

Thirteen claims reproduced on the dataset, three partially, nine not
reproduced and two blocked, both as too large to run; the claim that also uses
the exponents of Mazzoni et al. (2007) and Friedman et al. (2012)
(`with_inputs`), `fig8-exponents-match-literature`, is counted apart and was
reproduced. No outcome rests on an assumption. The first verification round
agreed with 26 of the 28 outcomes and gave `fig7ab-cb-complexity-susceptibility-peak`
as not reproduced where the record had blocked it as too large, since its
susceptibility half fails whatever the complexity shows, and
`fig10a-complexity-randomization` as not reproduced where the record had
partially reproduced; the author took both, moved `fig7d-cb-branching-ratio-near-1`
from blocked to not reproduced with fig7ab, and moved
`fig12a-swap-preserves-complexity` from not reproduced to reproduced after the
rerun with 100 subsets per size. The second round agreed with all 28, with
caveats on four. After it the author proposed `fig8-exponents-match-literature`
as reproduced, where it had been blocked because the reference values had not
been retrieved, and a third round reviewed that one claim and agreed. The
dataset is pinned as `unversioned`, with the MD5 of `Data.zip`, as CRCNS data
sets have no versions. The paper, Timme, Marshall, Bennett, Ripp, Lautzenhiser
and Beggs, "Criticality Maximizes Complexity in Neural Tissue" (Front. Physiol.
7:425), analyses 435 recordings of spontaneous spiking in dissociated rat
hippocampal cultures (39,529 neurons) and three models (a chain model, a Bethe
lattice and a cortical branching model), and reports neuronal avalanches with
power-law sizes and durations, exponents that satisfy the scaling relation, a
branching ratio near 1, and a complexity that randomizations lower and that
peaks near the critical point in the model. The claims were written from the
version of record and its supplement, with the display equations read from the
PMC MathML; values printed only inside the figures were not read. The analysis
scripts are not published, and the analyses use a Python port of the NCC MATLAB
toolbox the paper cites, listed under `inputs`. The counts, the 6.67 ms median
network ISI, the sub-sampling exponents (tau 2.106 and alpha 2.730 against 2.491
and 2.928 for the full system), the exponent relation, the branching ratio
(median B_new 0.973), the fit ranges and the susceptibility under randomization
reproduce, the last only under N var(A/N) with Benjamini-Hochberg. The median
number of avalanches per recording is 83289 against about 10,000, and only 43
of 435 recordings lie within half a decade of 10^4. The curvature and exponent
claims under randomization are partial, failing under 1-bin and 10-bin jitter.
Most complexity claims fail on one step of the toolbox, the cut at the first
peak of the integration curve, which keeps a median of 10 of 90 subset sizes in
the real data and 74 in shuffled data; shuffling raises complexity by a
relative change of 77.7, against the paper, and without the cut the results
agree with the paper. Complexity was computed on 40 of the 435 recordings to
fit the 60 min notebook limit, and the correlations of Figures S8 and S9 (r
0.902 against 0.23, and 0.060 and -0.107 against 0.296 and 0.197) are not
reproduced. On 200 recordings swapping still leaves complexity unchanged
(uncorrected p 0.933), but Pearson r falls to 0.658, below the 0.7 reading of
strong correlation. The chain model, the Bethe lattice small avalanches and
shuffling in the lattice reproduce; in the cortical branching model the
susceptibility rises at every step to p_trans 0.3 with no interior maximum,
the curvature peaks at 0.25, and the complexity of the sub-sampled models and
the recording-length analysis were not computed. Round 1 found that 10 subsets
per size made the cut complexity noisy and that fig7ab could be judged on its
susceptibility; in reply complexity was redone with 100 subsets per size on 40
recordings in place of 10 on 180. Round 2 found that the claims file sets
unworkable tests for fig5f, figs8 and figs9, cites a claim id that does not
exist and defines no partial outcome for fig10c, which went to a reader as five
questions, that the jitter did not move one spike at a time as the toolbox
does, which was ported and changed no outcome, and sentences the outputs did
not support, which were corrected; it also asked for port fidelity, and the
toolbox's `cbmodel.m` and uncorrected `complexity.m`, run in GNU Octave outside
the notebooks, agreed with the port, while the cut could not be run there. The
first full runs took 46, 32 and 12 min, and about 47 minutes were lost to a
development cell that ran 44.9 min on 4 recordings. The final four notebooks
take about 2 h 20 min, longer than one foreground command, so they were run in
separate calls and there is no single clean-run stamp; in the third revision a
detached full run was killed when its launching command returned, which lost
an hour.

The counts match the paper exactly, and no recording is deposited twice. In 47
of the 435 files, 64 spike times are later than `data.nbins`, which the data
description defines as the length of the recording in bins. Six files hold 21
repeated spike times within one neuron. `data.wave_ClusParams.ref` is 30 in
every file (1.5 ms at the stored 20000 Hz), the detector dead time, while
Methods 2.2 say the dead time was removed, and within-neuron intervals as short
as 0.05 ms occur, so the stored parameter does not describe the sorting that
produced the spikes. Four questions are put to the paper's authors: how
avalanches were counted for Figure 2E, which recordings were excluded for too
few avalanches and with what threshold, how often the complexity cut applied
and whether randomized data were cut the same way, and what p_trans grid was
used for Figure 7.

The author's points on the protocol: it does not say how to classify claims
that are pure simulations, which were tested with `data: dataset` and said to
say nothing about the dataset; it allows `too_large` only where the
computation stopped a claim, and claims depending on one blocked for cost were
given `too_large` with the dependency named; it does not say how to block an
outside input that is public but was not retrieved in time, for which `other`
was used; it does not say how to add result cells written after the full run
without re-executing; running in the foreground with a 60 min notebook limit
forced three notebooks; and its clock check does not fit a dataset with a
single spike-time stream.
