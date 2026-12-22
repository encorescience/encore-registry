# karlsson-2009, Karlsson et al. 2009

Nineteen claims reproduced on the dataset, nine partially, fifteen not
reproduced and one blocked, `isolation-distance-control`, for missing data. 42
outcomes rest on an assumption: that the SWR tetrodes are the CA1 and CA3
tetrodes with clustered units that day, that interneurons are units with a mean
rate of 7 Hz or more, that Fra's units labelled CA2 and DG are included, that
rest epochs with large artefacts are excluded, that a shuffle tying the event's
R2 counts against the event, and the main readings of the open details. The
first verification round agreed with 33 of the 44 outcomes; the author took four
of its outcomes (`e1-local-replay-first-run` and `instability-control` as
partially reproduced, `fig4m-pairwise-e1-in-e2` and `rest4-e1-decline` as not
reproduced), kept five, and moved `rest-awake-e1-replay-per-animal` and
`fig3c-fewer-cells-quiescent` to reproduced where the verifier gave not
reproduced. The second round agreed with all 44, and nothing was proposed after
it, so there was no third round. CRCNS keeps no versions, so the record gives
`unversioned` with the MD5 sums of `checksums.md5`. The paper, Karlsson and
Frank, "Awake replay of remote experiences in the hippocampus" (Nature
Neuroscience 12:913-918), records CA3 and CA1 in three rats that run two
W-tracks, E1 and E2, with sessions in a rest box between, and reports that
during awake SWRs place cell sequences replay the current track and, while the
animal is in E2, the remote E1, that awake replay is stronger than replay in
quiescent rest, that CA3 replay is stronger than CA1, and that the first cell of
an E1 replay in E2 has a higher local E2 firing rate than the last. The claims
were written from the version of record (PMC2750914) and the text of both
supplements, with no figure rendered; the paper links no code (custom Matlab),
and seven details are left open (O1 to O7), among them SWR detection, the replay
regression, which E1 map is used outside E1 and whether the two spikes of a pair
fall in the same SWR. The dataset's Con, Bon and Fra are animals 1 to 3, as a
rendering of Supplementary Fig. 2 confirmed, on 3, 8 and 11 days (Fra's twelfth
is not in the dataset). Replay is well above 5% in every condition: the first E1 run gives 106
of 260 candidates (0.408), below 0.47 - 0.047 under every reading, the second
run 0.465, awake rest 0.397 and E1 replay in E2 121 of 278 (0.435), the last
three within tolerance. Quiescent replay is as frequent as awake (0.378 against
0.397, p = 0.63), and 73 of 255 E1 place cells fire at higher rates in quiescent
than awake SWRs, so Figures 3a and 3b are not reproduced; Figure 3c reproduces
only with all SWRs (p = 3.0e-11), and Figure 3d is partial, with awake R2 above
both quiescent values but no reading putting all three within tolerance. CA3
exceeds CA1 (0.215 against 0.118). The pairwise R2 of E1-only cells in E2 (0.114
against 0.1736), the joint replay count (8 against 24), the decline of E1 replay
in Rest 4 (p = 0.30) and the first-cell tests of Figure 5 and Supplementary
Figs 11 and 12 (E2 p = 0.46) are not reproduced. Candidate events are 24% to 63%
of the paper's, while the E1 place cells (255 against 244) and the rest box SWRs
are about as many, and several reproduced outcomes hold under few readings:
`rest4-replay-both-environments` under 1 of 36 on 36 and 32 candidates,
`e2-local-replay-of-e2` under 4 of 18 and `rest-awake-e1-replay-per-animal` only
with the arms laid end to end. Round 1 found that the shuffle test passed 0.30
of random posteriors with 3 decoded bins because ties counted for the event,
that two of Fra's days were missing, that candidates were about half the
paper's, that artefacts were not rejected, that Fra's CA2 and DG units were
included without saying so, and that several claims ran only the main reading;
in reply ties count against the event and the chance level is printed, Fra's
experiment day 9 was added and day 18 shown to be absent, artefact epochs were
excluded, a CA1 and CA3 variant was shown, every reading was run, and two
questions went to a reader in `questions/karlsson-2009.yaml` (the five-spike
comparison and the tie rule). Round 2 found sentences the outputs did not
support, on Figures 3c and 3d, the different-tetrode control and the README's
candidate counts, streaming time and table, which were corrected. Its lead on
the candidate deficit, that at any speed the E1-run candidates are 561 and 587
against 612 and 717, was not followed, as the rest box and E2 deficits remain at
any speed, and the deficit is unexplained. The notebook ran in 16.5 to 19.3 min
at first, about 15 of them streaming, with peak memory 3 GB, and 1814 s at the
end. During development the first EEG pass took 35 min, float16 envelopes
overflowed and Bon day 5's extra epochs broke the per-day SWR detection, all
fixed; nothing failed in the final run.

All six findings about the data are rated minor. The spike files hold one
amplitude per spike, on the highest variance channel, not the four-channel peak
amplitudes and widths used for clustering, so the isolation distance control
cannot be computed. In nine Fra rest epochs and one Bon epoch (day 4 Rest 3, 11
of 18 tetrodes) large artefacts raise the ripple-band envelope SD to 3.2 to 15.3
times the tetrode's median over the day, so the paper's threshold finds almost
no SWRs there, and with statistics over the day detection is suppressed on the
whole day; the dataset does not mark artefacts. Fra's units carry area labels
CA2 (7 to 24 per day) and DG (up to 2), while the paper describes CA3 and CA1
only, and the dataset has no cell-layer label for tetrodes or cell-type label
for units, both of which the paper's selection uses. Supplementary Fig. 2 shows
Fra on 12 E1 days, experiment days 7 to 18, and the dataset holds days 7 to 17
only; on experiment day 9 Rest 1 is typed "failed sleep" and its position
record is empty. In Con and Bon the track coordinates of the task files are
mirrored in x with respect to the positions, which lie a median 29 to 100 cm
from the stored track and 4 to 5 cm from it after mirroring, and Bon day 5 holds
nine epochs of positions and LFP where its task file describes seven. In the
paper, the bin-order shuffle test takes 5% as chance, but with the rate maps
given to the cells in a random order 15% to 18% of candidate events pass (21% to
23% for events of 8 or more decoded bins), and the cell-identity shuffle the
paper says gave similar results finds 16% to 19% significant against 39% to 43%
for the bin-order test; the Supplementary Fig. 11 legend's first and last cells
are those of Figure 5, yet it prints p < 0.01 where the main text prints p <
0.002. Six questions are put to the paper's authors: how SWRs were detected
(the span of the envelope statistics, the cell-layer tetrodes and artefact
rejection), how location and bin number entered the replay regression, which E1
run gave the place fields outside the E1 runs, how interneurons were separated
and whether units labelled CA2 or DG were included, whether both spikes of a
pair had to fall in the same SWR, and whether a tied shuffle counted for or
against the event.

The author's points on the protocol: docs/archives/crcns.md assumes zip files,
while hc-6 is one tar.gz per animal that cannot be opened in place and was
streamed twice; developing on a subset does not work when every read streams a
1.7 to 4.9 GB file, and reduced arrays were cached in `$TMPDIR` during
development only; seeds are per claim while one significance test feeds many
claims; running every reading gives 32 or more combinations; several criteria
judge only the fraction while `expected` also lists an event count; the rule
for `assumed` is unclear when the criterion says "under one reading"; an
absence claim judged on the paper's test alone has a measure with two readings
that disagree, and one was adopted as an assumption; it does not say whether a
claim whose direction holds but whose p threshold fails is partial, and partial
was used; and editing a markdown conclusion invalidates the run stamp, so
writing the conclusions cost two extra runs of 17 to 20 min.
