# brennan-2016, Brennan et al. 2016

Seven claims reproduced on the dataset, eight partially and ten not reproduced;
none is blocked. Eighteen outcomes rest on an assumption, for most of them that
word frequency and prosodic breaks were made orthogonal to the Word Rate
predictor (reading b), which the paper does not say. The first verification
round agreed with all 25 outcomes of the first version, which left the two as
they were (reading a), but argued that (b) is better supported, as it gives a
correlation of -0.52 between CFG surprisal and word frequency where the paper
has -0.54 and (a) gives -0.08. The author adopted (b) knowing the outcomes
under both, and seven outcomes changed. The second round agreed with all 25,
conditionally for `fig5-word-rate-localizer`, and nothing was proposed after
it, so there was no third round. It pins version 1.0.4. The paper, Brennan,
Stabler, Van Wagenen, Luh and Hale, "Abstract linguistic structure correlates
with temporal activity during naturalistic comprehension" (Brain and Language,
doi:10.1016/j.bandl.2016.04.008), records fMRI from 26 analysed participants
listening to a chapter of Alice in Wonderland, and reports that syntactic
predictors from n-gram models, a context-free grammar (CFG) and a Minimalist
Grammar (MG) each improve the fit to activity in the left anterior (LATL) and
posterior (LPTL) temporal lobe. The claims were written from the accepted
manuscript in PubMed Central, without the figures or the supplement; the paper
links no code. Every claim could be tested, with images of 23 participants and
quiz scores of 24. The whole brain effects of part-of-speech bigram surprisal
reproduce in the posterior temporal lobe (747 voxels on the left, 232 and 81 on
the right) under every reading and in the fusiform gyrus, and the Word Rate map
has five positive clusters, all on the left. In LATL word trigrams and
part-of-speech bigrams improve the fit (p = 0.0029 and 0.0006). Top-down MG
node counts, the region result that bears most on the paper's main conclusion,
do not in LATL (p = 0.073, against 0.0057 under (a)), and in LPTL MG node
counts do in no reading and no variant. Taken alone, at least one MG node count
is significant in each of LATL, LPTL, the right anterior temporal lobe and the
left inferior frontal gyrus (LIFG), which is fragile. The CFG claims in LATL
and LPTL are partial, with one of two predictors passing in each. Four claims
of absence fail: top-down CFG node counts improve the fit in LIFG (p = 0.0003),
bottom-up MG node counts do in the left premotor region (p = 0.0002), CFG
surprisal and top-down MG node counts have significant whole brain clusters at
2 mm, though none at 3 mm, and at the liberal threshold the latter have 18
clusters of 50 voxels or more. The region counts are 21, 17, 12, 19, 19 and 20
against 23, 22, 21, 24, 24 and 24, and no set of rules puts more than two of
six in tolerance. With serial correlation modelled eight region outcomes would
change, so they are not firm. Before the first round a reader answered a
question filed on three claims, whether only the syntactic predictors were made
orthogonal, and amended the criteria to list both readings. Round 1 also asked
for sub-38, which had been left out, and for the variants with clitics and
serial correlation under (b); in reply sub-38 was preprocessed here and added
as a variant, which changes only `table1-lifg-markov`, and its reversed image
became a finding. Round 2 found that the match to -0.54 also needs the 31
clitics without a time left out (-0.03 with them added), that the region
outcomes differ between (a) and (b) only because the localizer puts the regions
elsewhere, and that a sentence of Results 3.3 may say Word Rate itself was
residualised, which would amount to (a); these are now stated, and the last
went to a reader in `questions/brennan-2016.yaml`. The notebook ran in 367 s at
first, and the full run took 807 s after round 1 and 675 s at the end. One
early full run failed on a syntax error in a figure cell, which was fixed.

The preprocessed image of sub-53 is damaged in all five versions (critical): it
matches its registered MD5 but fails its own gzip check and decompresses to 600
bytes too many, and nibabel opens it without an error and returns volumes 11 to
14 scrambled and volumes 15 to 371 displaced. Counted from the end of the file,
volumes 15 to 371 are intact and were used; without sub-53 the fusiform claim
would be partial and `whole-brain-frequency-lifg` not reproduced. The raw
functional image of sub-38 is stored with front and back reversed against its
header, also in all five versions (critical): its mutual information with the
participant's T1 is 0.03 as deposited and 0.22 with that axis turned round, and
alignment that trusts the header goes wrong. The README says the preprocessed
images are high-pass filtered and lack the first 10 volumes, but they have all
372 volumes and keep slow drift, so taking it at its word places every event 20
s too early (major). Three of 26 participants, sub-38, sub-46 and sub-52, have
no preprocessed image, and the batch file of sub-38 smooths by 6 mm, not 3 mm
(major). The 26 participants are not the 26 of the paper, though the README
says the exclusions were applied: sub-46 and sub-52 scored 6 and 5 of 12, below
the cut of 7, and two women the paper analysed are missing (major). The six
movement parameters, the sound power predictor and the region centres are not
deposited (minor), and `code/annotations.tsv` has no data dictionary and some
irregular rows, among them 31 clitics with no time, three cells of each n-gram
column with two values and 15 words with a surprisal of exactly 0 (minor). Four
questions are put to the paper's authors: whether word frequency and breaks
were made orthogonal to Word Rate and whether Word Rate was itself
residualised, where in each volume the predictors were sampled, how the regions
were chosen and the regression models set up, and how head movement was
measured for the 1 mm limit, which 14 of the 23 participants exceed by the
estimate here.

The author's points on the protocol: it does not say how to combine many open
details, and each setting was applied to all regions at once with the share of
readings per outcome reported; an open detail that the criterion does not list,
the sampling phase, was treated as an assumption with the alternative as a
variant; the dataset can settle a reading, as the deposited SPM files show 2 mm
voxels, and those outcomes were not marked as assumed; a criterion's wording
conflicted with the paper's own number, and it was tested as written, with the
variant shown and a reader asked; damaged files that can be partly recovered
are not covered, and the intact part was used with results also given without
that participant; the atlas and brain mask are outside inputs while the claims
are marked `data: dataset`, which was kept with both listed under `inputs`; and
the severity of a file that fails its checksum but opens silently is unclear,
and it was rated critical for the verifier to review.
