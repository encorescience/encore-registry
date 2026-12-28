# cano-astorga-2023, Cano-Astorga et al. 2023

Ten claims reproduced on the dataset, four partially, none not reproduced and
one blocked; the 14 claims that also use values of area BA21 from outside the
dataset (`with_inputs`) are counted apart, with six reproduced, six partially,
one not reproduced and one blocked. Both blocks are for missing data. Two
outcomes rest on an assumption: `suppfig2-random-distribution`, on what counts
as leaving the envelope and on the box, and `sas-lognormal`, on the
distributions compared. Both verification rounds agreed with all 29 outcomes
and nothing was proposed after the second, so there was no third round, but the
spatial analysis was changed after round 2 and that change has not been
reviewed. It pins version v1. The paper, Cano-Astorga, Plaza-Alonso, DeFelipe
and Alonso-Nanclares, "3D synaptic organization of layer III of the human
anterior cingulate and temporopolar cortex" (Cerebral Cortex,
doi:10.1093/cercor/bhad232), reconstructs synapses in FIB/SEM stacks from three
autopsy cases in BA24, ventral and dorsal BA38 (vBA38, dBA38) and BA21, and
reports that dBA38 has the highest synaptic density and the smallest asymmetric
synapses (AS), and that most synapses are AS on spine heads. The claims were
written from the full text and the supplement, without the images of the main
figures; the paper links no analysis code. Density, spacing, spatial
distribution, size, shape and targets could be tested on the 27 stacks of BA24,
vBA38 and dBA38. The two claims on the volume of neuropil and cell bodies could
not, as they need the semithin sections, and BA21 enters mostly through its
printed values or is left out; without its recordings the criteria cap three
claims at partial. Corrected density is 0.469, 0.512 and 0.721 synapses per um3
in BA24, vBA38 and dBA38, within tolerance. dBA38 is highest, with adjusted p
of 0.042 against BA24, 0.047 against BA21 and 0.070 against vBA38 over six
pairs; the last falls short because the fixation artifact correction is
missing, and is 0.029 with the frame volumes the paper prints. AS are smallest
in dBA38 against both regions that could be tested.
`table1-vba38-as-smaller-than-ba24` is not reproduced (p = 0.120), though the
Kolmogorov-Smirnov test of the same data does find a difference (p = 0.0027).
That outcome and four partial ones depend on BA24 stack AB2 S2 and would each
meet their criterion with the stack counted in its box-shaped frame, which is
not shown to be what the paper counted. Spines with more than one AS are most
frequent in BA24 (2.77%), but not significantly. The match on spatial
randomness is weak: 19 of 27 stacks fit against 21 +/- 2.1 in the paper, with
all segmented synapses under the claim's seed, and 14 to 17 under the four
other seeds. Round 1 found that the BA21 archives had not been examined, that
five outcomes hang on stack AB2 S2 and that the 200 nm rule for leaving the
envelope was the author's own and insensitive; in reply the archives were
opened and hold no synapse areas, frames, shapes or targets, the dependence was
stated, and the rule was replaced by two consecutive distances, read from the
arrow of Supplementary Figure 2A. Round 2 asked about a stack that left the
envelope in R but not in the Python port, which showed that the functions were
not those Spatstat's envelope uses; once rewritten, the reading that had given
19 stacks gave 17, outside tolerance, and the outcome now rests on the other
reading. The author asked a reader no questions. The author's run took about 40
minutes, and the notebook ran in 251 s at first and about 20 minutes at the
end. The first full run failed on a table join, which was fixed, and a download
of the supplement from Europe PMC failed.

BA24 case AB2 has 520 synapses in the counting frame where the paper prints
432, while every other case agrees to two synapses (major). The excess is
likely in stack S2, which has 244 synapses where the printed totals leave 156;
the files are consistent with themselves, and neither of the stack's frames
gives the paper's numbers. The dataset does not hold the BA21 stacks, the
semithin section counts behind Figure 2 or the fixation artifact correction of
the frame volumes (major). Four of the seven BA21 stacks are in EBRAINS
5F04-N97, without areas of the synaptic apposition surface (SAS), counting
frames, shapes or targets, and their AB3 stacks hold 10 symmetric synapses (SS)
where the paper counts 30 inside the frame; the three stacks of case AB7 were
not found on EBRAINS, the only archive searched. The centroid tables and the
raw tables use different counting frames, and nothing in the files says so
(major): the raw tables mark 5,575 synapses as inside an adaptive frame and the
centroid tables list 3,943 inside a box-shaped one, 3,763 of them in both, so
dividing the listed centroids by the volume in the CF files gives a density
that is too low. The other findings on the data are minor. The raw tables of
dBA38 AB7 S4 and vBA38 AB3 S3 have no SAS area column, a finding lowered from
major in round 2, as the segmentation archives hold the areas for 428 of 428
and 265 of 272 synapses. The number segmented before exclusion differs from the
paper in vBA38 (2,425 against 1,801) and BA24 (2,173 against 2,052). Three
pairs of synapses within 5 nm of each other look segmented twice, and four
synapses tagged as duplicated are marked as inside the frame. The tags have no
description, mix vocabularies between stacks and are sometimes misspelled or
garbled, and the archives disagree with the raw tables for a few synapses. In
the paper, the corrected nearest-neighbour distances of BA24, vBA38 and dBA38
follow a factor of about 0.93 where the Methods give 0.97; the Methods speak of
37 stacks but list 34; the share of complex-shaped AS in BA21 is 33.0% in the
text and 23.0% from the counts; and the 432 synapses printed for BA24 AB2 in
860 um3 give 0.50 per um3, not the printed 0.61, which the 520 of the dataset
do give (0.605). Four questions are put to the paper's authors: which synapses,
box, edge correction, distances and rule for leaving the envelope the spatial
analysis used; what the units of the density and nearest-neighbour tests were
and which pairs of regions were compared; how the SAS distributions were fitted
and compared; and for Figure 9 how synapses were assigned to a spine, whether
the shares are of spines or of synapses and which regions were compared.

The author's points on the protocol: the supplement files under `paper/` were
git-lfs pointers without content in the author's session, though the first
verifier could read them; it does not say how to record another paper's public
dataset that this paper reuses, and 5F04-N97 was listed under `inputs` with no
link claim; `measured` cannot mark an expected value as untested, so the
regions were named in the notes; it is unclear what `seed_sensitive` refers to
when several readings can each satisfy a criterion, and the flag was left out
at first and set after round 1; it does not say how to treat an assumption
chosen after exploratory runs, which was disclosed with the results for other
ranges; it does not say whether software in another language should be ported
or the claim blocked, and the Spatstat functions were written in Python, as R
is not in the locked environment; the nearest-neighbour criterion lists
expected values without saying they must be within tolerance, and its text was
followed with BA21 outside noted; some criteria assume that BA21 is either
available or not, and with four of seven stacks they were used where positions
suffice and the printed values elsewhere; and the severity scale does not cover
a count mismatch where the paper may be at fault, and the BA24 case was rated
major because it changes outcomes.
