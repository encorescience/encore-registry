I've written `claims/ihmig-2020.yaml`. The quote checker passes: 24 claims, 16 quotes, 0 problems.

**Text read:** the version of record, open access through Europe PMC (PMC7310735, flattened from JATS). It has the main text, Methods, Tables 1 to 6 and the figure legends. The paper has no supplement and links no code. Its own Windows application libraries were never published. No PDF was supplied, and the tables came through the text intact. Nothing the claims needed is missing from the paper.

**Claims:** 24 in total.
- 16 have quotes; the other 8 are marked as inferred, because their numbers appear only in Tables 1, 3 and 4.
- None has statistics. The paper reports no tests, only cross-validated accuracies, true class rates, kappa and AUC.
- All 24 have criteria. Tolerances are 10% of each value, since the paper gives no spread.
- What they cover:
  - the 57 records and the observation counts per approach (Table 1)
  - the six most relevant features
  - each row of Table 5 (accuracy, true class rates, kappa) and the other rows of Tables 3 and 4
  - the kappa bands
  - two-level accuracy above three-level
  - Bagged Trees as the most suitable classifier
  - the subjective-rating (SB) models comparable to the heart-rate (HR) models
  - the ROC curves in Figs 6 and 7
  - on-line classification in the authors' application. This one can't be tested, because the application isn't published.

**Settled from the text:** THR, TMR and TLR are each class's recall. The paragraph on Fig 6 gives THR 86.0 as "86% of the observations correctly". The non-overlapping windows aligned to clip onset are inferred from Table 1's counts, which are close to 57 times the number of windows per subject. They fall 1 to 12 short, and the paper doesn't say why.

**Details the paper leaves open, with the readings named:**
- **Cross-validation folds:** (a) random over windows, stratified by class (MATLAB default; the reading the text best supports); (b) by subject.
- **Bagged Trees:** (a) all features at each split; (b) a random forest with the square root of the number of features. The paper also gives "subspace dimension 1" and "learning rate 0.1", which make no sense for bagging.
- **Which clips are "medium" for the clip-based labels (HR1/EDA1):** (a) ranks 7 to 9; (b) ranks 8 to 10.
- **How the signal is normalized for NFD and NSD:** (a) z-scored within the window, as in Picard et al.; (b) the same normalization as Nmean.
- **The HR series used for features:** (a) beat-to-beat; (b) resampled to 100 Hz.
- **NN50 and pNN20:** (a) successive differences, as the words say; (b) the equation as printed.
- **Respiration band-pass:** (a) 0.1 to 0.4 Hz, which matches the stated 6 to 24 breaths per minute; (b) 0.1 to 24 Hz as printed.
- **Feature scaling for the SVMs:** (a) standardized; (b) raw.
- **"Comparable" (SB against HR):** (a) within 5 points; (b) within 10% of the HR model's accuracy.
- **Standard choices, no effect on the outcome expected:** the orienting-response threshold printed as "0.03 Siemens" read as 0.03 µS, with onset and offset at zero crossings; high-pass filter order 2; findpeaks defaults; the random seed.
- **No rule given:** how feature relevance was counted over the 6,840 classifiers. The criterion fixes a count over the five Table 5 settings. Of the 18 model variations, only nine are named; the other nine are not given.

**Data the claims need:** the low class and every baseline use the resting phase of the biofeedback training session, a week before exposure. Whether the dataset holds that session, along with clip identity, ratings and group, is for the author to find.
