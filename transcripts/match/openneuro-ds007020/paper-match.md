# openneuro-ds007020 · paper-match · run 51925867758

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat papers/match/openneuro-ds007020.yaml; ls -la paper/; grep -n -i "step 1" -A60 docs/pipeline.md | head -150; grep -n "2025.100409" -B5 -A15 papers/triage.yaml; python3 - <<'E'
import json
d=json.load(open('targets/openneuro.json'))
def f(o):
    if isinstance(o,dict):
        if any(isinstance(v,str) and 'ds007020' in v for v in o.values()): print(json.dumps(o,indent=1)[:6000]); return
        for k,v in o.items():
            if 'ds007020' in k: print(k,json.dumps(v,indent=1)[:6000])
            else: f(v)
    elif isinstance(o,list):
        for v in o: f(v)
f(d)
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat paper/*.txt | head -c 26000; echo; echo =====; grep -n -i -E "openneuro|data availab|available at|narayanan|predict.*org|accession" paper/*.txt | cut -c1-600; echo; grep -n -i -A60 "1\. " docs/pipeline.md | head -90
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -sS -m 60 https://openneuro.org/crn/graphql -H 'Content-Type: application/json' -d '{"query":"{snapshot(datasetId:\"ds007020\",tag:\"1.0.0\"){description{Name Authors ReferencesAndLinks DatasetDOI Acknowledgements HowToAcknowledge} readme summary{subjects sessions tasks modalities totalFiles}}}"}'
```

Result: the fetched text is not kept.

**Agent**

The evidence points clearly one way. I'll read the pipeline step before writing the verdict.

**Agent calls Bash**

```bash
grep -n -i "match\|^#" docs/pipeline.md | cut -c1-900 | head -60
```

```
1:# The pipeline
10:## Steps
14:| 1 | Triage and paper match | yes | a person (triage); script, then an agent where the script cannot decide, in the `papers` environment (paper match) | `papers/triage.yaml`: a person's corrections to the papers a target names; `papers/match/<folder>.yaml`: whether each paper left is the paper behind the data |
37:## Paper match
47:in `papers/triage.yaml`) gets a verdict in `papers/match/<folder>.yaml`:
50:`background`, `not_a_paper` or `wrong_doi`. `tools/paper_match.py` settles a
54:Every other paper goes to an agent (`paper-match`,
55:[docs/agents/paper-match.md](agents/paper-match.md)), which reads the paper's
58:runner (`chain.sh`) runs the match when main has none for the dataset and puts
59:it straight on main (`tools/runner/merge_match.sh`).
66:matching paper"; the paper's data, when `data_in` names a dataset, may be a
70:To fill in the matches for every target, attempted or not, run a runner with
71:`MATCH_ONLY=1` (`tools/runner/run_queue.sh`).
105:## Access
115:## Accounts
131:## A paper with several datasets
136:- **Before an attempt.** The runner's chain looks for every target that names the paper and has no paper match
137:  yet, and runs their paper matches first (`tools/runner/describe.py siblings`). A dataset that matches is listed
149:## The paper store
174:## State
```

**Agent calls Bash**

```bash
cat >> papers/match/openneuro-ds007020.yaml <<'E'
  verdict: primary
  by: agent
  reason: >-
    The dataset is the paper's cohort, 94 Parkinson's disease patients from Iowa with one resting-state
    EEG each and a living or deceased label, shared by the paper's authors. The dataset's README says it
    leaves out all other clinical information, so the correlations with time to death and the comparisons
    of age, UPDRS III and MoCA may not be testable from it.
  evidence:
  - source: Methods, Participants
    quote: We recruited 94 PD patients from the University of Iowa Movement Disorders Clinic between 2017 and 2021.
  - source: Data availability
    quote: 'Deidentified data for each patient, along with essential analysis codes and detailed results, will be made available post-publication at: https://narayanan.lab.uiowa.edu and OpenNeuro.'
  - source: archive metadata
    quote: This dataset was originally used to evaluate whether resting-state EEG can help distinguish subjects who were later deceased from those who remained living (mortality classification).
  - source: archive metadata
    quote: No other demographic or clinical information (age, cognition, UPDRS, disease duration, etc.) is included per data-sharing guidelines.
E
python tools/paper_match.py validate papers/match/openneuro-ds007020.yaml; git status --short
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
?? papers/match/openneuro-ds007020.yaml
?? scripts
```

**Agent calls Bash**

```bash
sed -n 37,75p docs/pipeline.md; python tools/paper_match.py validate papers/match/openneuro-ds007020.yaml; echo "exit $?"
```

```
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
`background`, `not_a_paper` or `wrong_doi`. `tools/paper_match.py` settles a
paper as `primary` from its text alone when the text carries its title and
names this dataset and no other one, or when the archive says the paper
describes the dataset (`IsDescribedBy`) and the paper names no dataset at all.
Every other paper goes to an agent (`paper-match`,
[docs/agents/paper-match.md](agents/paper-match.md)), which reads the paper's
data statement and Methods and the dataset's archive metadata and file paths,
[... 20 more lines not kept]
```

**Agent**

**doi:10.1016/j.prdoa.2025.100409 ("Linear predictive coding electroencephalography algorithms predict mortality in Parkinson's disease"): `primary`**

- **Deciding evidence:** the archive README says the dataset "was originally used to evaluate whether resting-state EEG can help distinguish subjects who were later deceased from those who remained living (mortality classification)". That is the paper's own analysis.
- **Cohort:** the paper recruited 94 Parkinson's disease patients at the University of Iowa, and the dataset has 94 subjects, all with `PD` IDs. Both describe resting-state EEG at 500 Hz.
- **Authors and data statement:** all four dataset authors are on the paper. Its data statement promises the data on OpenNeuro, but gives no accession number.

**Limits for the claims**
- **Missing clinical data:** the README says only the living or deceased label is shared, with no age, cognition, UPDRS or disease duration. The mortality classification should be testable. The correlations with time to death and the clinical comparisons may not be. I noted this in `reason`.
- **README discrepancy:** it also mentions "age-matched healthy control subjects", but the subject count and IDs match the paper's patient-only cohort. I did not record this in the file.

`papers/match/openneuro-ds007020.yaml` passes validation. I opened no data files and committed nothing.

## End of run

7 turns, 0 minutes, $0.27 at API prices, result: success.
