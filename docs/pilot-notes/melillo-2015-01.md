# melillo-2015, Melillo et al. 2015

Three claims reproduced, four partially and eight not reproduced; none is
blocked. Ten outcomes rest on an assumption, all those that use the HRV
pipeline: RR intervals from gqrs on the ECG, an artefact rule, a form of the
stationarity test of Borgnat et al. (2010) for the unnamed reference [30],
candidate segments every 10 minutes from 08:00 to 20:00, the feature
definitions, and scikit-learn equivalents of Weka. The first verification
round agreed with all 15 outcomes but raised two problems that bore on a
conclusion; in reply the second feature-set reading was run and
`table2-best-feature-set` moved from not reproduced to partially reproduced.
The second round agreed with all 15, and nothing was proposed after it, so
there was no third round. It pins version 1.0.0, the only version. The paper,
Melillo, Izzo, Orrico, Scala, Attanasio, Mirra, De Luca and Pecchia (PLoS ONE,
2015), takes one stationary 5-minute daytime segment from the 24-h Holter ECGs
of 139 hypertensive patients, 17 of whom had a vascular event within 12
months, computes 33 HRV features, selects features on a 60% training set
balanced by SMOTE, and reports that six classifiers predict the high-risk
patients, Random Forest with 85.7% accuracy, 71.4% sensitivity and 87.8%
specificity on the test set, and that the HRV classifiers have a higher AUC
than carotid intima media thickness (IMT) and left ventricular mass index
(LVMi). The claims were written from the version of record and its two
appendices; the figures were not seen, the reference list was empty in the
text supplied, and the paper links no code. The cohort and the 10 Table 1
variables the dataset holds reproduce, with no group difference at p < 0.05.
On the held-out test sets (medians over 20 repeats of 7 events and 49
non-events) the HRV classifiers give AUCs of 52.4 to 59.2%, RF 54.9% with
sensitivity 14.3% against the paper's 88.8% and 71.4%, while predicting low
risk for everyone gives 87.5% accuracy; so `table3-rf-test`,
`table3-other-classifiers`, `fig2-svm-highest-auc` and `fig2-hrv-above-echo`
are not reproduced, as LVMi has AUC 63.5%. The selected features, the RF
importance ranking and the AdaBoost tree's HRVTi root do not resemble the
paper's. Table 2 is partial: with SMOTE applied before the folds, which the
paper's denominators show, 21 of 24 values are within tolerance, and with
SMOTE inside each training fold 5 of 24, with AUCs of 47.9 to 52.6%. Table 4
is partial, both AUCs matching (63.51% and 49.19% against 63.5 and 49.1); an
LVMi cut-off of 146 g/m2 gives exactly the paper's 7 of 17 events and 82 of
111 without, and no IMT cut-off gives its counts. `other-clinical-auc` is
partial, as total cholesterol is not in the dataset and systolic pressure
gives 0.550. Round 1 found that under MDL before SMOTE the ranking returned
the feature list's order, that the second feature-set reading and the
selected-subsets variant had not been reported, that test-set cut-off rules
were missing and that the patient of 46 went unmentioned; in reply these were
added, all 12 records without a stationary usable segment were shown to be
low risk, and the cross-validation went from 10 to 16 repeats. Round 2 found
sentences the outputs did not support, among them that the beat annotations
had been run as a variant for every claim and round-1 numbers left in a
finding, which were corrected, and the `table2-best-feature-set` result was
then run under four more seeds, where it holds by accuracy under every seed.
The author's session took about 2 h 40 min (12:29 to about 15:08 UTC), and the
notebook ran in 31.7 min at first, about 13 of them streaming 4.4 GB of ECG
and detecting beats, and 50.8 min at the end. One cross-validation repeat took
26 minutes until scikit-learn's MLP was replaced with a per-instance
Weka-style one, PhysioNet returned transient 502 errors that needed retries,
and nothing failed in the final run.

The beat annotations (.qrs, unaudited) mark two or three beats per heartbeat
in many records (major): 37 of 139 records hold more than 1.5 marks per beat
that gqrs finds on the ECG (11 above 2.5), 40 average more than 120 marks per
minute (up to 199), and in record 02226 the marks come in threes 0.26 s apart
where gqrs finds one beat about every 0.99 s; no file flags them, and the main
analysis uses gqrs, with the annotations as a variant. info.txt holds 10 of
the 20 clinical variables of Table 1 (major): family history of hypertension
and of stroke, diabetes, total, LDL and HDL cholesterol and the four drug
classes are missing, so half of Table 1 and the cholesterol ROC cannot be
checked. The header of info.txt names two columns SBP, the second holding the
diastolic pressure, one sex is coded m, and missing values are coded both n/a
and nan. Patient 02328 is 46 years old, where the paper and the README
describe patients aged 55 and over. The README gives the annotation suffix as
.wqrs0 where the files are .qrs. In the paper, the Table 2 denominators show
the 10 training events were oversampled to 73 before the 10-fold
cross-validation, so the folds validate on synthetic instances made from the
validation events; the Figure 3 legend and the Results give the LF threshold
as 0.001 and 0.011 s2; the LVMi accuracy of 69.5% lies outside its printed
interval (69.9 to 73.0); RF with all 33 features uses 5 random features,
below the S2 Appendix's lower bound; and Table 4 was computed on all patients
while the Results describe Figure 2 on the test set. Three questions are put
to the paper's authors: which detector produced the RR series and whether it
made the database's .qrs files, how artefacts and non-stationary segments
were handled and with what test settings, and what software and seed produced
Tables 2 and 3.

The author's points on the protocol: ten claims share one random pipeline
while the protocol gives each claim its own seed, and one generator seeded
from `chi2-feature-ranking` was used; the cross-validation claims were too
slow for five seeds; `measured` cannot hold gaps, so it was left out for
`table1-values`; the cfs-subset criterion breaks when no subset is chosen
twice; writing the conclusions forces a second full run of a 32-minute
notebook; the stationarity test's surrogates do not vary with the extra
seeds; wfdb reads annotation files itself, so they were fetched a second time
to check SHA-256; `docs/archives.md` does not mention retries for transient
errors; it is unclear how many small open choices justify `assumed`; and the
clock check does not cover a continuous ECG with beat annotations, which were
matched to detected beats with time shifts as the control.
