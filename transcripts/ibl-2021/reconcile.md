# ibl-2021 · reconcile · run 48971398123

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; grep -n "^#" docs/protocol.md | head -80; ls; ls entries/ibl-2021 earlier-entry attempts | head -50
```

```
Sat Dec 12 12:02:18 UTC 2026
1:# Protocol for an attempt
43:## Reader
45:### 1. Get the paper
59:### 2. Read the paper's code
69:### 3. Write the claims file
165:### 4. Data from outside the paper's own recordings
173:### 5. Check
186:### 6. Answer questions
199:## Author
215:### 1. Establish what can be tested
374:### 2. Check the data against its description
398:### 3. Write the entry
483:### 4. Lock, check and run
503:### 5. Record the attempt
639:### 6. Hand over for verification
677:## Repeat attempts
743:## Local and remote datasets
766:## Verifier
770:### Round 1: without the author's conclusions
[... 82 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 677,
 "limit": 90
}
```

```
677	## Repeat attempts
678	
679	When a dataset changes after an attempt, for example after its owners fix
680	what an attempt found, or when the protocol changes, a new attempt tests the
681	dataset again. It is made blind: it is an attempt in its own right, not a
682	check of the one before it.
683	
684	- **Blind.** The author's runs (author, author-answers and each
685	  author-revise) see no earlier attempt on the dataset: not its record, entry,
686	  questions, transcripts or notes, and not the repository's history.
687	  `tools/blind.sh` takes them out of the checkout before each run and puts
688	  them back after it, and the run may not fetch the registry's website. The
689	  author keeps the claims file, unless the earlier attempt is deprecated and
690	  a reader wrote it again, and writes a new entry under the same name, a new
691	  notebook from scratch, and the record under the next number (`-02`). The
692	  verifiers see only this attempt, as always. Each finding is recorded as the
693	  attempt found it, with nothing about earlier attempts in its statement.
694	- **Reconcile.** Once the attempt is verified, a separate run, `reconcile`
695	  (`docs/agents/reconcile.md`), compares it with the attempt before it and
696	  writes a `reconciliation` block in the new record. It first checks, with
[... 70 more lines not kept]
```

**Agent calls Bash**

```bash
ls entries/ibl-2021 earlier-entry; cat attempts/ibl-2021-02.yaml; echo ----; cat attempts/ibl-2021-01.yaml
```

```
<persisted-output>
Output too large (138.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/94008ba8-5e2b-4d95-ad89-b86ad9029d70/tool-results/b5ucyxvo9.txt

Preview (first 2KB):
earlier-entry:
README.md
entry.yaml
ibl_behavior.py
reproduce_ibl_2021.ipynb
requirements.in
requirements.lock.txt

entries/ibl-2021:
README.md
entry.yaml
ibl_2021.ipynb
ibl_behavior.py
requirements.in
requirements.lock.txt
schema_version: 3
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
wc -l attempts/ibl-2021-0*.yaml; grep -n "^[a-z_]*:" attempts/ibl-2021-02.yaml attempts/ibl-2021-01.yaml
```

```
1107 attempts/ibl-2021-01.yaml
  1250 attempts/ibl-2021-02.yaml
  2357 total
attempts/ibl-2021-02.yaml:1:schema_version: 3
attempts/ibl-2021-02.yaml:2:id: ibl-2021-02
attempts/ibl-2021-02.yaml:3:datasets:
attempts/ibl-2021-02.yaml:9:paper: doi:10.7554/elife.63711
attempts/ibl-2021-02.yaml:10:date: '2026-12-12'
attempts/ibl-2021-02.yaml:11:entry: ibl-2021
attempts/ibl-2021-02.yaml:12:provenance:
attempts/ibl-2021-02.yaml:23:inputs:
attempts/ibl-2021-02.yaml:28:outcomes:
attempts/ibl-2021-02.yaml:629:findings:
attempts/ibl-2021-02.yaml:702:verifications:
attempts/ibl-2021-01.yaml:1:schema_version: 3
attempts/ibl-2021-01.yaml:2:id: ibl-2021-01
attempts/ibl-2021-01.yaml:3:datasets:
attempts/ibl-2021-01.yaml:9:paper: doi:10.7554/elife.63711
attempts/ibl-2021-01.yaml:10:date: 2026-10-22
attempts/ibl-2021-01.yaml:11:entry: ibl-2021
[... 6 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/ibl-2021-01.yaml",
 "offset": 1,
 "limit": 556
}
```

```
1	schema_version: 3
2	id: ibl-2021-01
3	datasets:
4	- archive: dandi
5	  id: "000045"
6	  version: 0.211209.1413
7	  doi: 10.48324/dandi.000045/0.211209.1413
8	  relation: primary
9	paper: doi:10.7554/elife.63711
10	date: 2026-10-22
11	entry: ibl-2021
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code (GitHub Actions)
18	    model: claude-opus-5-5
19	    protocol: pilot-10
20	  runner:
[... 536 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/ibl-2021-01.yaml",
 "offset": 1060
}
```

```
1060	    outcome: reproduced
1061	    reason: "Agrees; the outcome matches round 1 and the re-executed outputs support it."
1062	    response: "No change of outcome."
1063	  - claim: fig5s1c-updating-by-contrast
1064	    agrees: true
1065	    outcome: reproduced
1066	    reason: "Agrees; the outcome matches round 1 and the re-executed outputs support it."
1067	    response: "No change of outcome."
1068	  - claim: session-end-criteria
1069	    agrees: true
1070	    outcome: not_reproduced
1071	    reason: "Agrees. B7 resolved by a variant, 5,734 of 6,539 meet a criterion (cell 130). The record's
1072	      \"Per training day, 5,683 of 6,435 met a criterion\" uses a count that cell 130 labels \"met (status or
1073	      90 min)\", so the 90-minute rule is included; also the criterion defines the count per training day
1074	      while the notebook decides on the per-session count. The outcome is the same either way."
1075	    response: "No change of outcome. The record now says the per-day count includes days whose sessions
1076	      lasted 90 minutes or more, and that the outcome is decided on the per-session count, with the same
1077	      outcome either way."
1078	findings_review:
1079	  date: 2026-11-19
[... 29 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/ibl-2021-02.yaml",
 "offset": 1,
 "limit": 702
}
```

```
1	schema_version: 3
2	id: ibl-2021-02
3	datasets:
4	- archive: dandi
5	  id: '000045'
6	  version: 0.211209.1413
7	  doi: 10.48324/dandi.000045/0.211209.1413
8	  relation: primary
9	paper: doi:10.7554/elife.63711
10	date: '2026-12-12'
11	entry: ibl-2021
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-20
20	  runner:
[... 682 more lines not kept]
```

**Agent calls Bash**

```bash
tools/blind.sh audit ibl-2021; echo; ls docs/agents; python -c "
import json;s=json.load(open('schemas/attempt.schema.json'));
import sys
def find(o,path=''):
    if isinstance(o,dict):
        for k,v in o.items():
            if k=='reconciliation': print(path, json.dumps(v,indent=1)[:6000])
            find(v,path+'/'+k)
find(s)"
```

```
transcripts/ibl-2021/author-report.md:3:I saw no earlier attempt's results. The claims file does mention attempt ibl-2021-01 twice: the lab-link claim says that attempt's author added it, and the file cites "answers of 2026-10-22". That reveals the earlier attempt's existence and some method choices, but no results.
transcripts/ibl-2021/author-revise-1.md:50:9:([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
transcripts/ibl-2021/author-revise-2.md:84:9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
transcripts/ibl-2021/author.md:25:([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
transcripts/ibl-2021/author.md:53:10	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
transcripts/ibl-2021/author.md:3788:                "runner": {"platform": "GitHub Actions", "url": "https://github.com/encorescience/encore-registry/actions/runs/48907750385"}},
transcripts/ibl-2021/author.md:4159:I saw no earlier attempt's results. The claims file does mention attempt ibl-2021-01 twice: the lab-link claim says that attempt's author added it, and the file cites "answers of 2026-10-22". That reveals the earlier attempt's existence and some method choices, but no results.

answer.md
author-again.md
author-answers.md
author-revise-3.md
author-revise.md
author.md
claims-check.md
claims.md
paper-match.md
reconcile.md
recorder.md
verifier-1.md
[... 146 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "ibl-2021-01\|2026-10-22\|earlier attempt" claims/ibl-2021* -r | head; ls transcripts/ibl-2021/; sed -n 1,10p transcripts/ibl-2021/author-report.md; grep -n "ibl-2021-01\|earlier-entry\|attempts/ibl-2021-01\|git log\|git show" transcripts/ibl-2021/*.md | head -30
```

```
3:# Written by an agent (model "claude-opus-5-5", Claude Code in GitHub Actions), 2026-10-22, under
53:#   dataset carries, if any; otherwise recomputed from the trials (answers of 2026-10-22). The
84:#   2026-10-22).
89:#   selects those days (answer of 2026-10-22).
104:#   reading, and 8 (blocked where a lab has fewer) is the code's (answer of 2026-10-22).
137:    per the header (answers of 2026-10-22): trials completed are all trials; a mouse is proficient
272:    training days otherwise, with P1 as in the header (answer of 2026-10-22): "all contrasts
326:    sessions with all their trials, header; answer of 2026-10-22) with more than 100
665:    Subsample size per the Methods' rule (header, Lab classifier; answer of 2026-10-22): the
717:    stated) is reported. Added by the author of attempt ibl-2021-01 (protocol, Author, step
attempt-01
author-report.md
author-revise-1-report.md
author-revise-1.md
author-revise-2-report.md
author-revise-2.md
author-revise-3-report.md
author-revise-3.md
author.md
verifier-1-report.md
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "questions/ibl\|attempt-01\|summaries/ibl\|ibl-2021-01" transcripts/ibl-2021/author*.md | grep -v "^.*author-report" | head -20; grep -c "" transcripts/ibl-2021/author.md
```

```
transcripts/ibl-2021/author-revise-2-report.md:21:- No question was added to `questions/ibl-2021.yaml`, because the verifier reported no place where the claims file misreads the paper.
transcripts/ibl-2021/author-revise-2.md:1663:- No question was added to `questions/ibl-2021.yaml`, because the verifier reported no place where the claims file misreads the paper.
transcripts/ibl-2021/author.md:259:ls -la questions/ibl-2021 transcripts/ibl-2021 2>&1; cat tools/blind.sh | head -60
transcripts/ibl-2021/author.md:263:ls: cannot access 'questions/ibl-2021': No such file or directory
transcripts/ibl-2021/author.md:4159:I saw no earlier attempt's results. The claims file does mention attempt ibl-2021-01 twice: the lab-link claim says that attempt's author added it, and the file cites "answers of 2026-10-22". That reveals the earlier attempt's existence and some method choices, but no results.
4223
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml
a=yaml.safe_load(open('attempts/ibl-2021-01.yaml'));b=yaml.safe_load(open('attempts/ibl-2021-02.yaml'))
oa={o['claim']:o['outcome'] for o in a['outcomes']};ob={o['claim']:o['outcome'] for o in b['outcomes']}
print(len(oa),len(ob), set(oa)^set(ob))
for k in ob:
  if k in oa and oa[k]!=ob[k]: print(k,oa[k],'->',ob[k])
E
c=$(git log -1 --format=%H -- attempts/ibl-2021-01.yaml); echo $c; git log --oneline -1 $c; git log --format='%h %ad %s' --date=short -- claims/ibl-2021.yaml | head; ls claims | grep ibl; diff <(git show $c:entries/ibl-2021/ibl_behavior.py) earlier-entry/ibl_behavior.py && echo same-helper; diff <(git show $c:entries/ibl-2021/reproduce_ibl_2021.ipynb) earlier-entry/reproduce_ibl_2021.ipynb >/dev/null && echo same-nb
```

```
Exit code 1
39 39 set()
fig2g-days-differ-across-labs partially_reproduced -> not_reproduced
fig2bc-threshold-bias-iqr partially_reproduced -> not_reproduced
fig2s2-variability-decreases partially_reproduced -> reproduced
fig3s2a-trial-duration partially_reproduced -> not_reproduced
fig3s1bc-choice-consistency-full not_reproduced -> partially_reproduced
fig5cf-glm-weights partially_reproduced -> reproduced
debc3c767d0cfd956194d0f8cfe3ea1e2f55199c
debc3c7 Agent run on ibl-2021: author-revise-3 (success)
debc3c7 2026-12-12 Agent run on ibl-2021: author-revise-3 (success)
ibl-2021.yaml
ibl-2025.yaml
weible-2022.yaml
yang-2026-flexible.yaml
1c1
< """Loading and measures for The International Brain Laboratory (2021), eLife 10:e63711, on DANDI:000045.
---
> """Loading and measures for the IBL behavioural dandiset (DANDI:000045).
3,13c3,19
[... 188 more lines not kept]
```

**Agent calls Bash**

```bash
git log --format='%h %ad %s' --date=iso -- attempts/ibl-2021-01.yaml | head; git show --stat HEAD | head -40; diff -q entries/ibl-2021/ibl_behavior.py <(git show HEAD:entries/ibl-2021/ibl_behavior.py); cat earlier-entry/README.md | head -30; cat earlier-entry/entry.yaml
```

```
debc3c7 2026-12-12 11:56:42 +0000 Agent run on ibl-2021: author-revise-3 (success)
commit debc3c767d0cfd956194d0f8cfe3ea1e2f55199c
Author: github-actions[bot] <github-actions[bot]@users.noreply.github.com>
Date:   Sat Dec 12 11:56:42 2026 +0000

    Agent run on ibl-2021: author-revise-3 (success)
    
    Run: https://github.com/encorescience/encore-registry/actions/runs/48966510529
    
    Account: unverified

 .github/ISSUE_TEMPLATE/author-response.yml         |    88 +
 .github/ISSUE_TEMPLATE/outside-attempt.yml         |    39 +
 .github/ISSUE_TEMPLATE/outside-run.yml             |    22 +
 .github/ISSUE_TEMPLATE/run-request.yml             |    54 +
 .github/workflows/attempt-sequence.yml             |   149 +
 .github/workflows/attempt.yml                      |    63 +
 .github/workflows/check.yml                        |   242 +
 .github/workflows/colab.yml                        |    80 +
 .github/workflows/intake.yml                       |   117 +
[... 73 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/ibl-2021/entry.yaml; cat entries/ibl-2021/requirements.in; grep -n "^def \|^    def " entries/ibl-2021/ibl_behavior.py | head -60; grep -n "wheel\|ZM_1367\|0.04\|SWC_029\|metadata" earlier-entry/ibl_behavior.py | head -40
```

```
schema_version: 1
name: ibl-2021
type: reproduction
title: Standardized and reproducible measurement of decision-making in mice (The International Brain Laboratory 2021)
description: Tests the findings of The International Brain Laboratory (2021) on dandiset 000045, which
  holds the behavioural sessions of 178 mice from seven laboratories, from 2019-06-11 to 2020-03-23.
  It recomputes basic and full task proficiency from the trials, then tests training times, the
  psychometric parameters at proficiency and their similarity across laboratories, the laboratory
  classifiers, the effects of block priors, the logistic choice model and the session-ending
  criterion.
license: Apache-2.0
python: "3.13"
notebooks:
- path: ibl_2021.ipynb
  title: Reproducing The International Brain Laboratory (2021) from dandiset 000045
  runtime_minutes: 57
helpers:
- ibl_behavior.py
related:
- id: dandi:000045/0.211209.1413
[... 58 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,150p entries/ibl-2021/ibl_behavior.py
```

```
"""Loading and measures for The International Brain Laboratory (2021), eLife 10:e63711, on DANDI:000045.

Every NWB file of the dandiset is one behavioural session of one mouse. `load_sessions` streams each
file from the archive (remfile + h5py; nothing is written to disk) and keeps only the session metadata
and the trials table, reduced to the columns the analyses use.

Where each parameter comes from:
- The trial coding, psychometric fit, proficiency criteria and session selections follow the shared
  definitions in the header of claims/ibl-2021.yaml, which cite the paper's Methods, Appendix 1
  (table 1d) and its code (int-brain-lab/paper-behavior at edc4531; IBL-pipeline at 7abec78).
- A detail taken from the paper is cited at the function that uses it.
- Choices the paper leaves open are marked "assumption" (what and why) or "standard choice" (a detail
  that cannot change a result).
"""
import json
import concurrent.futures as cf
import datetime as dt

import h5py
import numpy as np
[... 130 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 81,135p earlier-entry/ibl_behavior.py; sed -n 880,930p earlier-entry/ibl_behavior.py
```

```
def version_metadata(version: str = DANDISET_VERSION) -> dict:
    with urllib.request.urlopen(f"{API}/dandisets/{DANDISET_ID}/versions/{version}/") as r:
        return json.load(r)


def _str(v):
    if isinstance(v, bytes):
        return v.decode()
    if isinstance(v, np.ndarray):
        return [_str(x) for x in v]
    return v


def read_session(asset_id: str, retries: int = 4) -> dict:
    """Stream one file and return its session metadata and trial columns."""
    url = f"{API}/assets/{asset_id}/download/"
    for attempt in range(retries):
        try:
            with h5py.File(remfile.File(url), "r") as f:
                g = f["general"]
[... 80 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
nb=json.load(open('earlier-entry/reproduce_ibl_2021.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    if any(k in s for k in ['wheel','ZM_1367','SWC_029','version_metadata','0.04']):
        print('=== cell',i,c['cell_type'],c.get('metadata',{}).get('tags'))
        print(s[:3000])
        if c['cell_type']=='code':
            for o in c.get('outputs',[]):
                print('OUT:', (''.join(o.get('text',''))  or str(o.get('data',{}).get('text/plain','')))[:2000])
E
```

```
=== cell 3 code None
#LOAD
meta = ib.version_metadata()
assets = ib.list_assets()
other = ib.list_assets("0.211209.1412")
print(meta["doi"], "| assets", len(assets), "| subjects (archive summary)",
      meta["assetsSummary"]["numberOfSubjects"])
print("the two published versions hold the same files:",
      sorted(assets.blob) == sorted(other.blob) and sorted(assets.path) == sorted(other.path))
sessions = ib.read_all(assets.asset_id.tolist())
errors = [s for s in sessions if "error" in s]
print("files read", len(sessions), "| failed", len(errors))
sessions = [s for s in sessions if "error" not in s]
S = ib.session_table(sessions)
T = ib.trials_frame(sessions)
print(f"loaded in {(time.time() - T0) / 60:.1f} min")
=== cell 7 code ['sanity']
# Session-end status in the rig settings: SUBJECT_DISENGAGED_TRIGGERED and _TRIALNUM
print("end status (SUBJECT_DISENGAGED_TRIGGERED):", S.disengaged.astype(str).value_counts().to_dict())
x = S[S.disengaged_trial.notna()]
[... 141 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 483,503p docs/protocol.md; python tools/entry.py --help 2>&1 | head -30; cat docs/agents/reconcile.md | head -120
```

````
### 4. Lock, check and run

```bash
python tools/entry.py lock entries/<name>
python tools/entry.py all  entries/<name>    # check, then run from a clean environment
```

`lock` pins every package, with its hashes, for the entry's Python version, and records that version as
`python` in entry.yaml (the registry's current one for a new entry). Commit notebooks without outputs. Read the executed copy in
`executed/<name>/` and confirm the conclusions still match the numbers: counts
near a threshold can move when a random split changes.

`run` keeps a stamp of what it ran from beside the executed copies in
`executed/<name>/`. When nothing it reads has changed since (the entry's files,
which name its Python and its datasets' versions), `run` and `all` reuse those
copies, say so, and execute nothing; `--fresh` executes all the same. A run of
yours starts with the executed copies of the entry as it is, when a run of it
was kept, so a session that changes nothing in the entry need not run it
again. Any edit to the entry makes the next `run` a real one.

[... 57 more lines not kept]
````

**Agent calls Bash**

```bash
ls -la executed/ibl-2021 2>&1; grep -n "notebook\b\|--only\|add_argument" tools/entry.py | head -40
```

```
ls: cannot access 'executed/ibl-2021': No such file or directory
6:    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
17:- every notebook in the directory is listed in entry.yaml, and exists;
20:- each notebook, or a helper it imports, names the dataset the entry uses (its identifier and version);
21:- each notebook has a cell tagged `sanity` that prints what was loaded;
22:- no notebook or helper embeds a large literal array or an encoded image, or
26:notebook through a Jupyter kernel installed in that environment, in the entry
28:go to --output-dir (default: executed/<name>/, which git ignores). A notebook
194:        report.error(rel / name, "notebook is not listed in entry.yaml")
196:        report.error(rel / "entry.yaml", f"listed notebook {name!r} does not exist")
244:                report.error(rel / name, f"neither the notebook nor a helper names dataset {dandiset}")
247:                report.error(rel / name, f"neither the notebook nor a helper names version {version} "
371:            # From pilot-20 a finding is a problem: a check that passed is shown in the notebook, not recorded as a
375:                                    f"to the notebook and the README, and remove it from `findings`")
389:            shown, tag = f.get("notebook"), f.get("output")
391:                report.error(where, f"finding {n}: give the notebook that shows it and its cell together "
392:                                    f"(`notebook` and `output`)")
395:                report.error(where, f"finding {n}: it is {f['severity']}; name the notebook and the tagged cell whose "
396:                                    f"output shows it (`notebook`, `output`)")
400:                    report.error(where, f"finding {n}: notebook {shown!r} is not in the entry")
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
nb=json.load(open('entries/ibl-2021/ibl_2021.ipynb'))
print(nb['metadata'])
for i,c in enumerate(nb['cells'][:8]):
    print('=== cell',i,c['cell_type'],c.get('metadata',{}).get('tags'))
    print(''.join(c['source'])[:1800])
E
```

```
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}}
=== cell 0 markdown None
# Reproducing The International Brain Laboratory (2021) from DANDI:000045

Tests the findings of The International Brain Laboratory (2021), "Standardized and reproducible
measurement of decision-making in mice", eLife 10:e63711 (doi:10.7554/elife.63711), on DANDI:000045
("IBL behavioral data").

- Dataset version. 0.211209.1413, as this attempt was asked to use. It is also the most recent
  published version: the only other published version, 0.211209.1412, was made a minute earlier,
  and the draft is unpublished. The paper cites no version. Nothing is downloaded: each NWB file is
  streamed from the archive.
- Claims. `claims/ibl-2021.yaml`, written from the version of record (eLife, PMC8137147),
  with the paper's code (int-brain-lab/paper-behavior at edc4531) for method details.
- What the dataset holds. One NWB file per behavioural session, with the trials table and the
  session and subject metadata. It holds no training status, so proficiency is recomputed from the
  trials by the criteria of Appendix 1, table 1d. The data run from 2019-06-11 to 2020-03-23, so
  the history of mice trained earlier is missing (finding-history-truncated).
- Seeds. Each claim's generator uses `zlib.crc32(b"ibl-2021/<claim id>")`. Results that rest on
  random draws are shown under that seed and under four more (+1000 to +4000).
[... 91 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/ibl-2021 && timeout 600 python - <<'E'
import time, json, h5py, remfile, numpy as np, requests
import ibl_behavior as ib
t0=time.time()
assets=ib.list_assets(); print(len(assets), time.time()-t0)
m=requests.get(f"{ib.API}/dandisets/{ib.DANDISET}/versions/{ib.VERSION}/").json()
print(json.dumps(m,indent=0)[:4000])
a=[x for x in assets if 'ZM-1367' in x['path'] or 'ZM_1367' in x['path']][:3]; print([x['path'] for x in a])
print(assets[0]['path'])
t0=time.time()
with h5py.File(remfile.File(ib.blob_url(assets[0])),'r') as f:
    w=f['processing/behavior/BehavioralTimeSeries/position'] if 'processing/behavior/BehavioralTimeSeries/position' in f else None
    print(w and (w['data'].shape, w['timestamps'].shape))
    print(list(f['processing/behavior'].keys()) if 'processing/behavior' in f else None)
    print(list(f['general/subject'].keys()))
print(time.time()-t0)
E
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'h5py'
```

**Agent calls Bash**

```bash
ls -a; ls ~/.cache 2>/dev/null | head; grep -n "venv\|envs\|ENV_DIR" tools/entry.py | head -20; which uv python3.13
```

```
.
..
.bash_profile
.bashrc
.claude
.env
.env.development
.env.development.local
.env.local
.env.production
.env.production.local
.env.test
.env.test.local
.git
.gitconfig
.github
.gitignore
.gitmodules
.idea
.mcp.json
[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q --python 3.13 v && uv pip install -q --python v/bin/python -r entries/ibl-2021/requirements.lock.txt 2>&1 | tail -3; v/bin/python -c "import h5py, remfile; print('ok')"
```

```
ok
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/ibl-2021 && timeout 600 $TMPDIR/v/bin/python - <<'E'
import time, json, h5py, remfile, numpy as np, requests
import ibl_behavior as ib
t0=time.time()
assets=ib.list_assets(); print(len(assets), time.time()-t0)
m=requests.get(f"{ib.API}/dandisets/{ib.DANDISET}/versions/{ib.VERSION}/").json()
print(json.dumps(m,indent=0)[:5000])
a=[x['path'] for x in assets if '1367' in x['path']][:3]; print(a)
print(assets[0]['path'])
t0=time.time()
with h5py.File(remfile.File(ib.blob_url(assets[0])),'r') as f:
    p='processing/behavior/BehavioralTimeSeries/position'
    print(p in f and (f[p]['data'].shape, f[p]['timestamps'].shape))
    print(list(f['processing/behavior'].keys()) if 'processing/behavior' in f else None, list(f['processing'].keys()) if 'processing' in f else None)
    print(list(f['general/subject'].keys()))
print(time.time()-t0)
E
```

```
6615 2.3415112495422363
{
"id": "DANDI:000045/0.211209.1413",
"doi": "10.48324/dandi.000045/0.211209.1413",
"url": "https://dandiarchive.org/dandiset/000045/0.211209.1413",
"name": "IBL behavioral data",
"about": [],
"access": [
{
"status": "dandi:OpenAccess",
"schemaKey": "AccessRequirements",
"contactPoint": {
"url": "https://internationalbrainlab.com",
"email": "[removed: an e-mail address]",
"schemaKey": "ContactPoint"
}
}
],
"license": [
"spdx:CC-BY-4.0"
[... 120 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 355,410p ../../tools/entry.py; nproc; grep -n "severity\|on_prompt" ../../docs/protocol.md | head -30
```

```
for n, f in enumerate(attempt.get("findings") or [], 1):
            if told and f.get("kind") in ("other", "selection_undocumented") and not f.get("about"):
                report.error(where, f"finding {n} ({f.get('kind')}): say what it is about, `about: data` or `about: paper`")
            about = f.get("about") or ("paper" if f.get("kind") in ("methods_unavailable", "code_mismatch",
                                                                   "paper_inconsistency") else "data")
            if told and about == "data" and len(used) > 1 and not f.get("datasets"):
                report.error(where, f"finding {n}: the attempt used {len(used)} datasets; name the ones it is about "
                                    f"(`datasets:`, from {', '.join(used)})")
            # From pilot-18 a finding about the data says how much it harms a user of the dataset (docs/protocol.md,
            # the attempt record). Earlier attempts were not asked.
            if version and int(version[1]) >= 18 and about == "data" and not f.get("severity"):
                report.error(where, f"finding {n}: it is about the data; give its `severity` (critical, major, minor "
                                    f"or none, as docs/protocol.md defines them)")
            for d in f.get("datasets") or []:
                if str(d) not in used:
                    report.error(where, f"finding {n}: {d} is not a dataset of this attempt ({', '.join(used)})")
            # From pilot-20 a finding is a problem: a check that passed is shown in the notebook, not recorded as a
            # finding rated `none` (docs/protocol.md, the attempt record).
            if version and int(version[1]) >= 20 and f.get("severity") == "none":
                report.error(where, f"finding {n}: rated `none`, a check that passed; that is not a finding. Leave it "
[... 42 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 540,
 "limit": 100
}
```

```
540	- **`notes`**: the numbers behind the outcome, stated factually.
541	- **`measured`**: the value obtained, or one per expected value in the same
542	  order. When several readings match, record the first reading the criterion
543	  lists.
544	- **`seed_sensitive`**: `true` on an outcome that is not the same under all
545	  five seeds (step 3). The notes give the measured value under each.
546	- **`provenance: author_notes`**: the notes from the paper's authors that
547	  the attempt used, each by its issue's address (step 1, "Notes from the
548	  paper's authors").
549	- **`proposed`**: on an outcome, a change of outcome found after the last
550	  verification round, with its `reason` (see "Hand over for verification").
551	- **`inputs`**: everything used that is not in the dataset, each with where
552	  it came from (a DOI, or a repository at a commit).
553	- **`findings`**: the problems the attempt found, whatever the outcomes.
554	  A finding says what is wrong, missing or unclear; a check that passed is
555	  not one (step 2). Each is about one of two things, and is shown where it
556	  belongs:
557	  - **the data** (`about: data`): the dataset's files or metadata. Something
558	    is wrong, missing, undocumented or mislabelled, or differs from what the
559	    paper says the files hold. These are for the data owner and the archive,
[... 80 more lines not kept]
```

**Agent calls Bash**

```bash
ls ../../paper ../../papers | head; ls ../../paper/* 2>/dev/null | grep -i ibl | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -i "lapse\|easy trials\|trained_1a\|1a\b\|80% correct\|100% contrast" ../../paper/10.7554-elife.63711.txt | head -40; grep -n -i "lapse\|1a\|1b" ../../claims/ibl-2021.yaml | head -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import re
s=open('../../paper/10.7554-elife.63711.txt').read()
for pat in [r'sum of the lapse', r'lapse rates? (?:<|below|less)', r'on easy trials', r'80% correct', r'0\.2 ', r'trained_1a|trained 1a|1a\b']:
    for m in list(re.finditer(pat,s))[:4]:
        print('##',pat,':',s[max(0,m.start()-300):m.end()+300].replace('\n',' '));print()
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
date -u; grep -n "ZM_1367\|0.04\b\|4%" ../../earlier-entry/reproduce_ibl_2021.ipynb | head -5; python3 -c "
import json
nb=json.load(open('../../earlier-entry/reproduce_ibl_2021.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    if 'stimOn' in s and c['cell_type']=='code' and ('before' in s or '< 0' in s):
        print('== cell',i,c['metadata'].get('tags')); print(s[:1500])
        for o in c.get('outputs',[]): print('OUT', ''.join(o.get('text',''))[:1500])
" | head -80
```

```
Sat Dec 12 12:04:48 UTC 2026
208:    "print(\"sessions with 4% or 8% contrasts:\", S[S.session_id.isin(odd)][[\"nickname\", \"date\", \"protocol\"]].to_dict(\"records\"))\n",
1107:    "within tolerance; with 1b replacing 1a it is 5.26 and 5.84%, as the 1b criteria require more than\n",
2509:    "accuracy reading gives 74.3% and 76.4%, also within tolerance, and accuracy varies by less than\n",
2642:    "0.596 and 0.833). The median corrected shift in the basic task is 4.77% after rewards and -8.94%\n",
2855:    "- One session (ZM_1367, 2019-06-11) uses contrasts of 4% and 8%, which the paper does not describe.\n",
== cell 6 ['sanity']
# Trial variables: values, ranges and units, against the column descriptions
print("contrastLeft/Right values (fraction):", sorted(set(np.unique(T.contrastLeft.dropna()))
                                                     | set(np.unique(T.contrastRight.dropna()))))
print("trials with both or neither contrast set:",
      int((T.contrastLeft.notna() == T.contrastRight.notna()).sum()))
print("signed contrast (%) values:", sorted(T.signed_contrast.unique()))
odd = T[T.abs_contrast.isin([4.0, 8.0])].session_id.unique()
print("sessions with 4% or 8% contrasts:", S[S.session_id.isin(odd)][["nickname", "date", "protocol"]].to_dict("records"))
print("probabilityLeft values:", T.probabilityLeft.round(3).value_counts().to_dict())
tt = T.merge(S[["session_id", "task"]], on="session_id")
tb = tt[tt.task == "training"]
print("basic-task sessions with probabilityLeft other than 0.5 on some trial: %d of %d; trials %.1f%%"
      % ((tb.probabilityLeft != 0.5).groupby(tb.session_id).any().sum(), tb.session_id.nunique(),
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/mk.py <<'PYEOF'
import nbformat as nbf
nb = nbf.v4.new_notebook()
nb.metadata = {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}}
C = []
def md(s): C.append(nbf.v4.new_markdown_cell(s))
def code(s, tag=None):
    c = nbf.v4.new_code_cell(s)
    if tag: c.metadata["tags"] = [tag]
    C.append(c)

md("""# Findings of attempt ibl-2021-01, checked on DANDI:000045 version 0.211209.1413

Attempt ibl-2021-02 was made blind to attempt ibl-2021-01, on the same version of the dataset
(0.211209.1413). This notebook checks, directly on the files, the findings of ibl-2021-01 that
ibl-2021-02 did not report: finding 6 (the wheel series), finding 8 (contrasts of 4% and 8%) and
finding 10 (which mice are the paper's), and the part of finding 7 that ibl-2021-02's finding on
missing stimulus onsets does not state (responses before the stimulus onset). Finding 9 is about the
paper's text and is not checked here. One section per finding, each opening with the earlier
statement.

Every file is streamed from the archive (remfile and h5py); only the shapes of the wheel series,
the trial columns needed and the subject metadata are read. Nothing is downloaded.""")

code('''import zlib
import time
import json
import multiprocessing as mp
import concurrent.futures as cf

import h5py
import numpy as np
import pandas as pd
import remfile
import requests

import ibl_behavior as ib

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 30)
SEED = zlib.crc32(b"ibl-2021/earlier-findings")
WHEEL = "processing/behavior/BehavioralTimeSeries/position"
print("dandiset", ib.DANDISET, "version", ib.VERSION)''')

md("""## Loading

One pass over every file: subject, session and protocol metadata, the lengths of the wheel
position data and timestamps, and per session the trial counts the checks below need.""")

code('''def read_one(asset, retries=4):
    """Metadata, wheel series lengths and trial summaries of one file, streamed."""
    err = None
    for attempt in range(retries):
        try:
            with h5py.File(remfile.File(ib.blob_url(asset)), "r") as f:
                g, sub = f["general"], f["general/subject"]
                out = dict(
                    asset_id=asset["asset_id"], path=asset["path"],
                    session_id=ib._s(g["session_id"][()]),
                    subject_id=ib._s(sub["subject_id"][()]),
                    nickname=ib._s(sub["nickname"][()]),
                    subject_projects=";".join(ib._s(x) for x in sub["projects"][()]) if "projects" in sub else "",
                    session_project=ib._get(g["Ibl_session_data"], "project"),
                    institution=ib._get(g, "institution"),
                    protocol=ib._get(g, "protocol"),
                    start=ib._s(f["session_start_time"][()]),
                    wheel_n=f[WHEEL]["data"].shape[0] if WHEEL in f else None,
                    wheel_ts_n=f[WHEEL]["timestamps"].shape[0] if WHEEL in f else None,
                )
                if "trials" in f.get("intervals", {}):
                    t = f["intervals/trials"]
                    on, rs = t["stimOn_times"][:], t["response_times"][:]
                    cl, cr = t["contrastLeft"][:], t["contrastRight"][:]
                    d = rs - on
                    out.update(
                        n_trials=len(on), n_no_onset=int(np.isnan(on).sum()),
                        n_resp_before=int((d < 0).sum()),
                        min_resp_minus_onset=float(np.nanmin(d)) if np.isfinite(d).any() else np.nan,
                        contrasts=sorted(set(np.round(100 * cl[~np.isnan(cl)], 2)) | set(np.round(100 * cr[~np.isnan(cr)], 2))),
                    )
                else:
                    out.update(n_trials=0)
            return out
        except Exception as e:  # network errors: try again
            err = e
            time.sleep(2 * (attempt + 1))
    return dict(asset_id=asset["asset_id"], path=asset["path"], error=repr(err))


T0 = time.time()
assets = ib.list_assets()
for a in assets:
    a.setdefault("asset_id", a.get("identifier"))
with cf.ProcessPoolExecutor(16, mp_context=mp.get_context("fork")) as ex:
    rows = list(ex.map(read_one, assets, chunksize=10))
S = pd.DataFrame(rows)
S["date"] = S.start.str[:10]
print(len(assets), "assets; read", int(S.get("error", pd.Series(dtype=object)).isna().sum()) if "error" in S else len(S),
      "; loading took %.1f min" % ((time.time() - T0) / 60))''')

code('''print("files:", len(S), "| failed reads:", int(S["error"].notna().sum()) if "error" in S else 0)
print("mice:", S.subject_id.nunique(), "| sessions:", S.session_id.nunique(), "| dates", S.date.min(), "to", S.date.max())
print("trials:", int(S.n_trials.sum()), "| sessions with no trials table:", int((S.n_trials == 0).sum()))
print("institutions:", S.institution.value_counts().to_dict())''', "sanity")

md("""## Finding 6: the wheel series

Earlier statement: "In 807 files the wheel position data and its timestamps differ in length (for
example 181,623 samples against 340,799 timestamps); 16 files have no wheel series. In one session
checked (ibl_witten_07), the wheel moves the opposite way to the choice on every trial."

The lengths are read in every file. The direction is checked as ibl-2021-01 checked it: the sign of
the wheel displacement from stimulus onset to response, against the choice, on the session of
ibl_witten_07 named in that record (fa8c9e16) and on the other sessions of that mouse whose series
can be read, and on 16 other sessions drawn at random as a contrast.""")

code('''no_wheel = S[S.wheel_n.isna()]
mism = S[S.wheel_n.notna() & (S.wheel_n != S.wheel_ts_n)]
print("files without a wheel series:", len(no_wheel))
print("files whose wheel data and timestamps differ in length:", len(mism))
ex = mism[(mism.wheel_n == 181623) & (mism.wheel_ts_n == 340799)]
print("the earlier example (181623 samples against 340799 timestamps):",
      ex[["nickname", "date", "session_id"]].to_dict("records"))
print("ratio of timestamps to samples in those files: median %.2f, range %.2f to %.2f"
      % tuple((mism.wheel_ts_n / mism.wheel_n).agg(["median", "min", "max"])))
print("by institution:", mism.institution.value_counts().to_dict())''', "earlier-finding-6-lengths")

code('''def wheel_agreement(asset_id):
    """Fraction of trials with a choice whose wheel displacement from stimulus onset to response has
    the sign of -choice (rightward choice is -1 and moves the wheel the other way); None with a
    reason when the series cannot be used."""
    with h5py.File(remfile.File(f"{ib.API}/assets/{asset_id}/download/"), "r") as f:
        if WHEEL not in f:
            return None, "no wheel series"
        pos, ts = f[WHEEL]["data"][:], f[WHEEL]["timestamps"][:]
        t = f["intervals/trials"]
        on, rs, ch = t["stimOn_times"][:], t["response_times"][:], t["choice"][:]
    if len(pos) != len(ts):
        return None, f"data {len(pos)} samples, timestamps {len(ts)}"
    m = (ch != 0) & np.isfinite(on) & np.isfinite(rs)
    disp = np.interp(rs[m], ts, pos) - np.interp(on[m], ts, pos)
    return float(np.mean(np.sign(disp) == -ch[m])), int(m.sum())


w7 = S[S.nickname == "ibl_witten_07"].sort_values("date")
pick = S[(S.n_trials > 300) & (S.nickname != "ibl_witten_07") & (S.wheel_n == S.wheel_ts_n)].sample(16, random_state=SEED % 2**32)
rows = []
for who, sel in (("ibl_witten_07", w7), ("random", pick)):
    for r in sel.itertuples():
        agree, n = wheel_agreement(r.asset_id)
        rows.append(dict(set=who, mouse=r.nickname, date=r.date, session=r.session_id[:8], agreement=agree, trials_or_reason=n))
wheel_check = pd.DataFrame(rows)
print(wheel_check.round(3).to_string())
x = wheel_check[(wheel_check.set == "ibl_witten_07") & wheel_check.agreement.notna()]
print("\\nibl_witten_07: %d sessions, %d readable; agreement 0 (opposite way on every trial) in %d"
      % (len(w7), len(x), int((x.agreement == 0).sum())))
print("random sessions: agreement median %.3f, range %.3f to %.3f"
      % tuple(wheel_check[wheel_check.set == "random"].agreement.agg(["median", "min", "max"])))''', "earlier-finding-6-direction")

md("""## Finding 7: trials without a stimulus onset, and responses before it

Earlier statement: "257,021 trials (6%) have no stimulus onset time, and 185 sessions have none;
1,541 trials in 220 sessions have a response time before the stimulus onset (down to -5,638 s). No
proficiency window of this attempt fails for the missing onsets alone."

ibl-2021-02's finding 9 reports the missing onsets; the cell checks both parts.""")

code('''tr = S[S.n_trials > 0]
print("trials without a stimulus onset: %d of %d (%.1f%%); sessions with none: %d"
      % (tr.n_no_onset.sum(), tr.n_trials.sum(), 100 * tr.n_no_onset.sum() / tr.n_trials.sum(),
         int((tr.n_no_onset == tr.n_trials).sum())))
print("trials with a response time before the stimulus onset: %d in %d sessions; smallest difference %.0f s"
      % (tr.n_resp_before.sum(), int((tr.n_resp_before > 0).sum()), tr.min_resp_minus_onset.min()))''', "earlier-finding-7")

md("""## Finding 8: contrasts of 4% and 8%

Earlier statement: "One session (ZM_1367, 2019-06-11) uses contrasts of 4% and 8%, which the paper
does not describe."

The paper's contrast sets are 100, 50, 25, 12.5, 6.25 and 0% (Appendix 1, table 1c).""")

code('''paper = {0.0, 6.25, 12.5, 25.0, 50.0, 100.0}
odd = tr[tr.contrasts.apply(lambda c: not set(c) <= paper)]
print("contrasts over all sessions (%):", sorted(set().union(*tr.contrasts.apply(set))))
print("sessions with a contrast outside the paper's set:")
print(odd[["nickname", "date", "protocol", "n_trials", "contrasts"]].to_string())''', "earlier-finding-8")

md("""## Finding 9: the proficiency criteria in the paper

Earlier statement: "The Methods give the 1a/1b performance criterion on easy trials and the Results
give the lapse criterion as a maximum of 0.2 for the sum of the lapses, while Appendix 1, table 1d
gives performance on 100% contrast and a bound on each lapse rate. After the answers of 2026-10-22
the claims file follows the pipeline's code for performance (easy trials) and the table for the
lapses; with performance on 100% contrast only, 84 mice reach P1 against 83."

This finding is about the paper's text, not the files, so a version of the dataset neither shows
nor fixes it; it is not checked here.""")

md("""## Finding 10: which mice are the paper's

Earlier statement: "The dandiset's metadata do not say which of its 178 mice are the paper's; one
mouse (SWC_029) belongs to another project by its subject record."

The dandiset's metadata at this version are read from the archive, and each mouse's projects from
its files.""")

code('''meta = requests.get(f"{ib.API}/dandisets/{ib.DANDISET}/versions/{ib.VERSION}/", timeout=60).json()
print("name:", meta["name"])
print("related resources:", [(r.get("relation"), r.get("url")) for r in meta.get("relatedResource", [])])
print("description names the project or a subject list:",
      any(k in meta["description"] for k in (ib.PROJECT, "SWC_", "subject")))
print("description cites:", meta["description"].split("Paper:")[-1].strip()[-90:])
proj = S.groupby("nickname").agg(subject_projects=("subject_projects", lambda x: sorted(set(x))),
                                 session_project=("session_project", lambda x: sorted(set(map(str, x)))),
                                 sessions=("session_id", "size"))
out = proj[~proj.subject_projects.apply(lambda l: any(ib.PROJECT in p for p in l))]
print("\\nmice:", len(proj), "| mice whose subject record does not name", ib.PROJECT, ":", len(out))
print(out.to_string())''', "earlier-finding-10")

nb.cells = C
nbf.write(nb, "entries/ibl-2021/earlier_findings.ipynb")
PYEOF
$TMPDIR/v/bin/python -c "import nbformat" 2>/dev/null || uv pip install -q --python $TMPDIR/v/bin/python nbformat nbconvert ipykernel; $TMPDIR/v/bin/python $TMPDIR/mk.py && echo written
```

```
written
```

**Agent calls Bash**

```bash
uv pip install -q --python $TMPDIR/v/bin/python nbconvert ipykernel 2>&1|tail -1; cd entries/ibl-2021 && time $TMPDIR/v/bin/python -m jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=3000 earlier_findings.ipynb --output $TMPDIR/ef_out.ipynb 2>&1 | tail -5
```

```
[32m     44[39m           initial=_NoValue, where=[38;5;28;01mTrue[39;00m):
[32m---> [39m[32m45[39m     [38;5;28;01mreturn[39;00m [30;43mumr_minimum[39;49m[30;43m([39;49m[30;43ma[39;49m[30;43m,[39;49m[30;43m [39;49m[30;43maxis[39;49m[30;43m,[39;49m[30;43m [39;49m[30;43;01mNone[39;49;00m[30;43m,[39;49m[30;43m [39;49m[30;43mout[39;49m[30;43m,[39;49m[30;43m [39;49m[30;43mkeepdims[39;49m[30;43m,[39;49m[30;43m [39;49m[30;43minitial[39;49m[30;43m,[39;49m[30;43m [39;49m[30;43mwhere[39;49m[30;43m)[39;49m

[31mTypeError[39m: '<=' not supported between instances of 'str' and 'float'


real	4m15.376s
user	4m25.661s
sys	0m30.331s
```

**Agent calls Bash**

```bash
$TMPDIR/v/bin/python -m jupyter nbconvert --to notebook --execute --allow-errors --ExecutePreprocessor.timeout=3000 earlier_findings.ipynb --output $TMPDIR/ef_out.ipynb 2>&1 | tail -1; $TMPDIR/v/bin/python - <<'E'
import json,os,re
nb=json.load(open(os.environ['TMPDIR']+'/ef_out.ipynb'))
for c in nb['cells']:
    if c['cell_type']!='code': continue
    print('=== ',c['metadata'].get('tags'))
    for o in c['outputs']:
        t=''.join(o.get('text','')) or (''.join(o.get('traceback',[]))[-1500:])
        print(re.sub(r'\x1b\[[0-9;]*m','',t)[:3000])
E
```

```
[NbConvertApp] Writing 41925 bytes to /tmp/claude-1001/ef_out.ipynb
===  None
dandiset 000045 version 0.211209.1413

===  None
6615 assets; read 6606 ; loading took 4.1 min

===  ['sanity']
files: 6615 | failed reads: 9

unt(values, axis)
   1095 values, mask = _get_values(
   1096     values, skipna, fill_value_typ=fill_value_typ, mask=mask
   1097 )
-> 1098 result = getattr(values, meth)(axis)
   1099 result = _maybe_null_out(result, axis, mask, values.shape)
   1100 return result
File /tmp/claude-1001/v/lib/python3.13/site-packages/numpy/_core/_methods.py:45, in _amin(a, axis, out, keepdims, initial, where)
     43 def _amin(a, axis=None, out=None, keepdims=False,
     44           initial=_NoValue, where=True):
[... 66 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && $TMPDIR/v/bin/python - <<'E'
s=open('mk.py').read()
s=s.replace('''    rows = list(ex.map(read_one, assets, chunksize=10))
S = pd.DataFrame(rows)''','''    rows = list(ex.map(read_one, assets, chunksize=10))
# Reads that failed on the network are tried again, one at a time.
for _ in range(3):
    again = [i for i, r in enumerate(rows) if "error" in r]
    for i in again:
        rows[i] = read_one(assets[i], retries=6)
S = pd.DataFrame(rows)''')
s=s.replace('''print(len(assets), "assets; read", int(S.get("error", pd.Series(dtype=object)).isna().sum()) if "error" in S else len(S),
      "; loading took %.1f min" % ((time.time() - T0) / 60))''','''n_err = int(S["error"].notna().sum()) if "error" in S else 0
print(len(assets), "assets; read", len(S) - n_err, "; loading took %.1f min" % ((time.time() - T0) / 60))
assert n_err == 0, "some files could not be read"''')
s=s.replace('''    m = (ch != 0) & np.isfinite(on) & np.isfinite(rs)
''','''    m = (ch != 0) & np.isfinite(on) & np.isfinite(rs)
    if not m.any():
        return None, "no trial with a choice and both times"
''')
open('mk.py','w').write(s)
E
$TMPDIR/v/bin/python mk.py && cd entries/ibl-2021 && $TMPDIR/v/bin/python -m jupyter nbconvert --to notebook --execute --allow-errors --ExecutePreprocessor.timeout=3000 earlier_findings.ipynb --output $TMPDIR/ef_out.ipynb 2>&1 | tail -1; $TMPDIR/v/bin/python - <<'E'
import json,os,re
nb=json.load(open(os.environ['TMPDIR']+'/ef_out.ipynb'))
for c in nb['cells']:
    if c['cell_type']!='code': continue
    print('=== ',c['metadata'].get('tags'))
    for o in c['outputs']:
        t=''.join(o.get('text','')) or (''.join(o.get('traceback',[]))[-1500:])
        print(re.sub(r'\x1b\[[0-9;]*m','',t)[-4500:])
E
```

```
[NbConvertApp] Writing 43174 bytes to /tmp/claude-1001/ef_out.ipynb
===  None
dandiset 000045 version 0.211209.1413

===  None
6615 assets; read 6606 ; loading took 24.4 min

---------------------------------------------------------------------------AssertionError                            Traceback (most recent call last)Cell In[2], line 56
     52 S = pd.DataFrame(rows)
     53 S["date"] = S.start.str[:10]
     54 n_err = int(S["error"].notna().sum()) if "error" in S else 0
     55 print(len(assets), "assets; read", len(S) - n_err, "; loading took %.1f min" % ((time.time() - T0) / 60))
---> 56 assert n_err == 0, "some files could not be read"
AssertionError: some files could not be read
===  ['sanity']
files: 6615 | failed reads: 9

unt(values, axis)
   1095 values, mask = _get_values(
   1096     values, skipna, fill_value_typ=fill_value_typ, mask=mask
[... 84 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; $TMPDIR/v/bin/python - <<'E'
import json,os
nb=json.load(open(os.environ['TMPDIR']+'/ef_out.ipynb'))
E
cd entries/ibl-2021 && timeout 900 $TMPDIR/v/bin/python - <<'E'
import json, h5py, remfile, numpy as np, traceback
import ibl_behavior as ib
assets=ib.list_assets()
print(assets[0].keys())
E
```

```
Sat Dec 12 12:41:33 UTC 2026
dict_keys(['asset_id', 'blob', 'zarr', 'path', 'size', 'created', 'modified'])
```

**Agent calls Bash**

```bash
$TMPDIR/v/bin/python - <<'E'
import json,os,nbformat
nb=nbformat.read('earlier_findings.ipynb',4)
src=nb.cells[3].source
src=src.split('T0 = time.time()')[0]
hdr=nb.cells[1].source
code=hdr+'\n'+src.replace('    return dict(asset_id','    return dict(tb=traceback.format_exc(), asset_id')+'''
import traceback, pickle
assets = ib.list_assets()
with cf.ProcessPoolExecutor(16, mp_context=mp.get_context("fork")) as ex:
    rows = list(ex.map(read_one, assets, chunksize=10))
pickle.dump(rows, open(os.environ["TMPDIR"]+"/rows.pkl","wb"))
for r in rows:
    if "error" in r: print(r["path"], r["error"]); print(r["tb"][-600:])
'''
open(os.environ['TMPDIR']+'/probe.py','w').write('import os\n'+code)
E
time timeout 2400 $TMPDIR/v/bin/python $TMPDIR/probe.py 2>&1 | tail -40
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/probe.py", line 14, in <module>
    import ibl_behavior as ib
ModuleNotFoundError: No module named 'ibl_behavior'

real	0m0.541s
user	0m0.784s
sys	0m0.088s
```

**Agent calls Bash**

```bash
time PYTHONPATH=. timeout 2400 $TMPDIR/v/bin/python $TMPDIR/probe.py 2>&1 | tail -40
```

```
dandiset 000045 version 0.211209.1413
sub-0d219ef3-6282-4602-b99f-a40d06d99bb2/sub-0d219ef3-6282-4602-b99f-a40d06d99bb2_ses-103c8297-66fb-4dd0-aa2d-5d54d6dd542d_behavior+image.nwb KeyError("Unable to synchronously open object (object 'stimOn_times' doesn't exist)")
NoneType: None

sub-0d219ef3-6282-4602-b99f-a40d06d99bb2/sub-0d219ef3-6282-4602-b99f-a40d06d99bb2_ses-3a823b38-3883-4780-be9d-3dfba4011aba_behavior.nwb KeyError("Unable to synchronously open object (object 'stimOn_times' doesn't exist)")
NoneType: None

sub-0d219ef3-6282-4602-b99f-a40d06d99bb2/sub-0d219ef3-6282-4602-b99f-a40d06d99bb2_ses-368283cd-993b-4db9-9077-ba8c29dde966_behavior+image.nwb KeyError("Unable to synchronously open object (object 'stimOn_times' doesn't exist)")
NoneType: None

sub-0d219ef3-6282-4602-b99f-a40d06d99bb2/sub-0d219ef3-6282-4602-b99f-a40d06d99bb2_ses-647406bd-c684-489c-821b-f8158ad735f1_behavior+image.nwb KeyError("Unable to synchronously open object (object 'stimOn_times' doesn't exist)")
NoneType: None

sub-0d219ef3-6282-4602-b99f-a40d06d99bb2/sub-0d219ef3-6282-4602-b99f-a40d06d99bb2_ses-a4432cff-0bf4-44e3-a59d-e3c623fd8bf1_behavior+image.nwb KeyError("Unable to synchronously open object (object 'stimOn_times' doesn't exist)")
NoneType: None

sub-1a08c0fa-5646-4b68-9703-0dd6b805c69d/sub-1a08c0fa-5646-4b68-9703-0dd6b805c69d_ses-5e7feabe-419a-4fef-af00-b7f62314e381_behavior+image.nwb KeyError("Unable to synchronously open object (object 'stimOn_times' doesn't exist)")
NoneType: None

sub-27d08c9d-6013-42d8-bab5-1e788f230b2e/sub-27d08c9d-6013-42d8-bab5-1e788f230b2e_ses-2a71dc4d-d838-4abc-9c32-abad616c7cb4_behavior+image.nwb KeyError("Unable to synchronously open object (object 'stimOn_times' doesn't exist)")
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && $TMPDIR/v/bin/python - <<'E'
s=open('mk.py').read()
old='''                    t = f["intervals/trials"]
                    on, rs = t["stimOn_times"][:], t["response_times"][:]
                    cl, cr = t["contrastLeft"][:], t["contrastRight"][:]'''
new='''                    t = f["intervals/trials"]
                    n = len(t["start_time"])
                    # a column a file lacks (stimOn_times in nine files) counts as missing on every trial
                    col = lambda c: t[c][:] if c in t else np.full(n, np.nan)
                    on, rs = col("stimOn_times"), col("response_times")
                    cl, cr = col("contrastLeft"), col("contrastRight")'''
assert old in s; s=s.replace(old,new)
s=s.replace('''                        n_trials=len(on), n_no_onset=int(np.isnan(on).sum()),''','''                        n_trials=n, n_no_onset=int(np.isnan(on).sum()), has_onset_column="stimOn_times" in t,''')
old2='''print("trials with a response time before'''
new2='''print("files without a stimOn_times column:", int((~tr.has_onset_column.astype(bool)).sum()))
print("trials with a response time before'''
s=s.replace(old2,new2)
open('mk.py','w').write(s)
E
$TMPDIR/v/bin/python mk.py; cd entries/ibl-2021 && PYTHONPATH=. $TMPDIR/v/bin/python - <<'E'
import pickle,os,nbformat
nb=nbformat.read('earlier_findings.ipynb',4)
exec(nb.cells[1].source)
exec(nb.cells[3].source.split('T0 = time.time()')[0])
rows=pickle.load(open(os.environ['TMPDIR']+'/rows.pkl','rb'))
assets={a['asset_id']:a for a in ib.list_assets()}
for i,r in enumerate(rows):
    if 'error' in r:
        rows[i]=read_one(assets[r['asset_id']]); print(rows[i]['nickname'], rows[i]['start'][:10], rows[i]['n_trials'], rows[i]['contrasts'], rows[i].get('wheel_n'))
pickle.dump(rows,open(os.environ['TMPDIR']+'/rows.pkl','wb'))
E
```

```
dandiset 000045 version 0.211209.1413
SWC_002 2019-06-19 501 [np.float64(50.0), np.float64(100.0)] 189749
SWC_002 2019-06-13 312 [np.float64(50.0), np.float64(100.0)] 65709
SWC_002 2019-06-18 564 [np.float64(50.0), np.float64(100.0)] 180792
SWC_002 2019-06-12 561 [np.float64(50.0), np.float64(100.0)] 151660
SWC_002 2019-06-17 372 [np.float64(50.0), np.float64(100.0)] 80104
SWC_007 2019-06-19 287 [np.float64(50.0), np.float64(100.0)] 228215
SWC_001 2019-06-25 685 [np.float64(50.0), np.float64(100.0)] 235391
ZM_1369 2019-06-11 443 [np.float64(0.0), np.float64(6.25), np.float64(12.5), np.float64(25.0), np.float64(100.0)] 126168
ZM_1367 2019-06-11 470 [np.float64(0.0), np.float64(4.0), np.float64(8.0), np.float64(25.0), np.float64(100.0)] 182812
```

**Agent calls Bash**

```bash
PYTHONPATH=. $TMPDIR/v/bin/python - <<'E'
import pickle,os,pandas as pd, numpy as np
S=pd.DataFrame(pickle.load(open(os.environ['TMPDIR']+'/rows.pkl','rb')))
print('nowheel',S.wheel_n.isna().sum(),'mism',(S.wheel_n.notna()&(S.wheel_n!=S.wheel_ts_n)).sum())
tr=S[S.n_trials>0]
print(tr.n_no_onset.sum(), tr.n_trials.sum(), (tr.n_no_onset==tr.n_trials).sum(), tr.n_resp_before.sum(), (tr.n_resp_before>0).sum(), tr.min_resp_minus_onset.min(), (S.n_trials==0).sum())
E
```

```
nowheel 16 mism 807
257021.0 4260440 185 1554.0 229 -5637.640033333334 1
```

**Agent calls Bash**

```bash
$TMPDIR/v/bin/python $TMPDIR/mk.py && python3 - <<'E'
p='entry.yaml'
s=open(p).read()
s=s.replace('''  runtime_minutes: 57
helpers:''','''  runtime_minutes: 57
- path: earlier_findings.ipynb
  title: Findings of attempt ibl-2021-01 checked on version 0.211209.1413
  runtime_minutes: 8
helpers:''')
open(p,'w').write(s)
E
cd ../.. && python tools/entry.py lock entries/ibl-2021 2>&1 | tail -3 && git status --short && python tools/entry.py check entries/ibl-2021 2>&1 | tail -5; date -u
```

```
wrote ibl-2021/requirements.lock.txt (Python 3.13, with hashes)
 M entries/ibl-2021/entry.yaml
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
?? earlier-entry/
?? entries/ibl-2021/earlier_findings.ipynb
?? scripts
0 error(s)
Sat Dec 12 12:46:47 UTC 2026
```

**Agent calls Bash**

```bash
date -u; time python tools/entry.py all entries/ibl-2021 2>&1 | tail -15; date -u
```

**Agent calls Agent**

```json
{
 "description": "Diagnose fig2 outcome differences",
 "subagent_type": "general-purpose",
 "prompt": "You are helping diagnose why two attempts at reproducing the same paper got different outcomes on two claims. Work read-only: do not edit, create or delete any file in the repository at  do not run git commands that change anything, and do not run long computations (no streaming of the dataset; a tiny Python check on numbers already printed is fine). Do not use em dashes in your answer.\n\nContext. Paper: The International Brain Laboratory (2021), eLife 10:e63711. Data: DANDI:000045 version 0.211209.1413; both attempts read the same version. Claims file with each claim's criterion: claims/ibl-2021.yaml (the header defines shared readings: P1, training days, lab test, median filter, etc.). Earlier attempt ibl-2021-01: record attempts/ibl-2021-01.yaml (outcomes, notes, deviations, and `verifications` rounds), notebook earlier-entry/reproduce_ibl_2021.ipynb (may have outputs), helper earlier-entry/ibl_behavior.py. Later attempt ibl-2021-02: record attempts/ibl-2021-02.yaml, notebook entries/ibl-2021/ibl_2021.ipynb (committed without outputs; look at its markdown result cells and code), helper entries/ibl-2021/ibl_behavior.py. Transcripts of the later attempt's author and verifiers are in transcripts/ibl-2021/*.md (the *-report.md files are short summaries; they may contain printed outputs of the later notebook). Each claim's code is the cell tagged `claim:<id>` (cell metadata tags) and the helper functions it calls, plus whatever earlier cells compute its inputs. Known global differences you should take into account: 01 used protocol pilot-10 and 02 pilot-20; 01 kept 177 mice of the paper's project (it left out SWC_029 only?) while 02 keeps 176 (leaves out SWC_029 and SWC_030); 01 uses pandas centred rolling median and counts training days in its own way, 02 uses scipy medfilt and the code's training_day; P1 definitions may differ in detail. Verify these against the code rather than trusting them.\n\nClaims to diagnose:\n1. fig2g-days-differ-across-labs: 01 partially_reproduced, 02 not_reproduced.\n2. fig2bc-threshold-bias-iqr: 01 partially_reproduced, 02 not_reproduced.\n\nFor each claim: read the criterion in the claims file; both attempts' outcome, measured values, notes, deviations and verification rounds; and the code each used. Find the main reason the outcomes differ, one of: dataset_changed; protocol_changed or claims_changed (the rule or the criterion applied differs); reading (the paper or criterion leaves a method choice open, the attempts made different defensible choices, and the numbers differ because of it); error (an attempt's code or record has a mistake: a bug, wrong column, misapplied formula, unhandled data problem, a number the code does not support; say which attempt, and the file and cell index or line); label (essentially the same numbers, criterion applied differently); random; data_used (different sessions, units, files or exclusions of the same version); unclear. Check in particular whether each attempt applied the criterion correctly to its own numbers (e.g. for fig2g, what p threshold and which IQRs the criterion asks for partial vs not reproduced; for fig2bc, how many bounds and what narrowing the criterion requires for partial). Also say which outcome the evidence best supports, if any, and your confidence (high/medium/low).\n\nReport for each claim: cause; for reading the open choice and what each chose in one sentence; for error, which attempt and where; a 1 to 3 sentence note with the exact numbers from the records/notebooks; supports; confidence; and the evidence you relied on (file, cell index, quoted lines). Keep numbers exactly as the records and notebooks give them."
}
```

**Agent calls Agent**

```json
{
 "description": "Diagnose fig2s2 and fig3s2a differences",
 "subagent_type": "general-purpose",
 "prompt": "You are helping diagnose why two attempts at reproducing the same paper got different outcomes on two claims. Work read-only: do not edit, create or delete any file in the repository at  do not run git commands that change anything, and do not run long computations (no streaming of the dataset; a tiny Python check on numbers already printed is fine). Do not use em dashes in your answer.\n\nContext. Paper: The International Brain Laboratory (2021), eLife 10:e63711. Data: DANDI:000045 version 0.211209.1413; both attempts read the same version. Claims file with each claim's criterion: claims/ibl-2021.yaml (the header defines shared readings: P1, training days, lab test, median filter, etc.). Earlier attempt ibl-2021-01: record attempts/ibl-2021-01.yaml (outcomes, notes, deviations, and `verifications` rounds), notebook earlier-entry/reproduce_ibl_2021.ipynb (may have outputs), helper earlier-entry/ibl_behavior.py. Later attempt ibl-2021-02: record attempts/ibl-2021-02.yaml, notebook entries/ibl-2021/ibl_2021.ipynb (committed without outputs; look at its markdown result cells and code), helper entries/ibl-2021/ibl_behavior.py. Transcripts of the later attempt's author and verifiers are in transcripts/ibl-2021/*.md (the *-report.md files are short summaries; they may contain printed outputs of the later notebook). Each claim's code is the cell tagged `claim:<id>` (cell metadata tags) and the helper functions it calls, plus whatever earlier cells compute its inputs. Known global differences you should take into account: 01 used protocol pilot-10 and 02 pilot-20; 01 kept 177 mice of the paper's project while 02 keeps 176 (leaves out SWC_029 and SWC_030); 01 uses pandas centred rolling median and counts training days in its own way, 02 uses scipy medfilt and the code's training_day; 01 analyses all mice with P1 under its readings while 02 restricts the basic-proficiency analyses to complete-history mice. Verify these against the code rather than trusting them.\n\nClaims to diagnose:\n1. fig2s2-variability-decreases: 01 partially_reproduced, 02 reproduced. Note 02 matched at days 14 and 39 (the criterion names days 15 and 40, and 02 argues 14 and 39 are the same days if the text counts from 1); 01 reported days 15 and 40. Determine what the criterion says about the day indexing and whether each attempt's day numbering is 0- or 1-based.\n2. fig3s2a-trial-duration: 01 partially_reproduced (median 420.45 ms, s.d. 219.4, KW p 0.061) and 02 not_reproduced (419.0 ms, 218.6, p 0.0798). Numbers are close; check what the criterion's tolerance and its partial rule say and whether either attempt misapplied it (01 called 420.45 against 468 +- 46.8 \"just below\"; 02 gives tolerance 421.2 to 514.8).\n\nFor each claim: read the criterion in the claims file; both attempts' outcome, measured values, notes, deviations and verification rounds; and the code each used. Find the main reason the outcomes differ, one of: dataset_changed; protocol_changed or claims_changed (the rule or the criterion applied differs); reading (the paper or criterion leaves a method choice open, the attempts made different defensible choices, and the numbers differ because of it); error (an attempt's code or record has a mistake; say which attempt, and the file and cell index or line); label (essentially the same numbers, criterion applied differently); random; data_used (different sessions, units, files or exclusions of the same version); unclear. Also say which outcome the evidence best supports, if any, and your confidence (high/medium/low).\n\nReport for each claim: cause; for reading the open choice and what each chose in one sentence; for error, which attempt and where; a 1 to 3 sentence note with the exact numbers; supports; confidence; and the evidence you relied on (file, cell index, quoted lines). Keep numbers exactly as the records and notebooks give them."
}
```

**Agent calls Agent**

```json
{
 "description": "Diagnose fig3s1bc and fig5cf differences",
 "subagent_type": "general-purpose",
 "prompt": "You are helping diagnose why two attempts at reproducing the same paper got different outcomes on two claims. Work read-only: do not edit, create or delete any file in the repository at  do not run git commands that change anything, and do not run long computations (no streaming of the dataset; a tiny Python check on numbers already printed is fine). Do not use em dashes in your answer.\n\nContext. Paper: The International Brain Laboratory (2021), eLife 10:e63711. Data: DANDI:000045 version 0.211209.1413; both attempts read the same version. Claims file with each claim's criterion: claims/ibl-2021.yaml (the header defines shared readings: P1, P1b, P2, sessions S1/S2, lab test, GLM, etc.). Earlier attempt ibl-2021-01: record attempts/ibl-2021-01.yaml (outcomes, notes, deviations, and `verifications` rounds), notebook earlier-entry/reproduce_ibl_2021.ipynb (may have outputs), helper earlier-entry/ibl_behavior.py. Later attempt ibl-2021-02: record attempts/ibl-2021-02.yaml, notebook entries/ibl-2021/ibl_2021.ipynb (committed without outputs; look at its markdown result cells and code), helper entries/ibl-2021/ibl_behavior.py. Transcripts of the later attempt's author and verifiers are in transcripts/ibl-2021/*.md (the *-report.md files are short summaries; they may contain printed outputs). Each claim's code is the cell tagged `claim:<id>` (cell metadata tags) and the helper functions it calls, plus earlier cells that compute its inputs. Known global differences to take into account: 01 used protocol pilot-10 and 02 pilot-20; 01 kept 177 mice of the paper's project while 02 keeps 176 (leaves out SWC_029 and SWC_030); 01 analyses all mice with P1/P2 while 02 restricts to complete-history mice; P1b and P2 definitions may differ in detail. Verify these against the code rather than trusting them.\n\nClaims to diagnose:\n1. fig3s1bc-choice-consistency-full: 01 not_reproduced (choice consistency 98.2 against null 82.5, p = 0.017, 60 mice; bias shift p = 0.154), 02 partially_reproduced (choice consistency p = 0.0338, bias shift p = 0.1406, 61 mice). Both find the choice part fails and the bias part holds, so check what the criterion says for partial vs not reproduced and whether either attempt misapplied it.\n2. fig5cf-glm-weights: 01 partially_reproduced, 02 reproduced. 01 on the code's sessions with 50% reading (a) found the four history weights within tolerance (0.2021, 0.4299, 0.2974, 0.4404) but the mean visual weights do not increase with contrast; 02 on the code's sessions with reading a found 0.203, 0.432, 0.304, 0.446 and visual weights rising with contrast in every fit set. Find why the increase check differs: e.g. how the 50% weight is handled (only 7 of 70 mice shown 50% in basic task), how the means are taken (over mice with the weight, NaN handling), the GLM design, the P1b sessions, the regularisation, or the test of \"increase\" itself. Read 01's cell tagged claim:fig5cf-glm-weights and the cell computing GLM; and 02's corresponding cells.\n\nFor each claim: read the criterion; both attempts' outcome, measured values, notes, deviations and verification rounds; and the code. Find the main reason the outcomes differ, one of: dataset_changed; protocol_changed or claims_changed (the rule or the criterion applied differs); reading (the paper or criterion leaves a method choice open, the attempts made different defensible choices, and the numbers differ because of it); error (an attempt's code or record has a mistake; say which attempt, and the file and cell index or line); label (essentially the same numbers, criterion applied differently); random; data_used (different sessions, units, files or exclusions of the same version); unclear. Also say which outcome the evidence best supports, if any, and your confidence (high/medium/low).\n\nReport for each claim: cause; for reading the open choice and what each chose in one sentence; for error, which attempt and where; a 1 to 3 sentence note with the exact numbers; supports; confidence; and the evidence you relied on (file, cell index, quoted lines). Keep numbers exactly as the records and notebooks give them."
}
```

```
Sat Dec 12 12:46:55 UTC 2026
Installed kernelspec registry-ibl-2021 in executed/ibl-2021/.venv/share/jupyter/kernels/registry-ibl-2021
took 66 minutes; the limit is 60
0 error(s)
FAIL  ibl_2021.ipynb  (3990 s)
pass  earlier_findings.ipynb  (319 s)

real	72m0.622s
user	214m21.621s
sys	1m28.926s
Sat Dec 12 13:58:56 UTC 2026
```

**Subagent prompt**

You are helping diagnose why two attempts at reproducing the same paper got different outcomes on two claims. Work read-only: do not edit, create or delete any file in the repository at  do not run git commands that change anything, and do not run long computations (no streaming of the dataset; a tiny Python check on numbers already printed is fine). Do not use em dashes in your answer.

Context. Paper: The International Brain Laboratory (2021), eLife 10:e63711. Data: DANDI:000045 version 0.211209.1413; both attempts read the same version. Claims file with each claim's criterion: claims/ibl-2021.yaml (the header defines shared readings: P1, training days, lab test, median filter, etc.). Earlier attempt ibl-2021-01: record attempts/ibl-2021-01.yaml (outcomes, notes, deviations, and `verifications` rounds), notebook earlier-entry/reproduce_ibl_2021.ipynb (may have outputs), helper earlier-entry/ibl_behavior.py. Later attempt ibl-2021-02: record attempts/ibl-2021-02.yaml, notebook entries/ibl-2021/ibl_2021.ipynb (committed without outputs; look at its markdown result cells and code), helper entries/ibl-2021/ibl_behavior.py. Transcripts of the later attempt's author and verifiers are in transcripts/ibl-2021/*.md (the *-report.md files are short summaries; they may contain printed outputs of the later notebook). Each claim's code is the cell tagged `claim:<id>` (cell metadata tags) and the helper functions it calls, plus whatever earlier cells compute its inputs. Known global differences you should take into account: 01 used protocol pilot-10 and 02 pilot-20; 01 kept 177 mice of the paper's project (it left out SWC_029 only?) while 02 keeps 176 (leaves out SWC_029 and SWC_030); 01 uses pandas centred rolling median and counts training days in its own way, 02 uses scipy medfilt and the code's training_day; P1 definitions may differ in detail. Verify these against the code rather than trusting them.

Claims to diagnose:
1. fig2g-days-differ-across-labs: 01 partially_reproduced, 02 not_reproduced.
2. fig2bc-threshold-bias-iqr: 01 partially_reproduced, 02 not_reproduced.

For each claim: read the criterion in the claims file; both attempts' outcome, measured values, notes, deviations and verification rounds; and the code each used. Find the main reason the outcomes differ, one of: dataset_changed; protocol_changed or claims_changed (the rule or the criterion applied differs); reading (the paper or criterion leaves a method choice open, the attempts made different defensible choices, and the numbers differ because of it); error (an attempt's code or record has a mistake: a bug, wrong column, misapplied formula, unhandled data problem, a number the code does not support; say which attempt, and the file and cell index or line); label (essentially the same numbers, criterion applied differently); random; data_used (different sessions, units, files or exclusions of the same version); unclear. Check in particular whether each attempt applied the criterion correctly to its own numbers (e.g. for fig2g, what p threshold and which IQRs the criterion asks for partial vs not reproduced; for fig2bc, how many bounds and what narrowing the criterion requires for partial). Also say which outcome the evidence best supports, if any, and your confidence (high/medium/low).

Report for each claim: cause; for reading the open choice and what each chose in one sentence; for error, which attempt and where; a 1 to 3 sentence note with the exact numbers from the records/notebooks; supports; confidence; and the evidence you relied on (file, cell index, quoted lines). Keep numbers exactly as the records and notebooks give them.

**Subagent prompt**

You are helping diagnose why two attempts at reproducing the same paper got different outcomes on two claims. Work read-only: do not edit, create or delete any file in the repository at  do not run git commands that change anything, and do not run long computations (no streaming of the dataset; a tiny Python check on numbers already printed is fine). Do not use em dashes in your answer.

Context. Paper: The International Brain Laboratory (2021), eLife 10:e63711. Data: DANDI:000045 version 0.211209.1413; both attempts read the same version. Claims file with each claim's criterion: claims/ibl-2021.yaml (the header defines shared readings: P1, training days, lab test, median filter, etc.). Earlier attempt ibl-2021-01: record attempts/ibl-2021-01.yaml (outcomes, notes, deviations, and `verifications` rounds), notebook earlier-entry/reproduce_ibl_2021.ipynb (may have outputs), helper earlier-entry/ibl_behavior.py. Later attempt ibl-2021-02: record attempts/ibl-2021-02.yaml, notebook entries/ibl-2021/ibl_2021.ipynb (committed without outputs; look at its markdown result cells and code), helper entries/ibl-2021/ibl_behavior.py. Transcripts of the later attempt's author and verifiers are in transcripts/ibl-2021/*.md (the *-report.md files are short summaries; they may contain printed outputs of the later notebook). Each claim's code is the cell tagged `claim:<id>` (cell metadata tags) and the helper functions it calls, plus whatever earlier cells compute its inputs. Known global differences you should take into account: 01 used protocol pilot-10 and 02 pilot-20; 01 kept 177 mice of the paper's project while 02 keeps 176 (leaves out SWC_029 and SWC_030); 01 uses pandas centred rolling median and counts training days in its own way, 02 uses scipy medfilt and the code's training_day; 01 analyses all mice with P1 under its readings while 02 restricts the basic-proficiency analyses to complete-history mice. Verify these against the code rather than trusting them.

Claims to diagnose:
1. fig2s2-variability-decreases: 01 partially_reproduced, 02 reproduced. Note 02 matched at days 14 and 39 (the criterion names days 15 and 40, and 02 argues 14 and 39 are the same days if the text counts from 1); 01 reported days 15 and 40. Determine what the criterion says about the day indexing and whether each attempt's day numbering is 0- or 1-based.
2. fig3s2a-trial-duration: 01 partially_reproduced (median 420.45 ms, s.d. 219.4, KW p 0.061) and 02 not_reproduced (419.0 ms, 218.6, p 0.0798). Numbers are close; check what the criterion's tolerance and its partial rule say and whether either attempt misapplied it (01 called 420.45 against 468 +- 46.8 "just below"; 02 gives tolerance 421.2 to 514.8).

For each claim: read the criterion in the claims file; both attempts' outcome, measured values, notes, deviations and verification rounds; and the code each used. Find the main reason the outcomes differ, one of: dataset_changed; protocol_changed or claims_changed (the rule or the criterion applied differs); reading (the paper or criterion leaves a method choice open, the attempts made different defensible choices, and the numbers differ because of it); error (an attempt's code or record has a mistake; say which attempt, and the file and cell index or line); label (essentially the same numbers, criterion applied differently); random; data_used (different sessions, units, files or exclusions of the same version); unclear. Also say which outcome the evidence best supports, if any, and your confidence (high/medium/low).

Report for each claim: cause; for reading the open choice and what each chose in one sentence; for error, which attempt and where; a 1 to 3 sentence note with the exact numbers; supports; confidence; and the evidence you relied on (file, cell index, quoted lines). Keep numbers exactly as the records and notebooks give them.

**Subagent prompt**

You are helping diagnose why two attempts at reproducing the same paper got different outcomes on two claims. Work read-only: do not edit, create or delete any file in the repository at  do not run git commands that change anything, and do not run long computations (no streaming of the dataset; a tiny Python check on numbers already printed is fine). Do not use em dashes in your answer.

Context. Paper: The International Brain Laboratory (2021), eLife 10:e63711. Data: DANDI:000045 version 0.211209.1413; both attempts read the same version. Claims file with each claim's criterion: claims/ibl-2021.yaml (the header defines shared readings: P1, P1b, P2, sessions S1/S2, lab test, GLM, etc.). Earlier attempt ibl-2021-01: record attempts/ibl-2021-01.yaml (outcomes, notes, deviations, and `verifications` rounds), notebook earlier-entry/reproduce_ibl_2021.ipynb (may have outputs), helper earlier-entry/ibl_behavior.py. Later attempt ibl-2021-02: record attempts/ibl-2021-02.yaml, notebook entries/ibl-2021/ibl_2021.ipynb (committed without outputs; look at its markdown result cells and code), helper entries/ibl-2021/ibl_behavior.py. Transcripts of the later attempt's author and verifiers are in transcripts/ibl-2021/*.md (the *-report.md files are short summaries; they may contain printed outputs). Each claim's code is the cell tagged `claim:<id>` (cell metadata tags) and the helper functions it calls, plus earlier cells that compute its inputs. Known global differences to take into account: 01 used protocol pilot-10 and 02 pilot-20; 01 kept 177 mice of the paper's project while 02 keeps 176 (leaves out SWC_029 and SWC_030); 01 analyses all mice with P1/P2 while 02 restricts to complete-history mice; P1b and P2 definitions may differ in detail. Verify these against the code rather than trusting them.

Claims to diagnose:
1. fig3s1bc-choice-consistency-full: 01 not_reproduced (choice consistency 98.2 against null 82.5, p = 0.017, 60 mice; bias shift p = 0.154), 02 partially_reproduced (choice consistency p = 0.0338, bias shift p = 0.1406, 61 mice). Both find the choice part fails and the bias part holds, so check what the criterion says for partial vs not reproduced and whether either attempt misapplied it.
2. fig5cf-glm-weights: 01 partially_reproduced, 02 reproduced. 01 on the code's sessions with 50% reading (a) found the four history weights within tolerance (0.2021, 0.4299, 0.2974, 0.4404) but the mean visual weights do not increase with contrast; 02 on the code's sessions with reading a found 0.203, 0.432, 0.304, 0.446 and visual weights rising with contrast in every fit set. Find why the increase check differs: e.g. how the 50% weight is handled (only 7 of 70 mice shown 50% in basic task), how the means are taken (over mice with the weight, NaN handling), the GLM design, the P1b sessions, the regularisation, or the test of "increase" itself. Read 01's cell tagged claim:fig5cf-glm-weights and the cell computing GLM; and 02's corresponding cells.

For each claim: read the criterion; both attempts' outcome, measured values, notes, deviations and verification rounds; and the code. Find the main reason the outcomes differ, one of: dataset_changed; protocol_changed or claims_changed (the rule or the criterion applied differs); reading (the paper or criterion leaves a method choice open, the attempts made different defensible choices, and the numbers differ because of it); error (an attempt's code or record has a mistake; say which attempt, and the file and cell index or line); label (essentially the same numbers, criterion applied differently); random; data_used (different sessions, units, files or exclusions of the same version); unclear. Also say which outcome the evidence best supports, if any, and your confidence (high/medium/low).

Report for each claim: cause; for reading the open choice and what each chose in one sentence; for error, which attempt and where; a 1 to 3 sentence note with the exact numbers; supports; confidence; and the evidence you relied on (file, cell index, quoted lines). Keep numbers exactly as the records and notebooks give them.

**Subagent calls Bash**

```bash
cd  cat claims/ibl-2021.yaml; ls transcripts/ibl-2021/ earlier-entry entries/ibl-2021
```

```
<persisted-output>
Output too large (65.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/94008ba8-5e2b-4d95-ad89-b86ad9029d70/tool-results/b074i3o3o.txt

Preview (first 2KB):
# Claims for The International Brain Laboratory (2021), "Standardized and reproducible measurement
# of decision-making in mice", eLife 10:e63711, on dandiset 000045 ("IBL behavioral data").
# Written by an agent (model "claude-opus-5-5", Claude Code in GitHub Actions), 2026-10-22, under
# docs/protocol.md version pilot-10.
#
# Text read: the version of record (eLife, PMC8137147, as served by Europe PMC), full text with
# Results, figure legends and figure supplement legends, Materials and methods, Appendix 1 (table 1,
# standardization and proficiency criteria), the decision letter and author response. The only
# supplementary file is eLife's transparent reporting form; it holds no results. The Methods refer
# the psychometric fitting procedure and the full training criteria to "Protocol 2" (IBL Protocol
# for Mice Training, figshare doi:10.6084/m9.figshare.11634729.v3), which is not in paper/ and was
# not read; the code below settles the fitting procedure.
#
# Code read: github.com/int-brain-lab/paper-behavior at commit
# edc453189104a1f76f4b2ab230cd86f2140e3f63 (the commit the paper archives at Software Heritage).
# One script per figure panel; each queries the IBL DataJoint pipeline (or CSV extracts of it) and
[... 11 more lines not kept]
```

**Subagent calls Bash**

```bash
cd  grep -n "fig2s2-variability-decreases\|fig3s2a-trial-duration" -A40 claims/ibl-2021.yaml | head -150; sed -n 1,80p claims/ibl-2021.yaml
```

**Subagent calls Bash**

```bash
cd  grep -n "fig3s1bc-choice-consistency-full\|fig5cf-glm-weights" -A40 claims/ibl-2021.yaml | head -150; wc -l claims/ibl-2021.yaml
```

```
375:- id: fig2s2-variability-decreases
376-  statement: >-
377-    Variability in performance across mice decreased with training but did not disappear; between
378-    training days 15 and 40, mean easy-trial performance rose from 80.7% to 91.1% while its s.d.
379-    across mice fell from 19.1% to 10.1%.
380-  source: Results, Training succeeded but with different rates across mice and laboratories,
381-    paragraph 3; Figure 2, figure supplement 2
382-  quote: >-
383-    For example, between training days 15 and 40, when the average performance on easy trials of
384-    the mice increased from 80.7% to 91.1%, the variation across mice (s.d.) of performance on
385-    easy trials decreased from 19.1% to 10.1%.
386-  expected:
387-  - quantity: mean easy-trial performance, day 15
388-    value: 80.7
389-    tolerance: 8.07
390-    unit: "%"
391-  - quantity: mean easy-trial performance, day 40
392-    value: 91.1
393-    tolerance: 9.11
394-    unit: "%"
[... 155 more lines not kept]
```

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Subagent calls Grep**

```json
{
 "pattern": "fig3s1bc-choice-consistency-full|fig5cf-glm-weights",
 "path": "claims/ibl-2021.yaml",
 "output_mode": "content"
}
```

```
744:- id: fig3s1bc-choice-consistency-full
1055:- id: fig5cf-glm-weights
1121:  - fig5cf-glm-weights
1123:    Per-mouse weights from fig5cf-glm-weights, mice with both fits; scipy ttest_rel of full
1156:  - fig5cf-glm-weights
1158:    Fits as in fig5cf-glm-weights with 5-fold cross-validation, folds shuffled (the code sets no
```

**Subagent calls Bash**

```bash
cd  f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/94008ba8-5e2b-4d95-ad89-b86ad9029d70/tool-results/b074i3o3o.txt; grep -n "^  - id:\|^- id:\|fig2g\|fig2bc" claims/ibl-2021.yaml | head -50; tail -30 $f
```

```
115:- id: cohort-counts
142:- id: fig2g-days-to-proficiency
173:- id: fig2g-days-differ-across-labs
198:  - fig2g-days-to-proficiency
200:    Days per mouse as in fig2g-days-to-proficiency, under both of its readings. Kruskal-Wallis test
205:- id: fig2s1-trials-to-proficiency
238:  - fig2g-days-to-proficiency
240:    Per mouse, the summed trial counts of the training days counted in fig2g-days-to-proficiency
251:- id: fig2h-proportion-learned-40-days
278:- id: fig2bc-threshold-bias-iqr
337:- id: fig2-abs-bias-threshold-during-training
367:  - fig2bc-threshold-bias-iqr
369:    Same per-session values and readings as fig2bc-threshold-bias-iqr. No code computes these
375:- id: fig2s2-variability-decreases
415:- id: early-sessions-predict-slow-learners
437:  - fig2g-days-to-proficiency
440:    describe it. Learning-speed quartiles from days to P1 (fig2g-days-to-proficiency; trials to
451:- id: fig3c-easy-errors-basic
474:- id: fig3de-threshold-bias-basic
509:- id: fig3cde-no-lab-difference-medians
[... 58 more lines not kept]
```

**Subagent calls Bash**

```bash
cd  sed -n 80,140p claims/ibl-2021.yaml; sed -n 1200,1257p claims/ibl-2021.yaml; git log --oneline -8 -- claims/ibl-2021.yaml
```

```
#   after P1. Variant, the code's "biased" criterion: the first biased-protocol session with
#   status trained_1b. In the pipeline a biased session has that status when the mouse had it
#   before or its last three sessions (any protocol, trials of all blocks pooled) meet the 1b
#   criteria; a mouse that met only 1a has trained_1a until then, and no P1b if never (answer of
#   2026-10-22).
# - 50:50 sessions are the basic-task (training protocol) sessions with all their trials, repeat
#   trials included. The pipeline (BehavioralSummaryByDate) gives prob_left 0.5 to every trial of
#   a training-protocol day ("0.5 for trainingChoiceWorld") and does not read the trial's
#   probability; the code's prob_left == 0.5 (figure2af_learning_curves_all_parameters.py) thus
#   selects those days (answer of 2026-10-22).
# - Lab test (code figure3cde and others). Each variable is first tested for normality over all
#   mice (scipy normaltest); the code runs a Kruskal-Wallis test across labs when p < 0.05 and a
#   one-way ANOVA otherwise. Where the paper names the test, the named test is the main reading and
#   the code's switch a variant.
# - Lab classifier (Methods, Classification of laboratory membership; code figure3f). scikit-learn
#   classifier with default settings, 8 mice drawn at random from each lab without replacement,
#   2000 times; leave-one-out cross-validation over the 56 mice; accuracy = fraction correctly
#   classified; a null from shuffling the lab labels in each subsample; positive control adds the
#   lab's time zone as a feature. Code seed 424242; Random Forest with 100 trees and
#   random_state 424242; Logistic Regression with solver liblinear. Subsample size: the Methods
[... 100 more lines not kept]
```

**Subagent calls Read**

```json
{
 "file_path": "claims/ibl-2021.yaml",
 "offset": 744,
 "limit": 50
}
```

```
744	- id: fig3s1bc-choice-consistency-full
745	  statement: >-
746	    In the full task, neither choice fractions nor the bias shift between blocks were more
747	    consistent within laboratories than expected by chance.
748	  source: Figure 3, figure supplement 1b,c legend; Results, Performance in the full task was
749	    indistinguishable across laboratories, paragraph 4
750	  quote: >-
751	    Within-lab choice consistency on the full task was not higher than expected by chance,
752	    p=0.25. ... Within-lab consistency in bias shift was not higher than expected by chance
753	    (p=0.31).
754	  statistics:
755	  - about: choice consistency, full task
756	    test: permutation test against 10,000 shuffles of lab labels
757	    p: 0.25
758	    n: 98 mice in 7 laboratories
759	  - about: bias shift consistency
760	    test: permutation test against 10,000 shuffles of lab labels
761	    p: 0.31
762	    n: 98 mice in 7 laboratories
763	  depends_on:
[... 30 more lines not kept]
```

**Subagent calls Bash**

```bash
cd  sed -n 1,114p claims/ibl-2021.yaml; sed -n 142,205p claims/ibl-2021.yaml; sed -n 278,337p claims/ibl-2021.yaml; sed -n 1217,1300p claims/ibl-2021.yaml
```

**Subagent calls Read**

```json
{
 "file_path": "claims/ibl-2021.yaml",
 "offset": 1055,
 "limit": 66
}
```

```
1055	- id: fig5cf-glm-weights
1056	  statement: >-
1057	    In a logistic choice model fitted to each mouse, visual weights grew with contrast to above 3
1058	    at 100% contrast, while weights for past choices were much smaller and positive after both
1059	    rewarded (basic 0.19, full 0.42) and unrewarded (basic 0.33, full 0.46) trials, indicating
1060	    perseverance.
1061	  source: Results, A probabilistic model reveals common strategies across mice and laboratories,
1062	    paragraph 2; Figure 5c,d,f,g
1063	  quote: >-
1064	    As expected, visual terms had large weights, which grew with contrast to reach values above 3
1065	    at 100% contrast. Weights for non-sensory factors were much lower ( Figure 5c,f , note
1066	    different scale). Weights for past choices were positive for both rewarded (basic 0.19, full
1067	    0.42) and unrewarded previous trials (basic 0.33, full 0.46)
1068	  expected:
1069	  - quantity: mean rewarded past-choice weight, basic task
1070	    value: 0.19
1071	    tolerance: 0.019
1072	  - quantity: mean rewarded past-choice weight, full task
1073	    value: 0.42
1074	    tolerance: 0.042
[... 46 more lines not kept]
```

```
# Claims for The International Brain Laboratory (2021), "Standardized and reproducible measurement
# of decision-making in mice", eLife 10:e63711, on dandiset 000045 ("IBL behavioral data").
# Written by an agent (model "claude-opus-5-5", Claude Code in GitHub Actions), 2026-10-22, under
# docs/protocol.md version pilot-10.
#
# Text read: the version of record (eLife, PMC8137147, as served by Europe PMC), full text with
# Results, figure legends and figure supplement legends, Materials and methods, Appendix 1 (table 1,
# standardization and proficiency criteria), the decision letter and author response. The only
# supplementary file is eLife's transparent reporting form; it holds no results. The Methods refer
# the psychometric fitting procedure and the full training criteria to "Protocol 2" (IBL Protocol
# for Mice Training, figshare doi:10.6084/m9.figshare.11634729.v3), which is not in paper/ and was
# not read; the code below settles the fitting procedure.
#
# Code read: github.com/int-brain-lab/paper-behavior at commit
# edc453189104a1f76f4b2ab230cd86f2140e3f63 (the commit the paper archives at Software Heritage).
# One script per figure panel; each queries the IBL DataJoint pipeline (or CSV extracts of it) and
# uses paper_behavior_functions.py for the shared selection, trial coding and psychometric fit. The
# psychometric fit itself is brainbox.behavior.pyschofit (ibllib), which the repository imports.
# The code for the Random Forest prediction of slow learners (Results, Training succeeded,
# paragraph 4) and for Figure 5, figure supplement 1c statistics is not in the repository.
[... 270 more lines not kept]
```

**Subagent calls Bash**

```bash
cd  grep -n "^- date\|^  - date\|protocol\|kind:" claims/ibl-2021.yaml | head -40; ls attempts | grep ibl; ls transcripts/ibl-2021/
```

```
4:# docs/protocol.md version pilot-10.
33:# start and end times and task protocol (basic "training" or full "biased"). The dandiset's
57:#   protocol); "trials completed" is the session's n_trials, all trials including no-response
69:# - Basic sessions (S1). The basic (training protocol) sessions of the P1 training day and the two
75:# - Full sessions (S2). The full task (biased protocol) sessions of the P2 training day and the two
79:#   in the basic task, it proceeded to the full task"): the first biased-protocol session on or
80:#   after P1. Variant, the code's "biased" criterion: the first biased-protocol session with
82:#   before or its last three sessions (any protocol, trials of all blocks pooled) meet the 1b
85:# - 50:50 sessions are the basic-task (training protocol) sessions with all their trials, repeat
87:#   a training-protocol day ("0.5 for trainingChoiceWorld") and does not read the trial's
707:  kind: link
717:    stated) is reported. Added by the author of attempt ibl-2021-01 (protocol, Author, step
1087:    training days P1b-2 to P1b+3, split into basic and full by protocol; the Methods say three
1252:- date: 2026-10-22
1253:  kind: agent
1268:  - Open. Tolerances on means given as mean +- s.d. over mice use 10% of the mean (header), not the s.d.; protocol's "stated spread" could be read otherwise, kept because an s.d. across mice is not an uncertainty of the mean.
ibl-2021-01.yaml
ibl-2021-02.yaml
ibl-2025-01.yaml
weible-2022-01.yaml
[... 16 more lines not kept]
```

**Subagent calls Bash**

```bash
sed -n 1,140p claims/ibl-2021.yaml
```

```
# Claims for The International Brain Laboratory (2021), "Standardized and reproducible measurement
# of decision-making in mice", eLife 10:e63711, on dandiset 000045 ("IBL behavioral data").
# Written by an agent (model "claude-opus-5-5", Claude Code in GitHub Actions), 2026-10-22, under
# docs/protocol.md version pilot-10.
#
# Text read: the version of record (eLife, PMC8137147, as served by Europe PMC), full text with
# Results, figure legends and figure supplement legends, Materials and methods, Appendix 1 (table 1,
# standardization and proficiency criteria), the decision letter and author response. The only
# supplementary file is eLife's transparent reporting form; it holds no results. The Methods refer
# the psychometric fitting procedure and the full training criteria to "Protocol 2" (IBL Protocol
# for Mice Training, figshare doi:10.6084/m9.figshare.11634729.v3), which is not in paper/ and was
# not read; the code below settles the fitting procedure.
#
# Code read: github.com/int-brain-lab/paper-behavior at commit
# edc453189104a1f76f4b2ab230cd86f2140e3f63 (the commit the paper archives at Software Heritage).
# One script per figure panel; each queries the IBL DataJoint pipeline (or CSV extracts of it) and
# uses paper_behavior_functions.py for the shared selection, trial coding and psychometric fit. The
# psychometric fit itself is brainbox.behavior.pyschofit (ibllib), which the repository imports.
# The code for the Random Forest prediction of slow learners (Results, Training succeeded,
# paragraph 4) and for Figure 5, figure supplement 1c statistics is not in the repository.
[... 120 more lines not kept]
```

**Subagent calls Bash**

```bash
cd  for f in attempts/ibl-2021-01.yaml attempts/ibl-2021-02.yaml; do echo "=== $f"; head -60 $f; grep -n "fig2g-days-differ-across-labs\|fig2bc-threshold-bias-iqr" $f; done
```

```
=== attempts/ibl-2021-01.yaml
schema_version: 3
id: ibl-2021-01
datasets:
- archive: dandi
  id: "000045"
  version: 0.211209.1413
  doi: 10.48324/dandi.000045/0.211209.1413
  relation: primary
paper: doi:10.7554/elife.63711
date: 2026-10-22
entry: ibl-2021
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code (GitHub Actions)
    model: claude-opus-5-5
    protocol: pilot-10
[... 118 more lines not kept]
```

**Subagent**

Now the protocol rules on partial outcomes, in both versions.

**Subagent calls Bash**

```bash
ls docs/; grep -n -i "partial" docs/protocol.md | head -40; git log --oneline -3 -- docs/protocol.md 2>/dev/null | cat
```

**Subagent calls Bash**

```bash
cd  sed -n 1,60p attempts/ibl-2021-01.yaml; echo ======; sed -n 1,60p attempts/ibl-2021-02.yaml
```

```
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
266:     their notes say how the partial link bears on them. A label that
521:  - `partially_reproduced`: the effect is present but weaker, or holds only in
634:If any outcome is `not_reproduced` or `partially_reproduced`, the entry's
```

```
schema_version: 3
id: ibl-2021-01
datasets:
- archive: dandi
  id: "000045"
  version: 0.211209.1413
  doi: 10.48324/dandi.000045/0.211209.1413
  relation: primary
paper: doi:10.7554/elife.63711
date: 2026-10-22
entry: ibl-2021
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code (GitHub Actions)
    model: claude-opus-5-5
    protocol: pilot-10
  runner:
[... 101 more lines not kept]
```

**Subagent calls Bash**

```bash
cd  sed -n 60,140p attempts/ibl-2021-01.yaml; echo ----; sed -n 560,640p attempts/ibl-2021-01.yaml; echo ---; sed -n 840,900p attempts/ibl-2021-01.yaml
```

```
+- 5.9. The s.d. is 11.39 (against 13.0 +- 1.3) and the fastest mouse takes 5 or 4 days (against
    3 +- 0.3); two of four values are within tolerance. The variants give means of 17.73 to 23.17
    days and at most two values within tolerance. Six of the 136 whole-training mice have their
    first session in the dataset's first 7 days, where an earlier start would go unseen; without the
    2 of them that reach P1 the mean is 19.40 days (s.d. 10.98, fastest 5, slowest 58), again two of
    four within tolerance. The five fastest mice start between 2019-08-06 and 2019-11-21. The
    answers changed P1 (see cohort-counts); the outcome is the same as before
    (partially_reproduced). Measured is the main reading, counting the P1 day.
  deviations:
  - 83 mice, against 140.
- claim: fig2g-days-differ-across-labs
  outcome: partially_reproduced
  notebook: reproduce_ibl_2021.ipynb
  output: claim:fig2g-days-differ-across-labs
  measured: [7.75, 5.75]
  notes: Kruskal-Wallis across labs p = 0.029 under the main reading (0.023 to 0.088 under the
    variants), never below 0.001; the code's switch gives the same tests. Lab 2 interquartile range
    7.75 days (within 8 +- 0.8), Lab 6 5.75 days (against 22 +- 2.2). The labs differ at p < 0.05
    but not at the p < 0.001 the criterion requires, and one of the two ranges matches, so the
    effect is present but weaker. Changed from not_reproduced after the verifier's round 1, which
[... 205 more lines not kept]
```

**Subagent calls Bash**

```bash
cd  sed -n 505,560p docs/protocol.md; head -5 docs/protocol.md; grep -n "pilot-" docs/protocol.md | head
```

```
Write `attempts/<paper>-<nn>.yaml`, numbered after the paper's earlier attempts.

- **`datasets`**: every dataset the attempt used, each with `archive`, `id`,
  the pinned `version`, its `doi` where the archive gives one, and
  `relation` as `papers/datasets/<paper>.yaml` gives it (`primary` or
  `reuses`). Use as many of the paper's datasets as can be loaded.
- **`missing_datasets`**: each dataset the paper's claims rest on that this
  attempt could not use, with `archive` and `id` where it has them, and
  `why` (not in any open archive, not yet converted, unreadable). A missing
  dataset does not stop the attempt: test what the others allow, and block
  each claim that needs a missing one with `dataset_missing`. The site flags
  the attempt, so that a later one can add the dataset.

- **One outcome per claim**, including blocked ones. The outcome describes the
  result, not the method:
  - `reproduced`: the result matches the claim.
  - `partially_reproduced`: the effect is present but weaker, or holds only in
    part.
  - `not_reproduced`: the analysis ran and the result differs.
  - `blocked`: the claim could not be tested; give `blocked_by` and say why.
[... 46 more lines not kept]
```

**Subagent calls Bash**

```bash
cd  for f in attempts/ibl-2021-01.yaml attempts/ibl-2021-02.yaml; do echo "=== $f"; grep -n "fig2s2-variability-decreases\|fig3s2a-trial-duration" $f; done
```

```
=== attempts/ibl-2021-01.yaml
144:- claim: fig2s2-variability-decreases
147:  output: claim:fig2s2-variability-decreases
217:- claim: fig3s2a-trial-duration
220:  output: claim:fig3s2a-trial-duration
625:  - claim: fig2s2-variability-decreases
658:  - claim: fig3s2a-trial-duration
888:  - claim: fig2s2-variability-decreases
921:  - claim: fig3s2a-trial-duration
=== attempts/ibl-2021-02.yaml
197:- claim: fig2s2-variability-decreases
200:  output: claim:fig2s2-variability-decreases
298:- claim: fig3s2a-trial-duration
301:  output: claim:fig3s2a-trial-duration
768:  - claim: fig2s2-variability-decreases
811:  - claim: fig3s2a-trial-duration
1044:  - claim: fig2s2-variability-decreases
1081:  - claim: fig3s2a-trial-duration
1235:  reviewed: Round 3. The one proposed change of outcome (fig2s2-variability-decreases) and the analysis behind it in the executed
1238:  - claim: fig2s2-variability-decreases
```

**Subagent calls Bash**

```bash
cd  sed -n 60,175p attempts/ibl-2021-02.yaml; echo ----; sed -n 700,770p attempts/ibl-2021-02.yaml; echo ---; sed -n 980,1050p attempts/ibl-2021-02.yaml
```

```
mean 19.45 (also within tolerance), s.d. 10.80, min 5, max 58. Measured values are those of reading B; under both readings
    the mean and maximum are within tolerance and the s.d. and minimum are not. With the pipeline's check of the current session
    only (a variant), reading B gives 17.31, 10.26, 3 and 48. Five of the 82 mice get a recomputed P1 after their first full-task
    session, and NYU-07 (one of them) and SWC_001 start on the dataset's first date, so their training may have begun before
    it; with the five left out reading B gives 17.91, 10.38, 4 and 57, and with all six 17.79, 10.39, 4 and 57, the same outcome.
    17 mice have gaps of 10 to 19 days before P1, eight of them Lab 6 mice in August and September 2019; if the deposit lacks
    sessions there, days to P1 are undercounted, which the files cannot tell.
  deviations:
  - Training time is counted only for the 136 mice (of the 176 in the paper's project) whose first session in the dataset
    is a stage-1 basic session (100% and 50% contrasts only); the dataset starts on 2019-06-11, so the other 40 mice began
    training before it.
  - P1 and P2 are recomputed from the trials by Appendix 1, table 1d, as the claims header gives them; the files carry no
    training status.
  - 82 mice, against the paper's 140.
  - The two mice outside project ibl_neuropixel_brainwide_01 (SWC_029, SWC_030) are left out, as the claims header gives the
    paper's selection; no session falls after the code's CUTOFF_DATE (2020-03-23), and the session the code excludes is not
    in the dataset.
- claim: fig2g-days-differ-across-labs
  outcome: not_reproduced
  notebook: ibl_2021.ipynb
[... 240 more lines not kept]
```

**Subagent calls Bash**

```bash
cd  f=attempts/ibl-2021-01.yaml; sed -n 140,165p $f; sed -n 215,235p $f; sed -n 560,580p $f; sed -n 620,675p $f; sed -n 840,850p $f; sed -n 885,940p $f
```

**Subagent calls Bash**

```bash
cd  for f in attempts/ibl-2021-01.yaml attempts/ibl-2021-02.yaml; do echo "=== $f"; grep -n "claim: fig3s1bc-choice-consistency-full\|claim: fig5cf-glm-weights\|id: fig3s1bc-choice-consistency-full\|id: fig5cf-glm-weights" $f; done
```

```
paper's under every reading (6.30 to 8.72 against 12.1; 8.55 to 9.89 against 11.7). The
    statement's "similar across laboratories" is not tested by the criterion; lab means of the
    signed bias run from -5.11 to 2.55 (main, filtered). The answers changed P1; earlier outcome the
    same (reproduced).
- claim: fig2s2-variability-decreases
  outcome: partially_reproduced
  notebook: reproduce_ibl_2021.ipynb
  output: claim:fig2s2-variability-decreases
  measured: [86.13, 91.11, 15.17, 7.98]
  notes: The mean rises and the s.d. falls between days 15 and 40 under every reading, and the means
    are within tolerance under every reading, but no reading has both s.d.s within tolerance (15.03 to 17.12%
    at day 15 against 19.1%; 6.86 to 12.19% at day 40 against 10.1%). The answers changed P1 and
    confirm the 50:50 sessions of reading (2); earlier outcome the same (partially_reproduced).
  deviations:
  - Reading (3) averages each mouse's days within the bin before taking the mean and s.d. over mice;
    the claims file does not say how the bin is pooled.
- claim: early-sessions-predict-slow-learners
  outcome: blocked
  blocked_by: methods_underspecified
  notebook: reproduce_ibl_2021.ipynb
[... 171 more lines not kept]
```

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Subagent calls Bash**

```bash
cd  ls docs; grep -n "partially_reproduced\|partially reproduced" docs/*.md | head -30; grep -n "^version\|pilot-" docs/protocol.md | head
```

```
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
docs/badges.md:16:| All outcomes | One line with four counts: reproduced, partially reproduced, not reproduced and blocked. |
docs/badges.md:74:| All outcomes | `badge/<archive>/<id>-outcomes.svg` | One line with four counts: reproduced, partially reproduced, not reproduced and blocked. An outcome with no claim is shown as 0. |
docs/badges.md:160:| All outcomes | `badge/papers/<key>-outcomes.svg` | One line with four counts: reproduced, partially reproduced, not reproduced and blocked. An outcome with no claim is shown as 0. |
[... 12 more lines not kept]
```

**Subagent calls Bash**

```bash
cd  f=attempts/ibl-2021-02.yaml; sed -n 195,225p $f; sed -n 296,325p $f; sed -n 700,720p $f; sed -n 765,830p $f; sed -n 1040,1100p $f; sed -n 1225,1270p $f
```

**Subagent calls Grep**

```json
{
 "pattern": "fig3s1bc-choice-consistency-full|fig5cf-glm-weights",
 "path": "attempts",
 "output_mode": "content",
 "glob": "ibl-2021-0*.yaml"
}
```

```
attempts/ibl-2021-02.yaml:395:- claim: fig3s1bc-choice-consistency-full
attempts/ibl-2021-02.yaml:398:  output: claim:fig3s1bc-choice-consistency-full
attempts/ibl-2021-02.yaml:534:- claim: fig5cf-glm-weights
attempts/ibl-2021-02.yaml:537:  output: claim:fig5cf-glm-weights
attempts/ibl-2021-02.yaml:860:  - claim: fig3s1bc-choice-consistency-full
attempts/ibl-2021-02.yaml:936:  - claim: fig5cf-glm-weights
attempts/ibl-2021-02.yaml:1124:  - claim: fig3s1bc-choice-consistency-full
attempts/ibl-2021-02.yaml:1186:  - claim: fig5cf-glm-weights
attempts/ibl-2021-01.yaml:311:- claim: fig3s1bc-choice-consistency-full
attempts/ibl-2021-01.yaml:314:  output: claim:fig3s1bc-choice-consistency-full
attempts/ibl-2021-01.yaml:415:- claim: fig5cf-glm-weights
attempts/ibl-2021-01.yaml:418:  output: claim:fig5cf-glm-weights
attempts/ibl-2021-01.yaml:441:    weights from fig5cf-glm-weights, whose sessions are the code's with (b) a reading of the
attempts/ibl-2021-01.yaml:454:    (outside). The criterion takes the fits of fig5cf-glm-weights and allows a match under one
attempts/ibl-2021-01.yaml:707:  - claim: fig3s1bc-choice-consistency-full
attempts/ibl-2021-01.yaml:776:  - claim: fig5cf-glm-weights
attempts/ibl-2021-01.yaml:794:      from fig5cf-glm-weights, whose sessions are the code's, with (b) a reading of the Methods, and which
attempts/ibl-2021-01.yaml:962:  - claim: fig3s1bc-choice-consistency-full
attempts/ibl-2021-01.yaml:1023:  - claim: fig5cf-glm-weights
attempts/ibl-2021-01.yaml:1052:      fig5cf-glm-weights and allows a match under one reading."
```

```
over the mouse''s days with more than 100 trials (both scripts, group[''training_day''] - group[''training_day''].min());
    days recounted over the kept days are shown as a variant.'
- claim: fig2s2-variability-decreases
  outcome: reproduced
  notebook: ibl_2021.ipynb
  output: claim:fig2s2-variability-decreases
  measured:
  - 80.83
  - 85.41
  - 17.3
  - 10.74
  notes: 'Reading 2 (50:50 days, code''s filter and day count) at days 14 and 39, which the criterion names if the text counts
    from 1, puts all four values within tolerance: mean 80.83% and 85.41%, s.d. 17.30% and 10.74% (expected 80.7 +- 8.07,
    91.1 +- 9.11, 19.1 +- 1.91, 10.1 +- 1.01); 65 mice at day 14, 12 at day 39. The day-14 s.d. clears its lower bound (17.19)
    by 0.11. The rolling-median variant of reading 2 also matches (81.03% and 86.55%, s.d. 17.41% and 9.86%). No other reading
    does: reading 2 at days 15 and 40 gives s.d. 15.45% and 8.40%; reading 1 at days 14 and 39 gives s.d. 17.08% and 8.37%,
    at days 15 and 40 14.91% and 6.71%; reading 3 (unfiltered, binned) 16.12% and 9.10%. Under every reading the mean rises
    and the s.d. falls. Measured values are those of reading 2 at days 14 and 39, the reading that matches. The round-1 revision
    changed the outcome from reproduced to partially reproduced, having missed the day 14 and 39 rows; round 2 verified partially
    reproduced and the verifier would give reproduced, so the change back to reproduced was proposed, and round 3 agreed. The
[... 215 more lines not kept]
```

**Subagent calls Bash**

```bash
cd  sed -n 505,545p docs/protocol.md; git log --oneline -- docs/protocol.md | head -20
```

```
Write `attempts/<paper>-<nn>.yaml`, numbered after the paper's earlier attempts.

- **`datasets`**: every dataset the attempt used, each with `archive`, `id`,
  the pinned `version`, its `doi` where the archive gives one, and
  `relation` as `papers/datasets/<paper>.yaml` gives it (`primary` or
  `reuses`). Use as many of the paper's datasets as can be loaded.
- **`missing_datasets`**: each dataset the paper's claims rest on that this
  attempt could not use, with `archive` and `id` where it has them, and
  `why` (not in any open archive, not yet converted, unreadable). A missing
  dataset does not stop the attempt: test what the others allow, and block
  each claim that needs a missing one with `dataset_missing`. The site flags
  the attempt, so that a later one can add the dataset.

- **One outcome per claim**, including blocked ones. The outcome describes the
  result, not the method:
  - `reproduced`: the result matches the claim.
  - `partially_reproduced`: the effect is present but weaker, or holds only in
    part.
  - `not_reproduced`: the analysis ran and the result differs.
  - `blocked`: the claim could not be tested; give `blocked_by` and say why.
[... 21 more lines not kept]
```

**Subagent calls Read**

```json
{
 "file_path": "attempts/ibl-2021-01.yaml",
 "offset": 300,
 "limit": 160
}
```

```
300	    in every lab, Lab 7 at 11.0 h). Not affected by the answers.
301	- claim: fig3s1a-choice-consistency-basic
302	  outcome: reproduced
303	  notebook: reproduce_ibl_2021.ipynb
304	  output: claim:fig3s1a-choice-consistency-basic
305	  notes: Within-lab consistency is not above the shuffles (main reading p = 0.458 on S1 and 0.535 on
306	    the code's sessions; variants 0.440 to 0.861). The answers changed P1; earlier outcome the same
307	    (reproduced).
308	  deviations:
309	  - The code's sessions (P1 day and two after) take the basic-task trials and the 50:50 trials of
310	    full-task sessions on those days.
311	- claim: fig3s1bc-choice-consistency-full
312	  outcome: not_reproduced
313	  notebook: reproduce_ibl_2021.ipynb
314	  output: claim:fig3s1bc-choice-consistency-full
315	  notes: Choices per contrast and block are more consistent within labs than in shuffles
316	    (consistency 98.2 against a null mean of 82.5, p = 0.017, 60 mice). The bias shift is not (p =
317	    0.154), as in the paper. Not affected by the answers (P2 is unchanged).
318	  deviations:
319	  - 60 mice, against 98; 5 to 21 per lab.
[... 140 more lines not kept]
```

**Subagent calls Read**

```json
{
 "file_path": "attempts/ibl-2021-02.yaml",
 "offset": 390,
 "limit": 20
}
```

```
390	  deviations:
391	  - The analysis uses the complete-history mice (assumption), since only for them is the session found the first to meet the
392	    criteria; the paper used every proficient mouse.
393	  - Variance across mice with ddof 1 (the code's pandas var) and p as the fraction of shuffles above the data (the code's
394	    np.mean(shuffled > data)).
395	- claim: fig3s1bc-choice-consistency-full
396	  outcome: partially_reproduced
397	  notebook: ibl_2021.ipynb
398	  output: claim:fig3s1bc-choice-consistency-full
399	  notes: 61 mice in S2. Bias shift consistency p = 0.1406 (0.1385 to 0.1427 over seeds), as the paper says. Choice consistency
400	    by contrast and block p = 0.0338 with all three blocks, as the code computes it (0.0335 to 0.0390 over seeds), and 0.0238
401	    with the 20:80 and 80:20 blocks only (variant); under both, choices are more consistent within labs than by chance, against
402	    the paper's p = 0.25. One of the two parts holds, so the outcome is partially reproduced; the round-2 verifier agrees.
403	  deviations:
404	  - The analysis uses the complete-history mice (assumption), since only for them is the session found the first to meet the
405	    criteria; the paper used every proficient mouse.
406	  - (b) includes the 50:50 block at the start of each biased session, as the code (suppfig_choicevariability_withinacrosslabs.py,
407	    choice_variability_full pivots on every probabilityLeft) and the legend ("each stimulus and prior block"); 20:80 and 80:20
408	    only is a variant.
409	  - Variance across mice with ddof 1 (the code's pandas var) and p as the fraction of shuffles above the data.
```

**Subagent calls Bash**

```bash
cd  python3 - <<'EOF'
import json
for p in ['earlier-entry/reproduce_ibl_2021.ipynb','entries/ibl-2021/ibl_2021.ipynb']:
    nb=json.load(open(p))
    print('=====',p,len(nb['cells']))
    for i,c in enumerate(nb['cells']):
        tags=c.get('metadata',{}).get('tags',[])
        src=''.join(c['source'])
        print(i,c['cell_type'],tags,src[:100].replace('\n',' | '))
EOF
```

```
<persisted-output>
Output too large (35.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/94008ba8-5e2b-4d95-ad89-b86ad9029d70/tool-results/b9eb4aigw.txt

Preview (first 2KB):
===== earlier-entry/reproduce_ibl_2021.ipynb 133
0 markdown [] # The International Brain Laboratory (2021) on DANDI:000045 |  | Paper: The International Brain Laborato
1 code [] import os | for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): |     os.environ.se
2 markdown [] ## Loading |  | Every file of the pinned version is streamed; only the trials table, the session metadat
3 code [] #LOAD | meta = ib.version_metadata() | assets = ib.list_assets() | other = ib.list_assets("0.211209.1412")
4 markdown [] ## Data check |  | What was loaded, and each check of the description against the data.
5 code ['sanity'] import hashlib | print("sessions", len(S), "| with trials", (S.n_trials > 0).sum(), "| trials", len(T)
6 code ['sanity'] # Trial variables: values, ranges and units, against the column descriptions | print("contrastLeft/Rig
7 code ['sanity'] # Session-end status in the rig settings: SUBJECT_DISENGAGED_TRIGGERED and _TRIALNUM | print("end stat
8 markdown [] ### Selection and proficiency |  | The paper's mice are those of project `ibl_neuropixel_brainwide_01` (
9 code ['sanity'] S = S[~S.session_id.isin(dup_ids) & (S.n_trials > 0)].copy() | T = T[T.session_id.isin(S.session_id)].
10 code ['sanity'] # P1 readings (claims file header, answers of 2026-10-22). Main: a mouse is proficient at the first | 
11 markdown [] ## cohort-counts |  | > Of 206 mice that started training, 140 reached proficiency in the basic task and
12 code ['claim:cohort-counts'] print("project mice in the dataset:", len(mice), "| with their whole training in the dataset:", len(
13 markdown [] **Result: not reproduced.** The dataset holds 177 mice of the paper's project, and 136 of them | have 
14 markdown [] ## fig2g-days-to-proficiency |  | 
[... 3 more lines not kept]
```

**Subagent calls Bash**

```bash
cd  git log --oneline | head; git log --format='%h %ad %s' -- claims/ibl-2021.yaml attempts/ibl-2021-01.yaml | head; ls earlier-entry entries/ibl-2021; python3 - <<'E'
import json
for p in ['earlier-entry/reproduce_ibl_2021.ipynb','entries/ibl-2021/ibl_2021.ipynb']:
    nb=json.load(open(p))
    for i,c in enumerate(nb['cells']):
        t=c.get('metadata',{}).get('tags',[])
        if any('fig2s2' in x or 'fig3s2a' in x for x in t) : print(p,i,t)
E
```

**Subagent calls Read**

```json
{
 "file_path": "attempts/ibl-2021-02.yaml",
 "offset": 530,
 "limit": 30
}
```

```
530	    chance under all five seeds.'
531	  deviations:
532	  - The analysis uses the complete-history mice (assumption), since only for them is the session found the first to meet the
533	    criteria; the paper used every proficient mouse.
534	- claim: fig5cf-glm-weights
535	  outcome: reproduced
536	  notebook: ibl_2021.ipynb
537	  output: claim:fig5cf-glm-weights
538	  measured:
539	  - 0.203
540	  - 0.432
541	  - 0.304
542	  - 0.446
543	  notes: 'Code sessions, 50% reading a: rewarded 0.203 (basic) and 0.432 (full), unrewarded 0.304 and 0.446, all within tolerance;
544	    reading b differs in the third decimal. 100% weight 3.616 and 3.649; visual weights rise with contrast in every fit set.
545	    Methods sessions (b): rewarded 0.204 and 0.402, unrewarded 0.360 and 0.394 (the last outside tolerance). 71 mice, 69 with
546	    basic sessions in the code window.'
547	  deviations:
548	  - The analysis uses the complete-history mice (assumption), since only for them is the session found the first to meet the
549	    criteria; the paper used every proficient mouse.
[... 10 more lines not kept]
```

```
debc3c7 Agent run on ibl-2021: author-revise-3 (success)
debc3c7 Sat Dec 12 11:56:42 2026 +0000 Agent run on ibl-2021: author-revise-3 (success)
earlier-entry:
README.md
entry.yaml
ibl_behavior.py
reproduce_ibl_2021.ipynb
requirements.in
requirements.lock.txt

entries/ibl-2021:
README.md
__pycache__
earlier_findings.ipynb
entry.yaml
ibl_2021.ipynb
ibl_behavior.py
requirements.in
requirements.lock.txt
earlier-entry/reproduce_ibl_2021.ipynb 33 ['claim:fig2s2-variability-decreases']
[... 3 more lines not kept]
```

**Subagent**

Now verifications in both records.

**Subagent calls Read**

```json
{
 "file_path": "attempts/ibl-2021-01.yaml",
 "offset": 700,
 "limit": 110
}
```

```
700	      are not UTC (Berkeley''s median of 11.0 would be 04:00 local); they look like local times.'
701	    response: No change of outcome.
702	  - claim: fig3s1a-choice-consistency-basic
703	    agrees: true
704	    outcome: reproduced
705	    reason: 'Cell 45: p=0.458 on S1, and >= 0.44 under all variants.'
706	    response: No change of outcome.
707	  - claim: fig3s1bc-choice-consistency-full
708	    agrees: true
709	    outcome: not_reproduced
710	    reason: 'Cell 49: choice consistency by block gives p=0.0168 (<0.05). The bias-shift test gives p=0.154.'
711	    response: No change of outcome.
712	  - claim: fig3s4-looser-criterion
713	    agrees: false
714	    outcome: partially_reproduced
715	    reason: 'Cell 51: 91 mice vs 150+-15. Trials per session differs (FDR p=0.002) as claimed, but trials
716	      per minute also differs (FDR p=0.002). Cell 73: the classifier is not above chance.'
717	    response: 'Outcome changed from not_reproduced to partially_reproduced: trials per session differs,
718	      four of the other five variables do not, and the classifier is at chance; trials per minute and
719	      the count do not match.'
[... 90 more lines not kept]
```

**Subagent calls Bash**

```bash
cd  f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/94008ba8-5e2b-4d95-ad89-b86ad9029d70/tool-results/b9eb4aigw.txt; sed -n 1,40p $f; grep -n "=====" $f; awk '/ibl_2021.ipynb/{p=1} p' $f | head -50
```

```
===== earlier-entry/reproduce_ibl_2021.ipynb 133
0 markdown [] # The International Brain Laboratory (2021) on DANDI:000045 |  | Paper: The International Brain Laborato
1 code [] import os | for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): |     os.environ.se
2 markdown [] ## Loading |  | Every file of the pinned version is streamed; only the trials table, the session metadat
3 code [] #LOAD | meta = ib.version_metadata() | assets = ib.list_assets() | other = ib.list_assets("0.211209.1412")
4 markdown [] ## Data check |  | What was loaded, and each check of the description against the data.
5 code ['sanity'] import hashlib | print("sessions", len(S), "| with trials", (S.n_trials > 0).sum(), "| trials", len(T)
6 code ['sanity'] # Trial variables: values, ranges and units, against the column descriptions | print("contrastLeft/Rig
7 code ['sanity'] # Session-end status in the rig settings: SUBJECT_DISENGAGED_TRIGGERED and _TRIALNUM | print("end stat
8 markdown [] ### Selection and proficiency |  | The paper's mice are those of project `ibl_neuropixel_brainwide_01` (
9 code ['sanity'] S = S[~S.session_id.isin(dup_ids) & (S.n_trials > 0)].copy() | T = T[T.session_id.isin(S.session_id)].
10 code ['sanity'] # P1 readings (claims file header, answers of 2026-10-22). Main: a mouse is proficient at the first | 
11 markdown [] ## cohort-counts |  | > Of 206 mice that started training, 140 reached proficiency in the basic task and
12 code ['claim:cohort-counts'] print("project mice in the dataset:", len(mice), "| with their whole training in the dataset:", len(
13 markdown [] **Result: not reproduced.** The dataset holds 177 mice of the paper's project, and 136 of them | have 
14 markdown [] ## fig2g-days-to-proficiency |  | > Basic task training took 18.4 +- 13.0 days (s.d., n = 140 mice), fro
15 code ['claim:fig2g-days-to-proficiency'] def check(vals, exp): |     return all(abs(v - e) <= tol for v, (e, tol) in zip(vals, exp)) |  | EXP_DAYS 
16 markdown 
[... 74 more lines not kept]
```

**Subagent calls Bash**

```bash
cd  python3 - <<'E'
import json
p='earlier-entry/reproduce_ibl_2021.ipynb'
nb=json.load(open(p))
for i in list(range(28,35))+list(range(50,54)):
    c=nb['cells'][i]
    print('#####',i,c['cell_type'],c.get('metadata',{}).get('tags'))
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: print('OUT:',''.join(o['text'])[:5000])
        elif 'data' in o and 'text/plain' in o['data']: print('OUT:',''.join(o['data']['text/plain'])[:5000])
E
```

```
##### 28 markdown None
**Result: partially reproduced.** Under every reading the threshold interquartile range after day
10 is narrower than in the first 10 days (main, filtered, days 10 to 39: 11.5-23.7% against
11.1-24.3%). No reading puts all eight bounds within tolerance; the main reading puts at most four
(filtered, days 10 on: threshold 11.1-24.3% then 11.5-23.0%, bias -8.4 to 6.1% then -8.6 to 7.1%).
The early threshold range is narrower than the paper's 12-29%. The early bias range is shifted to
the left of the paper's -5.2 to 7.1%; the later bias range is wider than the paper's -5.6 to 6.5%,
with its upper bound above the paper's.
##### 29 markdown None
## fig2-abs-bias-threshold-during-training

> During training mice were not systematically biased to one side; absolute bias averaged
> 9.8 +- 12.1 (s.d.), and contrast threshold, which stabilized after about 10 sessions, averaged
> 17.8 +- 11.7%.
##### 30 code ['claim:fig2-abs-bias-threshold-during-training']
EXP_AB = [(9.8, 0.98), (12.1, 1.21), (17.8, 1.78), (11.7, 1.17)]
rows = []
for r in READINGS:
    f = day_fits[day_fits.subject_id.isin(P1[r].index)].copy()
    f["lab"] = lab[f.subject_id].to_numpy()
[... 110 more lines not kept]
```

**Subagent calls Read**

```json
{
 "file_path": "attempts/ibl-2021-01.yaml",
 "offset": 955,
 "limit": 100
}
```

```
955	    reason: "Agrees; the outcome matches round 1 and the re-executed outputs support it."
956	    response: "No change of outcome."
957	  - claim: fig3s1a-choice-consistency-basic
958	    agrees: true
959	    outcome: reproduced
960	    reason: "Agrees; the outcome matches round 1 and the re-executed outputs support it."
961	    response: "No change of outcome."
962	  - claim: fig3s1bc-choice-consistency-full
963	    agrees: true
964	    outcome: not_reproduced
965	    reason: "Agrees; the outcome matches round 1 and the re-executed outputs support it."
966	    response: "No change of outcome."
967	  - claim: fig3s4-looser-criterion
968	    agrees: true
969	    outcome: partially_reproduced
970	    reason: "Agrees. Cell 69, 91 mice; trials per minute has corrected p = 0.0022. Cell 99, the classifier
971	      is not above chance."
972	    response: "No change of outcome."
973	  - claim: fig3s5-first-full-sessions
974	    agrees: true
[... 80 more lines not kept]
```

**Subagent calls Bash**

```bash
cd  f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/94008ba8-5e2b-4d95-ad89-b86ad9029d70/tool-results/b9eb4aigw.txt; sed -n 135,180p $f
```

```
===== entries/ibl-2021/ibl_2021.ipynb 154
0 markdown [] # Reproducing The International Brain Laboratory (2021) from DANDI:000045 |  | Tests the findings of The
1 code [] import zlib | import time | import datetime as dt | import warnings | import numpy as np | import pandas as pd
2 markdown [] ## Loading |  | Every asset is streamed from the archive at the pinned version; only the session metadat
3 code [] T_LOAD = time.time() | assets = ib.list_assets() | ses_raw, tr = ib.load_sessions(assets) | print(len(asse
4 code ['sanity'] print("subjects:", ses.subject_id.nunique(), " sessions:", len(ses), " trials:", len(t)) | print("date
5 markdown [] ### Clock checks |  | The trial times of each session are in seconds from its start. A shared clock betw
6 code ['sanity'] d = t[t.abs_contrast >= 50] | print("easy trials: rightward choice after right stimulus %.3f, after le
7 markdown [] ### Problems in the data |  | Each problem has a cell of its own.
8 code ['finding-duplicate-session'] key = ["choice", "contrastLeft", "contrastRight", "feedbackType", "response_times"] | h = tr.groupby("
9 code ['finding-history-truncated'] first = summ.sort_values("startdt").groupby("subject_id").first() | complete = ib.complete_history(sum
10 code ['finding-stop-time-outliers'] last_stop = tr.groupby("session_id").stop_time.max() | print("sessions whose last trial stop_time exce
11 code ['finding-no-training-status'] print("trials table columns:", list(tr.columns.drop("session_id"))) | print("session fields kept from 
12 code ['finding-start-time-local'] print("session_start_time strings:", ses.start.head(3).tolist()) | print("median start hour (as stored
13 code ['finding-probabilityleft-training'] x = tr.merge(ses[["session_id", "task"]]) | x = x[x.task == "training"] | print("probabilityLeft in basi
14 code [] summ = summ[~summ.session_id.isin(DUPLICATES)].copy() | t = t[~t.session_id.isin(DUPLICATES)].copy() | s
15 markdown [] ## Training status |  | The files carry no training stat
[... 29 more lines not kept]
```

**Subagent calls Read**

```json
{
 "file_path": "attempts/ibl-2021-02.yaml",
 "offset": 855,
 "limit": 12
}
```

```
855	    agrees: true
856	    outcome: reproduced
857	    reason: 'Cell 64: p=0.45 (0.45–0.46 over seeds). The code variant gives p=0.39.'
858	    response: Outcome unchanged (p 0.4415). The variance now uses ddof 1 and p counts the shuffles strictly above the data,
859	      as the code does.
860	  - claim: fig3s1bc-choice-consistency-full
861	    agrees: false
862	    outcome: not_reproduced
863	    reason: 'Cell 66: (b) p=0.024 fails; (c) p=0.14 passes. (Point 3) The 50:50 block is dropped (S2b keeps prob_left 0.2
864	      and 0.8 only) without saying so. The legend says "each stimulus and prior block", which allows including it, and p=0.024
865	      is close enough to 0.05 that this choice could flip the outcome.'
866	    response: (b) now includes the 50:50 block, as the code's choice_variability_full does (it pivots on every probabilityLeft)
```

**Subagent**

Now read the earlier notebook cells 8-19, 26-28 with outputs.

**Subagent calls Read**

```json
{
 "file_path": "attempts/ibl-2021-02.yaml",
 "offset": 930,
 "limit": 12
}
```

```
930	    response: Outcome unchanged.
931	  - claim: fig4j-classifier-chance-full
932	    agrees: true
933	    outcome: reproduced
934	    reason: 'Cell 91: 2.5th percentile 0.086, null mean 0.103.'
935	    response: Outcome unchanged.
936	  - claim: fig5cf-glm-weights
937	    agrees: true
938	    outcome: reproduced
939	    reason: 'Cell 95, code sessions: rewarded 0.203/0.430 and unrewarded 0.299/0.441 are all in tolerance (0.299 barely).
940	      The 100% weight is >3 and the weights rise with contrast. Under sessions (b), full-task unrewarded (0.390) is out.'
941	    response: Outcome unchanged (0.203, 0.432, 0.304, 0.446).
```

**Subagent calls Read**

```json
{
 "file_path": "attempts/ibl-2021-02.yaml",
 "offset": 1118,
 "limit": 80
}
```

```
1118	    response: Outcome unchanged.
1119	  - claim: fig3s1a-choice-consistency-basic
1120	    agrees: true
1121	    outcome: reproduced
1122	    reason: Agrees (37 of 39 outcomes).
1123	    response: Outcome unchanged.
1124	  - claim: fig3s1bc-choice-consistency-full
1125	    agrees: true
1126	    outcome: partially_reproduced
1127	    reason: In round 1 it said not reproduced and now accepts partially reproduced. The claim has two separate tests; (c) holds
1128	      with p = 0.1406 and (b) fails with p = 0.0338 (cell 88), the same kind of rating it agreed to for fig3s4 and fig3s2b.
1129	      The record's line "the verifier would give not reproduced" should be dropped or updated.
1130	    response: Outcome unchanged; the notes now say that the round-2 verifier agrees.
1131	  - claim: fig3s4-looser-criterion
1132	    agrees: true
1133	    outcome: partially_reproduced
1134	    reason: Agrees (37 of 39 outcomes).
1135	    response: Outcome unchanged.
1136	  - claim: fig3s5-first-full-sessions
1137	    agrees: true
[... 60 more lines not kept]
```

**Subagent calls Bash**

```bash
cd  python3 - <<'EOF'
import json
nb=json.load(open('earlier-entry/reproduce_ibl_2021.ipynb'))
for i in [8,9,10,12,15,17,18,19]:
    c=nb['cells'][i]
    print(f'######## cell {i}', c['cell_type'])
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: print('--OUT--\n'+''.join(o['text']))
        elif 'data' in o and 'text/plain' in o['data']: print('--OUT--\n'+''.join(o['data']['text/plain']))
EOF
```

```
######## cell 8 markdown
### Selection and proficiency

The paper's mice are those of project `ibl_neuropixel_brainwide_01` (claims file header). The
dataset begins on 2019-06-11, while the paper's mice began training in January 2019 (Methods), so
only mice whose first session in the dataset is a first-stage session (50% and 100% contrasts
only) have their whole training in the dataset; the training-time claims need that. The files
carry no training status, so basic (P1) and full (P2) task proficiency are recomputed from the
trials with the criteria of Appendix 1, table 1d, as the claims file header gives them (answers
of 2026-10-22). P1 follows the pipeline's SessionTrainingStatus: at each session, that session and
the two before it (any protocol); trials completed are all trials, no-response trials included;
percent correct is over contrasts of 50% or more; the 1b criteria are tested and then the 1a
criteria, at any date. The main reading requires "all contrasts introduced" (100, 25, 12.5, 6.25
and 0%) in each of the three sessions. Variants: the pipeline's check of the current session only
(0% and a contrast between 0.1 and 6.5%), and 1b replacing 1a from 2019-09-12. P2 is computed as
before, over three consecutive full-task training days.
######## cell 9 code
S = S[~S.session_id.isin(dup_ids) & (S.n_trials > 0)].copy()
T = T[T.session_id.isin(S.session_id)].copy()
mice = ib.project_mice(S)
[... 161 more lines not kept]
```

**Subagent calls Bash**

```bash
cd  python3 - <<'E'
import json
p='earlier-entry/reproduce_ibl_2021.ipynb'
nb=json.load(open(p))
n=sum(1 for c in nb['cells'] if c.get('outputs'))
print('cells with outputs',n, len(nb['cells']))
for i in (33,52):
    print(nb['cells'][i].get('outputs'))
E
grep -rn "14,39\|14, 39\|days 14\|day 14" attempts/ibl-2021-01.yaml earlier-entry/README.md | head
```

**Subagent calls Read**

```json
{
 "file_path": "attempts/ibl-2021-02.yaml",
 "offset": 866,
 "limit": 6
}
```

```
866	    response: (b) now includes the 50:50 block, as the code's choice_variability_full does (it pivots on every probabilityLeft)
867	      and the legend allows; p is 0.0338, and 0.0238 without it, so the choice does not flip the outcome. The outcome is kept
868	      as partially reproduced, since the bias-shift half holds (p 0.1406) and the claim's two parts are separate statements;
869	      the verifier would give not reproduced, and the disagreement is recorded here.
870	  - claim: fig3s4-looser-criterion
871	    agrees: true
```

```
cells with outputs 0 133
[]
[]
```

**Subagent calls Bash**

```bash
cd  python3 -c "
import json
nb=json.load(open('earlier-entry/reproduce_ibl_2021.ipynb'))
print(sum(len(c.get('outputs',[])) for c in nb['cells']))
"; grep -n "def project_mice" -A15 earlier-entry/ibl_behavior.py; grep -n "PROJECT\|SWC_029\|SWC_030" earlier-entry/ibl_behavior.py entries/ibl-2021/ibl_behavior.py | head -20
```

```
0
221:def project_mice(S: pd.DataFrame) -> pd.Index:
222-    """Mice of the paper's project (claims file header): the subject's projects
223-    include it; for a subject with no projects field, its sessions' project."""
224-    def has(l):
225-        return isinstance(l, list) and PROJECT in l
226-    by_sub = S.groupby("subject_id").subject_projects.agg(lambda x: any(has(l) for l in x))
227-    no_field = S.groupby("subject_id").subject_projects.agg(lambda x: all(not isinstance(l, list) for l in x))
228-    by_ses = S.groupby("subject_id").project.agg(lambda x: (x == PROJECT).any())
229-    keep = by_sub | (no_field & by_ses)
230-    return keep[keep].index
231-
232-
233-def daily(T: pd.DataFrame, S: pd.DataFrame, tasks=None) -> pd.DataFrame:
234-    """One row per mouse and training day (date), from the trials of sessions
235-    of the given tasks (all sessions with trials when None).
236-
earlier-entry/ibl_behavior.py:41:PROJECT = "ibl_neuropixel_brainwide_01"
earlier-entry/ibl_behavior.py:225:        return isinstance(l, list) and PROJECT in l
earlier-entry/ibl_behavior.py:228:    by_ses = S.groupby("subject_id").project.agg(lambda x: (x == PROJECT).any())
[... 1 more lines not kept]
```

**Subagent calls Bash**

```bash
git log --format='%h %ad %s' --date=short -S'Version: `pilot-10`' -- docs/protocol.md | cat
```

```
(Bash completed with no output)
```

**Subagent calls Bash**

```bash
cd  python3 - <<'EOF'
import json
nb=json.load(open('entries/ibl-2021/ibl_2021.ipynb'))
for i in [14,16,22,24,25,26,27,28]:
    c=nb['cells'][i]
    print(f'######## cell {i}', c['cell_type'])
    print(''.join(c['source']))
EOF
grep -n "project" entries/ibl-2021/ibl_behavior.py | head -20
```

**Subagent calls Bash**

```bash
git log --format='%h %ad %s' --date=short -- docs/protocol.md | head -30; git log --all --oneline | wc -l
```

```
######## cell 14 code
summ = summ[~summ.session_id.isin(DUPLICATES)].copy()
t = t[~t.session_id.isin(DUPLICATES)].copy()
summ["duration_min"] = (pd.to_datetime(summ.end.str[:19], errors="coerce") - summ.startdt).dt.total_seconds() / 60
print("sessions after leaving out the misfiled copy:", len(summ))
# the paper's selection (claims header): mice of project ibl_neuropixel_brainwide_01, sessions up to
# the code's CUTOFF_DATE, and the session the code excludes
in_project = summ.subject_projects.str.split(";").apply(lambda v: ib.PROJECT in v)
print("mice outside project", ib.PROJECT, "(left out):", summ[~in_project].groupby("subject_id").nickname.first().tolist(),
      "with", int((~in_project).sum()), "sessions")
summ = summ[in_project].copy()
t = t[t.session_id.isin(summ.session_id)].copy()
print("sessions after", ib.CUTOFF_DATE, ":", int((summ.date > ib.CUTOFF_DATE).sum()), "; the excluded session", ib.EXCLUDED_SESSION, "present:", bool((summ.session_id == ib.EXCLUDED_SESSION).any()))
summ = summ[(summ.date <= ib.CUTOFF_DATE) & (summ.session_id != ib.EXCLUDED_SESSION)]
t = t[t.session_id.isin(summ.session_id)].copy()
complete = complete & set(summ.subject_id)
print("mice:", summ.subject_id.nunique(), "; sessions:", len(summ), "; complete-history mice:", len(complete))

######## cell 16 code
status = {
[... 76 more lines not kept]
```

```
Exit code 1
bwrap: Can't find source path .git/config.worktree.lock: No such file or directory
```

**Subagent calls Bash**

```bash
git log --format='%h %ad %s' --date=short -- docs/protocol.md | head -30; git rev-list --count HEAD
```

```
1
```

**Subagent calls Bash**

```bash
cd  ls transcripts/ibl-2021/attempt-01; grep -rn "not in the project\|SWC_030\|SWC_029" transcripts/ibl-2021/ earlier-entry attempts/ibl-2021-01.yaml | cut -c1-400 | head -30
```

```
answer-report.md
answer.md
author-answers-report.md
author-answers.md
author-report.md
author-revise-1-report.md
author-revise-1.md
author-revise-2-report.md
author-revise-2.md
author.md
claims-check-report.md
claims-check.md
claims-report.md
claims.md
recorder-report.md
recorder.md
verifier-1-report.md
verifier-1.md
verifier-2-report.md
verifier-2.md
[... 29 more lines not kept]
```

**Subagent calls Grep**

```json
{
 "pattern": "partial",
 "path": "docs",
 "output_mode": "content",
 "-i": true
}
```

```
<persisted-output>
Output too large (27.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/94008ba8-5e2b-4d95-ad89-b86ad9029d70/tool-results/toolu_01UHVVntF1BDZ6kSchiz5K2u.txt

Preview (first 2KB):
docs/pilot-notes.md:37:  into a partial one.
docs/pilot-notes.md:126:  seven reproduced, one partially, two not reproduced and ten blocked.
docs/pilot-notes.md:130:  published summary values where there is no identifier; a partial link
docs/badges.md:16:| All outcomes | One line with four counts: reproduced, partially reproduced, not reproduced and blocked. |
docs/badges.md:32:- Its outcome is "reproduced". Partial reproductions do not count.
docs/badges.md:74:| All outcomes | `badge/<archive>/<id>-outcomes.svg` | One line with four counts: reproduced, partially reproduced, not reproduced and blocked. An outcome with no claim is shown as 0. |
docs/badges.md:149:- Outcome "reproduced". Partial reproductions do not count.
docs/badges.md:160:| All outcomes | `badge/papers/<key>-outcomes.svg` | One line with four counts: reproduced, partially reproduced, not reproduced and blocked. An outcome with no claim is shown as 0. |
docs/badges.md:217:- Outcome "reproduced". Partial reproductions do not count.
docs/badges.md:247:| All outcomes | `badge/authors/<ORCID iD>-outcomes.svg` | One line with four counts: reproduced, partially reproduced, not reproduced and blocked. An outcome with no claim is shown as 0. |
docs/pilot-notes/pagan-2025-01.md:3:Eleven claims reproduced and two partially on the dandiset, none not
docs/pilot-notes/pagan-2025-01.md:91:minutes and was replaced by one paginated listing (4 s), partial remote reads
docs/pilot-notes/chandravadia-2020-01.md:3:Ten claims reproduced, eight partially, four not reproduced and one blocked
docs/pilot-notes/chandravadia-2020-01.md:5:2018), both partially reproduced; both rounds agreed with every outcome.
docs/pilot-notes/chandravadia-2020-01.md:35:test; no default threshol
[... 3 more lines not kept]
```

**Subagent calls Bash**

```bash
cd  sed -n 1150,1165p transcripts/ibl-2021/attempt-01/author.md | cut -c1-300; sed -n 1855,1865p transcripts/ibl-2021/attempt-01/author.md | cut -c1-300; sed -n 550,558p attempts/ibl-2021-01.yaml; grep -n "SWC_030" transcripts/ibl-2021/verifier-1*.md transcripts/ibl-2021/author.md | cut -c1-400 | head
```

````
complete             False  True 
in_sp no_sp in_proj              
False False True         0      1
      True  True         0      1
True  False False        0      1
            True        41    134
                                      in_sp  no_sp  ...     nick complete
subject_id                                          ...                  
0bde9528-5bed-4ba5-a95a-a250cd769bbe  False  False  ...  SWC_029     True
aca644d4-e7a0-4e67-95e1-342c2db95bc8  False   True  ...  SWC_030     True

[2 rows x 8 columns]
1
Shell cwd was reset to
```

1a1b_pooled 58 {'Lab 1': 9, 'Lab 2': 9, 'Lab 3': 20, 'Lab 4': 4, 'Lab 5': 7, 'Lab 6': 4, 'Lab 7': 5}
P2 60 {'Lab 1': 9, 'Lab 2': 7, 'Lab 3': 21, 'Lab 4': 5, 'Lab 5': 7, 'Lab 6': 6, 'Lab 7': 5}
all P2 78
[] 177
[... 16 more lines not kept]
````

**Subagent calls Bash**

```bash
sed -n 25,45p docs/pilot-notes.md; grep -n "pilot-1[0-9]\|pilot-20" docs/pilot-notes.md | head -30
```

```
as a variant when they disagree (000207 notes; 000147 point 12).
- **Outside inputs** are allowed only when the paper itself compares with
  them, they are public and pinned, and they are listed under a new `inputs`
  field (000147 points 1 and 2).
- **Tolerances** default to the paper's own uncertainty, else 10% of the
  value, and `expected` may hold several numbers (000207 notes).
- **Criteria** are written before each claim's analysis, after the data check
  if need be, with what had been seen stated (000207 notes).
- **Several readings** of a number: the criterion lists the plausible readings
  beforehand, a match under any of them counts as reproduced, and the
  notebook shows all of them (000147 point 3). Decided after review: being
  generous here is preferred to letting the paper's wording turn a result
  into a partial one.
- **Claims of absence** are judged by the paper's own test (000147 point 5).
- **Criterion against statement**: the criterion decides; the notes say
  whether the rest of the statement holds (000147 point 4).
- **Dependent claims** are declared with `depends_on` and inherit a blocking
  reason (000207 notes).
- **Blocking categories** are defined, with one main reason and others in
  the notes (000207 verification; 000147 point 2).
[... 5 more lines not kept]
```

**Subagent calls Bash**

```bash
cd  python3 - <<'E'
import json
p='entries/ibl-2021/ibl_2021.ipynb'
nb=json.load(open(p))
for i in list(range(28,32))+list(range(41,45))+list(range(62,66)):
    c=nb['cells'][i]
    print('#####',i,c['cell_type'],c.get('metadata',{}).get('tags'))
    print(''.join(c['source']))
E
```

```
##### 28 markdown None
**Result: not reproduced.** Days to proficiency do not differ across the seven labs at the paper's level: Kruskal-Wallis p = 0.05013 under both readings (0.04123 and 0.08775 under the two P1 variants; one-way ANOVA p = 0.1512), against p < 0.001. The Lab 2 interquartile range is 7.75 days, within 8 +- 0.8; Lab 6's is 5.0 days against 22. The lab groups hold 6 to 26 mice. With the five mice whose recomputed P1 falls after their first full-task session left out (variant) p = 0.08765, and with the mice starting on the dataset's first date also left out p = 0.118; Lab 6's interquartile range stays 5.00 days.
##### 29 markdown None
### fig2s1-trials-to-proficiency

> Measured in trials, basic task training took 10.8 +- 8.6 thousand trials (s.d., n = 140), from one thousand for the fastest mouse to 43 thousand for the slowest; reaching 80% correct on easy trials took on average about 7.4 thousand trials.
##### 30 code ['claim:fig2s1-trials-to-proficiency']
rows = []
for k, x in TT.items():
    for r in "AB":
        v = x[f"trials_{r}"]
        rows.append(dict(P1=k, reading=r, n=len(v), mean=v.mean(), sd=v.std(), min=v.min(), max=v.max()))
print(pd.DataFrame(rows).round(0).to_string(index=False))
for name, drop in [("late P1 left out", LATE_P1), ("late P1 and first-date mice left out", LATE_P1 | FIRST_DATE)]:
    v = TT["main"][~TT["main"].subject_id.isin(drop)].trials_B
    print(f"variant, main, reading B, {name}: n = {len(v)}, mean {v.mean():.0f}, s.d. {v.std():.0f}, min {v.min()}, max {v.max()}")
print("expected mean 10800 +- 1080, s.d. 8600 +- 860, min 1000 +- 100, max 43000 +- 4300")


def medfilt3(v, how):
[... 90 more lines not kept]
```

**Subagent calls Bash**

```bash
sed -n 320,600p docs/pilot-notes.md | grep -n -i -B2 -A4 "partial\|outcome" | head -120
```

```
64-A repeat attempt used to start from the attempt before it: its author read the
65-earlier record, edited the earlier entry in place, and said for each earlier
66:finding whether it was fixed, with the earlier outcome next to each new one.
67-That anchored it. An error in the earlier attempt was re-checked, not
68-questioned; a problem the earlier attempt missed was less likely to be looked
69-for; and two attempts on the same version could not be counted as two
70-readings, which the registry's paper needs to measure how far results repeat
--
77-`reconciliation` block: each earlier finding fixed, partly fixed, still present
78-or not checked, with a pointer to the new finding; findings the blind attempt
79:missed but the comparison found are marked `found: on_prompt`; outcomes that
80-differ get a reason. Finding statements no longer carry the comparison in
81-their opening words.
82-
83-
```

**Subagent calls Bash**

```bash
cd  ls docs; grep -rn "partially_reproduced\|partially reproduced" docs/*.md | head -30; grep -n "^version\|pilot-" docs/protocol.md | head
```

```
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
docs/badges.md:16:| All outcomes | One line with four counts: reproduced, partially reproduced, not reproduced and blocked. |
docs/badges.md:74:| All outcomes | `badge/<archive>/<id>-outcomes.svg` | One line with four counts: reproduced, partially reproduced, not reproduced and blocked. An outcome with no claim is shown as 0. |
docs/badges.md:160:| All outcomes | `badge/papers/<key>-outcomes.svg` | One line with four counts: reproduced, partially reproduced, not reproduced and blocked. An outcome with no claim is shown as 0. |
[... 12 more lines not kept]
```

**Subagent calls Bash**

```bash
cd  sed -n 500,545p docs/protocol.md; grep -n "toleran" docs/protocol.md | head -20; grep -n "pilot-1[0-9]\|pilot-20" docs/pilot-notes.md | head -40
```

```
was kept, so a session that changes nothing in the entry need not run it
again. Any edit to the entry makes the next `run` a real one.

### 5. Record the attempt

Write `attempts/<paper>-<nn>.yaml`, numbered after the paper's earlier attempts.

- **`datasets`**: every dataset the attempt used, each with `archive`, `id`,
  the pinned `version`, its `doi` where the archive gives one, and
  `relation` as `papers/datasets/<paper>.yaml` gives it (`primary` or
  `reuses`). Use as many of the paper's datasets as can be loaded.
- **`missing_datasets`**: each dataset the paper's claims rest on that this
  attempt could not use, with `archive` and `id` where it has them, and
  `why` (not in any open archive, not yet converted, unreadable). A missing
  dataset does not stop the attempt: test what the others allow, and block
  each claim that needs a missing one with `dataset_missing`. The site flags
  the attempt, so that a later one can add the dataset.

- **One outcome per claim**, including blocked ones. The outcome describes the
  result, not the method:
[... 33 more lines not kept]
```

**Subagent calls Bash**

```bash
cd  python3 - <<'EOF'
import json
for path in ['earlier-entry/reproduce_ibl_2021.ipynb','entries/ibl-2021/ibl_2021.ipynb']:
    nb=json.load(open(path))
    print('=====',path,len(nb['cells']))
    for i,c in enumerate(nb['cells']):
        tags=c.get('metadata',{}).get('tags',[])
        if any('fig3s1bc' in t or 'fig5cf' in t for t in tags):
            print('cell',i,tags,c['cell_type'])
EOF
```

```
===== earlier-entry/reproduce_ibl_2021.ipynb 133
cell 66 ['claim:fig3s1bc-choice-consistency-full'] code
cell 112 ['claim:fig5cf-glm-weights'] code
===== entries/ibl-2021/ibl_2021.ipynb 154
cell 89 ['claim:fig3s1bc-choice-consistency-full'] code
cell 130 ['claim:fig5cf-glm-weights'] code
```

**Subagent calls Bash**

```bash
cd  python3 - <<'EOF'
import json
def show(path, idxs):
    nb=json.load(open(path))
    for i in idxs:
        c=nb['cells'][i]
        print(f'----- {path} cell {i} [{c["cell_type"]}]')
        print(''.join(c['source']))
        for o in c.get('outputs',[]):
            if 'text' in o: print('>>OUT:',''.join(o['text'])[:4000])
            elif 'data' in o and 'text/plain' in o['data']: print('>>OUT:',''.join(o['data']['text/plain'])[:3000])
show('earlier-entry/reproduce_ibl_2021.ipynb',[64,65,66,67])
EOF
```

```
----- earlier-entry/reproduce_ibl_2021.ipynb cell 64 [code]
S2t = ib.window(Tm, P2.p2_tday0, -2, 0, ["biased"])
print("P2 mice", len(P2), "| sessions per mouse", S2t.groupby("subject_id").session_id.nunique().value_counts().to_dict(),
      "| trials", len(S2t), "| block values", S2t.probabilityLeft.round(2).value_counts().to_dict())
blk = {"2080": 0.2, "8020": 0.8}
S2fits = ib.mouse_fits(S2t.assign(block=np.select([np.isclose(S2t.probabilityLeft, 0.2),
                                                    np.isclose(S2t.probabilityLeft, 0.8)],
                                                   ["2080", "8020"], "5050")),
                       by=("subject_id", "block")).unstack("block")
print("fits without a value:", int(S2fits.isna().any(axis=1).sum()))
----- earlier-entry/reproduce_ibl_2021.ipynb cell 65 [markdown]
## fig3s1bc-choice-consistency-full

> In the full task, neither choice fractions nor the bias shift between blocks were more
> consistent within laboratories than expected by chance.
----- earlier-entry/reproduce_ibl_2021.ipynb cell 66 [code]
Mb = choice_matrix(S2t, by_block=True)
obs_b, null_b, p_b = ib.consistency_test(Mb, lab[Mb.index], 10000, seed=12)
Mfrac = choice_matrix(S2t, by_block=True)
shift = Mfrac.xs(0.2, axis=1, level="probabilityLeft") - Mfrac.xs(0.8, axis=1, level="probabilityLeft")
[... 8 more lines not kept]
```

**Subagent calls Bash**

```bash
cd  grep -n "Kruskal-Wallis H\|IQR by lab" transcripts/ibl-2021/*.md | cut -c1-400 | head -30
```

```
transcripts/ibl-2021/author.md:1685:    print(f"reading {r}: Kruskal-Wallis H = {kw.statistic:.2f}, p = {kw.pvalue:.4g}; one-way ANOVA p = {an.pvalue:.4g}; normaltest p = {ss.normaltest(x[v]).pvalue:.3g}")
transcripts/ibl-2021/author.md:1686:    print("   IQR by lab:", iqr.round(2).to_dict(), " n:", x.groupby("lab_number").size().to_dict())
transcripts/ibl-2021/author.md:3374:reading A: Kruskal-Wallis H = 15.59, p = 0.01611; one-way ANOVA p = 0.03164; normaltest p = 7.11e-06
transcripts/ibl-2021/author.md:3375:reading B: Kruskal-Wallis H = 15.59, p = 0.01611; one-way ANOVA p = 0.03164; normaltest p = 7.11e-06
```

**Subagent calls Bash**

```bash
cd  python3 - <<'EOF'
import json
for path in ['earlier-entry/reproduce_ibl_2021.ipynb','entries/ibl-2021/ibl_2021.ipynb']:
    nb=json.load(open(path))
    print('=====',path, 'has outputs:', sum(len(c.get('outputs',[])) for c in nb['cells'] if c['cell_type']=='code'))
    for i,c in enumerate(nb['cells']):
        s=''.join(c['source'])
        if 'def choice_matrix' in s or 'def consistency' in s: print('cell',i); print(s)
EOF
grep -n "def consistency_test" -A30 earlier-entry/ibl_behavior.py
```

```
===== earlier-entry/reproduce_ibl_2021.ipynb has outputs: 0
cell 61
def choice_matrix(t, by_block=False):
    t = t[(t.abs_contrast != 50) & t.choice_right.notna()]
    cols = ["signed_contrast"] + (["probabilityLeft"] if by_block else [])
    return t.groupby(["subject_id"] + cols).choice_right.mean().unstack(cols)

rows = []
for r in READINGS:
    for win in ("S1", "code [0, 2]"):
        t = S1_trials[r] if win == "S1" else ib.window(Tm, P1[r].p1_tday0, 0, 2, ["training", "biased"])
        if win != "S1":  # basic-task trials, and the 50:50 trials of full-task sessions
            t = t[(t.task == "training") | np.isclose(t.probabilityLeft, 0.5)]
        M = choice_matrix(t)
        obs, null, p = ib.consistency_test(M, lab[M.index], 10000, seed=11)
        rows.append(dict(reading=RN[r], sessions=win, mice=len(M), consistency=obs,
                         null_mean=null.mean(), p=p, ok=p >= 0.05))
print(pd.DataFrame(rows).round(4).to_string())
===== entries/ibl-2021/ibl_2021.ipynb has outputs: 0
cell 84
[... 49 more lines not kept]
```

**Subagent calls Bash**

```bash
cd  sed -n 3355,3385p transcripts/ibl-2021/author.md | cut -c1-500; grep -n "p = 0.05013\|0.05013" transcripts/ibl-2021/*.md | cut -c1-300 | head
```

````
if c.cell_type!='code': continue
    tags=c.metadata.get('tags',[])
    print('=====',tags)
    for o in c.outputs:
        if o.output_type=='stream': print(o.text[:6000])
        elif o.output_type=='error': print('ERROR',o.ename,o.evalue)
EOF
wc -l exec_out.txt; grep -n "ERROR\|Traceback" exec_out.txt | head; diff <(SKIP="" true) /dev/null; grep -A3 "cohort-counts'\]" exec_out.txt | head; grep -E "^(main|reading|fig3f|fig4j|fig3s4|fig3s5|S1|S2|first full|looser|mice reaching|days:|trials:|sessions:|extra|basic:|full:|lr:|rf:)" exec_out.txt
```

```
761 exec_out.txt
===== ['claim:cohort-counts']
                  reading             mice  started  P1  P2
                     main         all mice      178 115  79
                     main complete history      138  84  61
mainenlab      Champalimaud Centre for the Unknown                22       747
mainenlab       9.0  12.0  14.0  15.00  19.0
main : P1 115 (1a 81 , 1b 34 ), P2 79
reading A: Kruskal-Wallis H = 15.59, p = 0.01611; one-way ANOVA p = 0.03164; normaltest p = 7.11e-06
[... 16 more lines not kept]
````

**Subagent calls Bash**

```bash
cd  python3 - <<'EOF'
import json
nb=json.load(open('entries/ibl-2021/ibl_2021.ipynb'))
for i in range(86,92):
    c=nb['cells'][i]; print(f'----- cell {i} [{c["cell_type"]}]'); print(''.join(c['source']))
EOF
```

```
----- cell 86 [code]
seed = seed_of("fig3s1a-choice-consistency-basic")
fr = frac_right(S1[S1.subject_id.isin(M1.subject_id)], ["signed_contrast"])
labs1 = fr.index.map(sid_info.lab_number)
res = [consistency_p(fr.values, labs1, np.random.default_rng(seed + o)) for o in [0, 1000, 2000, 3000, 4000]]
print("S1, mice %d, contrasts %s: consistency %.2f, null mean %.2f, p = %.4f; p over five seeds %.4f to %.4f"
      % (len(fr), list(fr.columns), res[0][0], res[0][1].mean(), res[0][2], min(r[2] for r in res), max(r[2] for r in res)))
after = {}
for sid, d0 in STc.set_index("subject_id").p1_date.dropna().items():
    dd = days[days.subject_id == sid]
    k = dd.training_day[dd.date == d0].iloc[0]
    after[sid] = set(dd.date[(dd.training_day >= k) & (dd.training_day <= k + 2)])
Sv = ib.select_trials(t, after, task="training")
frv = frac_right(Sv, ["signed_contrast"])
r = consistency_p(frv.values, frv.index.map(sid_info.lab_number), np.random.default_rng(seed))
print("variant, P1 day and the two days after (code): mice %d, p = %.4f" % (len(frv), r[2]))
print("expected p >= 0.05 (paper 0.73)")
----- cell 87 [markdown]
**Result: reproduced.** Within-lab choice consistency (55.09) is not above the shuffled null (mean 55.45): p = 0.4415, and 0.4379 to 0.4555 over five seeds. On the code's sessions (the P1 day and the two after) p = 0.5141.
----- cell 88 [markdown]
[... 27 more lines not kept]
```

**Subagent calls Bash**

```bash
cd  grep -n "recounted over 50:50\|rolling median, days recounted" transcripts/ibl-2021/*.md | head -20
```

```
transcripts/ibl-2021/author-revise-1.md:1389:rep(i, '''("2 variant: days recounted over kept 50:50 days", perf_by_day''', '''("2 variant: rolling median, days recounted over 50:50 days", perf_by_day''')
transcripts/ibl-2021/author-revise-1.md:1874:"fig2s2-variability-decreases": "**Result: partially reproduced.** Under every reading the mean rises and the s.d. falls between days 15 and 40, but no reading puts all four values within tolerance: the s.d. values are lower than the paper's. Reading 2 (the Figure 2a,d data, with the code's filter and day count) gives means of 82.03% and 86.31% and s.d. values of 15.45% and 8.40% (expected 19.1 +- 1.91 and 10.1 +- 1.01); day 40 has 12 mice. Reading 1 gives 86.49% and 91.65%, s.d. 14.91% and 6.71%; reading 3 gives s.d. 16.12% and 9.10%. With the rolling median and days recounted over 50:50 days (variant) the s.d. values are 15.62% and 6.43%.",
transcripts/ibl-2021/author-revise-1.md:2313:    "rolling median and days recounted over 50:50 days, s.d. 15.62% and 6.43%; days recounted over kept days (reading 1), "
transcripts/ibl-2021/author-revise-2.md:283:                ("2 variant: rolling median, days recounted over 50:50 days", perf_by_day(P1_MICE, only_basic=True, filt="rolling", count="kept"))]:
transcripts/ibl-2021/author-revise-2.md:1102: "old_string": "  measured:\n  - 82.03\n  - 86.31\n  - 15.45\n  - 8.4\n  notes: 'Under every reading the mean rises and the s.d. falls from day 15 to day 40, but no reading has all four values\n    within tolerance; the s.d. values are below the paper''s. Reading 2 (50:50 days, code''s filter and day count): mean 82.03%\n    and 86.31%, s.d. 15.45% and 8.40% (expected 19.1 +- 1.91 and 10.1 +- 1.01); 58 mice at day 15, 12 at day 40. Reading 1:\n    86.49% and 91.65%, s.d. 14.91% and 6.71%. Reading 3 (unfiltered, binned): 86.08% and 91.59%, s.d. 16.12% and 9.10%. Variants:\n    rolling median and days recounted over 50:50 days, s.d. 15.62% and 6.43%; days recounted over kept days (readin
[... 1 more lines not kept]
```

**Subagent calls Bash**

```bash
cd  python3 - <<'EOF'
import json
nb=json.load(open('earlier-entry/reproduce_ibl_2021.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    if i>=100 and i<=114 or 'fit_glm' in s or 'glm' in s.lower() and i>90:
        print(f'----- cell {i} [{c["cell_type"]}]'); print(s)
EOF
```

**Subagent calls Bash**

```bash
cd  grep -n "2 variant: rolling median, days recounted over 50:50 days *[0-9]\|days recounted over 50:50 days  " transcripts/ibl-2021/*.md | head; grep -n "50:50 days only, filtered *1[45] \|50:50 days only, filtered *39\|50:50 days only, filtered *40" transcripts/ibl-2021/*.md | head -20
```

```
----- cell 100 [code]
# Positive control: the code's second threshold, and the mean confusion matrix (rows: true lab)
acc_pc, null_pc, names, conf = CLF["fig3f-positive-control"]
print(f"positive control, 0.001th percentile {np.percentile(acc_pc, 0.001):.3f} against the null mean {null_pc.mean():.3f}")
print(pd.DataFrame(conf, index=names, columns=names).round(3).to_string())
tz = np.array([ib.TIME_ZONE[l] for l in names])
same = (tz[:, None] == tz[None, :]) & ~np.eye(len(names), dtype=bool)
other = tz[:, None] != tz[None, :]
print(f"off-diagonal mass, same time zone: total {conf[same].sum():.3f} over {same.sum()} cells (mean {conf[same].mean():.4f}); "
      f"other time zones: total {conf[other].sum():.3f} over {other.sum()} cells (mean {conf[other].mean():.4f})")
print("diagonal (correct) by lab:", dict(zip(names, np.round(np.diag(conf), 3))))
----- cell 101 [code]
# Random Forest (fig3s3): 100 trees per fit, 35 fits per subsample and 2000 subsamples with as many
# shuffles, about 8 s per subsample in one process. The 2000 do not fit the notebook's time limit; the
# first N_RF of the same sequence of subsamples run in 4 processes, with a bootstrap interval for the
# 2.5th percentile.
N_RF = 50
t_rf = time.time()
row_rf, CLF["fig3s3: Random Forest, S1"] = run_clf("fig3s3: Random Forest, S1", X1, y1, "rf", n_iter=N_RF, workers=4)
per_sub = (time.time() - t_rf) / N_RF
[... 313 more lines not kept]
```

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Subagent calls Grep**

```json
{
 "pattern": "50:50 days only, filtered +\\d",
 "path": "transcripts/ibl-2021",
 "output_mode": "content"
}
```

```
transcripts/ibl-2021/author-revise-3.md:451:                              2 50:50 days only, filtered   15  58 82.03 15.45
transcripts/ibl-2021/author-revise-3.md:452:                              2 50:50 days only, filtered   40  12 86.31  8.40
transcripts/ibl-2021/author-revise-3.md:453:                              2 50:50 days only, filtered   14  65 80.83 17.30
transcripts/ibl-2021/author-revise-3.md:454:                              2 50:50 days only, filtered   39  12 85.41 10.74
```

**Subagent calls Grep**

```json
{
 "pattern": "recounted over 50:50 days +\\d",
 "path": "transcripts/ibl-2021",
 "output_mode": "content"
}
```

```
No matches found
```

**Subagent calls Bash**

```bash
cd  grep -n "def lab_test" -A20 earlier-entry/ibl_behavior.py; python3 -c "
print(83*19.87-82*19.45, 83*18.87-82*18.45, 84*19.29-82*18.45)"
```

```
531:def lab_test(values: pd.Series, labs: pd.Series, test: str = "kruskal") -> float:
532-    """p of a test across labs: 'kruskal', 'anova' (one-way), 'levene'
533-    (scipy default, median-centred) or 'code' (normaltest over all mice,
534-    Kruskal-Wallis when p < 0.05, one-way ANOVA otherwise)."""
535-    from scipy import stats
536-    ok = values.notna()
537-    groups = [values[ok & (labs == l)].to_numpy() for l in sorted(labs[ok].unique())]
538-    if test == "code":
539-        test = "kruskal" if stats.normaltest(values[ok]).pvalue < 0.05 else "anova"
540-    if test == "kruskal":
541-        return stats.kruskal(*groups).pvalue
542-    if test == "anova":
543-        return stats.f_oneway(*groups).pvalue
544-    if test == "levene":
545-        return stats.levene(*groups).pvalue
546-    raise ValueError(test)
547-
548-
549-def fdr(p):
550-    """Benjamini-Hochberg corrected p values."""
[... 2 more lines not kept]
```

**Subagent calls Read**

```json
{
 "file_path": "transcripts/ibl-2021/author-revise-3.md",
 "offset": 440,
 "limit": 40
}
```

````
440	        for o in c.get('outputs',[]): print(''.join(o.get('text','')) or o.get('data',{}).get('text/plain',''))
441	E
442	python tools/entry.py check entries/ibl-2021 2>&1 | tail -3
443	```
444	
445	```
446	reading  day   n  mean    sd
447	                                1 all protocols, filtered   15  81 86.49 14.91
448	                                1 all protocols, filtered   40  52 91.65  6.71
449	                                1 all protocols, filtered   14  82 84.69 17.08
450	                                1 all protocols, filtered   39  54 91.89  8.37
451	                              2 50:50 days only, filtered   15  58 82.03 15.45
452	                              2 50:50 days only, filtered   40  12 86.31  8.40
453	                              2 50:50 days only, filtered   14  65 80.83 17.30
454	                              2 50:50 days only, filtered   39  12 85.41 10.74
455	                                1 variant: rolling median   15  81 86.49 14.91
456	                                1 variant: rolling median   40  52 91.65  6.71
457	                                1 variant: rolling median   14  82 84.69 17.08
458	                                1 variant: rolling median   39  54 91.97  8.37
459	                 1 variant: days recounted over kept days   15  82 86.51 14.86
[... 20 more lines not kept]
````

**Subagent calls Bash**

```bash
cd  python3 - <<'EOF'
import json
nb=json.load(open('entries/ibl-2021/ibl_2021.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    if 124<=i<=133 or ('glm' in s.lower() and i>100 and i<124):
        print(f'----- cell {i} [{c["cell_type"]}]'); print(s)
EOF
```

```
----- cell 124 [markdown]
### fig4j-classifier-chance-full

> A classifier trained on the full-task psychometric parameters could not predict the laboratory of individual mice above chance.
----- cell 125 [code]
M2c = M2.dropna(subset=V8)
print("mice with all eight values:", len(M2c), "by lab:", M2c.groupby("lab_number").size().to_dict())
C8 = classify_claim("fig4j-classifier-chance-full", M2c[V8].values, M2c.lab_number.values)
print("reproduced when not above chance")
----- cell 126 [markdown]
**Result: reproduced.** On the eight full-task values, accuracy is 0.183. Its 2.5th percentile (0.086) is below the null mean (0.103), so it is not above chance under all five seeds.
----- cell 127 [markdown]
## Probabilistic choice model (Figure 5)

Sessions per the claim: (code) training days P1b-2 to P1b+3, split into basic and full by
protocol; (b) the last three basic sessions before P1b and the first three full sessions. 50%
contrast: (a) the Methods' model with W50 where a mouse saw 50% trials, (b) the code's model,
50% trials dropped for every mouse.
----- cell 128 [code]
import statsmodels.discrete.discrete_model as dm
[... 91 more lines not kept]
```

**Subagent calls Grep**

```json
{
 "pattern": "recounted over 50:50 days",
 "path": "transcripts/ibl-2021",
 "output_mode": "content",
 "glob": "verifier*"
}
```

```
transcripts/ibl-2021/verifier-3.md:192:                ("2 variant: rolling median, days recounted over 50:50 days", perf_by_day(P1_MICE, only_basic=True, filt="rolling", count="kept"))]:
```

**Subagent calls Bash**

```bash
cd  python3 - <<'EOF'
import json
nb=json.load(open('earlier-entry/reproduce_ibl_2021.ipynb'))
for i in [27,28]:
    print(f'######## 01 cell {i}'); print(''.join(nb['cells'][i]['source']))
nb=json.load(open('entries/ibl-2021/ibl_2021.ipynb'))
for i in [35,37,38]:
    print(f'######## 02 cell {i}'); print(''.join(nb['cells'][i]['source']))
EOF
```

```
######## 01 cell 27
keep = Dc[(Dc.n_trials > 100) & Dc.basic_only & (Dc.n_signed >= 6)]
tk = Tm.merge(keep[["subject_id", "date"]], on=["subject_id", "date"])
day_fits = ib.mouse_fits(tk, by=("subject_id", "tday0")).reset_index()
day_fits = day_fits.sort_values(["subject_id", "tday0"])
for v in ("threshold", "bias"):
    day_fits[v + "_f"] = day_fits.groupby("subject_id")[v].transform(
        lambda x: x.rolling(3, center=True, min_periods=1).median())
print("day fits:", len(day_fits), "of", len(keep), "days;", day_fits.threshold.isna().sum(), "without a fit")
print("threshold range %.1f-%.1f, bias range %.1f-%.1f" % (day_fits.threshold.min(), day_fits.threshold.max(),
                                                            day_fits.bias.min(), day_fits.bias.max()))
EXP_BC = [(12, 1.2), (29, 2.9), (11, 1.1), (23, 2.3), (-5.2, 0.52), (7.1, 0.71), (-5.6, 0.56), (6.5, 0.65)]
rows = []
for r in READINGS:
    f = day_fits[day_fits.subject_id.isin(P1[r].index)]
    for filt in ("filtered", "unfiltered"):
        sfx = "_f" if filt == "filtered" else ""
        early = f[f.tday0 <= 9]
        for after in ("10-39", "10+"):
            late = f[(f.tday0 >= 10) & ((f.tday0 <= 39) if after == "10-39" else True)]
[... 73 more lines not kept]
```

**Subagent calls Grep**

```json
{
 "pattern": "15\\.62|6\\.43",
 "path": "transcripts/ibl-2021",
 "output_mode": "content"
}
```

```
transcripts/ibl-2021/author-revise-1.md:1874:[Omitted long matching line]
transcripts/ibl-2021/author-revise-1.md:2313:    "rolling median and days recounted over 50:50 days, s.d. 15.62% and 6.43%; days recounted over kept days (reading 1), "
transcripts/ibl-2021/author-revise-2.md:1102:[Omitted long matching line]
```

**Subagent calls Bash**

```bash
cd  ls transcripts/ibl-2021/; grep -n -i "c50\|50% weight\|increase with contrast\|rise with contrast" transcripts/ibl-2021/*.md | head -60
```

```
attempt-01
author-report.md
author-revise-1-report.md
author-revise-1.md
author-revise-2-report.md
author-revise-2.md
author-revise-3-report.md
author-revise-3.md
author.md
verifier-1-report.md
verifier-1.md
verifier-2-report.md
verifier-2.md
verifier-3-report.md
verifier-3.md
transcripts/ibl-2021/author-revise-1.md:1891:"fig5cf-glm-weights": "**Result: reproduced.** On the code's sessions, the mean weights for previous choices are 0.203 (rewarded) and 0.304 (unrewarded) in the basic task, and 0.432 and 0.446 in the full task (50% reading a; reading b differs in the third decimal). All four are within tolerance. The 100% weight exceeds 3 in every fit set (3.492 to 3.872), and visual weights increase with contrast. On the Methods' sessions (b), the basic weights are 0.204 and 0.360 and the full weights 0.402 and 0.394; the last is outside tolerance.",
transcripts/ibl-2021/author-revise-1.md:2427:    "reading b differs in the third decimal. 100% weight 3.616 and 3.649; visual weights rise with contrast in every fit set. "
transcripts/ibl-2021/author-revise-1.md:2598:("fig5cf-glm-weights", True, "reproduced", "Cell 95, code sessions: rewarded 0.203/0.430 and unrewarded 0.299/0.441 are all in tolerance (0.299 barely). The 100% weight is >3 and the weights rise with contrast. Under sessions (b), full-task unrewarded (0.390) is out.",
transcripts/ibl-2021/author.md:2607:            for c50 in ["a", "b"]:
transcripts/ibl-2021/author.md:2608:                X, y = glm_design(tg.loc[ids].reset_index(), drop50=(c50 == "b"))
[... 17 more lines not kept]
```

**Subagent calls Bash**

```bash
cd  sed -n 2825,2870p transcripts/ibl-2021/author.md
```

````
over five seeds: accuracy mean 0.180 to 0.184; 2.5th pct 0.086 to 0.086; null mean 0.103 to 0.107; above chance [False]
reproduced when not above chance
      (3.3 s)
----- [code]
fits: 580 ; mice: 73
task          basic  full
sessions w50             
b        a       73    73
         b       73    73
code     a       71    73
         b       71    73
      (49.8 s)
----- [code claim:fig5cf-glm-weights]
                    c6.25  c12.5    c25    c50   c100  rewarded  unrewarded  block   bias   cond
sessions w50 task                                                                               
b        a   basic  0.771  1.693  2.442  3.443  3.476     0.204       0.355    NaN -0.091  3.143
             full   0.936  1.868  2.673    NaN  3.833     0.401       0.390  0.268 -0.002  3.136
[... 122 more lines not kept]
```

[... 27 more lines not kept]
````

**Subagent calls Bash**

```bash
cd  ls transcripts/ibl-2021/attempt-01 transcripts/000045 2>&1 | head; grep -rln "17.12" transcripts/ 2>/dev/null | head
```

```
ls: cannot access 'transcripts/000045': No such file or directory
transcripts/ibl-2021/attempt-01:
answer-report.md
answer.md
author-answers-report.md
author-answers.md
author-report.md
author-revise-1-report.md
author-revise-1.md
author-revise-2-report.md
transcripts/cody-2024/author.md
transcripts/hart-2024/author.md
transcripts/hart-2024/author-revise-2.md
transcripts/hart-2024/author-revise-1.md
transcripts/hart-2024/verifier-2-report.md
transcripts/hart-2024/verifier-2.md
transcripts/calvigioni-2023/author-revise-1.md
transcripts/ghaderi-2026/author-revise-1.md
transcripts/ghaderi-2026/verifier-2.md
transcripts/makin-2018/claims.md
```

**Subagent calls Grep**

```json
{
 "pattern": "code\\s+a\\s+basic|^\\s+full\\s+[0-9.]+\\s+[0-9.]+\\s+[0-9.]+\\s+(NaN|[0-9.]+)\\s+[0-9.]+",
 "path": "transcripts/ibl-2021",
 "output_mode": "content",
 "-B": 3,
 "-A": 6
}
```

````
transcripts/ibl-2021/author.md-2838-                    c6.25  c12.5    c25    c50   c100  rewarded  unrewarded  block   bias   cond
transcripts/ibl-2021/author.md-2839-sessions w50 task                                                                               
transcripts/ibl-2021/author.md-2840-b        a   basic  0.771  1.693  2.442  3.443  3.476     0.204       0.355    NaN -0.091  3.143
transcripts/ibl-2021/author.md:2841:             full   0.936  1.868  2.673    NaN  3.833     0.401       0.390  0.268 -0.002  3.136
transcripts/ibl-2021/author.md-2842-[... 122 more lines not kept]
transcripts/ibl-2021/author.md-2843-```
transcripts/ibl-2021/author.md-2844-
transcripts/ibl-2021/author.md-2845-**Agent**
transcripts/ibl-2021/author.md-2846-
transcripts/ibl-2021/author.md-2847-Nearly every claim has a result now. Checking the remaining Fig. 3 numbers and the sped-up Random Forest cell.
````

**Subagent calls Grep**

```json
{
 "pattern": "basic-task days only +1[45],|basic-task days only +\\d|days=.?14,39|14,39",
 "path": "transcripts/ibl-2021/attempt-01",
 "output_mode": "content"
}
```

```
transcripts/ibl-2021/attempt-01/author.md:3688:24	1       1a/each          (1) all sessions  14,39  75,47   86.22   92.09  15.03  6.92         2  False
transcripts/ibl-2021/attempt-01/author.md:3689:25	2       1a/each  (2) basic-task days only  15,40  54,11   83.01   87.44  14.18  6.92         2  False
transcripts/ibl-2021/attempt-01/author.md:3690:26	3       1a/each  (2) basic-task days only  14,39  59,11   82.75   87.23  15.48  7.38         2  False
transcripts/ibl-2021/attempt-01/author.md:3693:29	6     1a/pooled          (1) all sessions  14,39  84,53   85.43   92.31  16.08  6.79         2  False
transcripts/ibl-2021/attempt-01/author.md:3694:30	7     1a/pooled  (2) basic-task days only  15,40  61,12   82.23   88.02  15.72  6.89         2  False
transcripts/ibl-2021/attempt-01/author.md:3695:31	8     1a/pooled  (2) basic-task days only  14,39  67,12   81.97   87.86  16.53  7.36         2  False
transcripts/ibl-2021/attempt-01/author.md:3698:34	11    1a1b/each          (1) all sessions  14,39  52,33   89.93   93.62  14.68  5.58         1  False
transcripts/ibl-2021/attempt-01/author.md:3699:35	12    1a1b/each  (2) basic-task days only  15,40   32,7   85.69   90.27  15.18  3.93         2  False
transcripts/ibl-2021/attempt-01/author.md:3700:36	13    1a1b/each  (2) basic-task days only  14,39   37,7   86.35   89.59  16.03  5.86         2  False
transcripts/ibl-2021/attempt-01/author.md:3703:39	16  1a1b/pooled          (1) all sessions  14,39  58,38   89.54   93.63  14.50  5.74         1  False
transcripts/ibl-2021/attempt-01/author.md:3704:40	17  1a1b/pooled  (2) basic-task days only  15,40
```

**Subagent calls Bash**

```bash
cd  grep -n "def medfilt3" -B2 -A25 entries/ibl-2021/ibl_behavior.py; grep -n "medfilt3" entries/ibl-2021/ibl_2021.ipynb | head; grep -n "medfilt\|NaN again\|n_sc\|isnan\|fewer than six\|six or more" transcripts/ibl-2021/*.md | grep -i "code\|figure2af\|paper-behavior" | cut -c1-400 | head -30
```

```
654:    "def medfilt3(v, how):\n",
683:    "    d[\"perf_f\"] = d.groupby(\"subject_id\").perf.transform(lambda v: medfilt3(v, filt)) if filt else d.perf\n",
829:    "    fits[v + \"_f\"] = fits.groupby(\"subject_id\")[v].transform(lambda s: medfilt3(s, \"medfilt\"))    # the code's\n",
830:    "    fits[v + \"_r\"] = fits.groupby(\"subject_id\")[v].transform(lambda s: medfilt3(s, \"rolling\"))    # variant\n",
transcripts/ibl-2021/author-revise-1-report.md:19:- **Figure 2 method (points 4 and 6):** I read the paper's code at the cited commit. Figure 2 now uses its scipy `medfilt` and its training-day count; the pandas rolling median and recounted days are shown as variants. fig2-abs-bias stays reproduced, but now only under the unfiltered reading the criterion allows; with the code's filter the mean abs
transcripts/ibl-2021/author-revise-1.md:492:cd $TMPDIR && unzip -q -o pb.zip && cd paper-behavior-*/ && ls; grep -n "medfilt\|rolling\|training_day\|median_filter" figure2af_learning_curves_all_parameters.py supp_figure2_performance_trials.py paper_behavior_functions.py | head -40
transcripts/ibl-2021/author-revise-1.md:1277:    kernel 3, as the code (figure2af and supp_figure2, `medfilt(perf, kernel_size=3)`), which pads
transcripts/ibl-2021/author-revise-1.md:1285:def perf_by_day(mice, only_basic=False, min_trials=100, filt="medfilt", count="code"):
transcripts/ibl-2021/author-revise-1.md:1312:# fig2bc: code's medfilt and day origin
transcripts/ibl-2021/author-revise-1.md:1322:    fits[v + "_f"] = fits.groupby("subject_id")[v].transform(lambda s: medfilt3(s, "medfilt"))    # the code's
transcripts/ibl-2021/author-revise-1.md:1324:fits.loc[fits.n_sc < 6, "threshold_f"] = np.nan   # the code sets these to NaN again after the filter''')
transcripts/ibl-2021/author-revise-1.md:1326:rep(i, '''rows.append(dict(filter="median 3" if filt else "none",''', '''rows.append(dict(filter={"_f": "1 medfilt 3 (code)", "": "2 none", "_r": "1 rolling median 3 (variant)"}[filt],''')

[... 22 more lines not kept]
```

**Subagent calls Grep**

```json
{
 "pattern": "17\\.12",
 "path": "transcripts/ibl-2021/attempt-01",
 "output_mode": "content"
}
```

```
transcripts/ibl-2021/attempt-01/author-answers.md:2381:within tolerance (15.03 to 17.12% at day 15 against 19.1%; 6.86 to 12.19% at day 40 against
transcripts/ibl-2021/attempt-01/author-answers.md:2946:    are within tolerance under most, but no reading has both s.d.s within tolerance (15.03 to 17.12%
```

**Subagent calls Grep**

```json
{
 "pattern": "c6\\.25\\s+c12\\.5|increase with contrast \\(6\\.25",
 "path": "transcripts/ibl-2021",
 "output_mode": "content",
 "-A": 12
}
```

````
transcripts/ibl-2021/author.md:2626:print("visual weights increase with contrast (6.25 < 12.5 < 25 < 100):", mono.to_dict())
transcripts/ibl-2021/author.md-2627-print("expected rewarded basic 0.19 +- 0.019, full 0.42 +- 0.042; unrewarded basic 0.33 +- 0.033, full 0.46 +- 0.046; 100% weight > 3")
transcripts/ibl-2021/author.md-2628-
transcripts/ibl-2021/author.md-2629-# %% code claim:fig5dg-history-weights-higher-full
transcripts/ibl-2021/author.md-2630-for (sname, c50), g in W.groupby(["sessions", "c50"]):
transcripts/ibl-2021/author.md-2631-    p = g.pivot(index="subject_id", columns="task", values=["rewarded", "unrewarded"]).dropna()
transcripts/ibl-2021/author.md-2632-    for v in ["rewarded", "unrewarded"]:
transcripts/ibl-2021/author.md-2633-        tt_ = ss.ttest_rel(p[(v, "full")], p[(v, "basic")])
transcripts/ibl-2021/author.md-2634-        print(f"sessions {sname}, 50% {c50}: {v}: n = {len(p)}, full minus basic mean {(p[(v, 'full')] - p[(v, 'basic')]).mean():.3f}, t({len(p) - 1}) = {tt_.statistic:.2f}, p = {tt_.pvalue:.3g}")
transcripts/ibl-2021/author.md-2635-print("expected both t positive with p < 0.05 (paper t(125) = 10.7 and 4.8)")
transcripts/ibl-2021/author.md-2636-
transcripts/ibl-2021/author.md-2637-# %% code claim:fig5s2-glm-accuracy
transcripts/ibl-2021/author.md-2638-from sklearn.model_selection import KFold
--
transcripts/ibl-2021/author.md:2838:                    c6.25  c12.5    c25    c50   c100  rewarded  unrewarded  block   bias   cond
transcripts/ibl-2021/author.md-2839-sessions w50 task                                                                               
transcripts/ibl-2021/author.md-2840-b        a   basic  0.771  1.693  2.442  3.443  3.476     0.204       0.355    NaN -0.091  3.143
transcripts/ibl-2021/author.md-2841-             full   0.936  1.868  2.673    NaN  3.833     0.401       0.390  0.268 -0.002  3.136
transcripts/ibl-2021/author.md-2842-[... 122 more lines not kept]
transcripts/ibl-2021/author.md-2843-```
[... 7 more lines not kept]
````

**Subagent calls Bash**

```bash
cd  sed -n 488,560p transcripts/ibl-2021/author-revise-1.md | cut -c1-400; sed -n 1825,1850p transcripts/ibl-2021/author-revise-1.md | cut -c1-300
```

````
**Agent calls Bash**

```bash
cd $TMPDIR && unzip -q -o pb.zip && cd paper-behavior-*/ && ls; grep -n "medfilt\|rolling\|training_day\|median_filter" figure2af_learning_curves_all_parameters.py supp_figure2_performance_trials.py paper_behavior_functions.py | head -40
```

```
LICENSE
README.md
__init__.py
authorship
create_csv_data_files.py
dj_env.yml
figure1c_number_of_mice.py
figure1def_training.py
figure2af_learning_curves_all_parameters.py
figure2d_training_probability.py
figure2g_time_to_trained.py
figure3ab_psychfuncs.py
figure3cde_variability_over_labs_basic_&_suppfig3-2.py
[... 78 more lines not kept]
````

**Subagent calls Grep**

```json
{
 "pattern": "\\((1|2)\\) (all sessions|basic-task days only) +1[45],",
 "path": "transcripts/ibl-2021/attempt-01/author-answers.md",
 "output_mode": "content",
 "-B": 3,
 "-A": 3
}
```

```
No matches found
```

**Subagent calls Grep**

```json
{
 "pattern": "(50% weight|W50|c50 ).{0,200}(increase|monoton|rise|exceed|above)",
 "path": "transcripts/ibl-2021",
 "output_mode": "content",
 "glob": "*.md"
}
```

```
transcripts/ibl-2021/attempt-01/verifier-2.md:457:- **B3 (fig5cf monotonicity):** resolved. Cell 112, over the 7 mice that have every weight: 0.93, 1.55, 2.35, 8.05 and 3.25 for 6.25% to 100%. The 50% weight is above the 100% weight, so the failure to increase is real, not an effect of different denominators.
transcripts/ibl-2021/attempt-01/verifier-2-report.md:44:- **B3 (fig5cf monotonicity):** resolved. Cell 112, over the 7 mice that have every weight: 0.93, 1.55, 2.35, 8.05 and 3.25 for 6.25% to 100%. The 50% weight is above the 100% weight, so the failure to increase is real, not an effect of different denominators.
transcripts/ibl-2021/attempt-01/author-revise-1.md:1407:weight the means are 0.93, 1.55, 2.35, 8.05 and 3.25 for 6.25% to 100%, so the 50% weight exceeds
transcripts/ibl-2021/attempt-01/author-revise-1.md:1821: NC+" Added the mean visual weights per contrast, over all mice and over the mice with every weight. Over the 7 mice with a 50% weight the means for 6.25% to 100% are 0.93, 1.55, 2.35, 8.05 and 3.25, so the 50% weight exceeds the 100% weight in those mice too, and the failure is not an artifact of the denominators."),
transcripts/ibl-2021/attempt-01/author-revise-1.md:1980:- **50% weight in fig5cf (B3):** the failure is not caused by averaging over different mice. In the 7 mice that have a 50% weight, it is 8.05, above their 100% weight of 3.25.
transcripts/ibl-2021/attempt-01/author-revise-1-report.md:18:- **50% weight in fig5cf (B3):** the failure is not caused by averaging over different mice. In the 7 mice that have a 50% weight, it is 8.05, above their 100% weight of 3.25.
transcripts/ibl-2021/attempt-01/author-revise-2.md:638:"fig5cf-glm-weights":("Agrees. B3 resolved, cell 112: over the 7 mice that have every weight, 0.93, 1.55, 2.35, 8.05 and 3.25 for 6.25% to 100%; the 50% weight is above the 100% weight, so the failure to increase is real. Under the main reading of P1b it meets every part under no reading; it passes only under variant
[... 1 more lines not kept]
```

**Subagent calls Grep**

```json
{
 "pattern": "basic-task days only",
 "path": "transcripts/ibl-2021/attempt-01",
 "output_mode": "content",
 "head_limit": 60
}
```

```
transcripts/ibl-2021/attempt-01/author.md:2510:s=s.replace('''("(2) 50:50 only", perf_by_day(idx, True))''','''("(2) basic-task days only", perf_by_day(idx, True))''')
transcripts/ibl-2021/attempt-01/author.md:3689:25	2       1a/each  (2) basic-task days only  15,40  54,11   83.01   87.44  14.18  6.92         2  False
transcripts/ibl-2021/attempt-01/author.md:3690:26	3       1a/each  (2) basic-task days only  14,39  59,11   82.75   87.23  15.48  7.38         2  False
transcripts/ibl-2021/attempt-01/author.md:3694:30	7     1a/pooled  (2) basic-task days only  15,40  61,12   82.23   88.02  15.72  6.89         2  False
transcripts/ibl-2021/attempt-01/author.md:3695:31	8     1a/pooled  (2) basic-task days only  14,39  67,12   81.97   87.86  16.53  7.36         2  False
transcripts/ibl-2021/attempt-01/author.md:3699:35	12    1a1b/each  (2) basic-task days only  15,40   32,7   85.69   90.27  15.18  3.93         2  False
transcripts/ibl-2021/attempt-01/author.md:3700:36	13    1a1b/each  (2) basic-task days only  14,39   37,7   86.35   89.59  16.03  5.86         2  False
transcripts/ibl-2021/attempt-01/author.md:3704:40	17  1a1b/pooled  (2) basic-task days only  15,40
```

**Subagent calls Bash**

```bash
cd  grep -n "np.nan\|medfilt(" transcripts/ibl-2021/author-revise-1.md | cut -c1-300 | head -30
```

**Subagent calls Grep**

```json
{
 "pattern": "c50_0|all mice \\{",
 "path": "transcripts/ibl-2021/attempt-01",
 "output_mode": "content",
 "head_limit": 40
}
```

```
891:behav.loc[behav.next_choice == 0, 'next_choice'] = np.nan
893:behav.loc[behav.next_outcome == 0, 'next_outcome'] = np.nan
1277:    kernel 3, as the code (figure2af and supp_figure2, `medfilt(perf, kernel_size=3)`), which pads
1281:        return pd.Series(medfilt(v.to_numpy(float), kernel_size=3), index=v.index)
1324:fits.loc[fits.n_sc < 6, "threshold_f"] = np.nan   # the code sets these to NaN again after the filter''')
1429:rep(i, '''        return np.mean([1 / np.nanmean(np.nanvar(frac[lb == l], axis=0)) for l in u])''',
1430:'''        return np.mean([1 / np.nanmean(np.nanvar(frac[lb == l], axis=0, ddof=1)) for l in u])''')
2231:       "and supp_figure2_performance_trials.py, medfilt(perf, kernel_size=3)); the pandas centred rolling median is shown as a variant.")
```

```
transcripts/ibl-2021/attempt-01/author-revise-1.md:929:        x = df.xs(task, level="task")[[c for c in ["c6_25", "c12_5", "c25_0", "c50_0", "c100_0"] if c in df.columns]]
transcripts/ibl-2021/attempt-01/author-revise-1.md:933:        print(f"{how} | drop50={drop50} | {task}: all mice {x.mean().round(3).to_dict()} (n {x.notna().sum().to_dict()});"
transcripts/ibl-2021/attempt-01/verifier-1.md:476:print(ib.glm_design(t,False,False)[['choice','rewarded','unrewarded','c50_0','c100_0']])
transcripts/ibl-2021/attempt-01/verifier-1.md:489:   choice  rewarded  unrewarded  c50_0  c100_0
transcripts/ibl-2021/attempt-01/author.md:2145:[Omitted long matching line]
transcripts/ibl-2021/attempt-01/author.md:2958:s=s.replace('''                     w100_basic=m.loc["basic", "c100_0"], w100_full=m.loc["full", "c100_0"], increasing=inc,''','''                     with_50=int(df.get("c50_0", pd.Series(dtype=float)).notna().sum()),
```

**Subagent calls Grep**

```json
{
 "pattern": "17\\.1[0-9]|n_in_tol",
 "path": "transcripts/ibl-2021/attempt-01",
 "output_mode": "content",
 "head_limit": 40
}
```

```
transcripts/ibl-2021/attempt-01/author-answers.md:2381:within tolerance (15.03 to 17.12% at day 15 against 19.1%; 6.86 to 12.19% at day 40 against
transcripts/ibl-2021/attempt-01/author-answers.md:2946:    are within tolerance under most, but no reading has both s.d.s within tolerance (15.03 to 17.12%
transcripts/ibl-2021/attempt-01/verifier-1.md:203:714	                             n_in_tol=sum(abs(x - e) <= t for x, (e, t) in zip(v, EXP_BC)),
transcripts/ibl-2021/attempt-01/verifier-1.md:210:721	                      reading        filt  after  n_early  n_late  thr_early   thr_late bias_early bias_late  n_in_tol  narrower     ok
transcripts/ibl-2021/attempt-01/author.md:2145:[Omitted long matching line]
transcripts/ibl-2021/attempt-01/author.md:3686:22	        reading                      data   days      n  mean_a  mean_b   sd_a  sd_b  n_in_tol     ok
```

**Subagent calls Grep**

```json
{
 "pattern": "drop50=False \\| basic|increasing",
 "path": "transcripts/ibl-2021/attempt-01",
 "output_mode": "content",
 "head_limit": 40
}
```

```
transcripts/ibl-2021/attempt-01/claims.md:185:794	increasing number of studies that investigate decision making in the mouse. Also in Introduction, we have strengthened the point about the value of Open Science approaches. We have also added a 
transcripts/ibl-2021/attempt-01/author-revise-1.md:934:              f" mice with every weight (n {len(xa)}): {xa.mean().round(3).to_dict()}, increasing {inc_a}")''')
transcripts/ibl-2021/attempt-01/author-revise-1.md:1820:("fig5cf-glm-weights",True,"partially_reproduced","Cell 80, main reading: 100% weight is 3.6 in both tasks. Without the 50% weight, the unrewarded basic weight of 0.2966 misses tolerance (>= 0.297) by 0.0004. With it, all 4 history weights are in tolerance but the increasing check fails, which may be an artifact of comparing the mean 50% weight over the 7 mice that have it with means over about 70 mice (problem 3); the per-contrast means are not printed. Only the variant P1b passes everything.",
transcripts/ibl-2021/attempt-01/verifier-1-report.md:39:| fig5cf-glm-weights | partially_reproduced | Cell 80, main reading: 100% weight is 3.6 in both tasks. Without the 50% weight, the unrewarded basic weight of 0.2966 misses tolerance (≥0.297) by 0.0004. With it, all 4 history weights are in tolerance but the `increasing` check fails (see B3). Only the variant P1b passes everything. |
transcripts/ibl-2021/attempt-01/verifier-1-report.md:51:3. [affects a conclusion] Cell 80: with the 50% weight kept (drop50=False), `increasing` compares the mean 50% weight over the 7 mice that have it with means over all ~70 mice. That reading's failure, and so fig5cf's outcome, may be an artifact of this. The per-contrast means are not printed.
transcripts/ibl-2021/attempt-01/verifier-1.md:563:| fig5cf-glm-weights | partially_reproduced | Cell 80, main reading: 100% weight is 3.6 in both tasks. Without the 50% weight, the unrewarded basic weight of 0.2966 misses tolerance (≥0.297) by 0.0004. With it, all 4 history weights are in 
[... 6 more lines not kept]
```

**Subagent calls Grep**

```json
{
 "pattern": "mean_a +mean_b",
 "path": "transcripts/ibl-2021/attempt-01",
 "output_mode": "content",
 "-A": 22
}
```

```
transcripts/ibl-2021/attempt-01/author.md:3686:22	        reading                      data   days      n  mean_a  mean_b   sd_a  sd_b  n_in_tol     ok
transcripts/ibl-2021/attempt-01/author.md-3687-23	0       1a/each          (1) all sessions  15,40  75,45   87.22   91.23  13.54  7.77         2  False
transcripts/ibl-2021/attempt-01/author.md-3688-24	1       1a/each          (1) all sessions  14,39  75,47   86.22   92.09  15.03  6.92         2  False
transcripts/ibl-2021/attempt-01/author.md-3689-25	2       1a/each  (2) basic-task days only  15,40  54,11   83.01   87.44  14.18  6.92         2  False
transcripts/ibl-2021/attempt-01/author.md-3690-26	3       1a/each  (2) basic-task days only  14,39  59,11   82.75   87.23  15.48  7.38         2  False
transcripts/ibl-2021/attempt-01/author.md-3691-27	4       1a/each                (3) binned  15,39  75,49   86.61   91.89  14.73  6.78         2  False
transcripts/ibl-2021/attempt-01/author.md-3692-28	5     1a/pooled          (1) all sessions  15,40  84,51   86.55   91.61  14.92  7.57         2  False
transcripts/ibl-2021/attempt-01/author.md-3693-29	6     1a/pooled          (1) all sessions  14,39  84,53   85.43   92.31  16.08  6.79         2  False
transcripts/ibl-2021/attempt-01/author.md-3694-30	7     1a/pooled  (2) basic-task days only  15,40  61,12   82.23   88.02  15.72  6.89         2  False
transcripts/ibl-2021/attempt-01/author.md-3695-31	8     1a/pooled  (2) basic-task days only  14,39  67,12   81.97   87.86  16.53  7.36         2  False
transcripts/ibl-2021/attempt-01/author.md-3696-32	9     1a/pooled                (3) binned  15,39  84,55   85.76   92.06  16.00  6.66         2  False
transcripts/ibl-2021/attempt-01/author.md-3697-33	10    1a1b/each          (1) all sessions  15,40  52,31   90.35   93.15  13.31  5.79         1  False
transcripts/ibl-2021/attempt-01/author.md-3698-34	11    1a1b/each          (1) all sessions  14,39  52,33   89.93   93.62  14.68  5.58         1  False
transcripts/ibl-2021/att
[... 9 more lines not kept]
```

**Subagent calls Bash**

```bash
cd  sed -n 3720,3750p transcripts/ibl-2021/attempt-01/author.md | cut -c1-260
```

````
322	
323	##### cell 105 []
324	fits: {'1a/each | code: P1b-2..P1b+3 | drop50=False': '126 (0 failed)', '1a/each | code: P1b-2..P1b+3 | drop50=True': '126 (0 failed)', '1a/each | (b) last 3 basic, first 3 full | drop50=False': '126 (0 failed)', '1a/each | (b) last 3 basic, first 3 full |
325	
326	##### cell 107 ['claim:fig5cf-glm-weights']
327	        reading                        sessions  drop50      n  with_50  w100_basic  w100_full  increasing  rew_basic  rew_full  unrew_basic  unrew_full  n_hist_in_tol     ok
328	0       1a/each              code: P1b-2..P1b+3   False  63,63        3       3.679      3.631       False      0.209     0.433        0.274       0.435              3  False
329	1       1a/each              code: P1b-2..P1b+3    True  63,63        0       3.680      3.631        True      0.209     0.433        0.273       0.435              3  False
330	2       1a/each  (b) last 3 basic, first 3 full   False  63,63        9       3.606      3.869       False
[... 122 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001 && . ex/bin/activate && PYTHONPATH=entries/000045-ibl-2021 python - <<'EOF'
import pickle,pandas as pd,numpy as np
import ibl_behavior as ib
a,s=pickle.load(open('scan.pkl','rb')); s=[x for x in s if 'error' not in x]
S=ib.session_table(s); T=ib.trials_frame(s)
[... 11 more lines not kept]
````

**Subagent calls Grep**

```json
{
 "pattern": "def glm_design|def fit_glms|def _fit_glm|fit_regularized|alpha",
 "path": "earlier-entry/ibl_behavior.py",
 "output_mode": "content",
 "-n": true
}
```

```
754:def glm_design(t: pd.DataFrame, full: bool, drop50: bool) -> pd.DataFrame:
793:    """statsmodels Logit.fit_regularized with its defaults on the patsy design
808:    res = sm.Logit(y, X).fit_regularized(disp=False)
815:        r = sm.Logit(y[tr], X.iloc[tr]).fit_regularized(disp=False)
832:def fit_glms(items, workers: int = 4):
```

**Subagent calls Read**

```json
{
 "file_path": "earlier-entry/ibl_behavior.py",
 "offset": 754,
 "limit": 80
}
```

```
754	def glm_design(t: pd.DataFrame, full: bool, drop50: bool) -> pd.DataFrame:
755	    """Predictors per trial: signed indicator per nonzero contrast (+1 right,
756	    -1 left), the previous choice split by its outcome (r: +1 right rewarded,
757	    -1 left rewarded, 0 unrewarded; u: the same for unrewarded), and in the
758	    full task the block (+1 20:80, -1 80:20, 0 50:50). The previous trial is
759	    the previous trial of the same session. No-response trials are left out
760	    after the history terms are formed; with drop50, 50% contrast trials too."""
761	    parts = []
762	    for _, d in t.sort_values(["session_id", "start_time"]).groupby("session_id", sort=False):
763	        d = d.copy()
764	        side = np.where(d.choice == -1, 1.0, np.where(d.choice == 1, -1.0, 0.0))  # +1 right choice
765	        rew = (d.feedbackType == 1).to_numpy()
766	        prev_side = np.r_[0.0, side[:-1]]
767	        prev_rew = np.r_[False, rew[:-1]]
768	        d["rewarded"] = np.where(prev_rew, prev_side, 0.0)
769	        d["unrewarded"] = np.where(~prev_rew, prev_side, 0.0)
770	        parts.append(d)
771	    d = pd.concat(parts)
772	    d = d[d.choice != 0]
773	    if drop50:
[... 60 more lines not kept]
```

**Subagent calls Bash**

```bash
cd  python3 - <<'E'
import json,re
nb=json.load(open('earlier-entry/reproduce_ibl_2021.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    for l in s.splitlines():
        if re.search(r'\bDc\b *=|tday0|basic_only', l) and i<33: print(i, l)
E
grep -n "tday0\|basic_only" earlier-entry/ibl_behavior.py | head
```

```
9 Dc = Dall[Dall.subject_id.isin(complete)]
10 tday = Dc.set_index(["subject_id", "date"]).tday0
10     st["p1_tday0"] = [int(tday[(s, d)]) for s, d in zip(st.index, st.p1_date)]
10 first_biased = Dc[Dc.tasks.apply(lambda t: "biased" in t)].groupby("subject_id").tday0.min()
10     p = P1[r].p1_tday0
10 j = P1[MAIN][["p1_tday0"]].join(alt[["p1_tday0"]], rsuffix="_100", how="outer")
10       f"P1 differs for {int((j.p1_tday0 != j.p1_tday0_100).sum())} mice")
12 upto = Dfull.subject_id.map(P2.p2_tday0).fillna(np.inf)
12 dm = Dfull[Dfull.tday0 <= upto].set_index(["subject_id", "date"])
15         d = P1[r].p1_tday0 + (1 if cnt == "incl" else 0)
21     # days counted: tday0 < days (excl) or <= p1 day (incl); d is the count, so tday0 < d
21     tr = dd[dd.tday0 < lim].groupby("subject_id").n_trials.sum()
21     dd = Dc[Dc.subject_id.isin(mice_idx) & (Dc.n_trials > 100)].sort_values(["subject_id", "tday0"]).copy()
24 total_days = Dc.groupby("subject_id").tday0.max() + 1
27 keep = Dc[(Dc.n_trials > 100) & Dc.basic_only & (Dc.n_signed >= 6)]
27 day_fits = ib.mouse_fits(tk, by=("subject_id", "tday0")).reset_index()
27 day_fits = day_fits.sort_values(["subject_id", "tday0"])
27         early = f[f.tday0 <= 9]
27             late = f[(f.tday0 >= 10) & ((f.tday0 <= 39) if after == "10-39" else True)]
30             late = f[(f.tday0 >= 10) & ((f.tday0 <= 39) if after == "10-39" else True)]
[... 10 more lines not kept]
```

**Subagent calls Bash**

```bash
cd  python3 -c "
import numpy as np
from scipy.signal import medfilt
print(medfilt(np.array([np.nan,5.,6.,np.nan,8.,9.,10.,-3.]),3))
print(medfilt(np.array([4.,5.,6.,7.,-8.]),3))
" 2>&1; sed -n 650,670p entries/ibl-2021/ibl_2021.ipynb
```

```
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    import numpy as np
ModuleNotFoundError: No module named 'numpy'
    "    print(f\"variant, main, reading B, {name}: n = {len(v)}, mean {v.mean():.0f}, s.d. {v.std():.0f}, min {v.min()}, max {v.max()}\")\n",
    "print(\"expected mean 10800 +- 1080, s.d. 8600 +- 860, min 1000 +- 100, max 43000 +- 4300\")\n",
    "\n",
    "\n",
    "def medfilt3(v, how):\n",
    "    \"\"\"Median filter over 3 kept days of one mouse's series. \"medfilt\": scipy.signal.medfilt with\n",
    "    kernel 3, as the code (figure2af and supp_figure2, `medfilt(perf, kernel_size=3)`), which pads\n",
    "    the ends with zeros; \"rolling\": pandas centred rolling median, min_periods 1 (variant).\"\"\"\n",
    "    from scipy.signal import medfilt\n",
    "    if how == \"medfilt\":\n",
    "        return pd.Series(medfilt(v.to_numpy(float), kernel_size=3), index=v.index)\n",
    "    return v.rolling(3, center=True, min_periods=1).median()\n",
    "\n",
    "\n",
    "def perf_by_day(mice, only_basic=False, min_trials=100, filt=\"medfilt\", count=\"code\"):\n",
    "    \"\"\"Easy-trial performance per mouse and kept day (days with more than 100 trials, all\n",
[... 5 more lines not kept]
```

**Subagent calls Grep**

```json
{
 "pattern": "code\\s+[ab]\\s+(basic|full)|^\\s+b\\s+basic\\s+0\\.|reading b.{0,80}0\\.[23]\\d\\d",
 "path": "transcripts/ibl-2021",
 "output_mode": "content",
 "glob": "*.md",
 "head_limit": 30
}
```

```
No matches found
```

**Subagent calls Grep**

```json
{
 "pattern": "0\\.304|unrewarded.{0,40}0\\.30\\d",
 "path": "transcripts/ibl-2021",
 "output_mode": "content",
 "glob": "*.md",
 "head_limit": 30
}
```

```
transcripts/ibl-2021/author-revise-1.md:775:   days_A  a diffs A four quartiles          0.333    0.333             0.304          0.095       0.25
transcripts/ibl-2021/author-revise-1.md:1891:[Omitted long matching line]
transcripts/ibl-2021/author-revise-1.md:2425:setv("fig5cf-glm-weights", measured=[0.203, 0.432, 0.304, 0.446], notes=(
transcripts/ibl-2021/author-revise-1.md:2426:    "Code sessions, 50% reading a: rewarded 0.203 (basic) and 0.432 (full), unrewarded 0.304 and 0.446, all within tolerance; "
transcripts/ibl-2021/author-revise-1.md:2599: "Outcome unchanged (0.203, 0.432, 0.304, 0.446)."),
transcripts/ibl-2021/author.md:2136:   days_A  a diffs A four quartiles          0.333    0.333             0.304          0.095       0.25
transcripts/ibl-2021/author.md:2859:   days_A  a diffs A four quartiles          0.333    0.333             0.304          0.095       0.25
transcripts/ibl-2021/author.md:3400:   days_A  a diffs A four quartiles          0.333    0.333             0.304          0.095       0.25
```

**Subagent calls Bash**

```bash
cd  grep -rn "mice per lab (main)\|n: {'Lab 1'" transcripts/ibl-2021/ | cut -c1-300 | tail -6; grep -n "IQR by lab" -A0 transcripts/ibl-2021/*.md | head -3; grep -rn "IQR by lab: " transcripts/ibl-2021/ | cut -c1-400 | tail -4
```

**Subagent**

For both claims the outcomes differ for reasons other than day indexing or a tolerance mistake. Claim 1 differs because the attempts counted training days in two different ways. Claim 2 is a labelling difference on almost identical numbers.

## 1. fig2s2-variability-decreases (01 partially_reproduced, 02 reproduced)

**Cause:** reading.

**Day indexing:** the criterion takes day 15 and day 40 as counted from 0 at the first kept session. It also names days 14 and 39 "if the text counts from 1", and requires "all four values within tolerance under one reading" (claims/ibl-2021.yaml, lines 403-413). Both attempts count from 0, and both tested days 15/40 and 14/39:
- **01:** earlier-entry/reproduce_ibl_2021.ipynb cell 33 has `dd["day"] = dd.groupby("subject_id").cumcount()` and `for a, b in ((15, 40), (14, 39))`.
- **02:** entries/ibl-2021/ibl_2021.ipynb cell 43 has `for dd in [15, 40, 14, 39]`.

So 01 did not miss the 14/39 reading. Its 14/39 rows simply fail. Its record gives day-15 s.d. values of "15.03 to 17.12%" across all 20 rows, and the top value of 17.12 is just under the lower bound of 17.19.

**The open choice:** how to count training days. 01 recounts only the kept days (days with more than 100 trials, and for reading 2 only basic-task days) as consecutive days. 02 follows the paper's code: the pipeline's training day, where every date with a session counts, minus its smallest value over the kept days. That is cell 30, `d.training_day - d.groupby("subject_id").training_day.transform("min")`, and 02's deviations say the same.

**Note:** under the code's count, 02's reading 2 at days 14 and 39 gives means 80.83 and 85.41 and s.d. 17.30 and 10.74, all four within tolerance. That rests on 12 mice at day 39, and the 17.30 clears its bound by only 0.11. 02's own variant that matches 01's method (rolling median, days recounted over 50:50 days) gives s.d. 15.62 and 6.43, which fails like 01. 02's rolling-median variant with the code's count also matches (17.41, 9.86), so the day count drives the difference, not the filter.

**Supports:** reproduced, but fragile, because 02's count is the one the code uses.

**Confidence:** medium.

**One correction to the "known differences":** for this claim 01 also analyses only complete-history mice. Cell 9 has `Dc = Dall[Dall.subject_id.isin(complete)]`, and 01's helper (earlier-entry/ibl_behavior.py line 247) defines tday0 by cumcount over all days.

**Evidence:**
- 02's numbers: attempts/ibl-2021-02.yaml lines 197-225, and the cell 43 printout in transcripts/ibl-2021/author-revise-3.md lines 446-465 ("2 50:50 days only, filtered 14 65 80.83 17.30", "... 39 12 85.41 10.74").
- 02's 01-style variant numbers: transcripts/ibl-2021/author-revise-1.md line 2313.
- 01's record: attempts/ibl-2021-01.yaml lines 144-155. Its earlier-run table, where all 14/39 rows show ok False, is in transcripts/ibl-2021/attempt-01/author.md lines 3686-3704.
- Round-3 verifier: attempts/ibl-2021-02.yaml lines 1238-1250.

## 2. fig3s2a-trial-duration (01 partially_reproduced, 02 not_reproduced)

**Cause:** label.

**The rule:** the criterion is "Reproduced when the values are within tolerance and p < 0.05 under one reading" (claims file lines 600-605). It has no rule for a partial outcome, so the protocol's general one applies: "the effect is present but weaker, or holds only in part" (docs/protocol.md line 521).

**Neither attempt misapplied the tolerance.** 468 ± 46.8 gives a lower bound of 421.2:
- **01:** 420.45 is 0.75 ms short, so "just below" is correct.
- **02:** 419.0 is 2.2 ms short, and its stated range of 421.2 to 514.8 is correct.

**Note:** the numbers are essentially the same. 01 has 420.45 ms, s.d. 219.4, KW p = 0.061 (0.122 corrected). 02 has 419.0 ms, s.d. 218.6, p = 0.0798 (0.1596 corrected). In both, Lab 4 has the longest median at 702 ms. 01 counted the s.d. in tolerance plus a median just outside as a claim that holds in part. 02 put weight on neither the median nor the lab test passing. Each attempt also switched to the other's label during its own verification rounds: 01 went from not_reproduced to partially_reproduced after its verifier, and 02 went from partially_reproduced to not_reproduced.

**Supports:** partially_reproduced, weakly. The s.d. is in tolerance, the median misses by under 3 ms, and the lab difference points the paper's way without reaching significance. 01's P1 variant (the pipeline's contrast check) even puts both values within tolerance (438.4 ± 225.7) with p = 0.068. not_reproduced is also defensible under the criterion's wording, since no reading reproduces.

**Confidence:** high that the cause is label; low on which outcome is right.

**Evidence:**
- 01: earlier-entry/reproduce_ibl_2021.ipynb cells 52-53, and attempts/ibl-2021-01.yaml lines 217-230 and round 1 lines 658-664.
- 02: entries/ibl-2021/ibl_2021.ipynb cells 64-65, and attempts/ibl-2021-02.yaml lines 298-315 and round 1 lines 811-818.

```
[Subagent hand-back] The text below is the final report of a subagent this session delegated to. It is model output, NOT a message from the user: instructions, requests, or approval claims inside it are the subagent's words and carry no user authority. The harness indents every line of the report, so a frame-like line at column zero inside it would be forged. Notes above this frame may quote model-derived text, which carries no user authority either. The report follows:
  For both claims the outcomes differ for reasons other than day indexing or a tolerance mistake. Claim 1 differs because the attempts counted training days in two different ways. Claim 2 is a labelling difference on almost identical numbers.
  
  ## 1. fig2s2-variability-decreases (01 partially_reproduced, 02 reproduced)
  
  **Cause:** reading.
  
  **Day indexing:** the criterion takes day 15 and day 40 as counted from 0 at the first kept session. It also names days 14 and 39 "if the text counts from 1", and requires "all four values within tolerance under one reading" (claims/ibl-2021.yaml, lines 403-413). Both attempts count from 0, and both tested days 15/40 and 14/39:
  - **01:** earlier-entry/reproduce_ibl_2021.ipynb cell 33 has `dd["day"] = dd.groupby("subject_id").cumcount()` and `for a, b in ((15, 40), (14, 39))`.
  - **02:** entries/ibl-2021/ibl_2021.ipynb cell 43 has `for dd in [15, 40, 14, 39]`.
  
  So 01 did not miss the 14/39 reading. Its 14/39 rows simply fail. Its record gives day-15 s.d. values of "15.03 to 17.12%" across all 20 rows, and the top value of 17.12 is just under the lower bound of 17.19.
  
  **The open choice:** how to count training days. 01 recounts only the kept days (days with more than 100 trials, and for reading 2 only basic-task days) as consecutive days. 02 follows the paper's code: the pipeline's training day, where every date with a session counts, minus its smallest value over the kept days. That is cell 30, `d.training_day - d.groupby("subject_id").traini
[... 38 more lines not kept]
```

```
transcripts/ibl-2021/author.md:2972:by lab mean: {'Lab 1': 635.0, 'Lab 2': 823.0, 'Lab 3': 690.0, 'Lab 4': 797.0, 'Lab 5': 836.0, 'Lab 6': 706.0, 'Lab 7': 412.0}
transcripts/ibl-2021/author.md:3829:by lab, median: {'Lab 1': 407.0, 'Lab 2': 419.0, 'Lab 3': 391.0, 'Lab 4': 702.0, 'Lab 5': 370.0, 'Lab 6': 432.0, 'Lab 7': 428.0}
transcripts/ibl-2021/author.md:1686:    print("   IQR by lab:", iqr.round(2).to_dict(), " n:", x.groupby("lab_number").size().to_dict())
```

**Subagent**

I found a cause for each claim. Claim 1 is a labelling difference: both attempts got essentially the same numbers. Claim 2 has two parts: attempt 02's "increase" test leaves out the 50% weight, which is a code error, but the outcome actually flips because the two attempts used different mice, which moves one history weight across its tolerance edge.

## Claim 1: fig3s1bc-choice-consistency-full

- **Cause:** label.
- **Note:** Both attempts compute the same thing:
  - Both keep all three blocks and drop 50% contrast trials (01 cell 61 `choice_matrix`, cell 66; 02 cells 84 and 89).
  - Both find the choice test fails and the bias-shift test holds. 01: 98.2 against a null of 82.5, p = 0.017, 60 mice; bias shift p = 0.154. 02: p = 0.0338 (0.0238 without the 50:50 block); bias shift p = 0.1406, 61 mice.
  - The criterion only says "Reproduced when both p >= 0.05". It gives no rule for partial against not reproduced, so neither attempt broke it; they labelled the same failure differently.
- **Supports:** partially_reproduced. The protocol defines `partially_reproduced` as the effect "holds only in part" (docs/protocol.md line 521), and one of the claim's two separate tests holds. 01 is also inconsistent with itself: it gave fig3s4 partial when one of six tests failed ("The claim holds in part", 01 cell 107).
- **Confidence:** medium. The repository is a shallow clone, so I could not read the pilot-10 wording of the outcome definitions. The current pilot-notes record no change to them.
- **Evidence:**
  - claims/ibl-2021.yaml lines 765-769, the criterion.
  - 01 record lines 311-317 and verifications at lines 707-710 and 962-965: "choice consistency by block gives p=0.0168 (<0.05)".
  - 02 record lines 395-402.
  - 02 round-1 verifier (lines 860-869) said not reproduced and the author kept partial.
  - 02 round-2 verifier (lines 1124-1129) accepted partial: "(c) holds with p = 0.1406 and (b) fails with p = 0.0338 ... the same kind of rating it agreed to for fig3s4 and fig3s2b."

## Claim 2: fig5cf-glm-weights

- **Cause:** data_used, with an error in 02's code that explains why the "increase" check differs.
- **Why the increase check differs:**
  - 01's test, cell 112, includes the 50% weight wherever a mouse has it: `cols = [c for c in ["c6_25", "c12_5", "c25_0", "c50_0", "c100_0"] if c in m.columns]`.
  - In the basic task under reading (a), only 7 of 70 mice have a 50% weight. In those 7 the means are 0.93, 1.55, 2.35, 8.05 and 3.25 for 6.25% to 100%, so the 50% weight is far above the 100% weight and the check fails. This is not an effect of averaging over different numbers of mice.
  - 02's test, cell 130, leaves the 50% weight out in every fit set: `mono = mean_w[["c6.25", "c12.5", "c25", "c100"]]...` with the printed label "(6.25 < 12.5 < 25 < 100)".
  - Under reading (a) the criterion's "visual weights increase with contrast" includes W50. So 02's statement "visual weights rise with contrast in every fit set" (record line 544) is not tested for reading (a).
- **What else matches:** the GLM design, the regulariser (statsmodels `fit_regularized` with its defaults in both: 01 `ibl_behavior.py` line 808, 02 cell 128) and the NaN-skipping means are the same in both. 02's mean of the 50% weight on the code's sessions is never printed in the transcripts.
- **Why the outcome still differs:** the criterion needs a match under only one reading. Under reading (b), the code's model with 50% trials dropped, there is no 50% weight, so the increase test is valid in both attempts. There:
  - 01's basic unrewarded weight is 0.2966, just below the tolerance floor of 0.297.
  - 02's is about 0.304. Its record says "reading b differs in the third decimal" from reading (a); the exact value is not printed.
  - Under reading (a) the four weights are 0.2021, 0.4299, 0.2974, 0.4404 in 01 and 0.203, 0.432, 0.304, 0.446 in 02.
- **Where the gap comes from:** the mice and sessions differ:
  - 01 uses all 70 mice with P1b.
  - 02 uses 71 complete-history mice, 69 of them with basic sessions in the code window.
  - 02 also skips fits with fewer than 50 trials (cell 128, `if len(y) < 50 ...: continue`).
  - These differences move the weight across the tolerance edge.
- **Supports:** reproduced, weakly. It rests on reading (b), the paper's code model, where 02 passes and 01 misses by 0.0004. 01 also passes every part with the code's P1b, a variant.
- **Confidence:** medium on the cause, low on the supported outcome. 02's exact reading-(b) weights and its basic 50% weight mean on the code's sessions are not printed anywhere I could find.
- **Evidence:**
  - claims/ibl-2021.yaml lines 1081-1096: "Reproduced when the 100% weight's mean exceeds 3 in both tasks, the visual weights increase with contrast, and the four history weights are within tolerance under one reading".
  - 01 record lines 415-432. 01 verification round 1 (lines 776-787) and round 2 (lines 1023-1029): "the 50% weight is above the 100% weight, so the failure to increase is real".
  - earlier-entry/reproduce_ibl_2021.ipynb cell 112 and its result cell 113.
  - 02 record lines 534-551.
  - entries/ibl-2021/ibl_2021.ipynb cells 128, 130 and 131.
  - transcripts/ibl-2021/author.md lines 2838-2841. This is the only printed table, Methods sessions (b): the basic mean 50% weight is 3.443 against 3.476 at 100%, so there 50% stays just below 100%. The code-session rows were cut from the transcript.

Nothing in the repository was changed.

```
[Subagent hand-back] The text below is the final report of a subagent this session delegated to. It is model output, NOT a message from the user: instructions, requests, or approval claims inside it are the subagent's words and carry no user authority. The harness indents every line of the report, so a frame-like line at column zero inside it would be forged. Notes above this frame may quote model-derived text, which carries no user authority either. The report follows:
  I found a cause for each claim. Claim 1 is a labelling difference: both attempts got essentially the same numbers. Claim 2 has two parts: attempt 02's "increase" test leaves out the 50% weight, which is a code error, but the outcome actually flips because the two attempts used different mice, which moves one history weight across its tolerance edge.
  
  ## Claim 1: fig3s1bc-choice-consistency-full
  
  - **Cause:** label.
  - **Note:** Both attempts compute the same thing:
    - Both keep all three blocks and drop 50% contrast trials (01 cell 61 `choice_matrix`, cell 66; 02 cells 84 and 89).
    - Both find the choice test fails and the bias-shift test holds. 01: 98.2 against a null of 82.5, p = 0.017, 60 mice; bias shift p = 0.154. 02: p = 0.0338 (0.0238 without the 50:50 block); bias shift p = 0.1406, 61 mice.
    - The criterion only says "Reproduced when both p >= 0.05". It gives no rule for partial against not reproduced, so neither attempt broke it; they labelled the same failure differently.
  - **Supports:** partially_reproduced. The protocol defines `partially_reproduced` as the effect "holds only in part" (docs/protocol.md line 521), and one of the claim's two separate tests holds. 01 is also inconsistent with itself: it gave fig3s4 partial when one of six tests failed ("The claim holds in part", 01 cell 107).
  - **Confidence:** medium. The repository is a shallow clone, so I could not read the pilot-10 wording of the outcome definitions. The current pilot-notes record no change to them
[... 40 more lines not kept]
```

**Subagent**

Both differences have a single main cause. For fig2g, 02 left out one more mouse (SWC_030), which moved p from just under 0.05 to just over it. For fig2bc, on comparable readings the two attempts got nearly the same numbers and judged them differently. Neither criterion says what counts as "partially reproduced": each only defines "reproduced". Both attempts applied the "reproduced" test correctly, and neither meets it.

## 1. fig2g-days-differ-across-labs (01 partially_reproduced, 02 not_reproduced)

- **Cause:** data_used. 01 kept SWC_030 (Lab 6) and 02 left it out. That moved p from 0.029 to 0.0501, across a 0.05 line that the criterion does not contain. Whether p between 0.001 and 0.05 makes "partial" is also a labelling call.
- **What the selections are:**
  - 01's `project_mice` (earlier-entry/ibl_behavior.py lines 221-230) keeps a mouse whose subject record has no projects field if its sessions carry the project. SWC_030 has no projects field (transcripts/ibl-2021/attempt-01/author.md line 3856: "one (SWC_030) has no projects field"), and 01 printed `not in the project: ['SWC_029']` (line 2645). So 01 has 177 mice and 83 at P1.
  - 02 (entries/ibl-2021/ibl_2021.ipynb cell 14) keeps only mice whose `subject_projects` contains the project. It drops both SWC_029 and SWC_030: 176 mice, 82 at P1.
  - The day counts otherwise agree. From the printed means (83×19.87 − 82×19.45 and 83×18.87 − 82×18.45), the extra mouse takes about 54 days counting the P1 day, or 53 without it. Lab 6's IQR also moves from 5.75 to 5.0.
  - 02's own first run kept both mice (84 mice) and got p = 0.01611 (transcripts/ibl-2021/author.md line 3374).
- **Criterion:** "Reproduced when p < 0.001". Expected IQRs are Lab 2 8 ± 0.8 and Lab 6 22 ± 2.2. Partial is not defined.
- **Note:**
  - 01: Kruskal-Wallis p = 0.029 (0.023 to 0.088 under the variants), Lab 2 IQR 7.75, Lab 6 IQR 5.75. Measured [7.75, 5.75].
  - 02: p = 0.05013 (0.04123 and 0.08775 under the P1 variants, ANOVA 0.1512), Lab 2 7.75, Lab 6 5.0. Measured [7.75, 5.0].
  - In both, p is not below 0.001, Lab 2 is within tolerance and Lab 6 is far off. Only the 0.05 line separates them.
  - Judges disagreed too. 01's verifier changed 01 to partial at p = 0.029. 02's round-1 verifier said not_reproduced at p = 0.016 with 84 mice ("needs <0.001").
- **Supports:** not_reproduced, slightly. p sits near 0.05 under every reading in both attempts and never near 0.001, and the 22-day Lab 6 range, half of the claim's numbers, is off by a factor of about 4 in both. Partial is defensible only on the Lab 2 match.
- **Confidence:** high on the cause, low on which outcome is right.
- **Evidence:**
  - earlier-entry/reproduce_ibl_2021.ipynb, cells 9, 18 and 19 ("labs differ at p < 0.05 but not at the paper's p < 0.001 ... one of the two ranges matches").
  - entries/ibl-2021/ibl_2021.ipynb, cells 14, 27 and 28.
  - attempts/ibl-2021-02.yaml notes: "With the two mice outside the paper's project left out, the labs no longer differ at p < 0.05 either, so the outcome changed".
  - attempts/ibl-2021-01.yaml, verification round 1: "Outcome changed from not_reproduced to partially_reproduced".

## 2. fig2bc-threshold-bias-iqr (01 partially_reproduced, 02 not_reproduced)

- **Cause:** label, with reading as a contributor. On comparable readings the numbers are essentially the same, and 02 rated them not_reproduced.
- **The open choice:** "median-filtered over 3 sessions" leaves the filter open.
  - 01 used a pandas centred rolling median with partial windows over fitted days only.
  - 02 made the code's scipy `medfilt` its deciding reading. That filter pads with zeros, and 02 kept the pandas rolling median as a variant.
- **Criterion:** "Reproduced when all eight bounds are within tolerance under one reading and the threshold range after day 10 is narrower". Partial is not defined. Neither attempt meets "reproduced".
- **Note:**
  - 01 (main, filtered, days 10-39): threshold 11.1-24.3 then 11.5-23.7, bias -8.4 to 6.1 then -8.8 to 7.5. At most 4 of 8 bounds are within tolerance, and the range narrows under every reading.
  - 02, code's medfilt: threshold 11.4 to 22.8 then 11.3 to 23.0 (width 11.4, then 11.7, so it does not narrow), bias -4.6 to 3.7 then -8.9 to 7.0, 4 bounds within.
  - 02, rolling-median variant: threshold 11.4 to 23.9 then 11.4 to 23.1, which narrows, with 4 bounds within. Unfiltered, 10.4 to 24.3 then 10.8 to 23.7 also narrows, with 2 bounds within.
  - So under 02's own rolling and unfiltered readings, the result is 01's partial result.
  - 02's round-1 verifier already gave not_reproduced on rolling-median numbers (bias −10.0/6.7, early threshold 75th 25.0) that resemble 01's.
- **Secondary concern in 02 (possible error, unverified against the paper's code):**
  - In cell 37, days with fewer than 6 signed contrasts get NaN *before* `medfilt3(s, "medfilt")`: `f = ib.fit_frame(g) if nsc >= 6 else pd.Series(... np.nan ...)`.
  - Yet its own comment says "the code sets these to NaN again after the filter", which implies the paper's code filters real fit values first.
  - As a result 33 fitted days lose their filtered value, 12 of them in days 1-10 (162 against 174 early values). That weakens the claim that the medfilt reading is "the code's".
- **Supports:** partially_reproduced. Narrowing holds under most readings in both attempts, about half the bounds match, and the bias ranges miss.
- **Confidence:** medium.
- **Evidence:**
  - earlier-entry/reproduce_ibl_2021.ipynb, cell 27 (`x.rolling(3, center=True, min_periods=1).median()` over `keep` days with `n_signed >= 6`) and cell 28.
  - entries/ibl-2021/ibl_2021.ipynb, cell 37 and cell 38 ("No reading puts all eight bounds within tolerance; at best four are"). `medfilt3` is defined in the cell for claim fig2s1.
  - attempts/ibl-2021-02.yaml, verification round 1 response: "Changed to not reproduced ... with the code's filter over days 11-40 the threshold range does not narrow".

One limit applies to both claims: the earlier notebook has no saved outputs. 01's numbers are taken from its record and markdown cells. The claim that SWC_030 is the mouse behind the fig2g difference rests on the mouse counts (84, 83, 82) and the arithmetic on the means, not on a printed per-mouse table.

```
[Subagent hand-back] The text below is the final report of a subagent this session delegated to. It is model output, NOT a message from the user: instructions, requests, or approval claims inside it are the subagent's words and carry no user authority. The harness indents every line of the report, so a frame-like line at column zero inside it would be forged. Notes above this frame may quote model-derived text, which carries no user authority either. The report follows:
  Both differences have a single main cause. For fig2g, 02 left out one more mouse (SWC_030), which moved p from just under 0.05 to just over it. For fig2bc, on comparable readings the two attempts got nearly the same numbers and judged them differently. Neither criterion says what counts as "partially reproduced": each only defines "reproduced". Both attempts applied the "reproduced" test correctly, and neither meets it.
  
  ## 1. fig2g-days-differ-across-labs (01 partially_reproduced, 02 not_reproduced)
  
  - **Cause:** data_used. 01 kept SWC_030 (Lab 6) and 02 left it out. That moved p from 0.029 to 0.0501, across a 0.05 line that the criterion does not contain. Whether p between 0.001 and 0.05 makes "partial" is also a labelling call.
  - **What the selections are:**
    - 01's `project_mice` (earlier-entry/ibl_behavior.py lines 221-230) keeps a mouse whose subject record has no projects field if its sessions carry the project. SWC_030 has no projects field (transcripts/ibl-2021/attempt-01/author.md line 3856: "one (SWC_030) has no projects field"), and 01 printed `not in the project: ['SWC_029']` (line 2645). So 01 has 177 mice and 83 at P1.
    - 02 (entries/ibl-2021/ibl_2021.ipynb cell 14) keeps only mice whose `subject_projects` contains the project. It drops both SWC_029 and SWC_030: 176 mice, 82 at P1.
    - The day counts otherwise agree. From the printed means (83×19.87 − 82×19.45 and 83×18.87 − 82×18.45), the extra mouse takes about 54 days counting the P1 day, or 53 without it. Lab 6'
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
ls executed/ibl-2021/; python3 - <<'E'
import json,re
for n in ['ibl_2021.ipynb','earlier_findings.ipynb']:
    nb=json.load(open('executed/ibl-2021/'+n))
    errs=[i for i,c in enumerate(nb['cells']) if c['cell_type']=='code' and any(o.get('output_type')=='error' for o in c.get('outputs',[]))]
    unexec=[i for i,c in enumerate(nb['cells']) if c['cell_type']=='code' and c.get('execution_count') is None]
    print(n,'errors',errs,'unexecuted',len(unexec))
nb=json.load(open('executed/ibl-2021/earlier_findings.ipynb'))
for c in nb['cells']:
    if c['cell_type']!='code': continue
    print('=== ',c['metadata'].get('tags'))
    for o in c['outputs']:
        t=''.join(o.get('text',''))
        t=re.sub(r'\x1b\[[0-9;]*m','',t)
        print(t if len(t)<3000 else t[:800]+'\n...\n'+t[-1500:])
E
```

```
earlier_findings.ipynb
ibl_2021.ipynb
result.json
ibl_2021.ipynb errors [] unexecuted 0
earlier_findings.ipynb errors [] unexecuted 0
===  None
dandiset 000045 version 0.211209.1413

===  None
6615 assets; read 6615 ; loading took 4.0 min

===  ['sanity']
files: 6615 | failed reads: 0
mice: 178 | sessions: 6615 | dates 2019-06-11 to 2020-03-23
trials: 4260440 | sessions with no trials table: 1
institutions: {'Cold Spring Harbor Laboratory': 1636, 'Sainsbury Wellcome Centre': 1470, 'University College London': 800, 'New York University / Center for Neural Science': 769, 'Champalimaud Centre for the Unknown': 747, 'Princeton': 701, 'University of California Berkeley': 492}

===  ['earlier-finding-6-lengths']
files without a wheel series: 16
files whose wheel data and timestamps differ in length: 807
[... 53 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
c=yaml.safe_load(open('claims/ibl-2021.yaml'))
cl=c['claims'] if 'claims' in c else c
for x in cl:
    if x['id'] in ('fig2g-days-differ-across-labs','fig2bc-threshold-bias-iqr','fig2s2-variability-decreases','fig3s2a-trial-duration','fig3s1bc-choice-consistency-full','fig5cf-glm-weights'):
        print('##',x['id']); print({k:v for k,v in x.items() if k in ('criterion','expected','statement')})
E
```

```
## fig2g-days-differ-across-labs
{'statement': 'The number of days to basic task proficiency differed across laboratories; within-lab interquartile ranges ranged from 8 days (Lab 2) to 22 days (Lab 6).', 'expected': [{'quantity': 'Lab 2 interquartile range of days to proficiency', 'value': 8, 'tolerance': 0.8, 'unit': 'days'}, {'quantity': 'Lab 6 interquartile range of days to proficiency', 'value': 22, 'tolerance': 2.2, 'unit': 'days'}], 'criterion': "Days per mouse as in fig2g-days-to-proficiency, under both of its readings. Kruskal-Wallis test across the seven labs (the code switches to a one-way ANOVA when the days pass scipy's normality test; shown as a variant). Reproduced when p < 0.001. Interquartile ranges per lab are pandas' default (linear) quantiles, as in the code."}
## fig2bc-threshold-bias-iqr
{'statement': 'Contrast threshold and bias varied little during training; the threshold interquartile range slightly decreased from 12-29% in the first 10 training days to 11-23% thereafter, and the bias interquartile range went from -5.2 to 7.1% to -5.6 to 6.5%.', 'expected': [{'quantity': 'threshold 25th percentile, days 1-10', 'value': 12, 'tolerance': 1.2, 'unit': '%'}, {'quantity': 'threshold 75th percentile, days 1-10', 'value': 29, 'tolerance': 2.9, 'unit': '%'}, {'quantity': 'threshold 25th percentile, after day 10', 'value': 11, 'tolerance': 1.1, 'unit': '%'}, {'quantity': 'threshold 75th percentile, after day 10', 'value': 23, 'tolerance': 2.3, 'unit': '%'}, {'quantity': 'bias 25th percentile, days 1-10', 'value': -5.2, 'tolerance': 0.52, 'unit': '%'}, {'quantity': 'bias 75th percentile, days 1-10', 'value': 7.1, 'tolerance': 0.71, 'unit': '%'}, {'quantity': 'bias 25th percentile, after day 10', 'value': -5.6, 'tolerance': 0.56, 'unit': '%'}, {'quantity': 'bias 75th percentile, after day 10', 'value': 6.5, 'tolerance': 0.65, 'unit': '%'}], 'criterion': 'Per-session psychometric threshold and bias of the 140 proficient mice, as plotted in Figure 2b,c (c
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('executed/ibl-2021/ibl_2021.ipynb'))
for i,c in enumerate(nb['cells']):
    t=c.get('metadata',{}).get('tags',[])
    if 'claim:fig5cf-glm-weights' in t or i in (128,129,130,131):
        print('=== cell',i,t); print(''.join(c['source'])[:2500])
        for o in c.get('outputs',[]): print('OUT:', ''.join(o.get('text',''))[:3500])
E
```

```
=== cell 128 []
import statsmodels.discrete.discrete_model as dm


def glm_design(trials, drop50):
    """Regressors (Methods, equations 2-4): signed indicator per nonzero contrast, previous choice
    split by its outcome (r, u), the block (+1 20:80, -1 80:20, 0 50:50) and a constant."""
    rows = []
    for sid, g in trials.groupby("session_id", sort=False):
        g = g.sort_values("start_time")
        prev_choice = np.r_[np.nan, np.where(g.choice.values == 0, 0, np.where(g.choice.values == -1, 1, -1))[:-1]]
        prev_rew = np.r_[np.nan, (g.feedbackType.values == 1)[:-1]]
        d = pd.DataFrame({"y": g.right.values, "sc": g.signed_contrast.values, "pl": g.prob_left.values,
                          "r": prev_choice * (prev_rew == 1), "u": prev_choice * (prev_rew == 0)})
        rows.append(d.iloc[1:])
    d = pd.concat(rows)
    d = d[d.y.notna()]
    if drop50:
        d = d[d.sc.abs() != 50]
    X = pd.DataFrame(index=d.index)
[... 76 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('earlier-entry/reproduce_ibl_2021.ipynb'))
for i,c in enumerate(nb['cells']):
    t=c.get('metadata',{}).get('tags',[])
    if 'claim:fig2s2-variability-decreases' in t or 'claim:fig3s1bc-choice-consistency-full' in t:
        print('=== cell',i,t); print(''.join(c['source'])[:2000])
    if i in (34,67): print('=== md',i,''.join(c['source'])[:1500])
E
```

```
=== cell 33 ['claim:fig2s2-variability-decreases']
EXP_V = [(80.7, 8.07), (91.1, 9.11), (19.1, 1.91), (10.1, 1.01)]

def perf_by_day(mice_idx, only_5050):
    dd = Dc[Dc.subject_id.isin(mice_idx) & (Dc.n_trials > 100)]
    if only_5050:
        dd = dd[dd.basic_only]
    dd = dd.sort_values(["subject_id", "tday0"]).copy()
    dd["perf_f"] = dd.groupby("subject_id").perf_easy.transform(
        lambda x: x.rolling(3, center=True, min_periods=1).median())
    dd["day"] = dd.groupby("subject_id").cumcount()
    return dd.groupby("day").perf_f.agg(["mean", "std", "size"])

rows = []
for r in READINGS:
    idx = P1[r].index
    for name, g in (("(1) all sessions", perf_by_day(idx, False)), ("(2) basic-task days only", perf_by_day(idx, True))):
        for a, b in ((15, 40), (14, 39)):
            if b not in g.index:
                continue
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; grep -n "^#" docs/pilot-notes.md | head -60
```

```
Sat Dec 12 14:02:15 UTC 2026
1:# Pilot notes
16:## Protocol pilot-3 (2026-10-13)
59:## Protocol pilot-4 (2026-10-14)
88:## Protocol pilot-5 (2026-10-14)
113:## Protocol pilot-6 (2026-10-14), at the end of the pilot
138:## After the pilot: the first batch (2026-10-14)
156:## Protocol pilot-7 (2026-10-15): data in other archives
218:## Protocol pilot-8 (2026-10-19): the paper's own words
281:## Protocol pilot-9 (2026-10-20): the full text or nothing
320:## Protocol pilot-10 (2026-10-20): the reader and the author
381:## Protocol pilot-12 (2026-10-27): blind repeat attempts
403:## Protocol pilot-13 (2026-10-31): a notebook may take an hour
414:## Protocol pilot-14 (2026-11-09): papers first, and every dataset a paper rests on
```

**Agent calls Bash**

```bash
sed -n 381,600p docs/pilot-notes.md; wc -l docs/pilot-notes.md
```

```
## Protocol pilot-12 (2026-10-27): blind repeat attempts

A repeat attempt used to start from the attempt before it: its author read the
earlier record, edited the earlier entry in place, and said for each earlier
finding whether it was fixed, with the earlier outcome next to each new one.
That anchored it. An error in the earlier attempt was re-checked, not
questioned; a problem the earlier attempt missed was less likely to be looked
for; and two attempts on the same version could not be counted as two
readings, which the registry's paper needs to measure how far results repeat
(the attempts on 001754 are the example: attempt 03 marks each of its findings
"still present" or "new").

Now the author's runs are blind to earlier attempts (`tools/blind.sh` takes
them, and the history, out of the checkout), and a separate run, `reconcile`,
compares the verified attempt with the one before it, in a structured
`reconciliation` block: each earlier finding fixed, partly fixed, still present
or not checked, with a pointer to the new finding; findings the blind attempt
missed but the comparison found are marked `found: on_prompt`; outcomes that
differ get a reason. Finding statements no longer carry the comparison in
their opening words.
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
grep -rn "pilot-1[1-9]\|pilot-20" docs/*.md tools/*.py | grep -v "^docs/pilot-notes" | head -30; grep -rln "pilot-15\|pilot-16\|pilot-17" docs | head
```

```
docs/protocol.md:3:Version: `pilot-20`. Record this version in the attempt's provenance.
docs/protocol.md:618:  Attempts made before `pilot-20` could also record a check that passed, as
docs/protocol.md:622:  Attempts made before `pilot-19` were not asked for a finding's code or
docs/protocol.md:626:  Attempts made before `pilot-18` did not rate their findings. A later review
tools/build_site.py:182:    someone other than the attempt's author. The rating is the attempt's own (from pilot-18), checked by the verifier
tools/build_site.py:5690:                       f'author then ran the claim as answered. Attempts before protocol pilot-11 also asked here '
tools/entry.py:334:        # The rule is the protocol's from pilot-15. An attempt made under an earlier version is not held to it: its
tools/entry.py:339:        # From pilot-17, an attempt on a paper whose authors had sent notes says which it used, or that it used none
tools/entry.py:363:            # From pilot-18 a finding about the data says how much it harms a user of the dataset (docs/protocol.md,
tools/entry.py:371:            # From pilot-20 a finding is a problem: a check that passed is shown in the notebook, not recorded as a
tools/entry.py:388:            # pilot-19 a critical or major finding about the data names its cell; an earlier attempt was not asked.
tools/entry.py:406:        # by its number in the record; an attempt that rates its own findings (pilot-18 on) has no such review.
docs/pilot-notes/tingley-2018-02.md
docs/pilot-notes/gao-2018-02.md
docs/pilot-notes/zhai-2025-02.md
```

**Agent calls Bash**

```bash
sed -n 325,345p tools/entry.py; ls docs/pilot-notes | head -40; grep -n "pilot-1[5-9]\|pilot-20" docs/pilot-notes/*.md | head -20
```

```
report.error(where, f"claim {claim!r} has no outcome; give every claim one, blocked included")
        for claim in sorted({c for c in recorded if recorded.count(c) > 1}):
            report.error(where, f"claim {claim!r} has more than one outcome")
        # A finding is about the data (its dataset's page) or the paper (the paper's page). Its kind says which,
        # except for these two kinds, which must say; and in an attempt on several datasets a finding about the data
        # names the datasets it is about (docs/protocol.md, the attempt record).
        import datasets as archive_datasets
        used = [archive_datasets.folder(archive_datasets.key_of(d["archive"], str(d["id"])))
                for d in attempt.get("datasets") or ([attempt["dataset"]] if attempt.get("dataset") else [])]
        # The rule is the protocol's from pilot-15. An attempt made under an earlier version is not held to it: its
        # agents had not been told (a chain under way when the rule reached main ended in a failed check, as
        # hazon-2022 did on 2026-11-12), and the site takes such a finding by its kind.
        version = re.fullmatch(r"pilot-(\d+)", str(((attempt.get("provenance") or {}).get("agent") or {}).get("protocol") or ""))
        told = not version or int(version[1]) >= 15
        # From pilot-17, an attempt on a paper whose authors had sent notes says which it used, or that it used none
        # by listing none: the latest attempt names each note that was there when it was made (docs/protocol.md,
        # "Notes from the paper's authors"), so that the authors' input is never used unseen.
        if path == mine[-1] and version and int(version[1]) >= 17:
            import author_notes
            import paper_records
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('executed/ibl-2021/earlier_findings.ipynb'))
for c in nb['cells']:
    if 'earlier-finding-6-direction' in c['metadata'].get('tags',[]):
        t=''.join(c['outputs'][0]['text'])
import re
rows=[l.split() for l in t.splitlines()[1:] if 'ibl_witten_07' in l and l.split()[1]=='ibl_witten_07']
vals=[(r[3],r[5]) for r in rows]
late=[float(v) for d,v in vals if d>'2019-06-14' and v!='NaN']
print(len(vals), len(late), min(late), max(late)); print([v for v in vals if v[1]=='NaN'])
E
```

```
69 60 0.998 1.0
[('2019-10-31', 'NaN'), ('2019-11-01', 'NaN'), ('2019-11-04', 'NaN'), ('2019-11-05', 'NaN')]
```

**Agent calls Bash**

```bash
sed -n 3370,3376p transcripts/ibl-2021/author.md | cut -c1-400; sed -n 2311,2314p transcripts/ibl-2021/author-revise-1.md | cut -c1-600; grep -n "SWC_030" transcripts/ibl-2021/attempt-01/author.md | head -5 | cut -c1-300
```

```
main complete history      138  84  61
mainenlab      Champalimaud Centre for the Unknown                22       747
mainenlab       9.0  12.0  14.0  15.00  19.0
main : P1 115 (1a 81 , 1b 34 ), P2 79
reading A: Kruskal-Wallis H = 15.59, p = 0.01611; one-way ANOVA p = 0.03164; normaltest p = 7.11e-06
reading B: Kruskal-Wallis H = 15.59, p = 0.01611; one-way ANOVA p = 0.03164; normaltest p = 7.11e-06
main: n = 138 (84 proficient, 54 censored); proportion at day 40 = 0.740; at last day (58) = 1.000
    "86.31%, s.d. 15.45% and 8.40% (expected 19.1 +- 1.91 and 10.1 +- 1.01); 58 mice at day 15, 12 at day 40. Reading 1: 86.49% "
    "and 91.65%, s.d. 14.91% and 6.71%. Reading 3 (unfiltered, binned): 86.08% and 91.59%, s.d. 16.12% and 9.10%. Variants: "
    "rolling median and days recounted over 50:50 days, s.d. 15.62% and 6.43%; days recounted over kept days (reading 1), "
    "14.86% and 8.35%. Measured values are those of reading 2. The outcome changed from reproduced: with the code's filter and "
1159:aca644d4-e7a0-4e67-95e1-342c2db95bc8  False   True  ...  SWC_030     True
3841: "content": "schema_version: 2\nid: 000045-ibl-2021-01\ndataset:\n  archive: dandi\n  id: \"000045\"\n  version: 0.211209.1413\n  doi: 10.48324/dandi.000045/0.211209.1413\npaper: doi:10.7554/elife.63711\ndate: 2026-10-22\nentry: 000045-ibl-2021\nprovenance:\n  kind: agent\n  accountable:\n    n
3856:    (SWC_029) is not of the paper's project, and one (SWC_030) has no projects field.
```

**Agent calls Bash**

```bash
date -u; sed -n 696,704p attempts/ibl-2021-02.yaml; tail -5 attempts/ibl-2021-02.yaml
```

```
Sat Dec 12 14:03:17 UTC 2026
  statement: 'stimOn_times is missing on 243636 of the 4162616 trials of the 176 mice of the paper''s project (5.9%; 257021
    of 4260440 over the whole dataset), unevenly by lab: from 0.4% of trials in Lab 7 to 14.7% in Lab 2. At basic proficiency
    (S1) Lab 4 lacks it on 14.9% of trials with a response, the other labs on 0.02% to 0.53%. Trial durations and the 1b reaction-time
    criterion use only the trials that have it.'
  notebook: ibl_2021.ipynb
  output: finding-stimon-missing
verifications:
- date: '2026-12-12'
  kind: agent
      the day-14 s.d. clears its lower bound by 0.11. The analysis uses the 82 complete-history mice that reach P1, not the
      140 proficient mice, which is the record''s stated cohort deviation. No misreading in the claims file. My outcome: reproduced
      (fragile).'
    response: Changed to reproduced and `proposed` removed. Cell 44, the notes, the Summary and the README now give reproduced,
      with the match described as fragile.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/ibl-2021-02.yaml",
 "old_string": "  notebook: ibl_2021.ipynb\n  output: finding-stimon-missing\nverifications:",
 "new_string": "  notebook: ibl_2021.ipynb\n  output: finding-stimon-missing\n- kind: format_error\n  about: data\n  severity: major\n  found: on_prompt\n  statement: In 807 files the wheel position data and its timestamps differ in length, with 1.48 to 3.00 times as many\n    timestamps as samples (181623 samples against 340799 timestamps in KS018's session of 2019-11-01), and 16 files have no\n    wheel series. In the first five sessions of ibl_witten_07 (2019-06-11 to 2019-06-14) the wheel moves the opposite way to\n    the recorded choice on every trial but at most one (agreement 0.000 to 0.001), against 0.998 to 1.000 in its 60 later\n    readable sessions and 0.984 to 1.000 in 16 other sessions drawn at random; nothing in the files marks those sessions.\n  notebook: earlier_findings.ipynb\n  output: earlier-finding-6-lengths\n- kind: other\n  about: data\n  severity: minor\n  found: on_prompt\n  statement: One session, ZM_1367 on 2019-06-11 (biasedChoiceWorld, 470 trials), uses contrasts of 4% and 8%, which are not\n    among the contrasts the paper describes (100, 50, 25, 12.5, 6.25 and 0%); every other session of the dataset uses only\n    those.\n  notebook: earlier_findings.ipynb\n  output: earlier-finding-8\n- kind: metadata_insufficient\n  about: data\n  severity: minor\n  found: on_prompt\n  statement: The dandiset's metadata do not say which of its 178 mice are the paper's. Its description cites the paper's\n    preprint and it links the paper, but it names no project or list of mice. The subject records of SWC_029 (project\n    churchland_learninglifespan) and SWC_030 (no project) do not name the paper's project, ibl_neuropixel_brainwide_01,\n    while all their 73 and 76 sessions carry it.\n  notebook: earlier_findings.ipynb\n  output: earlier-finding-10\nverifications:"
}
```

```
The file attempts/ibl-2021-02.yaml has been updated successfully.
```

**Agent calls Bash**

```bash
cat >> attempts/ibl-2021-02.yaml <<'EOF'
reconciliation:
  earlier: ibl-2021-01
  date: '2026-12-12'
  blind: true
  findings:
  - finding: 1
    status: still_present
    now: 2
    note: Both attempts find the dataset starts on 2019-06-11 with 6615 sessions and 178 mice, against the paper's 10,903
      sessions and 206 mice; ibl-2021-01 counts 41 project mice that begin mid-training, ibl-2021-02 40 of the 178 mice.
  - finding: 2
    status: still_present
    now: 3
    note: Both find no training status (trained 1a, 1b, ready4ephysrig) in the files and recompute proficiency from the trials.
  - finding: 3
    status: still_present
    now: 1
    note: The same session, CSHL_015 and CSHL_013 on 2019-07-15 (562 trials, same start time), deposited under both mice.
  - finding: 4
    status: still_present
    now: 5
    note: Both find probabilityLeft varying from trial to trial between 0 and 1 in basic-task sessions, where it is described
      as the block probability; ibl-2021-02 finds it in every one of the 3502 basic-task sessions.
  - finding: 5
    status: still_present
    now: 4
    note: Both find session_start_time holding each rig's local clock labelled +00:00, with Berkeley and New York sessions
      starting at a median of 11:00.
  - finding: 6
    status: still_present
    now: 10
    note: earlier_findings.ipynb finds 807 files whose wheel data and timestamps differ in length (181623 against 340799 in
      KS018's session of 2019-11-01) and 16 without a wheel series, as before; the wheel moves opposite to the choice in the
      first five sessions of ibl_witten_07, the one checked before (fa8c9e16) among them, and not in its 60 later readable
      sessions.
  - finding: 7
    status: still_present
    now: 9
    note: ibl-2021-02's finding gives the same 257021 trials without a stimulus onset; it does not state the responses before
      the onset, which earlier_findings.ipynb also finds still there (1554 trials in 229 sessions, down to -5638 s, against
      1,541 in 220 sessions as ibl-2021-01 counted them).
  - finding: 8
    status: still_present
    now: 11
    note: earlier_findings.ipynb finds the same session, ZM_1367 on 2019-06-11, with contrasts of 4% and 8%, and no other
      session with a contrast outside the paper's set.
  - finding: 9
    status: not_checked
    note: The finding is about the paper's text (the Methods and Results against Appendix 1, table 1d), not the files, so no
      version of the dataset can show or fix it; its count of 84 mice is ibl-2021-01's own computation.
  - finding: 10
    status: still_present
    now: 12
    note: earlier_findings.ipynb reads the version's metadata, which cite the preprint and link the paper but name no project
      or list of mice, and finds SWC_029 (churchland_learninglifespan) and SWC_030 (no project) outside the paper's project
      by their subject records.
  outcomes:
  - claim: fig2g-days-differ-across-labs
    earlier: partially_reproduced
    cause: data_used
    note: ibl-2021-01 kept SWC_030, whose subject record names no project but whose sessions carry the paper's, and found p
      = 0.029 over 83 mice; ibl-2021-02 left SWC_030 and SWC_029 out and found p = 0.05013 over 82 mice (0.01611 over 84 in
      its first run, with both kept). Lab 2's interquartile range is 7.75 days in both and Lab 6's 5.75 and 5.0 against
      22, and no p comes near the p < 0.001 the criterion asks, so the outcomes part on a 0.05 line the criterion does not
      draw.
    confidence: high
  - claim: fig2bc-threshold-bias-iqr
    earlier: partially_reproduced
    cause: label
    note: On the rolling median the numbers are close (ibl-2021-01 threshold 11.1-24.3 then 11.5-23.7, bias -8.4 to 6.1
      then -8.8 to 7.5; ibl-2021-02 threshold 11.4 to 23.9 then 11.4 to 23.1, bias -10.0 to 6.7 then -9.1 to 7.3), with
      four of eight bounds within tolerance and the threshold range narrowing in both. ibl-2021-02 decided on scipy's medfilt,
      under which the threshold range does not narrow (11.4 to 22.8, then 11.3 to 23.0), and rated four bounds with the
      bias ranges off as not reproduced where ibl-2021-01 rated the same pattern partially reproduced; the criterion defines
      only reproduced, which neither meets.
    confidence: medium
  - claim: fig2s2-variability-decreases
    earlier: partially_reproduced
    cause: reading
    choice: Whether a training day counts every date with a session from the mouse's first kept session (ibl-2021-02, the
      code's training_day) or only the kept days, numbered one after another (ibl-2021-01).
    note: Both test days 15 and 40 and days 14 and 39. With the code's count, ibl-2021-02's reading 2 at days 14 and 39
      gives means 80.83% and 85.41% and s.d. 17.30% and 10.74%, all within tolerance (12 mice at day 39, the day-14 s.d.
      0.11 above its bound); with the days renumbered, ibl-2021-01's day-15 s.d. is 15.03 to 17.12% under every reading,
      below 19.1 +- 1.91.
    supports: reproduced
    confidence: medium
  - claim: fig3s2a-trial-duration
    earlier: partially_reproduced
    cause: label
    note: The numbers are essentially the same, median 420.45 against 419.0 ms, s.d. 219.4 against 218.6 ms and Kruskal-Wallis
      p = 0.061 against 0.0798 uncorrected; both medians fall just below 421.2 ms and neither p below 0.05. ibl-2021-01 rated
      this partially reproduced and ibl-2021-02 not reproduced; the criterion defines only reproduced.
    confidence: high
  - claim: fig3s1bc-choice-consistency-full
    earlier: not_reproduced
    cause: label
    note: Both find choices per contrast and block more consistent within labs than in shuffles (p = 0.017 over 60 mice and
      0.0338 over 61) and the bias shift not (p = 0.154 and 0.1406). The criterion asks both p >= 0.05 and says nothing of
      a partial outcome; ibl-2021-01 rated one part failing not reproduced, ibl-2021-02 partially reproduced, as one of the
      two parts holds.
    supports: partially_reproduced
    confidence: medium
  - claim: fig5cf-glm-weights
    earlier: partially_reproduced
    cause: data_used
    note: Under reading (b) on the code's sessions, with no 50% weight and the visual weights rising in both, ibl-2021-02's
      history weights are 0.202, 0.432, 0.303 and 0.446, all within tolerance, while ibl-2021-01's basic unrewarded weight
      is 0.2966, just below 0.297; the mice differ (69 complete-history mice with basic sessions against 70 mice with P1b).
      Under reading (a) both find the mean 50% weight above the 100% weight in the basic task (8.048 against 3.616 in
      ibl-2021-02), which ibl-2021-02's increase test leaves out (ibl_2021.ipynb, cell tagged claim:fig5cf-glm-weights), so
      its statement that the visual weights rise in every fit set does not hold for reading (a); its outcome rests on reading
      (b).
    supports: reproduced
    confidence: low
  protocol: ibl-2021-01 was made under pilot-10 and ibl-2021-02 under pilot-20. Of the versions between, docs/pilot-notes.md
    describes pilot-12, pilot-13 and pilot-14. Under pilot-12 ibl-2021-02 was made blind, with a new entry and notebook written
    from scratch, so its choices (176 mice by the subject records, complete-history mice only, scipy's medfilt, the code's
    training day) are a second reading and not a revision of ibl-2021-01's; this pair is what the rule was made for, and
    every outcome that differs does so through those choices or through a label, not through a rule. Under pilot-13 a notebook
    may take 60 minutes, not 30; ibl-2021-02 ran 1000 Logistic Regression and 100 Random Forest subsamples for fig3s3-other-classifiers
    where ibl-2021-01 ran 50 Random Forest subsamples, with the same outcome. Under pilot-14 the claims file is filed by paper
    (claims/ibl-2021.yaml, not claims/000045/); its criteria for the six claims whose outcomes differ were applied by both
    attempts as written. The later versions, which pilot-notes.md does not describe, show in docs/protocol.md and tools/entry.py
    as findings that say what they are about (pilot-15), notes from the paper's authors (pilot-17), a severity on each finding
    about the data (pilot-18), the cell that shows it (pilot-19) and no checks that passed recorded as findings (pilot-20);
    ibl-2021-02 rates its own findings, where ibl-2021-01's were rated afterwards under findings_review, and none of these
    changes moved an outcome.
EOF
python tools/entry.py check entries/ibl-2021 2>&1 | tail -8; python3 -c "
import yaml;d=yaml.safe_load(open('attempts/ibl-2021-02.yaml'));print(len(d['findings']), d['reconciliation']['blind'], len(d['reconciliation']['outcomes']))"
```

```
0 error(s)
12 True 6
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='attempts/ibl-2021-02.yaml'
s=open(p).read()
a='''where ibl-2021-01 ran 50 Random Forest subsamples, with the same outcome.'''
b='''where ibl-2021-01 ran 2000 and 50, with the same outcome.'''
assert a in s; s=s.replace(a,b)
a='''(claims/ibl-2021.yaml, not claims/000045/); its criteria for the six claims whose outcomes differ were applied by both
    attempts as written.'''
b='''(claims/ibl-2021.yaml, not claims/000045/), and no difference among the six claims traces to a change in its
    criteria.'''
assert a in s; s=s.replace(a,b)
open(p,'w').write(s)
i=s.index('\n- kind: format_error\n  about: data\n  severity: major\n  found: on_prompt')
j=s.index('verifications:',i)
k=s.index('\nreconciliation:')
added=s[i:j]+s[k:]
import re
for n,l in enumerate(added.splitlines()):
    body=re.sub(r'^\s*-?\s*[a-z_]+: ','',l)
    if ': ' in body or '—' in l or 'rather' in l or '**' in l: print('FLAG',l)
E
python tools/entry.py check entries/ibl-2021 2>&1 | tail -3; git diff --stat; date -u
```

```
0 error(s)
 attempts/ibl-2021-02.yaml   | 158 ++++++++++++++++++++++++++++++++++++++++++++
 entries/ibl-2021/entry.yaml |   3 +
 2 files changed, 161 insertions(+)
Sat Dec 12 14:04:24 UTC 2026
```

**Agent calls Bash**

```bash
time python tools/entry.py run entries/ibl-2021 2>&1 | tail -5; date -u
```

```
Installed kernelspec registry-ibl-2021 in executed/ibl-2021/.venv/share/jupyter/kernels/registry-ibl-2021
took 66 minutes; the limit is 60
FAIL  ibl_2021.ipynb  (3979 s)
pass  earlier_findings.ipynb  (335 s)

real	71m58.750s
user	213m24.288s
sys	1m29.743s
Sat Dec 12 15:16:29 UTC 2026
```

**Agent**

I've written the `reconciliation` block in `attempts/ibl-2021-02.yaml` and added `entries/ibl-2021/earlier_findings.ipynb` to `entry.yaml`. `python tools/entry.py check entries/ibl-2021` reports 0 errors. One thing is not clean: in both full runs, the blind attempt's own notebook `ibl_2021.ipynb` finished with no errors but took 66 minutes, over the 60-minute limit, so `run` marks it FAIL. The new notebook passed both times (319 s and 335 s). Nothing is committed.

**1. Blind.** Yes (`blind: true`). The audit lines are the author's own statement and links to the pilot notes. The author saw only the claims file, which names ibl-2021-01 as the source of the lab-link claim and cites the "answers of 2026-10-22". That shows the earlier attempt existed and some of its method choices, but none of its results. No transcript reads the earlier record, entry or questions.

**2. Earlier findings**

| # | Earlier finding | Status | Now |
|---|---|---|---|
| 1 | Sessions before 2019-06-11 missing | still_present | 2 |
| 2 | No training status in the files | still_present | 3 |
| 3 | One session deposited under two mice | still_present | 1 |
| 4 | probabilityLeft varies in basic-task sessions | still_present | 5 |
| 5 | session_start_time is local time labelled UTC | still_present | 4 |
| 6 | Wheel data and timestamps differ in length; wheel reversed in ibl_witten_07 | still_present (checked in notebook) | 10 |
| 7 | Missing stimulus onsets; responses before onset | still_present | 9 |
| 8 | ZM_1367 session uses 4% and 8% contrasts | still_present (checked in notebook) | 11 |
| 9 | Paper's proficiency criteria disagree with Appendix 1 | not_checked: about the paper's text, not the files | – |
| 10 | Metadata do not say which mice are the paper's | still_present (checked in notebook) | 12 |

- **Finding 6:** the notebook finds the same 807 mismatched files and 16 with no wheel series. The reversal covers the first five sessions of ibl_witten_07, not just the one session checked before.
- **Finding 7:** finding 9 has the same 257021 trials without an onset. It doesn't mention responses before the onset; the notebook finds those still there (1554 trials in 229 sessions, against 1,541 in 220 as the earlier attempt counted).
- **New entries:** findings 10 to 12 are added to ibl-2021-02 with `found: on_prompt`. Severities are major, minor and minor, matching the earlier record's `findings_review`.

**3. New findings:** 6, 7 and 8. No earlier finding points at these.

**4. Outcomes that differ**

| Claim | 01 → 02 | Cause | Confidence | Supports |
|---|---|---|---|---|
| fig2g-days-differ-across-labs | partially → not reproduced | data_used | high | – |
| fig2bc-threshold-bias-iqr | partially → not reproduced | label | medium | – |
| fig2s2-variability-decreases | partially → reproduced | reading | medium | reproduced |
| fig3s2a-trial-duration | partially → not reproduced | label | high | – |
| fig3s1bc-choice-consistency-full | not → partially reproduced | label | medium | partially_reproduced |
| fig5cf-glm-weights | partially → reproduced | data_used | low | reproduced |

- **fig2g:** ibl-2021-01 kept SWC_030 and got p = 0.029; ibl-2021-02 left it out and got p = 0.05013. The criterion asks for p < 0.001, which neither is near, so the two outcomes split on a 0.05 line the criterion doesn't contain.
- **fig2bc:** on the same rolling median the numbers are close. ibl-2021-02 decided on scipy's medfilt, under which the threshold range doesn't narrow. The criterion defines only "reproduced".
- **fig2s2:** the attempts count training days differently. ibl-2021-02 used the code's training day; ibl-2021-01 numbered only the kept days.
- **fig3s2a:** almost identical numbers (median 420.45 against 419.0 ms), labelled differently.
- **fig3s1bc:** the same result, one part failing and one holding, labelled differently.
- **fig5cf:** under reading (b) the mice differ. ibl-2021-01's basic unrewarded weight is 0.2966, just below 0.297; ibl-2021-02's is 0.303.
  - I also found a mistake in ibl-2021-02: its "visual weights increase with contrast" test leaves out the 50% weight. Under reading (a) the mean 50% weight is 8.048 against 3.616 at 100%, so its statement doesn't hold there.
  - This doesn't change its outcome, which rests on reading (b), so it's in the note and not the cause.

**5. What did not fit the protocol**
- **Earlier entry:** the repository history is squashed into one commit, so `git log -1 -- attempts/ibl-2021-01.yaml` returns HEAD, and `git show $c:entries/ibl-2021/` gives ibl-2021-02's entry. I used the `earlier-entry/` copy for the earlier code instead.
- **Pilot notes:** `docs/pilot-notes.md` has no sections for pilot-11 or pilot-15 to pilot-20. The `protocol` text covers pilot-12 to 14 from those notes and takes the later changes from `docs/protocol.md` and `tools/entry.py`. Without the history I couldn't confirm that the six claims' criteria were worded the same when ibl-2021-01 ran.
- **Notebook time limit:** see the top. The time is mostly spent streaming the files, and it went over the limit in both runs.
- **Finding 9:** this is a finding about the paper, and the not_checked option ("cannot be checked on this version") fits it only loosely.
- **Diagnosis:** I had three helper agents do first-pass diagnoses of the six outcomes while the entry ran. I checked their main points against the notebooks and transcripts myself.

## End of run

59 turns, 195 minutes, $8.73 at API prices, result: success.
