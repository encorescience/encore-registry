# wang-2020-ovarian, Wang et al. 2020

Thirteen claims reproduced on the dataset, one partially, ten not reproduced
and one blocked for missing data. Seven outcomes, all on imaging claims, rest on
an assumption, chiefly a cluster-forming threshold of voxel p < 0.001, a
normalisation through the T1 image and the choice of covariates, which the paper
leaves open. The first verification round agreed with 24 of the 25 outcomes and
gave `tab4-e2-rsn-negative` as partially reproduced where the record had not
reproduced; the author took it. The second round agreed with all 25 and nothing
was proposed after it, so there was no third round. It pins version 1.0.1. The
paper, Wang, Zhuang, Fu, Lei, Fan and Zhang, "How ovarian hormones influence the
behavioral activation and inhibition system through the dopamine pathway" (PLoS
ONE 15(8):e0237032), scans 49 women at rest, 25 in the late follicular and 24 in
the mid-luteal phase, and relates salivary estradiol (E2) and progesterone
(PROG), BIS/BAS scores and the connectivity of the VTA and substantia nigra
(SN). The claims were written from the full text and supplementary tables,
without the figure images; the paper links no code. Every claim could be tested
but the one on positive and negative affect, whose PANAS scores are not
deposited, and the imaging claims were tested on 44 or 47 of the 49 women, with
SPM8 and DPABI replaced by code written after SPM's algorithms and by ANTs,
whose equivalence is untested. The eleven claims on age, hormones and scale
scores that could be tested all reproduce. The moderation by PROG of the
relation between E2 and BIS is among them (F = 4.494, p = 0.0396), but leaving
out any one of six women raises p to 0.05 or more, and without sub-223 it is
0.6857. The absence of a group difference in connectivity reproduces, with 56 of
60 readings agreeing. The negative relation of E2 with VTA connectivity to the
right inferior frontal gyrus reproduces (k = 127, peak T = -5.91), but there are
20 significant negative clusters where Table 4 lists one, and with mean grey
matter connectivity as a covariate the one left has p = 0.065 by permutation, so
a local effect is not established. Of the four clusters where E2 goes with
weaker right SN connectivity only the left occipital one is found (k = 36, p =
0.004), with 47 women; it is lost with 44 (p = 0.328) and without any one of
sub-121, sub-238 and sub-224. The parietal cluster for PROG is not found in the
deciding reading, and the PROG correlation with the VTA-OFC pair is absent
(zero-order r = -0.069 against -0.283, with a 95% interval of -0.359 to 0.232
that includes the printed value). None of the 30 readings finds any of the BIS
or BAS clusters of Table 5. The moderation by PROG of the relation between E2
and SN-dlPFC connectivity is not reproduced (F = 0.071, p = 0.791, against
11.129), but 44 women without sub-223 can show little; with all files p = 0.133,
and the interval includes the effect the paper implies. Round 1 found that the
sample decides the right SN outcome, that the E2 effect on the VTA is widespread
and that two of the three normalisations are poorly aligned, by 6 mm or more in
11 and 13 of 48 recordings; in reply the three runs with part of the brain cut
away were kept where they have signal at every printed place, a rule adopted
after the results were known, and tests of specificity, permutation tests and
27-voxel seeds were added. Round 2 found that the wording of a partly local
effect was not supported and that the EPI normalisation looked invalid for the
cut runs; a permutation test and an overlay confirmed both. One question went to
a reader in `questions/wang-2020-ovarian.yaml`, on a p-value noted in the claims
file, and no outcome depends on it. The first clean run showed that antspyx
ignores its seed argument, which was fixed. The notebook took 50 minutes at
first. In the second revision one full run was lost to a one-hour command limit,
and the last ran without an error in 64 minutes, over the 60 that
`tools/entry.py` allows, so the command reported a failure for time alone; some
readings with the EPI normalisation came out slightly different from the run
before, for a reason not found, and no deciding value moved.

Participants sub-223 and sub-232 hold the same recording (critical): their BOLD
runs are identical byte for byte once uncompressed, and so are their T1 images,
though `participants.tsv` lists two women of different age, hormone levels (PROG
452.56 and 20.05 pg/ml) and scores. At least one woman's images are missing, and
as the sidecars are identical in all 60 fields, nothing in the files says whose
the recording is; both women were left out of the deciding imaging analyses. In
the functional images of sub-117, sub-121 and sub-238 a block of the front of
the brain is set to zero, most likely by the defacing, so that 48 to 56% of
their voxels are zero, against 27% at most in the other runs, and prefrontal
regions the paper analyses are affected (major). The PANAS scores are not in the
dataset (major). The other findings on the data are minor. 26 of the 49
functional runs started outside 12:00 to 19:00, where the paper says all
sessions were held between those hours to control for the time of day in the
hormone levels. The functional voxels are 3.44 x 3.44 x 4.2 mm with a 220 mm
field of view, where the paper states 3 x 3 x 3.5 mm and 384 mm.
`participants.json` describes five columns that `participants.tsv` does not have
under those names, and the sidecars of the task-rest runs give the task name as
BAS/BIS. In the paper, Table 3 pairs the partial r of PROG with BAS drive
(-0.267) with the p of the zero-order correlation (0.061), and S2 Table gives
the effect of E2 at PROG 339.244 as 0.365, where the data give 0.348. Four
questions are put to the paper's authors: which cluster-forming threshold was
used; which method, template and voxel size brought the images to MNI space, and
at what point; which covariates the voxelwise hormone regressions, the VTA-OFC
correlation and the group comparison had; and whether the strength of a region
pair was taken from the seed's map or from the correlation of the two regions'
signals.

The author's points on the protocol: it does not say what to do when the owner
of a duplicated recording is unknown, and both women were left out with the
alternatives shown; it has no guidance on images damaged by defacing, and those
runs were excluded with the results including them shown; five seeds are not
feasible for a 50-minute pipeline, and one was run in full; it has no seed rule
for steps shared by several claims, and the paper key plus "registration" was
used; the claims file fixes the threshold though the printed tables do not
settle it, and the affected outcomes were marked as assumed; it does not cover a
claim whose parent claims fail, which was marked not reproduced and not blocked;
the choice of participants is a reading the claims file does not foresee, and it
was reported alongside the others; any change of wording forces a full rerun,
which is hard to fit with checking conclusions against a long run; and the
one-hour limit is tight for 49 participants under three normalisations, so
registrations were run at 2 mm.
