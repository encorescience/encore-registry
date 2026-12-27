# uhlmann-2020, Uhlmann et al. 2020

23 claims reproduced on the dataset, none partially, none not reproduced and
two blocked for missing data. No outcome rests on an assumption. Both
verification rounds agreed with all 25 outcomes, and nothing was proposed after
the second, so there was no third round. It pins Zenodo record 2621302. The
paper, Uhlmann et al., "Seeing your own or someone else's hand moving in
accordance with your action: The neural interaction of agency and hand
identity" (Human Brain Mapping, doi:10.1002/hbm.24958), has 23 participants
judge whether the video of a moving hand, their own or someone else's, lags
behind an active or a passive hand movement during fMRI, and reports that
delays are harder to detect in active movements, that active movements give
less BOLD activation than passive ones, and that this suppression is stronger
for the own hand in parietal, frontal and temporal areas. The claims were
written from the open access full text and the supplement, without the plots of
the figures; the paper links no analysis code. The behavioural claims could be
tested on the authors' deposited fits, with refits from the raw answers as a
check, and on the deposited durations and ratings. The fMRI claims could be
tested only against the authors' own thresholded group maps and eigenvariates,
so their outcomes show that the deposit matches the paper's tables and not that
the group analysis repeats. Thresholds are 228.8 ms for active and 183.1 ms for
passive movements (F = 20.762, p = .0002), the effect holds for each hand, and
neither hand identity (p = .671) nor the interaction (p = .332) is significant.
Both refit readings, asymptotes free or fixed at 0, give the same conclusions
on thresholds, though with fixed asymptotes F for agency (24.06) is outside
tolerance. `slope-no-effects` reproduces on the deposited slopes (p = .398,
.125 and .320), but on the standard deviations of the refits, the paper's own
definition of the slope, hand identity gives p = .086 with free and p = .048
with fixed asymptotes, so the absence of that effect is not stable to the fit.
Every peak, T and cluster size of the passive over active, other over self and
interaction maps is as printed, and the interaction map holds the eight
clusters of Table 2 and no other. `passive-over-active-visual-areas` rests on
one voxel in the left cuneus, and with a minimum of 5 or 10 voxels per region
it would be partially reproduced. In `fig5b-interaction-pattern` passive minus
active is positive for the own hand in all eight clusters and negative for the
other hand in five. The blocked claims are the two reverse contrasts of Table
1, `table1-active-over-passive-none` and `table1-self-over-other`. Round 1
found that the notebook had not tried the two baseline maps on the first of
these, that the conclusions had to state the p = .048 and the mismatch in the
definition of the slope, and that the single cuneus voxel had to be given with
its outcome; in reply a partial test was added, in which no voxel of the 26,595
with both baseline values passes the threshold of 3.185 (largest T 2.805), which
does not contradict the claim but cannot confirm it, as the contrast is unknown
in the rest of the brain. Round 2 found seven sentences the outputs did not
support, none affecting an outcome, which were corrected. The author asked a
reader no questions. The notebook ran in 250 s at first, about 225 s of it for
the 188 refits, and in 242 s and 260 s in the last two runs. During development
one test script and one patch script failed and were fixed; in the second
revision two full runs failed because GitHub refused the download of the AAL
atlas with 503 errors, and the loader now tries up to five times. Two of the
repository's own test files could not be run, as `pytest` is not installed.

The dataset holds five group T maps, thresholded at T = 3.185 and 83 voxels with
every other value blank, and no image of any participant, neither the contrast
images that enter the group model nor the functional data, and the maps of
active over passive and self over other are not deposited (major). The group
analysis cannot be repeated, the self over other finding cannot be tested, and
the absence of clusters for active over passive can be tested only in part of
the brain. The other findings on the data are minor. The eigenvariate file
`MedFG_left.txt` is named for the left hemisphere, but the one medial frontal
cluster of the interaction map peaks on the right (4, 54, -14), with 82 voxels
right of the midline, 3 left and 13 on it, and Table 2 lists it as right. The
deposited preparatory fit of participant 4, passive other, counts a trial that
the raw file marks as excluded; the deposited threshold is 255.2 ms, and a refit
gives 255.1 with the trial and 246.5 without it. In the paper, the treatment of
the asymptotes in Psignifit4, its options and its version are not stated: 87 of
the 92 thresholds of the fMRI session are within 2 ms of the deposited ones with
both asymptotes free and 86 with both fixed at 0, and neither reading gives them
all. The Methods call the slopes standard deviations, while the deposited
slopes, whose ANOVAs give the printed F values, are derivatives at the
threshold. The supplement prints a partial omega squared of 0.089 for hand
identity on the preparatory slopes, which is the partial eta squared, where its
F gives 0.045. Supplementary Table 2 gives the coordinate (48, -22, 20) for both
the right Rolandic operculum (T = 6.36) and the right postcentral gyrus (T =
6.28), and in the deposited map the maximum with T = 6.28 is at (54, -22, 48).
One question is put to the paper's authors: how the asymptotes were treated in
Psignifit4, with which options, and whether these differed between fits.

The author's points on the protocol: it does not say whether a deposited group
map can test a claim whose criterion describes the full pipeline, and the maps
were used with the limit recorded as a deviation; the `with_labels` rules do not
fit a standard atlas that the criteria need while the claims are marked `data:
dataset`, and the AAL atlas was listed under `inputs`, pinned to a commit and
checked against every printed peak; the claims file lets the deposited fits
decide where the protocol asks for the outcome all readings give, and the claims
file was followed with the disagreement reported; the slope criterion asks for
standard deviations where the deposited slopes are derivatives, and both were
tested; the fig5b criterion states two assumptions that the deposited
eigenvariates made unnecessary, so `assumed` was not set; and no finding kind
fits a fit that includes an excluded trial, so `other` was used.
