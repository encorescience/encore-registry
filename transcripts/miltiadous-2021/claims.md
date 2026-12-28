# miltiadous-2021 · claims · run 51929999013

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
}
```

```
1	# Protocol for an attempt
2	
3	Version: `pilot-20`. Record this version in the attempt's provenance.
4	
5	This is what agents, or people, do to attempt a target and deposit the
6	result. A target is a dataset in a public archive and a paper it names. How
7	each archive's datasets are named, versioned and read is in
8	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
10	
11	An attempt has three roles, each a separate run with a separate context:
12	
13	- The **reader** reads the paper and writes the claims file: every finding,
14	  and how each is to be tested, taken from the paper. A second reader checks
15	  it against the paper. Readers never see the dataset's data.
16	- The **author** tests the claims on the dataset. It reads the paper to
17	  understand the claims, but the claims file binds it: it cannot change a
18	  claim's statement, expected values or criterion. A method detail the file
19	  lacks it takes from the paper, citing the passage, and it asks a reader
20	  only when it believes the file misreads the paper.
[... 800 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/fouke-2025.yaml"
}
```

```
1	# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
2	# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
3	# from its Results, figure legends and STAR Methods. The version of record is not open access.
4	#
5	# When these criteria were written, the author had seen the data check only: the file list,
6	# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
7	# the extent of positions. No claim's analysis had been run. The author had also read the
8	# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
9	# which include per-stimulus median speeds and angular velocities and its statistics.
10	#
11	# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
12	# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
13	# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
14	# use outside data and depend on that claim.
15	#
16	# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
17	# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
18	# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
19	# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
20	# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 302 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper claims tools; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; cat papers/datasets/miltiadous-2021.yaml; ls claims | grep -i openneuro; grep -l "archive: openneuro" claims/*.yaml | head -5; cat tools/claims_check.py | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat paper/*.txt | head -c 60000
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.3390-diagnostics11081437.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat claims/dimakopoulos-2022.yaml | head -120; cat schemas/claims.schema.json
```

```
# Claims for Dimakopoulos, Megevand, Stieglitz, Imbach & Sarnthein (2022), eLife 11:e78677,
# on OpenNeuro ds004752.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-10-28, protocol pilot-12 as stated in docs/protocol.md.
#
# Text read: the version of record, full text from Europe PMC (PMC9374435, full-text XML converted
# to text): main text, figure legends, Table 1 and Materials and methods. The supplement is
# given by its descriptions only: Supplementary file 1 (coordinates of the hippocampal electrode
# tips, and the ECoG locations of Participants 1 to 4) and the legends of Figure 1, figure
# supplement 1 and Figure 4, figure supplement 1 are not in the text. No claim below rests on
# their content beyond what the main text states.
#
# Code read: https://github.com/vdimakopoulos/verbal_working_memory at commit 395ae13 (MATLAB,
# FieldTrip). It holds the preprocessing helpers (trial selection, bipolar montage, task-period
# windows), the beamforming and Granger script (Source Localization/MainSourceAnalysisConnectivity.m),
# the 10% trial subsampling (calculateGranger_random_trial_sampling.m), the per-participant
# ΔGranger and figure scripts (MeanSourceGranger.m, DeltaGranger_EEG.m,
# Delta_Granger_EEG_incorrectTrials.m), the group spectrum statistics (statistics_fr.m) and a
# single-participant behaviour script (BehaviourAnalysis.m). It does not hold the calls of the
# paired permutation test of Figure 4d to 4f, nor of the Kruskal-Wallis and Dunn's tests of
[... 453 more lines not kept]
```

**Agent calls Bash**

```bash
grep -rl "ds004504\|miltiadous" --include=* papers docs claims datasets 2>/dev/null | head; for f in $(grep -rl "ds004504" papers docs datasets 2>/dev/null | head -5); do echo "== $f"; grep -n -B3 -A25 "ds004504" $f | cut -c1-600 | head -60; done; head -60 claims/richardson-2018.yaml; ls tools | head -60
```

```
papers/manifest.yaml
papers/match/openneuro-ds004504.yaml
papers/datasets/miltiadous-2021.yaml
papers/keys.yaml
== papers/manifest.yaml
5699-    source: europe_pmc (PMC9963918, open access JATS)
5700-    pdf: false
5701-    supplements: 1
5702:  openneuro-ds004504:
5703-  - doi: 10.3390/diagnostics11081437
5704-    status: stored
5705-    version: as served by europe_pmc
5706-    source: europe_pmc (PMC8391578, open access JATS)
5707-    pdf: false
5708-    supplements: 0
5709-  openneuro-ds004752:
5710-  - doi: 10.7554/elife.78677
5711-    status: stored
5712-    version: version of record
5713-    source: Europe PMC PMC9374435 (fullTextXML)
[... 165 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/x; cd $TMPDIR/x; curl -sL -m 60 "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8391578/fullTextXML" -o a.xml; ls -la; grep -o '<disp-formula.*</disp-formula>' a.xml | head -c 6000; echo; grep -o '<fig .*</fig>' a.xml | head -c 3000; grep -o '<ext-link[^>]*>[^<]*' a.xml | grep -iv "doi\|pubmed" | head; grep -o 'supplementary-material' a.xml | head -2
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/x; curl -sL -m 60 -o g1.jpg "https://cdn.ncbi.nlm.nih.gov/pmc/blobs/849b/8391578/c13fd4535103/diagnostics-11-01437-g001.jpg"; curl -sL -m 60 -o g2.jpg "https://cdn.ncbi.nlm.nih.gov/pmc/blobs/849b/8391578/ea84cd57878a/diagnostics-11-01437-g002.jpg"; file *; pwd; python3 - <<'E'
import re
t=open('a.xml').read()
for m in re.findall(r'<table-wrap .*?</table-wrap>',t,re.S):
    print(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' | ',re.sub(r'</tr>','\n##',m)))[:200]); 
    for r in re.findall(r'<tr.*?</tr>',m,re.S): print([re.sub('<[^>]+>','',c) for c in re.findall(r'<t[dh].*?</t[dh]>',r,re.S)])
E
```

Result: the fetched text is not kept.

**Agent**

The equations missing from the stored text are in the article's XML. Equation 4 is the population SD (1/N). I'm now checking Figure 1, the OpenViBE diagram, for feature details the text leaves out.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/x/g1.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/x/g2.jpg"
}
```

Result: no output.

**Agent calls Bash**

```bash
grep -L "^dataset:" claims/*.yaml | wc -l; grep -l "^dataset:" claims/*.yaml | wc -l
cat > claims/miltiadous-2021.yaml <<'EOF'
# Claims for Miltiadous et al. (2021), "Alzheimer's Disease and Frontotemporal Dementia: A Robust
# Classification Method of EEG Signals and a Comparison of Validation Methods", Diagnostics 11(8),
# 1437, doi:10.3390/diagnostics11081437, on OpenNeuro ds004504.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md.
#
# Text read: the open access full text served by Europe PMC (PMC8391578, JATS flattened to text):
# main text, Methods, Tables 1 to 5 and legends. The paper names no supplement. The flattened text
# drops Equations 1 to 4 and the two figures, so these were read from the same article's XML at
# Europe PMC and its images at PubMed Central. Equation 1 is accuracy = (TP + TN) / all, Equation 2
# sensitivity = TP / (TP + FN), Equation 3 specificity = TN / (TN + FP), and Equation 4 the standard
# deviation (SD) with divisor N, not N - 1. Figure 1 is the OpenViBE processing diagram, Figure 2
# the TP, TN, FP, FN table.
# Code: none linked. The Data Availability Statement says "Not applicable". Neither the OpenViBE
# scenario, the Python scripts nor the Weka files are public according to the paper.
#
# Data the paper used (Section 2.1, Table 1; values in brackets are SD).
# - 28 participants from the 2nd Department of Neurology, AHEPA General University Hospital of
#   Thessaloniki, one resting-state EEG each, seated, relaxed, eyes closed.
#     AD   10 (6 male, 4 female), age 70.5 (7.1), MMSE 19.7 (2.76), CDR 1 (0.54), 24 (9.88) months
#     FTD  10 (6 male, 4 female), age 67.5 (4.5), MMSE 21.5 (1.83), CDR 0.75 (0.26), 26 (9.24) months
#     CN   8 (4 male, 4 female), age 68.5 (7.2), MMSE 30 (0)
# - Nihon Kohden EEG 2100, 19 scalp electrodes (Fp1, Fp2, F7, F3, Fz, F4, F8, T3, C3, Cz, C4, T4, T5,
#   P3, Pz, P4, T6, O1, O2), references A1 and A2 on the earlobes, 500 Hz, 10 uV/mm, filter setting
#   0.5 to 60 Hz, recorded with a bipolar anterior-posterior montage (double banana).
# - AD and FTD recordings last 11 to 17 min (mean 13), CN recordings 20 to 23 min (mean 21).
# - The paper gives no participant identifiers. The group summaries of Table 1 and the recording
#   lengths are the only keys to which participants of a larger collection are its 28. Every
#   accuracy below is a result on those 28. The paper calls for a test of the method on "a larger,
#   public dataset" (Section 4, second to last paragraph); a result on other or more participants
#   is such a test, and differs from the paper's data.
#
# Shared method, cited by the criteria as M1 to M7. Details marked OPEN are fixed by neither the
# text, the equations nor the figures; the readings the paper allows are named with each.
# M1 Montage. Features come from "17 montaged channels" (Section 2.2, paragraph 3) of the double
#    banana (Section 2.1). OPEN: which 17. The derivations are not listed, and the usual double banana
#    of these 19 electrodes has 18 (Fp1-F7, F7-T3, T3-T5, T5-O1, Fp1-F3, F3-C3, C3-P3, P3-O1, the same
#    eight on the right, Fz-Cz and Cz-Pz). Readings: (m1) the 16 lateral derivations and Fz-Cz; (m2)
#    the 16 lateral derivations and Cz-Pz; (m3) all 18.
# M2 Artifacts (Section 2.2, paragraph 1). Artifacts marked by the EEG device were removed, then
#    severe electrode movement was removed by visual inspection. OPEN: no rule or threshold is given,
#    so the step cannot be repeated exactly. Readings: (a1) remove the segments marked as artifacts in
#    the files, when they hold such marks; (a2) use the recordings as deposited, with nothing removed.
#    Any automatic rejection in place of visual inspection is an assumption, not the paper's method.
# M3 Filtering (Section 2.2, paragraph 1). Down-sample 500 to 250 Hz, then a Butterworth band-pass of
#    0.5 to 48 Hz. Figure 1 has the temporal filter before the resampling; the text is followed and
#    the figure's order is a variant. The filter order and whether it is zero-phase are not given;
#    a standard choice is used and said to be one.
# M4 Epochs of 5 s with 2.5 s overlap (Section 2.2, paragraph 2).
# M5 Features, 8 per channel (Section 2.2, paragraphs 2 and 3): mean, variance and interquartile range
#    of the epoch, and the energy in delta 0.5-4, theta 4-8, alpha 8-12, beta 12-25 and gamma 25-48 Hz.
#    One row per epoch, 8 x 17 = 136 features and a class label. No normalization is described, so
#    none is applied beyond what a Weka classifier does by default. OPEN: how energy is computed. The
#    text speaks of five "bandwidth filters", Figure 1 of an FFT, a frequency band selector and a
#    "Spectrum Average" for each band. Readings: (e1) the average over the band of the FFT amplitude
#    spectrum of the epoch; (e2) the average over the band of the FFT power spectrum; (e3) the energy
#    (sum of squares) of the epoch after a band-pass filter for the band. Figure 1 uses the first
#    output of the FFT box without naming it, so (e1) and (e2) both fit it.
# M6 Classifiers, in Weka 3.8.5 (Sections 2.2 and 2.3): decision trees (C4.5, J48), random forests, ANN
#    (a multilayer perceptron, Section 1), SVM (described as a linear classifier, Section 1), Naive
#    Bayes and kNN. Settings given (Section 4, paragraph 8): J48 with reducedErrorPruning = True, and
#    "random forests maxFolds setting was set to 8". OPEN: maxFolds is not a setting that Weka's
#    documentation lists for its random forest. Readings: (w1) the random forest's maximum depth
#    (maxDepth) is 8 and J48 keeps its default number of pruning folds; (w2) the setting is the number
#    of folds (numFolds) of J48's reduced error pruning, 8, and the random forest keeps its defaults.
#    OPEN: no setting of the ANN, SVM, Naive Bayes or kNN is given, not even k. The reading is Weka's
#    defaults (for the SVM, SMO with its default linear kernel; for kNN, IBk with k = 1), an
#    assumption; k = 3 and 5 are variants. Random seeds are those of the protocol.
# M7 Validation (Section 2.3; Section 3, paragraphs 1 and 2). Three two-class problems: AD/CN, FTD/CN and
#    AD/FTD. All scores count epochs, not participants (Section 4, paragraph 7).
#    - 10-fold: Weka's cross-validation over the epochs of all participants of the two classes, so
#      that epochs of one participant fall in both training and test sets (Section 4, paragraph 3).
#      Weka's stratified folds and its scores pooled over folds are used.
#    - LOPO (leave-one-patient-out): each iteration holds out all epochs of one participant of each
#      class as the test set and trains on all other participants of the two classes. Accuracy is
#      computed per iteration, then its mean and SD (divisor N, Equation 4) over iterations.
#      OPEN: how the two held-out participants are paired and how many iterations there are. The
#      example given for AD/CN, "training sets of nine AD and nine CN subjects", does not fit the 8 CN
#      participants of Table 1, which leave seven. Readings: (p1) every pair of one participant from
#      each class (80, 80 and 100 iterations); (p2) one iteration per patient (10), paired in the
#      order of the participant list, with controls used again when they run out; (p3) one iteration
#      per participant of the smaller class (8, 8 and 10), paired in list order, with the remaining
#      patients always in training.
#    - Positive class: AD in AD/CN (Section 4, paragraph 7) and, "respectively", FTD in FTD/CN. OPEN for
#      AD/FTD: (c1) AD, (c2) FTD.
# Readings are combined as follows, so that the runs stay few: the main analysis uses the first
# reading of each open detail (a2 when the files hold no artifact marks), and each other reading is
# run by changing that one detail alone. Where they give different outcomes the protocol's rule for
# several readings applies (Reader, step 3).
#
# Tolerances: for LOPO accuracies, the paper's own SD over iterations; otherwise 10% of the value, or 0
# for counts. No claim has `statistics`, as the paper reports no test, p-value or confidence interval.
#
# Disagreements inside the paper: kNN accuracy for FTD/CN with LOPO is 67.30% in Table 3 and 69.7% in
# Section 4, paragraph 5; the maxFolds setting (M6), the "nine CN" (M7), and the order of filtering and
# resampling (M3) are given above.
# Not made into claims: the explanation of the 10-fold results by individual characteristics
# (Section 4, paragraph 3), which the paper argues and does not test, and the results of other studies
# in Table 5.
schema_version: 2
paper: doi:10.3390/diagnostics11081437
claims:
- id: table1-cohort
  statement: The sample is 10 AD patients, 10 FTD patients and 8 healthy age-matched controls, with
    mean ages of 70.5, 67.5 and 68.5 years and mean MMSE scores of 19.7, 21.5 and 30.
  source: Section 2.1, Database Description and Data Acquisition, paragraph 1; Table 1 (MMSE)
  quote: Ten of them were from AD patients, ten from FTD patients, and eight were from healthy
    age-matched adults that formed the “control” group (CN). The mean ages were 70.5, 67.5, and 68.5
    for the AD, FTD, and CN groups, respectively
  expected:
  - quantity: AD participants
    value: 10
    tolerance: 0
  - quantity: FTD participants
    value: 10
    tolerance: 0
  - quantity: CN participants
    value: 8
    tolerance: 0
  - quantity: mean age, AD
    value: 70.5
    tolerance: 7.1
    unit: years
  - quantity: mean age, FTD
    value: 67.5
    tolerance: 4.5
    unit: years
  - quantity: mean age, CN
    value: 68.5
    tolerance: 7.2
    unit: years
  - quantity: mean MMSE, AD
    value: 19.7
    tolerance: 2.76
  - quantity: mean MMSE, FTD
    value: 21.5
    tolerance: 1.83
  - quantity: mean MMSE, CN
    value: 30
    tolerance: 0
  criterion: Counts are exact (tolerance 0). The tolerance of each mean is the SD in Table 1, which is
    0 for the CN MMSE. The claim is about the 28 participants of the paper, so it is judged only on
    participants shown to be those; group means of a larger sample do not settle it. The sexes
    (AD 6 male and 4 female, FTD 6 and 4, CN 4 and 4) are reported beside it.
- id: epoch-length-5s
  statement: Of the three epoch settings tried (2 s with 1 s overlap, 5 s with 2.5 s, 10 s with 5 s),
    5 s epochs with 2.5 s overlap were chosen because of their accuracy.
  source: Section 2.2, Signal Processing and Feature Extraction, paragraph 2
  quote: epochs of 2, 5, and 10 s with 1, 2.5 and 5 s overlap were tested, and the duration of 5 s with
    2.5 s overlap was chosen based on accuracy results
  criterion: M1 to M7, with M4 run at each of the three settings. The paper gives no accuracies for the
    other two settings and does not say which problem, classifier or validation decided the choice.
    Readings, (a) LOPO accuracy of decision trees for AD/CN and of random forests for FTD/CN, the two
    results the paper proposes; (b) LOPO accuracy averaged over the 18 pairs of classifier and problem;
    (c) 10-fold accuracy averaged over the same 18. Reproduced when, under one reading, the 5 s setting
    has the highest accuracy (in (a), for both results); partially reproduced when it is highest for
    only one of the two results in (a) and in neither (b) nor (c); not reproduced otherwise. The
    accuracies of all settings are given.
- id: lopo-adcn-decision-trees
  statement: With leave-one-patient-out validation, decision trees separate the epochs of AD patients
    from those of controls with a mean accuracy of 78.5% (SD 5.8).
  source: Section 4, Discussion, paragraph 4; Table 3
  quote: The best classification algorithm for AD/CN classification was decision trees with accuracy of
    78.5% and standard deviation (SD) of 5.8
  expected:
    quantity: mean LOPO accuracy, decision trees, AD/CN
    value: 78.5
    tolerance: 5.8
    unit: "%"
  criterion: M1 to M7, LOPO, J48, AD/CN. Judged on the mean accuracy; the tolerance is the paper's SD over
    iterations. The SD obtained is reported beside the paper's 5.8, and does not decide. The accuracy
    of always answering the larger class of each test set is given as a reference. Whether decision
    trees are the best of the six is judged in lopo-adcn-ranking.
- id: lopo-ftdcn-random-forests
  statement: With leave-one-patient-out validation, random forests separate the epochs of FTD patients
    from those of controls with a mean accuracy of 86.3% (SD 7.1).
  source: Section 4, Discussion, paragraph 5; Table 3
  quote: The best classification algorithm for FTD/CN classification was random forests with 86.3%
    accuracy and 7.1 SD
  expected:
    quantity: mean LOPO accuracy, random forests, FTD/CN
    value: 86.3
    tolerance: 7.1
    unit: "%"
  criterion: M1 to M7, LOPO, random forests, FTD/CN. Judged on the mean accuracy; the tolerance is the
    paper's SD over iterations. The SD obtained is reported beside the paper's 7.1, and does not
    decide. The accuracy of always answering the larger class of each test set is given as a
    reference. Whether random forests are the best of the six is judged in lopo-ftdcn-ranking.
- id: lopo-adcn-ranking
  statement: For AD/CN with leave-one-patient-out validation, decision trees are the most accurate of the
    six classifiers and random forests second (77%), while Naive Bayes (63%) and kNN (60%) are the
    least accurate.
  source: Section 4, Discussion, paragraph 4; Table 3
  quote: The best classification algorithm for AD/CN classification was decision trees ... The random
    forests was second-best with 77% accuracy and 7.1 SD. Naïve Bayes and kNN had the worst accuracy
    with 63% and 60%, respectively
  expected:
  - quantity: mean LOPO accuracy, random forests, AD/CN
    value: 77.07
    tolerance: 7.1
    unit: "%"
  - quantity: mean LOPO accuracy, Naive Bayes, AD/CN
    value: 63
    tolerance: 14
    unit: "%"
  - quantity: mean LOPO accuracy, kNN, AD/CN
    value: 60
    tolerance: 11.3
    unit: "%"
  criterion: M1 to M7, LOPO, all six classifiers, AD/CN, ranked by mean accuracy. Reproduced when decision
    trees rank first, random forests second, Naive Bayes and kNN take the last two places in either
    order, and the three expected values are within tolerance (the paper's SDs). Partially reproduced
    when decision trees and random forests take the first two places in either order, or decision trees
    rank first, without the rest. Not reproduced otherwise. ANN (73%, SD 9.4) and SVM (68%, SD 11.1) are
    reported beside Table 3.
- id: lopo-ftdcn-ranking
  statement: For FTD/CN with leave-one-patient-out validation, random forests are the most accurate of
    the six classifiers, decision trees second (79.6%), and kNN the least accurate.
  source: Section 4, Discussion, paragraph 5; Table 3
  quote: The best classification algorithm for FTD/CN classification was random forests ... Second-best
    was decision trees with 79.6% accuracy and 11.2 SD. Worst accuracy was again achieved by kNN
    algorithm at 69.7%
  expected:
  - quantity: mean LOPO accuracy, decision trees, FTD/CN
    value: 79.6
    tolerance: 11.2
    unit: "%"
  - quantity: mean LOPO accuracy, kNN, FTD/CN
    value: 67.3
    tolerance: 9.8
    unit: "%"
  criterion: M1 to M7, LOPO, all six classifiers, FTD/CN, ranked by mean accuracy. The kNN accuracy is
    67.30% in Table 3 and 69.7% in the text; the expected value is the table's, since 69.7% would not be
    the lowest of Table 3 (ANN has 69.20%), and a match to 69.7 within 9.8 is accepted as the second
    reading. Reproduced when random forests rank first, decision trees second, kNN last, and the
    expected values are within tolerance (the paper's SDs). Partially reproduced when random forests and
    decision trees take the first two places in either order, or random forests rank first, without the
    rest. Not reproduced otherwise. ANN (69.20%, SD 14.1), SVM (75%, SD 12.6) and Naive Bayes (73.80%, SD
    25) are reported beside Table 3.
- id: lopo-adftd-low-accuracy
  statement: For AD/FTD with leave-one-patient-out validation, decision trees are the most accurate
    classifier (73%, SD 11), and all six classifiers have low accuracies with high SDs.
  source: Section 4, Discussion, paragraph 6; Table 3
  quote: the best classification algorithm for AD/FTD classification was decision trees with 73% accuracy
    and 11 SD. However, all algorithms in this classification problem achieved low accuracies with high
    SDs
  expected:
    quantity: mean LOPO accuracy, decision trees, AD/FTD
    value: 73
    tolerance: 11
    unit: "%"
  criterion: M1 to M7, LOPO, all six classifiers, AD/FTD. The paper sets no bound for "low" or "high". They
    are judged here from Table 3, where the mean accuracy over the six classifiers is lower for AD/FTD
    (61.5%) than for AD/CN (69.9%) and FTD/CN (75.2%), and the AD/FTD SDs run from 11 to 21.3. Three
    parts, (i) decision trees have the highest accuracy, within 11 of 73%; (ii) the mean accuracy over
    the six is lower for AD/FTD than for both other problems; (iii) every AD/FTD SD is at least 9.9 (the
    lowest in Table 3, less 10%). Reproduced when all three hold, partially reproduced when one or two
    do, not reproduced when none does. Table 3 gives random forests 64% (SD 12.6), ANN 61% (15.89), SVM
    68% (18), Naive Bayes 52% (21.3) and kNN 51% (18.2).
- id: lopo-adftd-ftd-called-ad
  statement: In the AD/FTD problem all classifiers tend to classify most FTD cases as AD.
  source: Section 4, Discussion, paragraph 6
  quote: all algorithms had the tendency to classify most FTD cases as AD
  criterion: M1 to M7, LOPO, all six classifiers, AD/FTD, from the confusion counts summed over iterations.
    The paper shows no numbers for this and does not say what a case is. The validation is LOPO, which
    the paper takes as its results (Section 4, paragraph 3). Readings, (a) more than half of the FTD
    epochs are classified as AD; (b) more than half of the FTD participants have most of their epochs
    classified as AD; (c) a tendency only, the share of FTD epochs classified as AD exceeds the share of
    AD epochs classified as FTD. Reproduced when, under one reading, it holds for all six classifiers;
    partially reproduced when the best reading holds for three to five; not reproduced otherwise. The
    10-fold results are shown beside it, where Table 2 has a lower specificity than sensitivity for all
    six classifiers except random forests, which differ by 0.3 points.
- id: table4-adcn-decision-trees
  statement: For AD/CN with leave-one-patient-out validation, decision trees classify 82.4% of AD epochs
    (sensitivity) and 74% of control epochs (specificity) correctly.
  source: Section 4, Discussion, paragraph 7; Table 4
  quote: With the AD/CN problem, decision trees achieved a sensitivity of 82.4% and specificity of 74%.
    This means that out of all the epochs of the AD participants of a test set, 82.4% of them were
    classified correctly as AD while of all the CN epochs, 74% were classified as CN
  expected:
  - quantity: LOPO sensitivity, decision trees, AD/CN
    value: 82.4
    tolerance: 8.24
    unit: "%"
  - quantity: LOPO specificity, decision trees, AD/CN
    value: 74
    tolerance: 7.4
    unit: "%"
  criterion: M1 to M7, LOPO, J48, AD/CN, AD positive. The paper does not say how the values are combined over
    iterations. Readings, (a) computed per iteration and averaged, as it says of accuracy; (b) computed
    from the counts summed over iterations. Reproduced when both values are within tolerance under one
    reading; partially reproduced when only one of the two is, under every reading that comes closest;
    not reproduced when neither is under any.
- id: table4-ftdcn-random-forests
  statement: For FTD/CN with leave-one-patient-out validation, random forests have a sensitivity of 87% and
    a specificity of 83%.
  source: Section 4, Discussion, paragraph 7; Table 4
  quote: the sensitivity of the random forests algorithm for the FTD/CN problem was 87% and the
    specificity, 83%
  expected:
  - quantity: LOPO sensitivity, random forests, FTD/CN
    value: 87
    tolerance: 8.7
    unit: "%"
  - quantity: LOPO specificity, random forests, FTD/CN
    value: 83
    tolerance: 8.3
    unit: "%"
  criterion: M1 to M7, LOPO, random forests, FTD/CN, FTD positive. The readings for combining iterations are
    (a) computed per iteration and averaged; (b) computed from the counts summed over iterations.
    Reproduced when both values are within tolerance under one reading; partially reproduced when no
    reading has both but one has a single value within tolerance; not reproduced otherwise.
- id: table4-other-pairs
  statement: With leave-one-patient-out validation, random forests have a sensitivity of 78.7% and a
    specificity of 76% for AD/CN, and decision trees 82.2% and 77.45% for FTD/CN.
  source: Table 4
  inferred: Numbers from Table 4; the text introduces the table but no sentence states these four values.
  expected:
  - quantity: LOPO sensitivity, random forests, AD/CN
    value: 78.7
    tolerance: 7.87
    unit: "%"
  - quantity: LOPO specificity, random forests, AD/CN
    value: 76
    tolerance: 7.6
    unit: "%"
  - quantity: LOPO sensitivity, decision trees, FTD/CN
    value: 82.2
    tolerance: 8.22
    unit: "%"
  - quantity: LOPO specificity, decision trees, FTD/CN
    value: 77.45
    tolerance: 7.745
    unit: "%"
  criterion: M1 to M7, LOPO, AD or FTD positive. The readings for combining iterations are (a) computed per
    iteration and averaged; (b) computed from the counts summed over iterations. Reproduced when all four
    values are within tolerance under one reading; partially reproduced when no reading has all four but
    one has at least two; not reproduced otherwise.
- id: kfold-mostly-above-90
  statement: With 10-fold cross-validation, accuracy, sensitivity and specificity are above 90% for almost
    all classifiers and problems.
  source: Section 4, Discussion, paragraph 3; Table 2
  quote: As far as 10-fold cross-validation strategy is concerned, its accuracy, sensitivity and
    specificity results for almost all classification problems with almost all classification algorithms
    were above 90%
  criterion: M1 to M7, 10-fold, six classifiers, three problems and three scores, 54 values. In Table 2, 44 of
    the 54 are above 90% (14 of 18 accuracies, 17 of 18 sensitivities, 13 of 18 specificities), and six of
    the ten others are Naive Bayes. Reproduced when at least 40 are above 90% (the paper's count less 10%),
    partially reproduced when 27 to 39 are (at least half), not reproduced below that. For AD/FTD the
    positive class (c1 or c2) only swaps sensitivity and specificity and cannot change the count.
- id: table2-kfold-accuracies
  statement: With 10-fold cross-validation, random forests reach the highest accuracy in each problem
    (99.1% for AD/CN, 98% for FTD/CN, equal with ANN, and 97.7% for AD/FTD), and Naive Bayes the lowest
    (80%, 77% and 69%).
  source: Table 2
  inferred: Numbers and order read from Table 2; no sentence of the text ranks the classifiers under
    10-fold cross-validation.
  expected:
  - quantity: 10-fold accuracy, random forests, AD/CN
    value: 99.1
    tolerance: 9.91
    unit: "%"
  - quantity: 10-fold accuracy, random forests, FTD/CN
    value: 98
    tolerance: 9.8
    unit: "%"
  - quantity: 10-fold accuracy, random forests, AD/FTD
    value: 97.7
    tolerance: 9.77
    unit: "%"
  - quantity: 10-fold accuracy, Naive Bayes, AD/CN
    value: 80
    tolerance: 8
    unit: "%"
  - quantity: 10-fold accuracy, Naive Bayes, FTD/CN
    value: 77
    tolerance: 7.7
    unit: "%"
  - quantity: 10-fold accuracy, Naive Bayes, AD/FTD
    value: 69
    tolerance: 6.9
    unit: "%"
  criterion: M1 to M7, 10-fold, all six classifiers. Reproduced when the six expected values are within
    tolerance, random forests rank first (or within 1 point of the first, as FTD/CN is a tie in the
    paper) and Naive Bayes last in all three problems. Partially reproduced when the order holds in all
    three problems but a value is out of tolerance, or the order holds in one or two. Not reproduced
    otherwise. The other twelve accuracies are reported beside Table 2 (AD/CN, FTD/CN, AD/FTD in turn,
    decision trees 96, 94.2, 93.8; ANN 95, 98, 90; SVM 96.2, 97, 91; kNN 96, 97, 95).
- id: kfold-exceeds-lopo
  statement: The accuracy of 10-fold cross-validation, where epochs of one participant are in both the
    training and the test set, is far above that of leave-one-patient-out validation.
  source: Section 4, Discussion, paragraph 3; Tables 2 and 3
  quote: were above 90%, far above the accuracy achieved by leave-one-patient out cross validation. This
    can be explained by the fact that epochs of the same subject were both in the test set and the
    training set
  criterion: M1 to M7, 10-fold accuracy minus mean LOPO accuracy for each of the 18 pairs of classifier and
    problem. In Tables 2 and 3 the difference is positive for all 18, from 3.2 points (Naive Bayes, FTD/CN)
    to 44 (kNN, AD/FTD), with a mean of 23.3. The paper sets no bound for "far above". Reproduced when all 18
    differences are positive and their mean is at least 11.7 points (half the paper's), partially
    reproduced when at least 10 are positive but either condition fails, not reproduced otherwise. The
    mean difference is given beside 23.3. The paper's explanation is an interpretation it does not test,
    and does not decide.
- id: knn-adcn-kfold-inflation
  statement: For AD/CN, kNN reaches 96% accuracy with 10-fold cross-validation but only 60% with
    leave-one-patient-out validation, which the paper takes to show how unfit 10-fold validation is
    here.
  source: Section 4, Discussion, paragraph 4; Tables 2 and 3
  quote: Naïve Bayes and kNN had the worst accuracy with 63% and 60%, respectively. It is worth noticing
    that kNN accuracy with 10-fold was 96%, a fact that can showcase how unfit 10-fold cross validation is
    for this classification problem
  expected:
  - quantity: 10-fold accuracy, kNN, AD/CN
    value: 96
    tolerance: 9.6
    unit: "%"
  - quantity: mean LOPO accuracy, kNN, AD/CN
    value: 60
    tolerance: 11.3
    unit: "%"
  criterion: M1 to M7, kNN, AD/CN, both validations. The tolerance of the LOPO value is the paper's SD, that of
    the 10-fold value 10%. Reproduced when both are within tolerance; partially reproduced when 10-fold
    exceeds LOPO but a value is out of tolerance; not reproduced otherwise. k is not given; k = 1 (Weka's
    default) is used as an assumption, with k = 3 and 5 as variants.
EOF
python tools/claims_check.py claims/miltiadous-2021.yaml paper/10.3390-diagnostics11081437.txt
grep -nP "—|\brather\b" claims/miltiadous-2021.yaml
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/miltiadous-2021.yaml'))['claims']
print(len(c),[sum(k in x for x in c) for k in('quote','inferred','statistics','criterion','expected')])
a=[[96,99.1,95,96.2,80,96],[94.2,98,98,97,77,97],[93.8,97.7,90,91,69,95]]
s=[[96.6,98.6,96,98,94,96],[94.1,98,98.5,97,98,98],[95.6,97.8,91,96,80,96]]
p=[[95,99,94,94.4,58,96],[94.4,98,95,97,62,99],[91.3,97.5,89.1,86,54,94]]
l=[[78.5,77.07,73,68,63,60],[79.6,86.3,69.2,75,73.8,67.3],[73,64,61,68,52,51]]
print([sum(v>90 for r in t for v in r) for t in(a,s,p)],"NB<=90",sum(r[4]<=90 for t in(a,s,p) for r in t))
d=[x-y for r,q in zip(a,l) for x,y in zip(r,q)];print(min(d),max(d),sum(d)/18,[sum(r)/6 for r in l])
E
git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/x; for c in RandomForest J48 SMO; do p=trees; [ $c = SMO ] && p=functions; curl -sL -m 60 "https://weka.sourceforge.io/doc.stable-3-8/weka/classifiers/$p/$c.html" -o $c.html; echo "== $c"; sed 's/<[^>]*>//g' $c.html | grep -iE -A1 "folds|maximum depth|^ *-K|default:? *(weka|3|1)" | head -40; done
cd 
python - <<'E'
p='claims/miltiadous-2021.yaml'; t=open(p).read()
def r(a,b):
    global t
    assert t.count(a)==1,a; t=t.replace(a,b)
r("specificities), and six of\n    the ten others","specificities), and seven of\n    the ten others")
r("where Table 2 has a lower specificity than sensitivity for all\n    six classifiers except random forests, which differ by 0.3 points.","where Table 2 has a lower specificity than sensitivity for all\n    six classifiers (by only 0.3 points for random forests).")
r("partially reproduced when only one of the two is, under every reading that comes closest;\n    not reproduced when neither is under any.","partially reproduced when no reading has both but one has a single value within tolerance;\n    not reproduced otherwise.")
open(p,'w').write(t)
E
python tools/claims_check.py claims/miltiadous-2021.yaml paper/10.3390-diagnostics11081437.txt
```

Result: the fetched text is not kept.

**Agent**

Weka's random forest documentation does list a folds option, the number of folds for backfitting. That's a third plausible reading of "maxFolds", and it corrects what I wrote, so I'm adding it.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/miltiadous-2021.yaml'; t=open(p).read()
i=t.index("#    \"random forests maxFolds"); j=t.index("#    OPEN: no setting of the ANN")
t=t[:i]+'''#    "random forests maxFolds setting was set to 8". OPEN: Weka's documentation (stable 3.8, class
#    pages of RandomForest and J48) lists no option named maxFolds. Readings: (w1) the random forest's
#    maximum depth is 8 (option -depth, default unlimited); (w2) the random forest's number of folds
#    for backfitting is 8 (default 0, no backfitting); (w3) the setting belongs to J48, whose reduced
#    error pruning uses 8 folds (numFolds, default 3), and the random forest keeps its defaults. In
#    (w1) and (w2) J48 keeps its default of 3 folds. All other settings are Weka's defaults.
'''+t[j:]
open(p,'w').write(t)
E
python tools/claims_check.py claims/miltiadous-2021.yaml paper/10.3390-diagnostics11081437.txt; grep -n -A14 "^# M6" claims/miltiadous-2021.yaml; grep -nP "—|\brather\b" claims/miltiadous-2021.yaml; rm -rf $TMPDIR/x
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/miltiadous-2021.yaml` with 15 claims, and the quote checker reports 0 problems. Nothing was committed or pushed.

**Text read**
- I read the open access full text from Europe PMC (PMC8391578), including the Methods and Tables 1 to 5. The paper names no supplement and links no code.
- The stored text drops Equations 1 to 4 and both figures, so I read those from the same article at Europe PMC and PubMed Central. They show that the SD uses divisor N, and that band energy is an FFT spectrum average.

**Counts**

| Item | Claims |
|---|---|
| Total | 15 |
| With a quote | 13 |
| Marked `inferred` (numbers only in Tables 2 and 4) | 2 |
| With statistics (the paper reports no test, p-value or interval) | 0 |
| With a criterion | 15 |
| With expected values | 11 |

**Details the paper leaves open, with the readings named**
- **Montage:** the 17 channels are not listed. Readings are 16 lateral plus Fz-Cz, 16 lateral plus Cz-Pz, or all 18.
- **Artifact removal:** no rule is given. Readings are to remove segments marked in the files, or to use the recordings as deposited.
- **Band energy:** FFT amplitude average, FFT power average, or energy after band-pass filtering.
- **Random forest "maxFolds = 8":** Weka documents no option by that name. Readings are maximum depth, backfitting folds, or J48's pruning folds.
- **ANN, SVM, Naive Bayes and kNN settings:** none are given, not even k. Weka's defaults are used as an assumption, with k = 3 and 5 as variants.
- **Leave-one-patient-out pairing:** all pairs, one iteration per patient, or one per participant of the smaller class.
- **Averaging of sensitivity and specificity (Table 4):** per iteration, or from summed counts.
- **Positive class for AD/FTD:** AD or FTD.
- **Epoch length choice:** the paper does not say which results decided it, so three readings are named.
- **"Most FTD cases" classified as AD:** by epochs, by participants, or as a relative tendency.

The paper sets no bounds for "low", "far above" or "almost all". The cut-offs in those criteria are mine, set from its tables, so the second reader should check them.

**Missing from the paper**
- **Participant identifiers:** only Table 1's group summaries and the recording lengths could link the 28 participants to a larger dataset. All the accuracy claims rest on those 28.
- **Epoch lengths:** no accuracies are given for the 2 s and 10 s epochs.
- **FTD called AD:** no numbers support this tendency.

**Inconsistencies in the paper, noted in the file**
- kNN accuracy for FTD/CN is 67.3% in Table 3 but 69.7% in the text.
- It describes training on nine controls when only eight exist, which leaves seven.
- Filtering and resampling are in opposite orders in the Methods and Figure 1.

## End of run

16 turns, 3 minutes, $1.33 at API prices, result: success.
