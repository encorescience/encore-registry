# espinosa-2017, Espinosa et al. 2017

Two claims reproduced on the dataset, one partially and two not reproduced; 22
are blocked, 20 for missing data and two for insufficient metadata. No outcome
rests on an assumption. Both verification rounds agreed with all 27 outcomes as
they stood; `fig1e-excited-slower-kinetics` moved from not reproduced to
partially reproduced between them, and nothing was proposed after the second,
so there was no third round. CRCNS data sets have no versions, so it is recorded
as `unversioned`. The paper, Espinosa, Alonso, Morales, Espinosa, Chavez and
Fuentealba, "Basal Forebrain Gating by Somatostatin Neurons Drives Prefrontal
Cortical Activity" (Cerebral Cortex 29:42-53), silences somatostatin cells of
the mouse basal forebrain with light through halorhodopsin (NpHR), and reports
that this excites a minority of basal forebrain units and nearly one-third of
prefrontal units, suppresses very slow cortical oscillations, raises low gamma
activity and triggers movement in quiescent mice. The claims were written from
the version of record and its supplement; the paper links no analysis code of
its own. Only the five claims on the basal forebrain recordings (Figure 1 and
Supplementary Figure 4) could be tested. The 16 prefrontal claims, the three on
histology and slices and the three on locomotion could not. The 330 units in 4
animals and 20 recordings match the paper, but none of the twelve readings of
the response test brings the class counts within tolerance: inhibited units
number 36 to 70, excited 68 to 118 and unaffected 142 to 226, against 29, 56 and
245. The flags stored in the dataset give 30, 56 and 244, and the dataset's own
cross-correlograms are rebuilt exactly for all 330 units, so the authors' bins
and pulses are known and what differs is the test or the shuffling behind it.
Excited units have the higher spontaneous rates in all 36 combinations of
readings (medians 12.26 Hz against 5.15 and 3.23 Hz in the first), and also with
the dataset's own classes. Discharge during the light differs between the
classes in all twelve readings, which largely follows from the classification.
The kinetics claim is partial and fragile: excited units are slower in 6 of 24
readings, the mean time constants are far outside tolerance in all of them, and
a synthetic check shows that the fit window behind five of the six does not
recover the time constant. Better support comes from fits over the whole pulse
with the dataset's own classes, where excited units are slower in all four
readings (medians 531 to 728 ms against 212 to 310 ms; the paper gives means of
602.5 and 263.1 ms). `supp4-tail-pinch-response-patterns` fails in all 24
readings; pinch timing exists for two of the four animals, and the outcome is
judged on what the 88 units of the other two could add. Round 1 found that the
notebook had not compared its curves with the stored ones, that the fit window
was not the one the criterion defines, which when corrected changed the outcome
of the kinetics claim, that the use of two animals for the pinch claim was not
stated, and that a substitute test of locomotion was available; that test, run
in reply, decides nothing, as few trains cross the movement threshold. Round 2
found that the stored curves do not show the authors' normalization, that the
pinch outcome rested on an unstated assumption about which two animals one
panel used, and that some printed p-values did not match the text. The last came
from fits stuck at the 20-s bound, which stop at slightly different values from
run to run; they are now treated as ties, which raised the readings that hold
from 3 to 6, and the verifier has not seen that version. The author's session
took about 1 h 10 min, and the notebook ran in 11.7 min at first and about 9 min
at the end. Two early attempts failed, on a missing package and on reading a
streamed video, and both were fixed.

The dataset holds only the basal forebrain (ventral pallidum) recordings of
Figure 1 and Supplementary Figure 4 and open-field videos for this paper. The
prefrontal unit and LFP recordings behind its main findings (Figures 2 to 4),
the in vitro and histology data and the light-blocked behavior sessions of
Figure 5C are not in it. The locomotion results of Figure 5 cannot be recomputed
from what is there: the control open-field folders (9 mice) hold no laser train
timing, no movement vector and no genotype, two of the five ventral pallidum
mice have no train timing, and `result_rapidez_all.mat` holds per-train traces
with no mouse or train identity and no statement of the quantity. Pinch timing
is in the files of two animals (NE52, NE58); the 88 units of NE48 and NE69 carry
pinch response flags, but neither their LAN files nor their raw `.rhd` files
hold a pinch event. Columns 6 to 8 and 15 to 20 of `data_correlation.mat`, which
hold the authors' cross-correlograms, shuffle means and response flags, are not
described; the light flags match the paper's counts, and the pinch flags match
them for pinch-inhibited units (45 against 44) but not for pinch-activated ones
(61 against 149). In NE52 and NE58 about half the light pulses are given
together with the tail pinch, which neither the paper nor the descriptor
mentions. The descriptor says each recording lasts 10 min with the light 5 s on
and 15 s off, but 16 of 20 recordings last 900 s, and the pulses come every 20 s
in 14 recordings, every 25 s in one and every 30 s in five. It gives the second
row of `LAN.ttl` as the somatosensory stimulation, but in NE52 that row holds
700 to 1680 pulses of about 50 ms per recording, against 29 to 31 pinch events
in `LAN.RTb`. In the paper, the Methods give 4 to 6 mW for the optrode used in
the basal forebrain and the Supplementary Figure 4 legends 15 to 25 mW, while
the files hold 'Int. real' values of 15.8, 17.1 and 24.1, a field the descriptor
does not describe. One question is put to the paper's authors: which
normalization, shuffling procedure, statistic and threshold turned the curves
into the response flags, and how the percent change of each class was measured,
with the bins and fit window of Figure 1E.

The author's points on the protocol: the archive guide says CRCNS data sets are
zip files to open in place, but this one is all tar.gz, which cannot be read at
random and was streamed from start to end; listing everything therefore means
streaming whole archives, 10 min for the 9.4 GB control archive; it does not say
what to do when the deposit holds the authors' own derived results that match
the paper but the described method does not, and they were shown as a variant
with the criterion deciding; the clock check suggests decoding a task variable,
and the response to the true light onsets against onsets shifted 10 s was used,
larger in 20 of 20 recordings; it does not say whether a claim is blocked or not
reproduced when part of its data is missing and the part that can be tested
fails, and not reproduced was chosen; the videos could be blocked as `too_large`
or `metadata_insufficient`, and the second was used, as decoding fits the time
limit but finding the laser timing needs a step nobody describes; the first
reading the criterion lists, asked for under `measured`, is unclear when the
readings combine several choices; and CRCNS data sets have no versions, so
`unversioned`, the MD5 sums and the descriptor's version (0.6) were recorded.
