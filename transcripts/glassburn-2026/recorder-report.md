# glassburn-2026, Glassburn et al. 2026

Thirty-one claims reproduced on the dataset, two partially, one not reproduced
and 12 blocked, 11 for missing data and one, `fig4i-responses-anterior-and-posterior`,
for insufficient metadata. Fifteen outcomes rest on an assumption, among them
the main targeting claims, which take the authors' own calls of which cells
respond and which fire in burst waves. Both verification rounds agreed with all
46 outcomes, and nothing was proposed after the second, so there was no third
round. It pins version 0.260915.2135. The paper, Glassburn, Havener, Stangler,
Marron Fernandez de Velasco and Krook-Magnuson, "Hippocampal long-range
GABAergic neurons target hippocampal-projecting cells of the supramammillary
area" (The Journal of Physiology, doi:10.1113/jp291809), counts SypEGFP+ puncta
in the supramammillary area (SuM) of 16 SST-Cre and NOS-Cre mice and patches SuM
cells in slices with ChR2 in hippocampal inhibitory neurons, and reports that
ventral SST+ cells innervate the SuM most densely and that hippocampal
inhibition favours SuM cells that project back to the hippocampus and burst-wave
cells. The claims were written from the version of record without its figures;
the paper links no code and gives no numeric rule for a light-evoked response, a
failed release, rebound firing or burst-wave firing. The puncta claims, tested
on the authors' counts per ROI, all reproduce, many with the printed F and P
(SST+ against NOS+ F(1,10) = 76.58; 79.03 puncta per ROI for ventral SST+).
`fig2h-dorsal-medial-sparse` does so under a post hoc model chosen after seeing
that it gives the printed P values, and would be partial with sex and virus in
the model. The authors' calls give the paper's bias to labelled cells (13/71
against 9/113, P = 0.0353) and to burst-wave cells (5/17 against 17/167, P =
0.0199), so these claims test the counts and statistics and not how responses
were identified; the author's call from the traces agrees on 24 of the 32
responding cells, and with it the first bias has P = 0.110.
`figa5c-inward-outward-latency-similar` is not reproduced: outward currents
start at 6.8 ms and inward ones at 4.5 ms (P = 0.013; 4.9 and 4.3 ms in the
paper), but this depends on two cells with an inward deflection just before the
outward one, and without them P = 0.074. `figa2c-tac1-negative-rebound` is
partial, as no reading of rebound firing gives the paper's 8/22 and 11/16 cells,
and `fig3i-paired-pulse-depression` is partial with 9 of 10 cells depressing and
one at +0.004. The hippocampal tracing and immunohistochemistry claims (Figures
1, A1 and A3) and the claim on cells projecting to the medial septum have no
data in the dataset; `fig5-burst-wave-no-marker` is blocked for its NOS+ cells,
while its other three groups agree with the paper. Round 1 found that the
firing-rate claim `figa4n-projection-evoked-rate-similar` was fragile to the
range of steps, that no time limit on rebound firing had been tried, that the
printed F of 92.32 for the mediolateral factor is not a valid test of region,
and that the post hoc model was not stated as an assumption; in reply the
recording from -60 mV had to be a later one than the first, a change made with
both results known, limits on rebound time were run, two of which would reverse
`fig5f-rebound-not-predictive` (P = 0.010 and 0.041), and the mediolateral claim
now rests on orthogonal contrasts (F = 71.06). Round 2 found the second of the
two cells behind the latency result, two truncated recordings chosen as the
ones from -60 mV, a rule on baseline current that followed an offset of
amplifier channel 1, and sentences the outputs did not support, which were
corrected; no outcome changed in either round. The author asked a reader no
questions. The author's session ran from 11:16 to 13:19 UTC, and the notebook
took 517 s at first and 314 s in the final run. The first two full runs failed
because the archive's signed links reject HEAD requests, which Python 3.13 keeps
when following a redirect, and the helper was fixed; during development the
author kept a cache of over 2 GB of streamed arrays on disk against the
instructions, since deleted.

The dataset holds 236 of the paper's 290 patched cells, from 49 of 65 mice: the
17 NOS+ cells, the 11 cells that project to the medial septum, 26 cells that the
paper counts but does not describe and one of the 14 mice with ChR2 in dorsal
hippocampus are missing (major). No position or section level is recorded for
any patched cell, which blocks the claim on anterior and posterior responses,
and the resting potentials, response amplitudes, onset latencies and rebound
calls are not recorded either (major). The injected current is missing from 74
of 473 current-clamp recordings, so their steps were inferred from the voltage
(major). Every recording is one continuous series with its sweeps joined end to
end and no record of the sweep length, the number of sweeps or the step protocol
(major). The current-clamp files given for cells LG543_1_1f_ch1 and
LG385_2_8nf_ch1 are named for the step protocol of the other amplifier channel
and hold no usable steps, and the light file of the responding cell
LG318_1_4nf_ch2 has no membrane current (both major). Light file 2022_12_16_0007
looks as if it had been sampled at 10 kHz and is stored at 20 kHz; the cell-type
codes 8, 10 and 11, the middle digit of the cell codes, which seems to number
the sections, and a baseline current offset that differs between the amplifier
channels are not explained; the image stacks carry no pixel size or plane
spacing and have 301 planes (one 285, one 291) where the paper describes about
200; mouse LG499 was counted with thresholds of 320 and 220 where the paper says
the threshold was constant within a mouse; five index rows name recordings that
are not in the NWB files; and the light pulses are 6 ms in 761 of 779 files where
the paper gives 5 ms (all minor). In the paper, the within-mouse rows of Table A1
follow from the automated NOS-Cre counts where the Methods say manual, and the
SEM of the ventral NOS+ scheme is printed as 1.6 where the deposited counts give
0.34. Nine questions are put to the paper's authors: what counted as a
light-evoked response, how rebound firing was scored, how onset latency was read
and the two cells with both currents classed, how the second amplitude of a
pulse pair was measured, from which recording and with what thresholds
burst-wave firing was identified, how the maximum firing rate of PV+ cells was
computed, which steps, cells and recordings entered the firing-rate ANOVAs,
which model gave the Tukey-Kramer tests of Table A2, and how long after gabazine
responses were judged.

The author's points on the protocol: it does not say how to treat a claim whose
key variable is the authors' own call in the dataset; `assumed` covers methods
the paper leaves open and not values the dataset lacks, so the substituted
resting potentials were recorded as deviations only; the reader section says
several readings do not apply to claims of absence, while step 1.6 says to run
every reading; it has no rule for choices made after seeing results, which were
disclosed; it does not cover claims that can be tested in part; "Loads only what
it needs" conflicts with reusing tables already loaded; no kind of finding fits
data that differ from the paper's description, and `other` was used; it gives no
form for a breakdown by animal with one to five cells per animal; it could
advise developing on the locked Python version, as `lock` chose 3.13 while the
author worked on 3.12, which hid a failure; and any text edit to the entry
forces a full rerun, about 9 minutes each time.

---

Most of the paper's main findings on hippocampal inhibition of the supramammillary area (SuM) held up in this data. Ventral hippocampal SST+ cells gave the densest innervation, and dorsal and ventral hippocampus each inhibited SuM cells projecting to either pole. The preference for hippocampal-projecting and burst-wave cells also held using the authors' own response calls, but the preference for hippocampal-projecting cells was not significant when responses were called from the traces (P = 0.11). The tracing of which hippocampal subregions and cell types project to the SuM could not be tested, because its images are not in the dataset. A minor finding, similar latencies of inward and outward currents, did not reproduce, but this hinges on two cells.
