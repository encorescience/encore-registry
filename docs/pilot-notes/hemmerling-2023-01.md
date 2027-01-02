# hemmerling-2023, Hemmerling et al. 2023

Two claims reproduced on the dataset, five partially, one not reproduced and
one blocked for missing data; the claims that also use the maximum voluntary
contractions (MVC) of the paper's Table S2 (`with_inputs`) are counted apart,
with nine reproduced, seven partially and three not reproduced. The link claim
`mvc-table-link`, which the author added to show that the table follows the
order of the dataset's participants, is left out of these counts and
reproduced, for the right hand only. Nineteen outcomes rest on an assumption,
most often that threshold-free cluster enhancement (TFCE) was run with
randomise's 3D default, and `beta-peak-decreases-with-n` is marked seed
sensitive. The first verification round agreed with 27 of the 29 outcomes and
gave `rostrocaudal-peak-c7` and `mvc-right-detectable-small-n` as partially
reproduced where the record had not reproduced and reproduced; the author took
the first and kept the second with the disagreement recorded. The second round
agreed with all 29, and no outcome changed after it, so there was no third
round. It pins version 1.1.1, as the version the paper cites, 1.0.0, has wrong
event times and a cut-off image. The paper, Hemmerling, Hoggarth, Sandhu,
Parrish and Bright, "Spatial distribution of hand-grasp motor task activity in
spinal cord functional magnetic resonance imaging" (Human Brain Mapping,
doi:10.1002/hbm.26458), scans the cervical cord of 26 adults in two sessions,
before and after acute intermittent hypoxia (AIH), while they grasp with the
left or right hand, and reports group activation on the side of the grasping
hand, densest in C7, that grows with more participants, a second run and
smoothing. The claims were written from the full text and the supplement,
without Figures 2 to 7; the paper links no code. Every claim could be tested
except the fall in MVC after AIH, but with the pipeline rewritten in Python and
a registration to the template of the author's own. All four maps of grasping
against rest have active voxels (3693 to 4629 of 26817), and the laterality
indices are 0.967 to 1.000, all within 0.1 of the paper; the index stays high
at every sample size, and at most 0.15% of the mask changes after AIH. With the
Ideal regressor activation is more ventral for both hands, as in the paper, but
the index for R > L is 0.417 against 0.230, and with the force-based %MVC
regressor the left hand is about balanced (0.028) and the right is not (0.378
against 0.062). C7 has the largest mean share of active voxels (26.6% against
24.9% for C6) but leads in only two of four maps. Six outcomes change when the
slices are moved by 1 to 4 mm in the template; the paper's slices probably lay
4 to 5 mm higher, and with slices 4 mm higher four partial results would be
reproduced. The height was kept because the discs of the T2 images support it
and moving it would be tuning to the paper. Eleven outcomes depend on the TFCE
setting. `no-deactivation` fails on 33 voxels at the edge of the cord, where
partial volume or a vessel may be the cause, and
`two-runs-versus-more-subjects` fails in all four readings; both would be
reproduced with the 2D setting. In `unit-mvc-dice` the %MVC and Ideal maps
overlap more than in the paper (0.550 against 0.34), and
`unit-mvc-ventral-dorsal-equal` fails on the right hand.
`mvc-right-detectable-small-n` reproduces on the first 14 participants only,
and random samples give it no support. Round 1 asked for the effect of slice
height and image scaling and noted a suspect pulse rate; in reply the author
found that the detector had counted the second bump of the pulse wave as a beat
in 13 of 52 scans and that the dorsal-ventral line put the extra row on the
wrong side, and modelled all scans again. On the new numbers
`c7-most-active-segment` went from not reproduced to partially and
`beta-peak-decreases-with-n` from reproduced to partially. Round 2 found
sentences the outputs did not support, which were corrected, and that the
partial results on segments may understate the agreement, which the record now
says. The author asked a reader no questions. The notebook took 41 minutes at
first, when it was run in full twice, and 57.8 at the end, close to the limit
of 60. Automatic disc labelling failed or drifted in some participants, so a
fit to the template sets the heights.

In all 26 participants the functional images of the two sessions have exactly
the same position matrix in their headers, though the sessions were separate
(critical). It fits the T2 image of session 1 in 24 participants and of session
2 in sub-15 and sub-29; in the other session the functional image lies a median
of 7.3 mm, and up to 223 mm, from the cord of its own T2 image, so registration
through the headers is wrong there and nothing in the files says so. In version
1.0.0 every event after the first has an onset 1 s too early in all 52 scans
(critical, fixed in 1.1.0). The 104 regressor files hold the right-hand
regressor only and do not say so (major). The MVC of each hand and session, by
which the paper divides the force, is not in the dataset; the right-hand values
can be recovered from the scale of the regressors, and the left-hand ones are
only in Table S2 (major). The functional image of sub-09, session 1, is cut off
in 1.0.0 and 1.1.0 and holds 262 of its 300 volumes (major, fixed in 1.1.1).
The other findings on the data are minor. The deposited Ideal regressors match
blocks of 14 s, not the 15 s grasps of the events files and the paper, and the
paper's correlation of 0.81 between the two regressors is found with 14 s only.
The second sessions of sub-04 and sub-05 have no T2 image, the functional image
of sub-16, session 1, has 32 rows front to back where the others have 44, the
physiology columns have no units or descriptions and the regressor files no
description at all, and the cord mask files of 1.0.0 have 300 volumes where one
is meant (fixed in 1.1.0). In the paper, the Results give an MVC decrease of
5.35 lbs for the right and 4.95 lbs for the left hand, and Table S2 the same
values with the hands exchanged; the deposited regressors imply 4.90 +/- 9.53
lbs for the right, which agrees with the table. The questions put to the
paper's authors are which hand fell by 5.35 lbs, which TFCE setting was used,
where the dorsal and ventral masks meet, whether the blocks were 14 s long in
the paper's models and for both hands, how the time to target was measured,
whether the cross-correlation was computed without demeaning, how the smaller
samples were chosen, how the %MVC regressor was scaled to unit amplitude, how
the C7 segment was bounded in Figure 5 and how the slices were placed in the
template.

The author's points on the protocol: it says to pin the version the paper
cites, but that version has wrong events and a cut-off image, so 1.1.1 was
pinned and the differences shown; the author may add only link claims to the
claims file yet must also set `data` and `depends_on`, which was done on 19
claims; it has no rule for a link that can be checked for one hand only, which
was called reproduced with the limit recorded; the criterion of
`c8-increase-mvc` has no case for an increase in both hands with C8 not the
smallest segment, and partial was recorded; the reader section accepts any
matching reading where the author section asks for the best supported one, and
the author section was followed; it does not rank the authors' files against
the paper's text for a method detail, and the files were used for the 14 s
blocks; the seed rule does not cover repeated random samples of participants,
and 20 draws with 1000 permutations each were used; it offers `not_runnable`
for software that cannot be locked but does not say how far a rewrite may go,
and the pipeline was rewritten and listed as a deviation; and it is unclear
whether an error fixed in a later version keeps its severity, which was rated
by its effect in the affected version.
