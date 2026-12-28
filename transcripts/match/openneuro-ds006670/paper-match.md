# openneuro-ds006670 · paper-match · run 50760297636

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat papers/match/openneuro-ds006670.yaml; sed -n '/## 1/,/## 2/p' docs/pipeline.md | head -80; ls paper/ | grep -i fcaf422
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^#\|step 1\|Step 1" docs/pipeline.md | head -30; f=paper/10.1093-braincomms-fcaf422.txt; head -c 3000 $f; echo; grep -n -i "ds00667\|ds006663\|zenodo\|openneuro\|data availability" $f; python -c "
import json;d=json.load(open('targets/openneuro.json'));
import sys
items=d if isinstance(d,list) else d.get('datasets',d)
for x in (items if isinstance(items,list) else items.values()):
  if 'ds006670' in json.dumps(x): print(json.dumps(x,indent=1)[:3000])
"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 37,104p docs/pipeline.md; python -c "
import json;d=json.load(open('targets/openneuro.json'))
for x in d:
  if x['id']=='ds006670':
    x.pop('files',None); print(json.dumps(x,indent=1)[:3000])
"
```

```
Exit code 1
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
[... 54 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;d=json.load(open('targets/openneuro.json'))
print(type(d), list(d)[:5] if isinstance(d,dict) else '')
def walk(o):
  if isinstance(o,dict):
    if o.get('id')=='ds006670':
      fl=o.pop('files',[]); print(json.dumps(o,indent=1)[:3000]); print(sorted(set(f['path'].split('/')[0] for f in fl))[:80]); return
    for v in o.values(): walk(v)
  elif isinstance(o,list):
    for v in o: walk(v)
walk(d)
"
```

```
<class 'dict'> ['schema_version', 'archive', 'generated', 'source', 'note']
{
 "id": "ds006670",
 "name": "Adulthood in vivo MRI of C57BL6J mice: T1w, RARE T2w, PDw, MTw, DWI",
 "url": "https://openneuro.org/datasets/ds006670/versions/1.0.2",
 "doi": "10.18112/openneuro.ds006670.v1.0.2",
 "published_version": "1.0.2",
 "git_commit": "913452f16ff3f5c5e3220bb2ecdec57c337245c0",
 "versions": 3,
 "latest": true,
 "published": "2025-11-12",
 "license": "CC0",
 "bids_version": "1.10.1",
 "modalities": [
  "mri"
 ],
 "subjects": 38,
 "sessions": [],
 "tasks": [],
 "asset_count": 1136,
[... 120 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "cohort 2\|second cohort" paper/10.1093-braincomms-fcaf422.txt | head -40
```

Result: not kept, because it reads the paper's text.

**Agent**

The paper names this dataset as its Cohort 2 MRI data, while Cohort 1 (most findings) is in ds006663. That makes it partial. Writing the verdict.

**Agent calls Bash**

```bash
cat >> papers/match/openneuro-ds006670.yaml <<'EOF'
  verdict: partial
  by: agent
  reason: The paper's Data availability names this dataset as the raw MRI of Cohort 2, the second cohort of adult mice scanned in vivo for structural and diffusion MRI. Its main findings (longitudinal and ex vivo structure, fractional anisotropy, BOLD connectivity) rest on Cohort 1 in OpenNeuro ds006663, and its behaviour on videos in Zenodo, so only the Cohort 2 genotype and sex volume results can be tested here.
  evidence:
  - source: Data availability
    quote: https://openneuro.org/datasets/ds006670/versions/1.0.0 (Cohort 2, doi
  - source: Data availability
    quote: https://openneuro.org/datasets/ds006663/versions/1.0.1 (Cohort 1
  - source: Methods
    quote: followed by in vivo structural and diffusion MRI (note that MRI was not conducted in adolescence in this cohort)
  - source: archive metadata
    quote: 'Adulthood in vivo MRI of C57BL6J mice: T1w, RARE T2w, PDw, MTw, DWI'
  data_in:
  - OpenNeuro:ds006663
  - Zenodo:17100928
  - Zenodo:17107902
  - Zenodo:17113481
  - Zenodo:17113949
EOF
python tools/paper_match.py validate papers/match/openneuro-ds006670.yaml
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
python tools/paper_match.py validate papers/match/openneuro-ds006670.yaml; echo exit=$?
```

```
exit=0
```

**Agent**

I gave the one paper the archive links to OpenNeuro:ds006670 the verdict `partial`. The match file passes validation.

**doi:10.1093/braincomms/fcaf422** (Complement receptor *C3ar1* deficiency, Brain Communications): **partial**
- **What decided it:** the paper's Data availability section names this dataset as one cohort's data: "https://openneuro.org/datasets/ds006670/versions/1.0.0 (Cohort 2, ...)".
- **What this dataset holds:** the MRI of the second cohort, adult mice scanned in vivo with structural and diffusion MRI. That matches the archive metadata: 38 mouse subjects with T1w, T2w, PDw, MTw and DWI scans.
- **What can be tested here:** only the Cohort 2 results. These are the null genotype effect on regional brain volume and the adult sex differences in Supplemental Fig. 5. The paper leaves out Cohort 2 fractional anisotropy "for brevity (null results)".
- **Where the rest of the data are:** most of the paper's findings rest on Cohort 1, whose MRI is in OpenNeuro:ds006663. That covers the longitudinal adolescent and adult scans, the ex vivo structure, fractional anisotropy and BOLD connectivity. The behaviour videos are in Zenodo 17100928, 17107902, 17113481 and 17113949. All five are listed under `data_in`.

I kept the `checks` block the script wrote.

## End of run

8 turns, 0 minutes, $0.27 at API prices, result: success.
