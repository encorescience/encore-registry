# aksenov-2026, Aksenov et al. 2026

Fifteen claims reproduced on the dataset, two partially and one not
reproduced, and none blocked; the link claim `lfp-band-order-link`, which the
author added to show from the paper's code repository (commit cb6269c) that
the deposited LFP files are its CSVs column for column, so that the README's
band order applies, is counted apart and reproduced. One outcome,
`fig4-mua-model-synchrony-needed`, rests on an assumption: that within an
iteration of the MUA model the same 90 surrogates and weights serve every
sample size. Two are marked seed sensitive. The first verification round
agreed with all 19 outcomes, as did the second; after the second the author
proposed changing `lfp-delta-exceeds-chance` from not reproduced to
reproduced, and a third round reviewed that one claim and agreed. It pins
version 0.251225.2239, the version the paper cites and the only published
one. The paper, Aksenov, Doubovikov, Serdyukova, Gascoigne, Miller,
Drobyshevsky and Linsenmeier, "Assessing chance in neuro-vascular
interactions" (NeuroImage, 2026, 121676), records tissue PO2, single units
and LFP in 43 ten-minute resting state experiments in the barrel cortex of
11 awake rabbits, tests rolling window correlations with PO2 against AAFT
surrogate experiments and a Bayesian estimate of the chance rate, and
reports that 15 of 43 experiments have a Bonferroni-correlated neuron
against about 5 by chance (p_null 0.124), that of seven LFP bands only delta
exceeds chance, that surrogates correlate in every band, that bulk activity
does not track PO2, that a model of MUA needs about 30% or 50% of units
synchronized, and that clusters of participating neurons predict PO2 better
(Figure 5I). The claims were written from the version of record without its
figures or supplement, with the code read at commit cb6269c; the paper
leaves open which window defines a correlated experiment, the size of
surrogate experiments, the Lasso penalty, the SI threshold and the
participation threshold, and each is run under two readings. The dataset
holds the processed 2 Hz series only, equal to the repository's CSVs in all
86 files. The neuron count reproduces exactly (638 in 43 experiments). The
prevalence claim is partial: at the best-fit window 13 (L-a) or 16 (L-b) of
43 experiments are correlated, against a surrogate mean of 5.13 or 5.92 and
a MAP of 0.1193 or 0.1377, with binomial p below 0.05 under every reading
but no reading with all three values in tolerance; in any window (W-b) 42 of
43 are, and the W-b surrogate experiments, estimated at over 12 hours, were
not run. Of the four extra seeds, only seed +4000 under L-a puts the count
in tolerance, and its 10 iterations leave its surrogate side unsettled.
`su-significant-neurons` is partial with 20 or 21 neurons but windows
covering 6.0% or 7.4% of the recording, not about 10%. The six bands that
should not exceed chance do not, also at the paper's own recorded counts, and
the surrogate claims of Figure 1 reproduce, the histogram value (0.18 against
0.22 +/- 0.041) depending on the draw (0.08 to 0.24 under the other
seeds). Figure 3 was tested on mean single-unit activity only, as the dataset
has no MUA. The MUA model reaches the threshold at 0.233 and 0.444 of units
against 0.30 and 0.50. Figure 5I reproduces with p = 0.015 (L-a) and 0.048
(L-b) against the paper's p < 0.0009, reverses with the code's threshold of
0.3, and cannot separate participation from cluster size. Round 1 found that
the recorded LFP counts fall below Table 1 in 5 of 7 bands while the
surrogate side matches, that the W-b surrogates and the code's p-value null
were not run, that the recorded count depends on the seed, that some
single-unit series lack a rate, and the cluster-size confound; in reply the
paper's run log was read from its code notebook, the code's null was run as a
variant in a new seeds notebook, which changed no outcome, and the experiment
16 timestamps became a finding. Round 2 found sentences the outputs did not
support, among them that all files equal the repository's CSVs when only the
LFP files had been compared, which were corrected, asked for the seed
sensitive flag on `su-bonferroni-experiments`, which was added, and named the
check that found the within-file pairing of finding 11; with the bands paired
with their own PO2 the delta count is 18 (L-a) or 16 (L-b), p 2.0e-6 or
4.1e-5, and round 3 agreed with reproduced, which rests on that re-pairing.
The first full run took 93 min (main 44, LFP 21, every-window 18, MUA 9) with
memory under 1 GB, and the later full runs took 1 h 49 min and about 1 h 30
min; a pickle cache of the loaded files was added to fit the run in the
2-hour limit of one foreground command. Nothing failed.

Within each LFP file except experiment 1 the band series and the PO2 come
from different recordings (critical): the bands of PO2_LFP_NWB/sub-exp-k go
with the recording filed as PO2_SU_NWB/sub-exp-k, while the PO2 beside them
is that of the k-th single-unit experiment in text order (1, 10, 11, ..., 19,
2, 20, ...). This numbering is a finding of its own (critical): the PO2 of
the two folders matches at a shift of 2 samples (r 0.99984 to 1.0), the two
copies filed under one subject agree only in experiment 1, and the
same-number pairs correlate at a median of 0.012. On the files as deposited
the paper's LFP test gives near-chance counts (delta 9 or 10 of 43, no band
above chance, no experiment correlated in more than 2 bands, where the
paper's run log has one in 6 and four in 3); re-paired, the counts come close
to Table 1 and experiments reach 4 bands. The files carry nothing that shows
the mismatch, and the repository's CSVs have the same pairing. The band
series are named lfp_band_1 to lfp_band_7 without their frequency band, which
comes only from the repository's README (major). Each experiment is filed as
its own subject (43 subjects) where the paper reports 11 rabbits, with no
field giving the animal (major). The dataset holds only the processed 2 Hz
series: the spike times, raw PO2 and LFP and the MUA of Figure 3 are not in
it, and the band envelopes are not z-scored as the Methods say (median SD
0.0024 to 0.097 a.u.) (major). The single-unit file of experiment 16 stores
timestamps that from 100 s on advance by 1 s every second sample (499 pairs
share a time), so its 1200 samples end at 600 s, though the samples are 2 Hz
(minor), and session_start_time is a placeholder, 2020-01-01 at a minute
equal to the experiment number (minor). The code departs from the Methods in
five places: the Lasso penalty, the participation threshold (0.15 against
0.3, which reverses Figure 5I here), the SI threshold (0.05/M with 1000
surrogates against 0.05/M^2 with 100), the surrogate experiments of 15 or
fewer units, which the code skips, and the null of a surrogate experiment's
p-value, which in the code raises the surrogate mean from 5.20 to 8.70 under
L-a and S-a. In the paper, the single-unit p = 6.53e-6 equals P(B(43, 0.124)
>= 17), not >= 15 (1.2e-4), and Table 1 gives theta the same surrogate mean
as alpha with a MAP of 0.110, which is not 4.25/43. Five questions are put to
the paper's authors: whether a correlated experiment needs a significant unit
at the best-fit window or in any window, how the 10% of recording time is
measured, which surrogates and correlation matrix the mixed MUA model uses,
whether the LFP series analysed for Table 1 were paired with the PO2 of
single-unit experiment k, and which window the null of a surrogate
experiment's p-value is built from.

The author's points on the protocol: the rule for testing several seeds was
too costly here, and the four extra seeds were run with 10 or 25 iterations
in place of 100; any edit to an entry, even to markdown, forces a full re-run
of about 93 min, so writing the conclusions from the executed numbers costs a
second run; it has no rule for recording a reading too costly to run in full,
and the recorded side of the every-window reading was run with an estimate
for the rest; neither `with_labels` nor `kind: link` says who sets `data:` on
existing claims; and a data finding that affects no claim has no stated way
to be rated, so the file numbering was rated critical by the "filed under the
wrong subject" example.

---

The paper's main findings mostly hold up in this data: more rabbit cortex experiments have a neuron correlated with tissue PO2 than surrogate experiments give by chance, only delta of seven LFP bands exceeds chance, and participating neuron clusters predict PO2 better. The delta result needed each LFP file's bands paired with their own recording's PO2, as the deposited files pair them with another experiment's. The single-neuron counts match only in part, as the paper leaves the defining time window open, and the cluster result cannot separate participation from cluster size. The model of how much synchrony multi-unit activity needs did not reproduce under the reading taken. Bulk activity was tested without multi-unit data, which is not deposited.
