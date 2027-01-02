# ntoumanis-2024, Ntoumanis et al. 2024

Six claims reproduced on the dataset, one partially and six not reproduced, and
six are blocked for missing data; the claims that also use the behavioural data
of the paper's repository (`with_inputs`) are counted apart, with ten
reproduced, one partially and three not reproduced. The link claim
`repository-participants-link`, which the author added and which matches the
repository's participants to the dataset's for 50 of 50, is left out of these
counts and reproduced. One outcome rests on an assumption,
`figs1-isc-negative-correlation`, on a window of 207 volumes for the call, where
204 would make it partially reproduced. The first verification round agreed with
all 34 outcomes as they then stood; an error found through it changed four of
them, the second round agreed with all 34, and nothing was proposed after it, so
there was no third round. It pins version 1.0.1, where the paper cites 1.0.0.
The paper, Ntoumanis, Sheronova, Davydova, Dolgaleva, Jaaskelainen, Kosonogov,
Shestakova and Klucharev, "Deciphering the neural responses to a naturalistic
persuasive message" (PNAS, doi:10.1073/pnas.2401317121), scans 50 participants
who bid on food and nonedible products before and after a 7 min healthy eating
call, and reports that the call raised willingness to pay (WTP) for sugar-free
products, that unpersuaded participants were more synchronized with each other
(intersubject correlation, ISC) and had stronger functional connectivity between
higher-order regions during the call, and that responses to food images were not
affected. The claims were written from the full text, the SI Appendix and the
authors' code, with the main figures read from their legends. The behavioural
and narrative claims could be tested, the imaging ones with preprocessing
written again in Python in place of fMRIPrep and ICA-AROMA, so a mismatch may
come from it; the six claims on responses to product images could not. The
behaviour reproduces closely: the change in WTP differs between conditions
(F(2,98) = 15.89) and is higher for sugar-free than for sugar-containing (t(49)
= 4.87) and nonedible products (t(49) = 4.12). `median-split-groups` fails only
on the printed threshold, as the groups of 24 and 26 are the paper's. ISC is
highest in the right superior temporal gyrus, as printed (0.088, paper 0.111),
but Heschl's gyrus is not significant on either side and neither is the ACC,
which fails the two Figure 2 claims. ISC is higher in the unpersuaded group in
all five regions of Figure 3, by 0.006 to 0.024, but none survives correction
over 166 regions (smallest corrected P 0.55, paper 0.003). Persuasion goes with
lower ISC in the preACC (r = -0.364, P = 0.009), where the paper finds no
significant correlation, and not significantly in the precuneus, vmPFC and
supramarginal gyrus, where it does. The Figure 4 model comes within tolerance in
the precuneus (r = 0.085, paper 0.087), is significant in the supramarginal
gyrus only with the uncorrected change in WTP and in the vmPFC under no form,
and the sign fits the legend's model and not the printed formula. All four
connectivity pairs of Figure 5 are stronger in the unpersuaded group, but the
vmPFC also differs between the groups, which the paper says it does not.
`tables3-significant-rois` is fragile, with 11 of 20 regions significant and 7
to 10 with the paper's own noise components. The absence of a group difference
in spatial ISC is weak evidence, as the values are close to zero after
alignment, and the isolated time points of Figure S2 are what chance gives, the
criterion being met in 89% of permutations. Alignment lowers the spatial ISC
where Figure S5 has it rise, and tSNR is 124.4 against 95.39. Round 1 found that
the ICA-AROMA step flagged 43 of 200 components as noise where the paper's run
flagged 159, and that the window might start one TR late; the author traced the
first to a slice timing filter that damped fast signals, and with Fourier
interpolation the count is 164. All imaging claims were run again:
`fig2-higher-order-isc`, `figs1-isc-negative-correlation` and
`figs1-acc-rol-not-significant` went to not reproduced and
`spatial-isc-no-group-difference` to reproduced. Round 2 found sentences the
outputs did not support, among them that Holm's correction reverses the vmPFC
outcome, and window variants that had not been run for two claims; the sentences
were corrected and the variants added, with no outcome changed. The author asked
a reader no questions at first, and in the first revision put one in
`questions/ntoumanis-2024.yaml`, on the claims file's misreading of `crop.py`.
The first clean run stopped after 2,777 s on a `KeyError` that cached
development data had hidden, and the second passed in 3,089 s; a development run
also hung for about an hour on a process-forking problem. The full run took 44.5
minutes in the first revision and 42 minutes at the end.

The events files describe only the narrative and its 13 arguments: the onsets,
categories and products of the 180 product trials in each run are missing, which
leaves 83% of the scan time without events and blocks the paper's analysis of
responses to food images (major). The bids, the product ratings and the
questionnaire scores are not in the dataset either, where `participants.tsv` has
only age, sex and the persuaded or unpersuaded label; the paper's repository
holds them for the same 50 participant numbers (major). The other findings on
the data are minor. The stored onsets of the call may be one TR (2 s) late, and
the sidecar does not say how they were derived: the paper's code counts volumes
from 1 and doubles the number, and the auditory response fits a start 2.5 s
before the stored onset (95% of bootstraps 3.5 to 1.5 s before), which supports
the offset without proving it. No outcome changes with one TR. The lower
cerebellum is outside the field of view, with Cerebellum_8_L and Cerebellum_8_R
less than half in view in all 50 participants and 12 of the 166 atlas regions
without a voxel in view in at least one, which the dataset does not say. In the
paper, 3.0 is given as the median of the corrected sugar-free change in WTP that
divides the groups, but the median in its own data is 4.33, and 3.0 is the
median of the sign-reversed sugar-containing change. In the paper's code, the
analysis notebook sorts the scans by file name as text and pairs them by
position with a table in numerical order, which would give most participants
another person's value; the right pairing gives the paper's direction here and
the pairing by position does not, so the published numbers probably did not
suffer from it. The Methods name the Benjamini-Hochberg correction for the
connectivity tests where the notebook applies Holm's, and with the former the
notebook's own t-values make vmPFC with ACC significant (P = 0.021 and 0.017).
The questions put to the paper's authors are whether the narrative onsets are
volume numbers counted from 1 and doubled or seconds from the first volume, how
many volumes of the call entered the analysis, which implementation of the
shared response model was used and whether it was fitted on all participants
together, whether Figure S5 applies the alignment to data it was not fitted on,
how the behavioural similarity of Figure 4 was computed, and which image and
brain mask gave the mean tSNR of 95.39.

The author's points on the protocol: it says to pin the version the paper cites
(1.0.0) where the task gave 1.0.1, which was used, as only three text files
differ; it does not say whether an author may add `data` and `depends_on` to
existing claims, and they were added to 14 claims with statements, values and
criteria unchanged; the criterion of a link claim is written by the author after
seeing the data, which was recorded as a deviation; it has no rule for when the
original preprocessing cannot run but a substitute can, and the claims were
tested with the substitute and a deviation recorded; it has no rule for variants
that disagree, and one main pipeline was used with the rest reported beside it;
one wrong printed number gives not reproduced even when the groups match, as in
`median-split-groups`, and the criterion was applied as written; and five hours
barely fits development plus one clean run on 29 GB, with no room for a second
failure.
