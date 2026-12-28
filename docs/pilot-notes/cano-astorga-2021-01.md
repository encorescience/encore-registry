# cano-astorga-2021, Cano-Astorga et al. 2021

One claim reproduced on the dataset, seven partially, three not reproduced and
20 blocked; the claim that also uses the TEM images of an earlier study
(`size-frequency-higher-density`, `with_inputs`) is counted apart and is
blocked as well. All 21 blocks are for missing data. Six outcomes rest on an
assumption: the position of the counting frame, which the paper does not give,
leaving out the unfinished stack AB1-T2-L3-S2, or running a test on case means.
Both verification rounds agreed with all 32 outcomes and nothing was proposed
after the second, so there was no third round; the author's table of outcomes
had been left in the first verifier's copy by mistake, so round 1 was not
blind. It pins version v1. The paper, Cano-Astorga, DeFelipe and
Alonso-Nanclares, "Three-Dimensional Synaptic Organization of Layer III of the
Human Temporal Neocortex" (Cerebral Cortex, doi:10.1093/cercor/bhab120),
reconstructs synapses in 22 FIB/SEM stacks from three autopsy and five biopsy
cases, and reports their density, spatial distribution, size, shape and
postsynaptic targets for asymmetric (AS) and symmetric (SS) synapses. The
claims were written from the full text and the supplement, without the images
of the main figures; the paper links no analysis code. Density, counts, the
AS:SS ratio, spacing by case, spatial distribution and synaptic size could be
tested, on five cases and 10 stacks. The seven shape claims and eight target
claims could not, as the files have no such labels, nor could the three that
need case H47, the size of the full sample, or the differences in density and
nearest-neighbour distance between autopsy and biopsy, where 3 against 2 cases
cannot give P below 0.2. Overall density is 0.509 synapses per um3 against 0.60
+/- 0.11, near the lower limit, and falls to 0.486 with AB1-T2-L3-S2 counted
over its whole depth. By case, density is within tolerance in 2 of 5 and the
counts in 1 of the 3 cases with all their stacks. The AS:SS ratio does not
differ between the groups (P = 0.56), but AS are 96.53 and 96.86% where the
paper has 93. AS are larger than SS in all five cases, with P = 2.4e-12 in
autopsy and 0.055 in biopsy, where there are 15 SS; the autopsy result rests on
AB2, which has 33 of the 44 SS, and without it P = 0.055. The size
distributions of AS and SS differ in autopsy but not in biopsy (P = 0.19), and
would differ in both (biopsy P = 0.040) if the other three faces of the frame
exclude. AS size in autopsy and biopsy does not differ on case means (P =
0.80), a test that could not have found a difference, and does in its
distribution (P = 0.0013), driven by H38. `suppfig4-random-spatial-distribution`
is not reproduced, with 0 of 10 stacks inside the envelopes against 21 of 22,
but about 60% of random patterns fail the same rule, and a variant with a fixed
5% error rate does not reject 9 of 10 stacks for counted synapses, so the
outcome cannot tell whether the paper's finding holds. Round 1 found that this
rule and the test on case means could not decide their claims, that the
segmented part of AB1-T2-L3-S2 is sparse too, that few SS are segmented and
that the area measure was tested only on flat disks; in reply simulated
synapses were passed through the counting rule, tests without AB2 and on curved
shapes were added, and the limits were stated. Round 2 found eight sentences
the outputs did not support in full, which were corrected with no outcome
changed. The author asked a reader no questions. The notebook ran in about 2
minutes at first, 206 s after round 1 and 136 s at the end. No registry run
failed; one exploratory script crashed on a column name and was fixed.

The files lack what most of the paper's findings rest on (major): the areas of
the synaptic apposition surface (SAS), the shape and postsynaptic target of
each synapse, the counting frames and the images, and three cases (H60, H47 and
H94) and 12 of the 22 stacks are missing, although the paper's data statement
points to this dataset. The SAS areas were therefore computed from the
segmented voxels with the algorithm the paper cites. Stack AB1-T2-L3-S2 is
segmented in half of its depth, its 56 synapses all below 3.13 um of 5.82 um,
and nothing in the files or the description says that it is unfinished (major).
Symmetric synapses are few or absent in most stacks (major): AB1 has 2 among
500, AB3 10 among 431, H18 9 among 286 and H38 9 among 407 (0.4 to 3.1%), where
the paper counted 4.8 to 8.9%, and whether they were not segmented or are
labelled asymmetric cannot be told. Some files are working versions (major):
AB1 has 500 segmented synapses where the paper counted 605, the two H38 .seg
files hold 25 annotators' notes in Spanish, 14 of them asking for a review, and
the .seg files of five stacks hold 35 doubtful objects ("Dudosas") that the
tables leave out without saying so; for AB2, AB3 and H18 it is not shown that
the files differ from those behind the paper. The other two findings are minor:
the EBRAINS description says 9 valid image stacks where the files and the data
descriptor have 10, and the columns of the tables have no description or units.
In the paper, the P value for perforated synapses in autopsy is 0.028 in the
Results and 0.0028 in the legend of Figure 4, and its own counts give neither.
Five questions are put to the paper's authors: where the planes of the counting
frame lay in each stack and which three excluded, by what rule a stack was
judged to fit spatial randomness and on which centroids and volume, whether the
Mann-Whitney test on AS size was run on cases, stacks or synapses, whether a
nearest neighbour can lie outside the counting frame, and what volume was
removed from each stack for the fixation artifact.

The author's points on the protocol: it does not say how to judge "every case"
or "most cases" when only some cases are in the dataset, and the cases present
were judged, with a deviation recorded; it does not cover a test that cannot
reach significance with the cases available, and those claims were blocked as
`data_missing` with the values shown; its false-positive rule applies only when
the paper states a chance level, so a criterion that random data fail was
followed with the caveat recorded; it has no rule for excluding unfinished
data, and the stack was left out as an assumption with both results shown; no
finding kind fits working files, and `other` was used; it does not say whether
to recompute a missing derived measure with a cited algorithm, which was done
with a second measure as a check; `measured` needs one value per expected
value, which fails when cases are absent, so it was left out there and the
values put in the notes; and the identifier appears as both `5F04-N97` and
`5f04-n97`, and the author used the lower case.
