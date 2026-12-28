# alasfour-2024, Alasfour et al. 2024

One claim reproduced on the dataset and one not reproduced; the 28 claims that
also use the electrode-to-ROI projection matrices of Peterson et al. (2021a) on
Figshare (`with_inputs`) are counted apart, with 19 reproduced and 9 partially
reproduced, and the link claim `roi-projection-link`, which the author added,
is partially reproduced. No claim is blocked. 28 outcomes rest on an
assumption, the main reading of the details the paper leaves open, and many on
a criterion met under few of the readings. The first verification round agreed
with all 31 outcomes but raised problems that bore on them; in reply three
outcomes changed, and the second round agreed with all 31. Nothing was proposed
after it, so there was no third round. It pins version 0.220127.0436. The
paper, Alasfour and Gilja, "Consistent spectro-spatial features of human ECoG
successfully decode naturalistic behavioral states" (Front. Hum. Neurosci.
18:1388267), decodes talking against watching TV with LDA from the band power
(theta, alpha, beta, low and high gamma) of eight regions in five AJILE12
participants, and reports that inferior temporal high gamma decodes best at
69%, that region and band both affect accuracy with no interaction, which
bands rise and fall during talking, a three-class analysis with using
electronics, and per-participant accuracies above 70% when regions are
combined. The claims were written from the version of record without its
figures; the paper has no supplement and links no code, and 16 details are
left open (O1 to O16), among them the chance level, the artifact rule, how
electrodes are assigned to regions and the validation set of Figure 7. Every
claim was run under the grid of readings the claims file names, 64 judged
pipelines and 256 judged readings for the two-class analyses and fewer for
Figure 3 and Figure 7, and the criteria accept a match under one reading.
`fig2-highest-accuracy` reproduces under the main reading (0.697) and in 32 of
64 judged pipelines, and the ANOVA gives region p = 2e-27 and band p = 1.4e-14,
with interaction p = 0.80 against the paper's 0.46. Several reproduced
outcomes hold in few readings: `fig2-single-band-rois` in 4 of 256,
`fig5-pre-postcentral` and `fig5-parietal-temporal-no-gamma` in 2. No judged
reading reproduces the five Figure 2 claims together (at most 3 of 5) or the
seven Figure 5 claims (at most 4 of 7), and the main reading meets 4 of these
12. Participant 02's lowest band in the three-class analysis is never above 70%
(0.519 to 0.567), its inferior temporal low and high gamma never both exceed
80%, no judged reading puts all five participants above 70% in Figure 7, and at
most one participant exceeds 80%, so these claims are partial. Table 1 is not
reproduced: its electrode counts match the minimum over days for 4 of 5
participants, and at most 4 of the 15 minute values are within 10%. Round 1
found that the analysed channels (electrodes good on every day) fell short of
Table 1, that the main region reading was the author's own and not one the
claims file names, that the reproductions rest on disjoint readings, that
region reading (a) took electrodes with zero weight, that the type III ANOVA
used treatment coding, and that reading O15 (b) ranks regions on accuracies
that include the test folds; in reply the main channel set became the
electrodes good on the participant's day with the fewest good electrodes, the
main region reading became O5 (a)(ii), a section on claims holding together and
per-day accuracies were added, and the bugs were fixed, which moved
`fig4-missing-rois` and `fig5-parietal-temporal-no-gamma` to reproduced and
`all-rois-but-inferior-parietal` to partially reproduced. Round 2 found
sentences the outputs did not support, among them that leaving out participant
04's day 3 changes nothing, when that check covered only the 12 Figure 2 and 5
claims under the main reading, which were corrected; in reply every judged
pipeline was rerun without that day, and `fig2-single-band-rois` then holds in
no reading, so its outcome rests on the day being kept. The author's session
took about 1 h 50 min, and the notebook ran in 21 min at first, 16 of them
streaming 89 GB, and 28.7 min at the end. The first full extraction crashed
after 15 min on a block past the end of a recording, which is how the clock
offset was found, and about 50 minutes of the first revision went to a hung
development run.

The dataset was converted by CatalystNeuro (Benjamin Dichter and Micheal Scheid
of CatalystNeuro are listed as contributors). In sub-01_ses-7 and sub-04_ses-3
the epochs table is timed from 19:00 while the ECoG starts at 03:31:22 and
03:20:48, so 223 and 77 of their Talk, TV and Computer/phone epochs lie past the
end of the ECoG unless the 8.52 h and 8.35 h offset is applied; in the other 19
files of these participants both clocks start at 19:00. With the offset,
sub-01 ses-7 decodes like the participant's other days (0.705 against 0.665 to
0.683), but sub-04 ses-3 decodes below chance (0.478 against chance 0.551, and
0.771 to 0.857 on days 4 to 6), so its alignment is not established, and
participant 04's day 7 decodes at 0.500 against a chance level of 0.682. The
files and the archive's metadata give no sex or age, so Table 1's sex and age
and the 2 male and 3 female cannot be checked. The good flag of the electrodes
table changes from day to day (participant 04 has 67 to 82 good electrodes on
its five days; 58 are good on all days), and no rule for combining the days
matches all five of Table 1's counts. Of the 3465 single-label Talk, TV or
Computer/phone epochs, 110 are not about 2 min long (0.1 to 482.4 s; 38 are
shorter than 10 s), where the documentation and the paper describe 2-min
blocks. The ECoG holds NaN values inside some labelled blocks, and 1449 10-s
bins were dropped for it (871 for participant 04). The Figshare projection
matrices agree only roughly with the dataset's electrode positions: their region
and the nearest region by position agree for 51 to 64% of electrodes, and
participant 01's matrix has 98 rows for 94 electrodes. Nine questions are put to
the paper's authors: the chance level, the artifact rule, which electrodes count
as near a region and how its density is read, whether a region's feature is its
electrodes or their mean, the folds of the buffer, the good electrodes when the
flag changes across days, whether epochs with two labels were used, the
validation set of Figure 7 with the ANOVA's observations and sums of squares,
and the numbering of participants in the figures.

The author's points on the protocol: step 1.6 asks for the outcome all readings
give where these criteria accept a match under one reading, which was followed
with `assumed` and counts and makes reproduced easy to reach on a large grid;
`measured` is to hold the first reading the criterion lists, but the criteria
name grids, and the main reading's values were recorded; adding a link claim
means editing the claims file, and its criterion was written after the
matrices were surveyed; the clock check does not say whether to drop a session
whose clock cannot be established, and sub-04 ses-3 was kept; it is silent on
caching derived features during development; it gives no guidance on the size
of the reading grid; and the harness string was given as "Claude Code" where
the example record uses "Claude Code (GitHub Actions)".
