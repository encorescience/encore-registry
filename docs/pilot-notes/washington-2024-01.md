# washington-2024, Washington et al. 2024

One claim reproduced on the dataset, eleven partially, six not reproduced and 22
blocked, 18 for missing data and four (`other`) because a network the claim
needs does not emerge reliably in this attempt's ICA. 17 of the 18 outcomes that
are not blocked rest on an assumption, all but `tables1-tsnr`, and 13 outcomes
are marked seed-sensitive. The first verification round agreed with 35 of the 40
outcomes; in reply six outcomes changed, four of them from blocked to the
outcomes the verifier proposed, and `fig3-acc-pcc-rsc-connectivity` was kept as
reproduced where the verifier had partially reproduced. The second round, which
accepted that outcome, also agreed with 35, and the author kept three of the
five disputed outcomes (`fig3-correlation-counts`, `fig3-dmln-auditory-networks`
and `fig3-left-networks-not-interconnected`) with the disagreement recorded. The
author then proposed four changes, and a third round reviewed those claims and
agreed with three: `fig2a-fifteen-networks` became not reproduced, and
`fig3-pcc-rsc-lapc` and `fig3-cgcn-mgb-negative` became blocked.
`fig3-acc-lapc-connectivity` stays partially reproduced, as the verifier held,
with the proposal to block it on record. It pins version 1.0.2. The paper,
Washington and colleagues, "Auditory cortical regions show resting-state
functional connectivity with the default mode-like network in echolocating bats"
(PNAS, doi:10.1073/pnas.2306029121), scans nine pale spear-nosed bats under
medetomidine at 7 T, finds 15 resting-state networks by group ICA, and reports
that two midline networks, ACC and PCC-RSC-IC-Hpc, form a default mode-like
network whose anterior node correlates with the left auditory and parietal
network LAPC and not with its right counterpart RAPC, and that ultrasonic noise
activates the auditory brainstem and deactivates cortex. The claims were written
from the version of record and its supplement, with main Figures 1 to 4 read
from their legends only; the paper links no code. The correlations between
networks, the seed analysis, the tSNR and the noise contrasts could be tested,
on eight bats at rest and six with noise. The nine claims on overlap with named
regions, the two on RAPC, the five on the jack-knife runs and the two on
echolocation and on scanner sound could not, nor could four that need networks
the runs do not find reliably. ACC with PCC-RSC-IC-Hpc reproduces at mean Fisher
Z 0.350, P = 0.030, against 0.3029 and 0.01, and ACC with LAPC is partial at Z
0.248, P = 0.0042, against 0.2803 and 0.0008, as it does not survive FDR. 26
pairs are positive and 4 negative, and 1 and 0 after FDR, against 24, 13, 10 and
6 in the paper. ACC with PCC-PPC-RAC has Z 0.171 against 0.4086, and the
whole-brain tSNR is 46.20 against 139.74, a gap that is not explained. Four of
the five seed claims are partial and one is blocked, and the noise claims are
partial too: noise raises the signal in two midbrain clusters (peak T 8.2 and
7.1) and lowers it in lateral cortex on both sides (6.9 and 6.5), but the
regions cannot be named, and the direction rests on the assumption that the
first block starts after 16 s of silence, which was tried after the two
placements the claims file names had been seen to reverse the paper's contrasts.
Round 1 found that the main analysis placed the runs by their headers alone,
without the paper's nonlinear normalization, and had been chosen after both
versions were seen, that four claims were wrongly blocked, and that cluster
P-values at T = 1 are not valid; in reply the main analysis became the paper's
route, on a template rebuilt from the T2 scans of 13 bats, and the outcomes no
longer use those P-values. Round 2 found that the text described another
execution than the one printed: rounding differed between two processors by
about 1e-7 mm, the registration enlarged it, and the ICA settled on different
networks. The arithmetic was then pinned and the route run seven times, the main
run and six repeats; the runs find 7 to 10 of the 15 labels, and only ACC, BG
and L-Hpc-MGB in all. The one reproduced claim holds in 4 of the 7 runs, not all
on the same component. The `fig2a-fifteen-networks` outcome is a close call: the
two highest peaks lie on the midline in every run, but the label rule, the
attempt's own, gives PCC-RSC-IC-Hpc to a weaker component in five, two of them
by 0.11 mm of total distance. The author asked a reader no questions. The
notebook ran in 1,093 s at first, and the final full run took 37 minutes, after
one run in the last revision failed when a worker process was killed, most
likely for lack of memory in the noise fit.

The resting-state run of Bat 4 (sub-10) and the noise runs of Bats 3, 7 and 9
(sub-9, sub-13 and sub-1) are not in the dataset, which the README does not say,
and the echolocation runs are absent too, so the group ICA cannot be made on the
paper's sample and eight of its nine jack-knife runs cannot be formed (major).
The study template and the authors' delineations of cortical regions,
subcortical structures and auditory subfields are not deposited, which blocks
nine claims, and the paper does not say where they are (major). The noise runs
have no events files or onsets and last 32 s longer than the 100 blocks of 16 s,
and where that time falls reverses the sign of every contrast; the data fit a
first noise block after 16 s of silence best, by log likelihood gains of 9.9 and
17.1 over the other two placements (major). The noise runs are not raw, though
the dataset is labelled raw: they are realigned, resampled to an 81 x 101 x 71
grid from an acquisition of 64 x 64 x 10 and masked, with no file saying which
steps were applied (major). The axial and coronal labels of the T2 scans of
sub-2 are swapped, and the axial and coronal T2 files of sub-6 are the same
image, so its axial scan is missing (both major). Voxel sizes in the headers are
ten times too large (minor). In the paper, the data statement names OpenNeuro
ds005229, which refused anonymous access on 2026-12-26, and the preprocessing
section counts eight bats where the rest of the paper counts nine. Eight
questions are put to the paper's authors: when the first noise block started and
what filled the extra 32 s, where the template and delineations can be had, the
GIFT version and settings with the rule for labels, the map thresholds behind
the overlap percentages and penetrance maps, the seed ROI size, Z method and ROI
positions, the group model, cluster threshold and haemodynamic model of Figure
4, how tSNR was computed, and at what stage the noise runs were normalized and
smoothed.

The author's points on the protocol: no blocking reason covers a network that
fails to emerge, and `other` was used, or `data_missing` where the paper says
the network needs Bat 4; a claim that depends on a blocked one is blocked by
rule even when its own criterion could still give partial; it does not say how
to judge a criterion that is only half testable, and partial was used for the
midline claim; it does not cover data that favour a reading the claims file does
not list, as with the noise timing, which was adopted as an assumption with the
file's two readings shown; `measured` cannot be given when one expected value
cannot be obtained, and it was left out; the severity examples suggest critical
for the T2 label problems where the definition does not, as the headers and
checksums show them, and major was used; it does not say how to handle a choice
between variants made after seeing both, which was disclosed; and it does not
cover seeds inside third-party tools, where the registration seed was fixed.
