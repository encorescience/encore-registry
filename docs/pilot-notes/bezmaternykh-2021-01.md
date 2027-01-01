# bezmaternykh-2021, Bezmaternykh et al. 2021

Two claims reproduced on the datasets alone, none partially, none not
reproduced and none blocked; the 45 claims that also use outside brain maps to
name the components (`with_inputs`) are counted apart, with three reproduced,
five partially reproduced and 37 not reproduced. Twenty-five outcomes rest on an
assumption, mostly the normalisation through the anatomical image, GIFT's
default detrending and a time shift of up to 3 s, which the paper leaves open.
The first verification round agreed with 45 of the 47 outcomes and gave
`s2-nfb-baseline-correlations` and `s2-tr-baseline-correlations` as not
reproduced where the record had partially reproduced; the author took both. The
second round agreed with all 47 and nothing was proposed after it, so there was
no third round. It pins versions 1.0.5 of ds002748 and 1.0.1 of ds003007; the
paper cites none. The paper, "Brain Networks Connectivity in Mild to Moderate
Depression: Resting State fMRI Study with Implications to Nonpharmacological
Treatment" (doi:10.1155/2021/8846097), compares connectivity between
independent components in 51 patients and 21 healthy controls (study 1) and
before and after cognitive behavioral therapy (CBT), fMRI neurofeedback or no
treatment in 29 of the patients (study 2), and reports weaker connectivity
within the default mode network (DMN) and stronger connectivity of the DMN with
the left frontoparietal network in depression, and mostly falls without
treatment and mostly rises with it. The claims were written from the full text,
without the figures; the paper links no code. Every claim was run, but with the
steps of SPM12, GIFT and the FNC toolbox re-implemented in Python, as they need
MATLAB, and three components of study 2 (IC12, IC14 and IC17) were not recovered
by the main route, so for the ten claims on a single pair with one of them "not
reproduced" means that the component is missing here and is not evidence against
the paper. In study 1, 4 of 36 pairs differ between the groups and 3 still do
after the motion rule, with 1.8 expected by chance, against 7 of 55 and 5 in the
paper. Neither DMN to left frontoparietal pair differs (p = 0.157 and 0.289),
nor does the pair within the DMN (p = 0.579), whose IC16 is a poor match
(template r 0.20, paper 0.57). The rise within the visual system over treatment
reproduces (0.12 to 0.49, p = 0.012, against 0.17 to 0.5), though with a weak
match for IC3 (0.28, paper 0.36), only with detrending, and not by the main
route without a time shift (p = 0.065). Three claims, `s1-dmn-ecn-ic11-ic13`,
`s2-tr-ic5-ic13` and `s2-cbt-ic5-ic13`, would be reproduced with the functional
images normalised directly. The two claims on scores alone hold: 10 of 14
untreated patients improve on BDI and 10 of 14 on ZSRDS, and every mean score
falls in both groups, though three of the five confidence intervals include
zero. `s2-dmn-ecn-unrelated-to-outcome` fails only on a perfect correlation over
3 patients (exact p = 0.333), and `no-result-survives-correction` would pass
under the paper's own bounds. Round 1 found that several matched components are
not the paper's, that the normalisation route decides three claims and that rank
correlations over 3 patients give p = 0; in reply a significant result counts as
support only where both components match at 0.1 or more, a rule added after the
results had been seen, as the record states, and exact p-values, registration
checks and maps of all components were added. Round 2 found that the signed
tissue rule was not listed as an assumption, though it decides
`s2-decrease-untreated-increase-treated`, and some sentences the outputs did not
support, which were corrected. The detrending was also settled after results
without it had been seen: with it the motion rule keeps 84.0% of the data units
and without it 9.0%, where the paper kept 85.8%. The author asked a reader no
questions. The author's final run took 46 minutes, about 39 of them
preprocessing, and the run after round 2 took 57 minutes. The FNC toolbox and
the Stanford maps could not be downloaded, and the reading with 49 patients
could not be run, as the patient excluded for artifacts cannot be identified.

ds002748 sub-51 and ds003007 sub-28 have identical values in 15 of the 16
participant columns the two tables share, among them all questionnaire scores,
but their images are of different people (critical): their anatomical images
correlate at 0.41 and 0.36, where two sessions of one person give 0.72 to 0.96
and different people 0.21 to 0.47. Either the scores or the images are filed
under the wrong number, and which could not be told; without the scores of
sub-28 one correlation in the combined treatment group goes from p = 0.034 to
0.128 and one in the neurofeedback group from 0.008 to 0.054. 26 first-session
runs of ds003007 are byte-identical to runs of ds002748 and two more hold the
same voxels, under different subject numbers for all but sub-06, and neither
dataset says so, so someone who pools the two counts these people twice (major).
The other findings on the data are minor. Two shared recordings have different
position headers, moved by up to 0.4 mm and 0.2 mm. The 15 untreated patients
have no anatomical image of the second session. Only 3 of the 6 neurofeedback
patients have MADRS scores at both times, where the paper's Table 9 has 4 to 6
patients, and 9 patients do in the combined treatment group, where Table 10 has
10 to 11. The anatomical images are skull-stripped, which neither README says.
Each run lasts 250 s, where the paper says 6 minutes, and the diagnosis differs
from the paper in two of 51 patients. In the paper, the tissue rule applied to
the printed values of Tables 2 and 5 accepts 14 components in each study, not 11
and 13; Table 3 lists eight pairs where the text counts seven, and the printed
means and SDs of pair 11-17 give t near -1.7, not -2.13; the Discussion
contradicts Tables 3 and 6 on the direction of two effects, and the abstract
relates the baseline within the DMN to MADRS in the untreated group, which had
no MADRS. Table 9 marks perfect correlations with p < 0.01, where the exact p
for 4 patients is 0.083. The questions put to the paper's authors are by which
route and with which slice order the images were normalised, whether the time
courses were detrended or filtered, what the largest time shift and its step
were, which tissue masks, sign rule and ICA settings were used, whether the 51
patients are those left after the two exclusions and how head movement was
measured, how the p-values of the rank correlations in the small groups were
computed and on which patients, and whether the group maps can be shared.

The author's points on the protocol: it wants one seed per claim, but one ICA
serves all claims of a study, and the seed of the component claim was used with
its four variants; image registration belongs to no claim, and its seed was
fixed at 1; neither the protocol nor the claims file says whether to test or
block a claim on a component with no counterpart, and the best match was tested
with its quality flagged; the component and pair-count claims pass if any
reading matches while other claims use the adopted one, so `s1-components` is
reproduced only by the route that is not the main one; readings are not supposed
to decide claims of absence, yet these still need choices the paper leaves open,
and the main reading was used and an assumption marked where readings differ;
the usual test gives p = 0 for a perfect correlation over 3 patients, and the
criterion was followed with the exact p printed beside it; `versions` allows
only one dataset, so it was left out of findings across two; and any change to
the entry forces a full rerun, which cost 46 minutes for a wording fix and an
extra check in two finding cells.
