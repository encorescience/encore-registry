# gregory-2021, Gregory et al. 2021

Twenty-one claims reproduced on the dataset, four partially and two not
reproduced; none is blocked. The three claims on data elsewhere, two on the
online Experiment 2 and one on the avatar ratings, both on OSF, are counted
apart and reproduced. Two outcomes rest on an assumption, that the P of a
cluster's own tail is held against 0.05:
`fig4b-encoding-theta-nonsocial-higher-valid` and `encoding-theta-topography`.
Both verification rounds agreed with all 30 outcomes and nothing was proposed
after the second, so there was no third round. It pins version 1.0.2. The paper,
Gregory and colleagues, "EEG alpha and theta signatures of socially and
non-socially cued working memory in virtual reality" (doi:10.1093/scan/nsab123),
has 49 participants remember items on a table after a social avatar or a
non-social stick cues the right side or the wrong one, and reports that valid
cues improve memory for an item's status with both cues, that theta falls more
for the social cue during the cue shift, and that at encoding valid cues lower
alpha with both cues but lower theta with the social cue and raise it with the
non-social one. The claims were written from the version of record, the
supplement and the preregistration, without the images of Figures 2 to 4 and
without the analysis scripts, which sit inside the dataset; the author read the
scripts and followed them where the paper leaves a detail open. Every claim
could be tested, the EEG ones on the authors' cleaned epochs of 47 participants.
The accuracy claims all reproduce, status being better on valid trials (0.6848
against 0.664, F(1,48) = 5.96, p = 0.018), and the authors' collated table gives
the printed ANOVA values. Theta in the cue shift is lower for the social cue (P
= 0.0206, printed 0.023), in a cluster at 3.30 to 3.50 s whose wavelets reach
past the onset of the items at 3.5 s. At encoding the social theta effect (P =
0.0122, printed 0.012) and both alpha effects (P = 0.0004 each) hold in every
rerun without suspect trials or participants. The non-social theta effect (P =
0.0432, printed 0.044) is fragile: with one participant left out it is not below
0.05 in 13 of 47 cases, and the assumed rule lets a cluster pass in 10.0% of 400
simulated data sets without an effect. `fig3-encoding-theta-up-alpha-down` is
partial because theta averaged over 3.5 to 4 s is above baseline at posterior
electrodes and not at anterior ones (-0.03 and -0.06 dB), though it rises
briefly near 3.75 s at both. The two reaction time claims are partial because
the criterion judges on means, which are 0.15 to 0.21 s above the printed
values, where medians match within 0.003 s. `supp-edan-absent` is partial for a
large cue type effect the paper does not report (F = 62.6 and 65.2), and
`supp-adan-cue-type` and `supp-adan-laterality-reversed` are not reproduced, as
both effects are significant in the opposite direction. With time zero at 2.5 s,
500 ms before the cue shift, both take the printed direction, but the ADAN and
EDAN interactions become significant; this variant was chosen after comparison
with the paper and decides nothing. Round 1 asked for the cost of the one-tail
rule to be stated, held that the paper's ERP windows very probably fell 500 ms
too early, and noted that no run was shown with the miscoded trials corrected or
without the cut-off blocks and noisy trials; the reruns added in reply showed
that one absence rests on a single participant. Round 2 found that the EDAN note
gave only the part of the 2.5 s variant that moves toward the paper, that the
record and the claims file disagreed on whether OSF holds the ERP data, and that
four other claims of absence had not been rerun; in reply the notes were
corrected, the OSF folder was shown to be empty and the reruns were added, with
no outcome changed. FieldTrip was not run, as it needs MATLAB, so its cluster
and wavelet routines were rewritten in Python and compared with MNE-Python where
the two can be compared. The author asked a reader no questions. The author's
work ran from 06:06 to about 07:03 UTC, and the notebook ran in 281 s at the end
of it and 389 s after round 2. All full runs passed; a few commands failed on
relative paths or missing arguments and were rerun.

The cleaned epochs (`data_ica.mat`) differ between valid and invalid trials
before the items appear at 3.5 s, when validity could not be known (major): at
3.3 to 3.5 s the left minus right frontal signal, signed toward the cued side,
is 0.23 uV on valid and 4.19 uV on invalid trials (p = 7e-07). In the raw
recordings of eight participants the two are alike until 3.5 s, and the scripts'
0.5 to 36 Hz filter, run forward and backward, creates the difference in all
eight, so analyses of the cue period in these epochs, such as ERPs or decoding,
are affected and the raw recordings are not. The other findings on the data are
minor. In seven participants the first main trial of the stick block has a wrong
condition code in the cleaned epochs, and in three of them (sub-20, sub-32,
sub-48) the validity is wrong too; the other 10,392 of 10,399 trials agree with
the behaviour. Three participants lack the last trials of one block, which the
README does not say: sub-02 has 84 of 112 stick trials, sub-07 has 64 of 112
avatar trials and sub-36 has 59 of 112 stick trials, the last because 53 were
rejected by eye. sub-08 and sub-47 have behaviour and no EEG, also unmentioned.
All 47 raw BrainVision headers name the original recording's data file, not the
file in the dataset, and there are no BIDS events files. The collated behaviour
table rounds most accuracies to two decimals without saying so, and the printed
ANOVA values come from it. PO5 and PO6 have no neighbours in
`code/neighbours.mat`, so no cluster can hold them, though the Figure 4 legend
lists both. The script of the ERP analysis is not deposited, and the OSF folder
"ADAN EDAN ERP Data" was empty when read on 2026-12-30. The deposited script
sets cfg.alpha = 0.025 where the paper gives 0.05, and tests 19 posterior
electrodes where the text names those of the Figure 4 legend. In the paper, the
absence of an interaction in theta over all electrodes rests on one participant,
as P is 0.119 with all 47 and 0.006 without sub-02, and four other results
reported as no difference each have a rerun with P below 0.05, down to 0.023 for
the alpha interaction without the three participants with cut-off blocks. The
Methods give 221 trials per participant on average after artefact removal, while
44 of 47 participants keep all 224 and the average comes from the three with
missing ends of blocks. Two printed statistics disagree with their own P values,
t(48) = 1.102 with P = 0.315 and F(1,48) = 0.142 with P = 0.798. Three questions
are put to the paper's authors: what event was time zero in the ERP analysis,
with a request to add the ERP data to the empty folder, whether the printed
cluster P values are those of one tail held against 0.05, and whether reaction
times were summarised by each participant's median.

The author's points on the protocol: the task says to start from `*_events.tsv`
and the dataset has none, so the `.vmrk` markers, `trialinfo` and the behaviour
tables were used; the reaction time criterion decides on means though the data
point to medians, and it was applied as written; the Methods use an alpha of
0.05 and the script 0.025, and the Methods were followed with the outcome marked
as assumed where it matters; the claims file, following the supplement, says the
ERP data are on OSF, where they were not found, so the cleaned epochs were used;
it does not say how to pin OSF inputs, and file id, version and SHA-256 were
recorded; it has no category for a failure that an undocumented setting may
explain, and "not reproduced" was kept with the variant in the notes; the Figure
3 criterion takes the mean over 3.5 to 4 s, which hides a short theta rise near
3.75 s, and it was applied with the rise described; it has no seed rule for
claims with several tests, and 0 to 3 was added to the claim's seed, one per
test; and it has no rule for an authors' file that conflicts with the paper's
figure, as with PO5 and PO6, so the file was kept for the main result and added
links were shown as a variant.
