# rockhill-2024, Rockhill et al. 2024

Fourteen claims reproduced on the dataset, five partially and nine not
reproduced; none is blocked. Seventeen outcomes rest on an assumption, among
them that the inter-trial window is 0.5 s mirrored to 2 s, that an area's value
is that of its best label, that a contact's value for all formats is the lowest
of its four accuracies and that a significant time-frequency point comes from
the one-sample cluster test, and six are marked seed sensitive. The first
verification round agreed with 27 of the 28 outcomes and gave
`fig7b-arabic-spectral-features` as partially reproduced; the author kept
reproduced, as the protocol takes the outcome under the claim's own seed. The
second round agreed with all 28, and nothing was proposed after it, so there
was no third round. It pins version 1.0.0, the only published snapshot. The
paper, Rockhill et al., "Investigating the Triple Code Model in numerical
cognition using stereotactic electroencephalography" (PLOS ONE,
doi:10.1371/journal.pone.0313155), records sEEG in 13 adults with epilepsy who
passively see or hear numbers as Arabic numerals, dots, spoken numbers and
beeps, classifies stimulus against inter-trial spectrograms at each contact
with PCA and a linear SVM, and reports 74 contacts significant for all four
formats in a fronto-parietal-temporal network that matches the Triple Code
Model. The claims were written from the version of record and the linked code
(alexrockhill/numbers at commit ccbf710), without the published figures, so the
names and accuracies of the best contacts and the region colours could not be
compared. Every claim could be tested, but on 12 of the 13 participants and
2,403 of 2,567 contacts, after three corrections to the event times. Mean
accuracies are above chance in every format (0.5476 to 0.6429), but the counts
of significant contacts are 337 for Arabic numerals, 269 for beeps, 792 for
spoken numbers and 215 for dots against 360, 781, 962 and 342, and only Arabic
numerals match. 22 contacts are significant for all four formats against 74, 16
of them in sub-83; with the other inter-trial window, an unrepeated 2 s, there
are 66, which matches as a fraction. The cut on the image that the final code
uses in place of the cluster test would change six of the nine outcomes on
time-frequency points. The network claim reproduces, with 7 frontal, 7 parietal
and 7 temporal contacts of the 22, and would be partial without sub-83. No left
lingual, left inferior parietal or right parietal contact is significant for
all four formats, so the two claims on the regions of Figure 4A fail, and the
three best contacts are all in sub-83, in left supramarginal and superior
temporal cortex. The left putamen has no significant contact of 13 for beeps
and ranks third among subcortical structures for spoken numbers. Theta and beta
do not generally increase as the paper says, and beta for spoken numbers goes
from decreases to increases, the opposite of the paper. Among the claims that
reproduce, `fig6b-spoken-top-three-contacts` does so only through ties, by 455
of 3,276 choices among 28 contacts at an accuracy of 1.000, the frontal and
parietal lobes in the Arabic numeral and dots region claims pass almost by
construction, as an area counts by its best label,
`fig8a-dots-right-parietal-lower` rests over all contacts on a negligible
difference (0.572 against 0.575) and reverses when postcentral cortex is
counted as parietal, and `fig9-below-30hz-above-chance` cannot fail once
significant contacts have points in these bands. The author asked a reader one
question, in `questions/rockhill-2024.yaml`, whether the onset of a sound
should be time zero; the answer kept the end of the sound, and no outcome
changed. Timed from the onset, spoken numbers reach 973 contacts and beeps 681,
and five outcomes would change, all towards the paper. Round 1 found that the
lobe comparison for dots set the left parietal lobe's best label against the
pooled means of the other lobes, that the choice of cluster test had to be
stated as an assumption and that the contacts the paper's code lists as
epileptogenic were not mentioned; in reply these were corrected or disclosed,
and every claim was also run without sub-83 and without the listed contacts,
the latter changing no outcome. In the same revision the author found that
rounding decided whether trials exactly at the rejection threshold were kept;
they are now always kept, which changed `fig7b-arabic-top-three-contacts` from
not reproduced to partially reproduced. Round 2 found nine statements to
correct, among them that no single best contact for dots shows all three
spectral features, when sub-92 LOLES2 does, and none changed an outcome. The
first full run took 48.4 minutes, with peak memory of about 3.8 GB in
development, and the re-run after round 1 took 45 minutes. No run failed, but
counts of significant contacts shifted by at most two between machines, which
the author puts down to rounding that depends on the processor.

The event times in events.tsv are not on the clock of the EDF recordings in 11
of the 12 participants whose recording can be read, all but sub-84 (critical):
the first fixation is filed at 5.0 s, while the photodiode channel shows it
10.2 to 487.6 s later, and the times appear to come from a cropped copy of each
recording. With the times as filed 1.2% to 4.3% of contacts classify a format,
against 8.9% to 33.0% with them corrected. In sub-82, 83, 84, 85, 86, 90 and 91
the event named as the fixation's onset is at the onset of the stimulus, so
every event of these participants is about 1.1 s late once the clock is
corrected (critical). In sub-84 the events are one trial out of step with the
behaviour table (critical): none of 175 fixation events agrees with the row of
the same rank and 174 agree with the next row, and as 137 of the 174 rows
change format, formats, sounds and responses are given to the wrong trials. The
EDF recording of sub-80 is truncated, with 99 s of the 1,141 s its header
gives, so the participant's 164 contacts cannot be analysed (major). The other
findings on the data are minor. The sample column of sub-92's events counts at
1000 Hz while its recording is at 2000 Hz, units in channels.tsv are n/a or V
for seven participants where the EDF headers say microvolts, EKG and reserve
channels are typed as SEEG and the one that carries the photodiode is not
named, there is no participants.tsv with age and sex and no description of the
columns of the events and behaviour tables, and a format of written number
words and, in sub-90, 91 and 92, a letter format are described in neither the
README nor the paper. The stimulus follows the fixation by 1.09 to 1.12 s,
where the paper has a uniform 0.5 to 1.5 s, the next fixation follows the
stimulus's end by a median of 2.43 s with little spread, where the paper has
1.5 to 3.5 s, and there are 20 to 39 trials per format in every participant,
where the paper has 40. The final version of the published code uses 20
principal components, a window of -0.25 to 0.75 s and five formats, where the
Methods have 50 components, -1 to 1 s and four formats. The Methods give 2,482
contacts and the Results 2,567, and the files hold exactly 2,567 usable
contacts. The questions put to the paper's authors are how the inter-trial
window was made as long as the 2 s stimulus window, whether the figures for
spoken numbers and beeps have time zero at the end of the sound, whether the
deposited event times were the ones analysed, what the maps for all formats
show, how an area's value is taken from the map and which test marks a point as
significant, whether the contacts listed as epileptogenic were part of the
analysis, and whether the parietal lobe in the results on dots includes the
postcentral gyrus.

The author's points on the protocol: it says to trust the data but not whether
a correction of event times this large is a deviation, and it was recorded as a
deviation and a finding with the result on the filed times shown; it has no
general rule for outcomes reached only through ties, and the claims file was
followed, with the number of agreeing choices reported; seeds are defined per
claim, though many claims share one computation, and the seeds of one Figure 3
claim and one Figure 9 claim were used; five seeds for every reading do not fit
in 60 minutes, so the alternative inter-trial window and the pooled-formats
reading were run under the first seed only; the claims file gives two forms of
one reading for `fig8a-dots-left-parietal-best` that disagree, and both were
run and the outcome marked as assumed; finding cells are to load only what they
need, but showing a clock error means streaming a whole recording, so those
cells show two participants and the `sanity` cell covers all; and it does not
cover claims true by construction, such as `fig9-below-30hz-above-chance`,
whose outcome was kept and the weakness stated in the notes.
