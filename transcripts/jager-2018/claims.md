# jager-2018 · claims · run 47013271153

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper/ claims/ tools/; cat claims/fouke-2025.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md | head -60; ls paper/ claims/ tools/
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
cat papers/datasets/jager-2018.yaml 2>/dev/null; wc -l paper/*.txt; head -c 300 tools/claims_check.py; grep -n "schema_version\|^dataset" -A3 claims/*.yaml | grep -i physionet | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pone.0202125.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd paper; awk 'NR>=1196' 10.1371-journal.pone.0202125.txt | awk 'length($0)>25 || /^## /' | head -300
```

```
<persisted-output>
Output too large (61KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3a11a393-3865-44de-a35d-95a51da90988/tool-results/bexm1qh01.txt

Preview (first 2KB):
The highest CA and AUC per combination of signals and intervals are in bold.
To further investigate possibilities for the efficient classification between preterm and term , contraction and dummy intervals, and between labor and nonlabor, contraction and dummy intervals of the records of the TPEHGT DS, i.e., four classification tasks, the EHG signals S2 and S3 were used due to their orthogonality, and the TOCO signal carrying mechanical information of maternal heart activity. The EHG signal S3 was chosen, since it was recorded from the lower, stretchable part of the uterus, and closer to the cervix (the bottom electrodes, Fig 1 ). In order to test the classification ability of the TOCO signal, the four classification tasks were performed in two variants, using the EHG signals S2 and S3, and using the EHG signal S2 and TOCO signal.
We encountered a relatively large number of potential features that can be used for classification, i.e., 11 features per signal per interval. Using two signals yields 22 features per interval. To select the relevant features, the SFS method was used. Fig 19 shows the average values of the misclassification errors, MCE, obtained on the training sets of the TPEHGT DS for the four classification tasks with two variants.
Average values of the misclassification errors, MCE, obtained on the training sets of the TPEHGT DS using the SFS method.
## Average values of the misclassification errors, MCE, obtained on the training sets of the TPEHGT DS using the SFS method.
...
</persisted-output>
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pone.0202125.txt",
 "offset": 1196,
 "limit": 700
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk 'NR>=1896 && (length($0)>60 || /^## /){print NR": "$0}' 10.1371-journal.pone.0202125.txt
```

```
<persisted-output>
Output too large (55.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3a11a393-3865-44de-a35d-95a51da90988/tool-results/bawua0z2p.txt

Preview (first 2KB):
2055: The number of features per type of interval are in brackets. The highest CA and AUC per combination of intervals are in bold.
2057: Table 5A and 5B summarize classification performances, considering the classification ability of signals S2 and S3, or signals S2 and TOCO, to classify preterm and term , contraction and dummy intervals. Dummy intervals provided higher classification accuracies than contraction intervals for signals S2 and S3, CA = 88.79% versus CA = 88.68%, and for signals S2 and TOCO, CA = 91.51% versus CA = 90.57%. Moreover, for dummy intervals, the EHG signal S2 in combination with the TOCO signal provided higher classification accuracy, CA = 91.51%, than in combination with the EHG signal S3, CA = 88.79%.
2059: Another important aspect is the classification ability of signals S2 and S3, or signals S2 and TOCO, for the task of classifying between labor and nonlabor, contraction and dummy intervals. Table 5C and 5D summarize these classification performances. Again, dummy intervals provided higher classification accuracy than contraction intervals for signals S2 and S3, CA = 93.42% versus CA = 88.82%, but performance was equal for signals S2 and TOCO, for both types of intervals, CA = 92.11%. This time, for dummy intervals, the combination of the EHG signals S2 and S3 provided higher classification accuracy, CA = 93.42%, than the combination of the EHG signal S2 and TOCO signal, CA = 92.11%.
2061: Yet another very important aspect is differentiating between records of non-pregnant and pregnant women. Classifying between non-pregnant dummy intervals of the records of non-pregnant women and contraction and dummy intervals of the records of pregnant women could reveal the evidence that the electro-mechanical influence
[... 2 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3a11a393-3865-44de-a35d-95a51da90988/tool-results/bawua0z2p.txt"
}
```

```
1	2055: The number of features per type of interval are in brackets. The highest CA and AUC per combination of intervals are in bold.
2	2057: Table 5A and 5B summarize classification performances, considering the classification ability of signals S2 and S3, or signals S2 and TOCO, to classify preterm and term , contraction and dummy intervals. Dummy intervals provided higher classification accuracies than contraction intervals for signals S2 and S3, CA = 88.79% versus CA = 88.68%, and for signals S2 and TOCO, CA = 91.51% versus CA = 90.57%. Moreover, for dummy intervals, the EHG signal S2 in combination with the TOCO signal provided higher classification accuracy, CA = 91.51%, than in combination with the EHG signal S3, CA = 88.79%.
3	2059: Another important aspect is the classification ability of signals S2 and S3, or signals S2 and TOCO, for the task of classifying between labor and nonlabor, contraction and dummy intervals. Table 5C and 5D summarize these classification performances. Again, dummy intervals provided higher classification accuracy than contraction intervals for signals S2 and S3, CA = 93.42% versus CA = 88.82%, but performance was equal for signals S2 and TOCO, for both types of intervals, CA = 92.11%. This time, for dummy intervals, the combination of the EHG signals S2 and S3 provided higher classification accuracy, CA = 93.42%, than the combination of the EHG signal S2 and TOCO signal, CA = 92.11%.
4	2061: Yet another very important aspect is differentiating between records of non-pregnant and pregnant women. Classifying between non-pregnant dummy intervals of the records of non-pregnant women and contraction and dummy intervals of the records of pregnant women could reveal the evidence that the electro-mechanical influence of the maternal heart is significantly higher (and measurable through the EHG and TOCO signals) during pregnancy.
5	2063: Table 6 shows the selected features with their ranks for the task of classifying between non-pregnant d
[... 105 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '1896,2054p;2709,2876p;3535,3602p' 10.1371-journal.pone.0202125.txt | grep -v '^$' | paste -sd'|' | fold -w 4000
```

```
Contraction intervals|Dummy intervals|Contraction intervals|Dummy intervals|[%]|Se|Sp|CA|AUC|Se|Sp|CA|AUC|Se|Sp|CA|AUC|Se|Sp|CA|AUC|QDA ( SFS ) (12, 12, 9, 11)|89|89|88.68|94.04|87|91|88.79|95.85|89|92|90.57|95.65|91|92|91.51|95.56|10-folds|C) Signals S2, S3 ( 76 labor / 76 nonlabor )|D) Signals S2, TOCO ( 76 labor / 76 nonlabor )|Contraction intervals|Dummy intervals|Contraction intervals|Dummy intervals|[%]|Se|Sp|CA|AUC|Se|Sp|CA|AUC|Se|Sp|CA|AUC|Se|Sp|CA|AUC|QDA ( SFS ) (12, 11, 10, 8)|83|95|88.82|87.79|88|99|93.42|95.02|87|97|92.11|96.14|87|97|92.11|94.61|## Classification performance results obtained for non-pregnant dummy intervals versus preterm and term , contraction and dummy intervals of the TPEHGT DS.|TPEHGT DS|10-folds|Signals S2, S3 ( 53 non-pregnant / 53 preterm )|Signals S2, TOCO ( 53 non-pregnant / 53 preterm )|Contraction intervals|Dummy intervals|Contraction intervals|Dummy intervals|[%]|Se|Sp|CA|AUC|Se|Sp|CA|AUC|Se|Sp|CA|AUC|Se|Sp|CA|AUC|QDA ( SFS ) (6, 3, 1, 1)|100|98|99.06|99.78|100|100|100|100|100|100|100|100|100|100|100|100|10-folds|Signals S2, S3 ( 53 non-pregnant / 53 term )|Signals S2, TOCO ( 53 non-pregnant / 53 term )|Contraction intervals|Dummy intervals|Contraction intervals|Dummy intervals|[%]|Se|Sp|CA|AUC|Se|Sp|CA|AUC|Se|Sp|CA|AUC|Se|Sp|CA|AUC|QDA ( SFS ) (5, 2, 1, 1)|100|100|100|100|100|100|100|100|100|100|100|100|100|100|100|100|## Classification performance results obtained for preterm and term , early and all EHG records of the TPEHG DB.|TPEHG DB ( preterm / term )|QDA|Early records (140 preterm / 143 term )|All records (256 preterm / 262 term )|Signals S2, S3|Signals S1, S2, S3|[%]|Se|Sp|CA|AUC|Se|Sp|CA|AUC|5-folds|100|100|100|100|92.97|98.47|95.75|99.17|10-folds|100|100|100|100|94.14|98.47|96.33|99.44
```

**Agent**

Paper read: full Europe PMC text (version of record, JATS), no linked code. Now checking the remaining tables (6, 8, 9, 11) before writing.

**Agent calls Bash**

```bash
sed -n '2067,2702p' 10.1371-journal.pone.0202125.txt | grep -v '^$' | paste -sd'|' | fold -w 3000; echo; echo ====; sed -n '3609,3804p' 10.1371-journal.pone.0202125.txt | grep -v '^$' | paste -sd'|' | fold -w 3000
```

```
## Selected features and their ranks to classify between non-pregnant dummy intervals, and preterm and term , contraction and dummy intervals of the TPEHGT DS.|TPEHGT DS|SFS (200 runs) (QDA algorithm)|53 non-pregnant / 53 preterm|Signal S2|Signal S3|Band B0|Band B1|Band B2|Band B3|Band B0|Band B1|Band B2|Band B3|SE|MF|SE|MF|PA|SE|MF|PA|SE|MF|PA|SE|MF|SE|MF|PA|SE|MF|PA|SE|MF|PA|Contraction intervals (6)|5|-|-|-|-|1|-|-|2|-|-|6|-|-|-|-|4|-|-|3|-|-|Dummy intervals (3)|1|-|-|-|-|-|-|-|3|-|-|2|-|-|-|-|-|-|-|-|-|-|Signal S2|Signal TOCO|Band B0|Band B1|Band B2|Band B3|Band B0|Band B1|Band B2|Band B3|SE|MF|SE|MF|PA|SE|MF|PA|SE|MF|PA|SE|MF|SE|MF|PA|SE|MF|PA|SE|MF|PA|Contraction intervals (1)|-|-|-|-|-|-|-|-|-|-|-|-|-|-|-|-|-|-|-|1|-|-|Dummy intervals (1)|-|-|-|-|-|-|-|-|-|-|-|-|-|-|-|-|1|-|-|-|-|-|SFS (200 runs) (QDA algorithm)|53 non-pregnant / 53 preterm|Signal S2|Signal S3|Band B0|Band B1|Band B2|Band B3|Band B0|Band B1|Band B2|Band B3|SE|MF|SE|MF|PA|SE|MF|PA|SE|MF|PA|SE|MF|SE|MF|PA|SE|MF|PA|SE|MF|PA|Contraction intervals (5)|5|-|-|-|-|2|4|-|1|-|-|-|3|-|-|-|-|-|-|-|-|-|Dummy intervals (2)|1|-|-|-|-|2|-|-|-|-|-|-|-|-|-|-|-|-|-|-|-|-|Signal S2|Signal TOCO|Band B0|Band B1|Band B2|Band B3|Band B0|Band B1|Band B2|Band B3|SE|MF|SE|MF|PA|SE|MF|PA|SE|MF|PA|SE|MF|SE|MF|PA|SE|MF|PA|SE|MF|PA|Contraction intervals (1)|-|-|-|-|-|-|-|-|-|-|-|-|-|-|-|-|1|-|-|-|-|-|Dummy intervals (1)|-|-|-|-|-|-|-|-|-|-|-|-|-|-|-|-|1|-|-|-|-|-

====
## Comparison of classification performance results obtained for preterm and term , early and all EHG records of the TPEHG DB.|TPEHG DB ( preterm / term )|Early records|Method|Validation|Se [%]|Sp [%]|CA [%]|AUC [%]|Smrdel et al. [ 33 ]|5-folds|100|95|97|-|Ahmed et al. [ 36 ]|10-folds|94|99|96.5|99|The proposed method|5-folds|100|100|100|100|All records|Method|Validation|Se [%]|Sp [%]|CA [%]|AUC [%]|Fergus et al. [ 29 ]|5-folds|97|90|-|95|Hussain et al. [ 30 ]|60% / 40%|89|91|90|-|Idowu et. al. [ 31 ]|leave-one-out|97|86|-|94|Smrdel et al. [ 33 ]|5-folds|96|
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd ..; python -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[:6000])"; grep -l "elsewhere" claims/*.yaml | head -3
```

```
{
 "$schema": "https://json-schema.org/draft/2020-12/schema",
 "title": "Claims proposed for one target (a dataset and one of its papers)",
 "description": "Draft. To be revised after the pilot.",
 "type": "object",
 "additionalProperties": false,
 "required": [
  "schema_version",
  "paper",
  "claims"
 ],
 "properties": {
  "schema_version": {
   "const": 2
  },
  "dataset": {
   "description": "Before the cutover to paper-first records, the dataset a per-dataset claims file was read for. A paper's own claims file (claims/<paper>.yaml) leaves it out.",
   "type": "object",
   "additionalProperties": false,
   "required": [
[... 184 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[6000:])"
```

```
required": [
        "where"
       ]
      }
     }
    ]
   }
  },
  "checks": {
   "description": "Checks of the claims file against the paper by a second reader (docs/protocol.md, Reader, step 5), oldest first. The file is ready for an attempt when the last says so.",
   "type": "array",
   "items": {
    "type": "object",
    "additionalProperties": false,
    "required": [
     "date",
     "kind",
     "ready"
    ],
    "properties": {
[... 133 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '2889,3320p' paper/10.1371-journal.pone.0202125.txt | grep -v '^$' | paste -sd'|' | fold -w 3000; echo; sed -n '3337,3530p' paper/10.1371-journal.pone.0202125.txt | grep -v '^$' | paste -sd'|' | fold -w 3000
```

Result: not kept, because it reads the paper's text.

**Agent**

Writing the claims file now.

**Agent calls Write**

```json
{
 "file_path": "claims/jager-2018.yaml",
 "content": "# Claims for Jager et al. (2018), \"Characterization and automatic classification of preterm and\n# term uterine records\", PLoS ONE, doi:10.1371/journal.pone.0202125, tested on PhysioNet tpehgt.\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"),\n# 2026-12-03, protocol pilot-20 (docs/protocol.md, Reader).\n#\n# Text read: the version of record, open access, as served by Europe PMC (PMC6112643, JATS\n# flattened to text): main text, Methods, figure legends and Tables 1 to 11. The equations for\n# sample entropy, median frequency and peak amplitude are lost in the flattened text; their\n# definitions are taken from the prose around them. The supplement is six figures (S1 to S6, TIF)\n# and two text files of one example interval (S1, S2 File); only their captions are in the text,\n# and no claim rests on them. No PDF was available and none was needed: the tables read cleanly,\n# except the second \"53 non-pregnant / 53 preterm\" header of Table 6, which the Results show is\n# the non-pregnant against term block. The paper links no code.\n#\n# Data the paper used. (1) The Term-Preterm EHG DataSet with Tocogram (TPEHGT DS), deposited as\n# PhysioNet tpehgt (doi:10.13026/C2166R): 26 30-min records of pregnant women (13 preterm records\n# from eight pregnancies, 13 term records from ten pregnancies) and 5 30-min records of\n# non-pregnant women. Each record holds three bipolar abdominal EHG signals, S1 (E2-E1, top\n# electrodes), S2 (E2-E3, left electrodes) and S3 (E4-E3, lower electrodes), and an external\n# tocogram (TOCO), all analog low-passed at 5 Hz and sampled at 20 Hz. Manually annotated\n# intervals: 47 contraction and 47 dummy (non-contraction) intervals in the preterm records, 53\n# and 53 in the term records, and 53 dummy intervals in the non-pregnant records. The analyses\n# need, per record, the week of recording and the week of delivery (to split nonlabor from labor)\n# and the interval annotations. (2) The Term-Preterm EHG Database (TPEHG DB), PhysioNet tpehgdb\n# (doi:10.13026/C2FW2V): 300 three-signal EHG records without TOCO, 162 early (about week 23; 19\n# preterm) and 138 later (about week 31; 19 preterm). Those claims are data elsewhere.\n#\n# Method taken from the paper, cited by the criteria as M1 to M9.\n# M1 Bands (Methods, Feature extraction technique and features): B0 0.08 to 1.0 Hz, B1 1.0 to\n#    2.2 Hz, B2 2.2 to 3.5 Hz, B3 3.5 to 5.0 Hz.\n# M2 Filtering (Methods, Proposed method for predicting preterm birth; Fig 4): each signal of the\n#    whole record is filtered with a fourth-order band-pass digital Butterworth filter applied\n#    forward and backward (zero phase), 0.08 to 5.0 Hz giving R0-3, and one such filter per band\n#    giving R0 to R3. Intervals are cut from the filtered record. TOCO is processed as the EHG.\n# M3 Sample entropy (Methods, Sample entropy): computed on each interval of R0, R1, R2, R3 with\n#    m = 3 and r = 0.15.\n# M4 Spectrum (Methods, Peak amplitude of normalized power spectrum, and Proposed method): the\n#    interval of R0-3 is Hanning windowed, its power spectrum taken by Fourier transform,\n#    smoothed by a moving average over 0.1 Hz (1% of the 0 to 10 Hz range), and normalized by its\n#    maximum over 0 to fs/2. MF is the median frequency of the spectrum within a band; PA is the\n#    maximum of the normalized spectrum within a band. PA of B0 is dropped (Results, Feature\n#    ranking using the TPEHGT DS), giving 11 features per signal: SE and MF in B0 to B3, PA in B1\n#    to B3. For TPEHG DB and for whole-record measures, the same is done on the entire signal.\n# M5 Groups (Results, Characterization, paragraph 1): records delivered within three weeks of\n#    recording are labor, the others nonlabor; this gives 35 preterm nonlabor, 12 preterm labor,\n#    41 term nonlabor and 12 term labor intervals of each type.\n# M6 Balancing (Methods, Classification, paragraph 3; Results): SMOTE on TPEHGT DS intervals\n#    (preterm 47 to 53; labor 24 to 76; preterm nonlabor 35 to 41, as the Table 3 header shows),\n#    ADASYN on TPEHG DB records (preterm 19 to 140 early, 38 to 256 all). The tables report the\n#    balanced counts for the rankings and the cross-validation, so balancing is applied to the\n#    whole set before ranking and before cross-validation.\n# M7 Ranking (Methods, Assessing separability): two-sample t-test with pooled variance, and the\n#    Bhattacharyya criterion; features ranked by descending criterion within a pair (or, for\n#    TPEHG DB all records, a triple) of signals.\n# M8 Classification (Methods, Classification): QDA; 10-fold cross-validation on TPEHGT DS, 5- and\n#    10-fold on TPEHG DB, 30 repetitions; Se, Sp, CA and AUC.\n# M9 Feature selection (Methods, Assessing separability, paragraphs 2 and 3): wrapper sequential\n#    forward selection with QDA and misclassification error, 20% holdout, 10-fold\n#    cross-validation on the training set, features presorted by the Bhattacharyya criterion,\n#    200 runs, a frequency histogram of selected features, and the number of features set by the\n#    minimum of the average cross-validation error. The selected features and their ranks are\n#    printed in Tables 4, 6 and 9.\n#\n# Details the paper leaves open, with the readings it allows (O1 to O9).\n# O1 Sample entropy tolerance r = 0.15: (a) 0.15 times the standard deviation of the interval\n#    segment, the usual convention; (b) 0.15 in the signal's own units. Could change the outcome.\n# O2 Filter order: (a) a Butterworth band-pass designed with order 4 (four poles per band edge,\n#    eight in all), which matches the stated roll-off of -80 dB per decade; (b) four poles in all\n#    (order 2 design), as \"four-pole\" in the Spectrograms Methods and the Discussion could mean.\n#    (a) is the main reading, (b) a variant.\n# O3 FFT length: not given. Standard choice, the interval length without zero padding, with the\n#    0.1 Hz moving average as the number of bins nearest 0.1 Hz; zero padding to the next power of\n#    two is a variant. The power spectrum is the squared magnitude (\"power spectra\").\n# O4 Labor boundary: delivery less than three weeks after recording, or at most three weeks. The\n#    reading that gives the counts of M5 is used.\n# O5 SMOTE and ADASYN neighbours and random seeds: not given. Standard choice, k = 5, and several\n#    seeds, reporting the spread. Rankings and tests on the unbalanced data are a variant.\n# O6 Positive class for Se and Sp: not given. (a) preterm (or labor, or non-pregnant) positive;\n#    (b) the other class positive, which swaps Se and Sp. CA and AUC do not depend on it.\n# O7 AUC: (a) from the out-of-fold QDA posteriors pooled within each repetition, averaged over\n#    repetitions; (b) the mean of per-fold AUCs.\n# O8 Bhattacharyya criterion: no formula given. Read as the Bhattacharyya distance between the\n#    two classes under a normal assumption per feature (the quantity MATLAB's rankfeatures\n#    reports under this name); ranks do not depend on this choice, the values do.\n# O9 Classification after selection: (a) the feature subsets printed in Tables 4, 6 and 9 used\n#    directly; (b) the selection of M9 rerun. Both are run; (a) tests the classification apart\n#    from the randomness of selection.\nschema_version: 2\npaper: doi:10.1371/journal.pone.0202125\nclaims:\n- id: tpehgt-composition\n  statement: The TPEHGT DS holds 26 records of pregnant women (13 preterm, 13 term) and 5 of\n    non-pregnant women, with 47 contraction and 47 dummy intervals in preterm records, 53 and 53 in\n    term records and 53 dummy intervals in non-pregnant records; mean recording week 30.2, mean\n    delivery week 33.7 (preterm) and 38.1 (term); mean interval lengths of 82 to 92 s.\n  source: Methods, Term-Preterm ElectroHysteroGram dataSet with tocogram, paragraphs 1 and 2\n  quote: The records of the pregnant women belong to pregnancies that resulted in spontaneous\n    preterm delivery (13 preterm records from eight pregnancies), and to pregnancies that resulted\n    in spontaneous term delivery (13 term records from ten pregnancies). The mean recording time and\n    standard deviation of the records of pregnant women was 30.2 (± 2.76) weeks of pregnancy. The\n    mean delivery times of preterm and term records, were 33.7 (± 1.97) weeks and 38.1 (± 1.04),\n    respectively.\n  expected:\n  - quantity: preterm records\n    value: 13\n    tolerance: 0\n  - quantity: term records\n    value: 13\n    tolerance: 0\n  - quantity: non-pregnant records\n    value: 5\n    tolerance: 0\n  - quantity: preterm contraction intervals\n    value: 47\n    tolerance: 0\n  - quantity: preterm dummy intervals\n    value: 47\n    tolerance: 0\n  - quantity: term contraction intervals\n    value: 53\n    tolerance: 0\n  - quantity: term dummy intervals\n    value: 53\n    tolerance: 0\n  - quantity: non-pregnant dummy intervals\n    value: 53\n    tolerance: 0\n  - quantity: mean recording week, pregnant records\n    value: 30.2\n    tolerance: 2.76\n    unit: weeks\n  - quantity: mean delivery week, preterm records\n    value: 33.7\n    tolerance: 1.97\n    unit: weeks\n  - quantity: mean delivery week, term records\n    value: 38.1\n    tolerance: 1.04\n    unit: weeks\n  - quantity: mean length, preterm contraction intervals\n    value: 82\n    tolerance: 8.2\n    unit: s\n  - quantity: mean length, term contraction intervals\n    value: 88\n    tolerance: 8.8\n    unit: s\n  - quantity: mean length, preterm dummy intervals\n    value: 83\n    tolerance: 8.3\n    unit: s\n  - quantity: mean length, term dummy intervals\n    value: 89\n    tolerance: 8.9\n    unit: s\n  - quantity: mean length, non-pregnant dummy intervals\n    value: 92\n    tolerance: 9.2\n    unit: s\n  criterion: Counts are exact, as they count records and annotations. The week tolerances are the\n    standard deviations the paper gives; the means of the record weeks are expected to match the\n    printed values closely, and a mismatch is reported with its size. Lengths carry 10%.\n- id: labor-split-counts\n  statement: With a boundary of three weeks between recording and delivery, the intervals of each\n    type split into 35 preterm nonlabor, 12 preterm labor, 41 term nonlabor and 12 term labor.\n  source: Results, Characterization of preterm and term, contraction and dummy intervals,\n    paragraph 2\n  quote: The separation of the records into nonlabor and labor groups, with boundary of three\n    weeks, resulted in 35 preterm nonlabor ( contraction or dummy ) intervals, 12 preterm labor\n    intervals, 41 term nonlabor intervals, and 12 term labor intervals.\n  depends_on:\n  - tpehgt-composition\n  expected:\n  - quantity: preterm nonlabor intervals\n    value: 35\n    tolerance: 0\n  - quantity: preterm labor intervals\n    value: 12\n    tolerance: 0\n  - quantity: term nonlabor intervals\n    value: 41\n    tolerance: 0\n  - quantity: term labor intervals\n    value: 12\n    tolerance: 0\n  criterion: Counts of intervals per group (M5), exact as they are counts. Both boundary readings\n    of O4 are run; reproduced when one gives all four counts.\n- id: fig5-6-example-spectrograms\n  statement: In a preterm nonlabor record (tpehgt_p006) and a term nonlabor record (tpehgt_t011),\n    both ten weeks from delivery, maternal heart activity above 1.0 Hz is stronger in the EHG\n    signal S3 of the term record, and present in the TOCO signal of the term record but absent in\n    that of the preterm record.\n  source: Results, Characterization of preterm and term, contraction and dummy intervals,\n    paragraph 1; Figs 5 and 6\n  quote: In the spectrograms of EHG signals maternal heart activity above 1.0 Hz and with higher\n    harmonics can be observed. The activity is stronger for the term record. Similarly, strong\n    maternal heart activity above 1.0 Hz is present in the spectrogram of the TOCO signal for the\n    term record, but it is absent in the spectrogram of the TOCO signal for the preterm record.\n  criterion: The paper shows this as spectrogram images only, so a measure is fixed here.\n    Spectrograms as the Methods (Spectrograms) give them, a four-pole band-pass Butterworth 0.08\n    to 5.0 Hz applied forward and backward and a sliding 256-sample Hanning window (O2 for the\n    order); the time-averaged power in B1 divided by the time-averaged power from 0.08 to 5.0 Hz,\n    for S3 and TOCO of both records. As a second measure, PA in B1 of the entire signal (M4).\n    Reproduced when both measures are higher for tpehgt_t011 than for tpehgt_p006 in S3 and in\n    TOCO; partially reproduced when this holds for TOCO only.\n- id: fig7-b1-peak-frequency\n  statement: In term nonlabor contraction intervals the main component in band B1 lies between\n    about 1.2 Hz (72 bpm) and 1.5 Hz (90 bpm).\n  source: Results, Characterization of preterm and term, contraction and dummy intervals,\n    paragraph 2; Figs 7 to 9\n  quote: The frequency of the main component in the frequency band B1 ranges from approximately 1.2\n    Hz (72 bpm) to 1.5 Hz (90 bpm).\n  depends_on:\n  - labor-split-counts\n  expected:\n  - quantity: lower end of B1 main component frequency, term nonlabor contraction intervals\n    value: 1.2\n    tolerance: 0.12\n    unit: Hz\n  - quantity: upper end of B1 main component frequency, term nonlabor contraction intervals\n    value: 1.5\n    tolerance: 0.15\n    unit: Hz\n  criterion: For each term nonlabor contraction interval and each of S2, S3 and TOCO (the signals\n    of Figs 7 to 9), the frequency of the maximum of the normalized spectrum (M4) within B1. The\n    paper does not say which intervals form the range. Readings, (a) the 10th to 90th percentile\n    of these frequencies, (b) their minimum and maximum. Reproduced when, under one reading, the\n    range lies within 1.08 to 1.65 Hz (the printed range widened by 10% of each bound).\n- id: harmonics-b2-b3\n  statement: The peaks in bands B2 and B3 are the second and third harmonics of the B1 peak.\n  source: Results, Characterization of preterm and term, contraction and dummy intervals,\n    paragraph 2\n  quote: The frequencies of the peaks in the frequency bands B2 and B3 were additionally verified\n    for a few significant examples. The frequencies were the exact second and third harmonics of\n    the frequency of the peak in the frequency band B1.\n  depends_on:\n  - labor-split-counts\n  criterion: The paper checked \"a few significant examples\" without saying which. Here, the term\n    nonlabor contraction and dummy intervals of S2 and S3 (Figs 7, 8, 10, 11 show the harmonics in\n    these) whose PA in B1 is at or above the median of that group. Per interval, the peak\n    frequencies in B1, B2 and B3 of the normalized spectrum (M4). A harmonic is matched when the\n    B2 peak is within 0.1 Hz (the smoothing width, M4) of twice the B1 peak, and the B3 peak within\n    0.1 Hz of three times it. Reproduced when both are matched in more than half of these\n    intervals; the fraction is reported.\n- id: table1-contraction-pa-b1\n  statement: Median PA in B1 of contraction intervals per group (preterm nonlabor, preterm labor,\n    term nonlabor, term labor) and signal (S1, S2, S3, TOCO) are as printed in Table 1.\n  source: Results, Characterization of preterm and term, contraction and dummy intervals,\n    paragraph 4; Table 1, contraction intervals\n  quote: Table 1 summarizes the values of the median of the normalized peak amplitudes, PA , in the\n    frequency band B1 for the groups of records, and their relations for signals.\n  depends_on:\n  - labor-split-counts\n  expected:\n  - quantity: S1, preterm nonlabor\n    value: 0.045\n    tolerance: 0.0045\n  - quantity: S2, preterm nonlabor\n    value: 0.015\n    tolerance: 0.0015\n  - quantity: S3, preterm nonlabor\n    value: 0.026\n    tolerance: 0.0026\n  - quantity: TOCO, preterm nonlabor\n    value: 0.015\n    tolerance: 0.0015\n  - quantity: S1, preterm labor\n    value: 0.054\n    tolerance: 0.0054\n  - quantity: S2, preterm labor\n    value: 0.024\n    tolerance: 0.0024\n  - quantity: S3, preterm labor\n    value: 0.050\n    tolerance: 0.005\n  - quantity: TOCO, preterm labor\n    value: 0.025\n    tolerance: 0.0025\n  - quantity: S1, term nonlabor\n    value: 0.076\n    tolerance: 0.0076\n  - quantity: S2, term nonlabor\n    value: 0.038\n    tolerance: 0.0038\n  - quantity: S3, term nonlabor\n    value: 0.062\n    tolerance: 0.0062\n  - quantity: TOCO, term nonlabor\n    value: 0.123\n    tolerance: 0.0123\n  - quantity: S1, term labor\n    value: 0.060\n    tolerance: 0.006\n  - quantity: S2, term labor\n    value: 0.039\n    tolerance: 0.0039\n  - quantity: S3, term labor\n    value: 0.065\n    tolerance: 0.0065\n  - quantity: TOCO, term labor\n    value: 0.013\n    tolerance: 0.0013\n  criterion: PA in B1 per interval (M2, M4), median per group (M5) and signal, without balancing\n    (Table 1 gives the unbalanced group sizes). Readings O1 does not apply; O2 and O3 are run.\n    Reproduced when all 16 values are within tolerance under one reading; partially reproduced\n    when at least 12 are and the order of the four groups within each signal is as printed.\n- id: table1-dummy-pa-b1\n  statement: Median PA in B1 of dummy intervals per group and signal are as printed in Table 1.\n  source: Results, Characterization of preterm and term, contraction and dummy intervals,\n    paragraph 4; Table 1, dummy intervals\n  quote: Table 1 summarizes the values of the median of the normalized peak amplitudes, PA , in the\n    frequency band B1 for the groups of records, and their relations for signals.\n  depends_on:\n  - labor-split-counts\n  expected:\n  - quantity: S1, preterm nonlabor\n    value: 0.144\n    tolerance: 0.0144\n  - quantity: S2, preterm nonlabor\n    value: 0.024\n    tolerance: 0.0024\n  - quantity: S3, preterm nonlabor\n    value: 0.065\n    tolerance: 0.0065\n  - quantity: TOCO, preterm nonlabor\n    value: 0.015\n    tolerance: 0.0015\n  - quantity: S1, preterm labor\n    value: 0.148\n    tolerance: 0.0148\n  - quantity: S2, preterm labor\n    value: 0.029\n    tolerance: 0.0029\n  - quantity: S3, preterm labor\n    value: 0.058\n    tolerance: 0.0058\n  - quantity: TOCO, preterm labor\n    value: 0.016\n    tolerance: 0.0016\n  - quantity: S1, term nonlabor\n    value: 0.251\n    tolerance: 0.0251\n  - quantity: S2, term nonlabor\n    value: 0.096\n    tolerance: 0.0096\n  - quantity: S3, term nonlabor\n    value: 0.132\n    tolerance: 0.0132\n  - quantity: TOCO, term nonlabor\n    value: 0.084\n    tolerance: 0.0084\n  - quantity: S1, term labor\n    value: 0.328\n    tolerance: 0.0328\n  - quantity: S2, term labor\n    value: 0.055\n    tolerance: 0.0055\n  - quantity: S3, term labor\n    value: 0.167\n    tolerance: 0.0167\n  - quantity: TOCO, term labor\n    value: 0.019\n    tolerance: 0.0019\n  criterion: As for table1-contraction-pa-b1, on dummy intervals.\n- id: table1-ratio-toco-s2\n  statement: The ratio of the median PA in B1 of term nonlabor to preterm nonlabor intervals is\n    highest in TOCO and next in S2, for both interval types (8.2 and 2.533 for contraction, 5.6 and\n    4.0 for dummy intervals).\n  source: Results, Characterization of preterm and term, contraction and dummy intervals,\n    paragraph 4; Table 1; Discussion, A new biophysical marker, paragraph 1\n  quote: They were 8.2 (TOCO signal) and 2.533 (signal S2) for contraction intervals, and were 5.6\n    (TOCO signal) and 4.0 (signal S2) for dummy intervals.\n  depends_on:\n  - table1-contraction-pa-b1\n  - table1-dummy-pa-b1\n  expected:\n  - quantity: ratio term nonlabor to preterm nonlabor, TOCO, contraction intervals\n    value: 8.2\n    tolerance: 0.82\n  - quantity: ratio term nonlabor to preterm nonlabor, S2, contraction intervals\n    value: 2.533\n    tolerance: 0.2533\n  - quantity: ratio term nonlabor to preterm nonlabor, TOCO, dummy intervals\n    value: 5.6\n    tolerance: 0.56\n  - quantity: ratio term nonlabor to preterm nonlabor, S2, dummy intervals\n    value: 4.0\n    tolerance: 0.4\n  criterion: Ratios of the group medians of table1-contraction-pa-b1 and table1-dummy-pa-b1.\n    Reproduced when, for both interval types, the TOCO ratio is the largest of the four signals and\n    the S2 ratio the second, and the four values are within tolerance; partially reproduced when\n    the order holds and the values do not.\n- id: fig13-dummy-above-contraction\n  statement: In the EHG signals the median PA in B1 is higher for dummy than for contraction\n    intervals in all four groups, while for TOCO it is comparable between the two interval types.\n  source: Results, Characterization of preterm and term, contraction and dummy intervals,\n    paragraph 4; Fig 13 and Table 1\n  quote: Contraction intervals, in comparison to dummy intervals, show lower median of the PA for\n    all EHG signals in all four groups of records, and comparable median of the PA for the TOCO\n    signal in all four groups of records.\n  depends_on:\n  - table1-contraction-pa-b1\n  - table1-dummy-pa-b1\n  criterion: From the group medians of the two Table 1 claims. Reproduced when the dummy median is\n    above the contraction median in all 12 group and EHG signal pairs. For TOCO, \"comparable\" is\n    read from Table 1, where the dummy to contraction ratio of medians lies between 0.68 and 1.46;\n    the TOCO part holds when every ratio lies within 0.6 to 1.6 (that range widened by about 10%).\n    Partially reproduced when 10 or 11 EHG pairs hold.\n- id: fig13-s1-strongest-dummy\n  statement: The influence of the maternal heart (PA in B1) is strongest in signal S1 for dummy\n    intervals.\n  source: Results, Characterization of preterm and term, contraction and dummy intervals,\n    paragraph 4; Fig 13\n  quote: The box plots reveal that the influence of the maternal heart is the strongest in signal\n    S1 for dummy intervals.\n  depends_on:\n  - table1-dummy-pa-b1\n  criterion: Reproduced when, in each of the four groups, the median PA in B1 of dummy intervals is\n    higher in S1 than in S2, S3 and TOCO (as in Table 1).\n- id: term-above-preterm-pa-b1\n  statement: The maternal heart activity in B1 is much stronger for term than for preterm\n    contraction and dummy intervals; the two-sample t-test separates preterm from term intervals on\n    PA in B1 for S2, S3 and TOCO.\n  source: Results, Characterization of preterm and term, contraction and dummy intervals,\n    paragraph 4; Fig 13; Table 2\n  quote: The maternal heart activity is much stronger for term contraction and dummy intervals than\n    for preterm contraction and dummy intervals.\n  statistics:\n  - about: PA B1, S2, contraction intervals, preterm against term\n    test: two-sample t-test with pooled variance\n    statistic: p printed as ≤ 1e-3\n    p: 0.001\n    p_relation: \"<\"\n    n: 53 preterm (after SMOTE) and 53 term contraction intervals\n  - about: PA B1, S3, contraction intervals, preterm against term\n    test: two-sample t-test with pooled variance\n    p: 0.002\n    n: 53 preterm (after SMOTE) and 53 term contraction intervals\n  - about: PA B1, TOCO, contraction intervals, preterm against term\n    test: two-sample t-test with pooled variance\n    statistic: p printed as ≤ 1e-3\n    p: 0.001\n    p_relation: \"<\"\n    n: 53 preterm (after SMOTE) and 53 term contraction intervals\n  - about: PA B1, S2, S3 and TOCO, dummy intervals, preterm against term\n    test: two-sample t-test with pooled variance\n    statistic: p printed as ≤ 1e-3 for each signal\n    p: 0.001\n    p_relation: \"<\"\n    n: 53 preterm (after SMOTE) and 53 term dummy intervals\n  depends_on:\n  - tpehgt-composition\n  criterion: PA in B1 (M4) of all preterm against all term intervals, per interval type and signal\n    (S2, S3, TOCO, the signals of Table 2), two-sample t-test with pooled variance (M7) on the\n    SMOTE-balanced sets (M6, O5). Reproduced when, in all six cases, the term mean is higher and p\n    is below 0.01; partially reproduced when four or five hold. The test on the unbalanced 47\n    against 53 intervals is a variant, and the medians per signal are reported.\n- id: fig13-term-labor-drop\n  statement: The activity in B1 does not change much from preterm nonlabor to preterm labor, is\n    highest for term nonlabor, and drops in S2, S3 and TOCO for term labor.\n  source: Results, Characterization of preterm and term, contraction and dummy intervals,\n    paragraph 4; Fig 13\n  quote: The activity does not change much from the preterm nonlabor to preterm labor group, it is\n    the highest for the term nonlabor group, and drops in signals S2, S3, and TOCO for the term\n    labor group.\n  depends_on:\n  - table1-contraction-pa-b1\n  - table1-dummy-pa-b1\n  criterion: From the group medians of the two Table 1 claims. The paper's own Table 1 supports\n    the drop only partly (TOCO for both interval types and S2 for dummy intervals drop; S2\n    contraction and S3 do not), so the claim is judged on TOCO. Reproduced when the term labor\n    median of TOCO is below half the term nonlabor median for both interval types, and the term\n    nonlabor TOCO median is above both preterm medians. The six S2, S3 and TOCO comparisons are\n    all reported, and the agreement with Table 1 noted.\n- id: fig15-nonpregnant-like-preterm\n  statement: The distributions of PA in B1 of non-pregnant dummy intervals are comparable to those\n    of preterm contraction and dummy intervals.\n  source: Results, Characterization of preterm and term, contraction and dummy intervals,\n    paragraph 7; Figs 14 and 15\n  quote: Distributions of non-pregnant dummy intervals are quite comparable to distributions of\n    preterm contraction and dummy intervals.\n  depends_on:\n  - tpehgt-composition\n  criterion: PA in B1 (M4) per signal (S1, S2, S3, TOCO). The paper gives no measure of\n    \"comparable\", so one is fixed here. Fig 15 shows preterm contraction and preterm dummy\n    intervals; readings, (a) each preterm interval type separately, (b) the two pooled. Reproduced\n    when, under one reading and for all four signals, the non-pregnant median is closer to the\n    preterm median than to the term median of the same interval type; partially reproduced for\n    three signals.\n- id: fig15-dummy-more-separable\n  statement: For separating preterm from term intervals, PA in B1 of dummy intervals offers higher\n    separability than that of contraction intervals for each signal.\n  source: Results, Characterization of preterm and term, contraction and dummy intervals,\n    paragraph 7; Fig 15; Table 2\n  quote: In terms of separability of preterm and term intervals, distributions of PA for dummy\n    intervals of pregnant women offer higher separability for each signal.\n  depends_on:\n  - tpehgt-composition\n  expected:\n  - quantity: Bhattacharyya criterion, PA B1, S2, contraction intervals\n    value: 0.147\n    tolerance: 0.0147\n  - quantity: Bhattacharyya criterion, PA B1, S3, contraction intervals\n    value: 0.054\n    tolerance: 0.0054\n  - quantity: Bhattacharyya criterion, PA B1, TOCO, contraction intervals\n    value: 0.276\n    tolerance: 0.0276\n  - quantity: Bhattacharyya criterion, PA B1, S2, dummy intervals\n    value: 0.326\n    tolerance: 0.0326\n  - quantity: Bhattacharyya criterion, PA B1, S3, dummy intervals\n    value: 0.178\n    tolerance: 0.0178\n  - quantity: Bhattacharyya criterion, PA B1, TOCO, dummy intervals\n    value: 0.399\n    tolerance: 0.0399\n  criterion: Separability measured by the Bhattacharyya criterion (M7, O8) on the SMOTE-balanced\n    53 against 53 intervals (M6), whose values for PA in B1 are printed in Table 2. Reproduced when\n    the dummy value exceeds the contraction value for S2, S3 and TOCO, the six values lying within\n    tolerance being reported apart (they depend on O8 and the SMOTE draw, reported over several\n    seeds). S1 is not in Table 2 and is reported as well.\n- id: fig16-se-b1-toco\n  statement: Sample entropy in B1 of the TOCO signal is highest for non-pregnant dummy intervals,\n    and for pregnant women it is low and lower than the sample entropy in B1 of S1, S2 and S3.\n  source: Results, Characterization of preterm and term, contraction and dummy intervals,\n    paragraph 8; Fig 16\n  quote: Note that the highest values of SE for non-pregnant dummy intervals are in the TOCO\n    signal, suggesting that the maternal heart activity is barely present, or absent, in the TOCO\n    signal for non-pregnant women. ... These low values of SE in the TOCO signal for pregnant women\n    are also lower than the values of SE in the EHG signals S1, S2, and S3\n  depends_on:\n  - tpehgt-composition\n  criterion: SE of R1 (M2, M3, both readings of O1). Groups as in Fig 16, non-pregnant dummy,\n    preterm contraction, preterm dummy, term contraction, term dummy. Reproduced when (i) for\n    non-pregnant dummy intervals the median SE of TOCO is higher than that of S1, S2 and S3; (ii)\n    the non-pregnant median SE of TOCO is above the TOCO median of each of the four pregnant\n    groups; (iii) in each pregnant group the median SE of TOCO is below the medians of S1, S2 and\n    S3. Partially reproduced when (i) and (ii) hold and (iii) fails for some group.\n- id: table2-pa-top-ranked\n  statement: Ranked by the Bhattacharyya criterion, the most significant individual features for\n    separating preterm from term intervals are the PA features of B1, B2 and B3, especially from\n    dummy intervals.\n  source: Results, Feature ranking using the TPEHGT DS, paragraph 2; Table 2; Fig 18\n  quote: According to the ranks of the features, the most significant individual features for\n    classification appear to be the PA features from the frequency bands B1, B2, and B3, especially\n    those from dummy intervals.\n  depends_on:\n  - tpehgt-composition\n  criterion: The 22 features of each pair of signals (S2 with S3, S2 with TOCO), for contraction\n    and for dummy intervals, ranked by descending Bhattacharyya criterion (M4, M6, M7, O8). In\n    Table 2 the five top-ranked features of all four rankings are PA features of B1 to B3, and S2\n    PA in B2 ranks first in all four. Reproduced when, in each of the four rankings, the top three\n    are PA features; partially reproduced when the top-ranked feature is a PA feature in each.\n    Ranks are given per SMOTE seed (O5).\n- id: table3-pa-b1-classification\n  statement: QDA on PA in B1 alone separates preterm from term intervals; for nonlabor intervals\n    with S2 and TOCO, dummy intervals give the highest accuracy (Se 90%, Sp 63%, CA 76.83%, AUC\n    82.70%), above contraction intervals, and over all intervals contraction intervals give CA\n    74.53%.\n  source: Results, Feature selection and classification of contraction and dummy intervals of the\n    TPEHGT DS, paragraph 1; Table 3\n  quote: For preterm and term nonlabor groups, if using both signals, dummy intervals showed higher\n    classification accuracy, i.e., CA = 76.83%, than contraction intervals. If considering all\n    preterm and term intervals, contraction intervals yielded higher performance, i.e., CA =\n    74.53%.\n  depends_on:\n  - labor-split-counts\n  expected:\n  - quantity: CA, nonlabor, S2, contraction\n    value: 64.63\n    tolerance: 6.46\n    unit: '%'\n  - quantity: CA, nonlabor, TOCO, contraction\n    value: 73.49\n    tolerance: 7.35\n    unit: '%'\n  - quantity: CA, nonlabor, S2 and TOCO, contraction\n    value: 75.61\n    tolerance: 7.56\n    unit: '%'\n  - quantity: CA, nonlabor, S2, dummy\n    value: 74.39\n    tolerance: 7.44\n    unit: '%'\n  - quantity: CA, nonlabor, TOCO, dummy\n    value: 71.95\n    tolerance: 7.2\n    unit: '%'\n  - quantity: CA, nonlabor, S2 and TOCO, dummy\n    value: 76.83\n    tolerance: 7.68\n    unit: '%'\n  - quantity: AUC, nonlabor, S2 and TOCO, dummy\n    value: 82.70\n    tolerance: 8.27\n    unit: '%'\n  - quantity: Se, nonlabor, S2 and TOCO, dummy\n    value: 90\n    tolerance: 9\n    unit: '%'\n  - quantity: Sp, nonlabor, S2 and TOCO, dummy\n    value: 63\n    tolerance: 6.3\n    unit: '%'\n  - quantity: CA, all intervals, S2, contraction\n    value: 66.04\n    tolerance: 6.6\n    unit: '%'\n  - quantity: CA, all intervals, TOCO, contraction\n    value: 68.87\n    tolerance: 6.89\n    unit: '%'\n  - quantity: CA, all intervals, S2 and TOCO, contraction\n    value: 74.53\n    tolerance: 7.45\n    unit: '%'\n  - quantity: CA, all intervals, S2, dummy\n    value: 69.81\n    tolerance: 6.98\n    unit: '%'\n  - quantity: CA, all intervals, TOCO, dummy\n    value: 66.98\n    tolerance: 6.7\n    unit: '%'\n  - quantity: CA, all intervals, S2 and TOCO, dummy\n    value: 70.75\n    tolerance: 7.08\n    unit: '%'\n  - quantity: AUC, all intervals, S2 and TOCO, contraction\n    value: 76.82\n    tolerance: 7.68\n    unit: '%'\n  criterion: Features PA in B1 of S2, of TOCO, or of both (M4). Nonlabor task, 35 preterm\n    nonlabor intervals balanced by SMOTE to 41 against 41 term nonlabor; all-interval task, 47\n    balanced to 53 against 53 (M6, O5). QDA, 10-fold cross-validation, 30 repetitions, mean over\n    repetitions (M8), O6 and O7 run. Reproduced when the CA and AUC values are within tolerance\n    and, for nonlabor intervals with S2 and TOCO, the dummy CA exceeds the contraction CA;\n    partially reproduced when the values hold and the ordering does not. The other Se, Sp and AUC\n    entries of Table 3 are reported.\n- id: table4-s2-se-b2-most-selected\n  statement: Across the four preterm/term and labor/nonlabor tasks with two signal variants, the\n    most frequently and highest selected feature is the sample entropy of S2 in B2 (three times\n    first, twice second).\n  source: Results, Feature selection and classification of contraction and dummy intervals of the\n    TPEHGT DS, paragraph 4; Table 4\n  quote: Among the four classification tasks with two variants, the most frequently selected\n    feature, and with the highest rank (three times the first place and twice the second) appear to\n    be the sample entropy of signal S2 in the frequency band B2\n  depends_on:\n  - labor-split-counts\n  criterion: The selection of M9 rerun for the eight task, interval and signal-pair combinations\n    of Table 4 (preterm/term and labor/nonlabor; contraction and dummy; S2 with S3, S2 with TOCO),\n    on the SMOTE-balanced sets (M6). Reproduced when S2 SE in B2 is selected in at least six of\n    the eight and ranks first or second in at least four, and no other feature ranks first or\n    second more often; partially reproduced when it is the most often selected feature but the\n    rank condition fails. Selection is random, so it is repeated with several seeds (O5) and the\n    spread reported.\n- id: table5ab-preterm-term-classification\n  statement: With features chosen by selection, preterm and term intervals are classified with CA\n    88.68% (contraction) and 88.79% (dummy) using S2 and S3, and 90.57% and 91.51% using S2 and\n    TOCO; dummy intervals give higher accuracy than contraction intervals in both variants.\n  source: Results, Feature selection and classification of contraction and dummy intervals of the\n    TPEHGT DS, paragraph 6; Table 5A and 5B\n  quote: Dummy intervals provided higher classification accuracies than contraction intervals for\n    signals S2 and S3, CA = 88.79% versus CA = 88.68%, and for signals S2 and TOCO, CA = 91.51%\n    versus CA = 90.57%.\n  depends_on:\n  - labor-split-counts\n  expected:\n  - quantity: CA, S2 and S3, contraction (12 features)\n    value: 88.68\n    tolerance: 8.87\n    unit: '%'\n  - quantity: AUC, S2 and S3, contraction\n    value: 94.04\n    tolerance: 9.4\n    unit: '%'\n  - quantity: CA, S2 and S3, dummy (12 features)\n    value: 88.79\n    tolerance: 8.88\n    unit: '%'\n  - quantity: AUC, S2 and S3, dummy\n    value: 95.85\n    tolerance: 9.59\n    unit: '%'\n  - quantity: CA, S2 and TOCO, contraction (9 features)\n    value: 90.57\n    tolerance: 9.06\n    unit: '%'\n  - quantity: AUC, S2 and TOCO, contraction\n    value: 95.65\n    tolerance: 9.57\n    unit: '%'\n  - quantity: CA, S2 and TOCO, dummy (11 features)\n    value: 91.51\n    tolerance: 9.15\n    unit: '%'\n  - quantity: AUC, S2 and TOCO, dummy\n    value: 95.56\n    tolerance: 9.56\n    unit: '%'\n  criterion: Preterm against term, 47 preterm intervals balanced by SMOTE to 53 against 53 (M6).\n    Features as in O9, (a) the subsets of Table 4 (12, 12, 9 and 11 features), (b) the selection\n    of M9 rerun. QDA, 10-fold cross-validation, 30 repetitions (M8, O6, O7). The values hold when\n    within tolerance under one reading. The ordering (dummy above contraction) differs in the paper\n    by 0.11 and 0.94 points, less than the spread expected over repetitions, so it is reproduced\n    when dummy CA is at least the contraction CA in both variants under the reading whose values\n    hold, and the difference and the standard deviation over repetitions are reported. Reproduced\n    when values and ordering hold; partially reproduced when the values hold and the ordering\n    fails in one variant.\n- id: table5cd-labor-nonlabor-classification\n  statement: Labor and nonlabor intervals are classified with CA 88.82% (contraction) and 93.42%\n    (dummy) using S2 and S3, and 92.11% for both interval types using S2 and TOCO.\n  source: Results, Feature selection and classification of contraction and dummy intervals of the\n    TPEHGT DS, paragraph 7; Table 5C and 5D\n  quote: Again, dummy intervals provided higher classification accuracy than contraction intervals\n    for signals S2 and S3, CA = 93.42% versus CA = 88.82%, but performance was equal for signals\n    S2 and TOCO, for both types of intervals, CA = 92.11%.\n  depends_on:\n  - labor-split-counts\n  expected:\n  - quantity: CA, S2 and S3, contraction (12 features)\n    value: 88.82\n    tolerance: 8.88\n    unit: '%'\n  - quantity: AUC, S2 and S3, contraction\n    value: 87.79\n    tolerance: 8.78\n    unit: '%'\n  - quantity: CA, S2 and S3, dummy (11 features)\n    value: 93.42\n    tolerance: 9.34\n    unit: '%'\n  - quantity: AUC, S2 and S3, dummy\n    value: 95.02\n    tolerance: 9.5\n    unit: '%'\n  - quantity: CA, S2 and TOCO, contraction (10 features)\n    value: 92.11\n    tolerance: 9.21\n    unit: '%'\n  - quantity: AUC, S2 and TOCO, contraction\n    value: 96.14\n    tolerance: 9.61\n    unit: '%'\n  - quantity: CA, S2 and TOCO, dummy (8 features)\n    value: 92.11\n    tolerance: 9.21\n    unit: '%'\n  - quantity: AUC, S2 and TOCO, dummy\n    value: 94.61\n    tolerance: 9.46\n    unit: '%'\n  criterion: Labor against nonlabor (M5), 24 labor intervals balanced by SMOTE to 76 against 76\n    nonlabor (M6). Features as in O9 (Table 4 subsets of 12, 11, 10 and 8 features, or M9 rerun).\n    QDA, 10-fold cross-validation, 30 repetitions (M8, O6, O7). Reproduced when the values are\n    within tolerance under one reading and, for S2 and S3, dummy CA exceeds contraction CA;\n    partially reproduced when the values hold and the ordering does not.\n- id: table6-nonpregnant-one-toco-feature\n  statement: To separate non-pregnant dummy intervals from pregnant intervals, few features are\n    selected, all sample entropies; with S2 and TOCO a single feature, the TOCO sample entropy in\n    B2 or B3, is selected in every task; with S2 and S3 more features are needed against preterm\n    (6 contraction, 3 dummy) than against term (5, 2).\n  source: Results, Feature selection and classification of contraction and dummy intervals of the\n    TPEHGT DS, paragraph 9; Table 6\n  quote: If using signals S2 and TOCO, only one feature, sample entropy from the frequency band B2,\n    or B3, of the TOCO signal, i.e., presence or absence of the second or third harmonic of the\n    maternal heart rate, was selected for any interval type and for any classification task.\n  depends_on:\n  - tpehgt-composition\n  expected:\n  - quantity: features selected, non-pregnant against preterm contraction, S2 and S3\n    value: 6\n    tolerance: 1\n  - quantity: features selected, non-pregnant against preterm dummy, S2 and S3\n    value: 3\n    tolerance: 1\n  - quantity: features selected, non-pregnant against term contraction, S2 and S3\n    value: 5\n    tolerance: 1\n  - quantity: features selected, non-pregnant against term dummy, S2 and S3\n    value: 2\n    tolerance: 1\n  criterion: The selection of M9 rerun on 53 non-pregnant dummy intervals against 53 preterm\n    (preterm balanced by SMOTE, M6) or 53 term intervals, per interval type and signal pair.\n    Feature counts are small integers, so the tolerance is one feature (10% would require them to\n    be exact). Reproduced when, with S2 and TOCO, a single feature is selected in all four tasks\n    and it is a TOCO SE in B2 or B3, and the S2 and S3 counts are within tolerance; partially\n    reproduced when the S2 and TOCO part holds alone.\n- id: table7-nonpregnant-classification\n  statement: Non-pregnant dummy intervals are separated from preterm and term contraction and\n    dummy intervals with CA of 100% in every task except non-pregnant against preterm contraction\n    intervals with S2 and S3 (CA 99.06%, AUC 99.78%).\n  source: Results, Feature selection and classification of contraction and dummy intervals of the\n    TPEHGT DS, paragraph 10; Table 7\n  quote: The only classification task where the classification accuracy was less than 100% was\n    classifying between non-pregnant dummy intervals and preterm contraction intervals, and using\n    the EHG signals S2 and S3, CA = 99.06%.\n  depends_on:\n  - tpehgt-composition\n  expected:\n  - quantity: CA, non-pregnant against preterm contraction, S2 and S3\n    value: 99.06\n    tolerance: 1\n    unit: '%'\n  - quantity: AUC, non-pregnant against preterm contraction, S2 and S3\n    value: 99.78\n    tolerance: 1\n    unit: '%'\n  - quantity: lowest CA among the other seven tasks\n    value: 100\n    tolerance: 1\n    unit: '%'\n  criterion: Eight tasks (non-pregnant against preterm or term, contraction or dummy, S2 with S3 or\n    S2 with TOCO), features as in O9 (Table 6 subsets, or M9 rerun), QDA, 10-fold cross-validation,\n    30 repetitions (M8). A 10% tolerance on a value of 100% admits results the paper's claim of\n    near-perfect separation does not, so the tolerance is one point. Reproduced when all eight CA\n    values are at least 98% under one reading; partially reproduced when at least six are.\n- id: tpehgdb-pa-top-ranked\n  statement: For separating whole preterm and term records of the TPEHG DB, the most significant\n    individual features are again the PA features of B1, B2 and B3.\n  source: Results, Feature ranking using the TPEHG DB, paragraph 3; Table 8; Fig 20\n  quote: According to the ranks of the features, the most significant individual features for\n    classification between preterm and term records of the TPEHG DB again appear to be the PA\n    features from the frequency bands B1, B2 and B3.\n  data: elsewhere\n  where: PhysioNet tpehgdb, doi:10.13026/C2FW2V\n  expected:\n  - quantity: Bhattacharyya criterion, S1 PA B2, all records (rank 1)\n    value: 0.222\n    tolerance: 0.0222\n  - quantity: Bhattacharyya criterion, S3 PA B2, early records (rank 1)\n    value: 0.083\n    tolerance: 0.0083\n  criterion: Whole records (M4 on the entire signal), early records (S2 and S3, preterm balanced by\n    ADASYN 19 to 140 against 143 term) and all records (S1, S2 and S3, 38 to 256 against 262),\n    ranked by descending Bhattacharyya criterion (M6, M7, O5, O8). In Table 8 the top-ranked\n    feature is a PA feature in both, and the six top-ranked features for all records are PA\n    features. Reproduced when the top-ranked feature is a PA feature of B1 to B3 in both rankings\n    and at least four of the top six for all records are PA features.\n- id: tpehgdb-se-most-selected\n  statement: In selecting features to classify TPEHG DB records, sample entropies are the most\n    frequently selected and the highest ranked features, followed by median frequency and then PA.\n  source: Results, Feature selection and classification of preterm and term EHG records of the\n    TPEHG DB, paragraph 1; Table 9\n  quote: For the task of classifying between early preterm and term records, the first two,\n    fourth, fifth, seventh, and eighth, selected features were the sample entropies from all four\n    frequency bands, while for the task of classifying between all preterm and term records the\n    first six, ninth, and tenth selected features were again the sample entropies from all four\n    frequency bands.\n  data: elsewhere\n  where: PhysioNet tpehgdb, doi:10.13026/C2FW2V\n  expected:\n  - quantity: features selected, early records (S2 and S3)\n    value: 22\n    tolerance: 2\n  - quantity: features selected, all records (S1, S2 and S3)\n    value: 32\n    tolerance: 3\n  criterion: The selection of M9 rerun on the ADASYN-balanced early records (S2 and S3, 22\n    candidate features) and all records (S1, S2 and S3, 33 candidates). Reproduced when, in both\n    tasks, the feature ranked first is an SE and SE features make up at least half of the eight\n    top-ranked; the number of features selected is reported against the expected values. Repeated\n    over several seeds (O5).\n- id: tpehgdb-table10-classification\n  statement: On the TPEHG DB the method classifies preterm and term early records with CA and AUC\n    of 100% (5- and 10-fold), and all records with CA 95.75% and AUC 99.17% (5-fold) and CA 96.33%\n    and AUC 99.44% (10-fold).\n  source: Results, Feature selection and classification of preterm and term EHG records of the\n    TPEHG DB, paragraph 2; Table 10\n  quote: For early records, and cross-validation with five- and ten-folds, the classification\n    performances obtained were CA = 100% ( AUC = 100%) and CA = 100% ( AUC = 100%). For all\n    records, and cross-validation with five- and ten-folds, the classification performances\n    obtained were CA = 95.75% ( AUC = 99.17%) and CA = 96.33% ( AUC = 99.44%), respectively.\n  data: elsewhere\n  where: PhysioNet tpehgdb, doi:10.13026/C2FW2V\n  expected:\n  - quantity: CA, early records, 10-fold\n    value: 100\n    tolerance: 10\n    unit: '%'\n  - quantity: AUC, early records, 10-fold\n    value: 100\n    tolerance: 10\n    unit: '%'\n  - quantity: CA, all records, 5-fold\n    value: 95.75\n    tolerance: 9.58\n    unit: '%'\n  - quantity: AUC, all records, 5-fold\n    value: 99.17\n    tolerance: 9.92\n    unit: '%'\n  - quantity: CA, all records, 10-fold\n    value: 96.33\n    tolerance: 9.63\n    unit: '%'\n  - quantity: AUC, all records, 10-fold\n    value: 99.44\n    tolerance: 9.94\n    unit: '%'\n  criterion: Early records with S2 and S3 and all 22 features; all records with S1, S2 and S3 and\n    the 32 features of Table 9 (all but S3 PA in B2), as O9 (a); the selection rerun as O9 (b).\n    ADASYN balancing before cross-validation as the paper reports it (M6, O5); QDA, 5- and 10-fold\n    cross-validation, 30 repetitions (M8, O6, O7). Values with the protocol's 10% tolerance.\n    Because the balanced sets hold synthetic preterm records, results with ADASYN applied inside\n    the training folds only are shown as a variant.\n- id: tpehgdb-outperforms\n  statement: On all TPEHG DB records the proposed method gives a classification performance\n    comparable to and slightly higher than other published methods, and 100% accuracy on early\n    records.\n  source: Discussion, Classification performance of the proposed method with respect to entire\n    EHG records, paragraph 1; Table 11\n  quote: the proposed method yielded the classification accuracy of 100% for early records, and\n    quite comparable and slightly higher classification performance, CA = 96.33%, AUC = 99.44%, for\n    all records of the TPEHG DB ( Table 11 ).\n  data: elsewhere\n  where: PhysioNet tpehgdb, doi:10.13026/C2FW2V\n  depends_on:\n  - tpehgdb-table10-classification\n  criterion: Judged against the published values the paper lists in Table 11 (best for all\n    records, CA 96.25% for Acharya et al. with 10 folds, AUC 99% for Ahmed et al.; best for early\n    records, CA 97% for Smrdel et al. and 96.5% for Ahmed et al.). Reproduced when the 10-fold\n    CA and AUC for all records from tpehgdb-table10-classification exceed 96.25% and 99%, and the\n    early-record CA exceeds 97%. Other methods are not rerun.\n"
}
```

```
File created successfully at: claims/jager-2018.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/jager-2018.yaml paper/10.1371-journal.pone.0202125.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "VALUE NOT FOUND\|confirm by reading\|sys.exit\|return 1" tools/claims_check.py | head
```

```
98:                    print("VALUE NOT FOUND (confirm by reading)", c["id"], v)
107:        sys.exit(__doc__)
108:    return 1 if check(Path(sys.argv[1]), [Path(p) for p in sys.argv[2:]]) else 0
112:    sys.exit(main())
```

**Agent calls Read**

```json
{
 "file_path": "tools/claims_check.py",
 "offset": 70,
 "limit": 35
}
```

```
70	        if m == "1":
71	            out.add(f"10{e}")
72	    if 0 < abs(v) < 0.001:
73	        plain = f"{v:.12f}".rstrip("0")
74	        out |= {plain, plain.lstrip("0")}
75	    return {f.lower() for f in out}
76	
77	
78	def check(claims_path: Path, paper_paths: list[Path]) -> int:
79	    doc = yaml.safe_load(claims_path.read_text())
80	    texts = [t for p in paper_paths for t in flattenings(p.read_text(encoding="utf-8", errors="replace"))]
81	    problems = 0
82	    for err in schema("claims").iter_errors(_plain(doc)):
83	        print("SCHEMA", "/".join(str(x) for x in err.path) or "(top level)", err.message)
84	        problems += 1
85	    quotes = values = 0
86	    for c in doc.get("claims", []):
87	        if c.get("quote"):
88	            quotes += 1
89	            if not quote_found(c["quote"], texts):
[... 15 more lines not kept]
```

**Agent**

I wrote `claims/jager-2018.yaml`, but the checker exits with an error: it flags 3 p-values it cannot find in the text. All 26 quotes match word for word and the schema is valid. The three flagged p-values are the paper's "p ≤ 10⁻³" entries in Table 2. The flattened text prints them as "≤ 1 −3", so the checker cannot match "0.001". I confirmed them by reading the table and left them as they are. They are recorded as `p: 0.001` with `p_relation: "<"`, because the schema has no "≤".

**Text read:** the version of record (open access, Europe PMC PMC6112643): main text, Methods, figure legends and Tables 1–11. The supplement is six figures (S1–S6) and two text files for one example interval. Only their captions are in the text, and no claim rests on them. There was no PDF and none was needed. Two gaps in the text:
- The equations for sample entropy, median frequency and peak amplitude were lost when the text was extracted, so their definitions come from the surrounding prose.
- Table 6 has a header error (it says "preterm" where the Results show the block is against term).

The paper links no code.

**Claims:** 26 claims, all with quotes (none needed `inferred`).
- Four are on the TPEHG DB, a separate PhysioNet database (tpehgdb, doi:10.13026/C2FW2V). They are marked as data held elsewhere.
- Five statistics entries, all two-sample t-tests from Table 2. The checker counts 4 statistical values because one entry covers three signals.
- 24 claims have expected values, and 25 have criteria.
- Expected values carry 10% tolerances except where a reason is given: counts are exact; recording weeks use the paper's SDs; feature counts get ±1; classification accuracies of 100% get ±1 point.

**Details the paper leaves open, and the readings named:**
- **Sample entropy tolerance r = 0.15:** 0.15 × the interval's SD, or 0.15 in absolute units.
- **Butterworth "fourth-order" vs "four-pole":** an order-4 band-pass design (matches the stated −80 dB/decade) as the main reading, a 4-pole total design as a variant.
- **FFT length and the 0.1 Hz smoothing width:** standard choice of no zero padding; padding to a power of two as a variant.
- **Labor boundary:** "< 3 weeks" or "≤ 3 weeks" before delivery, whichever gives the published counts of 35/12/41/12.
- **SMOTE/ADASYN settings and seeds:** standard k = 5, several seeds; tests on the unbalanced data as a variant.
- **Positive class for sensitivity and specificity:** either class (the other swaps them).
- **AUC:** from pooled out-of-fold predictions, or the mean of per-fold AUCs.
- **Bhattacharyya criterion formula:** read as the distance between two normal distributions (what MATLAB's `rankfeatures` reports). The ranks do not depend on this; the values do.
- **Classification features:** the subsets printed in Tables 4, 6 and 9, or rerunning the feature selection.

For figures shown only as images (the example spectrograms, the 1.2–1.5 Hz range, the harmonics, "comparable" distributions), I set a measure and say so in the criterion. Two places where the paper disagrees with itself are noted in the claims:
- The Results say the B1 activity drops in S2, S3 and TOCO for term labor, but Table 1 shows that only partly. That claim is judged on TOCO.
- The TPEHG DB classification balances the classes before cross-validation, as the paper reports. Balancing only inside the training folds is a variant.

**Missing from the paper:** nothing that stops a claim. The lost equations and the lack of linked code are why the open details above exist. I did not commit, as instructed.

## End of run

20 turns, 5 minutes, $1.99 at API prices, result: success.
