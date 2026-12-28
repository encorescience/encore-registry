# crandall-2007, Crandall et al. 2007

No claim reproduced on the dataset, three partially, two not reproduced and 18
blocked, all 18 for missing data. All five tested outcomes rest on assumptions,
chiefly the canonical motifs, picked by eye on sonograms because the paper does
not identify its own, and the correlation cut of 0.853 that gives the paper's
116 motifs for Black-161 at 6 days after implant. Both verification rounds
agreed with all 23 outcomes, and nothing was proposed after the second, so
there was no third round. The dataset is recorded as `unversioned`. The paper,
Crandall, Aoki and Nick, "Developmental Modulation of the Temporal Relationship
Between Brain and Behavior" (J Neurophysiol 97:806-816), records population
activity in HVC of singing zebra finches, five juveniles and four adults, and
single units in six juveniles, and reports that activity outlasts vocalizations
in juveniles and is locked to them in adults, that bursts during learned motifs
become shorter and more frequent with development, in parallel with the
maturation of song, and that some single neurons fire both before and after
vocalizations and respond to sound. The claims were written from the version of
record; the supplement was not supplied, and four claims lean on it, and the
paper links no code. The group comparison of bursts, its robustness to the
threshold, the length of the canonical motifs and the correlation in a second
juvenile could be tested; activity around song, the two comparisons at matched
implant days, the Blue-70 series of Figures 3 and 4, the song similarity
correlation and the eight single-unit claims could not. Burst duration has a
median of 23.5 ms in juveniles and 19.5 ms in adults (p = 0.055, 6 and 6
electrodes), and burst rate 24.4 Hz in adults and 22.0 Hz in juveniles (p =
0.078), so both have the paper's direction without significance and are partial.
Over the grid of readings the direction holds in 237 of 256 combinations for
duration and 181 of 192 for rate, and is significant in 67 and 84. Three of the
five juveniles enter at 81 to 95 days, not the 62 to 72 of the paper; without
Blue-15 and Blue-70 p is 0.033 for both in the primary reading, but the grid
does not strengthen this (61 of 256 and 66 of 192 significant).
`burst-threshold-robust` is not reproduced, as none of its four tests has p <
0.05, though all four differences have the paper's direction; the group
difference in duration is 4.1 ms with the mean as threshold, 3.0 ms with the
median and 0.2 ms with the mean plus one SD. Adult motifs are longer only in the
median (0.75 against 0.66 s), with overlapping ranges, so that claim is partial.
`supfig3-second-juvenile` is not reproduced in Blue-46, Blue-57 or Blue-81 at
any cut in the primary reading; the paper's bird may be Blue-15, and the rule on
the sign of the correlation is the claims file's reading. Black-161 at 6 days
after implant gives 22.4 ms and 22.3 Hz against the paper's 23.1 ms and 22.2 Hz,
though the number of motifs was set by the cut. Round 1 found that two juveniles
were too old for the group test, that the second-juvenile claim had not been run
under all open readings, that the baselines of the Figure 1 claim could not
decide it and that day 99 of Blue-70 was an artefact kept in the correlations;
in reply tests at matched ages, the grid of readings, whole-song sonograms with
both motif picks and the series without day 99 were added. Round 2 found
sentences the outputs did not support, among them that the threshold matters
less than the weakness of the differences and that `Orange222.zip` has its
published MD5, which no cell had computed; the first was replaced, and the MD5
was computed and matches. The primary reading was fixed before the full data
were read but after all readings had been seen on a development subset, which
the record discloses. The author asked a reader nothing. The notebook took about
21 minutes at first, streaming about 50 GB, 26 minutes after round 1 and 16.5
minutes at the end. No run is reported as failed.

Recordings the paper analyses are not in the dataset (major): Blue-70, which the
paper follows on 37 days from 72 to 111 days of age, has 19 days, all from 93
days, Blue-15 has matched motifs on one day only, at 95 days, and Blue-81 has
one file at 7 days after implant, with two matches at a correlation of 0.6 and
none at 0.7, where the paper has 41 motifs. The triode single-unit recordings
(16 units in six juveniles, with sound playback) are not there at all (major).
The files hold songs with 0.5 s of padding and no silence longer than 1.53 s, so
the 2 s silent periods the paper measures and a baseline around song are missing
(major), and the recordings are integers with no gain or scale to volts, so the
paper's RMS in microvolts cannot be computed (major). `Orange222.zip` lacks 20
MiB (20,971,520 bytes) in its middle, which loses sixteen recordings of 17
April, and its MD5 is the one CRCNS publishes, so the loss came before the
checksum (major). Five sessions of Black-161, Orange-222 and Blue-81 have a dead
or overloaded channel that the data description does not mention (major), and the
level of the Blue-70 electrode steps up within 23 April (99 days), from about
900 to 1600 raw counts, so a threshold from the day's mean gives a burst
duration of 43.6 ms against 19 to 22.5 ms on the other days (major). The minor
findings are that the four zips over 4 GB store member offsets that wrapped at 4
GiB, on which Python's `zipfile` fails for most members; that five Blue-70 MAT
files cannot be opened; that session labels are not explained, with two Blue-70
sessions labelled "female" where the paper says no female was present; that the
ToolBox holds neither the motif extraction nor the burst analysis, and its song
finder calls three functions that are not included; and that Blue-57 sings at 59
days, younger than the earliest age the paper lists, 62. In the paper, Figure 2D
plots burst rates of about 11.8 to 18.9 Hz where the text and Figure 3E give 17
to 28 Hz, and the rates computed here are 15.4 to 26.7 Hz. Questions are put to
the paper's authors: which motifs were canonical and how high a correlation peak
had to be; whether the reference was subtracted, how long the filters were and
how recordings with faulty channels were treated; which birds Supplementary
Figs. 3 and 4 show; and how the rate of Figure 2D was computed.

The author's points on the protocol: `supfig4-similarity-correlation` depends on
a blocked claim while one of its readings uses another bird, and it was blocked
with the partial results shown; the Figure 1 criterion allows lower bounds but
does not say what to do when both birds reach the bound, and it was blocked; the
partial rule of `burst-threshold-robust` does not cover all directions agreeing
with none significant, and its wording was followed to not reproduced; there is
no procedure for choices made by eye such as the motifs, and a rule was stated
and a second pick run per bird; developing on a subset exposes results before
the primary reading is fixed, which the protocol does not address and the author
disclosed; opening the large CRCNS zips with `zipfile` fails, which
`docs/archives/crcns.md` should mention; there is no guidance on faulty
recordings when the paper gives no exclusion rule, and the author's rule was
treated as an assumption; and it is not said whether blocked claims with partial
results should carry a claim tag, and their cells were tagged.
