# perronnet-2017, Perronnet et al. 2017

Nine claims reproduced on the dataset, three partially, 19 not reproduced and
four blocked for missing data. 19 outcomes rest on an assumption about a detail
the paper leaves open, and three are marked seed sensitive, as they change with
the seed of the image registration. Both verification rounds agreed with all 35
outcomes and nothing was proposed after the second, so there was no third
round. It pins version 2.0.2. The paper, Perronnet, Lecuyer, Mano, Bannier,
Lotte, Clerc and Barillot, "Unimodal Versus Bimodal EEG-fMRI Neurofeedback of a
Motor Imagery Task" (Frontiers in Human Neuroscience 11:193), records
simultaneous EEG and fMRI in ten volunteers during motor imagery with EEG, fMRI
or combined neurofeedback (NF), and reports that motor activity is modulated in
all three conditions, that motor fMRI activation is higher in bimodal NF than
in EEG-NF, and that activity is higher with NF than in imagery without it. The
claims were written from the version of record, with the equations and Figures
4 to 9 read from the publisher's copies; the paper links no code. The four
questionnaire claims could not be tested, and the other 31 could, with the
paper's proprietary SPM8 pipeline rewritten in Python and ANTs. The seven group
map claims of Figure 4 are not reproduced because no cluster survives a
voxel-level FWE correction in any map (t = 14.1 with nine participants); at
cluster level five would be reproduced and two partially, so these outcomes say
little about the paper's finding. fMRI and EEG activation are above zero in all
three NF conditions (p at most 0.0011 and 0.013), and stay so with the region
or filter picked on the other runs. fMRI laterality is above zero in the first
NF run (+0.314%, p = 0.0064) but its decline by the third is not reproduced (p
= 0.42), and neither laterality index differs between conditions. EEG
laterality in the second NF run gives p = 0.11 with FC1 - CP1 and FC2 - CP2,
and would be reproduced with either of the two other derivations. Bimodal NF is
above EEG-NF with p = 0.089, partially reproduced, and p = 0.032 in a wider
motor area or 0.049 with smoothed images; the ANOVA over conditions (p = 0.11)
and bimodal NF against imagery after NF (p = 0.20) also depend on these choices
and are not clear failures. fMRI-NF and bimodal NF are not above imagery before
NF in fMRI (p = 0.52 and 0.27), which depends on one participant: without xp102
the claim would be partially reproduced under four seeds and reproduced under
one. None of the five EEG claims that NF exceeds imagery without it reproduces,
and four of them would be partially reproduced with the CSP filters computed on
8 to 30 Hz in place of 8 to 12 Hz. Round 1 found that the conclusions had to
state the FWE assumption, that the Figure 6 results are unstable, that regions
and filters were picked on the tested data and that the cluster p-value was not
SPM's; in reply the formula was corrected and a joint reading of the wider area
with smoothing, tests with regions and filters from the other runs and more
label shuffles were added. Round 2 found the summary too strong on the missing
added value of NF in fMRI, which is now limited to the main analysis, and
pointed to the region of xp102, picked without the missing run; the tests added
in reply exposed the dependence on this participant, which the verifier had not
expected. The author asked a reader no questions. The author's first two full
runs gave different fMRI numbers because ANTs silently ignored the seed it was
passed; this was fixed, and two clean runs of the final code gave identical
numbers. The notebook took 28 minutes at first, and the final run of the entry
22 minutes.

The BOLD image of the EEG-NF run of sub-xp102 is absent from all six published
snapshots, though the run's EEG, motion parameters and NF scores are there, so
every fMRI comparison with EEG-NF or the first NF run loses a participant the
paper has, and near misses cannot be told apart from that loss (major). The
events tables give 2 s as the onset of the first rest block in every run, while
the scanner triggers and block markers in the raw EEG put it 0.04 to 0.9 s
after the first volume in the localizer and EEG-NF runs and 2.6 to 3.3 s after
it in the others; the markers were used (major). The README says to discard the
first two volumes, which are 4 s and not 2 s, while the stored BOLD scores fit
the images best from volume 0 in 23 of the 28 runs matched to their own image.
The questionnaire answers are not in the dataset, which blocks four claims
(major). The MI_post BOLD image of sub-xp106 has 55 volumes where the others
have 106, and its stored motion file has 106 rows and so does not belong to
this image (major). The other findings on the data are minor. The motion file
of the MI_pre run of sub-xp101, who has no such run, is identical to that of
the localizer. The stored NF scores are not the indices the paper describes:
the BOLD scores use regions found separately in each run, whose left region
moves by more than 10 mm between runs in 6 of 10 participants, and the filter
stored with the EEG scores is a Laplacian around C3 in all 30 NF runs, where
the README gives C1 and the paper a bipolar derivation around C1. The dataset
does not say which participant was excluded for motion or in which order the NF
runs were made, though the order follows from the acquisition times, and no
marker flags the EEG segments removed for motion. In the paper, the fMRI
laterality test of the first NF run is t(8) = 4.4832, p = 0.0020 in the Results
and t(8) = 4.1067, p = 0.0026 in the legend of Figure 5, the ANOVA is given as
F(2, 8) with a p-value that belongs to F(2, 16), the EEG laterality p = 0.0441
does not fit its t, whose two-sided p is 0.048, the legend of Figure 4 prints p
> 0.05 for the threshold, and the Discussion says that no change of the NF
features between runs was significant where the Results give p = 0.0103. The
questions put to the paper's authors are, for the group maps, the level of the
FWE correction, the group model and the atlas; for the fMRI measures, which
participant was excluded, the motor search area, the smoothing, how the region
was mirrored, the block onsets and the scope of the z-scores; and for the EEG
measures, the electrodes of the bipolar derivation, the rule for removing
segments and the band of the CSP filters.

The author's points on the protocol: it does not say how to seed a step shared
by many claims, and the registration was seeded from `fig4-motor-execution` and
repeated under the four extra seeds; a CRC32 seed can exceed the range the
author assumed ANTs accepts, so it was reduced to 31 bits; the "more
widespread" criterion does not cover three counts of zero, and was applied
literally as not reproduced; the claims file makes the first listed reading the
main one while the protocol asks for the best supported, and the first was
used; block onsets are a choice the criteria do not name, treated as an
assumption where it changes an outcome; outside data are limited to what the
claims file names, which names no atlas, so the atlases and template used were
listed under `inputs`, pinned by package version; and the data are read into
memory, but ANTs writes its own temporary files, so the helper deletes the
transform files after use.
