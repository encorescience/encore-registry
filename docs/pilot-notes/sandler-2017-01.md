# sandler-2017, Sandler et al. 2017

Four claims reproduced on the dataset, three partially and 24 blocked, 22 for
missing data, `fig2-example-system` for insufficient metadata and
`three-gpdms-sufficient` as `methods_underspecified`. Four outcomes rest on an
assumption, `fig3ab-filter-theta-peaks`, `fig3b-feedback-theta-reduced`,
`fig4a-feedforward-gpdm-shapes` and `fig4b-feedback-gpdm-shapes`: theta as 4 to
9 Hz for the peaks and mode shapes, a zero-padded 1024-point transform and
normalised power for the filter spectra, and filters not scaled before the
decomposition for the modes. Both verification rounds agreed with all 31
outcomes, no outcome changed, and there was no third round. It pins version
21633, the only version listed. The paper, Sandler et al., "Cannabinoids
disrupt memory encoding by functionally isolating hippocampal CA1 from CA3"
(PLoS Computational Biology, 10.1371/journal.pcbi.1005624), records CA3 and CA1
neurons in six rats performing a delayed-nonmatch-to-sample task with and
without THC, fits models with feedforward filters from CA3 to CA1 and feedback
filters of each CA1 neuron's own past, reduces the filters to global principal
dynamic modes (gPDMs), and reports that THC lowers performance, theta power and
the number of connected CA3 and CA1 pairs, and that changes in the filters go
with the behavioural deficit. The claims were written from the version of
record and its supplementary methods without the figures; the paper links no
code. Only claims on the deposited filters could be tested, so the estimation
of the filters from spikes is not, and every claim on behaviour, firing rates,
sample-presentation cells, spike train theta, the share of significant models,
connected pairs or correlation with behaviour is blocked. The seven tested
claims depend on `mvar-significant-models`, which is blocked because the 1068
models and the 66% cannot be checked, though its counts of 2139 feedforward and
707 feedback filters match exactly. THC leaves feedforward theta power (P =
0.34) and the feedforward excitatory index (P = 0.24) unchanged, as in the
paper. The first feedforward mode has 95.2% of its energy in the first 4 ms
bin, the second peaks at 7.81 Hz and the third begins with an inhibitory phase,
though its first bin is slightly positive, which read strictly would make the
claim partial; the third feedback mode has its trough at 7.81 Hz against 8 Hz.
Feedback theta power is 13.1% lower under THC (P = 0.022) against 20.8% (P <
.001). That outcome depends on the spectrum, which the paper does not describe:
75 and 128 points give 19.8% and 19.6%, which would be reproduced, and
unnormalised power does not differ (P = 0.96), which would be not reproduced.
The feedback excitatory index rises by 0.41 percentage points (P = 0.043)
against 3.5%, and P is 0.065 or more if filters near each other in the file may
be related. The average feedback spectra peak at 8.06 and 8.54 Hz, but the
feedforward peak is weak in control and absent under THC, and with theta as 4
to 7 Hz the claim would be not reproduced. Round 1 found that the notebook did
not state how far the feedback theta outcome depends on the transform, that the
peaks seen with each filter's mean removed are artefacts, that the reading used
for the third feedforward mode was not named, and that a test of mode strengths
that could be run was left out; in reply every length from 75 to 256 points was
run, which showed the match to be an effect of the frequency grid, decays
without oscillation were added as a check, both readings were printed, and the
strengths of all six modes were compared. Round 2 found sentences the outputs
did not support, among them one that treated feedback filters as clearly
related to their neighbours, which were corrected. The author's work took about
10 minutes, and the notebook ran in 13 s at first and 20 s at the end. The
first verifier handover left one conclusion and the summary in and was rebuilt,
and the registry's plain check failed on the `/tmp/dryad` path until the helper
module was rewritten in the first revision.

The dataset holds only the estimated filters and modes: the spike trains, the
event times and behaviour of the task, and the models that were not significant
are absent, while the paper's data statement says that all data are on Dryad,
which blocks 22 of 31 claims (major). No filter has a label for its animal,
session, CA1 neuron, CA3 neuron or model, so session averages cannot be formed
and a model's feedforward and feedback filters cannot be put together (major);
neighbouring feedforward filters are more alike than in a shuffled order (mean
cosine 0.247 against 0.153 in control, 0.216 against 0.136 under THC), but the
README does not say what the order is. The columns of `feedforward_PDMs` and
`feedback_PDMs` are in reverse order, column 3 being the first gPDM of Figure
4, and the README does not say so (minor). The deposited gPDMs equal the
singular vectors of the THC filters alone, to numerical precision, where the
paper says that one set was estimated from all control and THC filters; the
modes of all filters differ little from them (cosines 0.979 to 1.000
feedforward, 0.997 to 0.998 feedback) (minor). The paper does not give the
number of Laguerre functions, which the deposited filters show was six, or say
whether filters were scaled before the decomposition, which the deposited modes
show they were not. Four questions are put to the paper's authors: how the
filter spectra were computed, normalised and averaged, how the 3.5% rise in the
feedback excitatory index was computed, by what rule three gPDMs were found
sufficient, and whether the gPDMs of Figure 4 and the strengths correlated with
behaviour were taken from THC filters only.

The author's points on the protocol: `docs/archives/dryad.md` tells notebooks
to read `/tmp/dryad`, but `tools/entry.py` rejects any `/tmp` path; the
protocol blocks any claim that depends on a blocked one, and seven that depend
on `mvar-significant-models` were tested because their filters are deposited;
it has no outcome for a claim with some numbers that match and others that
cannot be checked; it does not cover datasets that hold results in place of
recordings, which was recorded as a deviation on each tested claim; the claims
file does not list the filter spectrum method as open though it changes an
outcome, and it was handled under step 1.6; `dryad.md` asks in one line for
SHA-256 where Dryad lists only MD5 here; and the handover removes only cells
that begin with "**Result:" or "## Summary", which the protocol does not say.
