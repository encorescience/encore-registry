# zhu-2023 · reconcile · run 48729928506

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; grep -n "Repeat attempts" -A 80 docs/protocol.md | head -150
```

```
Fri Dec 11 06:43:31 UTC 2026
677:## Repeat attempts
678-
679-When a dataset changes after an attempt, for example after its owners fix
680-what an attempt found, or when the protocol changes, a new attempt tests the
681-dataset again. It is made blind: it is an attempt in its own right, not a
682-check of the one before it.
683-
684-- **Blind.** The author's runs (author, author-answers and each
685-  author-revise) see no earlier attempt on the dataset: not its record, entry,
686-  questions, transcripts or notes, and not the repository's history.
687-  `tools/blind.sh` takes them out of the checkout before each run and puts
688-  them back after it, and the run may not fetch the registry's website. The
689-  author keeps the claims file, unless the earlier attempt is deprecated and
690-  a reader wrote it again, and writes a new entry under the same name, a new
691-  notebook from scratch, and the record under the next number (`-02`). The
692-  verifiers see only this attempt, as always. Each finding is recorded as the
693-  attempt found it, with nothing about earlier attempts in its statement.
694-- **Reconcile.** Once the attempt is verified, a separate run, `reconcile`
695-  (`docs/agents/reconcile.md`), compares it with the attempt before it and
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/agents/reconcile.md; ls; ls entries/zhu-2023 earlier-entry attempts | head -80; git diff --stat
```

```
You reconcile a repeat attempt in the reproduction registry, checked out in the current directory. Read docs/protocol.md, "Repeat attempts", first. Attempt `{attempt}` on paper `{key}` (data: {dataset}; entry `entries/{entry}`, dataset version {version}) was made blind: its author did not see `{earlier}` (made on version {earlier_version}). Its record is `attempts/{earlier}.yaml`. Its entry is `entries/{earlier_entry}` as it was when that record was last changed: `c=$(git log -1 --format=%H -- attempts/{earlier}.yaml)`, then `git show $c:entries/{earlier_entry}/<file>`. Both have been through their verification rounds. Your job is to say how the two compare, in a `reconciliation` block of `attempts/{attempt}.yaml` (its schema is in `schemas/attempt.schema.json`). Do not change the outcomes, statements or notes that the blind attempt recorded, its claims file or its notebooks.

1. Run `tools/blind.sh audit {folder}`. It prints the lines of this attempt's author transcripts that point at an earlier attempt. Read each in context. Set `blind: true` if the author never saw an earlier attempt's results, else `blind: false` with what it saw under `blind_note`.
2. For each finding of `{earlier}`, in order (`finding` is its number, from 1), decide whether one of `{attempt}`'s findings reports the same problem: the same files, fields or values, not only the same kind. If so, set `status` to `still_present` or `partly_fixed`, and `now` to that finding's number in `{attempt}`. If not, check the earlier finding directly on version {version}, in a new notebook `entries/{entry}/earlier_findings.ipynb` (add it to `entry.yaml`, one short section per finding, each opening with the earlier statement, and lock, check and run the entry). Then:
   - `fixed`, when the check shows the problem is gone;
   - `still_present`, when it is still there: add it to `{attempt}`'s findings with `found: on_prompt` and a statement in the protocol's usual style, and point `now` at it;
   - `not_checked`
[... 130 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la entries/zhu-2023 earlier-entry; cat attempts/zhu-2023-01.yaml; echo ======; cat attempts/zhu-2023-02.yaml
```

```
<persisted-output>
Output too large (125KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4df8a7ba-d677-4e35-9192-280ef76f61de/tool-results/bthqg1wi1.txt

Preview (first 2KB):
earlier-entry:
total 8
drwxr-xr-x  2 runner runner 4096 Dec 11 06:39 .
drwxr-xr-x 21 runner runner 4096 Dec 11 06:43 ..

entries/zhu-2023:
total 244
drwxr-xr-x   2 runner runner   4096 Dec 11 06:39 .
drwxr-xr-x 400 runner runner  20480 Dec 11 06:39 ..
-rw-r--r--   1 runner runner   3725 Dec 11 06:39 README.md
-rw-r--r--   1 runner runner   1177 Dec 11 06:39 entry.yaml
-rw-r--r--   1 runner runner 112214 Dec 11 06:39 reproduce_zhu_2023.ipynb
-rw-r--r--   1 runner runner     65 Dec 11 06:39 requirements.in
-rw-r--r--   1 runner runner  76370 Dec 11 06:39 requirements.lock.txt
-rw-r--r--   1 runner runner  16901 Dec 11 06:39 zhu2023.py
schema_version: 3
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
wc -l attempts/zhu-2023-0*.yaml; cat attempts/zhu-2023-01.yaml
```

```
<persisted-output>
Output too large (33.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4df8a7ba-d677-4e35-9192-280ef76f61de/tool-results/bzru07nxi.txt

Preview (first 2KB):
   546 attempts/zhu-2023-01.yaml
  1359 attempts/zhu-2023-02.yaml
  1905 total
schema_version: 3
id: zhu-2023-01
datasets:
- archive: dandi
  id: '000572'
  version: 0.230826.0140
  doi: 10.48324/dandi.000572/0.230826.0140
  relation: primary
paper: doi:10.1038/s41593-023-01453-x
date: '2026-12-09'
entry: zhu-2023
provenance:
  kind: agent
[... 39 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/zhu-2023-01.yaml"
}
```

```
1	schema_version: 3
2	id: zhu-2023-01
3	datasets:
4	- archive: dandi
5	  id: '000572'
6	  version: 0.230826.0140
7	  doi: 10.48324/dandi.000572/0.230826.0140
8	  relation: primary
9	paper: doi:10.1038/s41593-023-01453-x
10	date: '2026-12-09'
11	entry: zhu-2023
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-20
20	  runner:
[... 527 more lines not kept]
```

**Agent**

Earlier record read (12 findings, of which 3 are questions for the authors). Now the blind attempt's record.

**Agent calls Bash**

```bash
grep -n "^findings:" attempts/zhu-2023-02.yaml; python3 -c "
import yaml
r=yaml.safe_load(open('attempts/zhu-2023-02.yaml'))
print(r.keys())
for o in r['outcomes']: print(o['claim'], o['outcome'], o.get('measured'), o.get('blocked_by'))
"; python3 -c "
import yaml
r=yaml.safe_load(open('attempts/zhu-2023-01.yaml'))
for o in r['outcomes']: print(o['claim'], o['outcome'])
" > $TMPDIR/e.txt; cat $TMPDIR/e.txt | wc -l
```

```
603:findings:
dict_keys(['schema_version', 'id', 'datasets', 'paper', 'date', 'entry', 'provenance', 'outcomes', 'findings', 'verifications'])
methods-recording-yield reproduced [1451, 36, 261, 528] None
methods-expert-performance reproduced 76.91 None
methods-anatomy-counts blocked None data_missing
fig1e-alm-input-divergent blocked None data_missing
ed1h-contralateral-stronger blocked None data_missing
ed1eg-cre-control-similar blocked None data_missing
ed2-mouselight-divergent blocked None data_missing
ed2ei-functional-alm-input partially_reproduced [72, 63, 101] None
fig1h-output-purkinje blocked None data_missing
ed3ab-vm-projecting-caudal-fn blocked None data_missing
ed3fj-dentate-distinct blocked None data_missing
fig3b-input-output-misaligned blocked None data_missing
fig2e-selective-counts partially_reproduced [27, 101, 271] None
ed4c-preference-counts not_reproduced [157, 168] None
fig2e-selectivity-dynamics reproduced None None
fig2e-response-collapse reproduced None None
ed4fg-ramping reproduced None None
ed5-movement-not-explaining blocked None data_missing
[... 25 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/zhu-2023-02.yaml",
 "limit": 620
}
```

```
1	schema_version: 3
2	id: zhu-2023-02
3	datasets:
4	- archive: dandi
5	  id: '000572'
6	  version: 0.230826.0140
7	  doi: 10.48324/dandi.000572/0.230826.0140
8	  relation: primary
9	paper: doi:10.1038/s41593-023-01453-x
10	date: '2026-12-10'
11	entry: zhu-2023
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-20
20	  runner:
[... 600 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/zhu-2023-02.yaml",
 "offset": 619,
 "limit": 200
}
```

```
619	- kind: metadata_error
620	  severity: major
621	  notebook: reproduce_zhu_2023.ipynb
622	  output: finding-photostim-description
623	  statement: 'In all 289 files the description of the PhotostimulationType column describes photoinhibition of the
624	    left, right or both ALM, early delay, 800 ms with a 200 ms ramp. None of these experiments is ALM photoinhibition:
625	    the task files photostimulate Purkinje cells in the left cerebellum for 500 ms in the sample or the delay epoch,
626	    and the Sim1 files excite right ALM. The column holds only 0 and 1, so which epoch was stimulated must be read
627	    from the laser trace.'
628	- kind: metadata_error
629	  severity: major
630	  notebook: reproduce_zhu_2023.ipynb
631	  output: finding-celltype-label
632	  statement: The 1,466 units without complex spikes are labelled cellType PCSimpleSpikes, while the paper says the
633	    cell type of most recorded units could not be inferred (Methods, Spike sorting) and the file's data_collection
634	    says "Identified PC, others". Only the 250 DefinedPC units are identified Purkinje cells.
635	- kind: metadata_error
636	  severity: major
637	  notebook: reproduce_zhu_2023.ipynb
638	  output: finding-laser-scale
[... 180 more lines not kept]
```

**Agent calls Bash**

```bash
tools/blind.sh audit zhu-2023 2>&1 | head -100; ls transcripts/zhu-2023
```

```
transcripts/zhu-2023/author-revise-1.md:79:9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
transcripts/zhu-2023/author.md:52:9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
transcripts/zhu-2023/author.md:2489:   runner=dict(platform="GitHub Actions", url="https://github.com/encorescience/encore-registry/actions/runs/48663633157")),
author-report.md
author-revise-1-report.md
author-revise-1.md
author-revise-2-report.md
author-revise-2.md
author-revise-3-report.md
author-revise-3.md
author.md
claims-check-report.md
claims-check.md
claims-report.md
claims.md
verifier-1-report.md
verifier-1.md
verifier-2-report.md
verifier-2.md
verifier-3-report.md
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/zhu-2023; grep -n "zhu-2023-01\|earlier-entry\|attempts/zhu\|git log\|git show" author*.md | head -20; sed -n 2485,2492p author.md | cut -c1-200
```

```
author-report.md:1:I finished the attempt on zhu-2023 (DANDI:000572, version 0.230826.0140, the version the paper cites and the only published one). Of the 42 claims, 12 were tested and 30 are blocked because the data are not in the dataset. The entry is at `entries/zhu-2023`, the record is `attempts/zhu-2023-02.yaml`, and the check, the clean run and the handover all passed. I did not look for the earlier attempts and did not come across any of their results.
author-revise-1.md:97:ls attempts | grep zhu; ls transcripts/zhu-2023; cat entries/zhu-2023/entry.yaml entries/zhu-2023/README.md; wc -l entries/zhu-2023/zhu2023.py attempts/zhu-2023-02.yaml claims/zhu-2023.yaml; ls executed/zhu-2023; cat questions/zhu-2023.yaml 2>&1 | head
author-revise-1.md:128: "file_path": "attempts/zhu-2023-02.yaml"
author-revise-1.md:2666:P = 'attempts/zhu-2023-02.yaml'
author-revise-1.md:2760:P='attempts/zhu-2023-02.yaml'; R=yaml.safe_load(open(P))
author-revise-1.md:2782:P='attempts/zhu-2023-02.yaml'; R=yaml.safe_load(open(P))
author-revise-1.md:2908:P='attempts/zhu-2023-02.yaml'; R=yaml.safe_load(open(P))
author-revise-1.md:2916:grep -n "ed6g" -A3 attempts/zhu-2023-02.yaml | grep -n "reason" | head -3; python tools/entry.py check entries/zhu-2023 2>&1 | tail -15
author-revise-1.md:2969:s=json.load(open('schemas/attempt.schema.json')); R=yaml.safe_load(open('attempts/zhu-2023-02.yaml'))
author-revise-1.md:3088:R=yaml.safe_load(open('attempts/zhu-2023-02.yaml'))
author-revise-1.md:3092:yaml.safe_dump(R, open('attempts/zhu-2023-02.yaml','w'), sort_keys=False, allow_unicode=True, width=105)
author-revise-1.md:3107:P='attempts/zhu-2023-02.yaml'; R=yaml.safe_load(open(P))
author-revise-1.md:3157:import yaml; R=yaml.safe_load(open('attempts/zhu-2023-02.yaml'))
author-revise-2.md:131:wc -l attempts/zhu-2023-02.yaml entries/zhu-2023/*; grep -n "^[a-z_]*:" attempts/zhu-2023-02.yaml
author-revise-2.md:135:1009 attempts/zhu-2023-02.yaml
author-revise-2.md:159: "file_path": "attempts/zhu-2023-02.y
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/zhu-2023; sed -n 97,125p author-revise-1.md | cut -c1-300
```

````
ls attempts | grep zhu; ls transcripts/zhu-2023; cat entries/zhu-2023/entry.yaml entries/zhu-2023/README.md; wc -l entries/zhu-2023/zhu2023.py attempts/zhu-2023-02.yaml claims/zhu-2023.yaml; ls executed/zhu-2023; cat questions/zhu-2023.yaml 2>&1 | head
```

```
zhu-2022-01.yaml
zhu-2023-02.yaml
zhuang-2025-01.yaml
author-report.md
author.md
claims-check-report.md
claims-check.md
claims-report.md
claims.md
verifier-1-report.md
verifier-1.md
schema_version: 1
name: zhu-2023
type: reproduction
title: Activity map of a cortico-cerebellar loop underlying motor planning (Zhu et al. 2023)
description: Tests the findings of Zhu, Hasanbegović, Liu, Gao and Li (2023) that can be tested on
[... 8 more lines not kept]
````

**Agent**

The author was blind: the three audit hits are a protocol link to pilot notes and the run's own URL, and `ls attempts` in revise-1 showed no `zhu-2023-01`. Next, the earlier entry's code.

**Agent calls Bash**

```bash
cd  c=$(git log -1 --format=%H -- attempts/zhu-2023-01.yaml); echo $c; git show --stat $c | head; git ls-tree --name-only $c entries/zhu-2023/; for f in $(git ls-tree --name-only $c entries/zhu-2023/); do git show $c:$f > earlier-entry/$(basename $f); done; ls -la earlier-entry; cat entries/zhu-2023/entry.yaml
```

```
368e4820cad5e486116d96ce1e351dfd5c27f670
commit 368e4820cad5e486116d96ce1e351dfd5c27f670
Author: github-actions[bot] <github-actions[bot]@users.noreply.github.com>
Date:   Fri Dec 11 06:38:26 2026 +0000

    Agent run on zhu-2023: author-revise-3 (success)
    
    Run: https://github.com/encorescience/encore-registry/actions/runs/48722997041
    
    Account: verified

entries/zhu-2023/README.md
entries/zhu-2023/entry.yaml
entries/zhu-2023/reproduce_zhu_2023.ipynb
entries/zhu-2023/requirements.in
entries/zhu-2023/requirements.lock.txt
entries/zhu-2023/zhu2023.py
total 228
drwxr-xr-x  2 runner runner   4096 Dec 11 06:44 .
drwxr-xr-x 21 runner runner   4096 Dec 11 06:44 ..
[... 31 more lines not kept]
```

**Agent**

The last commit "touching" the earlier record is the blind run's own (blind.sh restored files), so that gives the new entry. Finding the commit where the earlier record's content last changed.

**Agent calls Bash**

```bash
git log --format="%h %ad %s" --date=iso -- attempts/zhu-2023-01.yaml | head -20; echo; git log --format="%h %s" -- entries/zhu-2023/zhu2023.py | head -20
```

```
368e482 2026-12-11 06:38:26 +0000 Agent run on zhu-2023: author-revise-3 (success)

368e482 Agent run on zhu-2023: author-revise-3 (success)
```

**Agent calls Bash**

```bash
git rev-parse --is-shallow-repository; git log --oneline | wc -l; git remote -v; git branch -a | head
```

```
true
1
origin	https://github.com/encorescience/encore-registry (fetch)
origin	https://github.com/encorescience/encore-registry (push)
* attempt/zhu-2023
  main
  remotes/origin/attempt/zhu-2023
  remotes/origin/main
```

**Agent calls Bash**

```bash
git log -1 --format="%h %ad %s" main; git show main:attempts/zhu-2023-01.yaml | diff - attempts/zhu-2023-01.yaml && echo same-record; git ls-tree --name-only main entries/zhu-2023/; git diff --stat main HEAD -- entries/zhu-2023 | tail -3; git show main:attempts/zhu-2023-02.yaml 2>&1 | head -2
```

```
<persisted-output>
Output too large (35.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4df8a7ba-d677-4e35-9192-280ef76f61de/tool-results/brggd5mqg.txt

Preview (first 2KB):
e874784 Fri Dec 11 00:29:08 2026 -0500 Paper match for DANDI:001097: matched
fatal: path 'attempts/zhu-2023-01.yaml' exists on disk, but not in 'main'
0a1,546
> schema_version: 3
> id: zhu-2023-01
> datasets:
> - archive: dandi
>   id: '000572'
>   version: 0.230826.0140
>   doi: 10.48324/dandi.000572/0.230826.0140
>   relation: primary
> paper: doi:10.1038/s41593-023-01453-x
> date: '2026-12-09'
> entry: zhu-2023
> provenance:
>   kind: agent
[... 37 more lines not kept]
```

**Agent**

The repo is shallow and `earlier-entry/` was empty, so I'll fetch more history of this branch to recover the earlier entry.

**Agent calls Bash**

```bash
git fetch --deepen=60 origin attempt/zhu-2023 2>&1 | tail -3; git log --format="%h %ad %s" --date=iso -- attempts/zhu-2023-01.yaml | head
```

```
From https://github.com/encorescience/encore-registry
 * branch              attempt/zhu-2023 -> FETCH_HEAD
c75ea107 2026-12-09 06:34:55 +0000 Agent run on zhu-2023: author (failure)
```

**Agent calls Bash**

```bash
git log --format="%h %ad %s" --date=iso | head -70 | cat; git rev-parse --is-shallow-repository
```

```
368e4820 2026-12-11 06:38:26 +0000 Agent run on zhu-2023: author-revise-3 (success)
9839f35a 2026-12-11 05:43:59 +0000 Agent run on zhu-2023: verifier-3 (success)
70f4d7e8 2026-12-11 05:14:03 +0000 Agent run on zhu-2023: author-revise-2 (success)
c96795fb 2026-12-11 03:58:12 +0000 Agent run on zhu-2023: verifier-2 (success)
88983cc9 2026-12-11 03:08:40 +0000 Agent run on zhu-2023: author-revise-1 (success)
cb666842 2026-12-11 01:26:24 +0000 Agent run on zhu-2023: verifier-1 (success)
09055396 2026-12-11 00:52:15 +0000 Agent run on zhu-2023: author (success)
c75ea107 2026-12-09 06:34:55 +0000 Agent run on zhu-2023: author (failure)
d60bb2a3 2026-12-09 04:55:25 +0000 Agent run on zhu-2023: claims-check (success)
2c1e0d06 2026-12-09 04:39:51 +0000 Agent run on zhu-2023: claims (success)
69ec0b5e 2026-12-08 23:23:39 -0500 Paper match for DANDI:000572: matched
984a747a 2026-12-08 23:01:32 -0500 Claims for liao-2023, checked
1d728fed 2026-12-08 23:01:23 -0500 Merge pull request #1126 from encorescience/api-docs
29399ede 2026-12-08 22:27:30 -0500 Paper match for DANDI:000540: matched
b5a6f797 2026-12-08 22:07:58 -0500 Paper match for DANDI:000554: matched
afc139dd 2026-12-08 21:59:27 -0500 Paper match for DANDI:000465: matched
51e8d517 2026-12-08 21:54:34 -0500 Document the registry's JSON files on the site, with schemas and tests
cb940957 2026-12-08 21:44:11 -0500 Claims for joshi-2023, checked
867add5d 2026-12-08 21:23:17 -0500 Paper match for DANDI:000410: matched
d480b3ff 2026-12-08 21:00:10 -0500 Paper match for DANDI:000398: matched
[... 51 more lines not kept]
```

**Agent**

The earlier record was written in commit c75ea107 (the first author run, 2026-12-09). Extracting that entry.

**Agent calls Bash**

```bash
c=c75ea107; rm earlier-entry/*; git ls-tree -r --name-only $c entries/zhu-2023/; for f in $(git ls-tree -r --name-only $c entries/zhu-2023/); do git show $c:$f > earlier-entry/$(basename $f); done; ls -la earlier-entry; git show $c:attempts/zhu-2023-01.yaml | diff -q - attempts/zhu-2023-01.yaml && echo same; git show --stat $c | head -30; git status --short | head
```

```
entries/zhu-2023/README.md
entries/zhu-2023/cbmap.py
entries/zhu-2023/entry.yaml
entries/zhu-2023/reproduce_zhu_2023.ipynb
entries/zhu-2023/requirements.in
entries/zhu-2023/requirements.lock.txt
total 152
drwxr-xr-x  2 runner runner  4096 Dec 11 06:45 .
drwxr-xr-x 21 runner runner  4096 Dec 11 06:45 ..
-rw-r--r--  1 runner runner  3246 Dec 11 06:45 README.md
-rw-r--r--  1 runner runner 16417 Dec 11 06:45 cbmap.py
-rw-r--r--  1 runner runner  1171 Dec 11 06:45 entry.yaml
-rw-r--r--  1 runner runner 73320 Dec 11 06:45 reproduce_zhu_2023.ipynb
-rw-r--r--  1 runner runner    45 Dec 11 06:45 requirements.in
-rw-r--r--  1 runner runner 40939 Dec 11 06:45 requirements.lock.txt
same
commit c75ea1078d8ee58dbbdbc8368fffdf2b97d8633c
Author: github-actions[bot] <github-actions[bot]@users.noreply.github.com>
Date:   Wed Dec 9 06:34:55 2026 +0000

[... 27 more lines not kept]
```

**Agent**

Earlier entry recovered (note: it is from an author run marked "failure", and the earlier record has no verification rounds). Now the claim criteria for the nine differing claims.

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
c=yaml.safe_load(open('claims/zhu-2023.yaml'))
print(c.keys() if isinstance(c,dict) else type(c))
cl=c['claims'] if isinstance(c,dict) else c
ids=['ed2ei-functional-alm-input','fig2e-selective-counts','fig2e-selectivity-dynamics','fig2e-response-collapse','ed6a-fraction-conjunction','fig3c-selectivity-conjunction','fig7b-ss-selectivity','fig7b-cs-no-selectivity','fig7d-cs-types-not-localized']
for x in cl:
    if x['id'] in ids:
        print('==',x['id']); print(yaml.safe_dump({k:v for k,v in x.items() if k not in ('quote',)},width=150))
E
```

```
dict_keys(['schema_version', 'paper', 'claims', 'checks'])
== ed2ei-functional-alm-input
criterion: Sim1_KJ18-cre x Ai32 mice, awake and not in a task; 20 Hz pulse trains (455 ms) in two-thirds of trials at 1.5 or 4 mW average power (Methods,
  ALM photostimulation). Effect size per neuron is the firing rate during the photostimulation window divided by the rate in control trials in the same
  window (Extended Data Fig. 2i legend). Open details. The window is (a) the 455 ms pulse train, or (b) 500 ms from the first pulse. The power for the effect
  size is not stated; readings (a) both powers pooled, (b) 4 mW only. A neuron's significant change has no named test; readings (a) two-tailed t-test on
  spike counts, P < 0.01 (the Methods' selectivity test), (b) Mann-Whitney U test, P < 0.05 (the Methods' ramping test); proportions use 4 mW. Post hoc
  tests two-sided, uncorrected, as no correction is named. Reproduced when, under one reading, the Kruskal-Wallis test and all three pairwise Mann-Whitney
  tests and chi-squared tests have P < 0.05, and the ordering of median effect size across the three regions follows the ordering of their mossy fiber density
  (Extended Data Fig. 2h, Figure 3b). Partially reproduced when the Kruskal-Wallis test holds but some pairwise test does not.
expected:
- quantity: conjunction region neurons
  tolerance: 20.2
  value: 202
- quantity: input-dominant region neurons
  tolerance: 11.3
  value: 113
- quantity: output-dominant region neurons
  tolerance: 7.8
  value: 78
[... 185 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,80p claims/zhu-2023.yaml | cut -c1-400; grep -n "^#" claims/zhu-2023.yaml | wc -l
```

```
# Claims for Zhu, Hasanbegović, Liu, Gao & Li (2023), Nature Neuroscience, "Activity map of a
# cortico-cerebellar loop underlying motor planning", doi:10.1038/s41593-023-01453-x, on dandiset
# 000572.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-09,
# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The version of record, as the open access JATS text from Europe PMC (PMC10620095):
# main text, Methods, the legends of Figures 1 to 8 and of Extended Data Figures 1 to 10. The
# Supplementary information is a Reporting Summary only; the Source Data files (Excel, at the
# article page) were not read. No PDF was available, so no figure was opened and no number below
# is read from a figure; values shown only in figures are named as such.
#
# Code read. None. The Code availability statement says "Custom codes are available from the
# corresponding authors upon request." Every method detail below is from the Methods or the
# figure legends, and details they leave open are named in the criteria.
#
# Data the paper used, as it reports them. 66 mice (older than P60, both sexes). Electrophysiology:
# 41 L7-cre x Ai32 mice (ChR2 in Purkinje cells), 64-channel Cambridge NeuroTech H2 probes (2
# shanks, 25 um spacing), Intan at 20 kHz; cerebellar recordings in the left hemisphere, 1,366
# single units from 36 mice, 271 sessions, 542 penetrations, unit positions in Allen CCFv3 from
[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "assum\|metadata_insufficient" docs/protocol.md | head -40
```

```
26:stated as an assumption, and the outcome is marked as resting on it.
133:     adopts the reading the paper best supports, as an assumption, or blocks
136:     choice the paper does not make is marked as resting on an assumption.
227:   assumption and also give results per session.
252:     the missing names are recorded as a finding (`metadata_insufficient`).
300:   - `metadata_insufficient`: the data are there but cannot be interpreted or
333:     Record it as an assumption: a deviation that says what was assumed and
334:     why, and `assumed: true` on the outcome. The notebook still shows the
337:     assumption.
344:     differ, and what was assumed), and add a `methods_unavailable` finding
426:  passage of the paper it was taken from (author, step 1.6), an assumption
537:- **`assumed`**: `true` on an outcome that rests on an assumption about a
538:  method the paper leaves open (step 1.6); a deviation says what was assumed
567:  times) and `metadata_insufficient` (a variable without a description or a
768:Be skeptical. Do not assume the analysis is right.
779:   assumption; that
781:   run under every reading the paper allows; that each assumption is
786:   claims file; units; leakage between training and test data; the statistics; anything assumed and never
798:   assumption an outcome rests on (`assumed`) is stated and reasonable.
```

**Agent calls Bash**

```bash
sed -n 20,30p docs/protocol.md; sed -n 125,140p docs/protocol.md; sed -n 295,350p docs/protocol.md
```

```
only when it believes the file misreads the paper.
- The **verifier** checks the author's work and must not be the author.

So every claim, the values it must match and how it is judged are fixed from
the paper before anyone analyses the data, and every method the analysis uses
comes from the paper. Where the paper leaves a method open, the choice made is
stated as an assumption, and the outcome is marked as resting on it.

Reader runs are made with the [Paper run](../.github/workflows/papers.yml)
workflow (roles `claims`, `claims-check` and `answer`), the only runs that
write the claims file. The other runs are made with the
     treating a detail as open.
   - A detail none of them fixes is recorded as a deviation that says so.
     If it cannot change the outcome (a plotting bin, a random seed), use a
     standard choice and say that it is one. If it could change the outcome
     (how folds are formed, what a measure is compared with, how a penalty
     is chosen), the criterion names the readings the paper's text allows,
     before the analysis, and the notebook runs each of them. The outcome is
     the one they all give; when they give different outcomes, the author
     adopts the reading the paper best supports, as an assumption, or blocks
[... 63 more lines not kept]
```

**Agent**

Criteria read. Now the code each attempt used for the counts, to confirm the trial-set difference (unit tenure vs all trials).

**Agent calls Bash**

```bash
grep -n "def \|tenure\|first\|last" entries/zhu-2023/zhu2023.py | head -60; echo ====; grep -n "def \|tenure" earlier-entry/cbmap.py | head -60
```

```
47:def list_assets():
58:def asset_url(asset_id):
62:def _s(x):
70:def _coords(text, key):
75:def _laser_epochs(url, f, trials):
81:    own timestamps are read at the first sample of every window, and a
114:def load_session(asset, laser=False):
170:        u[m.group(2) + "_first"] = ts[:20].tolist()
172:    # the units table holds the same spikes (checked on its first unit)
178:def load_all(assets, laser=False, workers=12):
185:def counts_in(spk, n_trials, t0, t1):
194:def binned(spk, n_trials, align, t_from, t_to, bin=BIN):
206:def epoch_bounds(trials, response_len):
215:def epoch_rates(spk, trials, response_len):
221:def selectivity_test(x_r, x_l, alpha=0.01):
229:def boxcar(x, width_bins):
240:def control_mask(trials, stim=False):
251:def correct_masks(trials, early, stim=False):
260:def split_15(rng, idx_r, idx_l, n=15):
270:def unit_epoch_table(sessions, response_len, early, rng, spikes="SS", stim=False, skip=()):
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 114,330p entries/zhu-2023/zhu2023.py
```

```
def load_session(asset, laser=False):
    """One NWB file: metadata, trial table and spikes of every unit.

    Each spike is assigned to the trial whose start precedes it, up to the
    next trial's start (at most 30 s), as (trial index, time from trial
    start), so that a response epoch running past the 5 s trial window keeps
    its spikes. Units are grouped by their number, so unit<k>SS and
    unit<k>CS are one Purkinje cell."""
    url = asset_url(asset["asset_id"])
    for attempt in range(4):
        try:
            f = h5py.File(remfile.File(url), "r")
            break
        except Exception:
            if attempt == 3:
                raise
    meta = dict(path=asset["path"], asset_id=asset["asset_id"])
    meta["subject"] = _s(f["general/subject/subject_id"])
    meta["genotype"] = _s(f["general/subject/genotype"])
    meta["session"] = _s(f["general/session_id"])
[... 196 more lines not kept]
```

**Agent**

New attempt uses all session trials per unit (no tenure). Checking whether its author ever considered partial-session units.

**Agent calls Bash**

```bash
cd transcripts/zhu-2023; grep -n -i "tenure\|drift\|part of the session\|unit.*span\|first.*last trial\|stabil" author*.md verifier-*report.md | cut -c1-300 | head -30
```

```
author-revise-1.md:2788:    "The dataset has no unit positions, and its photostimulation recordings span 10 sites, including the lobule IV/V and VI sites. "
author.md:1460: "content": "import nbformat as nbf\nimport sys\n\ncells = []\n\n\ndef md(src, tags=None):\n    c = nbf.v4.new_markdown_cell(src.strip(\"\\n\"))\n    if tags:\n        c.metadata[\"tags\"] = tags\n    cells.append(c)\n\n\ndef code(src, tags=None):\n    c = nbf.v4.new_code_cell(src.str
author.md:2472:                "conjunction regions? The dataset has no unit positions, and its photostimulation recordings span 10 "
```

**Agent**

The blind author never considered partial-session units, so earlier finding 3 needs a direct check. Looking at how the earlier code derived tenure.

**Agent calls Bash**

```bash
cd  sed -n 1,67p earlier-entry/cbmap.py | grep -v "^$" | head -40; sed -n 104,160p earlier-entry/cbmap.py; sed -n 220,300p earlier-entry/cbmap.py
```

```
"""Loading and measures for the cerebellar recordings of dandiset 000572.
Zhu, Hasanbegovic, Liu, Gao & Li (2023), Nature Neuroscience, doi:10.1038/s41593-023-01453-x.
Each NWB file holds one session of one mouse: a trial table (outcome flags HitR, HitL, ErrR,
ErrL, NoLickR, NoLickL, LickEarly; GoodTrials; PhotostimulationType; PoleInTime, PoleOutTime and
CueTime relative to the trial start), a units table with spike times only, one SpikeEventSeries
per unit in `analysis` whose name gives the unit number and its kind (`unit12SS`, `unit12CS`),
the laser power trace (one block of 100,000 samples at 20 kHz per trial), and the recording and
photostimulation coordinates (stereotaxic, from lambda) in the electrode group and the
optogenetic site descriptions. Files are streamed from the archive at the pinned version;
nothing is written to disk. Only the trial table, the spike times and, for photostimulation
trials, short slices of the laser trace are read.
Where the parameters come from:
- Epochs. Time zero is pole movement onset (PoleInTime); the sample epoch is 1.3 s and the
  delay epoch 1.3 s, ending at the go cue (Methods, Behavior: "The sample epoch was defined as
  the time between the pole movement onset to 0.1 s after the pole retraction onset (1.3 s
  ...) The delay epoch (1.3 s) followed the sample epoch."). The baseline is the 500 ms before
  the sample epoch (Methods, Ramping activity). The response epoch is 1.3 s (reading W a) or
  1.5 s (reading W b) from the go cue (claims file, opening comment W).
- Trials whose sample or delay epoch in the file is not 1.3 s (within 50 ms) are left out of
  the neural analyses, so that every epoch has the paper's length. This is a choice made here;
[... 158 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/entry.py --help 2>&1 | head -30; grep -n "lock\|entry.py run\|entry.py check" docs/protocol.md | head -20
```

```
usage: entry.py [-h] [--output-dir OUTPUT_DIR] [--timeout TIMEOUT]
                [--max-minutes MAX_MINUTES] [--fresh] [--python PYTHON]
                [--before BEFORE]
                {lock,check,run,all,handover,upgrade-python,hash}
                entry [entry ...]

Lock, check and run one entry. This is the whole local workflow for a deposit.

    python tools/entry.py lock  entries/<name>   # pin the environment
    python tools/entry.py check entries/<name>   # validate metadata and conventions
    python tools/entry.py check entries/*/       # the same for every entry, in one process
    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
    python tools/entry.py all   entries/<name>   # check, then run
    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies

`lock` compiles the entry's requirements.in (direct dependencies only) into
requirements.lock.txt with every version pinned.

`check` validates entry.yaml, and the claims and attempt files that mention
the entry, against the schemas, and applies the conventions that keep a result
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('earlier-entry/reproduce_zhu_2023.ipynb'))
for i,c in enumerate(nb['cells']):
    tags=c['metadata'].get('tags',[])
    src=''.join(c['source'])
    if any(k in src for k in ['experiment','out of bounds','out-of-range','event-electrodes','tenure_frac','span','LickEarly.attrs','description']) and c['cell_type']=='code':
        print('---cell',i,tags); print(src[:2500])
E
```

```
---cell 3 []
assets = sorted(cbmap.list_assets(), key=lambda a: a["path"])
vmeta = cbmap.version_metadata()
print(len(assets), "assets;", round(sum(a["size"] for a in assets) / 1e9, 1), "GB")
print(vmeta["description"][:300])
print("subjects:", vmeta["assetsSummary"]["numberOfSubjects"])

meta_sim1 = []
from concurrent.futures import ProcessPoolExecutor
with ProcessPoolExecutor(8) as ex:
    first = list(ex.map(cbmap.read_metadata, assets))
all_meta = pd.DataFrame([m for m, _ in first])
all_meta["n_trials"] = [len(t) for _, t in first]
all_meta["sim1"] = all_meta.genotype.str.contains("Sim1")
all_meta["n_stim_trials"] = [int((t.PhotostimulationType == 1).sum()) for _, t in first]
beh_assets = [a for a, s1 in zip(assets, all_meta.sim1) if not s1]
t = time.time()
S = cbmap.load_sessions(beh_assets, with_laser=True, workers=8)
print(f"loaded {len(S)} behaviour sessions in {time.time() - t:.0f} s")
units = pd.DataFrame([dict(session=si, subject=s["meta"]["subject"], unit=n, kind=k)
[... 79 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 161,219p earlier-entry/cbmap.py; sed -n 75,113p entries/zhu-2023/zhu2023.py
```

```
def trial_labels(trials):
    tr = trials
    right = tr.HitR | tr.ErrR | tr.NoLickR
    left = tr.HitL | tr.ErrL | tr.NoLickL
    lab = pd.DataFrame(index=tr.index)
    lab["type"] = np.where(right, "R", np.where(left, "L", ""))
    lab["hit"] = tr.HitR | tr.HitL
    lab["err"] = tr.ErrR | tr.ErrL
    lab["nolick"] = tr.NoLickR | tr.NoLickL
    lab["early"] = tr.LickEarly.astype(bool)
    lab["good"] = tr.GoodTrials.astype(bool)
    lab["stim"] = tr.PhotostimulationType == 1
    lab["control"] = tr.PhotostimulationType == 0
    lab["epoch_ok"] = epoch_ok(tr)
    return lab


def stim_epoch(h, trials, lab):
    """For photostimulation trials, the epoch the laser was on, from the laser power trace.

[... 77 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cat entries/zhu-2023/requirements.in; python3 -c "import h5py, remfile, pandas, numpy, scipy; print('ok')"; which python python3; ls ~/.cache 2>/dev/null | head; sed -n 1,46p entries/zhu-2023/zhu2023.py
```

```
Fri Dec 11 06:46:36 UTC 2026
h5py
matplotlib
numpy
pandas
remfile
requests
scikit-learn
scipy
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import h5py, remfile, pandas, numpy, scipy; print('ok')
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'h5py'
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3
"""Loading and measures for Zhu et al. (2023), Nat Neurosci, on dandiset 000572.

Data are streamed from the DANDI archive at a pinned version; nothing is
written to disk. Each NWB file holds one penetration: a units table (spike
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
which uv; cd $TMPDIR && (uv venv -q -p 3.13 dev 2>&1 || python -m venv dev) && (uv pip install -q -p dev/bin/python -r entries/zhu-2023/requirements.lock.txt jupyter nbconvert ipykernel 2>&1 || dev/bin/pip install -q -r entries/zhu-2023/requirements.lock.txt) | tail -3; dev/bin/python -c "import h5py,remfile; print('ok')"
```

```
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
ok
Shell cwd was reset to
```

**Agent**

Dev environment ready. Prototyping the checks on one file.

**Agent calls Bash**

```bash
cd entries/zhu-2023 && $TMPDIR/dev/bin/python - <<'E'
import zhu2023 as z, h5py, remfile, numpy as np, time
A=sorted(z.list_assets(), key=lambda a:a['path']); print(len(A), A[0].keys())
a=[x for x in A if 'BAYLORNL' in x['path']][5]; print(a['path'])
t=time.time()
f=h5py.File(remfile.File(z.asset_url(a['asset_id'])),'r')
print(list(f['units'].keys()))
idx=f['units/spike_times_index'][:]; print(len(idx))
tri=f['units/trials']; print(tri.shape, tri.dtype)
st=0
for b in idx[:3]:
    x=tri[st:b]; print(np.all(np.diff(x[np.isfinite(x)])>=0), x[:3], x[-3:], np.isnan(x).sum()); st=b
print(f['intervals/trials/id'][:5], len(f['intervals/trials/id']))
el=f['general/extracellular_ephys/electrodes/id']; print('electrodes rows', el.shape)
for k in list(f['analysis'])[:3]:
    g=f['analysis'][k]; print(k, list(g.keys()), dict(g.attrs)) 
    print(' electrodes', g['electrodes'][:], g['electrodes'].attrs.get('table'))
for c in ['HitR','LickEarly','CueTime','GoodTrials']:
    print(c, f['intervals/trials'][c].attrs.get('description'))
print(f['general/experiment_description'][()][:200])
print(time.time()-t)
E
```

```
289 dict_keys(['asset_id', 'blob', 'zarr', 'path', 'size', 'created', 'modified'])
sub-BAYLORNL23/sub-BAYLORNL23_ses-20190319_ecephys+ogen.nwb
['id', 'spike_times', 'spike_times_index', 'trials', 'trials_index']
9
(410752,) float64
True [34. 34. 34.] [206. 206. 206.] 0
True [3. 3. 3.] [206. 206. 206.] 0
True [3. 3. 3.] [206. 206. 206.] 0
[1 2 3 4 5] 206
electrodes rows (64,)
unit1SS ['control', 'control_description', 'data', 'electrodes', 'timestamps'] {'comments': 'cellType: PCSimpleSpikes', 'description': 'single unit1SS with cell type information and approximate depth', 'namespace': 'core', 'neurodata_type': 'SpikeEventSeries', 'object_id': 'c26d1e24-0b86-446e-9e8d-b18414caebe1'}
 electrodes [18 18 18 ... 18 18 18] <HDF5 object reference>
unit2SS ['control', 'control_description', 'data', 'electrodes', 'timestamps'] {'comments': 'cellType: PCSimpleSpikes', 'description': 'single unit2SS with cell type information and approximate depth', 'namespace': 'core', 'neurodata_type': 'SpikeEventSeries', 'object_id': '255939fe-5591-4f6e-bc76-aad5e79e200b'}
 electrodes [23 23 23 ... 22 22 22] <HDF5 object reference>
unit3SS ['control', 'control_description', 'data', 'electrodes', 'timestamps'] {'comments': 'cellType: PCSimpleSpikes', 'description': 'single unit3SS with cell type information and approximate depth', 'namespace': 'core', 'neurodata_type': 'SpikeEventSeries', 'object_id': 'f4c389e8-dcdc-4001-8cb4-dc454423be84'}
 electrodes [29 29 29 ... 29 29 29] <HDF5 object reference>
HitR HitR
LickEarly LickEarly
CueTime Start of Response period (in seconds, relative to trial start time)
GoodTrials 0 for trials in which mice are not performing, discard for analyses
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
$TMPDIR/dev/bin/python - <<'E'
import zhu2023 as z, h5py, remfile, numpy as np, time
A=sorted(z.list_assets(), key=lambda a:a['path'])
a=[x for x in A if 'BAYLORNL' in x['path']][5]
f=h5py.File(remfile.File(z.asset_url(a['asset_id'])),'r')
for k in list(f['analysis'])[:4]:
    g=f['analysis'][k]; e=g['electrodes']; print(k, e.shape, e.dtype, e.chunks, g['data'].shape, e.attrs.get('description'))
    x=e[:]; print(np.unique(x))
el=f['general/extracellular_ephys/electrodes']; print(list(el.keys())); print(el['id'][:5], el['id'][-3:])
print(sum(a['size'] for a in A)/1e9)
E
```

```
unit1SS (93421,) int64 None (93421,) Electrodes involved with these spike events
[18]
unit2SS (21718,) int64 None (21718,) Electrodes involved with these spike events
[22 23]
unit3SS (12446,) int64 None (12446,) Electrodes involved with these spike events
[29]
unit4SS (7885,) int64 None (7885,) Electrodes involved with these spike events
[32]
['filtering', 'group', 'group_name', 'id', 'imp', 'location', 'x', 'y', 'z']
[1 2 3 4 5] [62 63 64]
311.812040462
```

**Agent calls Bash**

```bash
sed -n 47,74p zhu2023.py; python3 -c "
import json;nb=json.load(open('reproduce_zhu_2023.ipynb'));print(nb['metadata']); c=nb['cells'];print(len(c)); print(''.join(c[0]['source'])[:1500]); print(''.join(c[1]['source'])[:1500])"
```

```
def list_assets():
    """All assets of the pinned version, from the DANDI API."""
    url = f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=1000"
    out = []
    while url:
        page = json.load(urllib.request.urlopen(url))
        out += page["results"]
        url = page["next"]
    return out


def asset_url(asset_id):
    return f"{API}/assets/{asset_id}/download/"


def _s(x):
    x = x[()]
    if isinstance(x, np.ndarray):
        x = x.tolist()
        return [v.decode() if isinstance(v, bytes) else v for v in x]
[... 41 more lines not kept]
```

**Agent**

Writing the per-file reader and timing it on all 289 files before building the notebook.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/ef && cat > $TMPDIR/ef/reader.py <<'E'
import re, h5py, remfile, numpy as np, pandas as pd
import zhu2023 as z

def read_file(a):
    """Metadata, trial ids and, per units-table row and per SpikeEventSeries, what the checks need."""
    for k in range(4):
        try:
            f = h5py.File(remfile.File(z.asset_url(a["asset_id"])), "r")
            break
        except Exception:
            if k == 3:
                raise
    tr = f["intervals/trials"]
    ids = tr["id"][:]
    pt = tr["PhotostimulationType"][:]
    meta = dict(path=a["path"], subject=z._s(f["general/subject/subject_id"]),
                genotype=z._s(f["general/subject/genotype"]),
                experiment=z._s(f["general/experiment_description"]).split("\n")[0],
                n_trials=len(ids), n_stim_trials=int((pt == 1).sum()),
                units_columns=sorted(f["units"].keys()),
                n_electrodes=len(f["general/extracellular_ephys/electrodes/id"]))
    # units table: each row's spikes carry the trial id of the trial they fall in
    idx = f["units/spike_times_index"][:]
    st, trl = f["units/spike_times"], f["units/trials"]
    rows = []
    a0 = 0
    for b in idx:
        n = b - a0
        if n:
            head, tail = trl[a0:a0 + min(n, 200)], trl[max(a0, b - 200):b]
            fin_h, fin_t = head[np.isfinite(head)], tail[np.isfinite(tail)]
            if len(fin_h) == 0 or len(fin_t) == 0:  # read the whole column only when its ends are NaN
                x = trl[a0:b]
                fin_h = fin_t = x[np.isfinite(x)]
            rows.append(dict(path=a["path"], n_spikes=int(n), first_trial=fin_h.min() if len(fin_h) else np.nan,
                             last_trial=fin_t.max() if len(fin_t) else np.nan,
                             t_first=float(st[a0]), t_last=float(st[b - 1])))
        a0 = b
    series = []
    for name, g in f["analysis"].items():
        e = g["electrodes"][:]
        series.append(dict(path=a["path"], series=name, comments=g.attrs.get("comments", ""),
                           n_spikes=len(e), el_min=int(e.min()) if len(e) else -1,
                           el_max=int(e.max()) if len(e) else -1))
    f.close()
    return meta, rows, series
E
cp $TMPDIR/ef/reader.py . && $TMPDIR/dev/bin/python - <<'E'
import time, zhu2023 as z
from concurrent.futures import ThreadPoolExecutor
from reader import read_file
A=sorted(z.list_assets(), key=lambda a:a['path'])
t=time.time()
with ThreadPoolExecutor(12) as ex: out=list(ex.map(read_file, A[:24]))
print(time.time()-t)
import pandas as pd
print(pd.DataFrame([m for m,_,_ in out])[['path','n_trials','n_electrodes','experiment','n_stim_trials']].to_string())
S=pd.DataFrame([s for _,_,ss in out for s in ss]); print((S.el_max>=S.path.map({m['path']:m['n_electrodes'] for m,_,_ in out})).sum(), len(S))
E
rm reader.py
```

```
61.08006405830383
                                                           path  n_trials  n_electrodes                                          experiment  n_stim_trials
0   sub-BAYLORNL23/sub-BAYLORNL23_ses-20190225_ecephys+ogen.nwb       258            52  experimentType: behavior, extracellular, photostim             41
1   sub-BAYLORNL23/sub-BAYLORNL23_ses-20190226_ecephys+ogen.nwb       207            48  experimentType: behavior, extracellular, photostim             41
2   sub-BAYLORNL23/sub-BAYLORNL23_ses-20190228_ecephys+ogen.nwb       273            55  experimentType: behavior, extracellular, photostim             17
3   sub-BAYLORNL23/sub-BAYLORNL23_ses-20190301_ecephys+ogen.nwb       259            59  experimentType: behavior, extracellular, photostim              0
4   sub-BAYLORNL23/sub-BAYLORNL23_ses-20190318_ecephys+ogen.nwb       290            50  experimentType: behavior, extracellular, photostim              0
5   sub-BAYLORNL23/sub-BAYLORNL23_ses-20190319_ecephys+ogen.nwb       206            64  experimentType: behavior, extracellular, photostim              0
6   sub-BAYLORNL23/sub-BAYLORNL23_ses-20190320_ecephys+ogen.nwb       213            51  experimentType: behavior, extracellular, photostim              0
7   sub-BAYLORNL23/sub-BAYLORNL23_ses-20190321_ecephys+ogen.nwb       251            51  experimentType: behavior, extracellular, photostim              0
8   sub-BAYLORNL24/sub-BAYLORNL24_ses-20190130_ecephys+ogen.nwb       223            46  experimentType: behavior, extracellular, photostim             41
9   sub-BAYLORNL24/sub-BAYLORNL24_ses-20190131_ecephys+ogen.nwb       310            60  experimentType: behavior, extracellular, photostim             50
10  sub-BAYLORNL24/sub-BAYLORNL24_ses-20190201_ecephys+ogen.nwb       134            64  experimentType: behavior, extracellular, photostim              0
11  sub-BAYLORNL24/sub-BAYLORNL24_ses-20190205_ecephys+ogen.nwb       325            40  experimentType: behavior, extrace
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls entries/*/earlier_findings.ipynb 2>/dev/null | head; f=$(ls entries/*/earlier_findings.ipynb 2>/dev/null | head -1); [ -n "$f" ] && python3 -c "
import json,sys;nb=json.load(open('$f'))
for c in nb['cells']: print('---',c['cell_type'],c['metadata'].get('tags')); print(''.join(c['source'])[:700])
"; grep -l "earlier_findings" entries/*/entry.yaml | head -3
```

```
entries/amjad-2025/earlier_findings.ipynb
entries/asari-2009/earlier_findings.ipynb
entries/calvigioni-2023/earlier_findings.ipynb
entries/choi-2025/earlier_findings.ipynb
entries/churchland-2012/earlier_findings.ipynb
entries/fujisawa-2008/earlier_findings.ipynb
entries/gao-2018/earlier_findings.ipynb
entries/grosmark-2016/earlier_findings.ipynb
entries/huszar-2022/earlier_findings.ipynb
entries/kim-2022/earlier_findings.ipynb
--- markdown None
# Earlier findings of amjad-2025-01, checked on version 0.261120.1306

The earlier attempt (amjad-2025-01) tested version 0.261012.0921 of
[DANDI:002013](https://dandiarchive.org/dandiset/002013/0.261120.1306). This notebook checks, on version
0.261120.1306, each of its findings that the blind attempt amjad-2025-02 did not report. Each section opens
with the earlier statement. Findings 3, 4, 11, 12, 14 and the cl3 and 8000 Hz parts of 13 are reported by
amjad-2025-02 itself and are not checked here. The loading helpers are those of `amjad.py`.
--- code ['sanity']
import numpy as np
[... 173 more lines not kept]
```

**Agent**

Good precedent: amjad-2025 checks the unreported parts of a partly matched finding too. Looking at an existing reconciliation block and the schema.

**Agent calls Bash**

```bash
grep -n "reconciliation:" -A60 attempts/amjad-2025-02.yaml | head -90; grep -A6 "notebooks:" entries/amjad-2025/entry.yaml
```

```
544:reconciliation:
545-  earlier: amjad-2025-01
546-  date: '2026-11-25'
547-  blind: false
548-  blind_note: The author saw no record, entry, notebook or transcript of amjad-2025-01, but it saw summaries of that
549-    attempt's results through two texts left in its checkout. The claims file's opening comment, written by the earlier
550-    author after its data check, says that the events repeat about five times, that the raw 09/26/2024 ephys and Monkey
551-    P's spikes are offset from the trial clock, and that the raw FSCV could not be matched to the trial-aligned traces
552-    and shows no reward contrast (earlier findings 1, 6, 8 and 9); the author's report says it read this before its
553-    own analysis (transcripts/amjad-2025/author-report.md, "Earlier results"). The release notes of 0.261120.1306,
554-    printed in its data check, list the problems "found by a reproduction attempt" and their fixes (earlier findings
555-    1 and 5 to 10, and part of 13) and the known gaps. The three lines printed by tools/blind.sh audit are a link to
556-    the pilot notes and the run's own URL.
557-  findings:
558-  - finding: 1
559-    status: fixed
560-    note: Each event is now stored once, in time order, in both Monkey T sessions (19158 stored and 19158 distinct
561-      times in 09/13/2024, 15437 and 15437 in 09/26/2024; earlier_findings.ipynb, finding 1).
562-  - finding: 2
563-    status: still_present
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json;s=json.load(open('schemas/attempt.schema.json'))
import pprint
r=s['properties']['reconciliation']; print(json.dumps(r,indent=1)[:5000])
print(json.dumps(s['properties']['findings'],indent=1)[:600])
"; grep -n "found" schemas/attempt.schema.json | head
```

```
{
 "description": "A repeat attempt's comparison with the attempt before it, written by the reconcile step once this attempt, made blind, has been verified (docs/protocol.md, \"Repeat attempts\"). A finding of this attempt that no item of `findings` points at is new.",
 "type": "object",
 "additionalProperties": false,
 "required": [
  "earlier",
  "date",
  "blind",
  "findings"
 ],
 "properties": {
  "earlier": {
   "description": "The id of the attempt compared with.",
   "type": "string"
  },
  "date": {
   "type": "string",
   "format": "date"
  },
  "blind": {
[... 152 more lines not kept]
```

**Agent calls Bash**

```bash
grep -rn "found: on_prompt" -B10 attempts/*.yaml | head -40
```

```
attempts/amjad-2025-02.yaml-278-    clock (raw against LFP at lag 0 to 1 ms, raw FSCV against the trial-aligned table within 0.1 s), Monkey P's
attempts/amjad-2025-02.yaml-279-    spikes lie on its raw signal within 0.1 ms, the events are stored once each, and the trial selections of 09/26/2024
attempts/amjad-2025-02.yaml-280-    match the paper's Zenodo lists except the last trial.
attempts/amjad-2025-02.yaml-281-- kind: other
attempts/amjad-2025-02.yaml-282-  about: paper
attempts/amjad-2025-02.yaml-283-  statement: In the paper's Zenodo deposit the file 09262024_c3bs-c3a_data_trial35bigrewardexample.mat stores the
attempts/amjad-2025-02.yaml-284-    time axis in the field meant for the example LFP (trial35bigrewardata equals trial35bigrewardataTS), so the
attempts/amjad-2025-02.yaml-285-    example trace of Figure 3B is not deposited.
attempts/amjad-2025-02.yaml-286-- kind: metadata_insufficient
attempts/amjad-2025-02.yaml-287-  severity: minor
attempts/amjad-2025-02.yaml:288:  found: on_prompt
--
attempts/asari-2009-02.yaml-1090-    s); Eq. 43 gives time constants of 1.2 to 2.3 s and 1 - Q gives 1.01 to 1.05 s. Question for the authors:
attempts/asari-2009-02.yaml-1091-    does Figure 4 plot Eq. 43 or 1 - Q(t)?'
attempts/asari-2009-02.yaml-1092-- kind: paper_inconsistency
attempts/asari-2009-02.yaml-1093-  statement: The Results give 73/110 frequency probes as 64.6%; 73/110 is 66.4%, and 64.6% is the AM figure
attempts/asari-2009-02.yaml-1094-    (62/96).
attempts/asari-2009-02.yaml-1095-- kind: metadata_error
attempts/asari-2009-02.yaml-1096-  statement: Summary.mat lists two cells, 20060314-ha1-001 and 20060320-ha3-003, in both the natural-sound
attempts/asari-2009-02.yaml-1097-    group and the synthetic-sound group, and lists their tuning-curve file (-001) under each, so a count
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 286,296p attempts/amjad-2025-02.yaml; date -u
```

```
- kind: metadata_insufficient
  severity: minor
  found: on_prompt
  statement: The trials tables of both Monkey T sessions hold only 60 s windows around each trial start and one tag,
    with no trial conditions, so the conditions must be decoded from the event codes. Session 09/13/2024 has no
    small-reward code (100), and codes 35 and 36 are labelled 'right cue reward condition 1' and '2' without saying
    that they mark large and small reward, which they do in all 303 successful forced trials (164 and 139).
verifications:
- date: '2026-11-24'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
Fri Dec 11 06:48:53 UTC 2026
```

**Agent**

Writing the notebook: a sanity cell that reads all 289 files once, then sections for earlier findings 3 and 6, and the unreported parts of findings 4, 7 and 8.

**Agent calls Bash**

```bash
cat > $TMPDIR/ef/build.py <<'PYEOF'
import nbformat as nbf
cells = []
def md(s): cells.append(nbf.v4.new_markdown_cell(s.strip("\n")))
def code(s, tags=None):
    c = nbf.v4.new_code_cell(s.strip("\n"))
    if tags:
        c.metadata["tags"] = tags
    cells.append(c)

md("""
# Earlier findings of zhu-2023-01, checked on version 0.230826.0140

The earlier attempt (zhu-2023-01) and the blind attempt (zhu-2023-02) both tested version 0.230826.0140 of
[DANDI:000572](https://dandiarchive.org/dandiset/000572/0.230826.0140). This notebook checks, on that version,
the findings of zhu-2023-01 that zhu-2023-02 did not report (3 and 6), and the parts of findings 4, 7 and 8 that
its findings do not state. Each section opens with the earlier statement. Findings 1, 2, 5 and 9 to 11 and the
other parts of 4, 7 and 8 are reported by zhu-2023-02 itself and are not checked here. The file list and the
streaming helpers are those of `zhu2023.py`.
""")

code('''
import time
from concurrent.futures import ThreadPoolExecutor

import h5py
import numpy as np
import pandas as pd
import remfile

import zhu2023 as z

print("dandiset", z.DANDISET, "version", z.VERSION)
assets = sorted(z.list_assets(), key=lambda a: a["path"])
OUTCOME_COLS = ["HitR", "HitL", "ErrR", "ErrL", "NoLickR", "NoLickL", "LickEarly"]


def read_file(a):
    """Metadata and trial times of one file; per units-table row its first and last trial id
    and spike times; per SpikeEventSeries its label and the range of its electrode references."""
    for k in range(4):
        try:
            f = h5py.File(remfile.File(z.asset_url(a["asset_id"])), "r")
            break
        except Exception:
            if k == 3:
                raise
    tr = f["intervals/trials"]
    ids = tr["id"][:]
    cue = tr["CueTime"][:]
    trials = pd.DataFrame(dict(path=a["path"], pole_in=tr["PoleInTime"][:], pole_out=tr["PoleOutTime"][:],
                               cue0=cue[:, 0], cue1=cue[:, 1], ptype=tr["PhotostimulationType"][:]))
    meta = dict(path=a["path"], subject=z._s(f["general/subject/subject_id"]),
                genotype=z._s(f["general/subject/genotype"]),
                experiment=z._s(f["general/experiment_description"]).split("\\n")[0],
                n_trials=len(ids), id_min=int(ids.min()), id_max=int(ids.max()),
                n_stim_trials=int((trials.ptype == 1).sum()),
                units_columns=", ".join(sorted(f["units"].keys())),
                n_electrodes=len(f["general/extracellular_ephys/electrodes/id"]),
                outcome_descriptions={c: tr[c].attrs.get("description") for c in OUTCOME_COLS},
                cue_description=tr["CueTime"].attrs.get("description"))
    # each spike carries the id of its trial (units table, `trials`); spikes are in time order,
    # so the first and last finite ids of a row give its range
    idx = f["units/spike_times_index"][:]
    st, trl = f["units/spike_times"], f["units/trials"]
    rows, a0 = [], 0
    for b in idx:
        if b > a0:
            head, tail = trl[a0:min(b, a0 + 200)], trl[max(a0, b - 200):b]
            head, tail = head[np.isfinite(head)], tail[np.isfinite(tail)]
            if len(head) == 0 or len(tail) == 0:
                x = trl[a0:b]
                head = tail = x[np.isfinite(x)]
            rows.append(dict(path=a["path"], n_spikes=int(b - a0),
                             first_trial=head.min() if len(head) else np.nan,
                             last_trial=tail.max() if len(tail) else np.nan,
                             t_first=float(st[a0]), t_last=float(st[b - 1])))
        a0 = b
    series = []
    for name, g in f["analysis"].items():
        e = g["electrodes"][:]
        series.append(dict(path=a["path"], series=name, comments=g.attrs.get("comments", ""),
                           n_spikes=len(e), el_min=int(e.min()), el_max=int(e.max())))
    f.close()
    return meta, trials, rows, series


t0 = time.time()
with ThreadPoolExecutor(12) as ex:
    out = list(ex.map(read_file, assets))
meta = pd.DataFrame([o[0] for o in out])
trials = pd.concat([o[1] for o in out], ignore_index=True)
rows = pd.DataFrame([r for o in out for r in o[2]]).merge(meta[["path", "subject", "n_trials", "id_min"]], on="path")
series = pd.DataFrame([s for o in out for s in o[3]]).merge(meta[["path", "n_electrodes"]], on="path")
meta["task"] = ~meta.genotype.str.contains("Sim1")
task = set(meta.path[meta.task])
print(f"{len(meta)} files read in {time.time() - t0:.0f} s: {meta.task.sum()} task files from "
      f"{meta.subject[meta.task].nunique()} mice, {(~meta.task).sum()} Sim1 files")
print("trial ids run from 1 to the number of trials in every file:",
      bool(((meta.id_min == 1) & (meta.id_max == meta.n_trials)).all()))
print("units-table rows:", len(rows), "(task files", int(rows.path.isin(task).sum()), "); SpikeEventSeries:", len(series),
      "; rows with a spike count equal to a series of their file:",
      int(rows.merge(series, on=["path", "n_spikes"]).drop_duplicates(["path", "n_spikes", "t_first"]).shape[0]))
print("trials in task files:", int(trials.path.isin(task).sum()))
''', tags=["sanity"])

md("""
## Finding 3

Earlier statement: "Units are recorded over part of a session only (37% of unit rows span less than half of their
session's trials), and the units table does not say over which trials. It can be read only from the per-spike trial
ids. Analysing every trial of the session lowers the counts of selective units from 40, 127 and 388 to 25, 96 and 265."

The span of a row is the share of its file's trials from its first to its last trial id. Rows of the task files.
""")

code('''
r = rows[rows.path.isin(task)].copy()
r["span"] = (r.last_trial - r.first_trial + 1) / r.n_trials
r["outside"] = r.n_trials - (r.last_trial - r.first_trial + 1)
r["rate_in_span"] = r.n_spikes / (r.t_last - r.t_first)
short = r[r.span < 0.5]
print(f"rows spanning less than half of their file's trials: {len(short)} of {len(r)} ({len(short) / len(r):.1%})")
print("span quantiles (10, 25, 50, 75, 90%):", np.round(r.span.quantile([.1, .25, .5, .75, .9]).values, 3))
print(f"those rows: median {short.outside.median():.0f} trials with no spike outside the span; "
      f"median rate within the span {short.rate_in_span.median():.1f} Hz, "
      f"{(short.rate_in_span > 5).mean():.1%} above 5 Hz")
print("units-table columns (the same in every file):", meta.units_columns.unique())
print("SpikeEventSeries descriptions say nothing of the trials either; labels:", series.comments.value_counts().to_dict())
ex = short.sort_values("n_spikes").iloc[-1]
print(f"example, {ex.path}: {ex.n_spikes} spikes, trial ids {ex.first_trial:.0f} to {ex.last_trial:.0f} "
      f"of {ex.n_trials} ({ex.rate_in_span:.1f} Hz within them, none in the {ex.outside:.0f} other trials)")
''', tags=["earlier-finding-3"])

md("""
## Finding 6

Earlier statement: "The electrodes references of the SpikeEventSeries in analysis point at rows past the end of the
electrodes table in the file shown (row 52 of a 52-row table), and pynwb warns that they are out of bounds."
""")

code('''
bad = series[series.el_max >= series.n_electrodes]
print(f"SpikeEventSeries referring past the end of their file's electrodes table: {len(bad)} of {len(series)}, "
      f"in {bad.path.nunique()} of {series.path.nunique()} files")
print("electrodes table rows per file:", meta.n_electrodes.min(), "to", meta.n_electrodes.max(),
      "; largest reference:", series.el_max.max(), "; any negative:", bool((series.el_min < 0).any()))
print(bad[["path", "series", "el_max", "n_electrodes"]].head(5).to_string(index=False))
''', tags=["earlier-finding-6"])

md("""
## Finding 4, the part not reported by zhu-2023-02

Earlier statement: "The PhotostimulationType description is that of an ALM photoinhibition experiment (left or right
ALM, 800 ms from delay onset), but the files hold cerebellar photostimulation of 0.4 s starting at the sample or the
delay epoch. The trial table does not say which epoch was stimulated; the laser trace shows it, except in sessions where
the trace is all NaN and the AOM input constant (4,279 of 11,470 photostimulation trials in 150 sessions show no light
in the sample or delay window). experiment_description disagrees with the trial tables on whether a session has
photostimulation in 50 sessions."

The description and the laser trace are reported by zhu-2023-02 (its findings 3 and 15); the experiment_description
part is checked here.
""")

code('''
tm = meta[meta.task]
print(pd.crosstab(tm.experiment, tm.n_stim_trials > 0, colnames=["file has photostimulation trials"]))
names_photostim = tm.experiment.str.contains("photostim")
print("task files whose experiment_description and trial table disagree on photostimulation:",
      int((names_photostim != (tm.n_stim_trials > 0)).sum()))
''', tags=["earlier-finding-4"])

md("""
## Findings 7 and 8, the parts not reported by zhu-2023-02

Finding 7, earlier statement: "Several fields are described only by their names. Whether a unit row is a simple or a
complex spike train is given only by the name of its waveform series, which must be matched to the row by spike count;
the outcome columns (HitR, ErrL and so on) have their names as their descriptions; CueTime has two undocumented
columns, the first NaN in 3,850 trials; and 14.8% of trials have a sample or delay epoch other than 1.3 s (delays of
1.2 and 2.55 s, among others), which nothing explains."

Finding 8, earlier statement: "Counts differ from the paper's. The dandiset has 264 behaviour sessions (paper 271),
1,451 single units (1,366) and 250 Purkinje cells (244). One mouse, BAYLORNL58Z (17 sessions, 86 units), has a genotype
with 0 copies of Pcp2-cre, where the paper reports L7-cre x Ai32 mice; without it there are 1,365 units from 35 mice."

zhu-2023-02 reports the CueTime columns and a 1.2 s delay (its finding 10), a cell-type label on the series (its
finding 4) and the counts (its finding 8). The outcome column descriptions, the units table's link to the series, the
epoch lengths over all files and the BAYLORNL58Z genotype are checked here.
""")

code('''
desc = pd.DataFrame(list(tm.outcome_descriptions))
print("outcome columns whose description is their own name, in every task file:",
      [c for c in OUTCOME_COLS if (desc[c] == c).all()])
print("CueTime description:", tm.cue_description.unique())
tt = trials[trials.path.isin(task)]
print("CueTime first column NaN in", int(tt.cue0.isna().sum()), "of", len(tt), "trials")
samp, dly = tt.pole_out - tt.pole_in, tt.cue1 - tt.pole_out
odd = ~(((samp - 1.3).abs() < 0.05) & ((dly - 1.3).abs() < 0.05))
print(f"trials whose sample or delay epoch is not 1.3 s within 50 ms (NaN counted as not): {int(odd.sum())} of {len(tt)} "
      f"({odd.mean():.1%}); with all three times set: {int((odd & samp.notna() & dly.notna()).sum())}")
print("delay lengths (s) other than 1.3:", dly[odd].round(2).value_counts().head(6).to_dict())
print("units table: no column names the unit or says SS or CS; columns", tm.units_columns.unique())
g = meta[meta.subject == "BAYLORNL58Z"]
print("BAYLORNL58Z genotype:", g.genotype.unique(), "; files", len(g), "; SS series",
      int(series[series.path.isin(g.path) & series.series.str.endswith("SS")].shape[0]))
''', tags=["earlier-finding-7-8"])

nb = nbf.v4.new_notebook(cells=cells)
nb.metadata = {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
               "language_info": {"name": "python", "version": "3.13.18"}}
nbf.write(nb, "entries/zhu-2023/earlier_findings.ipynb")
PYEOF
$TMPDIR/dev/bin/python $TMPDIR/ef/build.py && cd entries/zhu-2023 && date -u && $TMPDIR/dev/bin/jupyter nbconvert --to notebook --execute earlier_findings.ipynb --output-dir $TMPDIR/ef --ExecutePreprocessor.timeout=3600 2>&1 | tail -3; date -u
```

```
Fri Dec 11 06:49:48 UTC 2026
[NbConvertApp] Converting notebook earlier_findings.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 19923 bytes to /tmp/claude-1001/ef/earlier_findings.ipynb
Fri Dec 11 07:00:22 UTC 2026
```

**Agent calls Bash**

```bash
python3 -c "
import json;nb=json.load(open('$TMPDIR/ef/earlier_findings.ipynb'))
for c in nb['cells']:
  if c['cell_type']=='code':
    print('--',c['metadata'].get('tags'))
    for o in c.get('outputs',[]): print(o.get('text', o.get('data',{}).get('text/plain','')) if 'ename' not in o else (o['ename'],o['evalue']))
"
```

```
-- ['sanity']
['dandiset 000572 version 0.230826.0140\n']
['/tmp/claude-1001/ipykernel_9/2399782947.py:47: RuntimeWarning: overflow encountered in scalar subtract\n', '  head, tail = trl[a0:min(b, a0 + 200)], trl[max(a0, b - 200):b]\n']
['289 files read in 628 s: 264 task files from 36 mice, 25 Sim1 files\n', 'trial ids run from 1 to the number of trials in every file: True\n', 'units-table rows: 1966 (task files 1701 ); SpikeEventSeries: 1966 ; rows with a spike count equal to a series of their file: 1966\n', 'trials in task files: 91901\n']
-- ['earlier-finding-3']
["rows spanning less than half of their file's trials: 585 of 1701 (34.4%)\n", 'span quantiles (10, 25, 50, 75, 90%): [0.216 0.388 0.712 0.991 0.994]\n', 'those rows: median 252 trials with no spike outside the span; median rate within the span 41.9 Hz, 81.2% above 5 Hz\n', 'units-table columns (the same in every file): <StringArray>\n', "['id, spike_times, spike_times_index, trials, trials_index']\n", 'Length: 1, dtype: str\n', "SpikeEventSeries descriptions say nothing of the trials either; labels: {'cellType: PCSimpleSpikes': 1466, 'cellType: DefinedPC': 500}\n", 'example, sub-BAYLORNL59Z/sub-BAYLORNL59Z_ses-20210119_ecephys+ogen.nwb: 331575 spikes, trial ids 576 to 822 of 822 (126.3 Hz within them, none in the 575 other trials)\n']
-- ['earlier-finding-6']
["SpikeEventSeries referring past the end of their file's electrodes table: 372 of 1966, in 289 of 289 files\n", 'electrodes table rows per file: 7 to 64 ; largest reference: 64 ; any negative: False\n', '                                                       path   series  el_max  n_electrodes\n', 'sub-BAYLORNL23/sub-BAYLORNL23_ses-20190225_ecephys+ogen.nwb  unit5SS      52            52\n', 'sub-BAYLORNL23/sub-BAYLORNL23_ses-20190226_ecephys+ogen.nwb unit13SS      48            48\n', 'sub-BAYLORNL23/sub-BAYLORNL23_ses-20190228_ecephys+ogen.nwb  unit5SS      55            55\n', 'sub-BAYLORNL23/sub-BAYLORNL23_ses-20190301_ecephys+ogen.nwb unit17
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
$TMPDIR/dev/bin/python - <<'E'
import zhu2023 as z, h5py, remfile, numpy as np
A=sorted(z.list_assets(), key=lambda a:a['path'])
tot=0; nonmono=0; short=0; n=0
for a in A[::25]:
    f=h5py.File(remfile.File(z.asset_url(a['asset_id'])),'r')
    idx=f['units/spike_times_index'][:].astype(int); trl=f['units/trials'][:]; nt=len(f['intervals/trials/id'])
    a0=0
    for b in idx:
        x=trl[a0:b]; xf=x[np.isfinite(x)]
        nonmono+= int(np.any(np.diff(xf)<0)); n+=1
        sp=(xf.max()-xf.min()+1)/nt; short+= sp<0.5
        # alternative: fraction of trials with at least one spike
        a0=b
    els=[f['analysis'][k]['electrodes'][:] for k in f['analysis']]
    print(a['path'][:40], 'min ref', min(e.min() for e in els), 'max', max(e.max() for e in els), 'rows', len(f['general/extracellular_ephys/electrodes/id']), 'ids', f['general/extracellular_ephys/electrodes/id'][:3])
print('rows',n,'nonmonotone',nonmono,'short',short)
E
```

```
sub-BAYLORNL23/sub-BAYLORNL23_ses-201902 min ref 10 max 52 rows 52 ids [1 2 3]
sub-BAYLORNL27/sub-BAYLORNL27_ses-201907 min ref 50 max 55 rows 55 ids [1 2 3]
sub-BAYLORNL29/sub-BAYLORNL29_ses-201906 min ref 1 max 51 rows 51 ids [1 2 3]
sub-BAYLORNL35Z/sub-BAYLORNL35Z_ses-2019 min ref 33 max 33 rows 33 ids [1 2 3]
sub-BAYLORNL46Z/sub-BAYLORNL46Z_ses-2020 min ref 20 max 64 rows 64 ids [1 2 3]
sub-BAYLORNL49Z/sub-BAYLORNL49Z_ses-2020 min ref 23 max 62 rows 62 ids [1 2 3]
sub-BAYLORNL54Z/sub-BAYLORNL54Z_ses-2020 min ref 30 max 39 rows 39 ids [1 2 3]
sub-BAYLORNL58Z/sub-BAYLORNL58Z_ses-2020 min ref 47 max 49 rows 49 ids [1 2 3]
sub-BAYLORZJA01/sub-BAYLORZJA01_ses-2021 min ref 52 max 55 rows 55 ids [1 2 3]
sub-BAYLORZJA05/sub-BAYLORZJA05_ses-2021 min ref 11 max 18 rows 18 ids [1 2 3]
sub-BAYLORZJC01/sub-BAYLORZJC01_ses-2021 min ref 12 max 61 rows 61 ids [1 2 3]
sub-BAYLORZJP01/sub-BAYLORZJP01_ses-2023 min ref 4 max 29 rows 29 ids [1 2 3]
rows 96 nonmonotone 0 short 22
```

**Agent calls Bash**

```bash
cd $TMPDIR/ef && python3 - <<'E'
s=open('build.py').read()
s=s.replace('    for b in idx:\n        if b > a0:','    for b in idx.astype(int):\n        if b > a0:')
old='''print(bad[["path", "series", "el_max", "n_electrodes"]].head(5).to_string(index=False))
\'\'\', tags=["earlier-finding-6"])
'''
new='''print(bad[["path", "series", "el_max", "n_electrodes"]].head(5).to_string(index=False))
top = series.groupby("path").agg(el_max=("el_max", "max"), el_min=("el_min", "min"), n=("n_electrodes", "first"))
print(f"files whose largest reference equals the number of rows: {int((top.el_max == top.n).sum())} of {len(top)}; "
      f"series referring to row 0: {int((series.el_min == 0).sum())}")
\'\'\', tags=["earlier-finding-6"])
'''
assert old in s; s=s.replace(old,new)
# result markdown after each code cell
adds={
'tags=["earlier-finding-3"])\n': 'md("""\nA third of the unit rows span less than half of their file\'s trials, and most of them fire tens of spikes per second\nwithin their span and none outside it, so they were not recorded over the rest of the session. The units table holds\nonly spike times and per-spike trial ids, and nothing else gives a unit\'s trials. Still present.\n""")\n',
'tags=["earlier-finding-6"])\n': 'md("""\nThe references still point past the end of the electrodes table, now seen in every file. The largest reference equals\nthe number of rows and no series refers to row 0, so the references look like 1-based electrode ids where NWB expects\n0-based row indices. Still present.\n""")\n',
'tags=["earlier-finding-4"])\n': 'md("""\nexperiment_description still disagrees with the trial tables on photostimulation in 50 task files. Still present.\n""")\n',
'tags=["earlier-finding-7-8"])\n': 'md("""\nThe outcome columns are still described by their names, the units table still has no column saying which unit or\nspike kind a row is, CueTime\'s first column is NaN in 3,850 trials, 14.8% of trials have a sample or delay epoch other\nthan 1.3 s, and BAYLORNL58Z still has 0 copies of Pcp2-cre in its genotype. Still present.\n""")\n',
}
for k,v in adds.items():
    assert k in s; s=s.replace(k,k+'\n'+v,1)
open('build.py','w').write(s)
E
$TMPDIR/dev/bin/python build.py && grep -c "md(" build.py; date -u
```

```
10
Fri Dec 11 07:01:19 UTC 2026
Shell cwd was reset to
```

**Agent**

Notebook written. Adding it to `entry.yaml`.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/zhu-2023/entry.yaml",
 "old_string": "  runtime_minutes: 28\nhelpers:",
 "new_string": "  runtime_minutes: 28\n- path: earlier_findings.ipynb\n  title: Earlier findings of zhu-2023-01 checked on version 0.230826.0140\n  runtime_minutes: 11\nhelpers:"
}
```

```
The file entries/zhu-2023/entry.yaml has been updated successfully.
```

**Agent calls Bash**

```bash
python tools/entry.py check entries/zhu-2023 2>&1 | tail -15
```

```
0 error(s)
```

**Agent calls Bash**

```bash
grep -n "def cmd_lock\|def lock" -A40 tools/entry.py | head -70
```

```
535:def lock(entry_dir: Path, version: str | None = None) -> int:
536-    """Pin every package, with its hashes, for the entry's Python version, which entry.yaml then records."""
537-    version = version or python_of(entry_dir)
538-    r = subprocess.run(["uv", "pip", "compile", "--quiet", "--generate-hashes", "--python-version", version,
539-                        "requirements.in", "-o", "requirements.lock.txt"], cwd=entry_dir)
540-    if r.returncode == 0:
541-        set_python(entry_dir, version)
542-        print(f"wrote {entry_dir.name}/requirements.lock.txt (Python {version}, with hashes)")
543-    return r.returncode
544-
545-
546-def tagged_outputs(notebook: Path) -> dict[str, str]:
547-    """The text each claim-tagged cell of an executed notebook printed, by tag."""
548-    import nbformat
549-    nb = nbformat.read(notebook, as_version=4)
550-    out = {}
551-    for cell in nb.cells:
552-        for tag in cell.get("metadata", {}).get("tags", []):
553-            if tag.startswith("claim:"):
554-                text = []
[... 21 more lines not kept]
```

**Agent**

`uv pip compile` keeps existing pins, so locking should leave the file unchanged. Running it and confirming.

**Agent calls Bash**

```bash
python tools/entry.py lock entries/zhu-2023 2>&1 | tail -3; git diff --stat entries/zhu-2023
```

```
wrote zhu-2023/requirements.lock.txt (Python 3.13, with hashes)
 entries/zhu-2023/entry.yaml | 3 +++
 1 file changed, 3 insertions(+)
```

**Agent**

Lock file unchanged. Starting the clean run of the entry (both notebooks, about 40 minutes) and, alongside, pulling the claim cells I need for the outcome diagnoses.

**Agent calls Bash**

```bash
date -u; python tools/entry.py run entries/zhu-2023 2>&1 | tail -15; date -u
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
for nbp in ['entries/zhu-2023/reproduce_zhu_2023.ipynb','earlier-entry/reproduce_zhu_2023.ipynb']:
    nb=json.load(open(nbp)); print('#####',nbp)
    for c in nb['cells']:
        t=c['metadata'].get('tags',[])
        if any(x in ('claim:fig2e-selectivity-dynamics','claim:fig2e-response-collapse') for x in t):
            print('---',t); print(''.join(c['source'])[:3500])
E
```

```
Fri Dec 11 07:01:45 UTC 2026
Installed kernelspec registry-zhu-2023 in executed/zhu-2023/.venv/share/jupyter/kernels/registry-zhu-2023
pass  reproduce_zhu_2023.ipynb  (1485 s)
pass  earlier_findings.ipynb  (643 s)
Fri Dec 11 07:37:15 UTC 2026
```

```
##### entries/zhu-2023/reproduce_zhu_2023.ipynb
--- ['claim:fig2e-selectivity-dynamics']
CL = "fig2e-selectivity-dynamics"
def dynamics(U, Tr="all"):
    out = {}
    for ep in ["sample", "delay"]:
        sub = U[(U[f"p_{Tr}_{ep}"] < 0.01) & U.split.notna()]
        tcs = []
        for _, r in sub.iterrows():
            t, d = z.selectivity_timecourse(r)
            tcs.append(r[f"pref_{ep}"] * d)
        out[ep] = (t, np.array(tcs))
    return out
def parts(out):
    t, X = out["sample"]; m = X.mean(0)
    peak_s = m[(t >= 0) & (t < 1.3)].max(); late_s = m[(t >= 2.1) & (t < 2.6)].mean()
    t, X = out["delay"]; m = X.mean(0)
    early_d = m[(t >= 1.3) & (t < 1.8)].mean(); late_d = m[(t >= 2.1) & (t < 2.6)].mean()
    inside = (t >= 1.3) & (t < 2.6); t_peak = t[inside][np.argmax(m[inside])]
    return dict(n_sample=len(out["sample"][1]), sample_peak=peak_s, sample_late_delay=late_s, part1=late_s < peak_s / 2,
[... 127 more lines not kept]
```

**Agent**

Both notebooks pass the clean run (1485 s and 643 s). Checking the executed outputs against the result text I wrote.

**Agent calls Bash**

```bash
ls executed/zhu-2023/; python3 -c "
import json;nb=json.load(open('executed/zhu-2023/earlier_findings.ipynb'))
for c in nb['cells']:
  if c['cell_type']=='code':
    print('--',c['metadata'].get('tags'))
    for o in c.get('outputs',[]): print(''.join(o.get('text', '')) if 'ename' not in o else (o['ename'],o['evalue']))
"; git status --short | grep -v "^??.*\.\(bash\|profile\|git\|idea\|mcp\|ripgrep\|vscode\|zprofile\)" | head
```

```
earlier_findings.ipynb
reproduce_zhu_2023.ipynb
result.json
-- ['sanity']
dandiset 000572 version 0.230826.0140

289 files read in 640 s: 264 task files from 36 mice, 25 Sim1 files
trial ids run from 1 to the number of trials in every file: True
units-table rows: 1966 (task files 1701 ); SpikeEventSeries: 1966 ; rows with a spike count equal to a series of their file: 1966
trials in task files: 91901

-- ['earlier-finding-3']
rows spanning less than half of their file's trials: 585 of 1701 (34.4%)
span quantiles (10, 25, 50, 75, 90%): [0.216 0.388 0.712 0.991 0.994]
those rows: median 252 trials with no spike outside the span; median rate within the span 41.9 Hz, 81.2% above 5 Hz
units-table columns (the same in every file): <StringArray>
['id, spike_times, spike_times_index, trials, trials_index']
Length: 1, dtype: str
SpikeEventSeries descriptions say nothing of the trials either; labels: {'cellType: PCSimpleSpikes': 1466, 'cellType: DefinedPC': 500}
example, sub-BAYLORNL59Z/sub-BAYLORNL59Z_ses-20210119_ecephys+ogen.nwb: 331575 spikes, trial ids 576 to 822 of 822 (126.3 Hz within them, none in the 575 other trials)
[... 40 more lines not kept]
```

**Agent**

Outputs match, except the electrode reference equals the row count in 288 of 289 files, not all. Fixing that sentence in the notebook's markdown in place.

**Agent calls Bash**

```bash
python3 - <<'E'
import json
for p in ['entries/zhu-2023/earlier_findings.ipynb','executed/zhu-2023/earlier_findings.ipynb']:
    nb=json.load(open(p)); n=0
    for c in nb['cells']:
        s=''.join(c['source'])
        if c['cell_type']=='markdown' and 'The largest reference equals' in s:
            s=s.replace('The largest reference equals\nthe number of rows and no series refers to row 0','In 288 of the 289 files the largest\nreference equals the number of rows, and no series refers to row 0')
            c['source']=s; n+=1
    assert n==1
    json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
E
python tools/entry.py check entries/zhu-2023 2>&1 | tail -3
```

```
0 error(s)
```

**Agent**

Notebook done. Now the record: two on-prompt findings (earlier 3 and 6, which become 16 and 17) and the reconciliation block. Checking the end of the record so I insert in the right place.

**Agent calls Bash**

```bash
grep -n "^verifications:\|^[a-z_]*:" attempts/zhu-2023-02.yaml | tail -5; tail -5 attempts/zhu-2023-02.yaml; date -u
```

```
11:entry: zhu-2023
12:provenance:
23:outcomes:
603:findings:
718:verifications:
      a chosen reading. With the total tested and holding and the split untested, partially_reproduced is the right
      outcome. Cell 49 and the proposed reason in the record say this correctly. Not_reproduced would overstate
      it, because the split fails only under readings that are themselves assumptions.'
    response: Outcome changed from reproduced to partially_reproduced and the proposal removed. The conclusion (cell
      49), the summary, the entry README and the claim's notes now give partially reproduced.
Fri Dec 11 07:38:22 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ef/newfindings.yaml <<'E'
- kind: metadata_insufficient
  about: data
  severity: major
  found: on_prompt
  notebook: earlier_findings.ipynb
  output: earlier-finding-3
  statement: Units are recorded over part of a session only, and the files do not say over which trials. 585 of the
    1,701 unit rows of the task files span less than half of their file's trials; within their span they fire at a
    median of 41.9 Hz, and outside it they have no spike in a median of 252 trials. The units table holds only spike
    times and per-spike trial ids, so a unit's trials can be read only from its first and last spike.
- kind: format_error
  about: data
  severity: minor
  found: on_prompt
  notebook: earlier_findings.ipynb
  output: earlier-finding-6
  statement: The electrodes references of the SpikeEventSeries in analysis point past the end of the electrodes table
    in all 289 files (372 of 1,966 series). In 288 files the largest reference equals the number of rows, and no series
    refers to row 0, so the references look like 1-based electrode ids where NWB expects 0-based row indices.
E
cat > $TMPDIR/ef/recon.yaml <<'E'
reconciliation:
  earlier: zhu-2023-01
  date: '2026-12-11'
  blind: true
  findings:
  - finding: 1
    status: still_present
    now: 6
    note: Finding 6 of zhu-2023-02 reports the same gap, no CCF position or lobule for any unit, with only spike times
      and trials in the units table and one craniotomy coordinate and depth per file.
  - finding: 2
    status: still_present
    now: 7
    note: Finding 7 of zhu-2023-02 lists the same missing parts, the ALM recordings, the behaviour-only mapping sessions,
      the videos, the anatomy and the second Sim1 mouse. The missing lick times are stated in its notes on ed8cd-reaction-ignore.
  - finding: 3
    status: still_present
    now: 16
    note: 585 of 1,701 unit rows of the task files (34.4%; the earlier record gives 37%) span less than half of their
      file's trials, firing at a median 41.9 Hz within the span and not at all in a median of 252 other trials, and the
      units table has no column giving a unit's trials (earlier_findings.ipynb, finding 3).
  - finding: 4
    status: still_present
    now: 3
    note: Finding 3 of zhu-2023-02 reports the ALM photoinhibition description of PhotostimulationType and that the epoch
      must be read from the laser trace, and its finding 15 the files whose trace has no reading. experiment_description
      still disagrees with the trial tables on photostimulation in 50 task files (earlier_findings.ipynb, finding 4).
  - finding: 5
    status: still_present
    now: 5
    note: Finding 5 of zhu-2023-02 reports the same two scales of the laser_power trace, near 0.14 in 50 task files of
      eight mice and near 1.7 in 98, against the 0.8 to 1.2 mW of the Methods.
  - finding: 6
    status: still_present
    now: 17
    note: 372 of 1,966 SpikeEventSeries, in all 289 files, refer past the end of their electrodes table; in 288 files the
      largest reference equals the number of rows and none refers to row 0 (earlier_findings.ipynb, finding 6).
  - finding: 7
    status: still_present
    now: 10
    note: Finding 10 of zhu-2023-02 reports the two undocumented CueTime columns and the 1.2 s delay. The other parts
      hold too, the outcome columns described by their names, no units-table column for the unit or spike kind, the
      first CueTime column NaN in 3,850 trials and 14.8% of trials with a sample or delay epoch other than 1.3 s (earlier_findings.ipynb,
      findings 7 and 8).
  - finding: 8
    status: still_present
    now: 8
    note: Finding 8 of zhu-2023-02 reports the same counts against the paper's (1,451 cells and 264 files against 1,366
      units and 271 sessions). BAYLORNL58Z still has 0 copies of Pcp2-cre in its genotype, with 17 files and 86 SS series
      (earlier_findings.ipynb, findings 7 and 8).
  - finding: 9
    status: still_present
    now: 12
    note: Finding 12 of zhu-2023-02 asks the authors which units and trials enter the Figure 2e counts, the question the
      earlier one asks; it does not mention that units are recorded over part of the session.
  - finding: 10
    status: still_present
    now: 11
    note: Finding 11 of zhu-2023-02 asks the same question, which recordings, units and regions make up the 88 neurons of
      Figure 5c, having found 10 cells under its main reading.
  - finding: 11
    status: still_present
    now: 12
    note: Finding 12 of zhu-2023-02 also asks what normalisation was used for the CS z-scores of Figure 7c; it found, as
      the earlier attempt did, that k = 2 has the largest silhouette with one cell split off.
  outcomes:
  - claim: ed2ei-functional-alm-input
    earlier: blocked
    cause: reading
    choice: With no unit positions in the files, whether units may be placed in regions by the lobule their recording
      craniotomy targeted; the earlier attempt blocked the claim, this attempt placed them so (region reading b).
    note: The earlier attempt blocked the claim as metadata_insufficient for lack of unit positions. This attempt assigned
      the 236 cells of the one Sim1 mouse to regions by recording site and found the Kruskal-Wallis test significant with
      the 4 mW trials (P = 0.0055) but not the conjunction pairwise tests (P = 0.12 and 0.22); under region reading a
      every test holds.
    confidence: high
  - claim: fig2e-selective-counts
    earlier: reproduced
    cause: error
    error_in: this
    note: This attempt tests each unit on every trial of its file (zhu2023.py, correct_masks and unit_epoch_table, cell
      claim:fig2e-selective-counts) and finds 27, 101 and 271; the earlier one used each unit's trials from its first to
      its last spike and found 40, 127 and 388, and 25, 96 and 265 over all trials. A third of the unit rows fire at a
      median 41.9 Hz within their span and not at all in a median of 252 other trials (earlier_findings.ipynb, finding
      3), so these trials were not recorded and count here as zero rates, a data problem this attempt did not check.
    supports: reproduced
    confidence: medium
  - claim: fig2e-selectivity-dynamics
    earlier: partially_reproduced
    cause: reading
    choice: With no unit positions in the files, whether part 3 may be tested with units placed in regions by the lobule
      their recording craniotomy targeted; the earlier attempt left it untested, this attempt tested it so.
    note: The earlier attempt found parts 1 and 2 under T a with the claim's seed (sample peak 5.77 Hz against 2.23 Hz
      late in the delay; delay peak at 2.405 s) and left part 3 untested. This attempt found all three under T b (part
      3, 27 of 399 conjunction-site cells delay-selective against 62 of 1,052); under T a its parts 1 and 2 fail (3.77
      against 6.66 Hz; peak at 2.29 s), as its sample-selective and delay-selective cells come from all trials of each
      file (see fig2e-selective-counts).
    confidence: medium
  - claim: fig2e-response-collapse
    earlier: partially_reproduced
    cause: reading
    choice: With no unit positions in the files, whether the lobule part may be tested with units placed in the lobule
      their recording craniotomy targeted; the earlier attempt left it untested, this attempt tested it so.
    note: The first two parts agree, late-delay selectivity 7.64 Hz falling to 1.15 Hz with 47% of delay-and-response
      selective neurons inverting in the earlier attempt, 6.20 Hz to 0.51 Hz and 47% in this one. The earlier attempt
      found response-selective units at 9 of 10 recording sites but did not test the lobule part; this one found them at
      the sites of all 6 sampled lobules.
    supports: reproduced
    confidence: high
  - claim: ed6a-fraction-conjunction
    earlier: blocked
    cause: reading
    choice: With no unit positions in the files, whether units may be placed in regions by the lobule their recording
      craniotomy targeted; the earlier attempt blocked the claim, this attempt placed them so (region reading b).
    note: The earlier attempt blocked the claim and showed, as a variant, 16 of 175 delay-selective units at the lobule
      VII site against 15 of 228 at the lobule IV/V site (P = 0.44). This attempt, by recording site, found 26 of 399 at
      conjunction sites against 75 of 1,052 elsewhere (P 0.68 to 0.98) and no reading with P < 0.05.
    confidence: high
  - claim: fig3c-selectivity-conjunction
    earlier: blocked
    cause: reading
    choice: With no unit positions in the files, whether units may be placed in regions by the lobule their recording
      craniotomy targeted; the earlier attempt blocked the claim, this attempt placed them so (region reading b).
    note: The earlier attempt blocked the claim as metadata_insufficient. This attempt, by recording site, found 26, 38
      and 37 delay-selective cells against 73, 20 and 41, and a Kruskal-Wallis P of 0.84 (no reading below 0.05).
    confidence: high
  - claim: fig7b-ss-selectivity
    earlier: blocked
    cause: reading
    choice: With no unit positions in the files, whether Purkinje cells may be placed in regions by the lobule their recording
      craniotomy targeted; the earlier attempt blocked the claim, this attempt placed them so (region reading b).
    note: The earlier attempt blocked the claim and showed, over all 31 Purkinje cells with SS delay selectivity, 10.08
      Hz in correct trials (P < 0.0001) and -3.96 Hz in error trials (P = 0.13), -5.53 Hz (P = 0.022) with at least 4
      error trials. This attempt, with 8 cells at conjunction sites, found 10.55 Hz (P = 0.0037) and -7.45 Hz (P = 0.25);
      under region reading a, with 16 to 20 cells, both tests hold with E b.
    confidence: high
  - claim: fig7b-cs-no-selectivity
    earlier: blocked
    cause: reading
    choice: With no unit positions in the files, whether Purkinje cells may be placed in regions by the lobule their recording
      craniotomy targeted; the earlier attempt blocked the claim, this attempt placed them so (region reading b).
    note: The earlier attempt blocked the claim with fig7b-ss-selectivity; its variant over all 31 cells gave CS selectivity
      in error trials of 0.16 Hz (P = 0.049), and 0.18 Hz (P = 0.017) with at least 4. This attempt, with 8 cells, found
      0.20 Hz in error trials (P = 0.011), so both attempts see CS error-trial selectivity where it was computed.
    confidence: high
  - claim: fig7d-cs-types-not-localized
    earlier: blocked
    cause: reading
    choice: With no unit positions in the files, whether Purkinje cells may be placed in regions by the lobule their recording
      craniotomy targeted; the earlier attempt blocked the claim, this attempt placed them so (region reading b).
    note: The earlier attempt blocked the claim as metadata_insufficient. This attempt, by recording site, found chi2(10)
      = 7.834, P = 0.645 over 243 Purkinje cells, and P 0.35 to 0.72 under the other region readings, on six k-means
      types that the clustering itself does not prefer.
    confidence: high
E
python3 - <<'E'
import os,re
T=os.environ.get('TMPDIR')
p='attempts/zhu-2023-02.yaml'
s=open(p).read()
nf=open(f'{T}/ef/newfindings.yaml').read()
assert s.count('\nverifications:\n')==1
s=s.replace('\nverifications:\n','\n'+nf.rstrip('\n')+'\nverifications:\n')
s=s.rstrip('\n')+'\n'+open(f'{T}/ef/recon.yaml').read()
open(p,'w').write(s)
import yaml
r=yaml.safe_load(open(p))
print(len(r['findings']), r['findings'][15]['output'], r['findings'][16]['output'])
# check no ': ' within plain scalars of my additions
for line in (nf+open(f'{T}/ef/recon.yaml').read()).splitlines():
    body=re.sub(r'^\s*-?\s*[a-z_]+:\s','',line,count=1)
    if ': ' in body or '—' in body or 'rather' in body: print('BAD',line)
E
python tools/entry.py check entries/zhu-2023 2>&1 | tail -5
```

```
17 earlier-finding-3 earlier-finding-6
0 error(s)
```

**Agent**

Record updated and `entry.py check` passes with 0 errors. Final checks: the diff touches only additions, and I'll empty `earlier-entry/` back to how I found it.

**Agent calls Bash**

```bash
git diff --stat; git diff attempts/zhu-2023-02.yaml | grep "^-" | head; rm -f earlier-entry/*; ls -A earlier-entry; grep -c "found: blind" attempts/zhu-2023-02.yaml; python tools/entry.py check entries/zhu-2023 2>&1 | tail -1; date -u
```

```
attempts/zhu-2023-02.yaml   | 173 ++++++++++++++++++++++++++++++++++++++++++++
 entries/zhu-2023/entry.yaml |   3 +
 tools/runner/chain.sh       |   9 ++-
 3 files changed, 183 insertions(+), 2 deletions(-)
--- a/attempts/zhu-2023-02.yaml
0
0 error(s)
Fri Dec 11 07:39:23 UTC 2026
```

**Agent**

I've written the `reconciliation` block in `attempts/zhu-2023-02.yaml` and added `entries/zhu-2023/earlier_findings.ipynb` to `entry.yaml`. The entry is locked (lock file unchanged), `python tools/entry.py check entries/zhu-2023` reports 0 errors, and the clean run passed both notebooks. Nothing is committed. I changed none of the blind attempt's outcomes, statements, notes, claims file or notebooks.

**1. Blind: yes (`blind: true`).** The audit printed three lines: two links to the pilot notes in the protocol text, and the run's own GitHub Actions URL. When the author listed `attempts/` during the first revision, `zhu-2023-01` was not there. Its report says it did not look for earlier attempts.

**2. Earlier findings**

| # | Earlier finding | Status | Now |
|---|---|---|---|
| 1 | No unit positions | still_present | 6 |
| 2 | Parts of the paper's data missing | still_present | 7 |
| 3 | Units recorded over part of a session only | still_present (checked) | 16, added `on_prompt` |
| 4 | PhotostimulationType description wrong; experiment_description disagrees with trial tables | still_present (disagreement checked: 50 files) | 3 |
| 5 | Laser power trace has two scales | still_present | 5 |
| 6 | Spike-series electrode references past the end of the electrodes table | still_present (checked) | 17, added `on_prompt` |
| 7 | Fields described only by their names; CueTime columns; epoch lengths | still_present (unreported parts checked) | 10 |
| 8 | Counts differ from the paper's; BAYLORNL58Z genotype | still_present (genotype checked) | 8 |
| 9 | Question: which trials per unit | still_present | 12 |
| 10 | Question: Figure 5c recordings | still_present | 11 |
| 11 | Question: CS z-score | still_present | 12 |

What the direct checks found:
- **Finding 3:** 585 of 1,701 unit rows (34.4%; the earlier record says 37%) span less than half of their file's trials. Within that span they fire at a median 41.9 Hz, and they have no spikes in a median of 252 other trials.
- **Finding 6:** 372 of 1,966 spike series, in all 289 files, point past the end of the electrodes table. The references look like 1-based electrode ids where NWB expects 0-based row indices.

**3. New findings of zhu-2023-02:** 1, 2, 4, 9, 13, 14 and 15. Finding 15 (13 files with no laser reading) overlaps the NaN-trace part of earlier finding 4.

**4. Outcomes that changed (9)**
- **fig2e-selective-counts** (reproduced, now partially reproduced): cause `error` in this attempt, medium confidence, supports reproduced. This attempt tests each unit on every trial of its file and gets 27, 101 and 271 selective units. The earlier attempt limited each unit to the trials between its first and last spike and got 40, 127 and 388; over all trials it got 25, 96 and 265, close to this attempt. The finding 3 check shows those other trials were not recorded, and this attempt never checked for that.
- **fig2e-selectivity-dynamics** (partially, now reproduced) and **fig2e-response-collapse** (partially, now reproduced): cause `reading`. The earlier attempt left the region or lobule part untested. This attempt tested it with each unit placed in the lobule its recording craniotomy targeted. For response-collapse the other numbers agree, and the evidence supports reproduced.
- **ed2ei-functional-alm-input**, **ed6a-fraction-conjunction**, **fig3c-selectivity-conjunction**, **fig7b-ss-selectivity**, **fig7b-cs-no-selectivity**, **fig7d-cs-types-not-localized** (all blocked before): cause `reading`, the same choice. The earlier attempt blocked them because no unit has a position; this attempt assigned regions by recording site. Its adopted site mapping (reading b) was picked because it matches the paper's Purkinje cell counts per region, which the record itself says makes that split no independent test.

**5. What did not fit the protocol**
- `earlier-entry/` was empty and the clone was shallow. `git log -1 -- attempts/zhu-2023-01.yaml` returns this attempt's own last commit, because `blind.sh` restores the file there. I fetched more history and used commit c75ea107. I filled `earlier-entry/` from it and emptied it again at the end.
- The earlier attempt comes from an author run marked "failure", and its record has no verification rounds, although the task says both attempts went through them.
- The site-assignment choice is about handling missing metadata, not a method the paper leaves open. `reading` is the closest cause available, but it fits loosely.
- One `now` per earlier finding cannot point at a second partial match: finding 4 is split across new findings 3 and 15, and I said so in its note.
- `tools/runner/chain.sh` was already modified before I started; I did not touch it.

## End of run

56 turns, 56 minutes, $3.38 at API prices, result: success.
