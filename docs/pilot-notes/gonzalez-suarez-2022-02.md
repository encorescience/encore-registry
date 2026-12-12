# gonzalez-suarez-2022, Gonzalez-Suarez et al. 2022, second attempt

Two claims reproduced on the dataset, three partially, none not reproduced and
40 blocked, all for missing data. Two outcomes rest on an assumption:
`figs7-bl-inhibitory-rise`, that each passing of the point in the toy model is
a unit impulse in time, as the paper's code computes it (the literal
spatial-delta reading, area 1/|v| per passing, reverses the outcome), and
`fig1d-pure-delay-peak`, whose 75 ms result under A = 6 rests on taking the
centre of a run of tied zeros (60 to 75 deg/s) as the trough. The first
verification round agreed with 44 of the 45 outcomes and gave
`figs1-spatial-and-isolated` as not reproduced where the record had partially
reproduced; the author kept partial, as 4 of its 8 orderings hold, and the
second round agreed with all 45. Nothing was proposed after it, so there was no
third round. The attempt was made blind to the first (gonzalez-suarez-2022-01),
and the reconciliation found it blind. It pins version 0.220805.1724; no later
version exists. The paper, Gonzalez-Suarez, Zavatone-Veth, Chen, Matulis,
Badwan and Clark, "Excitatory and inhibitory neural dynamics jointly tune
motion detection" (Current Biology 32), measures the temporal kernels of the
medulla inputs to Drosophila T4 cells (Mi1, Tm3, Mi4, CT1) by two-photon
imaging under stochastic flicker, speeds or slows them with slo, slo-RNAi,
cac-RNAi and NaChBac, and reports that faster excitatory inputs shift T4
velocity tuning to faster motion and faster inhibitory inputs to slower motion,
as Barlow-Levick (BL) toy models and a circuit model built on the measured
kernels predict. The claims were written from the accepted manuscript in PubMed
Central and the supplement's legends, without the main figures; the paper links
only its modelling code (ClarkLabCode/TimingModels at commit 100bb2f). The
dandiset holds the movies but no stimulus, so none of the 33 claims on
recordings could be tested, nor the seven circuit-model claims, whose main
reading uses kernels from the dataset; only the five toy-model claims, which
need no data, were run. `fig1d-pure-delay-peak` reproduces with troughs at
67.5, 50 and 40 deg/s against 66.7, 50 and 40. `fig1j-excitatory-tau` and
`fig1m-inhibitory-tau` are partial: with the Methods' A = 6 the
center-of-mass orderings hold (117.7 > 81.2 > 68.0 and 95.1 > 81.2 > 72.5
deg/s) but the PD response at 500 deg/s is 0 for every time constant, while
with the code's A = 2 both orderings hold. Figure S1A-B, rendered from the
supplement in the second revision, match the model with A = 6, so the paper's
figures also show a PD response of 0 at 500 deg/s, and a reader is asked
whether the criterion misreads "stronger responses to fast PD motion".
`figs1-spatial-and-isolated` holds 4 of 8 orderings; the isolated point fails
the tau_inh orderings under every reading, as Figure S1D shows. In
`figs7-bl-inhibitory-rise` the PD maximum moves from 60 to 55 and 55 deg/s for
p = 0, 0.1 and 0.2. Run as a variant on the averaged kernels shipped with the
paper's code, the circuit model gives a wild-type center of mass of 28.47
deg/s (expected 32, tolerance 3.2) and the four excitatory shifts in the stated
direction; these decide no outcome. Against the first attempt, five
circuit-model claims moved from reproduced to blocked with the same numbers,
as the first attempt let this variant decide. Round 1 found that A = 6 against
A = 2 decides the partial outcomes, that ND equals PD at 3 points under A = 2,
a unit error in the code's spatial filter, and a wrong reason for leaving out
part (2) of `figs7-model-robustness`; in reply the question went to a reader
in `questions/gonzalez-suarez-2022.yaml`, the code's filter was run as a
variant and recorded as a finding, and part (2) was ported and holds in the
variant. Round 2 found sentences the outputs did not support (where the PD
response reaches 0, an autocorrelation spacing of 260 frames where it is about
130, details of the duplicate pairs and the draft's asset count), which were
corrected, and `fig1d-pure-delay-peak` was marked as assumed. The author's run
took 08:51 to 09:45 UTC, and the notebook ran in about 5 minutes (296 to 301
s), with peak memory about 0.7 GB, and 287 s at the end. Nothing failed; an
early HEAD request on the signed S3 address returned 403, so the helper uses
the address in each asset's metadata. The repository history was squashed into
one commit and the earlier entry was empty, so the reconciliation worked from
the two records.

No file holds the visual stimulus, its timing, an epoch or trial table,
timestamps or ROIs (major): each of the 1278 files holds one two-photon movie
and nothing else, so no kernel or T4 tuning curve can be computed, and the
stimulus code is available upon request only. 18 movies are deposited twice
under the same subject folder and session start time, 17 of the pairs under
two labels, which fits axon and dendrite, or medulla and lobula, ROIs drawn in
one movie, though nothing in the files says so (critical), and one of these
movies, sub-17211098749219193431 at 2021-01-27T11:38:08, is labelled
CT1_GC6f_Lobula (wild type) in one file and CT1_GC6f_cacRNAi in the other
(critical). The subject folders per genotype label differ from the paper's fly
counts for 44 of the 48 labels that can be matched (Mi1_GC6f 109 against 68,
Mi4_GC6f 39 against 15), nothing marks which recordings the paper kept, and
subject ids carry no other metadata (major). The walking behaviour of Figure
S5M and the Mi9 kernels have no files, no label separates the second Tm3
slo-RNAi construct, and the dendritic Tm3 > cac-RNAi kernels have no GCaMP
label (major). Every TwoPhotonSeries gives a rate of 3.0 Hz where its imaging
plane gives 13.0 Hz, the paper's rate, so frame times are 4.3 times too long
for software that reads the series, and the movies' autocorrelation is
consistent with 13 Hz (major). The movies are labelled \DeltaF/F but hold raw
counts (0 to about 13,000 in the movie checked), the 89 ArcLight recordings
give GC6f as their indicator, and the genotype, imaged site and stimulus set
exist only in an inconsistently spelled free-text identifier. Of the paper,
the Methods give A = 6 for the toy models where the code uses A = 2, and the
code does not reproduce the figures; the code's spatial filter is 1000 times
narrower than the Methods' FWHM of 5 degrees, so Figure S1A-B show the nearly
unfiltered model; and the scripts for the Mi4 gain sweep and silencing of
Figure S7 deconvolve an already deconvolved kernel file and do not run as
committed. All eleven findings of the earlier attempt are still present. Three
questions are put to the paper's authors: whether A = 6 or A = 2 drew Figures
1 and S1, whether each passing of the point is a unit impulse in time or of
area 1/|v|, and for the stimulus and analysis code.

The author's points on the protocol: it has no field for a blocked claim's
runnable variant on outside data that the claims file names, so the
circuit-model results went in the notes; rectification makes the criteria tie
at exact zeros, and ties were broken as stated in the deviations; its severity
table makes a recording deposited twice critical where the duplicates may be
legitimate reuse of one movie for two sets of ROIs, and they were rated
critical with the reason given; the check of clocks against trial tables
cannot apply with no trial tables, and the frame rate was checked against the
stimulus repeat period instead; and it is unclear whether code read only for
method details belongs under `inputs`, where it was listed.
