I wrote the notes and the summary and committed nothing. The `catalystneuro` field for 000302 is empty, so the notes don't open with the CatalystNeuro sentence. The summary is 118 words.

`docs/pilot-notes/sylwestrak-2022-02.md`:

# sylwestrak-2022, Sylwestrak et al. 2022, second attempt

Seven claims reproduced on the dataset, two not reproduced and thirteen
blocked, all thirteen for missing data; the twelve photometry claims, whose
processed data are in the paper's photometry repository (`data: elsewhere`),
are counted apart, with eight reproduced, three partially and one not
reproduced, `fig1-starmap-clusters`, whose data are cited at NeMO, is blocked
as `other`, and the link claim `ccf-region-link` is reproduced (10548 of 10548
units). Four outcomes rest on an assumption: `figs2gh-tac1-head-entry-kinetics`
and `figs4-tac1-trial-history` on methods the paper does not give,
`fig3c-th-cue-not-reward` on Prism's two-stage FDR method and
`fig3d-tac1-withheld` on the Greenhouse-Geisser correction. The first
verification round agreed with 34 of the 36 outcomes, gave `fig3c` as
reproduced where the record had partially reproduced and `fig4bc` as not
reproduced where it had partially reproduced; the author took `fig3c`, moved
`fig3d` to reproduced on the round's sphericity point, and kept `fig4bc`. The
second round agreed with all 36, accepting `fig4bc` as partial, and nothing was
proposed after it, so there was no third round. It pins version
0.260825.0031, the only published version; the paper cites the dandiset
without a version. The attempt was run blind to `sylwestrak-2022-01`, which a
reconciliation found had never been verified (its only commit is "author
(failure)"); every one of its nine findings is still present, and three
outcomes differ with the same numbers, `fig3c` and `fig3d` on the reading and
`fig4bc` on the label. The paper, Sylwestrak, Jo, Vesuna et al.,
"Cell-type-specific population dynamics of diverse reward computations" (Cell
185, 3568-3587), defines habenula cell types by Th, Tac1, Chat and Calb1,
records them with fiber photometry in a three-choice task and a withheld reward
task, and reports from Neuropixels recordings, two-photon imaging and trLFADS
models that Tac1 MHb neurons ramp their baseline across a session, that a line
attractor integrates rewarded trials, and that this integration survives
transient optogenetic perturbation. The claims were written from the author
manuscript and its supplement, with the electrophysiology and photometry code
read; the dandiset holds only the Neuropixels sessions. Every design and unit
count matches the paper exactly (6099 MHb-targeted units, 29 tagged MH and 25
tagged LH, 2181 septal units), and re-computed SALT tags the same units. The
Tac1 MHb ramp gives p = 4.5e-16 against the paper's 4.6e-16, though in spikes/s
over all rewarded trials it is flat (p = 0.80); the LHb non-ramp, the mixture
of ramp directions, the perturbation recovery and the baseline ramp under
perturbation reproduce. Rewarded trials do not integrate in the 4 perturbation
sessions (1078 units, the paper's count; mean change -0.0030 z, 0.57 of
resampled means at or below zero against 0.05), nor do the 25 tagged MH units
(0.82), while the 18 MHb-targeted sessions show a positive change;
MHb_analysis.m loads both cohorts for its plots, which the data cannot settle.
Unrewarded trials do integrate (0.03 at or below zero), so that claim fails
too. In the photometry, ChAT pre-cue activity predicts outcome at p = 0.059
uncorrected against Table S1's 0.01, the Tac1 session ramp is significant only
before FDR (0.026, then 0.078), no Figure S2 time constant is within tolerance,
and `fig3d` holds only in %dF/F, as in the z scores the script sends to Prism
ChAT has a type effect under either correction. The imaging, trLFADS, in situ,
histology, inhibition behaviour and remaining photometry claims are blocked.
Round 1 found the missing sphericity correction, the unnamed FDR method, the
untested omitted trials at the poke, degenerate exponential fits and the code's
recovery convention; in reply both corrections were added, the omitted trials
were shown to have no poke trace, and the 0.45 start-of-window figure became
the lead. Round 2 found stale fit values, two numbers in reverse order and a
README that left out four blocked photometry claims, which were corrected. The
author's session took about 41 minutes (19:39 to 20:20 UTC), and the notebooks
ran in 117 s and 14 s with under 1 GB peak memory. The DANDI REST API returned
server errors all session, so assets were listed from the version's manifest
on S3, and one syntax error in an untested cell was fixed before the final run.

All five findings about the files are minor. The units tables hold every
sorted unit above 0.2 Hz, 10548 in all, including 1190 with isi_violation 0.5
or more that the paper does not count, and nothing in the dandiset gives the
selection, with which the counts match exactly. In the 4 perturbation sessions
the perturbation pulses (15 per trial at 30 Hz) are stored with power, width
and frequency 0 and zero duration, and the stimblock tables hold 5 rows of -1
values with no description. sub-ANM-0174_ses-20210910 is named "+ogen" but has
no pulse tables, and its 281 units have NaN optotagging metrics. The trials
tables hold only non-premature trials with start equal to stop at the cue onset,
without the premature trials, cue offset or trial ends. The region ids need
structure_tree_safe_2017.csv, which the dandiset neither holds nor links, and
the electrodes table's coordinates and location are described as "my
description", with no units. Events, pulses and spikes share the trials' clock.
In the paper, the STARmap data are cited as NeMO:9ACQ8G1, which does not exist,
and the linked collection lists no files; Table S1 compares correct against
omitted trials at the nose poke, but none of the 3941 omitted trials in the
photometry repository has a poke trace; the Figure 3 legend gives %dF/F and 4
LHb animals where Fig3_FPplots.m exports z scores and loads 7; Figure S4's 2860
trials do not match the 3796 trials (1780 correct) from stages 0 and 4 in the
repository's file; Fig4_FPplots.m takes the TH window from the 1 s before port
entry against the legend's 4 s after; and the ChAT and LHb standard task files
hold stage 5 sessions loaded as stage 6, and Int-LHb26.mat has rewLat NaN for
all 2524 trials. Questions are put to the paper's authors on how the Figure S2
time constants and the Figure S4 window were computed, which sphericity
correction and FDR method were used, and which multiple comparison test and FDR
family lie behind Table S1 and Figure 4C. No question went to a reader.

The author's points on the protocol: the DANDI REST API failed all session and
the assets were read from the S3 manifest; a `data: elsewhere` claim whose cited
archive record is empty fits no block reason, and `other` was used; several
criteria have no partial rule, and `partially_reproduced` was used when only
some parts held; it is not clear whether code read only for method details is
an input, and it was listed under `inputs`; and the variants' second generator
seed (seed + 1) is easy to confuse with the five-seed rule.

`summaries/sylwestrak-2022-02.md`:

Of the findings this dataset and the authors' photometry files can test, most hold up, but the integration of rewarded trials under perturbation does not. Unit counts match exactly, and the baseline ramp of tagged Tac1 medial habenula neurons reproduces, as does recovery after optogenetic perturbation. In the four perturbation sessions rewarded trials did not raise firing by the end of the trial while unrewarded trials did; the paper's code may pool more sessions for that figure. The two-photon imaging and line attractor models could not be tested, as those data are not public. Most cell-type photometry responses held, two only under statistical corrections the paper does not name, and ChAT pre-cue activity did not predict trial outcome.
