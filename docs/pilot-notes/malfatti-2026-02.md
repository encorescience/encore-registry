# malfatti-2026, Malfatti et al. 2026, second attempt

Three claims reproduced, one partially, four not reproduced and 26 blocked, 21
as too large to run and five for missing data. One outcome,
`fig4fh-gamma-session13`, rests on an assumption: that only the files whose
tracking and LFP are shown to share a clock test the claim. The first
verification round agreed with all 34 outcomes but raised problems that bore on
them; in reply `fig4fh-gamma-session13` moved from partially reproduced to not
reproduced, assumed. The second round agreed with all 34, and nothing was
proposed after it, so there was no third round. The attempt follows
malfatti-2026-01, under protocol pilot-20 where the first followed pilot-18, and
pins the same version, 0.261113.1541, the only published version. A blind
reconciliation found all 34 outcomes the same in the two attempts and every
earlier finding still present, except a passed check recorded as not checked;
two earlier findings that no finding of this attempt reported were checked in a
second notebook, `earlier_findings.ipynb`, and added. The 21 calcium imaging
claims, blocked for missing data in the first attempt, are blocked here as
`too_large`, since the raw video is in the dataset. The paper, Malfatti, Velica
et al., "Increased layer 5 Martinotti cell excitation reduces pyramidal cell
population plasticity and improves learned motor execution" (eLife
14:RP109286), excites Chrna2 Martinotti cells of mouse M1 with hM3Dq and
clozapine (CLZ) and reports, in a pellet prehension task, changed pyramidal
cell activity and more rigid assemblies in Cre+ mice from miniscope imaging,
learning curves unchanged by genotype, a higher success ratio under CLZ in
trained Cre+ mice, higher theta and gamma LFP power in Cre+ mice and on
successful prehensions, and, after caspase ablation, more pasta drops. The two
learning claims reproduce on the behaviour-only group, ten sessions where the
paper has eleven (main reading genotype p = 0.98, 0.86 and 0.46; session F(9,99)
= 9.02, 6.56 and 4.58 against the paper's 9.525, 7.571 and 5.536), with
session 5 split at 300 s as the Methods say; the direction of the session 5
decrease rests on the code's normalisation of the halves.
`fig4b-clz-improves-success` reproduces on sessions 8 to 13 (Cre+ F(1,4) =
51.7, p = 0.002, higher with CLZ in 5 of 5 mice; controls p = 0.59).
`prehension-overlap` is partial: failed prehensions overlap more than
successful ones in every session under every reading, but successful ones
overlap 12% to 27% of the time against the paper's 1.8% to 6.1%, and the
ordering rests largely on sub-67109. A check cell runs the paper's own
ReachClassify beside the port and gives the same classes in 44 of 44
comparisons (2064 prehensions), so the difference does not come from the
classification. The four LFP claims are not reproduced: the theta and low theta
genotype effects are never both significant over 48 normalised readings (main
reading theta F(1,8) = 0.73, p = 0.42), high theta is higher on successful
prehensions in direction only, and the genotype by session interaction outside
prehensions has p < 0.05 in at most 2 of 7 bands where the criterion needs 5.
On the established files of session 13 (5 Cre+, 2 controls) the gamma genotype
part fails (low gamma Cre+ minus control 0.016, ATS p = 0.76), while on the
files', realigned and mouse_lag clocks, or with normalisation over a mouse's
sessions, the claim would be partially reproduced; the accuracy part fails on
every clock. The ANOVA-type statistic of nparLD was implemented in Python and
run beside the ANOVA, with Shapiro's test on the values and on the residuals.
The 21 imaging claims are blocked because the miniscope files hold raw video
only: streaming it would take about 31 minutes, and CNMF-E, motion correction
and matching across sessions would take hours on the runner's four CPUs, with
CaImAn not installable from the locked pip environment. The histology and
caspase ablation claims are blocked because those data are not in the dataset.
One question, on normalising over a mouse's sessions, went to a reader in
`questions/malfatti-2026.yaml`. Round 1 found that the clocks of four controls
confound the LFP genotype contrasts, that the fig4fh accuracy test was not the
paper's, that a rank ANOVA stood in for the ANOVA-type statistic, that
per-recording normalisation removes session differences, and that the tracked
positions suggest a cropped frame; in reply the ATS, an established-clock
reading, the paper's Cre+ before-prehension test, a mouse-level normalisation, a
10-mouse variant and an 800 x 1080 frame variant were added, and fig4fh changed.
Round 2 asked for a realignment keeping all six controls, fig4e on the
established files and a check of the classification port, all added as the
mouse_lag clock, a within-mouse test and the ReachClassify cell, and found
sentences the outputs did not support, among them that the clock offset
produces the gamma difference, which were corrected. The author's session took
about 1.5 hours, and the notebook ran in about 12 minutes at first, 13 after
round 1 and 21.7 at the end. Early runs failed on a genotype mis-assignment
caused by the "unknown" file, a weak clock check and a syntax error in the
notebook generator, and one run after round 1 failed on a storage timeout, so
the download now retries; the reconciliation notebook ran in 383 s.

In all 13 mice of the behaviour-only learning group the Session6 file is an
exact copy of Session5, identical in all 30 tracked series, so one recording is
counted twice in an analysis that takes the files as given and one plate
session is missing or session 5 was filed twice (critical). In the LFP group the
tracking and LFP of four control mice (sub-69107, sub-69109, sub-69110,
sub-69204) are not on a shared clock: the prehension-triggered LFP does not
stand out at the tracking's onsets in any of their 12 CLZ-session files and,
where it stands out more than 1 s from them, peaks 6.75 to 8.75 s before them,
while in 19 of the 21 files of the other mice it peaks within 1 s; the offset is
not the same in every file of a mouse, the dandiset's description says the
modalities are aligned, and on the files' clock these controls have the four
lowest low gamma powers in session 13 (critical). The two session 2 recordings
of miniscope mouse sub-67111 hold the same behaviour video, tracked twice
(pellet x positions r = 0.98, a median 0.97 px apart, against r = -0.035 for
sub-67112), each with its own imaging recording (critical). The miniscope files
hold an empty OnePhotonSeries pointing at 342 external AVI files (89.4 GB), with
no segmentation, traces or matching across sessions (major). The caspase
ablation group, the histology and sessions 1 to 7 of the LFP group are not in
the dataset, whose 31 subjects are the learning (13), LFP (11) and miniscope (7)
groups (major). The time at which session 5 switches from spoon to plate is not
in the files, and the code reads it from a file that is not public. The tracking
of sub-67314 session 1 has 1008 frames (20 s) for a 602 s trial. The LFP is
labelled volts but its values are microvolts; each file holds one channel,
"All accepted MOp5 channels", most likely their mean; and sub-67584 has a
standard deviation of about 4300 against 72 to 1057 in the other files. The
genotype of sub-66415 is "unknown" in its Session6 file, session start times are
placeholders, with one file of sub-66305 at 1970-01-01, every subject is
labelled female where the Methods give male miniscope mice, and the miniscope
group has 7 mice where the paper analysed 3 controls and 3 Cre+ without saying
which control was left out. The frame size of the tracked video is not in the
files, and the tracked positions (x at most 795 px) do not fill the 1920 x 1080
frame of the Methods; an 800 x 1080 frame raises the success rate by 1 to 3
points in each group. The code detects prehensions from the left paw and first
finger where the Methods name the paw and three fingers, which finds 14% to 47%
more prehensions, and its onset threshold finds none in a file where more than
about 14% of frames are within prehension blocks. The paper's code divides the
counts of both halves of session 5 by the whole recording, and per 10 min of its
own half session 5 has more total and successful prehensions than session 2
(80.9 and 19.7 against 52.6 and 14.7 with the Methods' detection). Two
questions are put to the paper's authors: which spectrogram window, overlap and
normalisation were used, and what the per-mouse session 5 split times were.

The author's points on the protocol: it does not say what to do when a clock is
shown to be offset, and the files' clock was tested with a realigned variant and
the finding rated critical; it does not say which data Shapiro's test is applied
to; the ANOVA-type statistics of nparLD are not available in Python, and a
stand-in was used; findings shown by the shared `sanity` cells take that tag as
their `output`; and it has no rule for a Methods detail that differs from the
code's when no claim depends on it, which was recorded as `code_mismatch`.
