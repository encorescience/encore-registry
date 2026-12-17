# jacobsen-2022, Jacobsen et al. 2022, second attempt

Six claims reproduced, one partially, none not reproduced and 22 blocked, all
for missing data. Four outcomes rest on an assumption:
`fig5c-functional-cell-types` on a shuffle that shifts the spike train by at
least 20 s, `fig5c-example-cells` on a different day-17 laser epoch for each of
its two day-17 cells, `figs3-stable-input-cell` on the first 1800 s of tracking
as the open field and on the six units of mouse 70375 being one cell, and
`mec-inputs-from-two-weeks` on the TTL onset as the pulse time. The first
verification round agreed with 28 of the 29 outcomes and gave
`figs3-stable-input-cell` as reproduced with a caveat where the record had
partially reproduced; the author took it. The second round agreed with all 29,
and nothing was proposed after it, so there was no third round. The attempt
was made blind to the first (jacobsen-2022-01), and the reconciliation found
one changed outcome, `figs3-stable-input-cell`, from partially reproduced to
reproduced, caused by a reading (high confidence): both attempts measure the
same values, and this one takes the open-field rate over the first 1800 s,
which the earlier one showed but did not adopt because it had been found from
the expected values. It pins DANDI version 0.220506.1516, the version the paper
cites, and EBRAINS v1, whose nine NWB files are byte-identical to DANDI's. The
paper, Jacobsen, Nair, Obenhaus, Donato, Slettmoen, Moser and Moser, "All-viral
tracing of monosynaptic inputs to single birthdate-defined neurons in the
intact brain" (Cell Reports Methods 2, 100221), targets single
birthdate-defined hippocampal cells with in utero Cre, a helper virus and
rabies, counts their starter and input cells by histology, and identifies the
function of input cells in the medial entorhinal cortex (MEC) by optogenetic
tagging with RABV-ChR2-YFP in two mice and by two-photon imaging. The claims
file was brought up to the protocol from the file of 2026-11-15, keeping its
ids and adding `fig2b-inconclusive-similar-trend`, for 29 claims; its writer
could not render the PDF and carried over the values read from figures, which
the claims check confirmed on rendered pages, making five corrections. The
paper reports no code of its own, so the scores, thresholds and tuning curve
come from Rowland et al. (2018), which its Methods cite, and the archdata code
linked there. Only the seven optogenetic tagging claims could be tested; the 20
histology claims and the two imaging claims are blocked. With the pulse at the
TTL onset and the first event of each laser epoch left out, the printed
latencies and fidelities come out to their precision: T1 C89, a grid cell on
day 19, at 2.75 ms and 40.73%, and all nine values of the Figure 5C example
cells, T1 C57 on the second laser epoch of day 17 and T1 C52 on the first; with
one epoch for both, 7 of 9 match (8 of 9 pooled). Under the offset reading T1
C89 is at 1.70 ms and not responsive. Grid cells (T1 C50 1.014, T1 C89 0.881),
a head direction cell (T4 C16, mean vector length 0.912) and a border cell (T4
C50, 0.482 against 0.221) are found under shifts of at least 20 s; taken
literally, Rowland's "± 20 s" puts the border threshold at 0.495 and finds no
border cell. The Figure S3 cell responds in all six sessions at 2.50 to 3.05
ms, and all 18 values match over the first 1800 s, against 17 of 18 over the
whole tracked period (0.899 Hz against 1.06 +/- 0.106). `figs4-nonresponsive-cells`
is partial: the three cells do not respond and their rates match, but the
paper prints a head direction score of 0.81 and a mean vector length of 0.90
for T4 C16, which Rowland et al. define as one measure, here 0.912, and the
tuning peak is 10.62 Hz against 9.02; 8 of 32 binning, smoothing and speed
filter choices put the mean vector length and the peak within tolerance, none
the head direction score with the peak. The earliest responsive session is day
14, the first in the dataset, so an earlier onset cannot be seen. Round 1
found that the border cell rests on the shuffle reading and the example cells
on the epoch per cell, that dropped shuffles were not counted, that the
figs4 combined check mixed the two tolerances, and that day 14 session 2 might
use only its first 275 pulses; in reply the dropped shuffles (at most 2 of 200
under the claim seed), the shuffled distributions and the grid cells'
autocorrelograms (r60 and r120 0.69 to 0.72) were printed, the first 275 pulses
gave the paper's 2.95 ms and 48.00%, the check was fixed, the count of blocked
claims was corrected to 22 of 29, and a question on figs4 went to a reader in
`questions/jacobsen-2022.yaml`. Round 2 found sentences the outputs did not
support, among them that the shuffled scores fall with the size of the shift,
which holds for T4 C16 (rho -0.94), weakly for T4 C50 and not for the grid
cells, and a train structure no output printed, all corrected; it noted that
`mec-inputs-from-two-weeks` uses the unwidened 2 to 4 ms band, which went to a
reader as a second question. The author's session ran from about 01:25 to
01:53 UTC, and the notebook ran in 302 s at first, 4 min of it for the
shuffles, with peak memory 395 MB, 7.8 min after round 1 and 463 s at the end.
In the second revision one run failed after 11 s when the EBRAINS data proxy
returned a response without its file list, and the next passed unchanged.

The datasets hold only the optogenetic tagging recordings, and of these a
curated subset, seven cells in nine sessions, the example cells of Figures 5C,
S3 and S4; the histology behind Figures 2 to 4, S1 and S2 and Tables S1 and S2
and the two-photon imaging of Figures 6 and 7 are in neither and are not
deposited elsewhere, so 22 of the 29 claims cannot be tested (major). No file
marks the open-field part of a session, as the epochs table holds only the
laser epochs; in sub-70375 day 14 session 2 the tracking lasts 2722 s, and the
cell's rate is 0.899 Hz over it and 1.064 Hz over the first 1800 s, the 1.06
of Figure S3B, and spikes also fall in periods no epoch describes (major). The
positions of sub-58313 day 17 span about 75 by 74 cm, against 92 to 97 cm in
the other eight sessions, and the files cannot tell a smaller arena from a
different scale (major). The LFP timestamps restart at 0 two to four times in
every file, so they run from 0 to about 1800 s while the samples span 2041 to
3263 s; no claim uses the LFP, and the finding was lowered from major to minor
in round 2. The first onset event of every laser epoch falls on the epoch's
start and lasts 45 ms to 1.9 s, against 1.00 to 1.13 ms for the others, and the
paper's fidelities are reproduced only without it (minor). Unit ids encode
tetrode times 1000 plus the cell of the figures, which no field states, each
unit has one mean waveform channel, and the two laser epochs of sub-58313 day
17 carry the description N/A where the other files give 10 Hz, 20 mW (minor).
The cell of Figure S3 has a different unit id in each of its six sessions
(3043, 3020, 3017, 3024, 3009, 3031), and only the EBRAINS description links
them (minor). Two findings were checked on prompt from the earlier attempt:
the 1 ms pulses come in trains of six, 0.100 s apart, one train every 2.60 s,
where the STAR Methods say "at 10 Hz continuously", and `waveform_mean` carries
the unit volts with peak-to-trough values of 30.6 to 41.0 and 33.7 to 243.3
(both minor). Of the earlier attempt's 13 findings, 12 are still present and
one, every asset held twice in version 0.220426.0814, is fixed in the version
both attempts read; no new finding was recorded. Four questions are put to the
paper's authors: what the head direction score is and which bins and smoothing
give the 9.02 Hz peak, whether the shuffle shifted spike trains by at least 20
s, whether open-field rates were computed over the first 30 min and the laser
responses of day 14 session 2 over its first 275 pulses (day 15 session 1
matches with all 278), and what made a cell responsive and whether the TTL
onset is the pulse time.

The author's points on the protocol: "each of the day's sessions is tried"
does not cover two laser epochs in one session, so each epoch and the two
pooled were tried; the criterion for the Figure S3 cell needs a four-channel
waveform match where the files hold one channel per unit, so the one unit per
session and the EBRAINS description were relied on, with the waveform
correlations (0.918 to 0.998) shown; `tools/entry.py` needs pyyaml, jsonschema
and nbformat, which were not installed, and was run with `uv run --with`; and
it does not say whether to read one deposit or both when two hold the same
files, so both were read and compared and the DANDI copy analysed.
