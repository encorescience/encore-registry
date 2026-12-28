# miltiadous-2021 · recorder · run 52040390222

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | while read f; do echo "=== $f"; cat "$f"; done; echo; echo "=== row"; python tools/readme_row.py miltiadous-2021; ls -la transcripts/miltiadous-2021 summaries | head -60; cat docs/pilot-notes/knierim-2000-02.md | head -3
```

```
<persisted-output>
Output too large (39.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3bf92c6e-c5b0-4818-a6a7-bc061cfa8a56/tool-results/buzcbc4p1.txt

Preview (first 2KB):
=== docs/pilot-notes/adams-2017-01.md
# adams-2017, Adams et al. 2017

Three claims reproduced on the dataset and seven not reproduced; the four
claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
`with_inputs`) are counted apart, with one reproduced and three not
reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
`table3-analysis-subset`, that a PD participant with an empty Impact field
counts as Mild, and `individual-features-unreliable` and
`under-400-words-sufficient`, on the readings and cleaning used where the
criterion fixes only the evaluation scheme. The first verification round
agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
the record had not reproduced; the author took it. The second round agreed
with all 15, and nothing was proposed after it, so there was no third round.
It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/miltiadous-2021-01.yaml
```

```
<persisted-output>
Output too large (72.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3bf92c6e-c5b0-4818-a6a7-bc061cfa8a56/tool-results/bg0gw3i5k.txt

Preview (first 2KB):
schema_version: 3
id: miltiadous-2021-01
datasets:
- archive: openneuro
  id: ds004504
  version: 1.0.9
  doi: 10.18112/openneuro.ds004504.v1.0.9
  relation: primary
paper: doi:10.3390/diagnostics11081437
date: 2026-12-26
entry: miltiadous-2021
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/miltiadous-2021.yaml; grep -n -B3 -A25 'ds004504' targets/dandisets.json | head -80
```

**Agent calls Bash**

```bash
cd transcripts/miltiadous-2021 && for f in *-report.md; do echo "=== $f"; cat "$f"; done
```

```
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
[... 422 more lines not kept]
```

```
<persisted-output>
Output too large (33.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3bf92c6e-c5b0-4818-a6a7-bc061cfa8a56/tool-results/blr5l2krz.txt

Preview (first 2KB):
=== author-report.md
The attempt on miltiadous-2021 is finished: of 15 claims, 3 are reproduced, 9 partially reproduced, 2 not reproduced and 1 blocked. The entry's check passes with 0 errors, all three notebooks ran from a clean environment, and the handover package is built. I did not verify my own work, and nothing is committed.

## 1. Outcomes

The paper's 28 participants cannot be identified in the dataset. Every accuracy below tests the method on all 88 people it holds (36 AD, 23 FTD, 29 controls). "LOPO" is leave one patient of each class out.

| Claim | Outcome | Measured (paper) |
|---|---|---|
| `table1-cohort` | blocked, `data_missing` | no FTD group matches Table 1 |
| `epoch-length-5s` | partially reproduced | 5 s best for one of the two proposed results |
| `lopo-adcn-decision-trees` | reproduced | 76.0% (78.5) |
| `lopo-ftdcn-random-forests` | partially reproduced | 77.7% (86.3, at least 79.2 needed) |
| `lopo-adcn-ranking` | partially reproduced | forests first, trees second |
| `lopo-ftdcn-ranking` | partially reproduced, assumed | forests, SVM, then trees |
| `lopo-adftd-low-accuracy` | partially reproduced | trees 56.2% (73) |
[... 16 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3bf92c6e-c5b0-4818-a6a7-bc061cfa8a56/tool-results/blr5l2krz.txt"
}
```

```
1	=== author-report.md
2	The attempt on miltiadous-2021 is finished: of 15 claims, 3 are reproduced, 9 partially reproduced, 2 not reproduced and 1 blocked. The entry's check passes with 0 errors, all three notebooks ran from a clean environment, and the handover package is built. I did not verify my own work, and nothing is committed.
3	
4	## 1. Outcomes
5	
6	The paper's 28 participants cannot be identified in the dataset. Every accuracy below tests the method on all 88 people it holds (36 AD, 23 FTD, 29 controls). "LOPO" is leave one patient of each class out.
7	
8	| Claim | Outcome | Measured (paper) |
9	|---|---|---|
10	| `table1-cohort` | blocked, `data_missing` | no FTD group matches Table 1 |
11	| `epoch-length-5s` | partially reproduced | 5 s best for one of the two proposed results |
12	| `lopo-adcn-decision-trees` | reproduced | 76.0% (78.5) |
13	| `lopo-ftdcn-random-forests` | partially reproduced | 77.7% (86.3, at least 79.2 needed) |
14	| `lopo-adcn-ranking` | partially reproduced | forests first, trees second |
15	| `lopo-ftdcn-ranking` | partially reproduced, assumed | forests, SVM, then trees |
16	| `lopo-adftd-low-accuracy` | partially reproduced | trees 56.2% (73) |
17	| `lopo-adftd-ftd-called-ad` | partially reproduced | five of six classifiers |
18	| `table4-adcn-decision-trees` | reproduced, assumed | 77.7 / 74.2 (82.4 / 74) |
19	| `table4-ftdcn-random-forests` | not reproduced, assumed | 61.6 / 92.0 (87 / 83) |
20	| `table4-other-pairs` | partially reproduced | three of four values |
[... 359 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3bf92c6e-c5b0-4818-a6a7-bc061cfa8a56/tool-results/buzcbc4p1.txt"
}
```

```
1	=== docs/pilot-notes/adams-2017-01.md
2	# adams-2017, Adams et al. 2017
3	
4	Three claims reproduced on the dataset and seven not reproduced; the four
5	claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
6	`with_inputs`) are counted apart, with one reproduced and three not
7	reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
8	is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
9	`table3-analysis-subset`, that a PD participant with an empty Impact field
10	counts as Mild, and `individual-features-unreliable` and
11	`under-400-words-sufficient`, on the readings and cleaning used where the
12	criterion fixes only the evaluation scheme. The first verification round
13	agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
14	the record had not reproduced; the author took it. The second round agreed
15	with all 15, and nothing was proposed after it, so there was no third round.
16	It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
17	detection of early Parkinson's Disease using multiple characteristics of
18	finger movement while typing" (PLoS ONE 12(11):e0188226), computes 27 hold
19	time and latency features from keystrokes that 217 people with and without
20	PD logged at home with the Tappy app, passes them through LDA and an
[... 542 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -rln 'ds004504' targets | head; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o,p=''):
    if isinstance(o,dict):
        if any('4504' in str(v) for v in o.values() if not isinstance(v,(dict,list))) or any('4504' in str(k) for k in o): print(p,json.dumps(o,indent=1)[:3000])
        for k,v in o.items(): w(v,p+'/'+str(k))
    elif isinstance(o,list):
        for i,v in enumerate(o): w(v,p+'/'+str(i))
w(d)
print(type(d), (list(d)[:5] if isinstance(d,dict) else d[0]))
E
python - <<'E'
import yaml
d=yaml.safe_load(open('attempts/miltiadous-2021-01.yaml'))
print({k:(v if k!='outcomes' else '') for k,v in d.items() if k not in('outcomes','verification','verifications')})
E
```

```
targets/openneuro.json
<class 'dict'> ['schema_version', 'generated', 'source', 'counts', 'targets']
{'schema_version': 3, 'id': 'miltiadous-2021-01', 'datasets': [{'archive': 'openneuro', 'id': 'ds004504', 'version': '1.0.9', 'doi': '10.18112/openneuro.ds004504.v1.0.9', 'relation': 'primary'}], 'paper': 'doi:10.3390/diagnostics11081437', 'date': datetime.date(2026, 12, 26), 'entry': 'miltiadous-2021', 'provenance': {'kind': 'agent', 'accountable': {'name': 'CatalystNeuro'}, 'agent': {'harness': 'Claude Code', 'model': 'claude-opus-5-6', 'protocol': 'pilot-20'}, 'runner': {'platform': 'GitHub Actions', 'url': 'https://github.com/encorescience/encore-registry/actions/runs/51933996508'}}, 'inputs': [{'what': 'The Weka 3.8.5 software, the version the paper names, and the libraries it loads (bounce, mtj, netlib-java, arpack_combined_all, java-cup-runtime). Software only, no data. Each jar is pinned by SHA-256 in wekafit.py.', 'source': 'https://repo1.maven.org/maven2/nz/ac/waikato/cms/weka/weka-stable/3.8.5/'}], 'findings': [{'kind': 'data_missing', 'severity': 'major', 'notebook': 'reproduce_miltiadous_2021.ipynb', 'output': 'finding-paper-sample', 'statement': "The 28 participants of the paper cannot be found in the dataset. No group of 6 men and 4 women among its 23 FTD participants has the age (67.5, SD 4.5) and MMSE (21.5, SD 1.83) of the paper's Table 1, and every control recording is shorter (12.5 to 17.0 min) than the paper's (20 to 23 min). Nothing in the metadata says which participants earlier papers used."}, {'kind': 'data_missing', 'severity': 'major', 'notebook': 'reproduce_miltiadous_2021.ipynb', 'output': 'finding-no-artifact-marks', 'statement': "The recording device's automatic artifact marks, which the paper used to remove artifacts, are not in the raw files (the README says so, and points users for whom this is an issue to the cleaned recordings in derivatives/), and most raw recordings exceed 1000 uV somewhere. The paper's cleaning cannot be repeate
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -B6 -A25 'ds004504' targets/openneuro.json | cut -c1-600 | head -60; grep -c catalystneuro targets/openneuro.json; python - <<'E'
import yaml
d=yaml.safe_load(open('attempts/miltiadous-2021-01.yaml'))
print(list(d))
for o in d['outcomes'][:9]:
    print('-----'); print(yaml.safe_dump(o,sort_keys=False,width=200,allow_unicode=True))
E
```

```
<persisted-output>
Output too large (31KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3bf92c6e-c5b0-4818-a6a7-bc061cfa8a56/tool-results/bbupqqj01.txt

Preview (first 2KB):
1-{
2- "schema_version": 1,
3- "archive": "openneuro",
4- "generated": "2026-12-08T09:00:46+00:00",
5- "source": "https://openneuro.org/crn/graphql, chosen by hand (tools/build_openneuro_targets.py)",
6: "note": "BIDS datasets whose metadata names a paper in PubMed Central, chosen by hand, favouring the smaller ones. The first three, one each of scalp EEG, intracranial EEG and fMRI, were chosen to test the pipeline on OpenNeuro. ds004504 names five papers; it keeps the one research paper in PubMed Central (10.3390/diagnostics11081437).",
7- "counts": {
8-  "with_a_paper": 22
9- },
10- "targets": [
11-  {
12-   "id": "ds002778",
13-   "name": "UC San Diego Resting State EEG Data from Patients with Parkinson's Disease",
14-   "url": "https://openneuro.org/datasets/ds002778/versions/1.0.5",
15-   "doi": "10.18112/openneuro.ds002778.v1.0.5",
16-   "published_version": "1.0.5",
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml
d=yaml.safe_load(open('attempts/miltiadous-2021-01.yaml'))
for o in d['outcomes'][9:]:
    print('-----'); print(yaml.safe_dump(o,sort_keys=False,width=200,allow_unicode=True))
E
```

```
-----
claim: table4-ftdcn-random-forests
outcome: not_reproduced
notebook: reproduce_miltiadous_2021.ipynb
output: claim:table4-ftdcn-random-forests
measured:
- 61.6
- 92.0
assumed: true
notes: Reading (a) gives sensitivity 61.6% and specificity 92.0%, reading (b) 60.2% and 92.3%, against 78.3 to 95.7 and 74.7 to 91.3. Neither value is within tolerance under any of the five seeds. The specificity
  under reading (a) is 92.0%, 91.5%, 91.3%, 91.4% and 91.6%. The third is 91.316%, 0.016 points above the limit of 91.3, so the outcome comes close to partially reproduced under that seed. With m2, e2,
  e3, w2 or w3 the specificity (90.1% to 91.1%) falls inside its range and the sensitivity (57.7% to 62.2%) does not, which would make the outcome partially reproduced. The cleaned recordings do the same
  (53.1% and 91.0%). The missed FTD epochs are the main difference in every case.
deviations:
- The 88 participants of the dataset (36 AD, 23 FTD, 29 CN) are used in place of the paper's 28 (Section 2.1), who cannot be identified in it. Section 4 of the paper asks for a test on a larger, public
  dataset.
- Assumption. Nothing is removed as artifact (reading a2). This is a departure the data force, not one the paper's text allows. Section 2.2, paragraph 1 removes the device's artifact marks, which are not
  in the files, and then electrode movement by visual inspection, for which it gives no rule. a2 is assumed as the claims file gives it for files without marks and counts any automatic rejection as an assumption.
  The dataset's own cleaned recordings (artifact subspace reconstruction and independent component analysis, not the paper's method) would make the outcome partially reproduced.
- Assumption. The derivations are computed from the referential recordings, and the 17th is Fz-Cz (m1). Section 2.2, paragraph 3 counts 17 montaged channels and does not list them. Cz-Pz (m2) is the other
[... 164 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml
d=yaml.safe_load(open('attempts/miltiadous-2021-01.yaml'))
for k,v in d.items():
    if k not in('outcomes','findings','datasets','inputs','provenance'):
        print('=====',k); print(yaml.safe_dump(v,sort_keys=False,width=200,allow_unicode=True))
E
for f in $(ls -t summaries/*-01.md | head -3); do echo "== $f"; cat $f; done; cat summaries/README.md; ls -la transcripts/miltiadous-2021; grep -ln 'ds00[0-9]* \|OpenNeuro' docs/pilot-notes/*.md | head -5
```

```
===== schema_version
3
...

===== id
miltiadous-2021-01
...

===== paper
doi:10.3390/diagnostics11081437
...

===== date
2026-12-26
...

===== entry
miltiadous-2021
...

[... 232 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml,json
d=yaml.safe_load(open('attempts/miltiadous-2021-01.yaml'))
for o in d['outcomes'][:9]:
    print('-----',o['claim'],o['outcome'],o.get('blocked_by'),o.get('assumed'),o.get('measured')); print(o.get('notes'))
t=[x for x in json.load(open('targets/openneuro.json'))['targets'] if x['id']=='ds004504'][0]
print(json.dumps({k:v for k,v in t.items() if k in('catalystneuro','papers','paper','versions','published_version')},indent=1))
E
git status --short; cat docs/pilot-notes/wimmer-2023-01.md | head -20
```

```
----- table1-cohort blocked data_missing None None
The dataset gives no key to the paper's 28 participants. None of the 378,378 groups of 6 men and 4 women among the 23 FTD participants has the age and MMSE of Table 1 as printed (1 has with three times the rounding error), and no control recording is as long as the paper's (at most 17.0 min against 20 to 23), though 358 groups of controls fit in age and sex. For AD 6 groups fit. A second reason is metadata_insufficient, as no identifier links the two samples. The 88 participants have mean ages of 66.4 (AD), 63.7 (FTD) and 67.9 (CN) and mean MMSE of 17.8, 22.2 and 30, which do not settle the claim.
----- epoch-length-5s partially_reproduced None True None
Reading (a), decision trees for AD/CN are most accurate with 5 s (73.0%, against 70.4% with 2 s and 71.9% with 10 s), but random forests for FTD/CN are most accurate with 10 s (70.3%, against 69.8% with 5 s and 68.4% with 2 s). Over all 18 pairs of classifier and problem, (b) gives 64.39% with 5 s and 65.89% with 10 s, and (c) 80.58% and 81.21%. 5 s is highest for one of the two results in (a) and in neither (b) nor (c). The differences are small, in (a) at most 1.3 times their standard error and in (b) and (c) less than twice. Over five seeds random forests are 0.5 to 2.5 points better with 10 s than with 5 s; decision trees do not depend on the seed. The seeds of (b) and (c) were not varied. With e3, 5 s is best for both results in (a) (76.0% for decision trees, and 70.70% against 70.59% with 10 s for random forests), which would make the claim reproduced. With m2 (72.3% against 70.8%, and 70.9% against 70.1%) and with e2 (75.5% against 72.7%, and 70.8% against 69.8%), 10 s is ahead of 5 s for both. Reading (a) then gives neither result, which would make the claim not reproduced unless 5 s were the highest in (b) or (c), and those were not run under m2 or e2. The questions for the authors are how band energy was computed, which 17 derivations were used and which a
[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/miltiadous-2021-01.md <<'E'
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
E
cat > summaries/miltiadous-2021-01.md <<'E'
One of the paper's two proposed classifiers held up in this data and the other fell short. With whole patients held out, decision trees separated Alzheimer's patients from controls about as well as reported, but random forests separated frontotemporal dementia from controls less well (77.7% against 86.3%), missing many patient epochs. The paper's 28 participants cannot be identified in the dataset, so the methods were tested on all 88, which may explain the gap. The warning that 10-fold validation over epochs inflates accuracy held for most classifiers, though by less than reported on recordings whose artifacts could not be removed as in the paper. Alzheimer's and frontotemporal dementia were again poorly separated, with decision trees near chance.
E
wc -w summaries/miltiadous-2021-01.md; grep -nE '—|–|\brather\b|\*\*' docs/pilot-notes/miltiadous-2021-01.md summaries/miltiadous-2021-01.md; awk 'length>81' docs/pilot-notes/miltiadous-2021-01.md; git status --short docs summaries attempts claims entries; ls -la scripts | head -3
```

```
117 summaries/miltiadous-2021-01.md
?? docs/pilot-notes/miltiadous-2021-01.md
?? summaries/miltiadous-2021-01.md
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 27 01:49 scripts
```

**Agent**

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

## End of run

13 turns, 1 minutes, $0.92 at API prices, result: success.
