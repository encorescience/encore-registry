# yang-2026-electrophysiological, Yang et al. 2026, second attempt

Fourteen claims reproduced, five partially, two not reproduced and none
blocked. Seven outcomes rest on an assumption, most on taking all long square
current-step families as the long-pulse sweeps, which the paper does not name,
and `fig1d-driver-line-coverage` on keeping a line that holds about 3.4% or
more of a protocol's cells. The first verification round agreed with 18 of the
21 outcomes as they stood and gave `fig2e-longpulse-pc2-pvalb-high-vip-low` as
reproduced, `fig3a-ramp-variance` as not reproduced and
`fig5d-f-true-above-shuffle-null` as not reproduced where the record had
partially reproduced for all three. In reply the author adopted one long-pulse
sweep set for every long-pulse claim (the verifier had found that the
suprathreshold family alone contradicts the paper's own line list), which moved
`fig2a-longpulse-low-dimensional` to not reproduced and `fig5d` to reproduced,
and kept `fig2e` and `fig3a`. The second round agreed with all 21, and nothing
was proposed after it, so there was no third round. It pins version
0.210913.1639, the version the paper cites and the only published one. The
paper, Yang and Xiao, "Electrophysiological response geometries reveal shared
and protocol-specific cell-type organization" (bioRxiv preprint, version 2),
builds PCA response geometries from long-pulse, ramp and brief-pulse
current-clamp responses of Cre-line labelled neurons in the Allen Patch-seq
resource, and reports continuous geometries in which driver lines occupy
biased regions, Pvalb cells at the high end of long-pulse PC2 and of ramp
recruitment current, Vip and Cck cells at the high end of brief-pulse gain,
and driver-line structure aligned across protocols above a label-shuffle null.
The claims were written from the preprint and its supplement, a single
feature table; the text reports no number, so every value was read off the
figures, and no code is public, so quality control, spike detection, the
long-pulse and ramp sweep sets, the feature sets, the line inclusion rule and
the balanced resampling are all left open. The continuity and bias claims, the
ramp recruitment order, every brief-pulse claim and the cross-protocol
alignments reproduce (long-pulse PC2 against ramp PC1, Spearman r 0.950
against 0.883). Under the adopted sweep set the long-pulse variance (22.4,
20.1 and 70.1% against 39, 15 and 76%) and loadings fail, and on PC2 Sncg, not
Vip, is lowest; X4PS_SupraThresh alone matches the variance and is shown as a
variant. The long-pulse cell count is about 2270 under no reading, the ramp
variance misses PC2 (18.0% against 21), and the balanced correlations are all
positive but 7 of 36 within tolerance. Round 1 also found that QC had no bound
on voltage, that the fast-response window was not varied and that the
permutation p-values printed 0; in reply a voltage bound was added, the window
was run at three values with no change in outcome, the duplicated recording was
left out and p now reads 1/1001. Round 2 asked for a suprathreshold reading
with C1LSFINEST and a PCA per protocol version, which were added and changed no
outcome, and found sentences the outputs did not support, among them the
streaming time and finding 4's file counts, which were corrected. A blind
reconciliation with the first attempt (yang-2026-electrophysiological-01,
under pilot-18) found that all four outcomes that differ, `fig2d`, `fig2e`,
`fig3a` and `fig3d`, trace to errors in this attempt's code: long-pulse
features took in hyperpolarizing steps and steps that end in zeros, and ramp
features read the zero-filled ends of truncated sweeps as spikes. With the ramp
traces cut where the recording ends, its own code gives 36.0, 20.5 and 84.7% for
`fig3a`, within tolerance. The notebook ran in about 14 minutes at first (844 s
and 853 s in two clean runs), 12 of them streaming all 4435 files with 32
processes, and the entry's full check took about 18 minutes after the second
revision. Nothing failed.

One recording is deposited twice, as two cells (critical): the files
sub-673135516_ses-680897463 and sub-673135474_ses-680563483 share the session
start time 2018-03-28T17:17:30.137Z and identical sweeps (C1LSFINEST sweep 13
the same in all 1,204,000 samples), under different subjects and genotypes,
Ndnf-IRES2-dgCre with Slc32a1-IRES2-FlpO in one and Vip-IRES-Cre in the other,
so an analysis by driver line counts the cell twice, once in a wrong line. 8983
of 71466 long square-step sweeps (12.6%) and 5139 of 14602 ramp sweeps
(35.2%), in 3823 files, stop recording before their stimulus ends and are
filled with exact zeros, not NaN, which a threshold spike detector reads as a
spike; this finding, from the first attempt, was added on prompt. The dandiset
holds two versions of the stimulus protocol in different files (1837 files with
C1-named stimuli, 2597 with X1PS_SubThresh to X7Ramp) with different ramps,
C1RP25PR1S to 800 pA over 32 s and X7Ramp to a median of 228 pA over 9 s; a PCA
that pools them separates them on long-pulse PC2 (median 0.49 against -1.11),
the brief-pulse X5SP_Search_DA_0 exists only in the newer files, and the
description mentions none of this. The files have no driver-line field, so the
driver is parsed from the genotype: 289 files have no Cre transgene (213 are
Sncg-IRES2-FlpO) and 994 are intersectional. 129 current-clamp sweeps in 114
files hold a voltage trace that is zero at every sample while their command is
not, and 23 sweeps in 16 files leave -150 to +100 mV, down to -7713.7 mV, with
nothing in the files marking either. In the paper, Figure 1D gives 7 driver
lines shared by all three geometries where the lines named in Figures 2 to 4,
and the data, give 8. Five questions are put to the paper's authors: which
stimulus sets and cells enter each geometry and whether the protocol versions
were pooled, how spikes were detected and recruitment current and latency
defined, what rule kept a driver line, the definitions of the undefined
features and the QC thresholds, and the balanced resampling settings, the gain
feature set and the number of PCs in the centroid space.

The author's points on the protocol: it does not say whether a dependent claim
is tested under every reading of its parent or only those where the parent
matched, and all were shown and judged on the matching ones; criteria that pass
or fail on a few values give no rule for partial when some match, and partial
was used with the counts; step 1.6 does not say what to do when one open
detail decides several claims, and one choice was adopted for all; and readings
added beyond the claims file sit uneasily with "under a reading", and were
recorded as deviations.
