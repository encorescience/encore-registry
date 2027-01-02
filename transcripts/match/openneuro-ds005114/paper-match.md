# openneuro-ds005114 · paper-match · run 53229111239

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat papers/match/openneuro-ds005114.yaml; ls -la paper | head -50; grep -n -i "step 1" -A60 docs/pipeline.md | head -120; python -c "
import json
d=json.load(open('targets/openneuro.json'))
def f(x):
  if isinstance(x,dict):
    if any('ds005114' in str(v) for v in x.values() if isinstance(v,str)): print(json.dumps(x,indent=1)[:6000]);return
    for v in x.values(): f(v)
  elif isinstance(x,list):
    for v in x: f(v)
f(d)"
```

```
# Whether each paper OpenNeuro:ds005114 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: openneuro
  id: ds005114
date: '2027-01-02'
papers:
- doi: 10.1007/s11682-019-00171-y
  relation: metadata
  checks:
    text: true
    title_in_text: true
    names_this: false
    names_others: []
total 60
drwxr-xr-x  2 runner runner  4096 Jan  2 01:44 .
drwxr-xr-x 20 runner runner  4096 Jan  2 01:44 ..
-rw-r--r--  1 runner runner 52835 Jan  2 01:44 10.1007-s11682-019-00171-y.txt
{
 "id": "ds005114",
[... 363 more lines not kept]
```

**Agent calls Bash**

```bash
curl -sS -m 60 https://openneuro.org/crn/graphql -H 'Content-Type: application/json' -d '{"query":"{snapshot(datasetId:\"ds005114\",tag:\"1.0.0\"){readme description{Name Authors ReferencesAndLinks DatasetDOI Acknowledgements Funding} summary{subjects sessions tasks modalities size totalFiles}}}"}'
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
grep -n -i -E "paper_match|papers/match|partial|other_data" docs/pipeline.md | head -40; head -c 24000 paper/10.1007-s11682-019-00171-y.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -i -E "availab|openneuro|predict|diffusion|DTI|n ?= ?[0-9]+|session" paper/10.1007-s11682-019-00171-y.txt | cut -c1-400 | head -80; curl -sS -m 60 "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=ext_id:31368085&format=json"; ls papers/match | head; git grep -l "verdict: p" papers/match | head -3
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
sed -n 40,70p docs/pipeline.md; sed -n 413,417p paper/10.1007-s11682-019-00171-y.txt; python - <<'E'
import json
def f(x):
  if isinstance(x,dict):
    if x.get('id')=='ds005114': return x
    for v in x.values():
      r=f(v)
      if r: return r
  elif isinstance(x,list):
    for v in x:
      r=f(v)
      if r: return r
e=f(json.load(open('targets/openneuro.json')))
print(list(e['layout'])[60:]); print({k:v for k,v in e.items() if k!='layout'}.keys())
for k in e:
  if k not in('layout','validation'): print(k,str(e[k])[:700])
E
grep -l "verdict: partial" papers/match/openneuro-*.yaml | head -5; grep -rn -i -A1 "reason:.*MRI" papers/match/openneuro-*.yaml | head -20; grep -n -i "data_in" tools/paper_match.py | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1,60p tools/paper_match.py; grep -n "data_in" -B2 -A6 tools/*.py docs/agents/paper-match.md schemas/* 2>/dev/null | head -50; grep -rh -A2 "data_in:" papers/match | head -12
python - <<'E'
p='papers/match/openneuro-ds005114.yaml'
s=open(p).read().rstrip('\n')+'''
  verdict: partial
  by: agent
  reason: The dataset holds the EEG, task and three-session part of the paper's own study, and its README names this paper, so the behavioral and theta synchrony findings can be tested on it. The raw diffusion MRI is not there (the README says MRI will be uploaded later); the file list shows group-level FA and joint ICA files, but whether they are enough to test the white matter findings is uncertain. The paper names PRED+CT accession d010 as its data deposit.
  evidence:
  - source: archive metadata
    quote: 'Published here: https://pubmed.ncbi.nlm.nih.gov/31368085/'
  - source: archive metadata
    quote: MRI will be uploaded later (bug issues on upload).
  - source: Experimental Design
    quote: Session 1 was from 3–14 days post-injury and was the only session with MRI.
  - source: Data Accessibility
    quote: 'Data and code for this experiment are available on the PRED+CT website: www.predictsite.com ; Accession #d010.'
  data_in:
  - PRED+CT d010
'''
open(p,'w').write(s)
E
python tools/paper_match.py validate papers/match/openneuro-ds005114.yaml; git status --short papers
```

```
"""Whether each paper a dataset names is the paper behind its data (docs/pipeline.md, step 1).

    python tools/paper_match.py checks FOLDER PAPERS   # write papers/match/<folder>.yaml from the cheap checks;
                                                      # prints "agent" when a paper is left for the agent, else "done"
    python tools/paper_match.py status FOLDER          # matched, unchecked, held or no_match
    python tools/paper_match.py validate FILE ...      # check match files against schemas/paper-match.schema.json
    python tools/paper_match.py tally STORE            # the cheap checks over every target, counted; writes nothing

PAPERS is a directory of the dataset's paper texts, `<doi with / as ->.txt`, as tools/get_papers.sh
writes them; STORE is a checkout of the paper store, one such directory per dataset.

An archive's metadata names papers loosely: a review cited as background, a paper whose data are in
another dataset, a mistyped DOI. papers/triage.yaml holds a person's corrections; papers/match/<folder>.yaml
then judges each paper that is left, with one verdict:

    primary       the dataset is the paper's data
    partial       the dataset holds part of the paper's data
    other_data    a paper whose data are elsewhere (`data_in` says where)
    background    a paper cited for context: a review, a method
    not_a_paper   a dataset, a protocol, software
[... 103 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/paper_match.py validate papers/match/openneuro-ds005114.yaml; echo "exit $?"; cat papers/match/openneuro-ds005114.yaml; grep -n -A8 data_in schemas/paper-match.schema.json; grep -rhi "PRED+CT\|predict.cs" papers/match | cut -c1-200 | head
```

```
exit 0
# Whether each paper OpenNeuro:ds005114 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: openneuro
  id: ds005114
date: '2027-01-02'
papers:
- doi: 10.1007/s11682-019-00171-y
  relation: metadata
  checks:
    text: true
    title_in_text: true
    names_this: false
    names_others: []
  verdict: partial
  by: agent
  reason: The dataset holds the EEG, task and three-session part of the paper's own study, and its README names this paper, so the behavioral and theta synchrony findings can be tested on it. The raw diffusion MRI is not there (the README says MRI will be uploaded later); the file list shows group-level FA and joint ICA files, but whether they are enough to test the white matter findings is uncertain. The paper names PRED+CT accession d010 as its data deposit.
  evidence:
  - source: archive metadata
[... 28 more lines not kept]
```

**Agent**

**doi:10.1007/s11682-019-00171-y (Cavanagh et al., mild TBI, frontal theta and white matter): `partial`**

- **Deciding evidence:** the dataset's README says "Published here: https://pubmed.ncbi.nlm.nih.gov/31368085/", and Europe PMC resolves that PubMed ID to this DOI. The task (DPX), the EEG, the three sessions and their timing also match the paper's Methods.
- **Why not `primary`:** the README says "MRI will be uploaded later", and the archive lists EEG as the only modality. The behavioral and theta synchrony findings can be tested on this dataset.
- **Uncertain:** the file list shows group-level fractional anisotropy and joint ICA files. I did not open them, so I can't say whether they are enough to test the white matter findings.
- **Other deposit:** the paper doesn't name OpenNeuro. It gives its data and code as PRED+CT accession d010, which I recorded in `data_in`. I did not check whether that deposit includes the MRI.

An attempt can go ahead with this paper. `papers/match/openneuro-ds005114.yaml` passes validation, and I committed nothing.

## End of run

8 turns, 1 minutes, $0.39 at API prices, result: success.
