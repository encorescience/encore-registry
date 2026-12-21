# braunwarth-2026, Braunwarth et al. 2026

Five claims reproduced on the dataset, five partially reproduced and eleven
blocked, all eleven for missing data. Seven outcomes rest on an assumption,
the final sample reconstructed from Table 1, as neither the paper nor the
dataset names the excluded participants. The first verification round agreed
with 20 of the 21 outcomes and gave `sample` as partially reproduced where the
record had reproduced, as the counts of 26 and 23 hold only on a sample chosen
to match them; the author took it, and changed the reason for the eleven EEG
claims from `metadata_insufficient` to `data_missing`, as the verifier gave it.
The second round agreed with all 21, and nothing was proposed after it, so
there was no third round. It pins version 2026-11-06T15:26:42.128973. The
paper, Braunwarth and Ferdinand, "Age differences in socio-emotional feedback
processing during learning: an ERP study" (Frontiers in Aging Neuroscience),
has 26 younger and 23 older adults learn to sort objects over four learning
blocks with strong or weak emotional feedback (happy or disgusted faces, or
the same faces morphed to 40% emotion), and reports accuracy and reaction time
effects of age, feedback condition and learning block, a larger peak-to-peak
FRN in older adults with no other effect, and larger P3b amplitudes in older
adults with different topographies in the two groups. The claims were written
from the version of record; the paper has no supplement and links no code, and
ten details are left open (O1 to O10), among them the Bonferroni correction
the Methods name though the printed p values are uncorrected, the ANOVA's sums
of squares and how timeouts count in accuracy. The exact match to Table 1 is
unique and drops younger 305 and older 357 and 370, besides 300, 359 and 367,
which lack data; on it the cognitive tests, the Learning Block and Feedback
Condition effects on accuracy, the within-group block steps and the age effect
on reaction time reproduce, and the cognitive tests also do on all available
participants. The three-way accuracy interaction is F = 4.20 against a
tolerance of 4.63 to 5.65, strong feedback LB2 also differs by age (p = 0.044),
LB3 to LB4 in reaction time is not significant (p = 0.067, paper 0.028), and
Age x Feedback Condition in reaction time is F = 13.57, above its tolerance,
so these four are partial. Round 1 found that the reconstruction was not
tested for robustness, that the cognitive-test match was circular and that the
reversed sex counts were only reported; in reply every behavioural claim after
`cognitive-tests` was re-run on the 15 samples within 0.1 of Table 1, where
`acc-age-by-block` gives not reproduced on 12, and a first-language check and
an event-channel check of 301.eeg were added. Round 2 found sentences the
outputs did not support, among them an rt-age F that no cell printed, the 23
German speakers the files give as 21, and an unquantified chance level, which
were corrected. The author's run took about 21 minutes (02:06 to 02:27 UTC),
and the notebook ran in about 25 s at first, with peak memory 0.3 GB, and
about 3 minutes at the end. The OSF API returned HTTP 500 intermittently,
which retries handled; nothing failed.

The 53 BrainVision `.eeg` files have no `.vhdr` header and no `.vmrk` marker
file, so the channels cannot be named (FCz, Fz, Cz, Pz) and no
feedback-locked epoch can be cut, which blocks every FRN and P3b claim
(major); the values fit int16 over 64 channels at 500 Hz, and in 301.eeg, read
whole, no channel stands in for the markers, matching at most 27 of the 720
object onsets at one offset, where the onsets of ten other participants give
24 to 28 and a positive control 716 to 718. The other 52 files were not
checked for such a channel. The project does not record which participants
form the final sample (major): the files hold 28 younger and 27 older
participants, and taking every participant with data gives 27 and 25. The
older adults' sex counts are reversed against Table 1, 14 male and 9 female in
the files against 9 and 14, more likely swapped columns in the paper. The
demographic questionnaire identifies participants by a typed code with errors:
300 and 357 have two rows each, codes 123, 168 and 999 belong to no
participant, 368 and 375 have no row, and its 126 columns have no codebook.
The E-Prime exports describe none of their columns, `fbvalence` is "positive"
on every valid-feedback trial whatever the response, the condition values
"emotional" and "neutral_scr" are not mapped to strong and weak feedback, and
timeouts are coded as RT 0. The younger group's first languages differ from
Table 1 by one participant (23 German and 1 Persian against 22 German and 2
Farsi). Five questions are put to the paper's authors: which participants were
excluded and why, whether the older sex counts are reversed, whether timeouts
were excluded from accuracy or counted as errors, whether Bonferroni applies,
and which R function, sum-of-squares type and Greenhouse-Geisser rule gave the
ANOVAs.

The author's points on the protocol: it does not say whether EEG without
header or markers is blocked as `metadata_insufficient` or `data_missing`, and
the first was used at first; it does not cover a sample rebuilt from the
paper's own statistics, which makes the sample claim circular, and it was
adopted as an assumption; it says a mismatch between data and paper is about
the data, though here the files agree with each other and the paper is more
likely wrong, and it was filed as `other` about the data; a criterion that
defines only reproduced was read with the protocol's general meaning of
partially reproduced; and in `acc-age-by-block` the criterion's instruction to
judge the absence part at uncorrected p was followed though a Bonferroni
reading could make it pass.
