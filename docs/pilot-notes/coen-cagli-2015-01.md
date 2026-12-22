# coen-cagli-2015, Coen-Cagli et al. 2015

Four claims reproduced on the dataset, six partially, ten not reproduced and
three blocked, two for missing data and `fig7c-example-image` as `other`; the
claim that also uses the natural image database the model was trained on
(`supp-fig7-grating-filters`, `with_inputs`) is counted apart and is blocked
for missing data, and `supp-modeling-heuristic`, an analytic computation from
the supplement's Eq. S8 with no data (`data: elsewhere`), is partially
reproduced. Fourteen outcomes rest on an assumption, nine of them on the
deposited P_HOMOG, with the large image's probability above 0.5, being the gate
the paper used. The first verification round agreed with 22 of the 25 outcomes
and gave `fig1b-grating-correlation` and `fig2-standard-model` as partially
reproduced where the record had not reproduced and reproduced, and held that
`supp-modeling-heuristic` was not legitimately blocked; the author took all
three, tested the heuristic, and also moved `supp-fig2a-probabilities-bimodal`
to partially reproduced, a change the verifier had not asked for. The second
round agreed with all 25, and nothing was proposed after it, so there was no
third round. The version is recorded as unversioned; the files under `live/`
match `checksums.md5` and their copies in `kohn_data.zip`. The paper,
Coen-Cagli, Kohn and Schwartz, "Flexible gating of contextual influences in
natural vision" (Nature Neuroscience 18, 1648-1655), records 207 V1 neurons
with Utah arrays in 3 anesthetized macaques shown 270 natural images, small and
large, and gratings, and reports that natural images in the surround suppress
less than gratings (mean suppression ratio 0.71), that a standard normalization
model reaches a prediction quality of 0.53, that a flexible model which gates
the surround by an image's inferred homogeneity (an MGSM posterior) does better
(0.69), and that homogeneous images suppress more. The claims were written from
the accepted author manuscript and its supplements, not the version of record;
the paper links no code, which is available on request. The Figure 1 claims
hold in large part: the geometric mean suppression ratio is 0.691 over 293
neurons, the correlation with grating suppression 0.374 against a tolerance
from 0.378, and the normalized ratio 1.488, with 25,626 cases against 38,591.
The 126 surround-modulated neurons are matched (121) only by the criterion's
letter, and the standard model gives 0.475 only under the sampling oracle and
a pooled reading of prediction quality, as the per-pair averages the criterion
names run from -9.8e25 to 1.3e12. Every claim on homogeneity and surround drive
fails: the flexible model scores 0.426 against the standard 0.428 (p = 0.60),
homogeneous images give 0.684 against 0.672 (p = 0.74), and strong drive
suppresses by 7%, not 17%. Figure 7c is blocked as the paper gives no index for
its example image and Figure 7a was not among the materials, and Supplementary
Figures 2c and 5 because their added experiment is not in the dataset. Round 1
found that the per-pair prediction quality was an artefact, that the
cross-validation refits started from the full fit, that the downstream claims
used a 147-neuron subset outside 126 +/- 12.6 and that the homogeneity share was
not investigated; in reply a fixed-grid refit of 30 neurons was added (the mean
drops by 0.002 to 0.004), every downstream claim was also run on the
121-neuron subset, and two questions went to a reader in
`questions/coen-cagli-2015.yaml`. Round 2 found that many numbers in the text
did not match the notebook it was given; the two runs had been made on
processors with and without AVX-512, where the model fits gave 121 and 122
neurons with the same code, so the first cell now fixes numpy's SIMD paths and
OpenBLAS's kernels, and two runs on one kind of runner gave identical outputs.
It also asked that the assumptions be marked and the fits checked, and a model
soundness section now shows that most standard-model fits are degenerate (sigma
at its lower bound for 75% of neurons, beta for 89%) and that the surround adds
0.031 to prediction quality, so the model failures may be failures of this
implementation. The author's analysis ran from 22:56 to 01:16 UTC, and the
notebook took 26 minutes at first, with peak memory 5.9 GB, and about 50
minutes at the end. Five flexible-model cross-validations predicted unbounded
responses and were left out as failed; no command failed in the final run.

With the Methods' threshold of 0.5, P_HOMOG makes 91.5% of the modelled
neuron-image pairs homogeneous, and over all 62,635 pairs with a value 88.7%
(86.8% to 91.1% by animal), where the paper describes neurons driven mostly by
heterogeneous images; the description does not say whether these are the
paper's gate or for which image of a pair they are computed (major). The files
do not mark the paper's 207 neurons or its 126-neuron subset: INDCENT flags 392
centred neurons, and the Methods' response criterion keeps 293 or 247 with
25,830 or 16,026 cases, against 207 and 38,591, while the RF positions needed
for the 0.2 deg centring rule are NaN for animal 3 (major). In sessions 01 to
07 the 224 size-tuning gratings are stored in an order other than that of
sessions 08 to 10 and of the dataset's script `main_LoadAndParse.m`, so parsed
as the script does their size, annulus and orientation labels are wrong; only 8
of 224 positions hold the same image in sessions 01 and 08 (major). P_HOMOG is
NaN for 33% of the natural-image pairs of centred neurons with filters (30,785
of 93,420), which the description does not explain (major). 46 centred neurons
have RF_TUNING all zero and P_HOMOG all NaN, the units of RF_SPATIAL and the
codes of RF_TUNING are not given, the large images of animal 3 are windowed to
125 px where the paper gives 150 px, and the responses hold 105 or 106 ms and
the blanks 211 ms where the paper gives 100 and 200 ms. The dataset's script
adds to the Methods' homogeneity rule that the small image's P_HOMOG be below
0.25, and counts spikes 50 to 156 ms after onset, the Methods 50 to 150. In the
paper, the limits the supplement prints for Eq. S8 (Eq. S11 and S12) do not
follow from it. Five questions are put to the paper's authors: how prediction
quality was averaged and the oracle computed, which test selected the 126
neurons and which response criterion the 207, which grating responses give the
grating suppression ratio, which image's probability gates the surround and
whether the deposited P_HOMOG was used, and which per-case test marks the
significant cases of Figure 1c.

The author's points on the protocol: "reproduced under any reading" lets a
numerically unstable reading decide when the claims file lists many readings,
and the outcome was marked assumed; nothing covers the subset for downstream
claims when several selection readings match, and one was chosen before the
downstream results were seen; the five-seed rule does not scale to dozens of
bootstrap tests, and the main reading of each claim was rerun under the four
extra seeds; the criteria have no partial clause for when only some expected
values hold, and `partially_reproduced` was used with reasons; the time rule
offers only `too_large`, not a status for a claim skipped to save time, and
`other` was used; and the paper's text has no figure images, so claims that
need a figure cannot be tested.
