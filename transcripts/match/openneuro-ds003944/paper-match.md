# openneuro-ds003944 · paper-match · run 53108266124

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat papers/match/openneuro-ds003944.yaml; ls -la paper; grep -n -i -A40 "step 1\|^## 1" docs/pipeline.md | head -120; python - <<'E'
import json
d=json.load(open('targets/openneuro.json'))
def f(x):
    if isinstance(x,dict):
        if any(isinstance(v,str) and 'ds003944' in v for v in x.values()): print(json.dumps(x,indent=1)[:5000]); return
        for v in x.values(): f(v)
    elif isinstance(x,list):
        for v in x: f(v)
f(d)
E
```

```
# Whether each paper OpenNeuro:ds003944 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: openneuro
  id: ds003944
date: '2027-01-01'
papers:
- doi: 10.1007/s10548-026-01249-9
  relation: given
  checks:
    text: true
    title_in_text: true
    names_this: true
    names_others:
    - OpenNeuro:ds003947
total 6072
drwxr-xr-x  2 runner runner    4096 Jan  1 08:04 .
drwxr-xr-x 20 runner runner    4096 Jan  1 08:04 ..
-rw-r--r--  1 runner runner 6133540 Jan  1 08:04 10.1007-s10548-026-01249-9.supp-10548_2026_1249_MOESM1_ESM.docx
-rw-r--r--  1 runner runner   69791 Jan  1 08:04 10.1007-s10548-026-01249-9.txt
[... 198 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "openneuro\|ds00394\|data availab\|participants\|first-episode\|resting\|channel" paper/10.1007-s10548-026-01249-9.txt | cut -c1-400 | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '29,49p' paper/10.1007-s10548-026-01249-9.txt; grep -n -i "salisbury" paper/10.1007-s10548-026-01249-9.txt | cut -c1-500; grep -n -i "paper_match\|papers/match\|partial" docs/pipeline.md | cut -c1-900; grep -l "verdict: partial" papers/match/* | head -2 | xargs cat; python - <<'E'
import json
def f(x):
    if isinstance(x,dict):
        if x.get('id')=='ds003947': print({k:x.get(k) for k in('name','subjects','tasks','papers')}); return
        for v in x.values(): f(v)
    elif isinstance(x,list):
        for v in x: f(v)
f(json.load(open('targets/openneuro.json')))
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -sS -m 60 https://openneuro.org/crn/graphql -H 'content-type: application/json' -d '{"query":"{snapshot(datasetId:\"ds003944\",tag:\"1.0.1\"){readme description{Name Authors ReferencesAndLinks DatasetDOI Acknowledgements Funding} summary{subjects tasks modalities}}}"}'
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat >> papers/match/openneuro-ds003944.yaml <<'E'
  verdict: partial
  by: agent
  reason: The paper re-analyses resting EEG pooled from two OpenNeuro datasets, this one (82 subject entries, the first sample plus ten labelled as from the second) and ds003947 (61 subjects). Its patient and control comparisons can be tested on this part, but its reported numbers rest on the pooled 78 patients and 60 controls. The paper text does not say which subjects came from which dataset.
  evidence:
  - source: Data Availability
    quote: "The EEG data analyzed in this study are publicly available from the OpenNeuro database ( https://doi.org/10.18112/OPENNEURO.DS003944.V1.0.1 and https://doi.org/10.18112/OPENNEURO.DS003947.V1.0.1 )."
  - source: Methods, Participants
    quote: "The dataset comprised 78 individuals with FEP (23 female; mean age 22.9 ± 4.8 years) and 60 age-matched CTR"
  - source: archive metadata
    quote: "The first collected sample of EEG data is provided here."
  data_in:
  - OpenNeuro:ds003947
E
python tools/paper_match.py validate papers/match/openneuro-ds003944.yaml; sed -n 45,66p docs/pipeline.md; git status --short
```

```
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
never its data, and writes each verdict with a reason and quoted evidence. The
runner (`chain.sh`) runs the match when main has none for the dataset and puts
it straight on main (`tools/runner/merge_match.sh`).

An attempt uses the paper triage names, else the first `primary` paper, else
the first `partial` one. A dataset left with no usable paper is held: the chain
stops and opens an issue, and the runner takes it no more, until a person reads
the verdicts and either confirms them (`confirmed: true` on each) or corrects
one (`verdict`, with `by:` their name). A confirmed one shows on the site as "No
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/paper_match.py validate papers/match/openneuro-ds003944.yaml; echo "exit $?"
```

```
exit 0
```

**Agent**

**doi:10.1007/s10548-026-01249-9** ("What Static Connectivity Misses"): `partial`

- **Deciding evidence:** the Data Availability section names two OpenNeuro datasets as the source of the EEG data it analyses, ds003944 (this one) and ds003947.
- **What matches:** the paper's recordings are 5-minute resting EEG on a 60-channel cap with the Elekta Neuromag Vectorview system, in first-episode psychosis patients and controls. The archive README describes the same setup.
- **Why not `primary`:** the paper pools 78 patients and 60 controls. This dataset has 82 subject entries, and ds003947, listed in `data_in`, has 61. The patient and control comparisons can be tested here, but the exact reported numbers need both datasets.
- **Uncertain:** the main text does not say which subjects came from which dataset. I did not read the supplement.

**Possible overlap between the datasets:** the README says ten subjects with an "A" suffix (such as sub-2140A) come from the second sample. Some numbers appear both with and without the suffix (such as 2174 and 2174A), so the 82 entries may not be 82 different people.

**Another candidate paper:** the archive's reference list also cites Phalen et al. 2020, on resting-state alpha networks in first-episode schizophrenia, by an overlapping author group. It is not among the papers I was given, so I did not judge it, but it may be worth a look at triage.

The match file passes validation.

## End of run

7 turns, 0 minutes, $0.25 at API prices, result: success.
