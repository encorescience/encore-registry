# openneuro-ds000115 · paper-match · run 52802508154

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat papers/match/openneuro-ds000115.yaml; ls -la paper | head -30; ls targets; grep -n -A60 -i "step 1\|^## 1\|^### 1" docs/pipeline.md | head -150
```

```
# Whether each paper OpenNeuro:ds000115 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: openneuro
  id: ds000115
date: '2026-12-30'
papers:
- doi: 10.3389/fnhum.2012.00137
  relation: given
  checks:
    text: true
    title_in_text: true
    names_this: false
    names_others: []
total 76
drwxr-xr-x  2 runner runner  4096 Dec 30 17:54 .
drwxr-xr-x 20 runner runner  4096 Dec 30 17:55 ..
-rw-r--r--  1 runner runner 68630 Dec 30 17:54 10.3389-fnhum.2012.00137.txt
contributors.yaml
crcns.json
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,glob
for f in glob.glob('targets/**/openneuro*.json',recursive=True):
    d=json.load(open(f))
    def w(x):
        if isinstance(x,dict):
            if any(isinstance(v,str) and 'ds000115' in v for v in x.values()): print(f,json.dumps(x,indent=1)[:5000]);return
            for k,v in x.items():
                if 'ds000115' in k: print(f,k,json.dumps(v,indent=1)[:5000])
                else: w(v)
        elif isinstance(x,list):
            for v in x: w(v)
    w(d)
E
```

```
targets/openneuro.json {
 "id": "ds000115",
 "name": "Working memory in healthy and schizophrenic individuals",
 "url": "https://openneuro.org/datasets/ds000115/versions/00001",
 "doi": "10.18112/openneuro.ds000115.v00001",
 "published_version": "00001",
 "git_commit": "4566040fa4ae04d2777034961cef2ee7ba0cc572",
 "versions": 2,
 "latest": true,
 "published": "2018-07-14",
 "license": null,
 "bids_version": "1.0.0",
 "modalities": [
  "mri"
 ],
 "subjects": 99,
 "sessions": [],
 "tasks": [
  "letter 0-back task",
  "letter 1-back task",
[... 117 more lines not kept]
```

**Agent calls Bash**

```bash
ls docs; grep -n -i "paper_match\|papers/match\|step 1\|^#" docs/pipeline.md | head -60; f=paper/10.3389-fnhum.2012.00137.txt; head -c 6000 $f; grep -n -i "participants\|siblings.*N\|n = \|tesla\| 3T\|MP-\?RAGE\|0-back\|resting\|excluded\|openfmri\|openneuro\|data avail\|TR " $f | cut -c1-600 | head -70
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -sS -m 60 https://openneuro.org/crn/graphql -H 'Content-Type: application/json' -d '{"query":"{snapshot(datasetId:\"ds000115\",tag:\"00001\"){readme description{Name Authors DatasetDOI ReferencesAndLinks Acknowledgements HowToAcknowledge Funding} summary{subjects tasks modalities}}}"}'
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "docs/pipeline.md",
 "offset": 37,
 "limit": 68
}
```

```
37	## Paper match
38	
39	An archive's metadata names papers loosely: a review cited as background, a
40	sister project's paper, a paper whose data were deposited as another dataset, a
41	mistyped DOI. The relation it gives is no guide either: `Describes` is often
42	meant as `IsDescribedBy`, and even `IsDescribedBy` can point to a paper whose
43	figures rest on other sessions. An attempt on such a paper tests its claims on
44	data that are not the dataset, or on nothing.
45	
46	So before the claims are read, each paper a target names (after the corrections
47	in `papers/triage.yaml`) gets a verdict in `papers/match/<folder>.yaml`:
48	`primary` (the dataset is the paper's data), `partial` (it holds part of it),
49	`other_data` (a research paper whose data are elsewhere; `data_in` says where),
50	`background`, `not_a_paper` or `wrong_doi`. `tools/paper_match.py` settles a
51	paper as `primary` from its text alone when the text carries its title and
52	names this dataset and no other one, or when the archive says the paper
53	describes the dataset (`IsDescribedBy`) and the paper names no dataset at all.
54	Every other paper goes to an agent (`paper-match`,
55	[docs/agents/paper-match.md](agents/paper-match.md)), which reads the paper's
56	data statement and Methods and the dataset's archive metadata and file paths,
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
f=paper/10.3389-fnhum.2012.00137.txt; grep -n "" $f | sed -n '9,60p' | cut -c1-2500 | head -c 26000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
f=paper/10.3389-fnhum.2012.00137.txt; a=$(grep -n "fMRI task\|^## .*\(cquisition\|N-back\|task\|Task\|imaging\|scan\)" $f | head -1 | cut -d: -f1); echo $a; grep -n "^#" $f; awk '/^## Participants/{p=1} /^## Results/{p=0} p&&length>150{print NR": "$0}' $f | head -c 17000; grep -n -i "one-back\|only.*task\|excluding rest\|across load\|memory load" $f | cut -c1-700 | tail -20
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -l "verdict: partial" papers/match/openneuro-*.yaml | head -2 | xargs cat; grep -n -i "Repovs\|0b013e3182\|biopsych.2010" targets/*.json papers/triage.yaml | cut -c1-200 | head
```

```
# Whether each paper OpenNeuro:ds003171 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: openneuro
  id: ds003171
date: '2026-12-26'
papers:
- doi: 10.1038/s41598-018-31525-z
  relation: metadata
  checks:
    text: true
    title_in_text: true
    names_this: false
    names_others: []
  verdict: partial
  by: agent
  reason: The dataset holds the healthy-volunteer propofol fMRI (audio story and rest, awake and deep sedation) of study 1, so the paper's anesthesia findings can be tested on it. Its listing and README show no brain-injured patients (study 2), cognitive battery scores (study 3) or scrambled-story scans, and it lists 17 subjects where the paper scanned 19 and analysed 16, so the exact sample is uncertain.
  evidence:
  - source: Sedation procedure
    quote: fMRI data was acquired during the audio story and resting state conditions while participants were awake (non-sedated) and deeply anesthetized with propofol
[... 58 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> papers/match/openneuro-ds000115.yaml <<'E'
  verdict: partial
  by: agent
  reason: The dataset holds the paper's 0-back, 1-back and 2-back letter task fMRI and T1 images, so its findings on working memory load and on group differences during the task can be tested on it. It lists no resting state runs, so the rest versus 0-back findings cannot be. The dataset lists 99 subjects where the paper analysed 74, so which subjects form the paper's sample is uncertain from the metadata, and the paper names no deposit for the resting state data.
  evidence:
  - source: fMRI scanning
    quote: "Working memory task data were acquired from each participant in three BOLD runs, each consisting of two blocks of 0-back, 1-back, or 2-back working memory task."
  - source: fMRI scanning
    quote: "Resting state data were acquired from each participant for two BOLD runs in which participants rested quietly with their eyes closed."
  - source: Data analysis
    quote: "First, we focused on comparison between rest and task (0B), and second, on the effect of working memory load (0B, 1B, 2B)"
  - source: Participants
    quote: "(1) individuals with DSM-IV Schizophrenia (SCZ; N = 19); (2) the non-psychotic siblings of individuals with schizophrenia (SCZ-SIB; N = 28); (3) healthy controls (CON; N = 10); and (4) the siblings of healthy controls (CON-SIB; N = 17)"
  - source: archive metadata
    quote: "Working memory in healthy and schizophrenic individuals"
  - source: archive metadata
    quote: "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3358772/"
  - source: archive metadata
    quote: "letter 0-back task"
  - source: archive metadata
    quote: "letter 1-back task"
  - source: archive metadata
    quote: "letter 2-back task"
E
python tools/paper_match.py validate papers/match/openneuro-ds000115.yaml; git status --short
sed -n 1,8p paper/*.txt; grep -n -i "Repov" paper/*.txt | head -5 | cut -c1-300
```

Result: not kept, because it reads the paper's text.

**Agent**

The verdict (`partial`) is written. The validator printed nothing, so I'm checking its exit code before I report.

**Agent calls Bash**

```bash
python tools/paper_match.py validate papers/match/openneuro-ds000115.yaml; echo "exit $?"; python -c "
import yaml;p=yaml.safe_load(open('papers/match/openneuro-ds000115.yaml'))['papers'][0];t=open('paper/10.3389-fnhum.2012.00137.txt').read()
print(p['verdict'],p['checks']);[print(e['source'],e['quote'] in t) for e in p['evidence']]"
```

Result: not kept, because it reads the paper's text.

**Agent**

**`doi:10.3389/fnhum.2012.00137`: `partial`.** The match file passes validation (exit 0), and the paper quotes match the stored text exactly.

**What decided it:** the paper's Methods describe two sets of scans, and the dataset lists only one of them.
- **Held:** the working memory scans, "three BOLD runs, each consisting of two blocks of 0-back, 1-back, or 2-back working memory task". The archive lists those same three letter n-back tasks (297 BOLD files for 99 subjects) plus a T1 image for each subject. Its only reference link is this paper's PMC page.
- **Not held:** the "two BOLD runs in which participants rested quietly with their eyes closed". The archive lists no resting state task.

**What an attempt can test:** the effects of working memory load on connectivity, and the group differences during the task. The findings comparing rest with 0-back cannot be tested from this dataset.

**Uncertain:**
- **Sample:** the archive lists 99 subjects, while the paper analysed 74 (19 + 28 + 10 + 17). The metadata I read does not say which subjects make up the paper's sample.
- **Resting state data:** the paper names no dataset or deposit for them, so I left `data_in` out. It says only that the participants were also in its earlier resting state report (Repovs et al., 2011).

I read the archive's metadata and README, and opened no data files.

## End of run

11 turns, 1 minutes, $0.38 at API prices, result: success.
