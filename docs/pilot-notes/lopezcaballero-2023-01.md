# lopezcaballero-2023, Lopez-Caballero et al. 2023

Twenty-one claims reproduced on the dataset, four partially and six not
reproduced, and three are blocked for missing data. Twenty-nine outcomes rest
on an assumption, for most of them the readings of the source analysis that the
paper leaves open: all 306 sensors, the magnitude of the source of the deviant
minus standard average, and the log10 of the window mean. Both verification
rounds agreed with all 34 outcomes and nothing was proposed after the second,
so there was no third round; the author's summary had been left in the notebook
given to the first verifier, so that round was not fully blind. It pins version
1.0.2. The paper, Lopez-Caballero et al., "Is source-resolved
magnetoencephalographic mismatch negativity a viable biomarker for early
psychosis?" (European Journal of Neuroscience, doi:10.1111/ejn.16107), records
MEG during a passive oddball task in first-episode psychosis patients and
controls, and reports that the mismatch negativity (MMN) to duration deviants
is reduced in left primary auditory cortex (A1) in the 26 patients with a
schizophrenia spectrum diagnosis (FEsz) against 26 matched controls, that the
MMN to pitch deviants is not, and that a smaller duration MMN in right A1 goes
with longer illness. The claims were written from the full text, without the
supplement or the figure images, and the paper links no code. The three claims
on grey matter volumes could not be tested; all others could, those on the full
sample with 60 of the paper's 67 participants. The source analysis is an
approximation, as a template cortex warped into each T1w image stands in for
the participants' own surfaces and parcels. The matched sample gives the means
and tests of Table 2. Duration MMN in A1 is lower in FEsz (F(1,50) = 5.56, p =
0.022; paper 4.11, .04), and in left A1 d is 0.577 (p = 0.043) against 0.61,
which is fragile, as only the adopted reading of four meets the whole
criterion. The right side does not differ significantly (p = 0.070), but its
effect is nearly as large (d = 0.513, against 0.28 in the paper), so the data
do not support a reduction confined to the left. Pitch MMN in A1 does not
differ (p = 0.175), but with magnetometers alone it does (p = 0.032 and 0.024),
and that claim would be not reproduced. `belt-dmmn-no-difference` is not
reproduced because duration MMN is significantly lower in MBelt and PBelt (p =
0.044 in both), where the paper has .07 and .06. In all patients against
controls the reduction is not significant (p = 0.086, and 0.169 on the left),
which the absent participants may explain. None of the source means of Table 3
is within tolerance, as they are 1.2 to 1.6 times the paper's; with
magnetometers alone 11 of the 22 belt means are, which would be partial. The
largest source lies in the four auditory parcels in 5 of 8 maps, and in the
right hemisphere it mostly falls in the neighbouring operculum, which a
template cortex may not resolve, so the record does not hold these failures
against the paper. The two claims on affective psychosis are partial, as the
pattern holds but only two and one of the four effect sizes are within
tolerance. The correlation of right A1 with the duration of illness is negative
and significant in both groups, and partial because rho in FEsz is -0.53
against -0.447. Round 1 found that the choice of sensors decides the pitch
claim, that the adopted reading had not been chosen blind, and that seeds,
artefact removal and scan dates needed checks at group level; in reply all 60
participants were registered under five seeds, which changes no outcome, and
the other checks were added. These showed ten participants, seven of them FEsz,
with an eye or heart electrode that no component matches; without them five
outcomes would change, among them the A1 duration reduction (p = 0.157), a
selection made after the results were known that decides nothing. Round 2 found
that much of the text quoted an earlier execution, which was corrected, and
that results varied between runs under the same seed; the author traced this to
linear algebra routines that round differently by processor type and fixed
them. Agreement with Brainstorm, the paper's software, is untested. The author
asked a reader no questions. In a first version four participants failed
Maxwell filtering with a fitted origin, so the default origin was used for all
after group results of the other 56 had been seen, and the first official run
ignored its registration seed, which was fixed with the same outcomes. The
author's final run took 2629 s; at the end the three notebooks took 59, 65 and
65 minutes and were run one by one, as together they exceed the two-hour limit
on a command.

The dataset holds 26 controls, 26 FEsz and 8 patients with affective psychosis,
where the paper studied 32, 27 and 8; the six controls and one FEsz patient it
left out for matching are missing, so its analyses of the full sample cannot be
repeated on the same participants (major). There are no T2w or BOLD images,
cortical surfaces, HCP-MMP parcellations or grey matter volumes, so the source
analysis can only be approximated and the volume results cannot be tested
(major); the T1w images are on three grids (0.7 mm in 43, 1 mm in 16, 0.8 mm in
one), and no file says how they were resampled. In snapshots 1.0.0 and 1.0.1
the continuation files of the recordings split at 2 GB are missing (none of 46
in 1.0.0, one in 1.0.1), so the end of most recordings is absent there, which
1.0.2 fixes (major). The other findings on the data are minor. The 46 files
named run-02 are not second runs but continuations of run-01, which BIDS would
name split-01 and split-02. The recording of 2268A stops after 1324 tones (442
s), as its continuation file is not in the snapshot. For 11 of 60 participants
the MEG date in `derivatives/participants.csv` is 1 to 44 days earlier than in
`scans.tsv` and the recording's header, so the durations of illness and
medication of the 9 patients among them may be too short; with the days
corrected, the correlation with the duration of illness in FEsz is -0.46 and
that claim would be reproduced. There are no `events.tsv` or `channels.tsv`
files, the trigger codes are given only in the README, and the electrodes for
eye movements and heart beat are typed in some recordings and not in others.
Recordings have 1500 tones, six of them 1324 to 1489, where the paper states
1600, and 52 of 60 are sampled at 3000 Hz, where it states 1000.
`VariableKey.csv` describes the positive and negative PANSS scores as the
scales of Shafer (2019), but in all 34 patients they are the sums of the
original scales that the paper cites. In the paper, the t tests of duration MMN
per hemisphere are printed with 56 degrees of freedom where 50 is expected,
Table 3 prints the same right PBelt values for duration as for pitch MMN, and
the Discussion gives pitch effect sizes of .03 and .04 where the Results give
.33 and .43. The questions put to the paper's authors are which sensors entered
the inverse solution, whether the standard was subtracted before or after it,
which value of a vertex was averaged, whether the log10 was taken of the window
mean or of the time course, which regularisation, depth weighting and dSPM
scaling were used, and whether the dataset's 26 and 26 are the matched sample.

The author's points on the protocol: the five-seed rule is not feasible when
the randomness sits in a 45-minute preprocessing step, and five seeds were
first run on three participants only; it has no check that a seed takes effect,
such as running twice and comparing, which would have caught the ignored seed;
file identifiers in the header are impractical for 167 files, and the checksums
were printed in a data-check cell; it has no rule for fixing the pipeline after
seeing results, and both cases were disclosed; it does not cover readings that
cannot be the paper's but match some of its values, and they were shown without
deciding an outcome; it is unclear whether full-sample claims should be tested
or blocked when a few participants are missing, and they were tested with the
deviation stated; it gives no guidance on a missing supplement, which the
notebook says was not available; it is unclear how to record problems found
only in older dataset versions, and `versions` and `fixed_in` were used; and
conclusions inside the hashed notebook mean that correcting one sentence forces
another full 45-minute run.
