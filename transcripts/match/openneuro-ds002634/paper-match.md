# openneuro-ds002634 · paper-match · run 52907299713

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat papers/match/openneuro-ds002634.yaml; ls -la paper; grep -n -i -A40 "step 1\|^## 1\|^### 1" docs/pipeline.md | head -120; grep -n -A45 "ds002634" targets/openneuro.json | head -120
```

```
# Whether each paper OpenNeuro:ds002634 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: openneuro
  id: ds002634
date: '2026-12-31'
papers:
- doi: 10.1093/cercor/bhaa182
  relation: metadata
  checks:
    text: true
    title_in_text: true
    names_this: false
    names_others: []
total 5160
drwxr-xr-x  2 runner runner    4096 Dec 31 05:28 .
drwxr-xr-x 20 runner runner    4096 Dec 31 05:29 ..
-rw-r--r--  1 runner runner 5200995 Dec 31 05:28 10.1093-cercor-bhaa182.supp-EMS122731-supplement-Supplementary_Data.docx
-rw-r--r--  1 runner runner   73649 Dec 31 05:28 10.1093-cercor-bhaa182.txt
35125:   "id": "ds002634",
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "openneuro\|ds00\|data availab\|participants\|subjects\|3T\|7T\|deposited\|publicly" paper/*bhaa182*.txt | head -80; head -c 5000 paper/*bhaa182*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 35171,35330p targets/openneuro.json; grep -n -i "match" docs/pipeline.md | head -40; grep -n -i "Data and code\|available at\|git.fmrib\|repository\|Acknowledg\|Funding" paper/*.txt; python3 -c "import re;t=open('paper/10.1093-cercor-bhaa182.txt').read();i=t.find('MPM');print(t[i-1500:i+1500])"; ls papers/match | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -sS -m 60 https://openneuro.org/crn/graphql -H 'Content-Type: application/json' -d '{"query":"{snapshot(datasetId:\"ds002634\",tag:\"3.0.0\"){readme description{Name Authors ReferencesAndLinks DatasetDOI Acknowledgements HowToAcknowledge Funding} summary{subjects sessions tasks modalities} files{filename directory}}}"}' | head -c 9000
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat >> papers/match/openneuro-ds002634.yaml <<'E'
  verdict: primary
  by: agent
  reason: The dataset's README names this paper as one of its main data papers and maps the paper's figures to its files, and the 20 subjects, the two speech tasks and the scan types agree. The raw scans of the separate hand localizer task are not among the dataset's listed tasks, so the hand activation maps cannot be recomputed from raw data.
  evidence:
  - source: archive metadata
    quote: "Data related to Eichert et al. 2020 Cerebral Cortex"
  - source: archive metadata
    quote: "task: 'ArtVoc' for the basic localizer task and 'Factorial' for the syllable production task"
  - source: Results
    quote: "We acquired fMRI data in 20 subjects during performance of two tasks"
  - source: Notes, code availability
    quote: "All processing code is available from the Wellcome Centre for Integrative Neuroimaging’s GitLab"
E
python tools/paper_match.py validate papers/match/openneuro-ds002634.yaml; tail -25 papers/match/openneuro-ds002634.yaml; sed -n 262,290p paper/*.txt; sed -n 37,75p docs/pipeline.md; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -i 's/source: Notes, code availability/source: Code Availability/' papers/match/openneuro-ds002634.yaml
python tools/paper_match.py validate papers/match/openneuro-ds002634.yaml; echo "exit $?"
python3 - <<'E'
import json
def f(o):
    if isinstance(o,dict):
        if o.get("id")=="ds002634": return o
        o=o.values()
    elif not isinstance(o,list): return
    for x in o:
        r=f(x)
        if r: return r
d=f(json.load(open('targets/openneuro.json')))
print([(k,v.get('files')) for k,v in d['layout'].items() if not k.startswith('derivatives')]); print({k:v for k,v in d.items() if k not in('layout','validation')})
E
```

```
exit 0
[('CHANGES', 1), ('README', 1), ('T1w.json', 20), ('T1w.nii.gz', 20), ('T2w.json', 20), ('T2w.nii.gz', 20), ('biopac.mat', 20), ('bold.json', 40), ('bold.nii.gz', 40), ('dataset_description.json', 1), ('dwi.bval', 40), ('dwi.bvec', 40), ('dwi.json', 40), ('dwi.nii', 40), ('events.json', 2), ('events.tsv', 40), ('magnitude1.json', 20), ('magnitude1.nii.gz', 20), ('phasediff.json', 20), ('phasediff.nii.gz', 20), ('sbref.json', 40), ('sbref.nii.gz', 40)]
{'id': 'ds002634', 'name': 'Project_larynx', 'url': 'https://openneuro.org/datasets/ds002634/versions/3.0.0', 'doi': '10.18112/openneuro.ds002634.v3.0.0', 'published_version': '3.0.0', 'git_commit': 'e040ef5a530a1e4af1efafb5fe74bdeb063271ed', 'versions': 6, 'latest': True, 'published': '2020-12-18', 'license': 'CC0', 'bids_version': '1.2.2', 'modalities': ['mri'], 'subjects': 20, 'sessions': [], 'tasks': ['ArtVoc', 'Factorial'], 'asset_count': 980, 'size_gb': 30.8208, 'snapshot_size_gb': 29.4945, 'data_standards': ['BIDS', 'MATLAB', 'NIfTI'], 'events': 40, 'derivatives': ['anat', 'beh', 'func', 'group'], 'files': [{'path': 'CHANGES', 'size': 317, 'id': '3432acd906a7fe678cc70acfdd9148776dd61b54', 'git_sha1': '3432acd906a7fe678cc70acfdd9148776dd61b54'}, {'path': 'README', 'size': 5854, 'id': '4f16393279b16463fbc697dfcfd93717414a9c6d', 'git_sha1': '4f16393279b16463fbc697dfcfd93717414a9c6d'}, {'path': 'dataset_description.json', 'size': 1408, 'id': '101114f0fe29c8bde8f6e5768adb4a96fff4ee4c', 'git_sha1': '101114f0fe29c8bde8f6e5768adb4a96fff4ee4c'}, {'path': 'task-ArtVoc_events.json', 'size': 123, 'id': 'dfe0f8dc54370aff819f0c715aa90c11b96fbc9e', 'git_sha1': 'dfe0f8dc54370aff819f0c715aa90c11b96fbc9e'}, {'path': 'task-Factorial_events.json', 'size': 123, 'id': 'dfe0f8dc54370aff819f0c715aa90c11b96fbc9e', 'git_sha1': 'dfe0f8dc54370aff819f0c715aa90c11b96fbc9e'}], 'readme': True, 'species': ['Human'], 'approaches': [], 'keywords': [], 'papers': [{'doi': '10.1093/cercor/bhaa182', 'title': 'Mapping Human Laryngeal Motor Cort
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import re
p='papers/match/openneuro-ds002634.yaml'
s=open(p).read()
s=re.sub(r"  reason: .*\n","  reason: The dataset's README names this paper as one of its main data papers and maps the paper's figures to its files, and the 20 subjects and two speech tasks agree. The hand localizer scans and raw multiparameter mapping images are not in the file list, which has the multiparameter maps only as derived surface files.\n",s)
open(p,'w').write(s)
E
python tools/paper_match.py validate papers/match/openneuro-ds002634.yaml; echo "exit $?"; grep reason papers/match/openneuro-ds002634.yaml
```

```
exit 0
  reason: The dataset's README names this paper as one of its main data papers and maps the paper's figures to its files, and the 20 subjects and two speech tasks agree. The hand localizer scans and raw multiparameter mapping images are not in the file list, which has the multiparameter maps only as derived surface files.
```

**Agent**

**doi:10.1093/cercor/bhaa182, "Mapping Human Laryngeal Motor Cortex during Vocalization": `primary`** (`by: agent`)

- **Deciding evidence:** the dataset's README lists this paper among its "Main data papers". It has a section, "Data related to Eichert et al. 2020 Cerebral Cortex", that maps Figures 1C to 5 to files in the dataset.
- **Agreement with the paper:** both have 20 subjects and the same two speech tasks. `ArtVoc` is the basic localizer and `Factorial` is the syllable production task. First author Eichert and senior author Watkins are the dataset's named authors.
- **Why the checks could not settle it:** the paper has no data availability section and never names the dataset. Its only statement is on code, which points to the same `project_larynx` GitLab project the README links.

**Limits for the attempt:**
- The hand localizer scans are not in the dataset's file list, so the hand activation cannot be recomputed from raw scans.
- The raw multiparameter mapping images are not listed either. Those maps are there only as derived surface files, so findings on them must start from the derivatives.

**Other papers in the README:** it also names two main data papers that the registry does not link to this dataset. I did not judge them, since they were not on the list:
- doi:10.7554/eLife.53232
- doi:10.1007/s00429-020-02180-w

The match file passes validation. I opened no data files.

## End of run

8 turns, 1 minutes, $0.35 at API prices, result: success.
