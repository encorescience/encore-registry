# openneuro-ds003509 · paper-match · run 52936512165

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat papers/match/openneuro-ds003509.yaml; ls -la paper; grep -n -A60 -i "step 1\|## 1" docs/pipeline.md | head -120; python - <<'E'
import json
d=json.load(open('targets/openneuro.json'))
def f(x):
    if isinstance(x,dict):
        if any(isinstance(v,str) and 'ds003509' in v for v in x.values()): print(json.dumps(x,indent=1)[:5000]); return
        for v in x.values(): f(v)
    elif isinstance(x,list):
        for v in x: f(v)
f(d)
E
```

```
# Whether each paper OpenNeuro:ds003509 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: openneuro
  id: ds003509
date: '2026-12-31'
papers:
- doi: 10.1016/j.neuropsychologia.2018.05.020
  relation: metadata
  checks:
    text: true
    title_in_text: true
    names_this: false
    names_others: []
total 60
drwxr-xr-x  2 runner runner  4096 Dec 31 09:25 .
drwxr-xr-x 20 runner runner  4096 Dec 31 09:25 ..
-rw-r--r--  1 runner runner 52345 Dec 31 09:25 10.1016-j.neuropsychologia.2018.05.020.txt
{
 "id": "ds003509",
[... 346 more lines not kept]
```

**Agent calls Bash**

```bash
ls docs papers tools | head -80; grep -n -i "match" docs/pipeline.md | head -40; python - <<'E'
import json
d=json.load(open('targets/openneuro.json'))
def f(x):
    if isinstance(x,dict):
        if x.get('id')=='ds003509': print(json.dumps({k:v for k,v in x.items() if k!='layout'},indent=1)); return
        for v in x.values(): f(v)
    elif isinstance(x,list):
        for v in x: f(v)
f(d)
E
```

```
docs:
agents
archives
archives.md
author-responses.md
badges.md
conversion-tracker.md
design.md
encore.md
fixing-conversions.md
outside-runs.md
paper-first.md
pilot-notes
pilot-notes.md
pipeline.md
protocol.md
queue.md
replicates.md

papers:
[... 168 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 20000 paper/*.txt; echo; echo =====; grep -n -i "available\|availability\|openneuro\|predict\|\.unm\.edu\|repository" paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -sS https://openneuro.org/crn/graphql -H 'Content-Type: application/json' -d '{"query":"{snapshot(datasetId:\"ds003509\",tag:\"1.1.0\"){readme description{Name Authors ReferencesAndLinks DatasetDOI Acknowledgements} summary{subjects sessions tasks modalities subjectMetadata{participantId group age}} files{filename directory}}}"}' | head -c 15000
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
sed -n 30,75p docs/pipeline.md; cat docs/agents/paper-match.md | head -80; grep -l "rest" papers/match/openneuro-*.yaml | head; grep -h -i -A3 "reason:.*rest" papers/match/openneuro-*.yaml | head -60
python - <<'E'
p='papers/match/openneuro-ds003509.yaml'
s=open(p).read().rstrip('\n')+'''
  verdict: primary
  by: agent
  reason: >-
    The dataset is the Simon task EEG of the paper's 28 Parkinson's patients (ON and OFF medication) and 28 controls,
    and its README names this paper as the EEG publication. The archive lists only the Simon task, so the separate
    resting EEG behind the paper's resting alpha result and one classifier feature seems not to be included.
  evidence:
  - source: archive metadata
    quote: 'EEG published here: 10.1016/j.neuropsychologia.2018.05.020.'
  - source: archive metadata
    quote: 28 Parkinson patients and 28 matched controls.
  - source: Results, Behavioral Performance
    quote: Twenty-eight PD patients and 28 demographically-matched controls performed a modified Simon reaction-time task
  - source: Materials and methods, Classification
    quote: All scripts and datasets are available on PRED+CT
'''
open(p,'w').write(s)
E
python tools/paper_match.py validate papers/match/openneuro-ds003509.yaml; git status --short
```

```
(an attempted one needs claims for each new paper), and new published versions
of attempted dandisets, which are candidates for a repeat attempt. Merging the
pull request puts the new targets in the runner's queue.
A person asks for a particular attempt, such as a repeat after a conversion was
fixed, with a run request ([queue.md](https://github.com/encorescience/encore-registry/blob/main/docs/queue.md)); requests run before the
targets the runner chooses itself.

## Paper match

An archive's metadata names papers loosely: a review cited as background, a
sister project's paper, a paper whose data were deposited as another dataset, a
mistyped DOI. The relation it gives is no guide either: `Describes` is often
meant as `IsDescribedBy`, and even `IsDescribedBy` can point to a paper whose
figures rest on other sessions. An attempt on such a paper tests its claims on
data that are not the dataset, or on nothing.

So before the claims are read, each paper a target names (after the corrections
in `papers/triage.yaml`) gets a verdict in `papers/match/<folder>.yaml`:
`primary` (the dataset is the paper's data), `partial` (it holds part of it),
`other_data` (a research paper whose data are elsewhere; `data_in` says where),
[... 140 more lines not kept]
```

**Agent**

The validator printed nothing, so I'll confirm it passed. I'll also check how an earlier match with missing resting data was judged, and whether this dataset lists any resting files.

**Agent calls Bash**

```bash
python tools/paper_match.py validate papers/match/openneuro-ds003509.yaml; echo exit=$?
grep -n "verdict" papers/match/openneuro-ds000115.yaml
python - <<'E'
import json
d=json.load(open('targets/openneuro.json'))
def f(x):
    if isinstance(x,dict):
        if x.get('id')=='ds003509' and 'layout' in x:
            print([k for k in x['layout'] if not k.endswith('.bmp')]); return
        for v in x.values(): f(v)
    elif isinstance(x,list):
        for v in x: f(v)
f(d)
E
```

```
exit=0
15:  verdict: partial
['8010_B1_Session1_CC_test.mat', '8010_B1_Session1_CC_train.mat', '8010_B2_Session1_CC_test.mat', '8010_B2_Session1_CC_train.mat', '8010_B3_Session1_CC_test.mat', '8010_B3_Session1_CC_train.mat', '8010_B4_Session1_CC_test.mat', '8010_B4_Session1_CC_train.mat', '801_B1_Session1_CC_test.mat', '801_B1_Session1_CC_train.mat', '801_B1_Session2_CC_test.mat', '801_B1_Session2_CC_train.mat', '801_B2_Session1_CC_test.mat', '801_B2_Session1_CC_train.mat', '801_B2_Session2_CC_test.mat', '801_B2_Session2_CC_train.mat', '801_B3_Session1_CC_test.mat', '801_B3_Session1_CC_train.mat', '801_B3_Session2_CC_test.mat', '801_B3_Session2_CC_train.mat', '801_B4_Session1_CC_test.mat', '801_B4_Session1_CC_train.mat', '801_B4_Session2_CC_test.mat', '801_B4_Session2_CC_train.mat', '802_B1_Session1_CC_test.mat', '802_B1_Session1_CC_train.mat', '802_B1_Session2_CC_test.mat', '802_B1_Session2_CC_train.mat', '802_B2_Session1_CC_test.mat', '802_B2_Session1_CC_train.mat', '802_B2_Session2_CC_test.mat', '802_B2_Session2_CC_train.mat', '802_B3_Session1_CC_test.mat', '802_B3_Session1_CC_train.mat', '802_B3_Session2_CC_test.mat', '802_B3_Session2_CC_train.mat', '802_B4_Session1_CC_test.mat', '802_B4_Session1_CC_train.mat', '802_B4_Session2_CC_test.mat', '802_B4_Session2_CC_train.mat', '8032_B1_Session1_CC_test.mat', '8032_B1_Session1_CC_train.mat', '8032_B2_Session1_CC_test.mat', '8032_B2_Session1_CC_train.mat', '803_B1_Session1_CC_test.mat', '803_B1_Session1_CC_train.mat', '803_B1_Session2_CC_test.mat', '803_B1_Session2_CC_train.mat', '803_B2_Session1_CC_test.mat', '803_B2_Session1_CC_train.mat', '803_B2_Session2_CC_test.mat', '803_B2_Session2_CC_train.mat', '803_B3_Session1_CC_test.mat', '803_B3_Session1_CC_train.mat', '803_B3_Session2_CC_test.mat', '803_B3_Session2_CC_train.mat', '803_B4_Session1_CC_test.mat', '803_B4_Session1_CC_train.mat', '803_B4_Session2_CC_test.mat', '803_B4_Session2_CC_train.mat', '804_B1_Session1_CC_test.mat', '804_B1_Session1_CC_train.mat', '804_
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
p='papers/match/openneuro-ds003509.yaml'
s=open(p).read()
i=s.index('  verdict:')
s=s[:i]+'''  verdict: partial
  by: agent
  reason: >-
    The dataset holds the Simon task EEG and behaviour of the paper's 28 Parkinson's patients (ON and OFF medication)
    and 28 controls, so its main findings on conflict, errors and mid-frontal theta can be tested on it. The archive
    lists no resting EEG recordings, so the resting alpha and theta results and the classifier that combines resting
    alpha with task theta cannot be fully tested; the paper says all its data are on PRED+CT.
  data_in:
  - PRED+CT (www.predictsite.com)
  evidence:
  - source: archive metadata
    quote: 'EEG published here: 10.1016/j.neuropsychologia.2018.05.020.'
  - source: archive metadata
    quote: 28 Parkinson patients and 28 matched controls.
  - source: Results, Behavioral Performance
    quote: Twenty-eight PD patients and 28 demographically-matched controls performed a modified Simon reaction-time task
  - source: Materials and methods, Experimental Design
    quote: We first gathered resting EEG data (1 min eyes open, 1 min eyes closed
  - source: Materials and methods, Classification
    quote: as well as relative resting alpha band power from Figure 2
  - source: Acknowledgements
    quote: 'All data and code for this experiment are available on the PRED+CT website: www.predictsite.com'
'''
open(p,'w').write(s)
E
python tools/paper_match.py validate papers/match/openneuro-ds003509.yaml; echo exit=$?; cat papers/match/openneuro-ds003509.yaml; sed -n 258,266p paper/*.txt | cut -c1-200
```

Result: not kept, because it reads the paper's text.

**Agent**

The one paper linked to ds003509 is `partial`: the dataset is its Simon task data, but not its resting EEG. The match file passes validation.

**doi:10.1016/j.neuropsychologia.2018.05.020, "Mid-frontal theta activity is diminished during cognitive control in Parkinson's disease"**

- **Deciding evidence:** the dataset's README says "EEG published here: 10.1016/j.neuropsychologia.2018.05.020." The task, authors and sample also match: 28 Parkinson's patients seen ON and OFF medication, and 28 controls.
- **What can be tested:** the paper's main findings, on behaviour, response conflict, errors and mid-frontal theta.
- **What is missing:** the archive lists only the Simon task, with no resting EEG recordings. The resting alpha and theta results cannot be tested. Neither can the full classifier behind the abstract's 69% and 72% figures, because it uses resting alpha as a feature.
- **Where the rest is:** the paper says all its data and code are on PRED+CT (www.predictsite.com), so I listed that in `data_in`. I did not check that the resting recordings are there.

**For the claims step:** the archive's file names include analysis scripts and result spreadsheets for the paper's figures, such as `All_POWER_ROI_INFO.xlsx`. I saw only their names and opened no data files. The claims reader should not open them either.

## End of run

8 turns, 1 minutes, $0.49 at API prices, result: success.
