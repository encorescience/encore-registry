# aubonnet-2026, Aubonnet et al. 2026

Sixteen claims reproduced on the two datasets, two partially and 11 not
reproduced, and 15 blocked as `methods_underspecified`. Ten outcomes rest on an
assumption, mostly the reading adopted where the Methods leave a step open, and
one of them, `dynamic-medicated-unmedicated-no-difference`, is also marked seed
sensitive. Both verification rounds agreed with all 44 outcomes and nothing was
proposed after the second, so there was no third round; the first gave
`methods_underspecified` as the reason for the blocked claims where the record
had `other`, and the author took it. It pins version 1.0.1 of both datasets. The
paper, "What Static Connectivity Misses: Dynamic Alpha-Band Brain Network States
in First-Episode Psychosis" (Brain Topography, doi:10.1007/s10548-026-01249-9),
pools the resting EEG of 78 people with first-episode psychosis (FEP) and 60
controls, computes alpha-band connectivity (wPLI) between 68 cortical regions,
and reports lower static connectivity in FEP, five brain network states (BNS)
with group differences in some of them, and correlations with symptoms and
cognition, mostly in medicated or unmedicated FEP taken apart. The claims were
written from the full text and the supplement, without images of main Figures 2
to 8; the paper links no code. The cohort, the clinical tables, the static
measures and the claims that need no state number could be tested, but 15 claims
that depend on a numbered state could not, as no state found here fits the
paper's descriptions and the paper gives no centroids. The counts, cognitive
scores and symptom scores match the paper, and alpha power differs between the
groups (p = 0.039). Static strength and clustering lean lower in FEP without
reaching significance (p = 0.084 and 0.080, and above 0.05 in every reading).
The network test finds one network lower in FEP (p = 0.038), but with 92 edges
against the paper's 1694, and it is fragile: without ten people it has 6 edges
and p = 0.14. The edge-wise index built on that network reproduces (p = 0.0016),
but the test is circular and the record does not count it as independent
evidence. Five states are chosen, though other seeds often favour 3 or 4, and in
the main reading one state is led by visual, three by motor and one by auditory
nodes, where the paper has three visual and two default mode states. The
blocked claims were also tested in all five states, and some would come out the
same under any numbering: the lower variation (CV) of path length in BNS 1 of
FEP appears in no state (smallest corrected p = 0.66), while the correlations of
state strength and clustering with avolition in unmedicated FEP hold in all five
in the main reading. The static
correlations with anhedonia and avolition in unmedicated FEP reproduce in every
reading (r = -0.656 and -0.696 for strength), the one with bizarre behaviour is
a near miss (r = -0.469 where the criterion asks for more than 0.5), and those
with positive formal thought disorder in medicated FEP are weaker and not
significant. Total explained variance is not significantly lower in medicated
FEP (p = 0.082), and its correlation with thought disorder is not significant in
FEP as a whole (r = -0.29, p = 0.070). The absence of differences between
medicated and unmedicated FEP is not reproduced, but rests on 3 of 76 values
with no correction across metrics, and one of five seeds finds none. Round 1
found that one form of explained variance was computed but never tested, that
the choice of the uncentred form was not stated as an assumption, and that
single windows are close to the noise level; in reply every form was tested, and
combined readings, a noise reference and simulated sources were added. Round 2
found that the text described another run than the one saved in the notebook (92
edges against 75, p = 0.038 against 0.044). The notebook had been executed again
after the text was written, most likely on a different kind of processor, and
the ICA amplifies differences in rounding; the processor instructions are now
fixed, the re-run gives the numbers in the text, and the summary sets both runs
side by side. The author asked a reader no questions. The notebook ran in 48
minutes at first and 56 at the end, against a limit of 60, so restarts were cut,
and the seeds repeat the clustering and permutations but not the preprocessing.

Five people in ds003944 appear under two ids, such as sub-2174 and sub-2174A,
with the same sex, race and 67 clinical and cognitive scores, ages 1 to 23 days
apart and different recordings, and `participants.tsv` does not say that they
are the same people (major); an analysis that takes the participants as
independent is wrong by five, and counting each person once turns the 143
recordings into the paper's 138 people. The other findings on the data are
minor. Three recordings of ds003944 hold a stretch in which all 60 EEG channels
are exactly zero, sub-2124 (21 s), sub-2135 (14 s) and sub-2176A (11 s). 55 of
the 143 recordings are sampled at 3000 Hz, where the paper states 1000 Hz for
all. `sans.json` puts SANS item 8 (inappropriate affect) under alogia, while
only the scale's own grouping with affective flattening gives the means of the
paper's Table S1. The sidecars name TP9 as the reference, but ds003944 stores an
ordinary signal under that channel and ds003947 has no such channel, and neither
dataset has electrode positions. Chlorpromazine doses are missing for sub-2000
and sub-2054, the SAPS, SANS and GAS scores for sub-2015 and sub-2178, and the
overall MCCB score for sub-2015 and sub-2125, without a note. In the paper, the
mean ages of the groups are swapped between the Methods and Table S1, and the
data agree with the table; Table S1 names Welch's t-test but prints the degrees
of freedom of the pooled test; the counts of Table S2 include the two people
without symptom scores as symptom-free, and without them one comparison the
paper calls not significant has p = 0.040; the correlations of BNS 5 with
attention are placed in unmedicated FEP by the Results and in medicated FEP by
the legend of Figure 8; and the network threshold of t = 2.5 looks nearer 2 in
Figure S1B, read by eye, where a threshold of 1.5 gives 1054 edges here. The
questions put to the paper's authors are which rules defined non-brain
components and bad windows, and which template, source orientation and averaging
were used; how the phase for the wPLI was taken; how the k-means input, the
explained variance and the choice of five states were defined, with the
centroids of the states; which 91 metrics entered the principal component
analysis and whether they were scaled; the tails and variances of the tests and
which variables were residualised; and which threshold the network test used.

The author's points on the protocol: no `blocked_by` value fits a claim that
cannot be judged because a parent claim was not reproduced; it does not say
whether a claim on a numbered state can be judged when every numbering gives the
same answer, and such claims were blocked with the results in the notes; step 3
says that several readings do not apply to claims of absence while step 1.6 asks
for every reading, and all were run, with the outcome judged on the main one;
repeating a 27-minute preprocessing under five seeds does not fit the time
limit, so only the clustering and permutations were repeated; seeds are defined
per claim and not for steps that many claims share, and that of
`fig2-static-strength-lower` was used; the severity table covers one recording
stored as two but not one person under two ids with different recordings, which
was rated major; and conclusions sit in the notebook, so correcting one number
cost another run of 48 minutes.
