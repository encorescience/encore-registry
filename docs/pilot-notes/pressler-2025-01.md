# pressler-2025, Pressler et al. 2025

Twenty-three claims reproduced on the dataset, six partially, one not
reproduced and 32 blocked, all 32 for missing data. Fifteen outcomes rest on an
assumption, among them the event threshold of Figure 4, the sweeps averaged for
Figures 1 and 9, and the time at which the potential is read in Figure 7C. The
first verification round agreed with all 62 outcomes, but noted that the event
threshold had been set without measuring granule cell noise; in reply the
author measured it, which moved the threshold from 0.25 to 0.30 mV and
`fig4f-ccpa-prefers-landd` from reproduced to partially reproduced. The second
round agreed with all 62, with a reservation on that claim, and nothing was
proposed after it, so there was no third round. It pins version
0.260423.1609, the only published version. The paper, Pressler and Strowbridge,
"Early and Late Phases of Sensory-Evoked Olfactory Bulb Inhibition Are Mediated
by Parallel Local Circuits: Attenuation of Fast Tufted Cell Axo-dendritic Inputs
to Granule Cells by Adenosine A1 Receptors" (J Neurosci,
doi:10.1523/jneurosci.1198-25.2025), records from granule, mitral and tufted
cells in rat olfactory bulb slices and reports that adenosine A1 receptors
weaken the early phase of granule cell excitation, that they act on fast,
large, nondendrodendritic (LANDD) EPSPs more than on dendrodendritic ones, that
tufted but not mitral cells form axon collaterals in the granule cell layer, and
that the A1 agonist CCPA reduces the early inhibition of mitral cells more than
the late. The claims were written from the version of record without its
figures; the text cites no supplement, and the only code it links runs the
microscope. The granule cell EPSPs, dendrodendritic self-inhibition,
spontaneous EPSPs, focal stimulation and resting potentials could be tested; the
axon reconstructions, the spikes evoked by sensory neuron stimulation, all of
the mitral cell inhibition of Figure 8 and the A2a and A2b antagonists could
not. CCPA lowers the initial EPSP integral by 52.8% (T = 4.65 against the
paper's 4.62), and by less at 50 to 70 ms than at 4 to 24 ms, while APV does the
opposite; the peak falls to 64.3% of control against 46.9 +/- 6.3%, and the slope
by 21.4 to 36.3% against about half, so both are partial. With sensory neuron
stimulation the integral falls to 24.8% of control against 26%. CCPA leaves
dendrodendritic inhibition of mitral and middle tufted cells unchanged and APV
added to it reduces it, but the mitral cells range from 59 to 534% of control in
CCPA, so a moderate change could be missed. The paper checked every detected
spontaneous EPSP by eye, which cannot be repeated, and the author chose the
stand-in threshold after seeing how Figure 4 depends on it. At 0.30 mV adenosine
lowers the rate from 18.5 to 8.6 events/s (p = 0.0005) and CCPA lowers it to
46.2% of control, but at the published 0.1 mV the first fall is not significant
(p = 0.22) and the second would be partial. LANDD EPSPs fall more than
dendrodendritic ones in adenosine (p = 0.036); in CCPA they do so in four of
four cells with p = 0.053, and at 0.25 mV, the threshold the Figure 4d cells
alone would give, p = 0.034. `fig4-adenosine-amplitude-ns` is not reproduced: the
amplitude falls by about as much as the paper reports, but significantly at
every threshold. `fig3c-truncated-gc-slopes`, `fig3e-landd-slope-larger` (3472
against 2236 +/- 417 mV/s, on six of 13 experiments) and
`fig5e-glomerular-probability` (77.9 to 41.4% against 73 to 25%) are partial.
Several reproduced outcomes are fragile: `fig1ef-apv-initial-unchanged` would not
be reproduced with the last half of the sweeps, and the larger
hyperpolarization of external tufted cells in CCPA has p = 0.046 and 0.047 and
is lost against mitral cells when the lowest 1 s is compared in both conditions
(p = 0.051). Round 1 also found a wrong leak scale in Figure 2D and an error in
one slope measure, both fixed without a change of outcome. Round 2 found
sentences the outputs did not support, among them a p-value given for the wrong
sweeps, which were corrected, and split the finding on duplicate sweeps. The
notebook ran in about 85 s. During the author's work slopes were doubled in one
5 kHz cell and one onset variant crashed, both fixed, and the PubMed Central
pages of the detector paper asked for a CAPTCHA, so its Methods were read
through NCBI's open-access service.

One granule cell of 06Jun16 is deposited as two: eleven identical sweeps are in
a file of Figure 3A and in one of Figure 3B, and nothing in the files says they
are the same cell (critical, a rating the verifier gave when this was part of
another finding, so its present wording is unreviewed). Five other granule cells
of Figure 3B share date and session letter with a pair of Figure 3A but no sweep.
In all 43 files of Figures 7F, 7G, 7I and 7J, 8F to 8H and 9F, the series stored
as the recorded response holds the command potential, so the spikes and IPSCs of
these figures are not in the dataset, which blocks 12 claims (major). Several
experiments have no files (major): the glutamate receptor block of Figure 1A,
adenosine and DPCPX of Figure 1B, the 5 ms step, the focal cells of Figure 3D and
3E beyond six, DPCPX, preladenant and PSB-603 with adenosine, granule cell layer
stimulation, the reconstructions of Figure 6, granule cells in CCPA, the current
steps of Figure 7D, and the gabazine and glutamate block of Figure 8. The five
cells of Figure 2E, middle tufted cells in the paper, are labelled MC, and the
files cannot say whether the label or the figure is wrong (major). The 29 control
EPSPs of the Figure 5E files have slopes of 59 to 748 mV/s, where the paper
selected cells with EPSPs steeper than 750 mV/s, so none is a LANDD EPSP by its
definition (major). 188 of 1420 stored sweeps are copies of another sweep in the
same file, stored once per figure panel (major). The files do not give the time,
site or strength of the extracellular stimuli, or say that some Figure 5E sweeps
have a second stimulus 400 ms after the first; every session starts at 12:00:00,
every sex is U and every age P14D/P21D, and six sweeps lack their stimulus
series; and two cells are stored at 5 kHz where the paper states 10 kHz (all
minor). In the paper, the legends of Figures 7C and 7G print paired t tests
between different cell types, the window of Figure 8H is 4 to 24 ms in the legend
and 24 to 200 ms in the Results, and the p of 0.015 for Figure 1B is one-sided.
Five questions are put to the paper's authors: the detector's threshold and what
the visual inspection rejected; which sweeps were averaged in Figures 1 and 9,
with the slope and peak measures; which groups and window the tests of Figure 2
use and whether leak was subtracted; when in CCPA the potential of Figure 7C was
read; and how a trial counted as an EPSP, with the cells and pulses that enter
Figure 3C.

The author's points on the protocol: it does not say what to do when a method
step was manual, such as checking events by eye, and a stand-in was used and
marked as assumed; it does not cover an assumption fixed after its effect was
seen, which was disclosed; its rule that the outcome is the one all readings give
conflicts with criteria that accept a match under one reading, and the criterion
was followed; the claims file defines the sweep readings but some criteria do not
name them, and all sweeps were assumed with the last half shown; no blocking
reason fits files that exist but hold the wrong signal, and `data_missing` was
used with a `format_error` finding; severity is unclear when the files and the
paper disagree and neither can be shown wrong, and `major` was used; it does not
say how to rate copies stored on purpose, once per figure panel; it does not say
what to do when the deposited cells fail the claim's own selection rule, as in
Figure 5E, and they were tested as filed; and it is unclear whether a paper read
only for its method belongs under `inputs`, where Larimer and Strowbridge 2008
was listed.
