# inagaki-2022, Inagaki et al. 2022, second attempt

Eighteen claims reproduced, three partially, eleven not reproduced and 22
blocked, 20 for missing data and two, `fig5g-ppn-cue-specific` and
`figs6op-dgo-cddelay-shape-cdresponse`, as `metadata_insufficient`; the three
claims that also need the thalamus and SNr units of Guo et al. (2017) or the
DCN units of Gao et al. (2018) (`with_inputs`) are counted apart and blocked,
and the link claim `ccf-coordinates-link`, which the author added, is
partially reproduced. Seven outcomes rest on an assumption, among them the 10
ms smoothing of `fig1f-selectivity-explained` and
`figs1i-activity-explained`, and three are seed-sensitive. The first
verification round disagreed with 11 of the 57 outcomes: the author took
`fig1-selective-neurons` as not reproduced and `fig2-silenced-cell-depth` and
`fig6e-no-lick-and-omitted` as partially reproduced, tested `fig5a` and
`figs5d` through the new link claim, and kept `fig1f`, `figs1i` and
`fig6b-stimulation-triggers-licks` with the disagreement recorded. The second
round agreed with 57 of the 58 outcomes and still held that `fig6b` should be
partially reproduced, as its bootstrap p is 0.0016 with 10,000 iterations;
the author kept reproduced under the 1000 iterations the claims file sets, and
nothing was proposed, so there was no third round. The attempt was made blind
to the first (inagaki-2022-01). It pins version 0.220307.1320; the paper cites
none. The paper, Inagaki, Chen et al., "A midbrain-thalamus-cortex circuit
reorganizes cortical dynamics to initiate movement" (Cell 185:1065-1081),
records ALM in mice doing a tactile delayed-response task and reports that the
Go cue switches ALM activity from a preparatory to a movement mode, that
silencing PT-lower neurons blocks licking, that the thalamus responds to the
cue before ALM, and that thalamus-projecting PPN/MRN neurons respond fast and
are needed and sufficient for the switch and the licks. The claims were
written from the accepted manuscript on Europe PMC; the paper publishes no
analysis code, and the example code holds three plotting scripts and a session
spreadsheet. The mode latencies (D_go 20.5 ms, CD_response 30.4 ms), the
PT-lower silencing of licks, the perturbation block of licks and the loss of
the ALM Go cue response (44 go-up cells, as the paper) reproduce, as does
stimulation-triggered licking, at 0 of 1000 under the claim's seed. Fewer ALM
cells are selective (1404 and 2103 against 1926 and 2641), the selectivity
explained is 39.9% against 65.3 to 76.0% with the 10 ms boxcar, though a 100
ms boxcar puts it inside, and the Figure 2E counts are higher under every
reading. The stimulation-evoked mode switch fails on D_go (p = 0.295) and its
selective parts cannot be computed, and in Figure 7D the control CD_response
change is itself negative. The thalamus, M1, auditory-task, video, whole-cell,
slice, anatomy and muscimol claims are blocked. Round 1 found that the
smoothing came from the claims file and not the Figure 1F passage, that the
coordinates allow midbrain areas to be named, and that several blocked claims
had testable parts; in reply the Allen CCF was added as an input and the
testable parts of `fig3b` and `fig5f` were run as variants (the ALM 1% latency
is 12.0 ms against 25.0 ms). Round 2 found sentences the outputs did not
support, which were corrected, and raised the laser timing finding to
critical. The reconciliation found 11 outcomes that differ from the first
attempt's, and judged `fig7e-attenuation-predicts-no-lick` an error of this
attempt: its bootstrap draws trial indices separately for each array, and
drawing each trial's values together gives p = 0.026 against 0.306. A
question on `figs8c-licks-reduced-after-perturbation` was answered by
amending its criterion, which moved it from not reproduced to reproduced. The
author's work ended at 11:30 UTC; the notebook ran in about 13 minutes at
first, with peak memory 3.2 GB, and 1025 s in the last run. Nothing failed;
the entry's check still reports 2 errors in the earlier record, whose claims
have since changed.

One session, HI159_090418, is deposited twice as byte-identical files in both
published versions and the draft (critical), and the PhotostimulationType
description puts the perturbation laser 600 ms after the Go cue where the
spikes show it starting 600 ms before, as the Methods say (critical). The
dandiset holds only the tactile-task recordings of ALM and midbrain, so 21 of
the 57 claims lack their data (major). 19 midbrain sessions hold fewer units
than the paper's spreadsheet, 2442 against 2808, while the ALM counts agree
(5526) (major). Midbrain units are labelled only "MB" or "SC", and their
coordinates, described as mm from bregma, read as Allen CCF micrometres;
316 of 2442 midbrain units have no coordinates (major). Only the first lick is
given, and the 6126 early-lick trials have no trial type, which leaves every
stimulation-triggered lick without a direction or trial type (major).
PhotostimulationType 9, 8801 midbrain trials, is described only as "All other
conditions used mainly for exploration", and no column names the tone (major).
Trial start and stop times are 0, session HI208_070519 has 5607 spikes in a
trial not in its table, and the waveform series index the electrodes from 1.
The paper gives 3 unilateral mice in the Results and 4 in the Figure S6G
legend; the dandiset holds 3. All twelve findings of the earlier attempt are
still present. Six questions are put to the paper's authors: the smoothing of
Figures 1F and S1I, the cells and window of Figure 2E, the 21 sessions of
Figure 6E and the trial types of its lick trials, the single-neuron latency
test, the rate period, inclusion test and sessions of the session-based
analysis, and the trials and windows of Figures 7E and 7F.

The author's points on the protocol: the severity table rates a double deposit
critical though the file's own name shows it, and it was rated critical; it
does not say which of the trial split and the bootstrap to vary over the five
seeds, and both were varied; `figs5d` was blocked only by reusing `fig5a`'s
method; for Figure 1F a reading was adopted as an assumption where the
readings straddle the paper's value; it is unclear whether `measured` is due
for a claim with no expected values; and the figs8c criterion could not work
with first-lick data, so it was tested as written and a reader asked.
