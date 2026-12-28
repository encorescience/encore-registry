I've written the notes and the summary and changed no other file. `ds004504` isn't in `targets/dandisets.json`; its entry is in `targets/openneuro.json`. The `catalystneuro` field there is empty, so the notes leave out the conversion sentence.

`docs/pilot-notes/miltiadous-2021-01.md`:

# miltiadous-2021, Miltiadous et al. 2021

Three claims reproduced on the dataset, nine partially, two not reproduced and
one, `table1-cohort`, blocked for missing data. Ten outcomes rest on an
assumption, most on using the raw recordings with no artifact removal, on
Fz-Cz as the 17th derivation or on band energy as the mean FFT amplitude. The
first verification round agreed with 10 of the 15 outcomes; of the other five
the author took two, `lopo-ftdcn-random-forests` (from partially reproduced to
not reproduced) and `table2-kfold-accuracies` (from not reproduced to partially
reproduced), and kept three, `table4-adcn-decision-trees`,
`table4-ftdcn-random-forests` and `knn-adcn-kfold-inflation`, as the verifier
had not been given the protocol's rule on readings that disagree. The second
round agreed with all 15, given that rule, and nothing was proposed after it,
so there was no third round. It pins version 1.0.9. The paper, Miltiadous et
al., "Alzheimer's Disease and Frontotemporal Dementia: A Robust Classification
Method of EEG Signals and a Comparison of Validation Methods" (Diagnostics
11(8):1437), classifies 5 s epochs of resting EEG from 10 patients with
Alzheimer's disease (AD), 10 with frontotemporal dementia (FTD) and 8 controls
(CN) with six Weka classifiers, and reports that with leave-one-patient-out
validation decision trees reach 78.5% for AD/CN and random forests 86.3% for
FTD/CN, that AD/FTD is poorly separated, and that 10-fold validation over
epochs gives far higher accuracies. The claims were written from the open
access full text; the paper names no supplement and links no code, and the 17
channels, the artifact rule, the band energy, the "maxFolds" setting, the
settings of four classifiers and the pairing of held-out participants are left
open. The paper's 28 participants cannot be identified in the dataset, so only
the cohort claim is blocked and the other 14 test the method on all 88 (36 AD,
23 FTD, 29 CN). Decision trees for AD/CN give 76.0% (SD 16.4, against 5.8 in
the paper) and pass in every reading run on all pairs, but in three cohorts of
the paper's size the mean is 67.5%, below tolerance. Random forests for FTD/CN
give 77.7%, below the 79.2% needed, and no reading, seed or pairing run, nor
the cleaned recordings, reaches it; their sensitivity is 61.6% against 87%, as
many FTD epochs are missed. Random forests lead decision trees for AD/CN, and
for FTD/CN the SVM comes second. For AD/FTD decision trees give 56.2% against
73%, where always answering the larger class gives 55.5%, and five of the six
classifiers call most FTD epochs AD. With 10-fold validation 31 of 54 scores
exceed 90% against 44 in the paper, accuracy is higher than with
leave-one-patient-out in 16 of 18 pairs of classifier and problem (mean
difference 16.8 points against 23.3), and kNN for AD/CN falls from 97.7% to
67.8%. For the epoch length, 5 s is best for one of the paper's two proposed
results and 10 s for the other. Round 1 found that leaving artifacts in was a
forced departure from the paper, that the ANN was missing from the other
readings, that band energy changes several 10-fold outcomes and that the
epoch-length test was underpowered; in reply all six classifiers were run on
the dataset's cleaned recordings, the ANN was added, the pairing and the
paper's sample size were examined in a new notebook, and the 10-fold shuffle
was made to follow Weka's. On the cleaned recordings seven outcomes would
differ. Round 2 found that the text on the ANN described another run than the
one printed, most likely because the ANN was compiled for whichever processor
ran it; it is now compiled for one fixed instruction set, and the numbers were
corrected, among them the cleaned 10-fold count, 39 of 54 and not 41, with 40
needed for reproduced. The three first notebooks took 28, 46 and 20 min and the
final five about 2 h 16 min, over the 2 h limit on one command, so they were run
in two parts. The Weka 3.9.7 bundled in the Python package failed on J48 with
reduced error pruning, so 3.8.5, the paper's version, was used, and Weka's own
perceptron takes about 20 min per fit, so a compiled port replaced it.

None of the 378,378 groups of 6 men and 4 women among the 23 FTD participants
has the age and MMSE of the paper's Table 1, every control recording is shorter
(12.5 to 17.0 min) than the paper's (20 to 23 min), and nothing in the metadata
says which participants earlier papers used (major). The recording device's
artifact marks, which the paper used to remove artifacts, are not in the raw
files, as the README says, and most raw recordings exceed 1000 uV somewhere, so
the paper's cleaning cannot be repeated, and classifiers that scale by the range
or variance of a feature do much worse on the raw files than on the cleaned ones
in `derivatives/` (major). The README gives 8.22 as the SD of the FTD group's
MMSE, which is the SD of its age (the MMSE SD is 2.64), and its recording
lengths are those of the cleaned files; it names Cz as the common reference,
where the files and sidecars give A1 and A2 and Cz is not flat; `sub-083` has
F6908 inside the raw file and F6098_reduced.edf as its original file name; and
every raw file was made from an original named `*_reduced.edf`, with no word on
what was reduced (all minor). In the paper, the kNN accuracy for FTD/CN is
67.30% in Table 3 and 69.7% in the text, and training sets of nine AD and nine
CN subjects are described where Table 1 has eight CN. The questions put to the
paper's authors are which 17 derivations were used, how band energy was
computed, which Weka option maxFolds is, how held-out patients were paired and
in how many iterations, by what rule electrode movement was removed, what the
SVM, ANN and kNN settings were, which class was positive for AD/FTD, and which
participants of the dataset, if any, are the paper's 28.

The author's points on the protocol: it does not say what to do when a dataset
holds the same kind of data from other people, and the method was tested on all
88 with a deviation recorded; the first reading of the pairing, every pair,
needs about 2,539 iterations and over 5 hours, and one iteration per patient was
used; the full set of seeds and readings does not fit the time limit, so many
ran on six pairs or two folds; there is no rule for "partially reproduced" when
a criterion gives only a tolerance; choosing one of several conflicting readings
as an assumption is weakly supported for the 17th derivation; software from
outside the package index is not covered, and Weka was taken from Maven Central,
pinned by checksum and listed under `inputs`; `relation: primary` deserves a
review, as the dataset's README cites a 2023 data descriptor and calls another
paper its first study; and seeds above Java's integer range cannot be given to
Weka, so the top bit was dropped.

`summaries/miltiadous-2021-01.md`:

One of the paper's two proposed classifiers held up in this data and the other fell short. With whole patients held out, decision trees separated Alzheimer's patients from controls about as well as reported, but random forests separated frontotemporal dementia from controls less well (77.7% against 86.3%), missing many patient epochs. The paper's 28 participants cannot be identified in the dataset, so the methods were tested on all 88, which may explain the gap. The warning that 10-fold validation over epochs inflates accuracy held for most classifiers, though by less than reported on recordings whose artifacts could not be removed as in the paper. Alzheimer's and frontotemporal dementia were again poorly separated, with decision trees near chance.
