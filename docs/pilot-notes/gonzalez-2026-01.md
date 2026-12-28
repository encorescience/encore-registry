# gonzalez-2026, Gonzalez et al. 2026

Thirteen claims reproduced on the dataset, six partially, four not reproduced
and fourteen blocked: `ed10d-odor-specificity` as `methods_underspecified`,
and thirteen as `other`, twelve not attempted within the five-hour run and
`ed7-feedforward-lags` run and then removed. The two claims on the Allen Brain
Observatory Visual Coding Neuropixels data (`data: elsewhere`) are counted
apart and were not attempted. Three outcomes rest on an assumption:
`ed5b-ca3-rsc-rotation`, that the half-session window fits keep the session's
number of significant dimensions, `ed17d-ca1-ca3-aligns-after-maze`, that the
sleep subspaces keep the maze subspace's number, and `ed15-sorting-quality`,
on the form of Hill's refractory violation measure. The first verification
round saw the 23 claims in the notebooks; it agreed with 21, gave
`fig3b-members-fire-more` and `fig3c-members-deep` as not reproduced where the
record had partially reproduced, and found that every analysis had used the
207 RSC units labelled pyramidal where the claims file and the paper's counts
take the 708 not labelled narrow interneuron. In reply the RSC population was
corrected, which moved `fig1f-gini-decrease`, `fig1g-rotation-within-vs-across`,
`ed5c-hippocampus-rotates-more`, `fig3b-members-fire-more`,
`fig5b-post-sleep-reactivation`, `ed17c-weights-stable-ca1-rsc` and
`ed17d-ca1-ca3-aligns-after-maze` to reproduced, `fig5b-pre-sleep-near-zero`
to partially reproduced and `fig3b-members-burst-more` to not reproduced;
`fig3c-members-deep` was kept as partial, which the verifier accepted in round
2. The second round agreed with 38 of the 39 outcomes and held that
`fig5b-pre-sleep-near-zero` should be not reproduced, as the notebook had
dropped CA1-RSC sessions the claims file keeps; the author proposed that
change and, after refitting sub-M05 20240731 with its clock offset corrected,
a change of `ed17d-ca1-ca3-aligns-after-maze` to partially reproduced, and a
third round reviewed those two claims and agreed with both. It pins version
0.260319.2023, the only published version; the paper cites none. The paper,
Gonzalez, Voroslakos et al., "Subspace communication in the
hippocampal-retrosplenial axis" (Nature, 2026), applies partial canonical
correlation analysis (pCCA) to Neuropixels 2.0 recordings of CA3, CA1 and RSC
in mice on novel and two-maze linear tracks, in odor sessions and in sleep
before and after the maze, and to SiNAPS recordings of DG, CA3, CA2 and CA1,
and reports that cells weighted heavily in one communication subspace are
weighted heavily in others, that weights grow less sparse from CA3 to CA1 to
RSC, that a region's subspaces with different partners are rotated against
each other and change between mazes, that subspace members fire and burst
differently and sit deeper in the cell layer, and that maze subspaces
reactivate in post-maze sleep. The claims were written from the accepted
author manuscript in PubMed Central without any figure image, and from the
authors' repository (joaqgonzar/pCCA-Hippocampus, commit ff57929) and
partial_CCA 0.1.0, which hold the code for only some of the analyses. The cell
counts reproduce under the not-narrow RSC rule (novel-maze 1171 CA1, 676 CA3,
708 RSC). The weight overlap reproduces for all six pairs (pooled r 0.447 to
0.742, four of six reaching the paper's P < 1e-20), and the Gini order CA3 >
CA1 > RSC holds under all twelve readings (Page's L p = 1.7e-05 to 0.0023).
`fig1g-rotation-within-vs-across` reproduces only under reading (b), which
compares a half-session fit with the whole session (within 61.8 against
across 74.2 degrees, 10 of 13, p = 0.040); readings (a) and (c) go the other
way, and without sub-M05 20240731 reading (b) gives p = 0.064. Round 2 judged
reading (b) a misreading of the Results, and the question went to a reader in
`questions/gonzalez-2026.yaml`. `ed5b-ca3-rsc-rotation` fails in the main
analysis, and the variants with the same number of dimensions for both angles
reverse it. `ed5c-hippocampus-rotates-more` holds for CA1 against RSC (p =
0.020) and not for CA3. `fig2c-weights-across-mazes` gives R = 0.485 under
reading (b), above every shuffle of a null with mean 0.284, and 0.395 under
reading (a), below the tolerance. In `fig2d-cross-maze-generalization` both
parts hold for 2 of 3 pairs, and in `ed8de-rates-and-information-stable` the
rates hold while the mutual information changes by a median 0.59 and 0.17,
above the claims file's 10%. Members fire more in all three regions, but RSC
members also burst more under every reading (p = 2e-06 to 0.012), so the
hippocampus-only burst claim fails. `fig3c-members-deep` holds in CA1 only
(two of three regions with the corrected session), and
`fig3d-deep-spatial-superficial-odor` in navigation only (p = 0.0045; odor p =
0.51). All four parts of `fig5b-post-sleep-reactivation` hold, the CA1-RSC
ripple test at p = 0.052; in `fig5b-pre-sleep-near-zero` one t value of four
is within tolerance and CA1-RSC ripples give p = 0.061. With the corrected
session `ed17d-ca1-ca3-aligns-after-maze` holds only in the partner-weight
variant (p = 0.034; CA1 weights p = 0.052). In `ed15-sorting-quality` members
have higher refractory violation rates in 2 of 8 comparisons. The surrogate
test was repeated under five seeds on one session only, where the number of
significant dimensions changes with the seed; repeating it on every session
was judged too costly. The author's first session ran the entry twice, 66 min
each; an out-of-memory kill came from a column selection that copied a 5.5 GB
matrix, and the time-lag notebook ran on all 12 sessions (18 min) but its
summary cell failed on sessions with fewer than ten dimensions and there was
no time for another full run. With the larger RSC population the odor claims
moved to a third notebook so that none runs over an hour, and the final run
took about 36, 21 and 40 min.

In sub-M05 20240731 position and speed are about 6 s off the spike clock
(critical): CA1 spatial information peaks with the spikes shifted by +6 s
(0.543 bits per spike against 0.139 at no shift), where another session of the
same mouse peaks within 1 s of no shift, ripples line up with the spikes at no
shift, and nothing in the file marks the offset. The three two-maze sessions
(sub-M01 20240318, sub-M02 20240318, sub-M03 20240624) are described as "Novel
Maze Session with Pre and Post sleep" like the 12 novel-maze sessions, and the
files mark neither maze (major); they can be told apart only by one gap of 22
to 128 s in their position samples, and then give 275 CA1, 74 CA3 and 119 RSC
cells against the paper's 272, 74 and 119. The paper says only pyramidal cells
were analysed, but its RSC counts (708 and 119) equal the units not labelled
narrow interneuron, most of which the files label Wide Interneuron or Unknown,
so a user who selects pyramidal cells gets 207 and 24 (major). Position in
sub-M05 20240729 spans -0.53 to 0.61 along the track, where the other 14 maze
sessions span about 2.4 to 117, and it holds 4 NaN values along the track
(major). Position is stored in centimeters with conversion 0.01, which makes
the track about 1 cm long. In the two-maze sessions each maze lasts 14 to 29
minutes of position samples, where the paper describes 30. The odor sessions
hold no respiration or inhalation times, to which the paper aligns its odor
responses, and no file holds a trials table, so trials were taken from
position. In the paper, the per-session cell counts are given as mean +/- a
spread that matches the standard error (CA1 97.6 +/- 12.3; the standard
deviation over the 12 sessions is 42.6) without saying so. Three questions are
put to the paper's authors: what the half-session subspace of the within angle
is compared with and how many dimensions the window fits keep, how the
dimensions of the sleep subspaces of Extended Data Fig. 17d were chosen, and
which form of Hill's refractory violation measure was used.

The author's points on the protocol: editing a result cell invalidates the
run, so a slow entry needs two full runs, and the README is inside the hash;
runs in the foreground double the wall time; the rule of one generator per
claim does not fit a surrogate test shared by about 20 claims, which was
seeded from the first claim that uses it; the five-seed check would quadruple
the run time here and was made on one session; there is no blocking reason
for claims left unattempted when time runs out, and `other` was used; a
criterion may name a different rule from the one the paper's own numbers
imply; it does not say which reading a dependent claim takes when its parent
matched none; and the memory guidance did not prevent an out-of-memory kill.
