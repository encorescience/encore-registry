# karimi-rouzbahani-2025, Karimi-Rouzbahani et al. 2025

Fourteen claims reproduced on the dataset, six partially and fifteen not
reproduced; none is blocked. Eleven outcomes rest on an assumption, and two,
`fig5a-betweenness` and `figs4-no-demographic-effects`, are marked seed
sensitive. Both verification rounds agreed with all 35 outcomes, and there was
no third round. It pins version 1.1.3. The paper, Karimi-Rouzbahani and
McGonigal, "Directionality of neural activity in and out of the seizure onset
zone in focal epilepsy" (Network Neuroscience, doi:10.1162/netn_a_00454),
computes 13 directed connectivity measures between intracranial contacts of 55
patients and reports that the seizure onset zone (SOZ) is a sink between
seizures and a source during them, that it sits apart from the rest of the
network, and that a random forest on six node metrics localises it from
interictal as well as from ictal data. The claims were written from the full
text, the supplement and the authors' code, without the PDF of the main
article, so the numbers printed inside Figures 3 to 6 were not read. Every
claim could be tested, but with the connectivity measures and node metrics
rewritten from the public toolboxes, as the scripts that computed them are not
in the paper's repository. The localisation results hold: the median AUC is
0.686 interictal and 0.674 ictal against about 0.5 for shuffled labels, and
0.690 and 0.699 with folds split by contact, on which the conclusion stands
because the pooled folds put epochs of one contact in both training and test.
Most failures are claims that name specific measures or metrics, and several
hang on what the paper leaves open. PySpi before 3.0 returned DTF, DCOH, PDCOH
and SGC transposed, and the paper does not say whether this was turned. With
in and out strength as the Methods define them, ANM (BF 142) and DI (BF 4e6)
of the five named measures show the interictal sink, and ANM (BF 2.87e3) but
not SGC (BF 0.375) the ictal source; with the matrices unchanged both claims
would be reproduced. Interictal eccentricity is higher in the SOZ for none of
the five named measures with lengths of 1/weight, and for exactly those five
with weights as lengths and unchanged matrices. The record says that such
outcomes hold under the claims file's main reading and are not evidence
against the paper. Other failures do not depend on the reading: LMFIT has
evidence for both hypotheses where the paper has ANM alone, no ictal recording
is localised better in the early epoch (BF 0.208 to 0.323), and eccentricity,
DI and ANM are not the strongest contributors to localisation.
`fig4b-within-patient-correlation` reproduces but is fragile, with nine
positive measures by the median r and eight by the mean. `fig5a-betweenness`
is borderline, as two of five seeds reproduce it and one does so partially.
The absence of demographic effects fails under one seed and several other
choices, above all with the AUC from class scores (BF 470 for region in ictal
data), which the Methods' words "threshold-free classification performance"
favour, while the code uses predicted classes. Blinding failed in round 1, as
a conclusion cell with the outcome table was left in the notebook handed over;
the cells were then split. Round 1 found that outcomes hang on the open
readings, that the shuffled-label comparison in the pooled folds is not valid
by itself and that the combined readings had not been run for the classifier;
in reply these were run, and a comparison with PySpi's packages showed DTF,
DCOH and PDCOH off by up to 0.05, which was corrected with no outcome changed.
The rounds also noted that SOZ contacts are exempt from the 10 mm spacing and
lie closer together (median 5.7 mm against 13.5 mm), which could by itself
raise SOZ strength and cannot be separated in this design. Round 2 found
sentences the outputs did not support, among them one on the count of ictal
recordings, and a finding blamed on the dataset that turned out to be a slip
in the paper; all were corrected. Questions for a reader are in
`questions/karimi-rouzbahani-2025.yaml`, among them one on the form of the
AUC. The notebook ran in 1,881 s in the author's session, where the entry was
run twice because some conclusions quoted numbers from a development run.
PySpi's "kernel" estimator was not run, as it was estimated at about 13 hours,
and the classifier used 10 repeats where the Methods give 1,000.

One seizure of HUP111 is deposited twice, as ictal run-02 and run-04
(critical): all 104 channels are identical over the whole file but for 50
samples (0.1 s) shortly before the end, where run-02 holds zeros and run-04
the signal, and nothing says that they are one recording. The duplicate is in
versions 1.1.0 to 1.1.3; run-04 was left out, and no outcome changes with it.
Two pairs of contacts carry one signal and are marked good, LB1 and LB2 of
HUP133 in all five ictal recordings and RA9 and RA10 of HUP144 in all seven
recordings, and in HUP144 only RA9 is listed as a seizure onset contact, so
one signal carries both labels (major). The channels table of HUP180's
interictal run-02 marks 2 contacts as SOZ where its other six recordings mark
8; CHANGES says that version 1.1.3 corrected the list, so this file appears to
have been missed (major). The other findings on the data are minor. RF04 of
HUP138 and RL1 of HUP160 are constant at -34844 uV in some recordings and
marked good. `participants.tsv` and the README count 58 patients, but HUP132
has no files. The 57 `coordsystem.json` files name fsaverage and meters, while
the coordinates are in millimeters and, by the README, in ICBM152 MNI space,
and the identifier of HUP151 in `participants.tsv` has a trailing space.
HUP089 and HUP116 have coordinates for only 25 of 94 and 12 of 50 good
contacts. In the paper, row 39 of Table S1, where HUP157 belongs, holds the
values of HUP158, a patient the paper left out, so its tables count 35
patients with Engel I and the files 36. The section on switching and the
Discussion describe ictal out strength as higher outside the SOZ, where the
Results and Figure S1 show it higher inside, and the ictal half of Figure S4
prints the region panel twice, so the result for pathology is not shown. DTF
and PDCOH are the same quantity when computed for two channels at a time, and
after the code's absolute values PSI, GD and IGCI have equal in and out
strengths and cannot tell a sink from a source. The published classification
scripts use 5 folds and 10 repeats where the Methods give 10 and 1,000. The
questions put to the paper's authors are whether the matrices of DTF, DCOH,
PDCOH and SGC were transposed, whether weights or their inverses were passed
as path lengths for eccentricity and for betweenness, which PySpi release and
which Gaussian estimator were used, how first passage times became one value
per contact, what was done for the patient with 38 seizure onset contacts,
whether the AUC came from predicted classes or class scores, and whether the
signs in Figure 4B were read from the median or the mean r.

The author's points on the protocol: it says to run every reading but not
whether to run all combinations, and one was varied at a time, plus the
combinations that matter for the match; it does not say how a variant outside
the named readings counts, and the main outcome was kept with disagreements
described in the notes; the claim's own seed decides even when the seeds split
evenly, which was followed with the split described; it says nothing about
processor or linear-algebra settings, though one OpenBLAS setting altered some
values and, in one seed, the result for `fig4b-within-patient-correlation`,
and the setting was fixed in the notebook; it has no rule for reducing costly
repeats, and 10 repeats and 10 label shuffles were used in place of 1,000; it
does not say whether to keep the paper's likely input or correct it when
recordings are duplicated or faulty, and it was corrected and recorded as a
difference from the paper; and it asks for a runtime under ten minutes, where
this took about 31, within the 60-minute limit.
