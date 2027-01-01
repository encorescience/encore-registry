# openneuro-ds003114 · paper-match · run 52936367312

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat papers/match/openneuro-ds003114.yaml; ls -la paper | head -50; grep -n -i "step 1" -A60 docs/pipeline.md | head -120; grep -n "ds003114" -B3 -A40 targets/openneuro.json | head -90
```

**Agent calls Bash**

```bash
f=paper/10.1371-journal.pone.0237032.txt; wc $f; head -c 30000 $f; grep -n -i "openneuro\|data avail\|ds00" $f
```

```
# Whether each paper OpenNeuro:ds003114 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: openneuro
  id: ds003114
date: '2026-12-31'
papers:
- doi: 10.1371/journal.pone.0237032
  relation: metadata
  checks:
    text: true
    title_in_text: true
    names_this: false
    names_others: []
total 116
drwxr-xr-x  2 runner runner  4096 Dec 31 09:13 .
drwxr-xr-x 20 runner runner  4096 Dec 31 09:13 ..
-rw-r--r--  1 runner runner 15857 Dec 31 09:13 10.1371-journal.pone.0237032.supp-pone.0237032.s004.docx
-rw-r--r--  1 runner runner 16237 Dec 31 09:13 10.1371-journal.pone.0237032.supp-pone.0237032.s005.docx
-rw-r--r--  1 runner runner 15929 Dec 31 09:13 10.1371-journal.pone.0237032.supp-pone.0237032.s006.docx
[... 49 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
f=paper/10.1371-journal.pone.0237032.txt; grep -n -i "participants\|subjects\|openneuro\|availab\|TR =\|ms,\|scanner\|repetition\|slices" $f | cut -c1-700; echo ----; head -45 $f | tail -30 | cut -c1-600; python3 - <<'E'
import json
d=json.load(open('targets/openneuro.json'))
def f(o):
    if isinstance(o,dict):
        if o.get('id')=='ds003114': print(json.dumps(o,indent=1)[:7000])
        else: [f(v) for v in o.values()]
    elif isinstance(o,list): [f(v) for v in o]
f(d)
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -sS -m 60 https://openneuro.org/crn/graphql -H 'content-type: application/json' --data '{"query":"{snapshot(datasetId:\"ds003114\",tag:\"1.0.1\"){readme description{Name Authors DatasetDOI ReferencesAndLinks Acknowledgements HowToAcknowledge Funding} summary{subjects sessions tasks modalities size totalFiles} files{filename size directory}}}"}' | head -c 9000; ls docs tools; grep -n -i "match" docs/pipeline.md | head -30
```

Result: the fetched text is not kept.

**Agent**

The evidence already points one way. I'll check the publisher's data statement, since the stored text has none, then write the verdict.

**Agent calls Bash**

```bash
sed -n 37,75p docs/pipeline.md; curl -sSL -m 60 "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7425921/fullTextXML" -o $TMPDIR/p.xml; wc -c $TMPDIR/p.xml; grep -o -i '.\{0,200\}\(data availab\|openneuro\|data are avail\|relevant data\).\{0,400\}' $TMPDIR/p.xml | head; curl -sSL -m 60 "https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0237032" | grep -o -i 'data availability.\{0,500\}' | head -3
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='papers/match/openneuro-ds003114.yaml'
s=open(p).read().rstrip('\n')+'''
  verdict: primary
  by: agent
  reason: The dataset's README says its data are the ones published in this paper, and its 49 subjects with one T1w and
    one BOLD file each match the 49 women the paper analysed with a structural and a resting-state scan.
  evidence:
  - source: archive metadata
    quote: All the data updated here are published in Plos One.
  - source: archive metadata
    quote: '"subjects": 49'
  - source: Results
    quote: Of the 49 remaining participants (mean age = 22.86 years, SD = 2.29; range
  - source: Methods, fMRI acquisition
    quote: The resting-state fMRI scanning was conducted on a 3-T Siemens scanner at the Functional MRI Lab.
'''
open(p,'w').write(s)
E
python tools/paper_match.py validate papers/match/openneuro-ds003114.yaml; cat papers/match/openneuro-ds003114.yaml; sed -n 49,74p paper/10.1371-journal.pone.0237032.txt | grep '^#'; git status --short
```

Result: the fetched text is not kept.

Result: not kept, because it reads the paper's text.

**Agent**

The paper's data statement names a different dataset, ds003008, so the verdict I wrote needs checking against that one.

**Agent calls Bash**

```bash
curl -sS -m 40 https://openneuro.org/crn/graphql -H 'content-type: application/json' --data '{"query":"{dataset(id:\"ds003008\"){id public created snapshots{tag created} latestSnapshot{tag readme description{Name Authors DatasetDOI ReferencesAndLinks} summary{subjects tasks modalities size totalFiles}}}}"}' | head -c 4000
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -sS -m 40 https://openneuro.org/crn/graphql -H 'content-type: application/json' --data '{"query":"{snapshot(datasetId:\"ds003008\",tag:\"1.0.1\"){readme description{Name Authors DatasetDOI ReferencesAndLinks} summary{subjects tasks modalities size totalFiles}}}"}' | head -c 4000
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
grep -rn "ds003008" targets papers docs --include=*.json --include=*.yaml --include=*.md | cut -c1-300 | head; curl -sSL -m 40 https://api.datacite.org/dois/10.18112/openneuro.ds003008.v1.0.1 | head -c 2500
```

**Agent calls Bash**

```bash
sed -n 1,200p docs/agents/paper-match.md; grep -n "data_in" tools/paper_match.py
```

Result: the fetched text is not kept.

```
You decide, for dataset {dataset} in the reproduction registry, whether each paper the archive links to it is the paper behind its data. The repository is checked out in the current directory. Read docs/pipeline.md, step 1, first. An attempt reproduces a paper's findings from the dataset; a paper whose findings rest on other data cannot be reproduced from it, and an attempt on it is wasted.

The match file is `papers/match/{folder}.yaml`. The cheap checks (tools/paper_match.py) have written it: a paper they settled has a verdict, `by: checks`; give each paper without a verdict one. You may correct a checks verdict when you find it wrong; then set `by: agent` and say why.

Papers the archive names, after papers/triage.yaml:
{papers}

What to read:
- Each paper's full text under `paper/` (`<doi with / as ->.txt`, with the PDF where there is one): the title page, the abstract, the Methods as far as which animals, sessions and recordings, and the Data availability (or Data Records, Code and data) section. When a paper has no text there, read its abstract and its data statement from the publisher or Europe PMC.
- The dataset's archive metadata: {metadata}. Its name, description, contributors, the relation it gives each paper, and its summary of subjects, species, techniques and sizes. You may list its file paths ({files}) to see subject and session names. Do not open or download any data file: the claims are written later by a reader who has not seen the data, and nothing in this run may tell it what the data hold.

Verdicts, one per paper:
- `primary`: the dataset is the paper's data, or the data a paper re-analyses: its findings rest on what the dataset holds.
- `partial`: the dataset holds part of the paper's data (some of its sessions, one of its modalities, one of its experiments) and some of its findings can be tested on it. Say which part in `reason`, and list the other datasets in `data_in` when the paper names them.
- `other_data`: a research paper whose finding
[... 18 more lines not kept]
```

**Agent**

OpenNeuro deleted ds003008 as a duplicate and redirects it to ds003114, so `primary` stands. I'll add that evidence to the file.

**Agent calls Bash**

```bash
python3 - <<'E'
p='papers/match/openneuro-ds003114.yaml'
s=open(p).read()
i=s.index('  verdict: primary')
s=s[:i]+'''  verdict: primary
  by: agent
  reason: The paper names OpenNeuro ds003008 as its data, and OpenNeuro deleted that entry as a duplicate and redirects
    it to this dataset. The README here cites this paper for its data, and the 49 subjects match the 49 women analysed.
  evidence:
  - source: Data Availability (publisher's page)
    quote: 'We have uploaded all the raw data to the OpenNeuro: Dataset DOI: 10.18112/openneuro.ds003008.v1.0.1'
  - source: archive metadata (OpenNeuro's reply for ds003008, redirect /datasets/ds003114)
    quote: 'Dataset ds003008 has been deleted. Reason: duplicate dataset.'
  - source: archive metadata (README)
    quote: All the data updated here are published in Plos One.
  - source: Results, Demographics
    quote: Of the 49 remaining participants
'''
open(p,'w').write(s)
E
python tools/paper_match.py validate papers/match/openneuro-ds003114.yaml; echo "exit $?"
python3 -c "import yaml;print(yaml.safe_load(open('papers/match/openneuro-ds003114.yaml'))['papers'][0])"
```

```
exit 0
{'doi': '10.1371/journal.pone.0237032', 'relation': 'metadata', 'checks': {'text': True, 'title_in_text': True, 'names_this': False, 'names_others': []}, 'verdict': 'primary', 'by': 'agent', 'reason': 'The paper names OpenNeuro ds003008 as its data, and OpenNeuro deleted that entry as a duplicate and redirects it to this dataset. The README here cites this paper for its data, and the 49 subjects match the 49 women analysed.', 'evidence': [{'source': "Data Availability (publisher's page)", 'quote': 'We have uploaded all the raw data to the OpenNeuro: Dataset DOI: 10.18112/openneuro.ds003008.v1.0.1'}, {'source': "archive metadata (OpenNeuro's reply for ds003008, redirect /datasets/ds003114)", 'quote': 'Dataset ds003008 has been deleted. Reason: duplicate dataset.'}, {'source': 'archive metadata (README)', 'quote': 'All the data updated here are published in Plos One.'}, {'source': 'Results, Demographics', 'quote': 'Of the 49 remaining participants'}]}
```

**Agent**

**doi:10.1371/journal.pone.0237032: `primary`**

- **Deciding evidence:** the paper's data statement names OpenNeuro ds003008, not ds003114. OpenNeuro has deleted ds003008 with the reason "duplicate dataset" and redirects it to ds003114, so this dataset is the paper's data.
- **Supporting evidence:** the dataset's README says "All the data updated here are published in Plos One" and cites this paper. Its 49 subjects match the 49 women the paper analysed.
- **Text gap:** the stored text in `paper/` has no data availability section, so the script's checks could not see the ds003008 link. I took the statement from the PLOS page and Europe PMC.
- **Not compared:** ds003008's own contents are no longer available, so its equivalence to ds003114 rests on OpenNeuro's redirect. DataCite still lists it with the same title and dataset authors.

`papers/match/openneuro-ds003114.yaml` passes validation. I opened no data files.

## End of run

12 turns, 1 minutes, $0.35 at API prices, result: success.
