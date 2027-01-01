# freedberg-2020, Freedberg et al. 2020

Five claims reproduced on the dataset, eight partially and three not
reproduced; none is blocked. All 16 outcomes rest on an assumption, as the
paper links no code and leaves open the pointwise test, the baseline value,
the Hjorth neighbours, the treatment of removed channels and the components
rejected by eye, which give 64 combinations; where a criterion asks for one
combination the best of the 64 decides, and elsewhere the main readings do.
Three are marked seed sensitive: `fig5-repeatability-duration`,
`fig6-no-common-early-epoch` and `hjorth-does-not-change-results`. Both
verification rounds agreed with all 16 outcomes and nothing was proposed after
the second, so there was no third round. It pins version 1.0.2. The paper,
Freedberg et al., "Identifying site- and stimulation-specific TMS-evoked EEG
potentials using a quantitative cosine similarity metric" (PLoS ONE,
doi:10.1371/journal.pone.0216185), gives 20 healthy volunteers active and sham
single-pulse TMS over left M1, left posterior parietal cortex (PPC) and right
DLPFC, compares the scalp patterns of the evoked potentials (TEPs) by cosine
similarity, and reports that only components before about 80 ms differ across
sites and between active and sham. The claims were written from the version of
record, with values read off Figures 5 and 6 where the text gives none. Every
claim could be tested. The maps of the six conditions converge as described
(mean correlation 0.11, 0.03 and 0.05 at 20, 40 and 60 ms, 0.88 at 80 ms and
0.92 to 0.93 from 100 to 200 ms), repeatability peaks at 22, 19 and 19 ms, and
it drops at a mean of 137 ms against 136. The other two reproduced claims have
thin support: `fig6-similarity-decay` holds in 1 of 64 combinations (273.2 ms
against 263) and `fig6-m1-dlpfc-dissimilar-until-112` in 2, while the main
combination gives 203 ms and 60 ms. Among the partial outcomes, active
amplitudes are 13.0, 12.5 and 25.8 uV against 13.9, 12.9 and 23.0, sham is
below active at every site but 11 to 13% under the paper's values, and a first
epoch common to all six comparisons appears in 2 of 64 combinations and a
second in none. `fig5-repeatability-duration` and
`early-components-site-specific` are not reproduced because of the wording of
the Methods and not for an absent effect: clusters are sized by summed
p-values, as the paper says twice, which can drop a strong cluster, such as
the M1 one from 15 to 277 ms. The usual summed statistic, shown as a variant
that does not decide, would change three of the 16 outcomes, making the first
of these partial and `early-components-site-specific` and `fig6-rise-onsets`
reproduced. `fig6-early-similarity-by-comparison` is not reproduced, as
M1-DLPFC has early similarity where the paper has none and two comparisons
that should have it do not. Four outcomes also depend on what the first ICA
round rejects: with only the pulse rule on, as in the example script of the
TESA toolbox, the sham amplitudes (11.0, 12.5 and 17.2 uV) would be
reproduced, early similarity and the M1-DLPFC onset partial and the rise
onsets not reproduced. The author put that reading to a reader in
`questions/freedberg-2020.yaml`, who left the claims file as it was, so it
does not decide. Round 1 found that 44 of the 185 entries of the author's
review of components by eye were not applied, that the summed p-values drop
strong clusters, that the best of 64 has no allowance for the number tried and
that the ICA reading needed disclosure; the cause of the first was a
covariance summed in single precision, which left up to five components of
rounding noise per recording, and its correction changed no outcome. Round 2
found counts in the text that differed from the outputs, traced to numerical
libraries that choose their routines by processor, and statements that were
too strong; the arithmetic was fixed, the statements were corrected and a
check with other rounding was added, in which no outcome compared changed but
up to 5 of 64 combinations did. The author's notebook took about 26 minutes
and streamed 48 GB, and the last run took 39 minutes. No full run failed.

All findings on the data are minor. The dataset has no README, participants,
events or electrodes file, the event R128 that marks the pulses is not
described, and age, sex, stimulation intensity and the order of the sites are
missing. All 120 `.set` files name a data file that is not in the dataset, so
a reader that follows the header fails until it is given the `.fdt` with the
`.set` file's own name. The active M1 recording of sub-07 has 104 markers and
101 usable pulses, where the paper gives 150, and nothing says that it is
short. Nine R128 markers in four recordings (sub-02, sub-07 and sub-15 active
M1, sub-19 active PPC) have no TMS pulse behind them and are not flagged. In
five recordings, of sub-05 (two), sub-10, sub-18 and sub-19, an electrode is
at the amplifier's limit for over half of the time before the pulses, with no
status column to say so. In the paper, the cluster test as described does not
reliably give Figure 5: under the first seed none of the 64 combinations keeps
all three sites from 15 ms, where 59 do with the summed statistic. The Results
give a first onset of about 30 ms to active-to-active and about 89 ms to
active-to-sham comparisons, and Figure 6 shows the reverse; 14 of 64
combinations have the order of the figure and none has the means of the text.
The questions put to the paper's authors are whether clusters were sized by
p-values or by the test statistic, with which pointwise test and baseline;
which channels and components were removed, by which rules, whether the
channels were interpolated and which Hjorth neighbours were used; how the
latencies of 136, 90 and 196 ms and the peak-to-peak amplitude were measured;
and which order of first onsets is meant.

The author's points on the protocol: taking the best of several combinations
is defined only for "reproduced", and it was applied to partial outcomes too,
where the share of combinations could be asked for; it is unclear when
`assumed` applies to such an outcome, and it was set for all of them; the
paper's literal test conflicts with the article it cites, and the claims file
was followed with the other test shown beside it; seeds are given per claim
though many claims share curves, and the seeds of two claims were used for
those that share them; seed sensitivity is not defined for a best-of outcome,
and the outcome was compared across seeds though the combinations behind it
can change; the rule against embedded numbers conflicts with a review by eye,
which was kept as a list in `tep.py` with fingerprints checked against the
data; `measured` cannot hold a missing value, and it was left out where an
expected quantity had no result; the drop claim needs an end of significance
that the test does not give, and the summed statistic's end was used with the
paper's run as well; the ban on downloads does not mention derived results, of
which about 4 GB were cached during development; and any edit to the text
forces a full re-run, which cost 26 minutes for one count in a markdown cell.
