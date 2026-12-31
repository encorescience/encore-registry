# openneuro-ds001226 · paper-match · run 52822795417

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat papers/match/openneuro-ds001226.yaml; ls -la paper | head -20; grep -n -A60 -i "step 1\|^## 1" docs/pipeline.md | head -120; python - <<'E'
import json
d=json.load(open('targets/openneuro.json'))
def f(x):
    if isinstance(x,dict):
        if any(isinstance(v,str) and 'ds001226' in v for v in x.values()): print(json.dumps(x,indent=1)[:5000]); return
        for v in x.values(): f(v)
    elif isinstance(x,list):
        for v in x: f(v)
f(d)
E
```

```
# Whether each paper OpenNeuro:ds001226 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: openneuro
  id: ds001226
date: '2026-12-30'
papers:
- doi: 10.1523/eneuro.0083-18.2018
  relation: metadata
  checks:
    text: true
    title_in_text: true
    names_this: false
    names_others: []
total 80
drwxr-xr-x  2 runner runner  4096 Dec 30 19:41 .
drwxr-xr-x 20 runner runner  4096 Dec 30 19:41 ..
-rw-r--r--  1 runner runner 71490 Dec 30 19:41 10.1523-eneuro.0083-18.2018.txt
{
 "id": "ds001226",
[... 229 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "openneuro\|openfmri\|ds00\|osf.io\|data availab\|accession\|publicly available\|patients were\|glioma\|meningioma\|Ghent\|control subjects\|postop\|follow-up" paper/10.1523-eneuro.0083-18.2018.txt | cut -c1-500 | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -sS https://openneuro.org/crn/graphql -H 'Content-Type: application/json' -d '{"query":"{snapshot(datasetId:\"ds001226\",tag:\"5.0.1\"){readme description{Name Authors DatasetDOI ReferencesAndLinks HowToAcknowledge Funding} summary{subjects sessions tasks modalities size totalFiles} files{filename directory}}}"}' | head -c 12000
```

Result: the fetched text is not kept.

**Agent**

The evidence is clear. I still need to read the pipeline step, since my search missed it, and check the paper for any data statement.

**Agent calls Bash**

```bash
grep -n -i "paper_match\|papers/match" -r docs/pipeline.md | cut -c1-300; grep -n "^#\|^1\." docs/pipeline.md | head -30; grep -n -m1 -A25 -i "paper_match" docs/pipeline.md | cut -c1-1500; ls papers/match | head -5; grep -l "verdict: primary" papers/match/*.yaml | head -1 | xargs cat
```

```
14:| 1 | Triage and paper match | yes | a person (triage); script, then an agent where the script cannot decide, in the `papers` environment (paper match) | `papers/triage.yaml`: a person's corrections to the papers a target names; `papers/match/<folder>.yaml`: whether each paper left is the paper b
47:in `papers/triage.yaml`) gets a verdict in `papers/match/<folder>.yaml`:
50:`background`, `not_a_paper` or `wrong_doi`. `tools/paper_match.py` settles a
1:# The pipeline
10:## Steps
37:## Paper match
105:## Access
115:## Accounts
131:## A paper with several datasets
149:## The paper store
174:## State
50:`background`, `not_a_paper` or `wrong_doi`. `tools/paper_match.py` settles a
51-paper as `primary` from its text alone when the text carries its title and
52-names this dataset and no other one, or when the archive says the paper
53-describes the dataset (`IsDescribedBy`) and the paper names no dataset at all.
54-Every other paper goes to an agent (`paper-match`,
55-[docs/agents/paper-match.md](agents/paper-match.md)), which reads the paper's
56-data statement and Methods and the dataset's archive metadata and file paths,
57-never its data, and writes each verdict with a reason and quoted evidence. The
58-runner (`chain.sh`) runs the match when main has none for the dataset and puts
[... 39 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '1,9p;37,41p;469,475p' paper/*.txt; grep -n -i -o ".\{150\}\(data are available\|data is available\|made available\|freely available\|shared\|repository\|github\|online at\|upon request\).\{150\}" paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

Decisive: the paper names the dataset by its title.

**Agent calls Bash**

```bash
cat >> papers/match/openneuro-ds001226.yaml <<'E'
  verdict: primary
  by: agent
  reason: >-
    The paper says all its data are at OpenNeuro under the name BTC_preop, which is this dataset's name.
    The groups (11 glioma, 14 meningioma, 11 control) and the MRI scans match the archive's description.
  evidence:
  - source: Methods, participants
    quote: All data used for this study are publicly available at OpenNeuro under the name BTC_preop
  - source: Methods, participants
    quote: We collected data from 11 glioma patients
  - source: archive metadata
    quote: Pre-operative data of 11 glioma patients, 14 meningioma patients and 11 control subjects that were used in the papers
E
python tools/paper_match.py validate papers/match/openneuro-ds001226.yaml; git status --short; cat papers/match/openneuro-ds001226.yaml
```

```
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
?? .zprofile
?? .zshrc
?? papers/match/openneuro-ds001226.yaml
?? scripts
# Whether each paper OpenNeuro:ds001226 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: openneuro
  id: ds001226
date: '2026-12-30'
papers:
- doi: 10.1523/eneuro.0083-18.2018
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/paper_match.py validate papers/match/openneuro-ds001226.yaml; echo "exit $?"; ls -la scripts | head
```

```
exit 0
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 30 19:33 scripts
```

**Agent**

**doi:10.1523/eneuro.0083-18.2018: `primary`**

- **Deciding evidence:** the Methods say "All data used for this study are publicly available at OpenNeuro under the name BTC_preop". BTC_preop is the name of ds001226. The cheap check missed this because the paper gives the name and not the accession number.
- **Supporting evidence:** the archive README cites this paper as one that used the data. Both list 11 glioma patients, 14 meningioma patients and 11 controls, with T1, resting-state fMRI and multishell diffusion scans.

The verdict is in `papers/match/openneuro-ds001226.yaml`, and the file passes validation. I opened no data files.

**Second paper in the README:** it also names Aerts et al. 2020, NeuroImage, doi:10.1016/j.neuroimage.2020.116738, on brain dynamics after tumor resection. The registry does not list it for this dataset, so I gave it no verdict. The README says the postoperative data are in a companion dataset, ds002080. A person may want to add the paper in triage.

## End of run

8 turns, 0 minutes, $0.26 at API prices, result: success.
