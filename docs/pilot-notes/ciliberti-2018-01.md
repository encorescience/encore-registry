# ciliberti-2018, Ciliberti et al. 2018

21 claims reproduced, 8 partially, 5 not reproduced and 3 blocked: one,
`figs1-2-stress-test-scaling`, for missing data, and `fig1c-compression-run-decoding`
and `fig1d-compression-map-changes` as `other`, because the paper's compressed
kernel density estimator was not reimplemented. Eight outcomes rest on an
assumption, among them `fig1e-added-latency`, on the Falcon time stamp marking
the first sample of its bin, and `fig4b-sensitivity-specificity` and
`figs5-thresholds-tradeoff`, on the rule for splitting long bursts. The first
verification round agreed with 30 of the 37 outcomes. It gave
`fig1e-added-latency` and `run2-bursts-at-reward` as partially reproduced where
the record had reproduced, and the author took both; it gave `replay-fraction`,
`fig4b-for-fdr`, `fig4b-unbiased-measures-above-chance` and
`table4-run2-lower-mua` as not reproduced and `figs5-3-window-tradeoff` as
partially reproduced, and the author kept partially reproduced and reproduced,
as these criteria give no rule for a partial outcome. The second round agreed
with all 37, and nothing was proposed after it, so there was no third round.
CRCNS does not version its data sets, so the attempt pins `unversioned`. The
paper, Ciliberti, Michon and Kloosterman, "Real-time classification of
experience-related ensemble spiking patterns for closed-loop applications"
(eLife 7:e36275), decodes hippocampal replay content live with a clusterless
Bayesian decoder running in Falcon on tetrodes in CA1 of one rat, over three
sessions of maze running (RUN1, RUN2) and rest (REST), and compares the online
detections with an offline reference set of 3506 bursts. The claims were
written from the version of record and the paper's analysis code at commit
d29a411; no PDF was supplied, so no value was read from a figure. The burst
counts, durations and rates reproduce with a detrending span of 750 samples of
1 ms, the 2123 online hits and the 1854 inside bursts match the paper exactly,
and the 12 per-epoch detection latencies equal Table 2's to the hundredth. The
added latency has a median of 1.000 ms and a 95th percentile of 1.750 ms,
lower than the paper's, so it is partial. Content accuracy reproduces (median
0.922), and so do sensitivity and specificity, with a thin margin (0.707
against a lower bound of 0.702). The replay labels recomputed from the stored
posteriors give more replay in REST than the paper (0.216 against 0.185 under
every reading) and fewer joint events (0.140 against 0.258 under the main
reading, and none of the four split readings within tolerance), and the
claims built on them fail: Table 1's replay counts (6 of 12), Table 3 (25 of
42), Table 4 (7 of 30), with FOR higher than the paper's in every epoch. Models
from at most 5 laps per arm decode RUN2 with median errors of 12.08 cm or
more, and the relative latency moves by more than 10% along the threshold
sweeps. Of the Figure 6 claims, the rise in MCC from 10 to 14 tetrodes is
smaller than from 1 to 10, and run decoding error and MCC correlate at -0.670
in REST and -0.625 in RUN2, beyond the claim's |r| < 0.5. Round 1 found that
the random model of Figure 2 misread the legend, that the Methods' split rule
had not been run, that `fig1e-added-latency` used session 1 only, that bursts
with no position had not been placed, that the 20 ms threshold was scaled for
10 ms bins, and that the four Figure 6 claims, then blocked as too large to
run, could be run; in reply each was done, which moved
`fig2bd-detected-bursts-higher-scores` and `figs5-thresholds-tradeoff` to
reproduced, and a new notebook tested the Figure 6 claims on 579 subsets under
five seeds. Round 2 found sentences the outputs did not support, among them
the Falcon member counts, the loading time and that all latencies matched
exactly, which were corrected, and in reply an output of label diagnostics was
added, which narrows the cause of the label difference without finding it. The
first run took 6.5 min for the main notebook and 16 min for the decoding
notebook; after round 1 the three notebooks took about 23, 16 and 12 min, and
loading the data took 818 s in the reviewed run and 1949 to 1970 s in the
later runs. Nothing failed in the final run; during development the online
grids of sessions 1 and 3, of 253 and 252 bins, were garbled until each file's
header was parsed.

The paper's replay labels are not in the data set, so the REST excess and the
missing joint events could not be traced burst by burst, and two questions on
how the labels were made remain with the authors. The preprocessed REST epochs
of all three sessions hold a single video sample, with no position or speed,
though the descriptor lists them (minor). Events.nev, with the detection TTLs,
is in the preprocessed archive for session 1 only; for sessions 2 and 3 it is
only inside the raw Neuralynx archives (14.2 and 12.5 GB), as are the
info.yaml files with the epochs (minor). Session 1 has two Falcon REST runs,
sleep1 and sleep2, which the descriptor does not mention; only sleep2 lies in
the REST epoch, and Events.nev holds 116 detection TTLs from sleep1 (minor).
The linear position is missing in 28 to 39% of the RUN1 and RUN2 video
samples, and 975 of the 2185 RUN2 bursts start without one, with no word on
when it is missing (minor). The stress-test recordings are not in hc-19: no
member of the three Falcon archives (457, 361 and 348 members) names them. In
the paper, the detrending span is "7.5 s (750 samples)" for a 1 ms histogram,
and the deposited parameters and the recomputed durations both point to 750
samples of 1 ms. Three questions are put to the paper's authors: the split
rule for long bursts and the line fit's normalisation, the arm bins of the
stored posteriors and the bias max shuffle, and, for Table 4, which live MCC,
which N and whether the test is one- or two-sided.

The author's points on the protocol: the time rule names only `too_large` for
claims cut by time, so fig1c and fig1d, not started for lack of time, were
recorded as `other`; `docs/archives/crcns.md` describes zip files where hc-19
holds tar.gz archives, which must be streamed up to the member needed, about
20 min for each raw archive; the five-seed rule is costly when one random step,
here the replay labels, feeds many claims, and one cell re-runs the label-based
values under all five seeds; and the clock check suggests decoding the task
variable from shifted labels, where TTLs were checked against Falcon's own
detection records instead.
