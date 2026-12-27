I wrote both files and changed nothing else. The dataset's entry is in `targets/openneuro.json`, not `targets/dandisets.json`. Its `catalystneuro` field is empty, so the notes leave out the CatalystNeuro sentence.

**`docs/pilot-notes/mikkelsen-2017-01.md`**

# mikkelsen-2017, Mikkelsen et al. 2017

Sixteen claims reproduced on the dataset, one partially, two not reproduced and
three blocked: `fig7-known-bad-electrodes` for missing data,
`fig3b-sleep-events` as `methods_underspecified` and `fig8-feature-elimination`
as too large to run. Sixteen outcomes rest on an assumption, most on the feature
definitions, the tree settings and the choice of electrodes, which the paper
does not give in full, and `abstract-kappa-range` is also sensitive to the seed.
Both verification rounds agreed with all 22 outcomes, and nothing was proposed
after the second, so there was no third round. It pins version 1.0.5. The paper,
Mikkelsen, Villadsen, Otto and Kidmose, "Automatic sleep staging using ear-EEG"
(BioMedical Engineering OnLine 16, doi:10.1186/s12938-017-0400-5), records nine
healthy subjects for one night each at home with a partial PSG and ear-EEG,
stages the ear-EEG with a bagged ensemble of 100 decision trees on 99 features,
and reports kappa of 0.5 to 0.8 against manual scoring and a sleep-wake
classifier with specificity 0.94 and sensitivity 0.52. The claims were written
from the open access article; Figure 6, the confusion matrices, could not be
fetched, the values of Figure 4 were measured from its image, and the paper
links no code. The recording amounts and diary answers reproduce, with the
scored epochs of Table 2 matched for every subject. Five-stage kappa is 0.457
with leave-one-out, 0.630 with pooled 20-fold (Total) and 0.667 with
within-subject (Individual) cross validation, against 0.45, 0.61 and 0.67, and
the nine leave-one-out values per subject correlate at 0.998 with the paper's.
Total and the ordering of the schemes depend on cutting the 20 subsets as
contiguous blocks of the pooled epochs; with one block of each night per subset
the Total kappa is 0.696, outside the tolerance. The abstract's range would be
partially reproduced under two of the five seeds, where the lowest kappa is
0.443 and 0.445. `fig3a-stage-spectra` holds when each subject's spectrum is
normalized before averaging and fails in C4-A1 when epochs are pooled by their
mean, and `fig6-nrem2-nrem3-well-identified` holds under one of the criterion's
two readings. The extrapolation to 30 subjects gives 0.483 against 0.5, on a
loose fit. `fig6-sleep-wake` is not reproduced: with wake as the positive class
specificity is 0.859 and sensitivity 0.746, while the shares of the automatic
sleep and wake labels that are right are 0.942 and 0.523, so the abstract may
give predictive values, which could not be confirmed. `rejected-electrodes` is
not reproduced, with 18 electrodes above the threshold against 14, though
leaving out the 14 highest values gives Table 2's count of useable electrodes
for every subject. `neighbour-effect` is partial: scattered test epochs raise
the agreement by 7.78, 4.88 or 7.61 points by reading, outside 5.4 to 6.6. The
feature elimination needs 97900 forests, about 20 hours for one seed and one
reading. Round 1 found that the neighbour effect had not been run under the
other readings of the pipeline and that the C4-A1 reversal was unexplained; in
reply those readings were run with one seed, the closest giving 5.38 and 5.37,
and the reversal was traced to a few epochs of very high power, probably
artefacts, in dataset subject 8. Round 2 found six sentences the outputs did not
fully support, among them that the rejection rule finds the paper's electrodes,
which were corrected. The notebook ran in 49 minutes at first and 52 at the end,
against a limit of 60, and a README edit cost one extra 49-minute run.

For subjects 2 and 3 the night's .fdt file is byte for byte the wake recording's
(about 1 h); the night (8.0 and 9.1 h) is stored inside the .set file, with 35
channels where channels.tsv lists 34, so a reader that pairs the files by name
gets the wake recording (major). The onsets in the scoring files count from
Lights Off and not from the start of the recording, as BIDS defines onset, a
difference of 1.7 to 7925 s; the README says that the scoring begins at lights
out, but no sidecar describes the onset column (major). The paper says that bad
channels are marked by NaN in the shared data, but the ear channels hold no NaN
and channels.tsv has no status column, so the electrodes the paper left out are
not marked, among them the whole right ear of subject 6 (major). The subjects
are numbered in another order than in the paper: by the count of scored epochs,
dataset subjects 1 to 9 are subjects 6, 3, 9, 4, 1, 5, 2, 7 and 8 of Table 2.
RecordingDuration for all nine nights is that of the wake recording,
channels.tsv types every channel as EEG in microvolts, among them the EOG, chin
EMG and oxygen saturation channels, and the sleep quality answers of subjects 2
and 9 share the same Danish text, which may be a copying error (all minor). In
the paper, the 14 rejected electrodes of a possible 72 (19%) do not fit twelve
electrodes in nine subjects, which are 108 (13%); the abstract's specificity and
sensitivity do not fit Figure 4 with the 17.1% of epochs scored as wake; and
Appendix B counts 31 Welch segments per epoch where the stated settings give 29.
Six questions are put to the paper's authors: the feature definitions and filter
settings, how the 20 subsets were cut and what the 6 points average over, how
the rejection density was computed and which 14 electrodes were rejected, which
subjects, averages and events Figure 3 shows, the cohort sizes and resamples of
the extrapolation, and whether 0.94 and 0.52 are predictive values.

The author's points on the protocol: the claims file relies on NaN marks that do
not exist, and the electrodes were inferred from the paper's rule and Table 2 as
an assumption; it does not cover a cited reference that is not open access, here
the one that defines most features, and usual definitions were assumed with a
second set run; readings that all agree can still rest on assumed details, and
those outcomes were marked `assumed`; the `rejected-electrodes` criterion has no
rule for a near miss, which was recorded as not reproduced; it does not say
which seeds claims that share a run should take, and those that depend on Figure
4 reuse its runs while the Table 2 claims have their own; five seeds for every
reading would exceed the time limit, so some readings have one; a README edit
makes the entry run again in full, although no result depends on it; and the
severity table has no case for a problem that only the README discloses, which
was rated major.

**`summaries/mikkelsen-2017-01.md`**

The paper's main finding, that sleep can be staged automatically from ear-EEG in agreement with manual scoring, holds up in this data. Agreement was close to the reported values whether the classifier was trained on other people (five-stage kappa 0.46), on all subjects pooled or on the same person, though some feature and cross-validation settings had to be assumed. NREM1 was the hardest stage to identify, as reported. The abstract's sleep-wake specificity and sensitivity did not reproduce, most likely because the paper gives predictive values under those names, which could not be confirmed. Scattering test epochs at random raised agreement, but not by the reported amount, and the feature elimination was too large to run.
