# matran-fernandez-2017 · claims · run 47012620365

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper/ claims/ | head -50; cat claims/fouke-2025.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md; ls paper/; ls claims | head; wc -l claims/fouke-2025.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 1,
 "limit": 200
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
[... 180 more lines not kept]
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
cat papers/datasets/matran-fernandez-2017.yaml 2>/dev/null; ls papers/datasets | grep -i matran; wc -c paper/*; head -30 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 30,400p paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 400,900p paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk 'NR>600 && (length($0)>25 || /^##/) {print NR": "$0}' paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f554360e-8840-44a5-b9d7-1f65c73bce1a/tool-results/b5r7uqs73.txt"
}
```

```
1	841: For a deeper analysis of the degree to which a cBCI provides improvements over individual sBCI performance, we compared the results of applying group selection in this target localisation system to the results obtained with two other reference systems for making joint decisions: (1) one unintelligent system that chooses a random member of a group to follow the classification decisions provided by the sBCI associated with him/her, and (2) one, more intelligent, system that always chooses the decisions of the better performing individual in a group. Obviously, the AUCs obtained in these two systems would be, for a group of size r , the avg( AUC 1 , AUC 2 , …, AUC r ) for the former, and max( AUC 1 , AUC 2 , …, AUC r ) for the latter, where AUC i represents the AUC of the sBCI adapted to group member i = 1, 2, …, 11.
2	843: It should be noted that the selection of participants to form a group is based on their individual performance on the inner loop. However, in order to compare the performance of each of these two decision strategies with the performance of the cBCI we used the AUC obtained by each group on the test sets of the outer loop.
3	845: ## Comparison of the cBCI with the average group member
4	847: Table 5 reports the median changes in AUC over the average performance of the individuals in each group for the presentation rate of 6 Hz, separately for the three types of collaborative BCIs—single-classifier cBCIs, multiple-classifier cBCIs and LDA-based cBCIs—for different values of the dissimilarity-index threshold δ . Values in bold face are statistically significantly superior (or inferior if preceded by a negative sign) at the 5% confidence level according to a Bonferroni-corrected two-sample one-sided Kolmogorov-Smirnov test comparing the performance of the group vs the average AUC of the participants that form that group.
5	849: Median changes in performance with respect to the average participant of the group at a presentation rate of 6 Hz, as a 
[... 91 more lines not kept]
```

**Agent calls Bash**

```bash
f=paper/*.txt; for r in 851,1243 1255,1647 1697,1723 1733,1807 1809,1883 1887,1961; do echo "=== $r"; sed -n "${r}p" $f | grep -v '^$' | paste -sd'|' ; done
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -il "github\|code avail\|matlab\|software" paper/*.txt; grep -io "github[^ ]*\|matlab\|scikit[^ ]*\|libsvm" paper/*.txt | sort | uniq -c; grep -l "archive: physionet" claims/*.yaml | head -3; grep -n "^dataset" -A3 $(grep -l "archive: physionet" claims/*.yaml | head -1); ls tools/
```

Result: not kept, because it reads the paper's text.

**Agent**

No code is linked in the paper. Checking the claims checker's schema before writing.

**Agent calls Bash**

```bash
sed -n 1,90p claims/sqalli-2022.yaml | head -100; grep -n "data\b\|'data'\|with_labels\|kind\|KEYS\|allowed" tools/claims_check.py | head -40
```

```
# Claims for Tahri Sqalli et al. (2022), JMIR Medical Education, doi:10.2196/34058, on PhysioNet
# eye-tracking-ecg (1.0.0).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-11-30, protocol pilot-20 as stated in docs/protocol.md.
#
# Text read: the version of record, open access, as served by Europe PMC (PMC8867292, JATS
# flattened to paper/10.2196-34058.txt). Main text, Methods, Results, the tables (hypotheses
# and variables; Table 1, demographics; the fixation count table, which the Results cite as
# Table 2 and as Table 3; Table 4, lead revisitations) and the figure legends.
# No PDF was supplied; Figures 1 to 3 (per-ECG accuracy bars, two heat-map panels) were not
# seen, only their legends and the sentences that cite them. The four Multimedia Appendices
# were not supplied: 1 (the multiple-choice options per ECG), 2 (a sample of the grid-based
# areas of interest, AOIs, on the normal sinus rhythm ECG), 3 (the definition of the 10 ECGs)
# and 4 (heat maps for every category and ECG). The tested numbers are all in the main text
# and tables, so claims were written; where a criterion needs the answer key or the AOI grid,
# it says so.
#
# Code read: the paper links no code. Eye tracking and fixation detection were done in
# iMotions 8.1; its settings are not given.
#
[... 72 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/mf && cat > $TMPDIR/mf/gen.py <<'EOF'
import re,sys
txt=open(sys.argv[1]).read().splitlines()
def cells(a,b):
    return [l.strip() for l in txt[a-1:b] if l.strip()]
def three_method(a,b,unit):
    c=cells(a,b)
    out={}
    i=c.index('10')+1
    method=None
    while i<len(c):
        t=c[i]
        if t in('SC-cBCI','MC-cBCI','LDA-cBCI'): method=t; i+=1; continue
        if t.endswith('%') and t[0].isdigit():
            vals=c[i+1:i+10]; out[(method,t)]=vals; i+=10; continue
        break
    return out
def num(v): return float(v.replace('%','').replace('+',''))
def emit_three(a,b,unit,kind,floor):
    d=three_method(a,b,unit); L=[]
    for (m,dl),vals in d.items():
        for size,v in zip(range(2,11),vals):
            if v in('–','-'): continue
            x=num(v); tol=max(round(abs(x)*0.1,3),floor) if floor else round(abs(x)*0.1,3)
            L.append(f"  - quantity: {m}, delta {dl}, group size {size}\n    value: {x}\n    tolerance: {tol}\n    unit: {unit}")
    return "\n".join(L)
def emit_rate(a,b,unit,label):
    c=cells(a,b); i=c.index('10 Hz')+1; L=[]
    while i+3<=len(c) and c[i].isdigit():
        size=c[i]
        for r,v in zip(('5 Hz','6 Hz','10 Hz'),c[i+1:i+4]):
            if '±' in v:
                m,s=[float(z) for z in v.split('±')]; L.append(f"  - quantity: {label}, group size {size}, {r}\n    value: {m}\n    tolerance: {s}\n    unit: {unit}")
            else:
                m=float(v); L.append(f"  - quantity: {label}, group size {size}, {r}\n    value: {m}\n    tolerance: {round(m*0.1,3)}\n    unit: {unit}")
        i+=4
    return "\n".join(L)
which=sys.argv[2]
if which=='t4': print(emit_three(*map(int,sys.argv[3:5]),'AUC',None,0))
if which=='t5': print(emit_three(*map(int,sys.argv[3:5]),'percent',None,0))
if which=='t6': print(emit_three(*map(int,sys.argv[3:5]),'percent',None,0.5))
if which=='t8': print(emit_rate(*map(int,sys.argv[3:5]),'Pearson r','mean correlation'))
if which=='t9': print(emit_rate(*map(int,sys.argv[3:5]),'slope','mean regression slope'))
if which=='t10': print(emit_rate(*map(int,sys.argv[3:5]),'ratio','slope to correlation ratio'))
EOF
cd $TMPDIR/mf; P=paper/10.1371-journal.pone.0178498.txt
grep -n "^Median AUC values for our types" $P; 
python gen.py $P t4 436 840 > t4; python gen.py $P t5 851 1243 > t5; python gen.py $P t6 1255 1647 > t6; python gen.py $P t8 1733 1806 > t8; python gen.py $P t9 1809 1882 > t9; python gen.py $P t10 1887 1960 > t10; grep -c quantity t4 t5 t6 t8 t9 t10; head -8 t4; grep -A2 "group size 2$" t6 | head; tail -4 t10
```

Result: not kept, because it reads the paper's text.

**Agent calls Write**

```json
{
 "file_path": "claims/matran-fernandez-2017.yaml",
 "content": "# Claims for Matran-Fernandez and Poli (2017), PLOS ONE, doi:10.1371/journal.pone.0178498, on\n# PhysioNet ltrsvp.\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"),\n# 2026-12-03, protocol pilot-20 as stated in docs/protocol.md.\n#\n# Text read: the version of record, open access, as served by Europe PMC (PMC5451058, JATS\n# flattened to paper/10.1371-journal.pone.0178498.txt). Introduction, Materials and methods,\n# Results, Discussion, Conclusions, Tables 1 to 10 and the figure legends. The paper has no\n# supplement. No PDF was supplied, so Figures 4 to 9 were not seen, only their legends and\n# the sentences that cite them. The equations of the Group-member selection and Theoretical\n# analysis sections are missing from the flattened text; their content is restated in the\n# surrounding prose. Tables 5 and 6 mark significant cells in bold face, and the flattened\n# text drops the bold, so which cells were significant is known only from the prose (all of\n# Table 5; \"most\" of Table 6).\n#\n# Code read: the paper links no code. The SVM, LDA and neural network implementations, the\n# grid of SVM C values and the neural network training settings are not given.\n#\n# Data the paper used: 11 volunteers (19 to 33 years, 4 female, 5 left-handed). EEG from 64\n# ear-referenced channels, BioSemi ActiveTwo at 2048 Hz, band-pass filtered 0.15 to 28 Hz and\n# downsampled to 64 Hz; no EOG, so blinks and eye movements were removed with a\n# correlation-based subtraction using (Fp1 - F1) and (Fp2 - F2). Grayscale aerial images of\n# London (640 by 640 px, 11.5 by 11.8 degrees) in RSVP bursts of 100 images at 5, 6 and 10 Hz,\n# 24 bursts per rate, presented from the lowest to the highest rate (not randomised). Each\n# burst held 10 targets, an airplane at a random position and rotation, so 240 targets per\n# rate. A target is lateral when the x coordinate of the airplane centroid is at least 1.2\n# degrees from the screen centre (144 of 240; 59 left, 85 right). Participants counted the\n# airplanes in each burst and reported the count. Participant 4 has no usable 6 Hz data and\n# participant 11 no usable 10 Hz data (Table 2), so each rate has 10 participants. The\n# PhysioNet record (paper's Data Availability, physionet.org/physiobank/database/ltrsvp/) is\n# meant to hold these recordings.\n#\n# Methods fixed by the paper. Epochs 200 to 400 ms after image onset (14 samples at 64 Hz),\n# baseline the mean of the 200 ms before onset, lateral targets only. Features: the\n# differences PO7-PO8, P7-P8, PO3-PO4 and O1-O2, 14 samples each, concatenated (56 features).\n# Single-user BCI: linear SVM; outer loop of 10 random 75/25 train/test splits; inside each,\n# a 10-fold stratified cross-validation on the training set to choose C. Performance is the\n# AUC of the analogue classifier outputs, left vs right. cBCIs: SC-cBCI averages the feature\n# vectors of a trial across members and trains one SVM; MC-cBCI averages the members' SVM\n# outputs; LDA-cBCI combines the members' outputs with an LDA. Group selection: a group is\n# accepted when max minus min of its members' individual AUCs (inner loop) is below delta\n# (5, 10, 15, 20, 25%, and 100% for no selection); comparisons with the average and best\n# member use outer-loop test AUCs. Target localisation: per participant, a neural network on\n# the same 56 features, lateral targets only, hidden layer of 5, 10 or 20 units with tanh or\n# sigmoid chosen on the training set, linear output; the cNN-BCI combines members' outputs with\n# an LDA regressor. Measures: Pearson correlation between real and predicted x coordinate,\n# and the slope of a regression line fitted to the predictions.\n#\n# Details the paper leaves open, with the readings named in the criteria:\n#   - Which training set the ERP plots use (\"the training set of one split\"). Readings: (a)\n#     the training set (75%) of one outer split; (b) all lateral-target epochs.\n#   - The unit of the Mann-Whitney test of N2pc peak amplitudes. Readings: (a) per epoch, the\n#     contra-minus-ipsi value at PO7/PO8 at the latency of the grand-average peak of that\n#     rate; (b) per epoch, the most negative contra-minus-ipsi value in 200 to 400 ms; (c) per\n#     participant, the peak of the participant's average.\n#   - The second p-value of the peak-amplitude test is printed \"for 5 vs 6 Hz\", while the\n#     next sentence says 5 and 6 Hz do not differ. Readings: (a) a misprint for 6 vs 10 Hz;\n#     (b) as printed.\n#   - The test of Table 2's last row, a \"two-sided paired Mann-Whitney U test\". Readings: (a)\n#     a Wilcoxon signed-rank test on the 10 per-participant pairs; (b) a Mann-Whitney U test\n#     of the two sets of 10 values. The outer-loop value per participant is (i) the mean or\n#     (ii) the median over the 10 outer test sets.\n#   - The test of rate differences in Table 2 is not named. Readings: (a) Kruskal-Wallis\n#     across rates on the per-participant AUCs; (b) pairwise two-sided Mann-Whitney U tests,\n#     Bonferroni over three pairs; (c) pairwise Wilcoxon signed-rank tests on participants\n#     with data at both rates, Bonferroni over three pairs.\n#   - Delta units. Readings: (a) an absolute AUC difference (5% = 0.05); (b) a difference\n#     relative to the group's best AUC. Reading (a) reproduces Table 3's 15% and 1% for delta\n#     5% from the rounded 6 Hz means of Table 2, so it is the main reading. \"Below\" is read as\n#     strictly less than.\n#   - The data the LDA of the LDA-cBCI and the LDA regressor of the cNN-BCI are fitted on.\n#     Readings: (a) the members' classifier outputs on the training set of the outer split;\n#     (b) cross-validated outputs from the inner loop.\n#   - The trial split for groups. All members of a group share the outer split of trials;\n#     how that is drawn is not stated. Readings: (a) one split of the trials common to all\n#     members; (b) each member's own split, keeping trials in the test set of all members.\n#   - The SVM C grid and the neural network training (folds, optimiser, seeds). Not given; a\n#     standard choice is made and the outcome rests on it.\n#   - \"Median\" in Tables 4 to 6. Readings: (a) over all accepted groups and the 10 outer\n#     splits pooled; (b) over groups of each group's mean over splits.\n#   - Percent changes in Tables 5 and 6. Readings: (a) the absolute AUC difference times 100;\n#     (b) the difference relative to the reference AUC, times 100.\n#   - The Bonferroni family for the Kolmogorov-Smirnov tests of Tables 5 and 6. Readings: (a)\n#     all non-empty cells of the table (102); (b) the cells of one method (34); (c) the cells of\n#     one row.\n#   - Which targets enter the correlation and slope of Tables 7 to 10 and Figs 8 and 9 (\"all\n#     target images in the test set\"). Readings: (a) lateral targets of the test sets; (b)\n#     all targets, central ones included. The slope is the regression of predicted on real x.\n#   - Which groups are formed for Tables 8 to 10. Read as all C(N, r) groups (as in the\n#     Collaborative left vs right classification section).\n#\n# Tolerances. Where a table gives a standard deviation (Tables 2, 7, 8, 9), the tolerance is\n# that SD, the paper's stated spread. Otherwise 10% of the value, except: Table 6 values near\n# zero, where 10% is below the printed precision, use 0.5 percentage points at least; Table 3\n# zeros use 1 percentage point, the table's printed precision.\nschema_version: 2\ndataset:\n  archive: physionet\n  id: ltrsvp\npaper: doi:10.1371/journal.pone.0178498\nclaims:\n- id: lateral-target-counts\n  statement: Of the 240 targets, 144 are lateral (centroid at least 1.2 degrees from the screen\n    centre), 59 in the left and 85 in the right visual field.\n  source: Materials and methods, Experimental design, paragraph 4\n  quote: Using this criterion, approximately 60% (144 out of 240) of the targets were classed as\n    lateral. Of these, 59 were located on the Left Visual Field (LVF) and 85 on the Right Visual\n    Field (RVF).\n  expected:\n  - quantity: lateral targets\n    value: 144\n    tolerance: 14.4\n    unit: targets\n  - quantity: left visual field targets\n    value: 59\n    tolerance: 5.9\n    unit: targets\n  - quantity: right visual field targets\n    value: 85\n    tolerance: 8.5\n    unit: targets\n  criterion: Lateral is a centroid x coordinate at least 1.2 degrees from the centre, with 640 px\n    spanning 11.5 degrees (Methods, Experimental design), so about 66.8 px. Counted over the\n    240 targets of one rate; if the target sets differ between rates, each rate is counted and\n    the claim holds when any rate matches.\n- id: table1-plane-counts\n  statement: The average total plane count reported by participants falls as the presentation\n    rate rises (197.2, 186.7 and 157.2 of 240 at 5, 6 and 10 Hz; sensitivity 82.2%, 78.8%,\n    65.5%).\n  source: Results, Task difficulty, paragraph 1; Table 1\n  quote: Indeed, as shown in Table 1 , average plane counts decrease as the presentation rate\n    increases.\n  expected:\n  - quantity: average plane count, 5 Hz\n    value: 197.2\n    tolerance: 19.72\n    unit: planes\n  - quantity: average plane count, 6 Hz\n    value: 186.7\n    tolerance: 18.67\n    unit: planes\n  - quantity: average plane count, 10 Hz\n    value: 157.2\n    tolerance: 15.72\n    unit: planes\n  - quantity: sensitivity, 5 Hz\n    value: 82.2\n    tolerance: 8.22\n    unit: percent\n  - quantity: sensitivity, 6 Hz\n    value: 78.8\n    tolerance: 7.88\n    unit: percent\n  - quantity: sensitivity, 10 Hz\n    value: 65.5\n    tolerance: 6.55\n    unit: percent\n  criterion: Per participant and rate, the sum of the reported counts over the 24 bursts; the\n    mean over participants; sensitivity is that mean over 240 (Table 1 footnote). Reproduced\n    when all six values are within tolerance and the counts fall from 5 to 6 to 10 Hz.\n- id: fig4-n2pc-peak-amplitude\n  statement: The N2pc peak amplitude at 10 Hz (-1.12 uV) is significantly smaller than at 5 Hz\n    (-2.51 uV) and 6 Hz (-2.45 uV), which do not differ.\n  source: Results, ERP analysis, paragraphs 2 and 3; Fig 4\n  quote: The N2pc that is elicited at 10 Hz, with a peak amplitude of -1.12 μV , is significantly\n    smaller than for lower rates ( p = 1.9 × 10 −11 for 5 vs 10 Hz, and p = 6.7 × 10 −8 for 5 vs 6\n    Hz, after Bonferroni correction). There were no statistical differences in peak amplitudes\n    between the presentation rates of 5 (peak amplitude = -2.51 μV ) and 6 Hz (peak amplitude =\n    -2.45 μV ).\n  statistics:\n  - about: 5 vs 10 Hz\n    test: Mann-Whitney U test\n    p: 1.9e-11\n    corrected: Bonferroni\n  - about: printed as 5 vs 6 Hz, read as 6 vs 10 Hz\n    test: Mann-Whitney U test\n    p: 6.7e-8\n    corrected: Bonferroni\n  expected:\n  - quantity: N2pc peak amplitude, 5 Hz\n    value: -2.51\n    tolerance: 0.251\n    unit: uV\n  - quantity: N2pc peak amplitude, 6 Hz\n    value: -2.45\n    tolerance: 0.245\n    unit: uV\n  - quantity: N2pc peak amplitude, 10 Hz\n    value: -1.12\n    tolerance: 0.112\n    unit: uV\n  criterion: The N2pc is the contralateral minus ipsilateral waveform at PO7 and PO8 over\n    lateral-target epochs (Methods, Feature selection and classification; Fig 4 legend),\n    baseline the 200 ms before onset, grand-averaged over participants; the peak is its most\n    negative value. Epochs from (a) the training set of one outer split or (b) all lateral\n    epochs. Peak amplitudes compared with Mann-Whitney U tests, Bonferroni over three pairs,\n    on the per-epoch readings named in the header. Reproduced when, under one reading, the\n    three peaks are within tolerance, 10 Hz differs from 5 Hz and from 6 Hz at corrected p <\n    0.05, and 5 and 6 Hz do not.\n- id: fig4-n2pc-latency-shortens\n  statement: The latency of the N2pc peak tends to become shorter as the presentation rate\n    increases.\n  source: Results, ERP analysis, paragraph 2; Fig 4\n  quote: the latency of the N2pc (measured as the time when the difference waveform reaches its\n    peak) tends to become shorter as the presentation rate increases\n  criterion: The latency of the most negative point of the grand-average contra-minus-ipsi\n    waveform at PO7/PO8 (as in fig4-n2pc-peak-amplitude). The search window is not given;\n    readings (a) 200 to 400 ms, the paper's N2pc window, (b) 170 to 300 ms, the range the\n    Introduction cites. Reproduced when, under one reading, the 10 Hz latency is shorter than\n    the 5 Hz latency and the 6 Hz latency is not longer than the 5 Hz latency. Latencies are\n    resolved to one sample (15.6 ms at 64 Hz).\n- id: fig5-epoch-counts-by-distance\n  statement: At 10 Hz there are 70, 140, 150, 220 and 350 lateral-target epochs (across\n    participants) whose previous target was 2-3, 4-5, 6-7, 8-9 and 10-11 images earlier.\n  source: Results, Refractory period of the N2pc, paragraph 1; Fig 5\n  quote: There are 70, 140, 150, 220 and 350 epochs of each kind (across all participants),\n    respectively.\n  expected:\n  - quantity: epochs, distance 2-3\n    value: 70\n    tolerance: 7\n    unit: epochs\n  - quantity: epochs, distance 4-5\n    value: 140\n    tolerance: 14\n    unit: epochs\n  - quantity: epochs, distance 6-7\n    value: 150\n    tolerance: 15\n    unit: epochs\n  - quantity: epochs, distance 8-9\n    value: 220\n    tolerance: 22\n    unit: epochs\n  - quantity: epochs, distance 10-11\n    value: 350\n    tolerance: 35\n    unit: epochs\n  criterion: The distance is the number of image positions from the previous target in the\n    burst. The epochs are those of the Fig 5 legend, \"across all epochs from the training set\n    of one split\"; readings (a) the training set of one outer split; (b) all lateral-target\n    epochs at 10 Hz. Previous targets are read as any target, lateral or central. Reproduced\n    when, under one reading, all five counts are within tolerance.\n- id: fig5-no-refractory-effect\n  statement: At 10 Hz the N2pc of targets closely preceded by another target (2-3 images,\n    under 300 ms) is not significantly smaller than that of the other targets.\n  source: Results, Refractory period of the N2pc, paragraph 2; Fig 5\n  quote: Indeed, p = 0.27 for a one-sided Mann-Whitney U test comparing peak amplitudes of lateral\n    targets that are separated by less than 300 ms—i.e. those labelled as “2–3” in Fig 5 —vs the\n    rest, for all samples in the interval 264–307 ms.\n  statistics:\n  - test: one-sided Mann-Whitney U test\n    p: 0.27\n  criterion: A claim of absence, judged on the paper's test. Contra-minus-ipsi values at\n    PO7/PO8 of 10 Hz lateral-target epochs, the \"2-3\" group against all other groups of Fig\n    5, using the values in 264 to 307 ms, with a one-sided Mann-Whitney U test (the\n    alternative that the 2-3 group is less negative). \"For all samples in the interval\" is\n    read as (a) all sample values in the interval pooled, or (b) one value per epoch, the most\n    negative sample in the interval. Reproduced when p >= 0.05 under the reading used, not\n    reproduced when p < 0.05; the effect size is reported either way.\n  depends_on:\n  - fig5-epoch-counts-by-distance\n- id: table2-participant-auc\n  statement: Single-trial single-user left vs right classification gives the per-participant\n    cross-validation mean AUCs of Table 2, from 0.55 to 0.91.\n  source: Results, Single-user left vs right classification, paragraph 1; Table 2\n  quote: Table 2 reports the mean AUC values obtained individually for each participant in left vs\n    right classification using single-trial sBCIs for each presentation rate. These values were\n    obtained, for each participant, across all test sets of the inner cross-validation loop.\n  expected:\n  - {quantity: participant 1, 5 Hz, value: 0.78, tolerance: 0.04, unit: AUC}\n  - {quantity: participant 1, 6 Hz, value: 0.85, tolerance: 0.03, unit: AUC}\n  - {quantity: participant 1, 10 Hz, value: 0.80, tolerance: 0.04, unit: AUC}\n  - {quantity: participant 2, 5 Hz, value: 0.85, tolerance: 0.03, unit: AUC}\n  - {quantity: participant 2, 6 Hz, value: 0.91, tolerance: 0.02, unit: AUC}\n  - {quantity: participant 2, 10 Hz, value: 0.80, tolerance: 0.03, unit: AUC}\n  - {quantity: participant 3, 5 Hz, value: 0.78, tolerance: 0.05, unit: AUC}\n  - {quantity: participant 3, 6 Hz, value: 0.85, tolerance: 0.02, unit: AUC}\n  - {quantity: participant 3, 10 Hz, value: 0.83, tolerance: 0.03, unit: AUC}\n  - {quantity: participant 4, 5 Hz, value: 0.80, tolerance: 0.04, unit: AUC}\n  - {quantity: participant 4, 10 Hz, value: 0.60, tolerance: 0.08, unit: AUC}\n  - {quantity: participant 5, 5 Hz, value: 0.82, tolerance: 0.04, unit: AUC}\n  - {quantity: participant 5, 6 Hz, value: 0.82, tolerance: 0.03, unit: AUC}\n  - {quantity: participant 5, 10 Hz, value: 0.82, tolerance: 0.04, unit: AUC}\n  - {quantity: participant 6, 5 Hz, value: 0.66, tolerance: 0.04, unit: AUC}\n  - {quantity: participant 6, 6 Hz, value: 0.56, tolerance: 0.03, unit: AUC}\n  - {quantity: participant 6, 10 Hz, value: 0.55, tolerance: 0.03, unit: AUC}\n  - {quantity: participant 7, 5 Hz, value: 0.64, tolerance: 0.06, unit: AUC}\n  - {quantity: participant 7, 6 Hz, value: 0.76, tolerance: 0.04, unit: AUC}\n  - {quantity: participant 7, 10 Hz, value: 0.71, tolerance: 0.03, unit: AUC}\n  - {quantity: participant 8, 5 Hz, value: 0.61, tolerance: 0.06, unit: AUC}\n  - {quantity: participant 8, 6 Hz, value: 0.68, tolerance: 0.04, unit: AUC}\n  - {quantity: participant 8, 10 Hz, value: 0.60, tolerance: 0.05, unit: AUC}\n  - {quantity: participant 9, 5 Hz, value: 0.77, tolerance: 0.04, unit: AUC}\n  - {quantity: participant 9, 6 Hz, value: 0.73, tolerance: 0.03, unit: AUC}\n  - {quantity: participant 9, 10 Hz, value: 0.83, tolerance: 0.04, unit: AUC}\n  - {quantity: participant 10, 5 Hz, value: 0.66, tolerance: 0.04, unit: AUC}\n  - {quantity: participant 10, 6 Hz, value: 0.66, tolerance: 0.05, unit: AUC}\n  - {quantity: participant 10, 10 Hz, value: 0.55, tolerance: 0.04, unit: AUC}\n  - {quantity: participant 11, 5 Hz, value: 0.71, tolerance: 0.06, unit: AUC}\n  - {quantity: participant 11, 6 Hz, value: 0.76, tolerance: 0.03, unit: AUC}\n  criterion: The pipeline of the Methods (Feature selection and classification; Individual\n    classification), the mean and SD over the 100 inner test folds (10 outer splits by 10\n    folds). The C grid is not given; a standard log grid (1e-3 to 1e3) is used and the outcome\n    rests on it. Reproduced when at least 26 of the 31 values are within tolerance (the\n    stated SD); partially reproduced for 16 to 25; not reproduced otherwise. Participants are\n    matched by the dataset's numbering, which is assumed to follow the paper's.\n- id: table2-median-auc\n  statement: The median single-user AUCs are 0.77, 0.76 and 0.75 at 5, 6 and 10 Hz in the inner\n    loop, and 0.77, 0.77 and 0.72 on the outer test sets.\n  source: Results, Single-user left vs right classification, paragraphs 1 and 2; Table 2\n  quote: The table also includes the median AUCs across all participants and test sets of the\n    outer loop.\n  depends_on:\n  - table2-participant-auc\n  expected:\n  - {quantity: median AUC, 5 Hz, value: 0.77, tolerance: 0.077, unit: AUC}\n  - {quantity: median AUC, 6 Hz, value: 0.76, tolerance: 0.076, unit: AUC}\n  - {quantity: median AUC, 10 Hz, value: 0.75, tolerance: 0.075, unit: AUC}\n  - {quantity: median AUC on outer test sets, 5 Hz, value: 0.77, tolerance: 0.077, unit: AUC}\n  - {quantity: median AUC on outer test sets, 6 Hz, value: 0.77, tolerance: 0.077, unit: AUC}\n  - {quantity: median AUC on outer test sets, 10 Hz, value: 0.72, tolerance: 0.072, unit: AUC}\n  criterion: The \"Median\" row is read as the median of the per-participant means of Table 2;\n    the test-set median is over all participants and the 10 outer test sets (100 values per\n    rate), as the Results state.\n- id: table2-inner-outer-agree\n  statement: Each participant's inner-loop performance does not differ significantly from the\n    outer-loop performance at any rate (p = 0.79, 0.12, 0.28 at 5, 6, 10 Hz).\n  source: Results, Single-user left vs right classification, paragraph 1; Table 2, last row\n  quote: The last row reports the p value of a two-sided paired Mann-Whitney U test comparing each\n    individual’s average performance in the inner cross-validation loop with his/her performance\n    in the outer loop, showing that there are no significant differences between them even\n    before Bonferroni correction (i.e., p > 0.05 for all presentation rates).\n  statistics:\n  - about: 5 Hz\n    test: two-sided paired Mann-Whitney U test\n    p: 0.79\n  - about: 6 Hz\n    test: two-sided paired Mann-Whitney U test\n    p: 0.12\n  - about: 10 Hz\n    test: two-sided paired Mann-Whitney U test\n    p: 0.28\n  depends_on:\n  - table2-participant-auc\n  criterion: A claim of absence, judged on the paper's test, uncorrected, per rate. The test\n    as named mixes a paired design with a two-sample test; readings (a) Wilcoxon signed-rank on\n    the 10 per-participant pairs, (b) Mann-Whitney U on the two sets of 10, with the outer\n    value the (i) mean or (ii) median over the 10 outer test sets. Reproduced when p > 0.05 at\n    all three rates under reading (a)(i); not reproduced when any rate has p <= 0.05. The other\n    readings and the differences are shown.\n- id: table2-no-rate-difference\n  statement: The differences in single-user performance between presentation rates are not\n    statistically significant.\n  source: Results, Single-user left vs right classification, paragraph 3; Table 2\n  quote: However, the differences in performance observed in Table 2 for the different\n    presentation rates are not statistically significant.\n  depends_on:\n  - table2-participant-auc\n  criterion: A claim of absence. The paper does not name the test; the readings are those of\n    the header (Kruskal-Wallis; pairwise Mann-Whitney with Bonferroni over three pairs;\n    pairwise Wilcoxon signed-rank on participants with both rates, Bonferroni over three\n    pairs), on the per-participant mean AUCs. Reproduced when no reading finds p < 0.05;\n    not reproduced when every reading does; otherwise the outcome rests on the reading\n    adopted (Kruskal-Wallis, the one test of all three rates). The differences of medians are\n    reported.\n- id: table2-top-quartile\n  statement: Performance of most participants is well above chance (AUC 0.5), and the top\n    quartile of participants have AUCs of at least 0.80.\n  source: Results, Single-user left vs right classification, paragraph 4; Table 2\n  quote: It is worth noting that performance for most participants is well above that of a random\n    classifier (i.e., AUC = 0.5) and that the top quartile of our participants have AUCs ≥ 0.80.\n  depends_on:\n  - table2-participant-auc\n  criterion: Over the 31 participant and rate values of Table 2 recomputed. Reproduced when the\n    75th percentile of the values is at least 0.795 (0.80 at the table's two-digit precision)\n    and more than half of the values are above 0.6. The paper does not say whether quartiles\n    are taken per rate or pooled; per rate is shown as a variant.\n- id: table3-accepted-groups\n  statement: At 6 Hz the fraction of groups accepted by the similarity threshold falls with\n    group size and rises with delta, from 15% of pairs at delta 5% to 0% for groups of 9.\n  source: Results, Collaborative left vs right classification, paragraphs 1 and 2; Table 3\n  quote: Table 3 reports the effects that different values of the dissimilarity-index threshold δ\n    (see Group-member selection section) have on the fraction of groups that can be accepted for\n    the presentation rate of 6 Hz.\n  depends_on:\n  - table2-participant-auc\n  expected:\n  - {quantity: delta 5%, size 2, value: 15, tolerance: 1.5, unit: percent}\n  - {quantity: delta 5%, size 3, value: 1, tolerance: 1, unit: percent}\n  - {quantity: delta 5%, size 4, value: 0, tolerance: 1, unit: percent}\n  - {quantity: delta 10%, size 2, value: 48, tolerance: 4.8, unit: percent}\n  - {quantity: delta 10%, size 3, value: 16, tolerance: 1.6, unit: percent}\n  - {quantity: delta 10%, size 4, value: 3, tolerance: 1, unit: percent}\n  - {quantity: delta 10%, size 5, value: 0, tolerance: 1, unit: percent}\n  - {quantity: delta 15%, size 2, value: 64, tolerance: 6.4, unit: percent}\n  - {quantity: delta 15%, size 3, value: 32, tolerance: 3.2, unit: percent}\n  - {quantity: delta 15%, size 4, value: 12, tolerance: 1.2, unit: percent}\n  - {quantity: delta 15%, size 5, value: 3, tolerance: 1, unit: percent}\n  - {quantity: delta 15%, size 6, value: 0, tolerance: 1, unit: percent}\n  - {quantity: delta 20%, size 2, value: 82, tolerance: 8.2, unit: percent}\n  - {quantity: delta 20%, size 3, value: 61, tolerance: 6.1, unit: percent}\n  - {quantity: delta 20%, size 4, value: 43, tolerance: 4.3, unit: percent}\n  - {quantity: delta 20%, size 5, value: 28, tolerance: 2.8, unit: percent}\n  - {quantity: delta 20%, size 6, value: 16, tolerance: 1.6, unit: percent}\n  - {quantity: delta 20%, size 7, value: 7, tolerance: 1, unit: percent}\n  - {quantity: delta 20%, size 8, value: 2, tolerance: 1, unit: percent}\n  - {quantity: delta 20%, size 9, value: 0, tolerance: 1, unit: percent}\n  - {quantity: delta 25%, size 2, value: 88, tolerance: 8.8, unit: percent}\n  - {quantity: delta 25%, size 3, value: 72, tolerance: 7.2, unit: percent}\n  - {quantity: delta 25%, size 4, value: 54, tolerance: 5.4, unit: percent}\n  - {quantity: delta 25%, size 5, value: 38, tolerance: 3.8, unit: percent}\n  - {quantity: delta 25%, size 6, value: 23, tolerance: 2.3, unit: percent}\n  - {quantity: delta 25%, size 7, value: 12, tolerance: 1.2, unit: percent}\n  - {quantity: delta 25%, size 8, value: 4, tolerance: 1, unit: percent}\n  - {quantity: delta 25%, size 9, value: 0, tolerance: 1, unit: percent}\n  criterion: Over all C(10, r) groups of the 10 participants with 6 Hz data, the percentage\n    whose max minus min individual inner-loop mean AUC is below delta (header, delta units).\n    Cells printed 0% for larger sizes at the same delta are included through the first zero\n    of each row. Reproduced when at least 24 of the 28 cells are within tolerance; partially\n    for 16 to 23. The counts from the rounded Table 2 means are shown as a variant.\n- id: table4-cbci-auc\n  statement: At 6 Hz the collaborative BCIs reach the median AUCs of Table 4 (0.84 to 0.98),\n    markedly higher than single-user BCIs; AUCs rise with group size and generally fall with\n    increasing dissimilarity threshold.\n  source: Results, Collaborative left vs right classification, paragraph 3; Table 4\n  quote: Comparing this table with the median AUCs obtained in single-user BCIs reported on Table 2\n    , it can be seen that AUCs are markedly higher for collaborative BCIs than for single-user\n    BCIs. Generally, performance of cBCIs decreases with increasing dissimilarity indices, but,\n    even when no participant selection is performed (i.e., δ = 100%), on average, cBCIs are\n    better than the corresponding single-user BCI.\n  depends_on:\n  - table2-participant-auc\n  - table3-accepted-groups\n  expected:\n@@T4@@\n  criterion: Per the Methods (Collaborative classification; Group-member selection), the\n    three cBCIs at 6 Hz for every accepted group, AUC on the outer test sets, the median as\n    read in the header. Readings for the LDA training data and the group trial split are in\n    the header. Reproduced when at least 90% of the 102 cells are within tolerance and every\n    delta 100% median exceeds the 6 Hz single-user test-set median; partially reproduced when\n    at least 60% of cells are within tolerance.\n- id: table4-selection-smaller-groups\n  statement: With group selection, smaller groups reach a given AUC; the smaller delta, the\n    smaller the group needed to reach, say, an AUC of 0.95.\n  source: Results, Collaborative left vs right classification, paragraph 3; Table 4\n  quote: For any particular level of performance one may want to achieve, say an AUC of 0.95, one\n    can see in the table the benefit of our group selection strategy, that is, the smaller δ the\n    smaller the group required to achieve the target level of performance.\n  depends_on:\n  - table4-cbci-auc\n  criterion: From the recomputed Table 4, for each method, the smallest group size whose median\n    AUC is at least 0.95, per delta. Reproduced when, for each method, that size at delta 10%\n    is smaller than at delta 100% (in Table 4, 5 against 7 for SC-cBCI, 4 against 6 for MC and\n    LDA), and the size never grows as delta falls among deltas where it exists.\n- id: decision-fusion-beats-signal-fusion\n  statement: The two decision-level cBCIs (MC-cBCI, LDA-cBCI) outperform the signal-level\n    SC-cBCI, which still outperforms single-user BCIs; LDA weighting further raises average\n    group performance over MC-cBCI.\n  source: Discussion, paragraphs 10 and 11; Tables 4 to 6\n  quote: As expected from previous literature [ 5 , 48 , 49 ], the latter outperformed the signal\n    fusion level. However, even the SC-cBCI method was capable of outperforming single-user BCIs.\n  depends_on:\n  - table4-cbci-auc\n  criterion: The paper reports no test. From the recomputed Tables 4 and 5, over the cells\n    present for all methods. Reproduced when the MC-cBCI and the LDA-cBCI medians are each\n    greater than or equal to the SC-cBCI median in at least 80% of the cells and greater in\n    at least half, and the SC-cBCI gains over the average member (Table 5) are all positive.\n    The LDA against MC comparison is reported; it is the paper's reading of the Discussion,\n    not part of the outcome.\n- id: table5-gain-over-average\n  statement: At 6 Hz every cBCI type, at every delta and group size, outperforms the average\n    member of the group (Table 5, +3.9% to +26.4%), significantly in every cell.\n  source: Results, Comparison of the cBCI with the average group member, paragraphs 1 and 2;\n    Table 5\n  quote: All values in the table are positive, indicating that, irrespective of the\n    dissimilarity-index threshold δ and stimulation frequency, cBCIs produce better AUCs than the\n    unintelligent system that randomly picks the responses of an individual in a group. These\n    improvements are statistically significant at a presentation rate of 6 Hz for all values of δ\n    and all types of cBCIs.\n  statistics:\n  - test: two-sample one-sided Kolmogorov-Smirnov test, group AUCs against the mean AUC of the\n      group's members\n    p: 0.05\n    p_relation: \"<\"\n    corrected: Bonferroni\n  depends_on:\n  - table4-cbci-auc\n  expected:\n@@T5@@\n  criterion: Per cell, the change of each accepted group's outer-test AUC over the mean of its\n    members' outer-test AUCs; the median, the percent units and the Bonferroni family as read\n    in the header. Reproduced when at least 90% of the 102 cells are within tolerance, all\n    are positive, and all are significant by the one-sided two-sample Kolmogorov-Smirnov test\n    after Bonferroni; partially reproduced when all are positive and significant but fewer\n    cells are within tolerance.\n- id: table6-gain-over-best\n  statement: At 6 Hz the cBCIs outperform the best member of the group in virtually all cells\n    (Table 6, -0.8% to +10.1%), mostly significantly, and the gain is larger the smaller delta.\n  source: Results, Comparison of the cBCI with the best member of the group, paragraphs 1 and 2;\n    Table 6\n  quote: In virtually all cases, all types of collaborative BCIs outperform the best performer of\n    the corresponding group. ... In this case, however, we see a dependency of performance on δ ,\n    with the smaller the δ , the bigger the gain of a cBCI over the reference system.\n  statistics:\n  - test: two-sample one-sided Kolmogorov-Smirnov test, group AUCs against the maximum AUC of the\n      group's members\n    p: 0.05\n    p_relation: \"<\"\n    corrected: Bonferroni\n    n: most cells of Table 6; the bold marks are lost in the text read\n  depends_on:\n  - table4-cbci-auc\n  expected:\n@@T6@@\n  criterion: As table5-gain-over-average, with the maximum member AUC as reference. Reproduced\n    when at least 90% of the 102 cells are within tolerance, at least 90% are positive, more\n    than half are significant (the bold cells are not known), and, for each method and group\n    size of 2 to 5, the gain at delta 5% or 10% exceeds the gain at delta 100%. Partially\n    reproduced when the delta dependency holds but fewer cells are within tolerance.\n- id: other-rates-similar\n  statement: Gains of the cBCIs over the average and the best member at 5 and 10 Hz are close to\n    those at 6 Hz in size and pattern.\n  source: Results, Comparison of the cBCI with the average group member, paragraph 3, and with\n    the best member of the group, paragraph 3\n  quote: Similar results were obtained for the presentation rates of 5 and 10 Hz, with gains and\n    pattern of behaviour very close to those reported in Table 5 .\n  depends_on:\n  - table5-gain-over-average\n  - table6-gain-over-best\n  criterion: Tables 5 and 6 recomputed at 5 and 10 Hz (10 participants each). Group selection\n    at these rates uses the same deltas. Reproduced when at each rate all Table 5 cells are\n    positive, at least 80% of Table 6 cells are positive, and the Table 6 delta dependency of\n    table6-gain-over-best holds; partially reproduced when this holds at one rate.\n- id: fig6-gain-tracks-similarity\n  statement: Across all rates, the MC-cBCI gain over the best member is larger for groups whose\n    members have similar AUCs (low SD) and is relatively independent of the group's mean AUC.\n  source: Results, Comparison of the cBCI with the best member of the group, paragraph 4; Fig 6\n  quote: The figures show quite clearly that improvements in performance tend to be associated\n    with higher similarity between the participants’ AUCs, and that they are relatively\n    independent of the mean AUC of the group.\n  depends_on:\n  - table6-gain-over-best\n  criterion: For every group of sizes 2, 4, 6 and 8 at the three rates, the MC-cBCI change in\n    AUC over its best member, against the mean and SD of the members' AUCs (Fig 6 legend).\n    The AUCs for mean and SD are read as (a) the inner-loop AUCs used for selection or (b)\n    the outer-test AUCs. The paper shows a surface and no test; per group size, the Spearman\n    correlation of gain with SD and with mean. Reproduced when, under one reading, the gain\n    correlates negatively with SD at p < 0.05 for all four sizes and the absolute correlation\n    with SD exceeds that with the mean; partially reproduced for two or three sizes.\n- id: fig7-model-similar-gain\n  statement: A Gaussian model of averaged classifier scores predicts gains over the best member\n    when members are similar, larger the more similar, matching to a large degree the\n    experimental surfaces of Fig 6.\n  source: Results, Theoretical analysis, paragraphs 6 and 8; Fig 7\n  quote: The general trend using the proposed model is that there are gains (with respect to the\n    AUC of the better participant) when the participants are similar (i.e., at the bottom of the\n    figure), with the higher the similarity, the higher the gain.\n  depends_on:\n  - fig6-gain-tracks-similarity\n  criterion: The model of the Theoretical analysis section, scores N(mu_c, sigma_i^2) with\n    |mu_L - mu_R| = 1, sigma_i in [0.3, 4] (Fig 7 legend), the group score the mean of the\n    members' scores, so sigma_R^2 = sum of sigma_i^2 over r^2, and AUC = Phi(1 / (sqrt(2)\n    sigma)). The members' sigma_i are sampled on a grid over [0.3, 4] for sizes 2, 4, 6, 8.\n    The equations are missing from the text read; this form follows from the prose (means\n    equal across participants, equal class SDs, convolution of Gaussians). Reproduced when\n    the predicted gain over the best member is positive for groups of identical sigma, is\n    larger for lower SD of member AUCs at a fixed mean, and the Spearman correlation between\n    the model's and the data's gains over the groups of fig6-gain-tracks-similarity is\n    positive at p < 0.05 for size 2. The sigma_i range estimated from the 6 Hz SVM scores,\n    scaled so the class means differ by 1, is reported.\n- id: table7-snn-localisation\n  statement: Single-user neural networks predict the horizontal target position with low mean\n    correlations (0.19, 0.26, 0.19) and slopes (0.10, 0.15, 0.11) at 5, 6 and 10 Hz.\n  source: Results, Prediction of the analogue position of targets, paragraphs 1 and 2; Table 7\n  quote: Table 7 shows, for each presentation rate, the average Pearson’s correlation coefficient\n    between the real and the predicted x-coordinate of the targets, across all participants, as\n    well as the mean slope of a regression line fitted across the predictions.\n  expected:\n  - {quantity: mean correlation, 5 Hz, value: 0.19, tolerance: 0.12, unit: Pearson r}\n  - {quantity: mean correlation, 6 Hz, value: 0.26, tolerance: 0.13, unit: Pearson r}\n  - {quantity: mean correlation, 10 Hz, value: 0.19, tolerance: 0.12, unit: Pearson r}\n  - {quantity: mean slope, 5 Hz, value: 0.10, tolerance: 0.07, unit: slope}\n  - {quantity: mean slope, 6 Hz, value: 0.15, tolerance: 0.09, unit: slope}\n  - {quantity: mean slope, 10 Hz, value: 0.11, tolerance: 0.07, unit: slope}\n  criterion: Per the Methods (Collaborative target localisation), one network per participant\n    on the 56 features, lateral targets for training, hidden size and activation chosen on\n    the training set; the target is the centroid x coordinate. Predictions on the outer test\n    sets of the 10 splits pooled per participant; the slope is that of predicted on real x.\n    The targets entering the measures are read as in the header. Reproduced when, under one\n    reading, all six values are within tolerance and 6 Hz has the highest mean correlation.\n- id: snn-best-participant\n  statement: The best single-user localisation is participant 3 at 6 Hz, with correlation 0.43\n    and slope 0.28, the highest slope of all participants and rates.\n  source: Results, Prediction of the analogue position of targets, paragraph 2; Fig 8\n  quote: The highest, ρ = 0.43, was recorded by participant 3 at a presentation rate of 6 Hz,\n    together with a regression slope β = 0.28 (the highest slope across all individuals and\n    presentation rates).\n  depends_on:\n  - table7-snn-localisation\n  expected:\n  - {quantity: correlation, participant 3, 6 Hz, value: 0.43, tolerance: 0.043, unit: Pearson r}\n  - {quantity: slope, participant 3, 6 Hz, value: 0.28, tolerance: 0.028, unit: slope}\n  criterion: Reproduced when participant 3 at 6 Hz has both the highest correlation and the\n    highest slope of all participant and rate pairs and both values are within tolerance;\n    partially reproduced when the values are within tolerance but another pair is higher.\n- id: table8-cnn-correlation\n  statement: Collaborative localisation raises the correlation between real and predicted x with\n    group size (0.44 for pairs to 0.68 for 9 at 6 Hz); values are highest at 6 Hz and lowest at\n    10 Hz.\n  source: Results, Prediction of the analogue position of targets, paragraph 3; Table 8\n  quote: In general, both the correlations and the regression slopes increase with group size.\n    Moreover, as in the single-user case reported in Table 7 , mean values are recorded at 6 Hz,\n    and then decrease for the higher presentation rate of 10 Hz\n  depends_on:\n  - table7-snn-localisation\n  expected:\n@@T8@@\n  criterion: For every group of each size, the members' network outputs combined by a linear\n    (LDA) regressor, per the Methods; the mean and SD over groups of the correlation. Readings\n    for the regressor's training data and the targets used are in the header. Reproduced\n    when at least 20 of the 24 values are within tolerance, the mean correlation increases\n    with size at each rate, and at each size 6 Hz is highest and 10 Hz lowest.\n- id: table9-cnn-slope\n  statement: The regression slope of collaborative localisation increases with group size\n    (0.42 to 0.49 at 6 Hz) and is highest at 6 Hz.\n  source: Results, Prediction of the analogue position of targets, paragraph 3; Table 9\n  quote: Similarly, the average regression slopes are reported in Table 9 . In general, both the\n    correlations and the regression slopes increase with group size.\n  depends_on:\n  - table8-cnn-correlation\n  expected:\n@@T9@@\n  criterion: As table8-cnn-correlation, for the slope of predicted on real x. Reproduced when\n    at least 20 of the 24 values are within tolerance, the slope at size 9 exceeds that at\n    size 2 at every rate, and at each size 6 Hz is highest.\n- id: table10-slope-correlation-ratio\n  statement: The ratio of mean slope to mean correlation is about 0.5 for single users and\n    higher for groups, falling with group size (0.95 to 0.72 at 6 Hz), highest at 6 Hz.\n  source: Results, Prediction of the analogue position of targets, paragraph 4; Table 10;\n    Discussion, paragraphs 17 and 18\n  quote: In the collaborative case, interestingly, this ratio decreases with increasing group\n    sizes, revealing that the standard deviation of the outputs decreases (with respect to the\n    constant standard deviation of the inputs), as reported in Table 10 , although it remains\n    much higher than in the single-user case.\n  depends_on:\n  - table8-cnn-correlation\n  - table9-cnn-slope\n  expected:\n@@T10@@\n  criterion: The ratio of the recomputed Table 9 mean to the Table 8 mean, and for single users\n    of the Table 7 means. Reproduced when at least 20 of the 24 values are within tolerance,\n    the ratio falls from size 2 to size 9 at each rate, and the single-user ratios lie between\n    0.4 and 0.65 (about 0.5, as the Discussion says; Table 7 gives 0.53 to 0.58).\n- id: fig9-best-group\n  statement: The best localising group, of size 7 at 6 Hz, reaches a correlation of 0.72, the\n    highest of all results, with a slope of 0.58.\n  source: Results, Prediction of the analogue position of targets, paragraph 5; Fig 9\n  quote: Fig 9 shows the predicted vs real coordinate of all target images in the test set of for\n    one group of size 7 at a presentation rate of 6 Hz with a correlation coefficient of 0.72 (the\n    highest obtained throughout all results) and a slope of 0.58.\n  depends_on:\n  - table8-cnn-correlation\n  expected:\n  - {quantity: highest group correlation, value: 0.72, tolerance: 0.072, unit: Pearson r}\n  - {quantity: slope of that group, value: 0.58, tolerance: 0.058, unit: slope}\n  criterion: The maximum correlation over all groups, sizes and rates of table8-cnn-correlation,\n    and that group's slope. Reproduced when both are within tolerance and the best group is\n    of size 7 at 6 Hz; partially reproduced when the values are within tolerance but the best\n    group is of another size or rate.\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent**

Flow mappings with commas in the quantity would break YAML; converting them to block style and inserting the generated blocks.

**Agent calls Bash**

```bash
python - <<'EOF'
import re,os
p='claims/matran-fernandez-2017.yaml'; s=open(p).read()
T=os.environ['TMPDIR']+'/mf/'
for k in ['T4','T5','T6','T8','T9','T10']:
    s=s.replace(f'@@{k}@@\n', open(T+k.lower()).read())
def conv(m):
    ind,q,v,t,u=m.groups()
    return f"{ind}- quantity: {q}\n{ind}  value: {v}\n{ind}  tolerance: {t}\n{ind}  unit: {u}"
s=re.sub(r'^( *)- \{quantity: (.*?), value: (\S+), tolerance: (\S+), unit: (.*?)\}$',conv,s,flags=re.M)
open(p,'w').write(s)
EOF
grep -c "{quantity" claims/matran-fernandez-2017.yaml; python -c "
import yaml;d=yaml.safe_load(open('claims/matran-fernandez-2017.yaml'))
c=d['claims'];print(len(c),sum('quote' in x for x in c),sum('statistics' in x for x in c),sum('criterion' in x for x in c),sum(len(x.get('expected',[])) for x in c))"
grep -nE "^[^#]*[^\"']: .*: " claims/matran-fernandez-2017.yaml | grep -v "^\S*- quantity\|quantity: \|value: \|test: \|about: " | head; python tools/claims_check.py claims/matran-fernandez-2017.yaml paper/10.1371-journal.pone.0178498.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python -c "
import yaml
d=yaml.safe_load(open('claims/matran-fernandez-2017.yaml'))
def walk(o,path=''):
    if isinstance(o,dict):
        for k,v in o.items(): walk(v,path+'/'+str(k))
    elif isinstance(o,list):
        for i,v in enumerate(o): walk(v,path+f'[{i}]')
    elif isinstance(o,str) and (': ' in o or '—' in o or 'rather' in o): print(path,o[:80])
walk(d)"; grep -n "—\|rather" claims/matran-fernandez-2017.yaml | grep -v "quote\|^ *[a-z].*—" | head
```

```
/claims[5]/quote Indeed, p = 0.27 for a one-sided Mann-Whitney U test comparing peak amplitudes o
249:    targets that are separated by less than 300 ms—i.e. those labelled as “2–3” in Fig 5 —vs the
```

**Agent**

The only em dash is inside a verbatim quote; I'll cut it with "..." to keep the prose rule.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/matran-fernandez-2017.yaml",
 "old_string": "    targets that are separated by less than 300 ms—i.e. those labelled as “2–3” in Fig 5 —vs the\n    rest, for all samples in the interval 264–307 ms.",
 "new_string": "    targets that are separated by less than 300 ms ... vs the rest, for all samples in the\n    interval 264–307 ms."
}
```

```
The file claims/matran-fernandez-2017.yaml has been updated successfully.
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/matran-fernandez-2017.yaml paper/10.1371-journal.pone.0178498.txt; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/matran-fernandez-2017.yaml`. The quote checker passes it: 26 claims, 26 quotes, 0 problems. Nothing is committed.

**Text read:** the version of record, open access, from Europe PMC (PMC5451058), in `paper/10.1371-journal.pone.0178498.txt`. It has the full main text, Methods, Tables 1 to 10 and the figure legends. The paper has no supplement and links no code. There was no PDF, so I did not see Figures 4 to 9.

**Counts:**
- **Claims:** 26, all with quotes.
- **Statistics:** 5 claims have them, 8 values in all.
- **Criteria:** all 26 claims have one.
- **Expected values:** 470. Most are the full cell sets of Tables 2 to 10.
- **Tolerances:** the stated SD where a table gives one, otherwise 10% of the value. Table 6 values near zero get at least 0.5 percentage points, and the 0% cells of Table 3 get 1 point; the file gives the reasons.

**Details the paper leaves open, and the readings named:**
- **Which epochs the ERP and Fig 5 use:** (a) the training set of one outer split, or (b) all lateral-target epochs.
- **What the N2pc peak-amplitude test compares:** (a) per epoch, the value at the grand-average peak latency; (b) per epoch, the minimum in 200 to 400 ms; (c) one peak per participant.
- **A misprint:** the text gives "p = 6.7e-8 for 5 vs 6 Hz", then says 5 and 6 Hz do not differ. Readings: (a) a misprint for 6 vs 10 Hz; (b) as printed.
- **Window for the latency peak:** (a) 200 to 400 ms, the paper's N2pc window; (b) 170 to 300 ms, the range the Introduction cites.
- **Fig 5 test, "for all samples in the interval":** (a) all sample values pooled; (b) one value per epoch.
- **Table 2 "two-sided paired Mann-Whitney U" test:** (a) Wilcoxon signed-rank; (b) Mann-Whitney U. The outer-loop value per participant is either the mean or the median over the 10 test sets.
- **Unnamed test of differences between rates:** Kruskal-Wallis, pairwise Mann-Whitney, or pairwise Wilcoxon signed-rank, Bonferroni over three pairs for the pairwise tests.
- **Units of delta:** absolute AUC difference or relative. The absolute reading reproduces Table 3's 15% and 1% from Table 2's rounded means, so it is the main reading.
- **Training data for the LDA combiners (LDA-cBCI and the cNN-BCI regressor):** outer-split training outputs or inner cross-validated outputs.
- **How the trial split is drawn for a group:** one split of the trials common to all members, or each member's own split.
- **The median in Tables 4 to 6:** over groups and splits pooled, or over groups' mean values.
- **Percent units in Tables 5 and 6:** absolute or relative change.
- **The Bonferroni family for the Kolmogorov-Smirnov tests:** the whole table, one method, or one row.
- **Targets in the correlation and slope (Tables 7 to 10):** lateral only, or all targets.
- **Which AUCs are on the Fig 6 axes:** inner-loop or outer-test.
- **Measures fixed here because the paper reports no test:** Spearman correlation for the Fig 6 surface, and the per-rate versus pooled reading of "top quartile".
- **Implementation settings not given:** the SVM C grid and the neural network training. A standard choice is made and the outcome rests on it.

**Missing from the paper:**
- The bold significance marks in Tables 5 and 6 are lost in the flattened text, and no PDF was supplied to recover them. For Table 6 the paper's prose only says "most" cells are significant, so that criterion uses "more than half".
- The equations in the Group-member selection and Theoretical analysis sections are missing from the text. I rebuilt the model in the Fig 7 claim from the prose and the legend, and the criterion says so.

## End of run

19 turns, 5 minutes, $1.48 at API prices, result: success.
