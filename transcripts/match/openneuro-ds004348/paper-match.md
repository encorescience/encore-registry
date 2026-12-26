# openneuro-ds004348 · paper-match · run 51954200493

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat papers/match/openneuro-ds004348.yaml; ls -la paper | grep -i 0400; grep -n -i "step 1\|^## \|^### " docs/pipeline.md; grep -n -A40 ds004348 targets/openneuro.json | cut -c1-2500 | head -80
```

```
# Whether each paper OpenNeuro:ds004348 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: openneuro
  id: ds004348
date: '2026-12-26'
papers:
- doi: 10.1186/s12938-017-0400-5
  relation: metadata
  checks:
    text: true
    title_in_text: true
    names_this: false
    names_others: []
-rw-r--r--  1 runner runner 38325 Dec 26 13:32 10.1186-s12938-017-0400-5.txt
10:## Steps
37:## Paper match
105:## Access
115:## Accounts
131:## A paper with several datasets
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
f=paper/10.1186-s12938-017-0400-5.txt; wc $f; head -c 22000 $f; echo; echo =======; grep -n -i -A8 "availab\|openneuro" $f | tail -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -s https://openneuro.org/crn/graphql -H 'Content-Type: application/json' -d '{"query":"{snapshot(datasetId:\"ds004348\",tag:\"1.0.5\"){readme description{Name Authors ReferencesAndLinks DatasetDOI Acknowledgements HowToAcknowledge} summary{subjects sessions tasks modalities size totalFiles} files{filename directory}}}"}' | head -c 9000
```

Result: the fetched text is not kept.

**Agent**

The evidence is clear. I'll read the format rules before writing the verdict.

**Agent calls Bash**

```bash
sed -n 37,104p docs/pipeline.md; python - <<'E'
p='papers/match/openneuro-ds004348.yaml'
s=open(p).read().rstrip('\n')+'''
  verdict: primary
  by: agent
  reason: The dataset holds the one-night partial PSG and ear-EEG recordings of nine healthy subjects that the paper reports, and its README names this paper as the description of the data. The paper links an earlier download of the same recordings at eareeg.org, from before the OpenNeuro release.
  evidence:
  - source: archive metadata
    quote: "The data set was previously described in the paper: https://doi.org/10.1186/s12938-017-0400-5"
  - source: archive metadata
    quote: "The data set contains nightly EEG recordings from 9 healthy participants"
  - source: Background
    quote: "This paper is based on a new dataset comprising nine healthy subjects recorded simultaneously with both PSG and ear-EEG for one night."
  - source: Availability of data and materials
    quote: "All sleep measurements described in this paper are available for download at URL: http://www.eareeg.org/SleepData_2017/sleep.zip"
'''
open(p,'w').write(s)
E
python tools/paper_match.py validate papers/match/openneuro-ds004348.yaml; git status --short; cat papers/match/openneuro-ds004348.yaml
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
[... 86 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/paper_match.py validate papers/match/openneuro-ds004348.yaml; echo "exit $?"
```

```
exit 0
```

**Agent**

**doi:10.1186/s12938-017-0400-5, "Automatic sleep staging using ear-EEG": `primary`**

- **Deciding evidence:** the dataset's README says "The data set was previously described in the paper: https://doi.org/10.1186/s12938-017-0400-5".
- **Recordings match:** the paper rests on "nine healthy subjects recorded simultaneously with both PSG and ear-EEG for one night". The dataset lists nine subjects, one session each, with partial PSG and ear-EEG.
- **Data statement:** the paper does not name the OpenNeuro dataset. It links a download at eareeg.org (`SleepData_2017/sleep.zip`), which I take to be an earlier copy of the same recordings. I did not open or compare the two copies.

The verdict is in `papers/match/openneuro-ds004348.yaml`, and the file passes validation (exit 0). I opened no data files and committed nothing.

## End of run

6 turns, 0 minutes, $0.24 at API prices, result: success.
