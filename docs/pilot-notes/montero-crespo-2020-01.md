# montero-crespo-2020, Montero-Crespo et al. 2020

Twelve claims reproduced on the dataset, 29 partially and seven not reproduced,
and 10 blocked, all for missing data; the link claim `link-per-case-counts`,
which compares the synapse counts per case and layer with the paper's
supplementary tables, is counted apart and is partially reproduced. Eight of
the 59 outcomes rest on an assumption, a counting frame for stratum radiatum
with the median margins of the 45 frames deposited for other layers. The first
verification round agreed with 58 of the 59 outcomes and gave
`fig2a-density-by-layer` as partially reproduced where the record had
reproduced; the author took it. The second round agreed with all 59, and no
change was proposed after it, so there was no third round. It pins version v1
of both datasets. The paper, Montero-Crespo et al., "Three-dimensional synaptic
organization of the human hippocampal CA1 field" (eLife,
doi:10.7554/eLife.57013), reconstructs 24,752 synapses in 75 FIB/SEM stacks
from five autopsies and compares the density, spatial distribution, size, shape
and postsynaptic targets of asymmetric (AS) and symmetric (SS) synapses across
five layers: stratum oriens (SO), deep and superficial stratum pyramidale (dSP,
sSP), stratum radiatum (SR) and stratum lacunosum-moleculare (SLM). The claims
were written from the full text and Supplementary file 1, without opening the
figures; the paper links no analysis code. Density, spacing, AS and SS
proportions and, outside SR, size could be tested, while targets and shapes
could be tested in SO, dSP and SLM only. The four light microscopy claims could
not be tested, nor could the total synapse counts and five claims that turn on
sSP or SR. Of the 29 partial outcomes, 14 are partial only because layers are
missing. Mean density is 0.698 synapses per cubic micrometre against 0.67, on
the printed volumes and without SR. sSP is the densest layer (1.141) and SO the
least dense (0.452), but sSP is above tolerance and dSP differs from it too (p
= 0.0062), which the missing low-density cases of sSP explain. Spacing, its
correlation with density (R2 0.885) and the higher share of SS in SLM (10.76%)
reproduce. `figs2-1-random-distribution` is not reproduced, with 1 of 62 stacks
inside the envelopes of all three functions; every stack inside is out of reach
even for random patterns, but about 42 of 62 would be expected.
`fig6a-as-larger-than-ss` fails with p = 0.056 against 0.032 although both
means are within tolerance, and the paper's own printed values give the same
0.056 on the layers held, so the miss is not evidence against the paper.
`fig5-axospinous-as-most-abundant` fails because SS on shafts outnumber AS on
shafts in dSP (224 against 202), where the paper counts 176; the excess is all
in case AB2. The area distributions differ in 10 of 17 KS tests on single
synapses, macular SS are significantly smaller than perforated and fragmented
SS, 3 of 16 ANOVAs of shape size across layers are significant (p = 0.021 to
0.044), and SS curvature differs between layers by a narrow margin (p = 0.048).
Round 1 found that the density outcome rested on volumes corrected for
shrinkage only, that the effect of the assumed frame on SS counts was not
tested, that the absence of target and shape tags in 6HRE-F2Y was not shown and
that the cause of the `fig6a-as-larger-than-ss` failure was not shown; in reply
the printed volumes were adopted for density, all 45 frames were run (dSP
against SR gives p from 0.0032 to 0.041, never below 0.001) and every tag was
listed. Round 2 listed 14 sentences that the outputs did not support or that
went too far, which were corrected with no outcome changed. R was not
available, so the spatial functions were not compared with spatstat's own. The
author asked a reader no questions. The notebook ran in about 4 minutes at
first and 256 s at the end. The file listing failed once and now retries, and
an edit that made the spatial test look better by shrinking a box until it was
almost empty was caught and reverted before the final runs.

The position files of stack SO AB2 S2 in NRFB-7N5 are byte-identical copies of
those of S1 (critical, which the second verifier called borderline): they have
390 rows where S2's own spreadsheet has 338 synaptic apposition surfaces (SAS),
so a spatial analysis from them counts S1 twice; the right positions are in
S2's .seg file. 12 of the paper's 75 stacks, sSP and SR of cases AB4 and M17,
are in neither dataset (major). Eight of the nine SR stacks have no counting
frame, and SAS measures are deposited for two of the nine (major). 6HRE-F2Y
holds no postsynaptic targets, and shapes for one SR stack only (major).
Neither dataset holds the light microscopy, and the paper names no archive for
it (major). The SR files have a larger share of SS than the paper for the same
cases, 4.70% of all synapses held against 3.28% (major). The Synapse column of
the SAS sheets keeps the class a synapse had before it was reclassified, which
misclassifies 48 SAS in sSP, against 105 SS in all, and 7 in SR AB3 S4 (major).
The other findings on the data are minor. Shape and target sit in a Tags column
that neither data descriptor explains, in mixed Spanish and English, with
"warning" and "duplicated" tags left unexplained. The SAS sheets of sSP have 17
SAS of synapses not flagged as inside the counting frame and lack 23 that are,
and five of the nine spreadsheets lack the Perimeter and Area Ratio columns.
Four SAS have areas of about -1e30 to -1e31 square nm and 38 a curvature of
exactly 0 or just below. The sSP files have 2 to 7% more or fewer synapses in
the counting frame than the paper prints, while the 15 case and layer pairs of
NRFB-7N5 match exactly. The .seg file of sSP AB1 S1 holds 913 SAS for 463
synapses, as 450 numbers are used twice. In the paper, Supplementary file 1V
counts 44 SS on shafts in dSP of AB2 where the files have 92, but the mean SAS
area in Supplementary file 1M is the one the files give with all 92, so its
counts and sizes disagree; and the intersynaptic distances printed as corrected
for shrinkage equal the uncorrected ones (ratio 1.001). Six questions are put
to the paper's authors: which of the two counts is right, whether the printed
distances are corrected, what the fixation artifact factor of each stack is,
what the margins of the counting frame were in SR, which settings and stacks
gave the F, G and K plots, and whether the KS tests were run on single synapses
or on binned frequencies.

The author's points on the protocol: it does not say how to judge a criterion
that spans five layers when three are held, and a rule was written in the
notebook header (at most partial if some parts cannot be evaluated, blocked if
most cannot), two details of which were added after results were seen;
"partially reproduced" does not separate missing data from disagreement, so the
notes say which applies; some criteria have no grade for a mixed result, such
as matching values with a failed test, and were applied literally; when the
readings of a criterion disagree, the Reader section says any match counts
while the Author section says to adopt one as an assumption, and both were done
for `fig2a-density-by-layer`; `measured` accepts only numbers, so it was left
out where a value cannot be evaluated; a pointwise envelope fails about a third
of random patterns, so "every stack inside" is nearly unreachable, and the
criterion was followed with that reference added; and the severity table does
not cover data the paper used but the dataset never promised, and the missing
light microscopy was rated major.
