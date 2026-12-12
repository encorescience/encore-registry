# patel-2026 · reconcile · run 48987974247

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cd  ls; grep -n "^#" docs/protocol.md | head -80
```

```
Sat Dec 12 15:04:00 UTC 2026
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
earlier-entry
entries
n-desk.png
n-phone.png
n-phone2.png
node_modules
ov-papers-rows.png
package-lock.json
package.json
paper
papers
pnpm-lock.yaml
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 677,766p docs/protocol.md; sed -n 503,640p docs/protocol.md
```

```
## Repeat attempts

When a dataset changes after an attempt, for example after its owners fix
what an attempt found, or when the protocol changes, a new attempt tests the
dataset again. It is made blind: it is an attempt in its own right, not a
check of the one before it.

- **Blind.** The author's runs (author, author-answers and each
  author-revise) see no earlier attempt on the dataset: not its record, entry,
  questions, transcripts or notes, and not the repository's history.
  `tools/blind.sh` takes them out of the checkout before each run and puts
  them back after it, and the run may not fetch the registry's website. The
  author keeps the claims file, unless the earlier attempt is deprecated and
  a reader wrote it again, and writes a new entry under the same name, a new
  notebook from scratch, and the record under the next number (`-02`). The
  verifiers see only this attempt, as always. Each finding is recorded as the
  attempt found it, with nothing about earlier attempts in its statement.
- **Reconcile.** Once the attempt is verified, a separate run, `reconcile`
  (`docs/agents/reconcile.md`), compares it with the attempt before it and
  writes a `reconciliation` block in the new record. It first checks, with
[... 207 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat docs/agents/reconcile.md 2>/dev/null; python -c "
import json;s=json.load(open('schemas/attempt.schema.json'));print(json.dumps(s['properties'].get('reconciliation'),indent=1))" | head -200
```

```
You reconcile a repeat attempt in the reproduction registry, checked out in the current directory. Read docs/protocol.md, "Repeat attempts", first. Attempt `{attempt}` on paper `{key}` (data: {dataset}; entry `entries/{entry}`, dataset version {version}) was made blind: its author did not see `{earlier}` (made on version {earlier_version}). Its record is `attempts/{earlier}.yaml`. Its entry is `entries/{earlier_entry}` as it was when that record was last changed: `c=$(git log -1 --format=%H -- attempts/{earlier}.yaml)`, then `git show $c:entries/{earlier_entry}/<file>`. Both have been through their verification rounds. Your job is to say how the two compare, in a `reconciliation` block of `attempts/{attempt}.yaml` (its schema is in `schemas/attempt.schema.json`). Do not change the outcomes, statements or notes that the blind attempt recorded, its claims file or its notebooks.

1. Run `tools/blind.sh audit {folder}`. It prints the lines of this attempt's author transcripts that point at an earlier attempt. Read each in context. Set `blind: true` if the author never saw an earlier attempt's results, else `blind: false` with what it saw under `blind_note`.
2. For each finding of `{earlier}`, in order (`finding` is its number, from 1), decide whether one of `{attempt}`'s findings reports the same problem: the same files, fields or values, not only the same kind. If so, set `status` to `still_present` or `partly_fixed`, and `now` to that finding's number in `{attempt}`. If not, check the earlier finding directly on version {version}, in a new notebook `entries/{entry}/earlier_findings.ipynb` (add it to `entry.yaml`, one short section per finding, each opening with the earlier statement, and lock, check and run the entry). Then:
   - `fixed`, when the check shows the problem is gone;
   - `still_present`, when it is still there: add it to `{attempt}`'s findings with `found: on_prompt` and a statement in the protocol's usual style, and point `now` at it;
   - `not_checked`
[... 162 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat attempts/patel-2026-01.yaml; echo =====; cat attempts/patel-2026-02.yaml
```

```
<persisted-output>
Output too large (198.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ea6a7ee9-58b5-42af-b87b-0140f2afd7c9/tool-results/bv9t162gu.txt

Preview (first 2KB):
schema_version: 3
id: patel-2026-01
datasets:
- archive: dandi
  id: '001454'
  version: 0.260911.2319
  doi: 10.48324/dandi.001454/0.260911.2319
  relation: primary
paper: doi:10.1038/s41593-026-02413-x
date: '2026-11-02'
entry: patel-2026
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
cd  wc -l attempts/patel-2026-0*.yaml; python - <<'EOF'
import yaml
a=yaml.safe_load(open('attempts/patel-2026-01.yaml'));b=yaml.safe_load(open('attempts/patel-2026-02.yaml'))
print(a.keys());print(b.keys())
oa={o['claim']:o for o in a['outcomes']};ob={o['claim']:o for o in b['outcomes']}
for c in list(oa)+[c for c in ob if c not in oa]:
    x=oa.get(c,{}).get('outcome');y=ob.get(c,{}).get('outcome')
    print(('*' if x!=y else ' '),c,x,y)
print(len(a.get('findings',[])),len(b.get('findings',[])))
print(b['provenance'])
EOF
```

```
1744 attempts/patel-2026-01.yaml
  1798 attempts/patel-2026-02.yaml
  3542 total
dict_keys(['schema_version', 'id', 'datasets', 'paper', 'date', 'entry', 'provenance', 'outcomes', 'findings', 'verifications', 'findings_review'])
dict_keys(['schema_version', 'id', 'datasets', 'paper', 'date', 'entry', 'provenance', 'outcomes', 'findings', 'verifications'])
  fig1c-isolation-alcohol-sex-opposite blocked blocked
  fig1-threeway-sex-liquid-housing blocked blocked
  fig1d-male-escalation-time-course blocked blocked
  fig1e-water-sex-not-housing blocked blocked
  ed1c-rank-alcohol-males blocked blocked
  ed1d-rank-water-none blocked blocked
  ed1e-rank-alcohol-isolation blocked blocked
  ed1g-subordinate-licks-per-bout blocked blocked
  ed1i-dominant-bout-number blocked blocked
  ed1l-rank-alcohol-females blocked blocked
  ed1n-sex-alcohol-water blocked blocked
  ed1r-licks-blood-alcohol blocked blocked
* fig2c-male-blampfc-excitability-up not_reproduced partially_reproduced
  fig2d-female-blampfc-excitability-down blocked blocked
  fig2-threeway-sex-current-housing blocked blocked
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tools/blind.sh audit patel-2026 2>&1 | head -100
```

```
<persisted-output>
Output too large (36.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ea6a7ee9-58b5-42af-b87b-0140f2afd7c9/tool-results/bkdwgakp9.txt

Preview (first 2KB):
transcripts/patel-2026/author-revise-1.md:77:9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
transcripts/patel-2026/author.md:30:9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
transcripts/patel-2026/author.md:3991: "content": "schema_version: 3\nid: patel-2026-02\ndatasets:\n- archive: dandi\n  id: '001454'\n  version: 0.260911.2319\n  doi: 10.48324/dandi.001454/0.260911.2319\n  relation: primary\npaper: doi:10.1038/s41593-026-02413-x\ndate: '2026-12-12'\nentry: patel-2026\nprovenance:\n  kind: agent\n  accountable:\n    name: CatalystNeuro\n  agent:\n    harness: Claude Code\n    model: claude-opus-5-5\n    protocol: pilot-20\n  runner:\n    platform: GitHub Actions\n    url: https://github.com/encorescience/encore-registry/actions/runs/48967671006\noutcomes:\n- claim: fig1c-isolation-alcohol-sex-opposite\n  outcome: blocked\n  blocked_by: data_missing\n  notes: >-\n    The dandiset holds no home-cage 2BC lick counts. Its only licks are those of the 53 cued-2BC imaging\n    sessions, one session per mouse and housing condition, all of males (cell finding-missing-data). No\n    daily baseline or isolation licks and no female drinking data are in it.\n- claim: fig1-threeway-sex-liquid-housing\n  outcome: blocked\n  blocked_by: data_missing\n  notes: As fig1c-isolation-alcohol-sex-opposite; the daily 2BC licks of both sexes are not in the dandiset.\n- claim: fig1d-male-escalation-time-course\n  outcome: blocked\n  blocked_by: data_missing\n  notes: As fig1c-isolation-alcohol-sex-opposite; the daily isolation licks are not in the dandiset.\n- claim: fig1e-water-sex-
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tools/blind.sh audit patel-2026 2>&1 | cut -c1-300 | awk -F: '{print $1":"$2}' | sort | uniq -c | head; echo; tools/blind.sh audit patel-2026 2>&1 | grep -v '"content": "schema_version' | cut -c1-400
```

```
1 transcripts/patel-2026/author-revise-1.md:77
      1 transcripts/patel-2026/author.md:30
      1 transcripts/patel-2026/author.md:3991

transcripts/patel-2026/author-revise-1.md:77:9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
transcripts/patel-2026/author.md:30:9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
```

**Agent calls Bash**

```bash
cd  sed -n '/audit/,/^}/p' tools/blind.sh | head -60; sed -n 3991p transcripts/patel-2026/author.md | grep -oE '.{120}(patel-2026-01|earlier|previous|attempts/|git log).{120}' | head -20
```

```
#   tools/blind.sh audit   PAPER               print the lines of this attempt's author transcripts that point at
#                                              an earlier attempt or the registry's published record
#
# PAPER is the paper's key (docs/paper-first.md); its attempts are attempts/<PAPER>-NN.yaml.
# Run from the repository root. `hide` does nothing on a paper's first attempt. What it moves to STASH:
# the earlier attempt records; for the author role, the earlier entry (the author writes a new one in its
# place) and the questions an earlier author asked, whose text holds that author's results; the earlier
# attempts' transcripts and pilot notes; the pages that summarise attempts (docs/pilot-notes.md,
# docs/conversion-tracker.md, left as a stub); and .git, so that the history holds no earlier attempt either.
#
# `restore` puts everything back except, for the author role, the questions (they belong to the attempt that
# asked them, and stay in the history) and the earlier entry when the author wrote a new one. Nothing stops
# an agent that goes looking on the web; `audit` is how the reconcile step checks that it did not.
set -euo pipefail
cmd=$1; d=$2
# The paper's attempt records, oldest first: attempts/<key>-NN.yaml, and not another paper's whose key
# begins with this one (daume-2024-phase-01 is not daume-2024's).
records_of(){ ls attempts/ 2>/dev/null | grep -E "^${d}-[0-9]{2}\.yaml$" | sed 's#^#attempts/#' | sort || true; }

if [ "$cmd" = audit ]; then
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 3991p transcripts/patel-2026/author.md | grep -oE '.{150}(encorescience/encore|git (log|show)|patel-2026-01|attempt-[0-9]{2}/).{100}' | head; sed -n 20,35p transcripts/patel-2026/author.md | cut -c1-300
```

````
:\n    harness: Claude Code\n    model: claude-opus-5-5\n    protocol: pilot-20\n  runner:\n    platform: GitHub Actions\n    url: https://github.com/encorescience/encore-registry/actions/runs/48967671006\noutcomes:\n- claim: fig1c-isolation-alcohol-sex-opposite\n  outc

```
1	# Protocol for an attempt
2	
3	Version: `pilot-20`. Record this version in the attempt's provenance.
4	
5	This is what agents, or people, do to attempt a target and deposit the
6	result. A target is a dataset in a public archive and a paper it names. How
7	each archive's datasets are named, versioned and read is in
8	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
10	
11	An attempt has three roles, each a separate run with a separate context:
12	
13	- The **reader** reads the paper and writes the claims file: every finding,
14	  and how each is to be tested, taken from the paper. A second reader checks
````

**Agent calls Bash**

```bash
cd  ls transcripts/patel-2026/; grep -nE 'WebFetch|WebSearch|pilot-notes\.md"|curl |earlier-entry|questions/patel' transcripts/patel-2026/author*.md | cut -c1-250 | head -20
```

```
attempt-01
author-report.md
author-revise-1-report.md
author-revise-1.md
author-revise-2-report.md
author-revise-2.md
author.md
verifier-1-report.md
verifier-1.md
verifier-2-report.md
verifier-2.md
transcripts/patel-2026/author-revise-1-report.md:31:- **Question for a reader:** in `questions/patel-2026.yaml`, on fig3f's cut rule, which read literally picks one cluster.
transcripts/patel-2026/author-revise-1.md:3:Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `
transcripts/patel-2026/author-revise-1.md:95:ls attempts | grep patel; wc -l attempts/patel-2026-02.yaml entries/patel-2026/*; cat entries/patel-2026/entry.yaml; ls executed/patel-2026/ 2>&1; ls transcripts/patel-2026; cat questions/patel-2026.yaml 2
transcripts/patel-2026/author-revise-1.md:2445: "new_string": "- claim: fig3f-blampfc-distinct-clusters\n  outcome: not_reproduced\n  notebook: reproduce_patel_2026.ipynb\n  output: claim:fig3f-blampfc-distinct-clusters\n  assumed: true\n  notes: >-\
transcripts/patel-2026/author-revise-1.md:2940:      assumption. The k = 1 reading of the criterion is asked of a reader in questions/patel-2026.yaml.
transcripts/patel-2026/author-revise-1.md:3269: "file_path": "questions/patel-2026.yaml",
transcripts/patel-2026/author-revise-1.md:3275:File created successfully at: questions/patel-2026.yaml (file state is current in your context — no need to Read it back)
transcripts/patel-2026/author-revise-1.md:3290:p='questions/patel-2026.yaml'; s=open(p).read()
transcripts/patel-2026/author-revise-1.md:3299:grep -n "nonresponsive" questions/patel-2026.yaml
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 93,130p transcripts/patel-2026/author-revise-1.md | cut -c1-200; sed -n 36,60p transcripts/patel-2026/author-revise-2.md | cut -c1-200
```

````
```bash
ls attempts | grep patel; wc -l attempts/patel-2026-02.yaml entries/patel-2026/*; cat entries/patel-2026/entry.yaml; ls executed/patel-2026/ 2>&1; ls transcripts/patel-2026; cat questions/patel-2026.y
```

```
patel-2026-02.yaml
   666 attempts/patel-2026-02.yaml
    41 entries/patel-2026/README.md
    23 entries/patel-2026/entry.yaml
   436 entries/patel-2026/patel.py
  2042 entries/patel-2026/reproduce_patel_2026.ipynb
     8 entries/patel-2026/requirements.in
  1137 entries/patel-2026/requirements.lock.txt
  4353 total
schema_version: 1
name: patel-2026
type: reproduction
title: Social isolation and BLA-mPFC circuits in alcohol drinking (Patel, Kim et al. 2026)
description: Tests the findings of Patel, Kim et al. (2026) on dandiset 001454, which holds whole-cell
  current-clamp recordings of BLA neurons, calcium imaging of BLA and of mPFC in a cued two-bottle-choice
[... 42 more lines not kept]
````

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import yaml
a=yaml.safe_load(open('attempts/patel-2026-01.yaml'))
for i,f in enumerate(a['findings'],1):
    print(i,{k:v for k,v in f.items() if k!='statement'});print('  ',f.get('statement'));print()
print(yaml.dump(a.get('findings_review'))[:3000])
EOF
```

```
1 {'kind': 'data_missing'}
   The dandiset holds the current clamp recordings, the cued-2BC imaging sessions and the resident-intruder imaging sessions only. The home-cage 2BC licks, the tube-test ranks of the drinking and imaged mice, the blood alcohol values, the unimplanted control mice, the optogenetic behaviour sessions (ChR2, ChrimsonR, NpHR), the stability imaging of Extended Data Fig. 7 and the pose tracking and interaction annotation of the resident-intruder sessions are not in it, although the description lists pose tracking. 28 of the 61 claims cannot be tested for this reason.

2 {'kind': 'data_missing'}
   13 of the 205 current clamp files hold no recording. Each holds a single voltage series and a single stimulus series named with the amplifier's secondary channel (VmSec, where every recorded file has VmPrime, ImPrime or ImPrime2), both flat (about 0.2, 0 or -209 mV, no step); their size, 31 or 62 MB, comes from histology images. They are 11 isolated female BLA-mPFC neurons (subjects M3.1, M3.3, M4.1, M4.2, M4.3, September 2024) and 2 group-housed ones (M2.2, August 2024), so only 3 isolated female neurons from one mouse remain. One isolated male file (M6.3, 2022-07-27) holds only the -120 pA sweep.

3 {'kind': 'metadata_error'}
   Three pairs of cued-2BC files hold identical fluorescence traces with different licks. Cohort16-M2-1 and Cohort16-M1-4, Cohort16-M3-4 and Cohort16-M3-3, and the isolation sucrose sessions of Cohort13b-M3-2 and Cohort13b-M2-2. In each pair the traces respond to the licks of the second file, so the first file carries another mouse's imaging.

4 {'kind': 'metadata_error'}
   All 53 cued-2BC files carry the same 30 cue timestamps and one of two trial-type sequences. In 24 sessions (every session of 5 of the 9 mPFC mice, Cohort13b M2-1, M2-2, M2-3, M3-2 and M3-3, and 7 cohort-16 sessions) the licks show the forced types swapped, alcohol or sucrose licks only on type-1 trials and water licks only on type-2 trials, against the stor
[... 75 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import yaml
a=yaml.safe_load(open('attempts/patel-2026-02.yaml'))
for i,f in enumerate(a['findings'],1):
    print(i,{k:v for k,v in f.items() if k!='statement'});print('  ',f.get('statement'));print()
EOF
```

```
1 {'kind': 'metadata_error', 'severity': 'critical', 'notebook': 'reproduce_patel_2026.ipynb', 'output': 'finding-duplicate-traces'}
   Three pairs of imaging sessions hold identical fluorescence traces under different mice: sub-Cohort16-M1-4 and sub-Cohort16-M2-1 (29 neurons), sub-Cohort16-M3-3 and sub-Cohort16-M3-4 (14 neurons), and the isolation sucrose sessions of sub-Cohort13b-M2-2 and sub-Cohort13b-M3-2 (109 neurons). The movies and licks of each pair differ (for example 40,856 and 48,135 movie frames, 658 and 552 alcohol licks). The trace length matches the movie of M1-4 and of Cohort13b-M2-2, so the other file of those pairs holds another mouse's neurons; the M3-3 and M3-4 traces (40,370 frames) match neither movie. Anyone who takes the files as given counts these neurons twice and pairs them with the wrong licks.

2 {'kind': 'metadata_error', 'severity': 'minor', 'notebook': 'reproduce_patel_2026.ipynb', 'output': 'finding-trace-movie-length'}
   Besides the duplicated sessions, the trace of sub-Cohort13b-M3-1's isolation sucrose session has 39,858 frames and its movie 40,064, so the trace and the licks may not share an origin over the whole session.

3 {'kind': 'metadata_insufficient', 'severity': 'major', 'notebook': 'reproduce_patel_2026.ipynb', 'output': 'finding-no-projection-label'}
   Nothing in the BLA imaging files says which mice are the nonspecific BLA population and which the BLA-mPFC projection population: the imaging location is "BLA" in all 21, and these files have no virus, surgery or experiment description. The split had to be inferred from cohorts (cohort 16 against cohorts 9 and 10) by mouse and neuron counts.

4 {'kind': 'selection_undocumented', 'about': 'data', 'severity': 'major', 'notebook': 'reproduce_patel_2026.ipynb', 'output': 'finding-neuron-counts'}
   The imaging files hold 1.6 to 3.3 times the neurons the paper analysed, with no flag for the curated ones: 1,113 nonspecific BLA neurons against the paper's 540 (10 mice), 390 BL
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls -la entries/patel-2026 earlier-entry; cat entries/patel-2026/entry.yaml; cat entries/patel-2026/requirements.in; python tools/entry.py --help 2>&1 | head -30
```

```
earlier-entry:
total 176
drwxr-xr-x  2 runner runner  4096 Dec 12 14:53 .
drwxr-xr-x 21 runner runner  4096 Dec 12 15:04 ..
-rw-r--r--  1 runner runner  3151 Dec 12 13:15 README.md
-rw-r--r--  1 runner runner  1106 Dec 12 13:15 entry.yaml
-rw-r--r--  1 runner runner 40193 Dec 12 13:15 ephys_patel_2026.ipynb
-rw-r--r--  1 runner runner 80034 Dec 12 13:15 imaging_patel_2026.ipynb
-rw-r--r--  1 runner runner 29603 Dec 12 13:15 patel2026.py
-rw-r--r--  1 runner runner    87 Dec 12 13:15 requirements.in
-rw-r--r--  1 runner runner  3095 Dec 12 13:15 requirements.lock.txt

entries/patel-2026:
total 276
drwxr-xr-x   2 runner runner   4096 Dec 12 14:53 .
drwxr-xr-x 420 runner runner  20480 Dec 12 14:53 ..
-rw-r--r--   1 runner runner   4104 Dec 12 14:53 README.md
-rw-r--r--   1 runner runner   1057 Dec 12 14:53 entry.yaml
-rw-r--r--   1 runner runner  21081 Dec 12 14:53 patel.py
-rw-r--r--   1 runner runner 120837 Dec 12 14:53 reproduce_patel_2026.ipynb
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls executed 2>&1 | head; grep -n "^def \|^[A-Z_]* = " entries/patel-2026/patel.py | head -60
```

```
ls: cannot access 'executed': No such file or directory
50:DANDISET = "001454"
51:VERSION = "0.260911.2319"
52:API = "https://api.dandiarchive.org/api"
53:FS = 10.0  # imaging frame rate, Hz (file metadata, Methods: 10 Hz)
57:def assets():
69:def s3_url(asset_id):
84:def open_asset(asset_id):
89:def _s(x):
95:def bouts(licks, ili=1.0):
108:def separated(on, end, other_on=(), other_end=(), gap=3.0, reading="gap"):
128:def read_session(asset_id, pre=5.0, post=10.0):
158:def snippets(trace, onsets, pre=5.0, post=10.0, fs=FS):
167:def zscore_snippets(sn, pre=5.0, base=3.0, fs=FS, session_sd=None, floor=0.01):
183:def response_window(z, pre=5.0, t0=0.0, t1=3.0, fs=FS):
189:def matched(n_by_cond, rng=None, reading="random"):
203:def decode(groups, rng, T=10000, k=5, chance=None, max_frames=None):
260:def mixed_anova(Y, groups):
307:def sidak(p, m):
311:def pooled_step_tests(Y, is_a):
[... 6 more lines not kept]
```

**Agent**

Eight claim outcomes differ. Let me read both records for those claims and the criteria.

**Agent calls Bash**

```bash
cd  ls claims | grep patel; python - <<'EOF'
import yaml,glob
cl=yaml.safe_load(open(glob.glob('claims/patel-2026*.yaml')[0]))
cs={c['id']:c for c in cl['claims']} if 'claims' in cl else None
a=yaml.safe_load(open('attempts/patel-2026-01.yaml'));b=yaml.safe_load(open('attempts/patel-2026-02.yaml'))
oa={o['claim']:o for o in a['outcomes']};ob={o['claim']:o for o in b['outcomes']}
ids=['fig2c-male-blampfc-excitability-up','fig2e-female-higher-baseline-excitability','supt1-male-input-resistance-up','ed2e-nonspecific-bla-excitability']
for c in ids:
    print('=====',c);print(yaml.dump({k:v for k,v in cs[c].items()},width=150))
    print('--- 01');print(yaml.dump(oa[c],width=150));print('--- 02');print(yaml.dump(ob[c],width=150))
EOF
```

```
patel-2026.yaml
===== fig2c-male-blampfc-excitability-up
criterion: M6, labeled neurons of males. Reproduced when the current by housing interaction has p < 0.05 (paper p < 0.0001), isolated neurons fire more
  at most steps, and at least one Sidak test across steps is significant, under both spike readings.
id: fig2c-male-blampfc-excitability-up
quote: "Social isolation increases excitability of BLA\u2013mPFC neurons in males (group-housed: n = 21 neurons/ N = 7 male mice; social isolation: n =\
  \ 30 neurons/ N = 9 male mice, two-way ANOVA, interaction effect: F (25, 1225) = 4.3, **** P < 0.0001; Sidak\u2019s multiple comparisons post hoc, * P\
  \ < 0.05)."
source: "Figure 2c legend; Results, Social isolation increases BLA\u2013mPFC neuronal excitability in males and decreases it in females, paragraph 2"
statement: After isolation BLA-mPFC neurons of males fire more action potentials across current injections than those of group-housed males.
statistics:
- n: 21 group-housed and 30 isolated neurons from 7 and 9 male mice
  p: 0.0001
  p_relation: <
  statistic: F(25, 1225) = 4.3
  test: two-way ANOVA, current by housing interaction

--- 01
assumed: true
claim: fig2c-male-blampfc-excitability-up
[... 179 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 300,380p entries/patel-2026/patel.py; grep -n "def \(spike\|count\|n_spikes\)" -A30 earlier-entry/patel2026.py | head -70
```

```
rows.append(dict(effect=term, df1=df, df2=err_df, F=F))
    from scipy import stats
    out = pd.DataFrame(rows)
    out["p"] = stats.f.sf(out.F, out.df1, out.df2)
    return out


def sidak(p, m):
    return 1 - (1 - np.asarray(p)) ** m


def pooled_step_tests(Y, is_a):
    """Group difference at each level with the pooled within-cell error, two-sided p per level.

    Y: (subjects, levels); is_a: boolean mask of the first group. The error is
    the mixed ANOVA's subjects-within-groups and level x subjects-within-groups
    sums of squares pooled (the within-cell variance over all levels and
    groups), with their summed df. This is the textbook pooled-error comparison
    of groups at each level of a repeated factor, which Prism's Sidak tests use
    in place of separate t-tests (Methods, Statistics: "GraphPad Prism"); the
[... 92 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
nb=json.load(open('entries/patel-2026/reproduce_patel_2026.ipynb'))
for i,c in enumerate(nb['cells']):
    tags=c.get('metadata',{}).get('tags',[])
    src=''.join(c['source'])
    print(i,c['cell_type'],tags,src[:100].replace('\n',' | '))
EOF
```

```
0 markdown [] # Reproducing Patel, Kim et al. (2026) from dandiset 001454 |  | Paper: Patel, Kim et al., "Social isola
1 code [] import zlib, time, resource, warnings | import numpy as np | import pandas as pd | from scipy import stats
2 code ['sanity'] A = patel.assets() | A["kind"] = np.select([A.path.str.endswith("behavior+image+ophys.nwb"), A.path.st
3 code ['finding-missing-data'] # What the files hold beyond imaging and patch clamp: a social-imaging file has no behaviour annotat
4 markdown [] ## Imaging sessions of the cued two-bottle-choice task |  | Each file is streamed once and reduced to bo
5 code [] IMG = A[A.kind == "cued-2BC imaging"].reset_index(drop=True) | def load_session(aid): |     s = patel.re
6 code ['sanity'] S = pd.DataFrame([dict(subject=m["subject"], cohort=m["subject"].split("-")[0], location=m["location
7 markdown [] Checks of the description against the values. The sampling rate is 10 Hz in every file, as the Metho
8 code ['finding-duplicate-traces'] # Three pairs of sessions hold the same fluorescence traces, though their movies and licks differ. | i
9 code ['finding-trace-movie-length'] # Sessions whose trace has a different number of frames from their own movie. | print(S[S.frames != S.
10 code ['finding-no-projection-label'] # Nothing in the files tells the nonspecific BLA mice from the BLA-mPFC projection mice. | for p in [I
11 code ['finding-neuron-counts'] # Neuron counts in the files against the paper's (mice with >= 50 licks of the session's alcohol or 
12 code ['finding-trace-scale'] # Cohort 9 traces are non-negative (minimum exactly 0) while the others are signed, and three isolat
13 markdown [] Decisions taken from these checks, before any claim is tested: |  | - Which BLA mice are projection-defi
14 code [] EXCLUDE_COPY = {("Cohort16-M2-1", "Pre-social isolation - 15% alcohol//water"), ("Cohort16-M3-3", "P
15 markdown [] Clocks. The licks, the trial codes and the traces all start at 0 s. Every bout should fall inside a 
16 
[... 105 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import yaml,glob
cl=yaml.safe_load(open('claims/patel-2026.yaml'))
cs={c['id']:c for c in cl['claims']}
a=yaml.safe_load(open('attempts/patel-2026-01.yaml'));b=yaml.safe_load(open('attempts/patel-2026-02.yaml'))
oa={o['claim']:o for o in a['outcomes']};ob={o['claim']:o for o in b['outcomes']}
ids=['ed5d-cue-response-modest','ed6ij-cue-responses-no-correlation','fig6lm-stim-fewer-sucrose-excited']
for c in ids:
    print('=====',c);print(yaml.dump({k:v for k,v in cs[c].items() if k in('criterion','statement','statistics')},width=150))
    print('--- 01');print(yaml.dump(oa[c],width=150));print('--- 02');print(yaml.dump(ob[c],width=150))
EOF
```

```
===== ed5d-cue-response-modest
criterion: Cue-onset z-scores per M3 with cue onset in place of bout onset. The Methods give baselines only for bouts ("3- or 5-s"); readings 3 s and 5
  s before cue onset (the intertrial interval of 53 to 73 s allows both). Reproduced, under both readings, when the population mean trace of each population
  peaks above 0 and below 0.5 within 3 s of cue onset and falls back toward 0 by the end of the 3-s cue.
statement: Both BLA populations respond to the cue with a modest, transient increase below 0.5 z-score.

--- 01
assumed: true
claim: ed5d-cue-response-modest
deviations:
- The files do not say which BLA cohort expressed GCaMP in all BLA neurons and which only in BLA-mPFC projectors (the virus field is empty). Cohorts 9 and
  10 (10 mice) are taken as nonspecific BLA and cohort 16 (11 mice) as BLA-mPFC, from the paper's N of 10 and 11 and the fewer ROIs per mouse in cohort
  16. This is an assumption.
- Every CNMF-E ROI in the files is used (1113 nonspecific, 347 BLA-mPFC ROIs, against the paper's 540 and 196 curated neurons), as the curation (Methods,
  Calcium imaging data acquisition and calcium signal extraction) is not in the dandiset.
- Cohort 16 M2-1 and M3-4 hold the traces of M1-4 and M3-3 (identical arrays; the traces follow the licks of M1-4 and M3-3), so they are left out and BLA-mPFC
  has 9 mice, not 11.
- The Methods' z-score (baseline s.d.) is used with cohort 9 left out, so nonspecific BLA is the 4 cohort-10 mice. Cohort 9 traces are nonnegative and smooth
  between transients, so this z is undefined for 62% of their bout-neuron pairs under a floor of 5% of the session s.d., unbounded without the floor, and
  biased downward where defined (mean z after onset -0.86 against about 0 in the other cohorts). This is an assumption; the same z on all mice (the first
[... 127 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
nb=json.load(open('entries/patel-2026/reproduce_patel_2026.ipynb'))
for i in [54,81,91,105,108]:
    print('----',i);print(''.join(nb['cells'][i]['source']))
EOF
sed -n 380,470p entries/patel-2026/patel.py
```

```
---- 54
READINGS = [("sep_gap", "random"), ("sep_gap", "first"), ("sep_onset", "random"), ("sep_onset", "first")]
def responses(sessions, conds_fn, rng, sep="sep_gap", match="random", zkey="z3", draws=1):
    """Per-neuron responses over sessions (index into M). conds_fn(bouts) -> {name: mask}."""
    out = []
    for i in sessions:
        m = M[i]
        r = patel.neuron_responses(m, conds_fn(m["bouts"]), rng=rng, sep=sep, match=match, zkey=zkey, draws=draws)
        if r is None:
            continue
        resp, trace, n = r
        d = pd.DataFrame({f"resp_{c}": v for c, v in resp.items()})
        for c in trace:
            d[f"trace_{c}"] = list(trace[c])
            d[f"n_{c}"] = n[c]
        d["session"] = i; d["subject"] = S.subject[i]
        out.append(d)
    return pd.concat(out, ignore_index=True)
alc_wat = lambda B: {"alc": B.liquid == "alc", "wat": B.liquid == "wat"}
BLA = {p: list(S.index[(S.population == p) & S.use]) for p in ["nonspecific", "BLA-mPFC"]}
[... 169 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
nb=json.load(open('earlier-entry/imaging_patel_2026.ipynb'))
for i,c in enumerate(nb['cells']):
    tags=c.get('metadata',{}).get('tags',[])
    src=''.join(c['source'])
    print(i,c['cell_type'],tags,src[:100].replace('\n',' | '))
EOF
grep -n "^def \|^[A-Z_]* = " earlier-entry/patel2026.py
```

```
0 markdown [] # Patel, Kim et al. (2026) from dandiset 001454: calcium imaging in the cued two-bottle choice |  | Pape
1 code [] import time | import warnings |  | import numpy as np | import pandas as pd | from scipy import stats | from sci
2 markdown [] ## Data check
3 code ['sanity'] rows = [] | for s in S: |     L = s["licks"] |     rows.append(dict(cohort=s["cohort"], subject=s["subject
4 code ['sanity'] # The same imaging deposited twice? | import hashlib | hsh = pd.Series([hashlib.md5(s["F"].tobytes()).he
5 markdown [] Every session carries the same cue times, and one of two trial-type sequences. The licks fall in | the
6 code ['sanity'] # Clock check: the population response at bout onsets (median over neurons of |mean z, 0 to 3 s|), | #
7 markdown [] The traces of each identical pair follow the licks of one member: cohort 16 M1-4 (0.339 against | 0.19
8 code ['sanity'] EXCLUDE = ("Cohort16-M2-1_ses", "Cohort16-M3-4_ses", "Cohort13b-M3-2_ses-20230126") | SS = [s for s in
9 markdown [] The rule that mice with fewer than 50 alcohol licks are excluded from calcium analyses (Methods, | 2BC
10 code ['sanity'] MP_A_GH = [s for s in MP if s["kind"] == "GH_alcohol" and len(s["licks"]["reward"]) >= P.MIN_ALCOHOL
11 markdown [] The z-score on cohort 9. Cohort 9 traces are nonnegative (minimum exactly 0, up to 7% of samples | at 
12 markdown [] ## ed5d-cue-response-modest |  | > Both BLA populations respond to the cue with a modest, transient incr
13 code ['claim:ed5d-cue-response-modest'] def cue_trace(grp, pre): |     tr = [np.nanmean(P.event_z(s["F"], s["cue_t"], pre_s=pre, post_s=5.0), 
14 markdown [] **Result: not reproduced, resting on the assignment of cohorts to populations and on reading "falls 
15 markdown [] ## fig3f-blampfc-distinct-clusters |  | > Hierarchical clustering of alcohol responses gives several fun
16 code [] def alcohol_water_traces(grp, rng, how="random"): |     out = {"reward": [], "water": [], "mouse": [],
17 code ['claim:fig3f-blampfc-disti
[... 111 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
nb=json.load(open('earlier-entry/imaging_patel_2026.ipynb'))
for i in [8,10,38,48,64,65,66]:
    print('----',i);print(''.join(nb['cells'][i]['source']))
# find proportion_test
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    if 'def proportion_test' in s: print('---- def in',i); print(s)
EOF
sed -n 326,430p earlier-entry/patel2026.py; sed -n 582,600p earlier-entry/patel2026.py
```

```
---- 8
EXCLUDE = ("Cohort16-M2-1_ses", "Cohort16-M3-4_ses", "Cohort13b-M3-2_ses-20230126")
SS = [s for s in S if not any(e in s["path"] for e in EXCLUDE)]
NS = [s for s in SS if s["cohort"] in ("Cohort9", "Cohort10")]
PR = [s for s in SS if s["cohort"] == "Cohort16"]
MP = [s for s in SS if s["cohort"] == "Cohort13b"]
def kind(s):
    d = s["description"]
    return ("GH" if d.startswith("Pre") else "SI") + "_" + ("alcohol" if "alcohol" in d else "sucrose")
for s in MP:
    s["kind"] = kind(s)
NS10 = [s for s in NS if s["cohort"] == "Cohort10"]
SUBJ = {s["subject"]: s for s in SS if s["cohort"] in ("Cohort9", "Cohort10", "Cohort16")}
# Readings of the BLA z-score (M3). A: the Methods' baseline z, with cohort 9 left out, as its
# traces are nonnegative and smooth between transients, where that z is undefined or biased
# (adopted). B: the same z on all mice (the first version of this attempt). C: z against the
# session s.d. on all mice, defined everywhere but on another scale.
BLA_R = {"A": ("baseline z, cohort 9 left out", NS10, "baseline"),
         "B": ("baseline z, all mice", NS, "baseline"),
         "C": ("session s.d. z, all mice", NS, "session")}
[... 357 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 89,200p entries/patel-2026/patel.py
```

```
def _s(x):
    return x.decode() if isinstance(x, bytes) else x


# ---------------------------------------------------------------- licks and bouts

def bouts(licks, ili=1.0):
    """Bouts of >= 2 licks with inter-lick intervals <= ili s. Returns (onset, end, n_licks) arrays."""
    licks = np.sort(np.asarray(licks, float))
    if len(licks) < 2:
        return np.zeros(0), np.zeros(0), np.zeros(0, int)
    brk = np.where(np.diff(licks) > ili)[0]
    starts = np.r_[0, brk + 1]
    stops = np.r_[brk, len(licks) - 1]
    n = stops - starts + 1
    keep = n >= 2
    return licks[starts[keep]], licks[stops[keep]], n[keep]


def separated(on, end, other_on=(), other_end=(), gap=3.0, reading="gap"):
[... 90 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
nb=json.load(open('earlier-entry/imaging_patel_2026.ipynb'))
for i in [1,6,7]:
    print('----',i);print(''.join(nb['cells'][i]['source']))
nb=json.load(open('earlier-entry/ephys_patel_2026.ipynb'))
for i,c in enumerate(nb['cells']):
    print(i,c['cell_type'],c.get('metadata',{}).get('tags',[]),''.join(c['source'])[:90].replace('\n',' | '))
EOF
```

```
---- 1
import time
import warnings

import numpy as np
import pandas as pd
from scipy import stats
from scipy.cluster.hierarchy import fcluster, linkage

import patel2026 as P

warnings.filterwarnings("ignore", category=RuntimeWarning)
pd.set_option("display.width", 200, "display.max_columns", 40, "display.max_rows", 200)
t_start = time.time()
print("dandiset", P.DANDISET_ID, "version", P.DANDISET_VERSION)
A = P.assets()
op = A[A.path.str.endswith("behavior+image+ophys.nwb")].reset_index(drop=True)
t0 = time.time()
S = P.parallel(P.load_session, list(op.asset_id), workers=26)
for s, p in zip(S, op.path):
[... 71 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
nb=json.load(open('entries/patel-2026/reproduce_patel_2026.ipynb'))
for i in [1,2,5,6,11,19,23,24,27,29]:
    print('----',i);print(''.join(nb['cells'][i]['source']))
EOF
sed -n 1,88p entries/patel-2026/patel.py
```

```
---- 1
import zlib, time, resource, warnings
import numpy as np
import pandas as pd
from scipy import stats
import matplotlib.pyplot as plt
import concurrent.futures as cf
import patel

warnings.filterwarnings("ignore", category=RuntimeWarning)
PAPER = b"patel-2026/"
def seed(claim):
    """The claim's seed (docs/protocol.md): crc32 of '<paper key>/<claim id>'."""
    return zlib.crc32(PAPER + claim.encode())
T0 = time.time()
pd.set_option("display.width", 200); pd.set_option("display.max_columns", 30); pd.set_option("display.max_rows", 120)
---- 2
A = patel.assets()
A["kind"] = np.select([A.path.str.endswith("behavior+image+ophys.nwb"), A.path.str.endswith("_image+ophys.nwb"),
                       A.path.str.endswith("icephys.nwb"), A.path.str.endswith(".mp4")],
[... 236 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; which python; python -c "import h5py, remfile, sklearn, statsmodels; print('ok')"; echo $TMPDIR; nproc; free -g | head -2
```

```
Sat Dec 12 15:06:22 UTC 2026
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import h5py, remfile, sklearn, statsmodels; print('ok')
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'h5py'
/tmp/claude-1001
4
               total        used        free      shared  buff/cache   available
Mem:              15           1          12           0           2          14
```

**Agent**

Blind audit is done (author was blind) and the findings mapping is drafted. Now setting up an environment to run the checks the diagnosis needs.

**Agent calls Bash**

```bash
cd  python -m venv $TMPDIR/venv && $TMPDIR/venv/bin/pip install -q -r entries/patel-2026/requirements.lock.txt 2>&1 | tail -3; $TMPDIR/venv/bin/python -c "import h5py, remfile, sklearn, statsmodels, nbformat; print('ok')" 2>&1; $TMPDIR/venv/bin/pip install -q nbclient ipykernel nbformat 2>&1 | tail -2
```

```
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/venv/bin/python -m pip install --upgrade pip
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import h5py, remfile, sklearn, statsmodels, nbformat; print('ok')
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'nbformat'
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/venv/bin/python -m pip install --upgrade pip
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/chk; cat > $TMPDIR/chk/ephys.py <<'EOF'
import sys, pickle, concurrent.futures as cf, time
sys.path.insert(0, "entries/patel-2026"); sys.path.insert(0, "earlier-entry")
import numpy as np, pandas as pd
import patel
import patel2026 as P1
A = patel.assets()
ICE = A[A.path.str.endswith("icephys.nwb")].reset_index(drop=True)
def load(aid):
    f = patel.open_asset(aid); g = f["general"]
    el = [k for k in g["intracellular_ephys"] if k.startswith("IntracellularElectrode")][0]
    V, I = patel.read_cell(aid)
    d = dict(asset_id=aid, subject=patel._s(g["subject/subject_id"][()]), sex=patel._s(g["subject/sex"][()]),
             desc=patel._s(g["subject/description"][()]), housing=patel._s(f["session_description"][()]),
             target=patel._s(g["intracellular_ephys"][el]["description"][()]), n_sweeps=V.shape[0], v_range=float(V.max()-V.min()))
    for thr in (0.0, -20.0):
        for r in (1.0, 5.0, 10.0):
            d[f"h{r:g}_{thr:g}"] = patel.spike_counts(V, thr, r)
        d[f"e1_{thr:g}"] = P1.count_spikes(V, patel.STEP_ON, patel.STEP_OFF, thr)  # earlier rule: 1 mV re-arm, 1 ms dead time
    return d
t = time.time()
with cf.ThreadPoolExecutor(8) as ex:
    C = pd.DataFrame(list(ex.map(load, ICE.asset_id)))
C["path"] = ICE.path
print(len(C), "cells", time.time() - t)
pickle.dump(C, open(sys.argv[1], "wb"))
EOF
cd  $TMPDIR/venv/bin/python $TMPDIR/chk/ephys.py $TMPDIR/chk/cells.pkl 2>&1 | tail -5
```

```
205 cells 355.3149857521057
```

**Agent calls Bash**

```bash
cat > $TMPDIR/chk/ephys_an.py <<'EOF'
import sys, pickle
sys.path.insert(0, "entries/patel-2026")
import numpy as np, pandas as pd
from scipy import stats
import patel
C = pickle.load(open(sys.argv[1], "rb"))
c = C.copy()
c["labeled"] = c.target.str.contains("mPFC"); c["isolated"] = c.housing.str.startswith("Soc")
c["year"] = c.subject.str.extract(r"_(\d{4})-")[0]
use = c[(c.v_range >= 5) & (c.n_sweeps >= 32)].copy()
use["si"] = np.where(use.isolated, "isolated", "group")
def test(sub, fac, col, hi):
    y = np.stack(sub[col].apply(lambda s: np.asarray(s[6:32], float)).values)
    g = sub[[fac]].astype(str).reset_index(drop=True)
    a = patel.mixed_anova(y, g)
    i = a[a.effect.str.contains("lev") & a.effect.str.contains(fac)].iloc[0]
    d = y[(g[fac] == hi).values].mean(0) - y[(g[fac] != hi).values].mean(0)
    return f"F({i.df1:.0f},{i.df2:.0f})={i.F:.2f} p={i.p:.3g} hi-more {int((d>0).sum())}/26"
ns = use[~use.labeled]
m22 = use[use.labeled & (use.sex == "M") & (use.isolated | (use.year == "2022"))]
gh = use[use.labeled & ~use.isolated]; gh22 = gh[(gh.sex == "F") | (gh.year == "2022")]
for col in ["h10_0", "h10_-20", "h5_-20", "h1_-20", "e1_-20", "e1_0"]:
    print(col, "| ed2e:", test(ns, "si", col, "isolated"), "| fig2e:", test(gh22, "sex", col, "F"), "| fig2c:", test(m22, "si", col, "isolated"))
# where do the -20 mV counts differ between 10 mV and 1 mV hysteresis, nonspecific
y10 = np.stack(ns["h10_-20"].apply(lambda s: s[6:32]).values); y1 = np.stack(ns["h1_-20"].apply(lambda s: s[6:32]).values)
ye = np.stack(ns["e1_-20"].apply(lambda s: s[6:32]).values)
print("nonspecific: mean spikes per step, 1 mV:", y1.mean(0).round(1)); print("10 mV:", y10.mean(0).round(1)); print("earlier rule:", ye.mean(0).round(1))
print("cells where 10 mV counts fewer than 1 mV in some step:", int(((y1 - y10) > 0).any(1).sum()), "of", len(y1), "; by housing:", ns[((y1 - y10) > 0).any(1)].si.value_counts().to_dict())
iso = ns.isolated.values
print("isolated minus group, 1 mV:", (y1[iso].mean(0)-y1[~iso].mean(0)).round(2)); print("10 mV:", (y10[iso].mean(0)-y10[~iso].mean(0)).round(2))
EOF
cd  $TMPDIR/venv/bin/python $TMPDIR/chk/ephys_an.py $TMPDIR/chk/cells.pkl
```

```
h10_0 | ed2e: F(25,2600)=1.67 p=0.0203 hi-more 17/26 | fig2e: F(25,875)=20.63 p=2.08e-71 hi-more 16/26 | fig2c: F(25,1200)=4.70 p=3.34e-13 hi-more 14/26
h10_-20 | ed2e: F(25,2600)=0.68 p=0.879 hi-more 24/26 | fig2e: F(25,875)=16.13 p=3.54e-56 hi-more 11/26 | fig2c: F(25,1200)=4.98 p=2.6e-14 hi-more 13/26
h5_-20 | ed2e: F(25,2600)=1.87 p=0.0057 hi-more 17/26 | fig2e: F(25,875)=20.14 p=8.39e-70 hi-more 12/26 | fig2c: F(25,1200)=5.38 p=6.42e-16 hi-more 14/26
h1_-20 | ed2e: F(25,2600)=1.99 p=0.00239 hi-more 19/26 | fig2e: F(25,875)=19.39 p=2.6e-67 hi-more 14/26 | fig2c: F(25,1200)=4.83 p=1.04e-13 hi-more 14/26
e1_-20 | ed2e: F(25,2600)=1.99 p=0.00239 hi-more 19/26 | fig2e: F(25,875)=19.37 p=3e-67 hi-more 14/26 | fig2c: F(25,1200)=4.83 p=1.04e-13 hi-more 14/26
e1_0 | ed2e: F(25,2600)=1.66 p=0.0207 hi-more 17/26 | fig2e: F(25,875)=17.84 p=4.5e-62 hi-more 16/26 | fig2c: F(25,1200)=4.70 p=3.34e-13 hi-more 14/26
nonspecific: mean spikes per step, 1 mV: [ 0.   0.   0.   0.2  0.4  0.8  1.4  2.2  3.   3.9  4.8  5.8  6.6  7.5
  8.2  9.   9.7 10.3 10.8 11.4 11.9 12.4 12.8 13.1 13.5 13.8]
10 mV: [ 0.   0.   0.   0.2  0.4  0.8  1.4  2.2  3.   3.9  4.8  5.8  6.6  7.5
  8.1  8.8  9.5 10.1 10.6 11.1 11.5 11.8 12.1 12.2 12.3 12.2]
earlier rule: [ 0.   0.   0.   0.2  0.4  0.8  1.4  2.2  3.   3.9  4.8  5.8  6.6  7.5
  8.2  9.   9.7 10.3 10.8 11.4 11.9 12.4 12.8 13.1 13.5 13.8]
cells where 10 mV counts fewer than 1 mV in some step: 21 of 106 ; by housing: {'group': 11, 'isolated': 10}
isolated minus group, 1 mV: [ 0.    0.    0.09  0.17  0.29  0.44  0.45  0.84  0.9   1.07  1.27  1.12
  1.31  1.06  1.11  0.99  0.82  0.48  0.24  0.01 -0.1   0.01 -0.3  -0.45
 -0.47 -0.49]
10 mV: [0.   0.   0.09 0.17 0.29 0.44 0.45 0.84 0.9  1.07 1.25 1.1  1.22 0.97
 0.95 0.77 0.55 0.28 0.16 0.01 0.13 0.49 0.52 0.44 0.22 0.15]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/chk/ephys_an2.py <<'EOF'
import sys, pickle
import numpy as np, pandas as pd
C = pickle.load(open(sys.argv[1], "rb"))
c = C[(C.v_range >= 5) & (C.n_sweeps >= 32)]
ns = c[~c.target.str.contains("mPFC")]
for lab, d in (("all usable", c), ("nonspecific", ns)):
    for r in ("h1", "h5", "h10", "e1"):
        a = np.concatenate([x[:32] for x in d[f"{r}_-20"]]); b = np.concatenate([x[:32] for x in d[f"h10_0" if r != "e1" else "e1_0"]])
        print(lab, r, "sweeps with fewer spikes at -20 mV than at 0 mV:", int((a < b).sum()), "of", len(a), "; spikes missing:", int(np.clip(b - a, 0, None).sum()))
EOF
cd  $TMPDIR/venv/bin/python $TMPDIR/chk/ephys_an2.py $TMPDIR/chk/cells.pkl
```

```
all usable h1 sweeps with fewer spikes at -20 mV than at 0 mV: 59 of 6112 ; spikes missing: 458
all usable h5 sweeps with fewer spikes at -20 mV than at 0 mV: 108 of 6112 ; spikes missing: 792
all usable h10 sweeps with fewer spikes at -20 mV than at 0 mV: 280 of 6112 ; spikes missing: 2178
all usable e1 sweeps with fewer spikes at -20 mV than at 0 mV: 77 of 6112 ; spikes missing: 736
nonspecific h1 sweeps with fewer spikes at -20 mV than at 0 mV: 6 of 3392 ; spikes missing: 48
nonspecific h5 sweeps with fewer spikes at -20 mV than at 0 mV: 26 of 3392 ; spikes missing: 141
nonspecific h10 sweeps with fewer spikes at -20 mV than at 0 mV: 104 of 3392 ; spikes missing: 723
nonspecific e1 sweeps with fewer spikes at -20 mV than at 0 mV: 6 of 3392 ; spikes missing: 49
```

**Agent calls Bash**

```bash
cat > $TMPDIR/chk/img.py <<'EOF'
import sys, pickle, concurrent.futures as cf, time
sys.path.insert(0, "entries/patel-2026"); sys.path.insert(0, "earlier-entry")
import numpy as np, pandas as pd
import patel, patel2026 as P1
A = patel.assets()
IMG = A[A.path.str.endswith("behavior+image+ophys.nwb")].reset_index(drop=True)
sel = IMG[IMG.path.str.contains("Cohort16") | (IMG.path.str.contains("Cohort13b"))].reset_index(drop=True)
def load(aid):
    s = patel.read_session(aid)
    return s
t = time.time()
with cf.ThreadPoolExecutor(4) as ex:
    S = list(ex.map(load, sel.asset_id))
for s, p in zip(S, sel.path): s["path"] = p
print(len(S), time.time() - t)
pickle.dump(S, open(sys.argv[1], "wb"))
EOF
cd  $TMPDIR/venv/bin/python $TMPDIR/chk/img.py $TMPDIR/chk/sess.pkl 2>&1 | tail -3; ls -la $TMPDIR/chk; date -u
```

```
43 78.98692083358765
total 576524
drwxr-xr-x 2 runner runner      4096 Dec 12 15:15 .
drwx------ 7 runner runner      4096 Dec 12 15:13 ..
-rw-r--r-- 1 runner runner    599801 Dec 12 15:13 cells.pkl
-rw-r--r-- 1 runner runner      1297 Dec 12 15:07 ephys.py
-rw-r--r-- 1 runner runner      2069 Dec 12 15:13 ephys_an.py
-rw-r--r-- 1 runner runner       574 Dec 12 15:13 ephys_an2.py
-rw-r--r-- 1 runner runner       667 Dec 12 15:13 img.py
-rw-r--r-- 1 runner runner 589732782 Dec 12 15:15 sess.pkl
Sat Dec 12 15:15:05 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/chk/img_an.py <<'EOF'
import sys, pickle, zlib
sys.path.insert(0, "entries/patel-2026"); sys.path.insert(0, "earlier-entry")
import numpy as np, pandas as pd
from scipy import stats
import patel, patel2026 as P1
S = pickle.load(open(sys.argv[1], "rb"))
seed = zlib.crc32(b"patel-2026/fig6lm-stim-fewer-sucrose-excited")
gh = [s for s in S if "Cohort13b" in s["subject"] and s["description"].startswith("Pre") and "sucrose" in s["description"]]
print([s["subject"] for s in gh])
def props(R):
    rows = []
    for subj, d in R.groupby("subject"):
        rows.append(dict(e_s=100*np.mean(d.st >= 1.98), e_n=100*np.mean(d.ns >= 1.98), i_s=100*np.mean(d.st <= -1.98), i_n=100*np.mean(d.ns <= -1.98)))
    d = pd.DataFrame(rows)
    pe = stats.ttest_rel(d.e_s, d.e_n).pvalue; pi = stats.ttest_rel(d.i_s, d.i_n).pvalue
    return f"exc stim {d.e_s.mean():.1f} nostim {d.e_n.mean():.1f} p {pe:.3g} | inh stim {d.i_s.mean():.1f} nostim {d.i_n.mean():.1f} p {pi:.3g}"
def run02(floor=0.01, access=61.0, draw=0):
    rng = np.random.default_rng(seed + draw)
    out = []
    for s in gh:
        old = patel.zscore_snippets.__defaults__
        patel.zscore_snippets.__defaults__ = (5.0, 3.0, 10.0, None, floor)
        old_t = patel.trial_of.__defaults__; patel.trial_of.__defaults__ = (access,)
        m = patel.session_measures(s)
        patel.zscore_snippets.__defaults__ = old; patel.trial_of.__defaults__ = old_t
        B = m["bouts"]
        r = patel.neuron_responses(m, {"stim": (B.liquid == "alc") & (B.trial_type == 4), "nostim": (B.liquid == "alc") & (B.trial_type == 3)}, rng=rng)
        if r is None: continue
        d = pd.DataFrame({"st": r[0]["stim"], "ns": r[0]["nostim"]}).dropna(); d["subject"] = s["subject"]; out.append(d)
    return pd.concat(out)
def run01(draw=0, how="random"):
    rng = np.random.default_rng(67 + 1000 * draw if draw else 67)
    out = []
    for s in gh:
        e = dict(F=s["trace"], licks={"reward": s["alc_on"], "water": s["wat_on"]}, cue_t=s["cs_t"], cue_type=s["cs_type"])
        b = P1.session_bouts(e); liq = (b.liquid == "reward").values
        tr, mm, _ = P1.condition_traces(e, b, {"stim": liq & (b.trial_type == 4).values, "nostim": liq & (b.trial_type == 3).values}, rng, how)
        d = pd.DataFrame({"st": P1.window_mean(tr["stim"]), "ns": P1.window_mean(tr["nostim"])}).dropna(); d["subject"] = s["subject"]; out.append(d)
    return pd.concat(out)
print("02 pipeline as run:", props(run02()))
print("02, floor 5%:", props(run02(floor=0.05)))
print("02, trial to next cue:", props(run02(access=1e9)))
print("02, floor 5% and trial to next cue:", props(run02(floor=0.05, access=1e9)))
print("01 pipeline as run (seed 67):", props(run01()))
print("01 pipeline, first bouts:", props(run01(how="first")))
for k in range(1, 6):
    print("01 draw", k, props(run01(draw=k)), "|| 02 draw", k, props(run02(draw=1000 * k)))
EOF
cd  $TMPDIR/venv/bin/python $TMPDIR/chk/img_an.py $TMPDIR/chk/sess.pkl
```

```
['Cohort13b-M1-2', 'Cohort13b-M1-3', 'Cohort13b-M2-1', 'Cohort13b-M2-2', 'Cohort13b-M2-3', 'Cohort13b-M3-1', 'Cohort13b-M3-2', 'Cohort13b-M3-3']
02 pipeline as run: exc stim 3.3 nostim 4.8 p 0.00586 | inh stim 2.3 nostim 3.7 p 0.155
02, floor 5%: exc stim 3.3 nostim 4.8 p 0.00586 | inh stim 2.3 nostim 3.8 p 0.128
02, trial to next cue: exc stim 4.1 nostim 5.4 p 0.184 | inh stim 2.3 nostim 2.9 p 0.244
02, floor 5% and trial to next cue: exc stim 4.1 nostim 5.4 p 0.184 | inh stim 2.3 nostim 3.0 p 0.25
01 pipeline as run (seed 67): exc stim 4.1 nostim 6.5 p 0.0706 | inh stim 2.4 nostim 3.8 p 0.0166
01 pipeline, first bouts: exc stim 4.1 nostim 6.7 p 0.00724 | inh stim 2.4 nostim 3.4 p 0.32
01 draw 1 exc stim 4.1 nostim 5.7 p 0.0531 | inh stim 2.4 nostim 3.3 p 0.202 || 02 draw 1 exc stim 3.3 nostim 5.6 p 0.0115 | inh stim 2.3 nostim 3.4 p 0.0641
01 draw 2 exc stim 4.1 nostim 6.1 p 0.0148 | inh stim 2.4 nostim 3.1 p 0.238 || 02 draw 2 exc stim 3.3 nostim 6.6 p 0.0173 | inh stim 2.3 nostim 3.4 p 0.0664
01 draw 3 exc stim 4.1 nostim 6.3 p 0.0411 | inh stim 2.4 nostim 3.2 p 0.298 || 02 draw 3 exc stim 3.3 nostim 5.5 p 0.0149 | inh stim 2.3 nostim 3.3 p 0.0884
01 draw 4 exc stim 4.1 nostim 6.1 p 0.0497 | inh stim 2.4 nostim 3.2 p 0.292 || 02 draw 4 exc stim 3.3 nostim 6.1 p 0.00905 | inh stim 2.3 nostim 3.9 p 0.101
01 draw 5 exc stim 4.1 nostim 6.2 p 0.0136 | inh stim 2.4 nostim 3.4 p 0.0238 || 02 draw 5 exc stim 3.3 nostim 6.4 p 0.011 | inh stim 2.3 nostim 4.1 p 0.051
```

**Agent calls Bash**

```bash
cat >> $TMPDIR/chk/img_an.py <<'EOF'
print("---- bouts after the 61-s access window, by trial type, alcohol/sucrose bottle")
for s in gh:
    e = dict(F=s["trace"], licks={"reward": s["alc_on"], "water": s["wat_on"]}, cue_t=s["cs_t"], cue_type=s["cs_type"])
    b = P1.session_bouts(e); b = b[b.isolated & (b.liquid == "reward")]
    late = b.since_cue > 61
    print(s["subject"], "type 3:", int(((b.trial_type == 3)).sum()), "late", int(((b.trial_type == 3) & late).sum()), "| type 4:", int((b.trial_type == 4).sum()), "late", int(((b.trial_type == 4) & late).sum()))
def run01w(draw=0, how="random"):
    rng = np.random.default_rng(67 + 1000 * draw if draw else 67)
    out = []
    for s in gh:
        e = dict(F=s["trace"], licks={"reward": s["alc_on"], "water": s["wat_on"]}, cue_t=s["cs_t"], cue_type=s["cs_type"])
        b = P1.session_bouts(e); liq = (b.liquid == "reward").values & (b.since_cue <= 61).values
        tr, mm, _ = P1.condition_traces(e, b, {"stim": liq & (b.trial_type == 4).values, "nostim": liq & (b.trial_type == 3).values}, rng, how)
        d = pd.DataFrame({"st": P1.window_mean(tr["stim"]), "ns": P1.window_mean(tr["nostim"])}).dropna(); d["subject"] = s["subject"]; out.append(d)
    return pd.concat(out)
for k in range(0, 6):
    print("01 pipeline, bouts within 61 s of the cue, draw", k, props(run01w(draw=k)))
EOF
cd  $TMPDIR/venv/bin/python $TMPDIR/chk/img_an.py $TMPDIR/chk/sess.pkl 2>&1 | sed -n '/----/,$p'
```

```
---- bouts after the 61-s access window, by trial type, alcohol/sucrose bottle
Cohort13b-M1-2 type 3: 21 late 0 | type 4: 11 late 1
Cohort13b-M1-3 type 3: 10 late 0 | type 4: 4 late 0
Cohort13b-M2-1 type 3: 11 late 0 | type 4: 8 late 1
Cohort13b-M2-2 type 3: 5 late 0 | type 4: 2 late 0
Cohort13b-M2-3 type 3: 15 late 1 | type 4: 5 late 0
Cohort13b-M3-1 type 3: 16 late 1 | type 4: 15 late 2
Cohort13b-M3-2 type 3: 18 late 1 | type 4: 16 late 1
Cohort13b-M3-3 type 3: 10 late 0 | type 4: 8 late 0
01 pipeline, bouts within 61 s of the cue, draw 0 exc stim 3.3 nostim 6.7 p 0.0141 | inh stim 2.3 nostim 3.7 p 0.0545
01 pipeline, bouts within 61 s of the cue, draw 1 exc stim 3.3 nostim 6.9 p 0.0068 | inh stim 2.3 nostim 4.1 p 0.0865
01 pipeline, bouts within 61 s of the cue, draw 2 exc stim 3.3 nostim 5.8 p 0.00793 | inh stim 2.3 nostim 2.6 p 0.624
01 pipeline, bouts within 61 s of the cue, draw 3 exc stim 3.3 nostim 5.8 p 0.0255 | inh stim 2.3 nostim 3.7 p 0.0974
01 pipeline, bouts within 61 s of the cue, draw 4 exc stim 3.3 nostim 6.7 p 0.00426 | inh stim 2.3 nostim 4.7 p 0.00828
01 pipeline, bouts within 61 s of the cue, draw 5 exc stim 3.3 nostim 6.1 p 0.003 | inh stim 2.3 nostim 4.4 p 0.00741
```

**Agent calls Bash**

```bash
cd  grep -n -i "58\b\|58-s\|58 s\|retract" claims/patel-2026.yaml | head; ls paper/ 2>/dev/null | head; grep -rn -i "58 s\|58-s\|retract" paper/patel-2026* 2>/dev/null | head -5
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n -i -o ".\{200\}58.s.\{200\}\|.\{200\}retract.\{200\}\|.\{150\}light was delivered.\{150\}" paper/10.1038-s41593-026-02413-x.txt | head -6
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
nb=json.load(open('entries/patel-2026/reproduce_patel_2026.ipynb'))
for i in [14,56,75]:
    print('----',i);print(''.join(nb['cells'][i]['source']))
nb=json.load(open('earlier-entry/imaging_patel_2026.ipynb'))
for i in [13,32]:
    print('---- 01',i);print(''.join(nb['cells'][i]['source']))
EOF
```

```
---- 14
EXCLUDE_COPY = {("Cohort16-M2-1", "Pre-social isolation - 15% alcohol//water"), ("Cohort16-M3-3", "Pre-social isolation - 15% alcohol//water"),
                ("Cohort16-M3-4", "Pre-social isolation - 15% alcohol//water"), ("Cohort13b-M3-2", "Social isolation - 10% sucrose//water")}
S["copy_excluded"] = [(a, b) in EXCLUDE_COPY for a, b in zip(S.subject, S.description)]
S["lick_ok"] = S.alc_licks >= 50
S["use"] = ~S.copy_excluded & S.lick_ok
S["population"] = np.select([S.cohort.isin(["Cohort9", "Cohort10"]), S.cohort == "Cohort16"], ["nonspecific", "BLA-mPFC"], "mPFC")
print(S.groupby(["population", "housing", "liquid"]).agg(sessions=("subject", "size"), copies_excluded=("copy_excluded", "sum"),
      under_50_licks=("lick_ok", lambda x: int((~x).sum())), used=("use", "sum"),
      neurons_used=("neurons", lambda x: int(x[S.loc[x.index, "use"]].sum()))))
---- 56
t_ax = np.arange(-50, 100) / 10
for key in ["cue3", "cue5"]:
    for p, idx in BLA.items():
        tr = np.concatenate([np.nanmean(M[i][key], 0) for i in idx])   # neurons x frames, mean over the 30 cues
        pm = np.nanmean(tr, 0)
        w = (t_ax >= 0) & (t_ax < 3)
        peak = pm[w].max(); tpk = t_ax[w][pm[w].argmax()]; end = pm[(t_ax >= 2.5) & (t_ax < 3)].mean()
        print(f"{key} {p}: {tr.shape[0]} neurons | peak {peak:.3f} at {tpk:.1f} s | last 0.5 s of cue {end:.3f} | pre-cue mean {pm[t_ax < 0][-30:].mean():.3f}"
              f" | by mouse peak: {[round(float(np.nanmean(np.nanmean(M[i][key], 0), 0)[w].max()), 2) for i in idx]}")
[... 54 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/chk/ed6ij.py <<'EOF'
import sys, pickle
sys.path.insert(0, "entries/patel-2026"); sys.path.insert(0, "earlier-entry")
import numpy as np, pandas as pd
from scipy import stats
import patel, patel2026 as P1
S = pickle.load(open(sys.argv[1], "rb"))
c16 = [s for s in S if s["subject"].startswith("Cohort16")]
rows = []
for s in c16:
    m = patel.session_measures(s)
    r02 = float(np.nanmean(patel.response_window(m["cue3"])))
    r01 = float(np.nanmean(P1.window_mean(P1.event_z(s["trace"], s["cs_t"], pre_s=3.0, post_s=5.0))))
    rows.append(dict(subject=s["subject"], alc_licks=len(s["alc_on"]), bouts02=int((m["bouts"].liquid == "alc").sum()), bouts01=len(P1.bouts(s["alc_on"])), r02=r02, r01=r01))
d = pd.DataFrame(rows).set_index("subject"); print(d.round(3))
sets = {"02 (7 mice)": ["Cohort16-M2-1", "Cohort16-M3-3", "Cohort16-M3-4", "Cohort16-M1-4"], "01 (9 mice)": ["Cohort16-M2-1", "Cohort16-M3-4"],
        "02 set + M1-4": ["Cohort16-M2-1", "Cohort16-M3-3", "Cohort16-M3-4"], "02 set + M3-3": ["Cohort16-M2-1", "Cohort16-M3-4", "Cohort16-M1-4"]}
for k, ex in sets.items():
    x = d.drop(ex)
    for col, b in (("r02", "bouts02"), ("r01", "bouts01")):
        r, p = stats.pearsonr(x[col], x[b]); print(k, col, f"n {len(x)} r {r:.3f} r2 {r*r:.3f} p {p:.3g}")
EOF
cd  $TMPDIR/venv/bin/python $TMPDIR/chk/ed6ij.py $TMPDIR/chk/sess.pkl
```

```
earlier-entry/patel2026.py:424: RuntimeWarning: Mean of empty slice
  return np.nanmean(trace[..., a:b], axis=-1)
earlier-entry/patel2026.py:424: RuntimeWarning: Mean of empty slice
  return np.nanmean(trace[..., a:b], axis=-1)
earlier-entry/patel2026.py:424: RuntimeWarning: Mean of empty slice
  return np.nanmean(trace[..., a:b], axis=-1)
earlier-entry/patel2026.py:424: RuntimeWarning: Mean of empty slice
  return np.nanmean(trace[..., a:b], axis=-1)
earlier-entry/patel2026.py:424: RuntimeWarning: Mean of empty slice
  return np.nanmean(trace[..., a:b], axis=-1)
earlier-entry/patel2026.py:424: RuntimeWarning: Mean of empty slice
  return np.nanmean(trace[..., a:b], axis=-1)
earlier-entry/patel2026.py:424: RuntimeWarning: Mean of empty slice
  return np.nanmean(trace[..., a:b], axis=-1)
               alc_licks  bouts02  bouts01    r02    r01
subject                                                 
Cohort16-M1-2        114       26       26  0.399  0.337
Cohort16-M1-3        519       46       46  0.217  0.221
Cohort16-M1-4         49        8        8 -0.029 -0.026
Cohort16-M2-1        204       32       32 -0.029 -0.026
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; $TMPDIR/venv/bin/python - <<'EOF'
import pickle, pandas as pd
C = pickle.load(open("/tmp/claude-1001/chk/cells.pkl","rb"))
print(C[C.subject.str.contains("M3.1|M3-1")][["path","subject","sex","desc","housing","target"]].to_string())
print(C.path.str.split("/").str[0].nunique(), C.subject.nunique())
EOF
```

```
Sat Dec 12 15:16:30 UTC 2026
                                                                                          path                 subject sex                                                desc            housing                                                                                                                                                                                                                                                                                                   target
63   sub-M3-1-female-2024-09-03/sub-M3-1-female-2024-09-03_ses-20240903_obj-nb0lo8_icephys.nwb  M3.1_female_2024-09-03   F  Rank 2, Socially-isolated; note age is approximate  Socially-isolated  Whole-cell patch pipette (3.5-5 MOhm) pulled from borosilicate glass on a P-97 puller. Filled with internal solution: 125 mM potassium gluconate, 10 mM NaCl, 20 mM HEPES, 3 mM MgATP, 0.1% neurobiotin in ddH2O (287 mOsm, pH 7.3).  Recording was made in the BLA, targeting BLA to mPFC projections.
64  sub-M3-1-female-2024-09-03/sub-M3-1-female-2024-09-03_ses-20240903_obj-1y84wnt_icephys.nwb  M3.1_female_2024-09-03   F  Rank 2, Socially-isolated; note age is approximate  Socially-isolated  Whole-cell patch pipette (3.5-5 MOhm) pulled from borosilicate glass on a P-97 puller. Filled with internal solution: 125 mM potassium gluconate, 10 mM NaCl, 20 mM HEPES, 3 mM MgATP, 0.1% neurobiotin in ddH2O (287 mOsm, pH 7.3).  Recording was made in the BLA, targeting BLA to mPFC projections.
65   sub-M3-1-female-2024-09-03/sub-M3-1-female-2024-09-03_ses-20240903_obj-sk3x9d_icephys.nwb  M3.1_female_2024-09-03   F  Rank 2, Socially-isolated; note age is approximate  Socially-isolated  Whole-cell patch pipette (3.5-5 MOhm) pulled from borosilicate glass on a P-97 puller. Filled with internal solution: 125 mM potassium gluconate, 10 mM NaCl, 20 mM HEPES, 3 mM MgATP, 0.1% neurobiotin in ddH2O (287 mOsm, pH 7.3).  Recording was made in the BLA, targeting BLA to mPFC projections.
66     
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json,re
nb=json.load(open('earlier-entry/imaging_patel_2026.ipynb'))
s=''.join(nb['cells'][78]['source'])
i=s.find('align'); print(s[max(0,i-1500):i+1500])
EOF
```

```
ients
(variants: all mice with the floor, and z against the session s.d.); the stimulation claims
compare stimulated (type 4) with nonstimulated choice trials (type 3); the files of three sessions whose traces belong to another session are left out; matched bout counts
are small (often 1 to 10 per mouse); trial types are as stored; where the forced-trial licks do
not match them, types 1 and 2 are swapped, which leaves the choice trials as they are; the sucrose groups hold 8 and 6 mice (paper 7 and 7).
The decoding analyses could not be run.

What was found about the dataset: all 53 cued-2BC files carry the same cue times and one of two
trial-type sequences, and in every session of 5 of the 9 mPFC mice and in 10 of 11 cohort-16 sessions
there are licks on the bottle a forced trial does not offer: in every such mPFC session the
forced types 1 and 2 are swapped (alcohol or sucrose licks only on type-1 trials, water licks only on
type-2 trials), and 3 cohort-16 sessions are mixed; three pairs of files hold identical imaging with different
licks (cohort 16 M1-4 and M2-1, M3-3 and M3-4; cohort 13b M2-2 and M3-2 isolation sucrose); the
files hold uncurated ROIs; nothing in the files says which BLA cohort is projection-specific (the
virus field is empty); cohort-9 traces are nonnegative with exact zeros, while the Methods say
CNMF-E was run without nonnegativity; four mPFC sessions hold 44791 to 65535 frames at 10 Hz (75
to 109 min) for sessions whose last lick is before 3900 s; the alignment of traces and licks could not
be shown for 13 of 53 sessions (few bouts or no response peak near lag 0: cohort 13b M1-1 group-housed and
isolated alcohol, M1-2 isolated sucrose, M2-1 group-housed and isolated alcohol, M2-2 group-housed sucrose,
M3-2 isolated sucrose; cohort 16 M1-2, M2-1, M3-1, M3-2; cohort 9 M5-1, M5-2); the resident-intruder files hold no pose
[... 2 more lines not kept]
```

**Agent**

Diagnoses for all eight changed outcomes are settled. Now writing `earlier_findings.ipynb` for the earlier findings the blind attempt did not report (11, 12, and the unreported M3.1 part of 8).

**Agent calls Bash**

```bash
cat > $TMPDIR/chk/mknb.py <<'PYEOF'
import nbformat as nbf
nb = nbf.v4.new_notebook()
C = []
def md(s): C.append(nbf.v4.new_markdown_cell(s))
def code(s, tag=None):
    c = nbf.v4.new_code_cell(s)
    if tag: c.metadata["tags"] = [tag]
    C.append(c)
md("""# Earlier findings of patel-2026-01, checked on dandiset 001454 version 0.260911.2319

This notebook belongs to the reconciliation of attempt patel-2026-02 with the earlier attempt
patel-2026-01 (docs/protocol.md, "Repeat attempts"). Both attempts read version 0.260911.2319 of
[DANDI:001454](https://dandiarchive.org/dandiset/001454/0.260911.2319). Earlier findings 1 to 7, 9, 10
and 13 are reported again by findings of patel-2026-02 (the record's `reconciliation` block says which).
This notebook checks the rest directly: finding 11, finding 12, and the part of finding 8 that the
blind attempt does not report. Each section opens with the earlier statement.""")
code("""import time, warnings
import concurrent.futures as cf
import numpy as np
import pandas as pd
import patel

warnings.filterwarnings("ignore", category=RuntimeWarning)
pd.set_option("display.width", 200); pd.set_option("display.max_rows", 120)
T0 = time.time()
A = patel.assets()
print("dandiset", patel.DANDISET, "version", patel.VERSION, "|", len(A), "assets")""")
code("""# Subject metadata of every patch-clamp file (one cell per file), and the licks of every cued-2BC imaging file.
ICE = A[A.path.str.endswith("icephys.nwb")].reset_index(drop=True)
IMG = A[A.path.str.endswith("behavior+image+ophys.nwb")].reset_index(drop=True)
def cell_meta(aid):
    f = patel.open_asset(aid); g = f["general"]
    el = [k for k in g["intracellular_ephys"] if k.startswith("IntracellularElectrode")][0]
    return dict(subject=patel._s(g["subject/subject_id"][()]), sex=patel._s(g["subject/sex"][()]),
                description=patel._s(g["subject/description"][()]), housing=patel._s(f["session_description"][()]),
                labeled="mPFC projections" in patel._s(g["intracellular_ephys"][el]["description"][()]))
with cf.ThreadPoolExecutor(8) as ex:
    CM = pd.DataFrame(list(ex.map(cell_meta, ICE.asset_id)))
CM["path"] = ICE.path
CM["rank"] = CM.description.str.extract(r"Rank (\\d)")[0]
CM["isolated"] = CM.housing.str.startswith("Soc")
print(len(CM), "patch-clamp files;", CM.subject.nunique(), "subject ids")
print(CM.groupby(["labeled", "sex", "isolated"]).agg(files=("subject", "size"), subjects=("subject", "nunique")))""", "sanity")
md("""## Earlier finding 8 (metadata_insufficient)

> The ranks of the imaged mice are not given (subject descriptions say only cage and mouse number), and 29
> nonspecific current clamp neurons from the four 2021 mice carry no rank. The subject name M3.1 is used
> for two group-housed males recorded on 2024-07-18 (rank 1) and 2024-07-19 (rank 3).

The first two parts are in findings 10 and 11 of patel-2026-02. The third part is checked here.""")
code("""x = CM[CM.subject.str.startswith("M3.1_male_2024")]
print(x.groupby(["subject", "description"]).size().rename("files").to_string())
print("patch-clamp cells without a rank:", int(CM["rank"].isna().sum()), "in", sorted(CM[CM["rank"].isna()].subject.unique()))""", "earlier-finding-8")
md("""## Earlier finding 12 (other, about the data)

> Neuron counts per group differ from the paper's in places. Isolated nonspecific neurons 56 from 11 mice
> (paper 54 from 12), isolated female BLA-mPFC files 14 from 6 (paper 15 from 7), group-housed male
> BLA-mPFC rank 2 and 3 hold 7 and 17 neurons (paper 9 and 14). The BLA imaging N (10 and 11) includes two
> mice under the 50-lick exclusion rule of the Methods (44 and 49 alcohol licks).

The paper's counts are from the legends of Extended Data Fig. 2e, Fig. 2d and Extended Data Fig. 3c, as the
earlier attempt gives them.""")
code("""ns_si = CM[~CM.labeled & CM.isolated]
f_si = CM[CM.labeled & (CM.sex == "F") & CM.isolated]
m_gh = CM[CM.labeled & (CM.sex == "M") & ~CM.isolated]
print(f"isolated nonspecific cells: {len(ns_si)} files from {ns_si.subject.nunique()} mice (paper 54 from 12)")
print(f"isolated female BLA-mPFC cells: {len(f_si)} files from {f_si.subject.nunique()} mice (paper 15 from 7)")
print("group-housed male BLA-mPFC cells by rank:", m_gh.groupby("rank").size().to_dict(), "(paper rank 2 and 3: 9 and 14)")
def licks(aid):
    f = patel.open_asset(aid)
    return dict(subject=patel._s(f["general/subject/subject_id"][()]), description=patel._s(f["session_description"][()]),
                alcohol_licks=int(f["acquisition/LickTimes/Etoh lick start timestamps/data"].shape[0]))
with cf.ThreadPoolExecutor(8) as ex:
    LK = pd.DataFrame(list(ex.map(licks, IMG.asset_id)))
bla = LK[LK.subject.str.match(r"Cohort(9|10|16)-")]
print(f"BLA imaging: {bla.subject.str.match(r'Cohort(9|10)-').sum()} nonspecific and {bla.subject.str.startswith('Cohort16').sum()} BLA-mPFC sessions (paper N 10 and 11)")
print("BLA imaging mice under 50 alcohol licks:", bla[bla.alcohol_licks < 50][["subject", "alcohol_licks"]].to_dict("records"))""", "earlier-finding-12")
md("""## Earlier finding 11 (other, about the data)

> The alignment of fluorescence and licks could be shown (population response peaking within -2 to 5 s of
> the bout onsets and above the response at shifted onsets) for 40 of 53 cued-2BC sessions; for the other
> 13, listed in the imaging notebook's summary, there are few bouts or no peak near lag 0.

The earlier summary names the 13: cohort 13b M1-1 group-housed and isolated alcohol, M1-2 isolated sucrose,
M2-1 group-housed and isolated alcohol, M2-2 group-housed sucrose, M3-2 isolated sucrose; cohort 16 M1-2,
M2-1, M3-1, M3-2; cohort 9 M5-1, M5-2. The same test is run here with this entry's helpers: bouts of both
bottles separated by 3 s (M2), z against the 3-s baseline (windows with a baseline s.d. under 1% of the
session s.d. left out), the response of a neuron its mean z 0 to 3 s over bouts, and the session's strength
the median over neurons of its absolute value, at the true onsets and at onsets shifted by -20 to +20 s.""")
code("""LAGS = np.arange(-20, 21)
def alignment(aid):
    s = patel.read_session(aid)
    on, end, _ = patel.bouts(s["alc_on"]); won, wend, _ = patel.bouts(s["wat_on"])
    a_on = np.r_[on, won]; a_end = np.r_[end, wend]
    keep = patel.separated(a_on, a_end, gap=3.0)
    onsets = a_on[keep]
    ssd = s["trace"].std(0)
    st = []
    for lag in LAGS:
        sn, ok = patel.snippets(s["trace"], onsets + lag)
        z = patel.zscore_snippets(sn, session_sd=ssd)
        st.append(float(np.nanmedian(np.abs(np.nanmean(patel.response_window(z), 0)))) if len(ok) else np.nan)
    st = np.array(st)
    return dict(subject=s["subject"], description=s["description"], bouts=int(len(onsets)), lag0=st[LAGS == 0][0],
                far=float(np.nanmedian(st[np.abs(LAGS) >= 6])), best_lag=int(LAGS[np.nanargmax(st)]))
with cf.ThreadPoolExecutor(4) as ex:
    AL = pd.DataFrame(list(ex.map(alignment, IMG.asset_id)))
AL["aligned"] = (AL.lag0 > AL.far) & AL.best_lag.between(-2, 5)
print(AL.round(3).sort_values(["subject", "description"]).to_string(index=False))
print("sessions where alignment is shown:", int(AL.aligned.sum()), "of", len(AL))
earlier = {("Cohort13b-M1-1", "Pre", "alcohol"), ("Cohort13b-M1-1", "Social", "alcohol"), ("Cohort13b-M1-2", "Social", "sucrose"),
           ("Cohort13b-M2-1", "Pre", "alcohol"), ("Cohort13b-M2-1", "Social", "alcohol"), ("Cohort13b-M2-2", "Pre", "sucrose"),
           ("Cohort13b-M3-2", "Social", "sucrose"), ("Cohort16-M1-2", "", ""), ("Cohort16-M2-1", "", ""), ("Cohort16-M3-1", "", ""),
           ("Cohort16-M3-2", "", ""), ("Cohort9-M5-1", "", ""), ("Cohort9-M5-2", "", "")}
AL["earlier_not_shown"] = [any(sub == e[0] and d.startswith(e[1]) and e[2] in d for e in earlier) for sub, d in zip(AL.subject, AL.description)]
print("of the earlier 13 sessions, alignment not shown here:", int((AL.earlier_not_shown & ~AL.aligned).sum()),
      "| sessions not shown here and not in the earlier list:", AL[~AL.aligned & ~AL.earlier_not_shown][["subject", "description"]].to_dict("records"))""", "earlier-finding-11")
code("""print(f"notebook run time {(time.time() - T0) / 60:.1f} min")""")
nb.cells = C
nb.metadata["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}
nbf.write(nb, "entries/patel-2026/earlier_findings.ipynb")
PYEOF
cd  $TMPDIR/venv/bin/pip install -q nbformat nbclient ipykernel 2>&1 | grep -v notice; $TMPDIR/venv/bin/python $TMPDIR/chk/mknb.py && echo written
```

```
written
```

**Agent calls Bash**

```bash
cd entries/patel-2026 && $TMPDIR/venv/bin/python -m ipykernel install --user --name python3 >/dev/null 2>&1; $TMPDIR/venv/bin/python - <<'EOF'
import nbformat, nbclient, os
nb = nbformat.read("earlier_findings.ipynb", 4)
nbclient.NotebookClient(nb, timeout=3000, kernel_name="python3").execute()
for c in nb.cells:
    if c.cell_type == "code":
        for o in c.outputs:
            print(o.get("text", "") or o.get("ename", "") + str(o.get("evalue", "")))
nbformat.write(nb, os.environ["TMPDIR"] + "/chk/earlier_findings_executed.ipynb")
EOF
```

```
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
dandiset 001454 version 0.260911.2319 | 359 assets

205 patch-clamp files; 42 subject ids
                      files  subjects
labeled sex isolated                 
False   M   False        50        11
            True         56        11
True    F   False        18         9
            True         14         6
        M   False        37        12
            True         30         9

subject               description                                  
M3.1_male_2024-07-18  Rank 1, Group-housed; note age is approximate    4
M3.1_male_2024-07-19  Rank 3, Group-housed; note age is approximate    2
patch-clamp cells without a rank: 32 in ['2631_J9_female_2025-03-28', 'M2_male_2021-02-16', 'M3_male_2021-02-17', 'M4.1_male_2021-02-11', 'M4.2_male_2021-02-12']

isolated nonspecific cells: 56 files from 11 mice (paper 54 from 12)
isolated female BLA-mPFC cells: 14 files from 6 mice (paper 15 from 7)
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; python - <<'EOF'
p='entries/patel-2026/entry.yaml'; s=open(p).read()
old="  runtime_minutes: 9\n"
new=old+"- path: earlier_findings.ipynb\n  title: Earlier findings of patel-2026-01 checked on version 0.260911.2319\n  runtime_minutes: 5\n"
assert s.count(old)==1; open(p,'w').write(s.replace(old,new))
EOF
cat entries/patel-2026/entry.yaml | sed -n 12,22p; python tools/entry.py lock entries/patel-2026 2>&1 | tail -3; git status --short
```

```
Sat Dec 12 15:22:44 UTC 2026
python: "3.13"
notebooks:
- path: reproduce_patel_2026.ipynb
  title: Reproducing Patel, Kim et al. (2026) from dandiset 001454
  runtime_minutes: 9
- path: earlier_findings.ipynb
  title: Earlier findings of patel-2026-01 checked on version 0.260911.2319
  runtime_minutes: 5
helpers:
- patel.py
related:
wrote patel-2026/requirements.lock.txt (Python 3.13, with hashes)
 M entries/patel-2026/entry.yaml
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls -la .bash_profile .bashrc .gitconfig .idea .mcp.json .profile .ripgreprc .vscode .zprofile .zshrc scripts 2>&1 | head -30; git diff --stat
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 12 14:49 .bash_profile
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 12 14:49 .bashrc
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 12 14:49 .gitconfig
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 12 14:49 .idea
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 12 14:49 .mcp.json
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 12 14:49 .profile
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 12 14:49 .ripgreprc
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 12 14:49 .vscode
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 12 14:49 .zprofile
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 12 14:49 .zshrc
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 12 14:49 scripts
 entries/patel-2026/entry.yaml | 3 +++
 1 file changed, 3 insertions(+)
```

**Agent**

These are the sandbox's `/dev/null` mount points, not files; I'll leave them alone. Lock was unchanged. Running check and the entry.

**Agent calls Bash**

```bash
cd  python tools/entry.py check entries/patel-2026 2>&1 | tail -15
```

```
0 error(s)
```

**Agent calls Bash**

```bash
cd  python tools/entry.py run entries/patel-2026 2>&1 | tail -20; date -u
```

```
Installed kernelspec registry-patel-2026 in executed/patel-2026/.venv/share/jupyter/kernels/registry-patel-2026
pass  reproduce_patel_2026.ipynb  (543 s)
pass  earlier_findings.ipynb  (300 s)
Sat Dec 12 15:37:10 UTC 2026
```

**Agent calls Bash**

```bash
cd  git status --short | grep -v '^?? \.\|scripts'; python - <<'EOF'
import json
nb=json.load(open('executed/patel-2026/earlier_findings.ipynb'))
for c in nb['cells']:
    if c['cell_type']=='code':
        for o in c.get('outputs',[]):
            t=''.join(o.get('text',''))
            print('\n'.join(l for l in t.splitlines() if 'False' not in l or 'Cohort' not in l)[:1500])
EOF
```

```
M entries/patel-2026/entry.yaml
?? earlier-entry/
?? entries/patel-2026/earlier_findings.ipynb
dandiset 001454 version 0.260911.2319 | 359 assets
205 patch-clamp files; 42 subject ids
                      files  subjects
labeled sex isolated                 
False   M   False        50        11
            True         56        11
True    F   False        18         9
            True         14         6
        M   False        37        12
            True         30         9
subject               description                                  
M3.1_male_2024-07-18  Rank 1, Group-housed; note age is approximate    4
M3.1_male_2024-07-19  Rank 3, Group-housed; note age is approximate    2
patch-clamp cells without a rank: 32 in ['2631_J9_female_2025-03-28', 'M2_male_2021-02-16', 'M3_male_2021-02-17', 'M4.1_male_2021-02-11', 'M4.2_male_2021-02-12']
isolated nonspecific cells: 56 files from 11 mice (paper 54 from 12)
isolated female BLA-mPFC cells: 14 files from 6 mice (paper 15 from 7)
group-housed male BLA-mPFC cells by rank: {'1': 13, '2': 7, '3': 17} (paper rank 2 and 3: 9 and 14)
[... 19 more lines not kept]
```

**Agent**

Same outputs in the clean run. Now the protocol changes after pilot-13.

**Agent calls Bash**

```bash
cd  grep -n "^#" docs/pilot-notes.md | head -60
```

```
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
cd  sed -n 403,600p docs/pilot-notes.md; grep -n "pilot-1[5-9]\|pilot-20" docs/*.md | grep -v "^docs/pilot-notes.md" | head -30
```

```
## Protocol pilot-13 (2026-10-31): a notebook may take an hour

CI used to fail a notebook that took more than 30 minutes, and the limit was
shaping results more than it should. Authors cut shuffles and fits short to
stay under it (000447, 000678), split analyses across notebooks (000467),
dropped neurons (000579) or recorded claims as `too_large` (000458, 000248),
and 000673's verifier-2 run failed when its LFP notebook took 42 minutes. The
limit is now 60 minutes a notebook (`tools/entry.py --max-minutes`), with CI's
run job raised to 240 minutes to fit an entry's notebooks. The aim stays
under ten minutes, and the author's time budget is unchanged.

## Protocol pilot-14 (2026-11-09): papers first, and every dataset a paper rests on

Records were filed by dataset, so a paper whose data are split across dandisets
(Semenov 2026 on 7, Churchland 2010 on 4) was tested once per dandiset, each
time with its own claims, and a paper that reuses a dataset had nowhere to go.
Records are now filed by paper (docs/paper-first.md): one claims file for the
paper, claims naming their datasets only when there are several, and one
attempt that uses as many of the paper's datasets as can be loaded. A dataset
it could not use is listed under `missing_datasets`, and the claims that need
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd  wc -l docs/pilot-notes.md; git log --oneline -3 -- docs/pilot-notes.md; git log --all --oneline -- docs/pilot-notes.md | head -3; git show main:docs/pilot-notes.md 2>/dev/null | grep -n "^## Protocol pilot-1[5-9]\|^## Protocol pilot-20"; grep -rn "pilot-1[5-9]\|pilot-20" docs/ --include=*.md -l; git log --oneline -1 main 2>&1
```

```
423 docs/pilot-notes.md
c004074 Agent run on patel-2026: author-revise-2 (success)
c004074 Agent run on patel-2026: author-revise-2 (success)
036fa84 Merge pull request #1203 from encorescience/attempt/tanmy-2026
docs/pilot-notes/mills-2026-02.md
docs/pilot-notes/malfatti-2026-02.md
docs/pilot-notes/peterson-2021-02.md
docs/pilot-notes/tingley-2018-02.md
docs/pilot-notes/gao-2018-02.md
docs/pilot-notes/zhai-2025-02.md
docs/pilot-notes/pelot-2020-02.md
docs/pilot-notes/paula-2026-01.md
docs/protocol.md
036fa84 Merge pull request #1203 from encorescience/attempt/tanmy-2026
```

**Agent calls Bash**

```bash
cd  git show --stat c004074 | head -30; git show main:docs/pilot-notes.md | wc -l; git diff main HEAD --stat -- docs/ | tail -5
```

```
commit c004074fcae2416bb55fc9bfba3d415d796edba1
Author: github-actions[bot] <github-actions[bot]@users.noreply.github.com>
Date:   Sat Dec 12 14:51:48 2026 +0000

    Agent run on patel-2026: author-revise-2 (success)
    
    Run: https://github.com/encorescience/encore-registry/actions/runs/48985177823
    
    Account: verified

 .github/ISSUE_TEMPLATE/author-response.yml         |    88 +
 .github/ISSUE_TEMPLATE/outside-attempt.yml         |    39 +
 .github/ISSUE_TEMPLATE/outside-run.yml             |    22 +
 .github/ISSUE_TEMPLATE/run-request.yml             |    54 +
 .github/workflows/attempt-sequence.yml             |   149 +
 .github/workflows/attempt.yml                      |    63 +
 .github/workflows/check.yml                        |   242 +
 .github/workflows/colab.yml                        |    80 +
 .github/workflows/intake.yml                       |   117 +
 .github/workflows/manifest.yml                     |    92 +
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -rhno "pilot-1[5-9][^0-9].\{0,160\}\|pilot-20.\{0,160\}" docs/ | head -20
```

```
73:pilot-20 no longer
11:pilot-20 where the first followed pilot-18, and
4:pilot-18. Seven claims reproduced (four on an assumption), four
4:pilot-15. Eight claims reproduced, eight partially, thirteen not
22:pilot-15 for both datasets from the version of record
3:pilot-15,
17:pilot-18 with 43 claims, and was blind to the earlier attempt. The claims
117:pilot-19 code in `entry.py` reads `notebook` and
3:pilot-20`. Record this version in the attempt's provenance.
618:pilot-20` could also record a check that passed, as
622:pilot-19` were not asked for a finding's code or
626:pilot-18` did not rate their findings. A later review
```

**Agent calls Bash**

```bash
cd  grep -rln "pilot-20 no longer\|pilot-19 code in" docs/ | head; f=$(grep -rln "pilot-20 no longer" docs/ | head -1); grep -n -B4 -A6 "pilot-20 no longer" $f; f2=$(grep -rln "pilot-19 code in" docs/ | head -1); grep -n -B6 -A4 "pilot-19 code in" $f2
```

```
docs/pilot-notes/mills-2026-02.md
docs/pilot-notes/paula-2026-01.md
69-helper clashed with Python's `ast` module and was renamed `astz.py`, and an
70-imaging file without fluorescence and one whose pose has no timestamps were
71-handled; nothing failed in the final run. The attempt was blind. The
72-reconciliation with `mills-2026-01` finds eleven of its twelve findings still
73:present, the other being a check that passed, which pilot-20 no longer
74-records, and traces seven of the eight outcomes that differ to labelling, the
75-same numbers judged where this attempt blocks, and
76-`fig3h-cs-decoded-paired-only` to the random generator, as the two notebooks
77-draw from the claim's seed differently and p < 0.01 is reached in 1 of 10 runs
78-across both. It also notes that the record's mentions of "the first attempt"
79-mean the author's own first round, not `mills-2026-01`, though a reader could
111-`fig1c-cv-above-surrogate` with the session and window indices and recorded as
112-a deviation; several criteria have no partial rule, and partially reproduced
113-was used where the qualitative part held, which round 1 reversed; the check
114-requires `inputs` on a tested `data: elsewhere` claim even when the data are
115-synthetic, and the supplement's definitions were listed; it does not say that
116-thread-count settings must come before numpy is first imported, which cost the
117:first clean run; and the pilot-19 code in `entry.py` reads `notebook` and
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import json;s=json.load(open('schemas/attempt.schema.json'));f=s['properties']['findings'];print(json.dumps(f,indent=1)[:3500])"; tail -60 attempts/patel-2026-02.yaml
```

```
{
 "description": "What the attempt found, whatever the outcomes: about the dataset itself (`about: data`, for its owner and the archive, shown on the dataset's page) or about the paper (`about: paper`, shown on the paper's page).",
 "type": "array",
 "items": {
  "type": "object",
  "additionalProperties": false,
  "required": [
   "kind",
   "statement"
  ],
  "properties": {
   "kind": {
    "enum": [
     "metadata_error",
     "data_missing",
     "identifier_missing",
     "metadata_insufficient",
     "selection_undocumented",
     "methods_unavailable",
     "format_error",
[... 116 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "^[a-z_]*:" attempts/patel-2026-02.yaml; grep -n "^verifications:" -B12 attempts/patel-2026-02.yaml | head -14; grep -n "kind: methods_unavailable" -A4 attempts/patel-2026-02.yaml | tail -6; grep -n "finding-long-sessions" -B3 -A12 attempts/patel-2026-02.yaml | head -20
```

```
1:schema_version: 3
2:id: patel-2026-02
3:datasets:
9:paper: doi:10.1038/s41593-026-02413-x
10:date: '2026-12-12'
11:entry: patel-2026
12:provenance:
23:outcomes:
615:findings:
782:verifications:
770-    Two imaging sessions (sub-Cohort13b-M1-1 and sub-Cohort13b-M1-2, isolation alcohol and isolation
771-    sucrose) hold exactly 65,535 frames (the uint16 maximum, 6,554 s) in both trace and movie, while the
772-    last cue is at 3,802 s and the other 51 sessions hold 39,364 to 52,791 frames. Whether the imaging and
773-    the licks start together in these sessions is not shown: in sub-Cohort13b-M1-2 the responses at the
774-    true bout onsets do not exceed those at onsets shifted by 10 or 20 s (mean |z| 0.173 against 0.172 to
775-    0.209; cell sanity of the clocks).
776-- kind: methods_unavailable
777-  statement: >-
778-    Question for the paper's authors. Were the cohort 9 BLA traces non-negative in the paper's analysis, as
779-    they are in the dandiset, though the Methods say CNMF-E was run without non-negative constraints? In
[... 29 more lines not kept]
```

**Agent**

Every diagnosis is backed by a rerun. Writing the two on-prompt findings and the reconciliation block into the record.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/chk/newfind.yaml <<'EOF'
- kind: other
  about: data
  severity: minor
  found: on_prompt
  notebook: earlier_findings.ipynb
  output: earlier-finding-11
  statement: >-
    For 15 of the 53 cued-2BC sessions the fluorescence cannot be shown to share a clock with the licks.
    The population response at bout onsets (median over neurons of the absolute mean z, 0 to 3 s) does not
    peak within -2 to 5 s of the onsets, or is not above its median at onsets shifted by 6 to 20 s. They are
    cohort 13b M1-1 group-housed and isolated alcohol (1 bout each), M1-2 isolated sucrose, M2-1
    group-housed alcohol (5 bouts) and isolated alcohol, M2-2 group-housed sucrose and M3-2 isolated
    sucrose; cohort 16 M1-2, M2-1, M3-1 and M3-2; cohort 9 M4-1, M4-2, M4-3 and M5-1. Some have too few
    bouts for the test; for the others nothing in the files shows whether the clocks agree.
- kind: other
  about: data
  severity: minor
  found: on_prompt
  notebook: earlier_findings.ipynb
  output: earlier-finding-12
  statement: >-
    Cell counts per group differ from the paper's in places. The files hold 56 isolated nonspecific cells
    from 11 mice (paper 54 from 12), 14 isolated female BLA-mPFC cells from 6 mice (paper 15 from 7), and 7
    and 17 group-housed male BLA-mPFC cells of rank 2 and rank 3 (paper 9 and 14). The BLA imaging files
    hold the paper's 10 and 11 mice, including Cohort9-M5-2 (44 alcohol licks) and Cohort16-M1-4 (49
    alcohol licks), which the Methods' rule of at least 50 alcohol licks would exclude.
EOF
python - <<'EOF'
import os
p='attempts/patel-2026-02.yaml'; s=open(p).read()
new=open(os.environ['TMPDIR']+'/chk/newfind.yaml').read()
assert s.count('\nverifications:\n')==1
s=s.replace('\nverifications:\n','\n'+new+'verifications:\n')
open(p,'w').write(s)
EOF
python -c "
import yaml;b=yaml.safe_load(open('attempts/patel-2026-02.yaml'));print(len(b['findings']), b['findings'][19]['output'], b['findings'][20]['output'])"
```

```
21 earlier-finding-11 earlier-finding-12
```

**Agent calls Bash**

```bash
cd  grep -l "^reconciliation:" attempts/*.yaml | head -3; f=$(grep -l "^reconciliation:" attempts/*.yaml | head -1); grep -n "^[a-z_]*:" $f; sed -n "$(grep -n '^reconciliation:' $f | cut -d: -f1),+30p" $f
```

```
attempts/amjad-2025-02.yaml
attempts/arbabi-2023-02.yaml
attempts/asari-2009-02.yaml
1:schema_version: 3
2:id: amjad-2025-02
3:datasets:
9:paper: doi:10.1021/acschemneuro.5c00071
10:date: '2026-11-24'
11:entry: amjad-2025
12:provenance:
23:inputs:
31:outcomes:
230:findings:
293:verifications:
544:reconciliation:
reconciliation:
  earlier: amjad-2025-01
  date: '2026-11-25'
  blind: false
  blind_note: The author saw no record, entry, notebook or transcript of amjad-2025-01, but it saw summaries of that
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 1,60p claims/patel-2026.yaml | grep -n "^#" | cut -c1-220
```

```
1:# Claims for Patel, Kim et al. (2026), Nature Neuroscience, doi:10.1038/s41593-026-02413-x, on
2:# dandiset 001454.
3:# Written by an agent (model "claude-opus-5-5", Claude Code in GitHub Actions), 2026-10-21,
4:# protocol pilot-10 as stated in docs/protocol.md.
5:#
6:# Text read: the version of record, open access (PMC13633117, as served by Europe PMC): main
7:# text, figure legends, Extended Data Fig. 1 to 10 legends, Methods, and the one supplement file
8:# fetched (the Nature Portfolio reporting summary). Supplementary Tables 1 and 2 (membrane
9:# properties by housing and by rank) are not in the text; only their legends are. The claims
10:# that rest on them (input resistance, firing threshold) carry no numbers. The bioRxiv
11:# preprint (doi:10.1101/2023.11.09.566421, version 1) was read only to compare Methods; it is
12:# cited once below where it settles a detail. No figure image was available (no PDF of the
13:# article), so no claim is read from a figure.
14:#
15:# Code: the paper links no code ("All custom code used in this study is available upon
16:# request"). No repository was read. Every method below comes from the Methods, the legends
17:# or the reporting summary.
18:#
19:# Data the paper used, as it reports them. Adult C57BL/6J mice, males and females, group
20:# housed 3 to 4 per cage, then socially isolated for 11 to 16 days.
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
cd  git log --format='%h %ad %s' -- claims/patel-2026.yaml | head; grep -n -i "VmSec\|identical\|patel-2026-01\|earlier attempt\|swapped\|1113\|cohort 9\|Cohort9" claims/patel-2026.yaml | head
```

```
c004074 Sat Dec 12 14:51:48 2026 +0000 Agent run on patel-2026: author-revise-2 (success)
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/chk/recon.yaml <<'EOF'
reconciliation:
  earlier: patel-2026-01
  date: '2026-12-12'
  blind: true
  findings:
  - finding: 1
    status: still_present
    now: 10
    note: >-
      Finding 10 reports the same missing home-cage licks, ranks of the imaged mice, blood alcohol,
      optogenetic behaviour and pose tracking. The unimplanted controls and the stability imaging of
      Extended Data Fig. 7, also named earlier, are not in the files either; ed7-mpfc-responses-stable is
      blocked in both attempts.
  - finding: 2
    status: still_present
    now: 7
    note: >-
      Finding 7 reports the same 13 files whose only voltage series is the flat VmSec output (11 isolated
      female cells of M3.1, M3.3, M4.1, M4.2 and M4.3, and 2 group-housed female cells of M2.2), and finding
      8 the one-sweep file of M6.3.
  - finding: 3
    status: still_present
    now: 1
    note: >-
      Finding 1 reports the same three pairs of sessions with identical traces (Cohort16 M1-4 and M2-1, M3-3
      and M3-4, and the isolation sucrose sessions of Cohort13b M2-2 and M3-2).
  - finding: 4
    status: still_present
    now: 6
    note: >-
      Finding 6 reports the same forced trial codes that hold the opposite liquid's licks, consistently per
      mouse, in 13 of the 30 imaged mice; the earlier record counted 24 sessions.
  - finding: 5
    status: still_present
    now: 4
    note: >-
      Finding 4 reports the same uncurated ROIs with the same counts (1,113 nonspecific against 540, 748 and
      439 mPFC alcohol against 240 and 281) and no accepted or rejected column.
  - finding: 6
    status: still_present
    now: 12
    note: >-
      Finding 12 reports the same 37 group-housed male BLA-mPFC cells from 12 mice against the 21 from 7 of
      Fig. 2c, which are exactly the 2022 recordings, now filed as about the paper.
  - finding: 7
    status: still_present
    now: 3
    note: >-
      Finding 3 reports that nothing in the BLA imaging files tells the nonspecific mice from the BLA-mPFC
      mice, and that the split rests on the cohorts (16 against 9 and 10).
  - finding: 8
    status: still_present
    now: 11
    note: >-
      Finding 11 reports the 29 cells of the four 2021 mice without a rank, and finding 10 the missing ranks
      of the imaged mice. The third part is not in this attempt's findings; earlier_findings.ipynb (finding
      8) shows the label M3.1 on two group-housed males of rank 1 (2024-07-18, 4 cells) and rank 3
      (2024-07-19, 2 cells), whose subject ids differ by the date.
  - finding: 9
    status: still_present
    now: 9
    note: >-
      Finding 9 reports the same lick times stored as the data of TimeSeries with starting_time 0 and a rate
      of 100 Hz.
  - finding: 10
    status: still_present
    now: 5
    note: >-
      Finding 5 reports the non-negative cohort 9 traces and the near-zero baseline s.d. they give, and
      finding 18 the two sessions with exactly 65,535 frames. The other two long sessions of the earlier
      statement (from 44,791 frames) fall within the 39,364 to 52,791 frames this attempt reads as usual.
  - finding: 11
    status: still_present
    now: 20
    note: >-
      Rerun on all 53 sessions in earlier_findings.ipynb (finding 11), the alignment is shown for 38 sessions
      and not for 15, including 12 of the earlier 13; three cohort 9 sessions join the list and Cohort9-M5-2
      leaves it, as the two attempts treat flat cohort 9 baselines differently. Added as finding 20.
  - finding: 12
    status: still_present
    now: 21
    note: >-
      earlier_findings.ipynb (finding 12) gives the same counts, 56 isolated nonspecific cells from 11 mice,
      14 isolated female BLA-mPFC files from 6, 7 and 17 group-housed male BLA-mPFC cells of rank 2 and 3,
      and BLA imaging mice with 44 and 49 alcohol licks. Added as finding 21.
  - finding: 13
    status: still_present
    now: 14
    note: >-
      The six questions are asked again. Finding 14 asks how matched bouts were chosen, 12 which group-housed
      cells form Fig. 2c, 13 how decoding folds were formed, 15 and 19 how the cohort 9 traces and flat
      baselines were treated, and 16 how Clampfit counted spikes; finding 3 states the projection question
      as a data finding.
  outcomes:
  - claim: fig2c-male-blampfc-excitability-up
    earlier: not_reproduced
    cause: label
    confidence: high
    note: >-
      Both attempts use the 21 group-housed cells of 2022 against 29 isolated cells and get the same numbers
      at 0 mV (interaction F(25, 1200) = 4.70, isolated cells firing more at 14 of 26 steps, no significant
      Sidak test, smallest t-test p 0.116). The earlier attempt judged the failed Sidak part and the
      crossing curves not reproduced; this one judged the significant interaction with no post hoc step
      partially reproduced.
  - claim: fig2e-female-higher-baseline-excitability
    earlier: reproduced
    cause: error
    error_in: this
    supports: reproduced
    confidence: medium
    note: >-
      The two differ only at -20 mV, where females fire more at 11 of 26 steps here and 14 of 26 earlier.
      Rerunning spike_counts of patel.py with a 1 mV re-arm gives 14 of 26 and F(25, 875) = 19.39, as
      earlier; its 10 mV re-arm drops spikes whose troughs stay above -30 mV, so 280 of 6112 usable sweeps
      count fewer spikes at -20 mV than at 0 mV (2178 spikes), which a spike that crosses 0 mV cannot do.
  - claim: supt1-male-input-resistance-up
    earlier: not_reproduced
    cause: label
    confidence: high
    note: >-
      The same 2022 cells give the same result in both, isolated cells higher (118.0 against 97.6 MOhm
      earlier, 118.8 against 98.2 here) with p = 0.052 and 0.053 earlier and 0.0502 and 0.0505 here. The
      earlier attempt read p just above 0.05 as not reproduced, this one as partially reproduced.
  - claim: ed2e-nonspecific-bla-excitability
    earlier: reproduced
    cause: error
    error_in: this
    supports: reproduced
    confidence: medium
    note: >-
      At 0 mV both give p = 0.02; at -20 mV this attempt gets F = 0.68, p = 0.88 and the earlier one 1.99,
      p = 0.0024. Rerunning spike_counts of patel.py with a 1 mV re-arm gives F(25, 2600) = 1.99, p =
      0.00239 (5 mV, p = 0.0057); with its 10 mV re-arm 104 nonspecific sweeps count fewer spikes at -20 mV
      than at 0 mV (723 spikes, against 6 sweeps with 1 mV), which removes the high-current difference.
  - claim: ed5d-cue-response-modest
    earlier: not_reproduced
    cause: label
    confidence: high
    note: >-
      Both find peaks between 0 and 0.5 that do not fall back by the end of the cue (BLA-mPFC peak 0.106 at
      2.9 s and 98% of it at 3 s earlier; peak 0.129 and 0.112 in the last 0.5 s here; cohort 10 peak 0.031
      and 0.030 at 2.7 s in both). The earlier attempt judged the failed transient part not reproduced, this
      one the held modest part partially reproduced.
  - claim: ed6ij-cue-responses-no-correlation
    earlier: not_reproduced
    cause: data_used
    confidence: high
    note: >-
      The earlier attempt used 9 BLA-mPFC mice (keeping Cohort16-M1-4 at 49 licks and M3-3 as the owner of
      the duplicated traces), this one 7 (leaving both out), r = 0.733, p = 0.025 against r = 0.66, p =
      0.107. With this attempt's z on the earlier 9 mice r = 0.681, p = 0.0434 (reconcile check), so the
      outcome follows which mice enter; r lies between 0.65 and 0.73 in every set.
  - claim: fig6lm-stim-fewer-sucrose-excited
    earlier: not_reproduced
    cause: random
    supports: reproduced
    confidence: medium
    note: >-
      The earlier outcome rests on one random draw of matched bouts (excited p = 0.071, inhibited p =
      0.017); rerun with its code, 3 of 5 further draws meet the criterion, and its own 20 draws gave
      excited p < 0.05 in 50%. This attempt's code meets it in 6 of 6 draws (excited p 0.0059 to 0.0173,
      inhibited 0.051 to 0.155). The earlier code also counts 5 of 69 type-4 bouts that start more than 61 s
      after the cue, after bottle retraction ends stimulation, as stimulated (session_bouts in
      patel2026.py).
  protocol: >-
    The earlier attempt followed pilot-13 and this one pilot-20. docs/pilot-notes.md describes only
    pilot-14 after pilot-13; it files records by paper, with every dataset a paper rests on and blocked
    claims for missing ones, which changes nothing here as both attempts used the one dandiset at the same
    version. From docs/protocol.md, pilot-18 had the author rate each data finding (the earlier findings
    were rated later under findings_review), pilot-19 had it give the cell that shows each one, and
    pilot-20 stopped recording passed checks as findings. These changed how findings are recorded, and none
    of the seven outcomes that differ traces to them.
EOF
cat $TMPDIR/chk/recon.yaml >> attempts/patel-2026-02.yaml; python -c "
import yaml;b=yaml.safe_load(open('attempts/patel-2026-02.yaml'));r=b['reconciliation'];print(len(r['findings']),len(r['outcomes']))"
```

```
13 7
```

**Agent calls Bash**

```bash
cd  python tools/entry.py check entries/patel-2026 2>&1 | tail -8; grep -n "—\|rather\|\*\*" $TMPDIR/chk/recon.yaml $TMPDIR/chk/newfind.yaml entries/patel-2026/earlier_findings.ipynb | head; git diff --stat; date -u
```

```
0 error(s)
 attempts/patel-2026-02.yaml   | 198 ++++++++++++++++++++++++++++++++++++++++++
 entries/patel-2026/entry.yaml |   3 +
 2 files changed, 201 insertions(+)
Sat Dec 12 15:39:25 UTC 2026
```

**Agent**

I've written the `reconciliation` block into `attempts/patel-2026-02.yaml`, added two findings marked `found: on_prompt`, and added the new notebook `earlier_findings.ipynb` to `entry.yaml`. Both notebooks ran clean (543 s and 300 s) and `python tools/entry.py check entries/patel-2026` reports 0 errors. The diff only adds lines: no outcome, statement, note, claims file or existing notebook of the blind attempt was changed. Nothing is committed.

**1. Blind: yes.** The audit printed three lines: two are the pilot-notes link inside `docs/protocol.md`, the third is the attempt's own record, which contains its own runner URL. The revise runs' `ls attempts` showed only `patel-2026-02.yaml`, and the claims file's header comments are the reader's from 2026-10-21, with no earlier results in them.

**2. Earlier findings**

| Earlier | Status | Now | Evidence |
|---|---|---|---|
| 1 data missing | still_present | 10 | Unimplanted controls and the Extended Data Fig. 7 stability imaging are named only in the note |
| 2 flat VmSec files | still_present | 7 | Also finding 8 for the one-sweep M6.3 file |
| 3 duplicate traces | still_present | 1 | Same three pairs |
| 4 swapped forced codes | still_present | 6 | |
| 5 uncurated ROIs | still_present | 4 | |
| 6 Fig. 2c cell selection | still_present | 12 | |
| 7 no projection label | still_present | 3 | |
| 8 ranks / M3.1 | still_present | 11 | The M3.1 part, not in the blind findings, was checked in the notebook: one label, two subject ids that differ by date, ranks 1 and 3 |
| 9 lick times as data | still_present | 9 | |
| 10 cohort 9 traces / long sessions | still_present | 5 | Also finding 18 |
| 11 clock not shown | still_present | 20 (on_prompt) | Rerun: shown for 38 of 53 sessions; 12 of the earlier 13 still fail |
| 12 count mismatches | still_present | 21 (on_prompt) | Same counts in the notebook |
| 13 questions | still_present | 14 | Also findings 12, 13, 15, 16 and 19 |

Nothing was fixed or left not checked. I rated both on-prompt findings minor. For finding 20 that matches how the blind attempt rated the same kind of evidence in its finding 18, but the earlier `findings_review` had rated it major.

**3. New findings:** 2, 8, 17 (data); 15, 16, 19 (questions for the authors).

**4. Outcomes that changed (7)**

| Claim | Earlier → now | Cause | Why |
|---|---|---|---|
| fig2c | not → partially | label | Same numbers (F = 4.70, 14 of 26 steps, no significant Sidak step), judged differently |
| supt1-male | not → partially | label | p = 0.052 earlier, 0.0502 now; same cells |
| ed5d | not → partially | label | Both find a modest response that is not transient |
| fig2e | reproduced → partially | error (this) | The 10 mV re-arm drops real spikes at -20 mV; supports reproduced |
| ed2e | reproduced → not | error (this) | Same cause; supports reproduced |
| ed6ij | not → reproduced | data_used | 9 mice against 7 (M1-4 and M3-3 left out now) |
| fig6lm | not → reproduced | random | The earlier result rests on one random draw; supports reproduced |

- **fig2e and ed2e:** I reran the blind attempt's own spike counter with a 1 mV re-arm. It gives the earlier numbers exactly (ed2e at -20 mV: p = 0.00239 against 0.88). With its 10 mV re-arm, 104 nonspecific sweeps count fewer spikes at -20 mV than at 0 mV, which is impossible, since every spike that crosses 0 mV also crosses -20 mV.
- **ed6ij:** with the blind attempt's z on the earlier 9 mice, p = 0.0434. The correlation is r ≈ 0.65 to 0.73 in every mouse set; only the p-value moves.
- **fig6lm:** 3 of 5 further draws of the earlier code meet the criterion, and the blind code meets it in 6 of 6. The earlier code also counts 5 of 69 stimulated bouts that start after bottle retraction, when stimulation had ended.

**5. What did not fit**
- `docs/pilot-notes.md` has no sections for pilot-15 to pilot-20, on this branch or on main; it ends at pilot-14. I took the pilot-18, -19 and -20 changes from the dated rules in `docs/protocol.md`. What pilot-15 to 17 changed I could not find. None of the seven differing outcomes traces to a protocol change.
- The diagnostic reruns for fig2e, ed2e, ed6ij and fig6lm were scratch scripts outside the entry. Their numbers are in the outcome notes, labelled "reconcile check", but no committed notebook reproduces them.

## End of run

61 turns, 36 minutes, $3.83 at API prices, result: success.
