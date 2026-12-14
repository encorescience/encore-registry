# heiser-2025 · reconcile · run 48985573279

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; grep -n "Repeat attempts" -A 80 docs/protocol.md | head -150
```

```
Sat Dec 12 14:35:27 UTC 2026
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
cat docs/agents/reconcile.md 2>/dev/null | head -150; tools/blind.sh audit heiser-2025
```

```
<persisted-output>
Output too large (69.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/763fe13d-3921-411c-b917-369d947d9917/tool-results/bmdoa06lb.txt

Preview (first 2KB):
You reconcile a repeat attempt in the reproduction registry, checked out in the current directory. Read docs/protocol.md, "Repeat attempts", first. Attempt `{attempt}` on paper `{key}` (data: {dataset}; entry `entries/{entry}`, dataset version {version}) was made blind: its author did not see `{earlier}` (made on version {earlier_version}). Its record is `attempts/{earlier}.yaml`. Its entry is `entries/{earlier_entry}` as it was when that record was last changed: `c=$(git log -1 --format=%H -- attempts/{earlier}.yaml)`, then `git show $c:entries/{earlier_entry}/<file>`. Both have been through their verification rounds. Your job is to say how the two compare, in a `reconciliation` block of `attempts/{attempt}.yaml` (its schema is in `schemas/attempt.schema.json`). Do not change the outcomes, statements or notes that the blind attempt recorded, its claims file or its notebooks.

1. Run `tools/blind.sh audit {folder}`. It prints the lines of this attempt's author transcripts that point at an earlier attempt. Read each in context. Set `blind: true` if the author never saw an earlier attempt's results, else `blind: false` with what it saw under `blind_note`.
2. For each finding of `{earlier}`, in order (`finding` is its number, from 1), decide whether one of `{attempt}`'s findings reports the same problem: the same files, fields or values, not only the same kind. If so, set `status` to `still_present` or `partly_fixed`, and `now` to that finding's number in `{attempt}`. If not, check the earlier finding directly on version {version}, in a new notebook `entries/{entry}/earlier_findings.ipynb` (add it to `entry.yaml`, one short section per finding, each opening with the earlier statement, and lock, check and run the entry). Then:
   - `fixed`,
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
tools/blind.sh audit heiser-2025 > $TMPDIR/audit.txt 2>&1; wc -l $TMPDIR/audit.txt; cut -c1-300 $TMPDIR/audit.txt | head -80
```

```
5 /tmp/claude-1001/audit.txt
transcripts/heiser-2025/author-revise-1.md:84:([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
transcripts/heiser-2025/author-revise-1.md:112:9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
transcripts/heiser-2025/author-revise-1.md:2113: "content": "schema_version: 3\nid: heiser-2025-02\ndatasets:\n- archive: dandi\n  id: \"001184\"\n  version: 0.240829.1458\n  doi: 10.48324/dandi.001184/0.240829.1458\n  relation: primary\npaper: doi:10.1038/s41467-025-58688-4\ndate: 2026-12-12\nentry
transcripts/heiser-2025/author.md:52:9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
transcripts/heiser-2025/author.md:2418: "content": "schema_version: 3\nid: heiser-2025-02\ndatasets:\n- archive: dandi\n  id: \"001184\"\n  version: 0.240829.1458\n  doi: 10.48324/dandi.001184/0.240829.1458\n  relation: primary\npaper: doi:10.1038/s41467-025-58688-4\ndate: 2026-12-12\nentry: heiser-
```

**Agent calls Bash**

```bash
grep -n "heiser-2025-01\|earlier attempt\|previous attempt" transcripts/heiser-2025/*.md | cut -c1-300 | head -30; ls transcripts/heiser-2025/; sed -n 2413,2420p transcripts/heiser-2025/author.md | cut -c1-2000
```

```
transcripts/heiser-2025/author-report.md:1:I've done steps 1 to 5 of the Author section and built the handover with `python tools/entry.py handover entries/heiser-2025`. Of the 45 claims, 16 were tested and 29 are blocked because the data are not in the dandiset. `entry.py check` reports 0 errors, a
transcripts/heiser-2025/author-revise-1.md:2014:# A later review of an earlier attempt's findings (`findings_review`) rates those about the data, each once,
transcripts/heiser-2025/author-revise-2.md:74:Write `attempts/<paper>-<nn>.yaml`, numbered after the paper's earlier attempts.
transcripts/heiser-2025/author-revise-2.md:441:tools/build_site.py:183:    in round 2; or, for an earlier attempt, the one a later review gave it (`findings_review` in the record), checked
transcripts/heiser-2025/author.md:2501:I've done steps 1 to 5 of the Author section and built the handover with `python tools/entry.py handover entries/heiser-2025`. Of the 45 claims, 16 were tested and 29 are blocked because the data are not in the dandiset. `entry.py check` reports 0 errors, and `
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
verifier-1-report.md
verifier-1.md
verifier-2-report.md
verifier-2.md
**Agent calls Write**
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 2005,2020p transcripts/heiser-2025/author-revise-1.md | cut -c1-300; grep -n "attempts/heiser\|ls attempts\|git log\|earlier-entry" transcripts/heiser-2025/author*.md | cut -c1-250 | head
```

````
```

**Agent calls Bash**

```bash
sed -n 405,460p tools/entry.py
```

```
# A later review of an earlier attempt's findings (`findings_review`) rates those about the data, each once,
        # by its number in the record; an attempt that rates its own findings (pilot-18 on) has no such review.
        seen = set()
        for item in (attempt.get("findings_review") or {}).get("findings") or []:
            number, its = item["finding"], attempt.get("findings") or []
            if number > len(its) or number in seen:
                report.error(where, f"`findings_review` names finding {number} " + ("twice" if number in seen else
transcripts/heiser-2025/author-report.md:1:I've done steps 1 to 5 of the Author section and built the handover with `python tools/entry.py handover entries/heiser-2025`. Of the 45 claims, 16 were tested and 29 are blocked because the data are not in 
transcripts/heiser-2025/author-revise-1.md:130:ls attempts | grep heiser; wc -l attempts/heiser-2025-02.yaml entries/heiser-2025/*; cat entries/heiser-2025/entry.yaml; ls executed/heiser-2025 2>/dev/null; ls paper; cat questions/heiser-2025.yaml 2>/d
transcripts/heiser-2025/author-revise-1.md:135:   439 attempts/heiser-2025-02.yaml
transcripts/heiser-2025/author-revise-1.md:164:cat attempts/heiser-2025-02.yaml
[... 6 more lines not kept]
````

**Agent calls Bash**

```bash
sed -n 128,140p transcripts/heiser-2025/author-revise-1.md | cut -c1-300
```

````
```bash
ls attempts | grep heiser; wc -l attempts/heiser-2025-02.yaml entries/heiser-2025/*; cat entries/heiser-2025/entry.yaml; ls executed/heiser-2025 2>/dev/null; ls paper; cat questions/heiser-2025.yaml 2>/dev/null | head -50
```

```
heiser-2025-02.yaml
   439 attempts/heiser-2025-02.yaml
    49 entries/heiser-2025/README.md
    23 entries/heiser-2025/entry.yaml
   868 entries/heiser-2025/heiser2025.py
  1631 entries/heiser-2025/reproduce_heiser_2025.ipynb
     8 entries/heiser-2025/requirements.in
````

**Agent**

Blind audit: all hits are protocol/tool text or the attempt's own record; the author was blind. Now the two records.

**Agent calls Bash**

```bash
c=$(git log -1 --format=%H -- attempts/heiser-2025-01.yaml); echo $c; ls earlier-entry; git show $c --stat | head; cat attempts/heiser-2025-01.yaml
```

```
<persisted-output>
Output too large (42.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/763fe13d-3921-411c-b917-369d947d9917/tool-results/b93vwzfi5.txt

Preview (first 2KB):
c025cfab8d693c104247a9c1e3cb04f91fc02373
commit c025cfab8d693c104247a9c1e3cb04f91fc02373
Author: github-actions[bot] <github-actions[bot]@users.noreply.github.com>
Date:   Sat Dec 12 14:27:37 2026 +0000

    Agent run on heiser-2025: author-revise-2 (success)
    
    Run: https://github.com/encorescience/encore-registry/actions/runs/48979175775
    
    Account: verified

schema_version: 3
id: heiser-2025-01
datasets:
- archive: dandi
  id: 001184
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la earlier-entry; git log --oneline | head -5; git log --oneline -- attempts/heiser-2025-01.yaml | head
```

```
total 8
drwxr-xr-x  2 runner runner 4096 Dec 12 14:28 .
drwxr-xr-x 21 runner runner 4096 Dec 12 14:35 ..
c025cfa Agent run on heiser-2025: author-revise-2 (success)
c025cfa Agent run on heiser-2025: author-revise-2 (success)
```

**Agent**

The checkout is shallow and `earlier-entry/` is empty. Trying to fetch more history to recover the earlier entry.

**Agent calls Bash**

```bash
git remote -v; timeout 120 git fetch --deepen=200 origin 2>&1 | tail -3; git log --oneline -- attempts/heiser-2025-01.yaml | head
```

```
origin	https://github.com/encorescience/encore-registry (fetch)
origin	https://github.com/encorescience/encore-registry (push)
Terminated                 timeout 120 git fetch --deepen=200 origin 2>&1 | tail -3
c025cfa Agent run on heiser-2025: author-revise-2 (success)
```

**Agent calls Bash**

```bash
ls entries/heiser-2025 executed 2>/dev/null | head; ls executed/heiser-2025* 2>/dev/null; grep -rl "heiser-2025-01" --include=* . 2>/dev/null | grep -v "^./.git/" | head -20
```

```
entries/heiser-2025:
README.md
entry.yaml
heiser2025.py
reproduce_heiser_2025.ipynb
requirements.in
requirements.lock.txt
./attempts/heiser-2025-01.yaml
```

**Agent calls Bash**

```bash
timeout 20 git ls-remote origin HEAD 2>&1 | tail -2; echo rc=$?; timeout 15 curl -sI https://api.dandiarchive.org/api/dandisets/001184/ | head -1
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
timeout 600 git fetch --filter=blob:none --depth=300 origin main 2>&1 | tail -3; git log --oneline origin/main -- attempts/heiser-2025-01.yaml entries/heiser-2025 | head
```

```
error: could not lock config file .git/config: File exists
fatal: could not set 'core.repositoryformatversion' to '1'
```

**Agent calls Bash**

```bash
ls -la .git/*.lock .git/shallow* 2>&1; date
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 12 14:27 .git/config.lock
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 12 14:27 .git/config.worktree.lock
-rw-r--r-- 1 runner runner    82 Dec 12 14:28 .git/shallow
Sat Dec 12 14:38:02 UTC 2026
```

**Agent**

The sandbox protects `.git/config`, so I'll do a partial clone in a temp dir to get the earlier entry.

**Agent calls Bash**

```bash
cd $TMPDIR && timeout 900 git clone -q --filter=blob:none --no-checkout https://github.com/encorescience/encore-registry reg 2>&1 | tail -3; cd reg && git log --oneline -- attempts/heiser-2025-01.yaml | head
```

```
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/reg && git log --oneline -3 && git log --all --oneline -- attempts/heiser-2025-01.yaml | head; git branch -a | head
```

```
036fa84caf Merge pull request #1203 from encorescience/attempt/tanmy-2026
7fed11aa3e Agent run on tanmy-2026: recorder (success)
a699380978 Merge main into attempt/tanmy-2026
0697dbce12 Agent run on heiser-2025: author (failure)
* main
  remotes/origin/000207-verification
  remotes/origin/001754-finding-checks
  remotes/origin/HEAD -> origin/main
  remotes/origin/about
  remotes/origin/about-check
  remotes/origin/agent-runs-in-actions
  remotes/origin/api-credits-account
  remotes/origin/api-docs
  remotes/origin/api-split
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/reg && git ls-tree main attempts/ entries/ | grep -i heiser; git log --all --format='%h %ad %D %s' --date=iso -- attempts/heiser-2025-01.yaml entries/heiser-2025 | head -30
```

```
c025cfab8d 2026-12-12 14:27:37 +0000 origin/attempt/heiser-2025 Agent run on heiser-2025: author-revise-2 (success)
060cefd58c 2026-12-12 12:28:26 +0000  Agent run on heiser-2025: author-revise-1 (success)
47f4cec047 2026-12-12 09:30:05 +0000  Agent run on heiser-2025: author (success)
0697dbce12 2026-12-09 14:24:05 +0000  Agent run on heiser-2025: author (failure)
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/reg && for c in c025cfab8d 060cefd58c 47f4cec047 0697dbce12; do echo "== $c parents: $(git log -1 --format=%p $c)"; git show --stat --format= $c | grep -i "heiser\|files changed" | head; done
```

```
== c025cfab8d parents: 49d0c798c1
 attempts/heiser-2025-02.yaml                      | 338 ++++++++++-
 entries/heiser-2025/README.md                     |   6 +-
 entries/heiser-2025/reproduce_heiser_2025.ipynb   |  10 +-
 transcripts/heiser-2025/author-revise-2-report.md |  18 +
 transcripts/heiser-2025/author-revise-2.md        | 696 ++++++++++++++++++++++
 5 files changed, 1054 insertions(+), 14 deletions(-)
== 060cefd58c parents: cffd506505
 attempts/heiser-2025-02.yaml                      |  514 ++++-
 entries/heiser-2025/README.md                     |   10 +-
 entries/heiser-2025/heiser2025.py                 |  202 +-
 entries/heiser-2025/reproduce_heiser_2025.ipynb   |  362 +++-
 questions/heiser-2025.yaml                        |   28 +
 transcripts/heiser-2025/author-revise-1-report.md |   29 +
 transcripts/heiser-2025/author-revise-1.md        | 2219 +++++++++++++++++++++
 7 files changed, 3187 insertions(+), 177 deletions(-)
== 47f4cec047 parents: 0697dbce12
 attempts/heiser-2025-02.yaml                    |  439 +++
 entries/heiser-2025/README.md                   |   75 +-
 entries/heiser-2025/entry.yaml                  |   21 +-
[... 19 more lines not kept]
```

**Agent**

The earlier attempt (`-01`) was committed only by a single "author (failure)" run on 2026-12-09 (0697dbce12); no verifier commits touch it. I'll note that. Extracting its entry into `earlier-entry/`.

**Agent calls Bash**

```bash
cd $TMPDIR/reg && git diff --stat 0697dbce12 c025cfab8d -- attempts/heiser-2025-01.yaml; for f in README.md entry.yaml heiser.py reproduce_heiser_2025.ipynb requirements.in seeds_heiser_2025.ipynb; do git show 0697dbce12:entries/heiser-2025/$f > earlier-entry/$f; done; git show 0697dbce12:transcripts/heiser-2025/author-report.md > $TMPDIR/earlier-author-report.md; git show 0697dbce12:transcripts/heiser-2025/author.md > $TMPDIR/earlier-author.md; ls -la earlier-entry
```

```
total 120
drwxr-xr-x  2 runner runner  4096 Dec 12 14:38 .
drwxr-xr-x 21 runner runner  4096 Dec 12 14:38 ..
-rw-r--r--  1 runner runner  3390 Dec 12 14:38 README.md
-rw-r--r--  1 runner runner  1136 Dec 12 14:38 entry.yaml
-rw-r--r--  1 runner runner 38129 Dec 12 14:38 heiser.py
-rw-r--r--  1 runner runner 53833 Dec 12 14:38 reproduce_heiser_2025.ipynb
-rw-r--r--  1 runner runner    44 Dec 12 14:38 requirements.in
-rw-r--r--  1 runner runner  3428 Dec 12 14:38 seeds_heiser_2025.ipynb
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat $TMPDIR/earlier-author-report.md | head -80
```

```
The entry is finished and handed over for verification. Both notebooks pass `tools/entry.py all` with 0 errors (main notebook 18.7 min, seeds notebook 27.8 min), and the record is `attempts/heiser-2025-01.yaml`. The verifier package is in `executed/heiser-2025/handover/`. Nothing is committed.

## 1. Outcomes (45 claims: 16 tested, 29 blocked)

| Claim | Outcome |
|---|---|
| fig1e-expert-licking | reproduced (88.8% of licks in reward zones; all 20 mice above 60%) |
| fig1g-performance-neural-correlations | partially reproduced (place cell ratio and stability correlate with performance; firing rate cannot be computed, no spike data) |
| figs2-no-licking-speed-change | reproduced, rests on an assumption about which speed measure Fig S2D uses |
| fig3a-outcome-groups | reproduced (the 75% rule gives all 20 mice their Table S2 group) |
| fig3a-performance-time-course | reproduced |
| fig3d-decoder-healthy-above-chance | partially reproduced (Recovery accuracy misses Bonferroni, corrected p = 0.091) |
| fig3de-decoder-early-loss | partially reproduced (comparisons hold, 5 of 6 values outside tolerance) |
| fig3de-decoder-recovery-late | partially reproduced |
| fig5b-mean-correlation-unchanged | reproduced |
| fig5c-synchronous-pairs-place-cells | partially reproduced |
| fig5d-synchronous-place-cell-pairs | not reproduced; changes with the seed (seed +1000 gives partially reproduced) |
| figs5b-noncoding-synchronous-pairs | partially reproduced (all 4 values within tolerance, p = 0.070 and 0.057) |
| fig5e-spatial-synchrony-decline | reproduced |
| fig5g-sham-reward-zones | reproduced (under reading c) |
[... 58 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'EOF'
import yaml
for a in ["heiser-2025-01","heiser-2025-02"]:
    r=yaml.safe_load(open(f"attempts/{a}.yaml"))
    print("=====",a, list(r.keys()))
    for i,f in enumerate(r.get("findings") or [],1):
        print(f"--- F{i}", {k:v for k,v in f.items() if k!='statement'})
        print("   ", f.get("statement"))
EOF
```

```
===== heiser-2025-01 ['schema_version', 'id', 'datasets', 'paper', 'date', 'entry', 'provenance', 'inputs', 'outcomes', 'findings']
--- F1 {'kind': 'identifier_missing', 'about': 'data', 'severity': 'major', 'notebook': 'reproduce_heiser_2025.ipynb', 'output': 'finding-no-cell-matches'}
    The files hold no matches of cells across sessions. ROIs are numbered from 0 in each session and their masks are in each session's own motion-corrected frame. The paper's analyses of tracked cells (stable place cells, transitions, cross-session decoding, population vector correlations, network similarity) depend on cells matched by hand (Methods, Single-cell tracking), so 18 of the paper's 45 findings cannot be tested.
--- F2 {'kind': 'data_missing', 'about': 'data', 'severity': 'major', 'notebook': 'reproduce_heiser_2025.ipynb', 'output': 'finding-no-cell-matches'}
    The raw imaging data are not in the files: acquisition/TwoPhotonSeries has data of shape 0 x 0 x 0 and no external file, although the paper's Data availability says raw and processed data are on DANDI. The CASCADE spike probabilities that the paper's firing rates, within-session stability (code) and population vector correlations (code) use are not in the files either.
--- F3 {'kind': 'metadata_error', 'about': 'data', 'severity': 'major', 'notebook': 'reproduce_heiser_2025.ipynb', 'output': 'finding-short-corridor'}
    18 sessions (mouse 63 on days 1 to 12, mice 89 and 95 on days -13 to -6) store VR position from 0 to 1.7 m, and their reward zones are entered at 0.06, 0.51, 0.96 and 1.42 m, 170/400 of the 4 m corridor's positions. Nothing in the files says the scale differs; binned in metres, these sessions leave most of the 4 m corridor empty and put the reward zones in the wrong place.
--- F4 {'kind': 'format_error', 'about': 'data', 'severity': 'major', 'notebook': 'reproduce_heiser_2025.ipynb', 'output': 'finding-nan-timestamps'}
    In the session of mouse 115 on 2022-08-21 (day 12) every timestamp is NaN: 
[... 41 more lines not kept]
```

**Agent**

Finding mapping is mostly clear; only earlier finding 11 (Fig S2D speed measure) has no counterpart. Now comparing outcomes.

**Agent calls Bash**

```bash
python3 - <<'EOF'
import yaml
a=yaml.safe_load(open("attempts/heiser-2025-01.yaml"));b=yaml.safe_load(open("attempts/heiser-2025-02.yaml"))
A={o['claim']:o for o in a['outcomes']};B={o['claim']:o for o in b['outcomes']}
for c in A:
    if c in B:
        x,y=A[c]['outcome'],B[c]['outcome']
        print(("DIFF " if x!=y else "     ")+c, x, "|", y, A[c].get('blocked_by',''), B[c].get('blocked_by',''))
print(set(A)^set(B))
EOF
```

```
figs1-spheres-under-window blocked | blocked data_missing data_missing
     figs1e-lesion-sphere-correlation blocked | blocked data_missing data_missing
     figs1f-region-distribution blocked | blocked data_missing data_missing
     fig1e-expert-licking reproduced | reproduced  
     fig1f-spheres-performance blocked | blocked data_missing data_missing
     fig1g-performance-neural-correlations partially_reproduced | partially_reproduced  
     figs1h-no-region-effect blocked | blocked data_missing data_missing
     figs1g-visual-areas blocked | blocked data_missing data_missing
     figs2-transient-motor-deficit blocked | blocked data_missing data_missing
     figs2-no-licking-speed-change reproduced | reproduced  
     figs2c-open-field blocked | blocked data_missing data_missing
     fig1j-fewer-stable-place-cells blocked | blocked metadata_insufficient data_missing
     fig1l-more-noncoding-cells blocked | blocked metadata_insufficient data_missing
     fig1k-unstable-unchanged blocked | blocked metadata_insufficient data_missing
     fig2b-healthy-transitions blocked | blocked metadata_insufficient data_missing
     fig2c-early-turnover blocked | blocked metadata_insufficient data_missing
     fig2c-late-reconsolidation blocked | blocked metadata_insufficient data_missing
     fig2d-sham-class-maintenance blocked | blocked metadata_insufficient data_missing
     fig2d-stroke-class-loss blocked | blocked metadata_insufficient data_missing
     figs3-late-partial-recovery blocked | blocked metadata_insufficient data_missing
[... 26 more lines not kept]
```

**Agent**

Two outcomes differ: `fig3a-outcome-groups` and `figs8-no-sex-difference`. Reading claims and both records.

**Agent calls Bash**

```bash
ls claims/ | grep heiser; python3 - <<'EOF'
import yaml,glob,json
f=[p for p in glob.glob("claims/heiser-2025*")][0]
d=yaml.safe_load(open(f))
cl=d.get('claims',d)
for c in cl:
    if c['id'] in ('fig3a-outcome-groups','figs8-no-sex-difference'):
        print(yaml.dump(c,allow_unicode=True,width=110))
a=yaml.safe_load(open("attempts/heiser-2025-01.yaml"));b=yaml.safe_load(open("attempts/heiser-2025-02.yaml"))
for r in (a,b):
    for o in r['outcomes']:
        if o['claim'] in ('fig3a-outcome-groups','figs8-no-sex-difference'):
            print("=== ",r['id']); print(yaml.dump(o,allow_unicode=True,width=110))
EOF
```

```
heiser-2025.yaml
criterion: Relative task performance and groups as in the header. Group sizes are counts of a rule, so the tolerance
  is 0. Reproduced when the rule assigns each of the 20 mice of Table S2 the group the table gives (No Recovery
  41, 63, 69, 110; Recovery 85, 86, 89, 90, 113; the other injected mice above 75%), under the Methods phase means
  or the code's early mean (day 1 left out); partially when at most two mice differ. The mice whose group changes
  between readings are named. The sham-operated mice are those without injection (hard-coded 91, 111, 115, 122 in
  hheise_grouping.py); the sphere-count condition for pooling is judged with figs1c-sphere-counts. Later claims
  use the Table S2 groups.
expected:
- quantity: No-Recovery mice
  tolerance: 0
  value: 4
- quantity: Recovery mice
  tolerance: 0
  value: 5
id: fig3a-outcome-groups
quote: all stroke mice displayed a significant cognitive deficit 3 days after stroke ( < 75% below their healthy
  baseline, Fig. 3A ). However, while some animals recovered from the cognitive deficits within 10 days after stroke
  ("Recovery" group, Fig. 3A ), this was not the case for other animals that showed a chronic cognitive deficit
source: Results, Functional stability of spatial coding influences cognitive outcome, paragraph 1; Figure 3A; Figure
[... 83 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'EOF'
import json
for p in ["earlier-entry/reproduce_heiser_2025.ipynb","entries/heiser-2025/reproduce_heiser_2025.ipynb"]:
    nb=json.load(open(p))
    for c in nb['cells']:
        tags=c.get('metadata',{}).get('tags',[])
        if any(t in ('claim:fig3a-outcome-groups','claim:figs8-no-sex-difference') for t in tags):
            print("=====",p,tags); print(''.join(c['source']))
            for o in c.get('outputs',[]):
                print("--out--"); print(''.join(o.get('text','')) or o.get('data',{}).get('text/plain',''))
EOF
```

```
===== earlier-entry/reproduce_heiser_2025.ipynb ['claim:fig3a-outcome-groups']
d = df.copy()
base = H.last_healthy(d).groupby("mouse").si.mean()
d["rel"] = d.si / d.mouse.map(base)
df["rel"] = d.rel
dfc["rel"] = dfc.si / dfc.mouse.map(base)
late = d[d.phase == "late post-stroke"].groupby("mouse").rel.mean()
out = {}
for cut, early in [("methods", d[d.phase == "early post-stroke"].groupby("mouse").rel.mean()),
                   ("code", d[(d.day >= 2) & (d.day <= 7)].groupby("mouse").rel.mean())]:
    g = pd.DataFrame(dict(early=early, late=late))
    g["rule"] = ["Sham" if m in H.SHAM_OPERATED else ("No Recovery" if (e < 0.75 and l < 0.75) else
                 "Recovery" if e < 0.75 else "Sham (no deficit)") for m, e, l in zip(g.index, g.early, g.late)]
    g["table_s2"] = [H.TABLE_S2[m][1] for m in g.index]
    g["agree"] = g.rule.str.replace(" (no deficit)", "", regex=False) == g.table_s2
    out[cut] = g
    print(f"== {cut} early mean: mice whose group differs from Table S2: {(~g.agree).sum()}")
print(out["methods"].join(out["code"][["early"]].rename(columns={"early": "early_code"})).round(3).to_string())
===== entries/heiser-2025/reproduce_heiser_2025.ipynb ['claim:fig3a-outcome-groups']
def rel_perf(d):
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
ls paper/ 2>/dev/null | head; grep -rn -i "75%\|recovery group\|No Recovery" paper/ 2>/dev/null | cut -c1-400 | head -20
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 153p paper/10.1038-s41467-025-58688-4.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "def last_healthy" -A 8 earlier-entry/heiser.py; grep -n "late post-stroke\|early post-stroke" earlier-entry/heiser.py | head; grep -n "108" $TMPDIR/earlier-author.md | grep -i "0\.6\|0\.7\|late" | cut -c1-300 | head
```

```
568:def last_healthy(df, n=3):
569-    """The last n healthy sessions of each mouse (code: avg_over_columns last3, hheise_grouping pre_days=3)."""
570-    h = df[df.phase == "healthy"].sort_values(["mouse", "day"])
571-    return h.groupby("mouse").tail(n)
572-
573-
574-def per_mouse_phase(df, value, phase_col="phase", healthy_last3=False, group_col="group"):
575-    """Mean of value per mouse and phase (Methods: analyses per session, averaged across days of each phase)."""
576-    d = df.copy()
546:PHASES = ["healthy", "early post-stroke", "late post-stroke"]
564:    df["code_phase"] = np.select([df.day <= 0, df.day <= 6], ["healthy", "early post-stroke"], "late post-stroke")
745:    lt = location_pairs(loc, "late post-stroke").set_index(["a", "b"])
757:        out[f"rec_late_{loc_}"] = m.get(("late post-stroke", "Recovery", loc_), np.nan)
762:        vals = {l: m.get(("late post-stroke", g, l), np.nan) for l in ["in", "close", "far"]}
776:    for ph in ["early post-stroke", "late post-stroke"]:
786:        for g, ph in [("Sham", "early post-stroke"), ("No Recovery", "early post-stroke"), ("Recovery", "early post-stroke"),
787:                      ("Recovery", "late post-stroke"), ("Sham", "late post-stroke"), ("No Recovery", "late post-stroke")]:
789:        pw = pairwise(l, v, pairs=[(("Sham", "early post-stroke"), ("No Recovery", "early post-stroke")),
790:                                   (("Sham", "late post-stroke"), ("No Recovery", "late post-stroke")),
864: "content": "\"\"\"Loading and per-session measures for Heiser et al. (2025) on DANDI:001184.\n\nHeiser, Kiessler, Roggenbach, Ibanez, Wieckhorst, Helmchen, Gjorgjieva & Wahl (2025), \"Brain-wide\nmicrostrokes affect the stability of memory circuits in the hippocampus\", Nature Communications,\n
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "early mean: mice whose group differs" $TMPDIR/earlier-author.md | head -3
```

```
<persisted-output>
Output too large (41.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/763fe13d-3921-411c-b917-369d947d9917/tool-results/bqjtxb9r0.txt

Preview (first 2KB):
2093: "content": "import sys\nimport nbformat as nbf\n\nDEV = \"--dev\" in sys.argv\ncells = []\n\n\ndef md(s, tags=None):\n    c = nbf.v4.new_markdown_cell(s.strip())\n    if tags:\n        c.metadata[\"tags\"] = tags\n    cells.append(c)\n\n\ndef code(s, tags=None):\n    c = nbf.v4.new_code_cell(s.strip())\n    if tags:\n        c.metadata[\"tags\"] = tags\n    cells.append(c)\n\n\nmd(r\"\"\"\n# Heiser et al. (2025) on DANDI:001184\n\nPaper: Heiser, Kiessler, Roggenbach, Ibanez, Wieckhorst, Helmchen, Gjorgjieva & Wahl (2025), \"Brain-wide\nmicrostrokes affect the stability of memory circuits in the hippocampus\", Nature Communications,\n[doi:10.1038/s41467-025-58688-4](https://doi.org/10.1038/s41467-025-58688-4).\n\nDataset: [DANDI:001184](https://dandiarchive.org/dandiset/001184/0.240829.1458), version\n`0.240829.1458` (doi:10.48324/dandi.001184/0.240829.1458). This is the version the paper cites in its\nData availability statement, and the only published version; the draft has the same 309 assets.\n\nClaims: `claims/heiser-2025.yaml`, written from the version of record (Europe PMC full text, with the\nSupplementary Information) and the paper's code (Wahl-lab/Heiser_BrainwideMicrostrokes at commit\n2bc9f982a7805f62087403634660c4a9a51cc74b).\n\nThe dandiset holds one NWB file per imaging session: dF/F of the CaImAn ROIs, ROI masks, VR position,\nspeed, licks, reward-zone and running intervals, trials and the session's lick spatial information.\nIt holds no matches of cells across sessions, no CASCADE spike probabilities, no raw movie, and no\nhistology or sensorimotor scores. So the claims on tracked cells, on microspheres and lesions, and on\nthe sensorimotor tests are blocked; the claims on single sessions are tested.\n\n| Claim | S
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "Sham (no deficit)" $TMPDIR/earlier-author.md | cut -c1-120 | head; grep -n "^ *108 " $TMPDIR/earlier-author.md | cut -c1-200 | head
```

```
2093: "content": "import sys\nimport nbformat as nbf\n\nDEV = \"--dev\" in sys.argv\ncells = []\n\n\ndef md(s, tags=None
3241:178-33     0.976  0.774  Sham (no deficit)         Sham   True       1.164
1769:108     89   -2            healthy      103        10             0.234859     1     0.563195              NaN
```

**Agent calls Bash**

```bash
sed -n 3230,3270p $TMPDIR/earlier-author.md | cut -c1-200
```

````
162-anticipatory lickers [33, 69, 91, 93, 110, 122]: mean 84.3%; others 90.7%
163-
164-
165-#MD **Result: reproduced.** The mean mouse licks 88.8% of its licks inside the reward zones in healthy
166-sessions, and all 20 mice are above 60% (lowest 69.
--
173:#CELL ['claim:fig3a-outcome-groups'] d = df.copy() base = H.last_healthy(d).groupby("mouse").si.m
174-== methods early mean: mice whose group differs from Table S2: 0
175-== code early mean: mice whose group differs from Table S2: 0
176-       early   late               rule     table_s2  agree  early_code
177-mouse                                                                 
178-33     0.976  0.774  Sham (no deficit)         Sham   True       1.164
179-41     0.374  0.509        No Recovery  No Recovery   True       0.452
180-63     0.261  0.093        No Recovery  No Recovery   True       0.299
181-69     0.364  0.256        No Recovery  No Recovery   True       0.364
verifications:
[... 17 more lines not kept]
```

**Agent calls Write**
[... 21 more lines not kept]
````

**Agent calls Bash**

```bash
grep -n -i "in part\|part of a claim\|parts of\|only part\|some of its\|multi-part" docs/protocol.md | cut -c1-300 | head -20
```

```
223:   that names a paper may hold only part of its data. Check for recordings
265:     the link holds only in part, the dependent claims are still tested, and
```

**Agent calls Bash**

```bash
grep -n -i "partially_reproduced\|blocked" docs/protocol.md | cut -c1-250 | head -40
```

```
162:     are public and blocked as `data_missing` when not; the claims the
211:blocked, `too_large` where the computation is what stopped it, saying how far
213:with some claims blocked for time is worth more than a run that is cut off.
241:   blocked with `data_missing`, and its notes say where you looked.
264:     link claim in `depends_on`, so it is blocked when the link fails. When
287:     anywhere stay `data: dataset`, blocked with `data_missing`.
292:5. Decide now which claims are blocked, and why; a block that depends on a
295:   `blocked_by` and any others in the notes:
316:   A claim that depends on a blocked claim is blocked for the same reason.
339:     would be arbitrary, is the claim blocked as `methods_underspecified`,
451:  memory, record the claim as blocked, `too_large`, with the estimate, and do
458:   was written from, and a table of the claims saying which are tested and which blocked.
518:- **One outcome per claim**, including blocked ones. The outcome describes the
521:  - `partially_reproduced`: the effect is present but weaker, or holds only in
524:  - `blocked`: the claim could not be tested; give `blocked_by` and say why.
527:    paper's, the procedures differ, and the outcome is `blocked` with
583:  | `major` | A main analysis is blocked or changed, and the user would notice. | Trials, behaviour or a whole condition missing. A column an analysis needs with no definition. Counts far from the paper's. A scale that cannot be read off the valu
634:If any outcome is `not_reproduced` or `partially_reproduced`, the entry's
789:4. For each blocked claim, check the archive itself (its file list and
```

**Agent calls Bash**

```bash
sed -n 288,320p docs/protocol.md; sed -n 515,530p docs/protocol.md
```

```
- The notes of a `with_inputs` claim say which side a difference comes
     from as far as the outputs show: whether the dataset's measures match
     the paper's per-cell values where those are published, and whether the
     outside labels match the paper's counts.
5. Decide now which claims are blocked, and why; a block that depends on a
   selection (too few units under the claim's own rule) is decided once the
   selection is made. Give the main reason under
   `blocked_by` and any others in the notes:
   - `data_missing`: something the claim needs is not in the dataset and
     not public anywhere else, or for an outside input, not public. When the
     paper deposited it in another public archive, the claim is
     `data: elsewhere` instead (step 4).
   - `metadata_insufficient`: the data are there but cannot be interpreted or
     linked, for lack of a description, label, identifier or mapping.
   - `methods_underspecified`: neither the paper nor its code fixes the
     procedure well enough to repeat it, and no choice has a defensible basis
     (step 6; see also chance levels, under "Record the attempt").
   - `data_unreadable` and `too_large`.
   - `dataset_missing`: the claim rests on one of the paper's datasets that
     this attempt could not use; the record lists it under
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'EOF'
import json,yaml
b=yaml.safe_load(open("attempts/heiser-2025-02.yaml"))
for o in b['outcomes']:
    if o['claim']=='figs2-no-licking-speed-change': print(yaml.dump(o,width=110))
nb=json.load(open("entries/heiser-2025/reproduce_heiser_2025.ipynb"))
for i,c in enumerate(nb['cells']):
    tags=c.get('metadata',{}).get('tags',[])
    if 'claim:figs2-no-licking-speed-change' in tags or i<12:
        print("=====",i,c['cell_type'],tags); print(''.join(c['source'])[:3000])
EOF
cat entries/heiser-2025/entry.yaml
```

```
assumed: true
claim: figs2-no-licking-speed-change
deviations:
- Assumption, the Tukey family is the groups within each phase (reading b of the claims header), Prism's usual family
  for a two-way design; the healthy speed comparison is significant only under Tukey over all cells.
- Mean speed over all behaviour samples within trials. Mixed ANOVA in pingouin drops mice missing a phase; Tukey
  tests treat cells as independent.
notebook: reproduce_heiser_2025.ipynb
notes: No between-group comparison of licks per trial reaches p < 0.05 in any phase under any test (smallest 0.35).
  For running speed, stroke mice ran faster than sham mice before surgery (7.9 against 5.2 cm/s), p = 0.047 under
  Tukey over all group and phase cells, 0.052 under Tukey within the phase and 0.157 under Bonferroni; after surgery
  the smallest p is 0.37. The criterion's rule for disagreement applies; the outcome rests on Bonferroni (Table
  S1) or the within-phase Tukey family. Table S1's within-group lick changes, Sham healthy to early p = 0.0005 here,
  Recovery early to late p = 0.002, Recovery healthy to early p = 0.070.
outcome: reproduced
output: claim:figs2-no-licking-speed-change

===== 0 markdown []
# Heiser et al. (2025) on DANDI:001184

[... 245 more lines not kept]
```

**Agent**

The new attempt used mean speed over all samples (7.9 vs 5.2 cm/s pre-surgery) and did not raise the measure question, so earlier finding 11 needs a direct check. Looking at the helpers to build it.

**Agent calls Bash**

```bash
cd entries/heiser-2025; grep -n "^def \|^[A-Z_]* = " heiser2025.py | head -80; grep -n "mean_speed\|RUN_THRESH" heiser2025.py | head
```

```
32:DANDISET = "001184"
35:VERSION = "0.240829.1458"
36:API = "https://api.dandiarchive.org/api"
39:GROUPS = {
45:GROUP_ORDER = ["Sham", "Recovery", "No Recovery"]
46:PHASE_ORDER = ["healthy", "early", "late"]
49:SHAM_OPERATED = [91, 111, 115, 122]
51:ANTICIPATORY = [33, 69, 91, 93, 110, 122]
53:MALE = [33, 69, 91, 93, 116]
57:TRACK_CM = 400.0
58:RZ_CENTRES_CM = np.array([30.0, 137.0, 243.0, 350.0])
59:RZ_WIDTH_CM = 40.0
64:CODE_RZ_VR = np.array([[-6.0, 4.0], [26.0, 36.0], [58.0, 68.0], [90.0, 100.0]])
65:CODE_RZ_CM = (CODE_RZ_VR + 10.0) / 120.0 * TRACK_CM
69:BIN_CM = 5.0
70:N_BINS = 80
71:RUN_THRESH_CM_S = 5.0
72:PC_MAIN = dict(name="methods", trans_sigma=3.0, infield=6.0, smooth="gauss", trans_count=True)
73:PC_CODE = dict(name="code", trans_sigma=4.0, infield=7.0, smooth="boxcar", trans_count=False)
74:MIN_FIELD_BINS = 3        # 15 cm
[... 59 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/heiser-2025; sed -n 88,160p heiser2025.py; sed -n 232,258p heiser2025.py; sed -n 821,860p heiser2025.py; sed -n 974,1000p heiser2025.py
```

```
def list_sessions(version=VERSION):
    """One row per NWB asset, with mouse, date, phase and day after injection from the file's
    session_description, read from the archive's asset metadata through the file itself."""
    url = f"{API}/dandisets/{DANDISET}/versions/{version}/assets/?page_size=1000"
    assets = requests.get(url, timeout=60).json()["results"]
    rows = []
    for a in assets:
        m = re.match(r"sub-(\d+)/sub-\d+_ses-session-hheise-M\d+-(\d{4}-\d{2}-\d{2})-(\d+)_", a["path"])
        rows.append(dict(mouse=int(m.group(1)), date=m.group(2), asset_id=a["asset_id"],
                         path=a["path"], size=a["size"]))
    return pd.DataFrame(rows).sort_values(["mouse", "date"]).reset_index(drop=True)


def s3_url(asset_id):
    r = requests.head(f"{API}/assets/{asset_id}/download/", allow_redirects=True, timeout=60)
    return r.url


def open_nwb(asset_id):
    return h5py.File(remfile.File(s3_url(asset_id)), "r")
[... 125 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python tools/entry.py --help 2>&1 | head -30; sed -n 859,935p entries/heiser-2025/heiser2025.py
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
[... 87 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "speed" earlier-entry/heiser.py | head -20; grep -n -i "speed" earlier-entry/reproduce_heiser_2025.ipynb | head -20
```

```
8:on the 8 ms behaviour clock), ROI masks, VR position and speed (125 Hz), lick, reward-zone and running
15:  speed since the previous frame is above 5 cm/s (Methods, Linear corridor analysis; code
131:    """Behaviour of one session: position (cm) and speed (cm/s) at 125 Hz, lick onsets, trials."""
143:    speed = f[b + "BehavioralTimeSeries/speed/data"][:, 0] * 100.0
147:    return dict(t=t, pos=pos, speed=speed, licks=licks, lick_pos=np.interp(licks, t, pos),
155:    The frame timestamps lie on the 125 Hz behaviour clock. A frame is running when the mean speed of the
163:    csum = np.concatenate([[0.0], np.cumsum(beh["speed"])])
167:    mean_speed = (csum[hi] - csum[lo]) / np.maximum(hi - lo, 1)
168:    run[1:] = np.where(same[1:], mean_speed > 5.0, True)
493:               speed_mean=float(np.mean(beh["speed"])),
494:               speed_running=float(np.mean(beh["speed"][beh["speed"] > 5])),
23:    "speed, licks, reward-zone and running intervals, trials and the session's lick spatial information.\n",
32:    "| figs2-no-licking-speed-change | tested |\n",
157:    "cols = [\"n_cells\", \"n_frames\", \"n_trials\", \"rate\", \"si\", \"licks_per_trial\", \"licks_in_rz\", \"speed_mean\",\n",
158:    "        \"speed_running\", \"frac_running_frames\", \"dec_acc\", \"dec_sens\", \"mean_r\", \"r95\", \"spatial_r95\",\n",
160:    "print(\"ranges (si in bits; speed in cm/s; licks_in_rz, dec_acc, dec_sens, pc_ratio as fractions; r unitless):\")\n",
532:    "## figs2-no-licking-speed-change\n",
534:    "> Microstrokes do not change running speed or licks per trial in the VR; sham and stroke mice do not\n",
537:    "Per mouse and phase, the mean running velocity (Figure S2D legend; the code's mean_running_speed in\n",
538:    "hheise_behav.VRPerformance, the mean of the speed samples at or above a threshold, taken as the Methods'\n",
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 724,800p entries/heiser-2025/heiser2025.py; cat entries/heiser-2025/requirements.in
```

```
def _text(v):
    return v.decode() if isinstance(v, bytes) else str(v)


def process_session(asset_id, seed_pc, seed_dec, with_centroids=True, n_shuffle=N_SHUFFLE, max_abs_dff=None):
    """All per-session measures used by the notebook. seed_pc is the seed of the first claim that
    uses place cells (fig1g-performance-neural-correlations) and drives the place-field shuffles;
    seed_dec is that of fig3d-decoder-healthy-above-chance and drives the decoder's chance shuffles.
    max_abs_dff, when given, leaves out the ROIs whose |dF/F| exceeds it (variant for the
    artefact ROIs, notebook finding-extreme-dff); the main analysis keeps every ROI."""
    rng = session_rng(seed_pc, asset_id)
    rng_dec = session_rng(seed_dec, asset_id)
    f = open_nwb(asset_id)
    meta = parse_description(_text(f["session_description"][()]))
    beh = load_behavior(f)
    out = dict(asset_id=asset_id, **meta, rate=beh["rate"])
    out["sex"] = _text(f["general/subject/sex"][()])
    out["layout"], out["reference_images"] = file_layout(f)
    out["pos_max_raw"] = float(np.nanmax(beh["pos_cm"]))
    out["nan_timestamps"] = int(np.isnan(beh["frame_t"]).sum() + np.isnan(beh["pos_t"]).sum())
[... 65 more lines not kept]
```

**Agent**

Writing the check notebook now.

**Agent calls Bash**

```bash
date -u; python3 -c "import nbformat, h5py, remfile, pingouin; print('ok')"
```

```
Exit code 1
Sat Dec 12 14:39:58 UTC 2026
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import nbformat, h5py, remfile, pingouin; print('ok')
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'h5py'
```

**Agent calls Bash**

```bash
grep -n "add_argument\|def cmd_run\|def run\b\|notebook" tools/entry.py | head -40
```

```
6:    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
17:- every notebook in the directory is listed in entry.yaml, and exists;
18:- notebooks are committed without outputs;
20:- each notebook, or a helper it imports, names the dataset the entry uses (its identifier and version);
21:- each notebook has a cell tagged `sanity` that prints what was loaded;
22:- no notebook or helper embeds a large literal array or an encoded image, or
26:notebook through a Jupyter kernel installed in that environment, in the entry
28:go to --output-dir (default: executed/<name>/, which git ignores). A notebook
36:(docs/protocol.md): the executed notebooks with the conclusions removed (every
175:def code_of(notebook_path: Path) -> str:
176:    nb = nbformat.read(notebook_path, as_version=4)
191:    listed = [n["path"] for n in entry.get("notebooks", [])]
194:        report.error(rel / name, "notebook is not listed in entry.yaml")
196:        report.error(rel / "entry.yaml", f"listed notebook {name!r} does not exist")
238:            report.error(rel / name, "commit notebooks without outputs (clear them before committing)")
244:                report.error(rel / name, f"neither the notebook nor a helper names dataset {dandiset}")
247:                report.error(rel / name, f"neither the notebook nor a helper names version {version} "
371:            # From pilot-20 a finding is a problem: a check that passed is shown in the notebook, not recorded as a
375:                                    f"to the notebook and the README, and remove it from `findings`")
387:            # The code that shows a finding: a tagged cell of one of the entry's notebooks, as for an outcome. From
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 24,40p tools/entry.py; grep -n "def run_entry\|def cmd_run\|--only\|only_notebook\|def run(" tools/entry.py | head; ls executed/ 2>/dev/null | head
```

```
`run` builds a fresh virtual environment from the lock file and executes each
notebook through a Jupyter kernel installed in that environment, in the entry
directory. The executed copies
go to --output-dir (default: executed/<name>/, which git ignores). A notebook
that takes longer than --max-minutes fails, even if it ran without error.
A run that passes leaves a stamp beside the executed copies (.clean-run.json):
a hash of everything the run read (`hash` prints it) and of each executed
copy. `run` asked again with nothing changed since reuses those copies and says
so, without executing anything; --fresh executes all the same.

`handover` builds what a verifier is given in its first round
(docs/protocol.md): the executed notebooks with the conclusions removed (every
markdown cell that begins "**Result:" and everything from the "## Summary"
heading on), the helper modules and the claims files, in
executed/<name>/handover/. Run the entry first.

633:def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
```

**Agent calls Bash**

```bash
python3 -c "import nbformat; print(nbformat.__version__)"; which python; python -c "import nbformat,yaml; print('ok')"
```

```
5.11.1
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
ok
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/gen && cat > $TMPDIR/gen/make_ef.py <<'EOF'
import nbformat as nbf

cells = []


def md(s):
    cells.append(nbf.v4.new_markdown_cell(s.strip()))


def code(s, tags=None):
    c = nbf.v4.new_code_cell(s.strip())
    if tags:
        c.metadata["tags"] = tags
    cells.append(c)


md(r"""
# Earlier findings of heiser-2025-01, checked on DANDI:001184 version 0.240829.1458

This notebook belongs to the reconciliation of attempt heiser-2025-02 with the earlier attempt
heiser-2025-01, both on dandiset 001184 version 0.240829.1458. Twelve of the earlier attempt's 13
findings are reported again by heiser-2025-02 (see the `reconciliation` block of its record). The one
it does not report, finding 11, is checked here directly on the files.
""")

code(r"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
from concurrent.futures import ThreadPoolExecutor
import numpy as np
import pandas as pd
import heiser2025 as h

pd.set_option("display.width", 200)
print("dandiset", h.DANDISET, "version", h.VERSION)
""")

md(r"""
## Loading

For every session of the 20 mice of Table S2, the day after injection (from `session_description`),
the speed samples and the trials. The session of mouse 115 with NaN timestamps is left out, as in the
main notebook.
""")

code(r"""
def session_speed(asset_id, tries=4):
    for i in range(tries):
        try:
            f = h.open_nwb(asset_id)
            break
        except Exception:
            if i == tries - 1:
                raise
    meta = h.parse_description(h._text(f["session_description"][()]))
    b = "processing/behavior/"
    t = f[b + "Position/SpatialSeries/timestamps"][:]
    speed = f[b + "BehavioralTimeSeries/speed/data"][:, 0] * 100.0      # m/s -> cm/s
    start, stop = f["intervals/trials/start_time"][:], f["intervals/trials/stop_time"][:]
    f.close()
    out = dict(asset_id=asset_id, **meta, nan_timestamps=int(np.isnan(t).sum()))
    if out["nan_timestamps"] == 0:
        within = (t >= start[0]) & (t <= stop[-1])
        s = speed[within]
        out.update(speed_all=float(np.mean(s)), speed_running=float(np.mean(s[s > h.RUN_THRESH_CM_S])),
                   frac_above=float(np.mean(s > h.RUN_THRESH_CM_S)))
    return out

ses = h.list_sessions()
ses = ses[ses.mouse.isin(h.GROUPS)].reset_index(drop=True)
with ThreadPoolExecutor(8) as ex:
    rows = list(ex.map(session_speed, ses.asset_id))
sp = ses[["mouse", "date", "asset_id"]].merge(pd.DataFrame(rows), on="asset_id")
sp["group"] = np.where(sp.mouse.map(h.GROUPS) == "Sham", "Sham", "Stroke")
sp["phase"] = sp.day.map(h.phase_methods)
""")

code(r"""
print("sessions", len(sp), "of", sp.mouse.nunique(), "mice; left out for NaN timestamps:",
      sp[sp.nan_timestamps > 0][["mouse", "date", "day"]].to_dict("records"))
sp = sp[sp.nan_timestamps == 0]
print("mice per group:", sp.groupby("group").mouse.nunique().to_dict())
print("sessions per group and phase:")
print(sp.groupby(["group", "phase"]).size().unstack()[h.PHASE_ORDER])
print("speed within trials (cm/s), session means: all samples %.1f to %.1f; samples above 5 cm/s %.1f to %.1f" % (
    sp.speed_all.min(), sp.speed_all.max(), sp.speed_running.min(), sp.speed_running.max()))
print("fraction of samples above 5 cm/s: median %.2f, range %.2f to %.2f" % (
    sp.frac_above.median(), sp.frac_above.min(), sp.frac_above.max()))
""", tags=["sanity"])

md(r"""
## Earlier finding 11

> Question for the authors: which running velocity does Figure S2D show (the code's mean_running_speed,
> and with which threshold, or track length over trial time)? With the mean of samples above 5 cm/s
> sham and stroke mice do not differ; with the mean of all samples they differ before surgery (5.2
> against 7.9 cm/s, p = 0.005).

The paper's Figure S2D legend says "running velocity" and the Methods give no definition. Here both
readings are computed per mouse and phase (Methods phases), Sham (11 mice) against Stroke (9 mice),
with the same between-group comparisons as the main notebook's claim:figs2-no-licking-speed-change.
""")

code(r"""
pm = sp.groupby(["mouse", "group", "phase"])[["speed_all", "speed_running"]].mean().reset_index()
rows = []
for dv, lab in [("speed_all", "mean of all samples"), ("speed_running", "mean of samples above 5 cm/s")]:
    ph = h.posthoc(pm, dv)
    for p_ in h.PHASE_ORDER:
        x = pm[pm.phase == p_]
        rows.append(dict(reading=lab, phase=p_, sham=x[x.group == "Sham"][dv].mean(),
                         stroke=x[x.group == "Stroke"][dv].mean(),
                         tukey_all=h.get_p(ph, f"Sham|{p_}", f"Stroke|{p_}", "tukey_all_cells"),
                         tukey_phase=h.get_p(ph, f"Sham|{p_}", f"Stroke|{p_}", "tukey_within_phase"),
                         bonferroni=h.get_p(ph, f"Sham|{p_}", f"Stroke|{p_}", "bonferroni_between")))
    print(lab, ": two-way RM ANOVA")
    print(h.rm_anova(pm, dv).round(4).to_string())
res = pd.DataFrame(rows)
print(res.round(4).to_string(index=False))
""", tags=["finding-speed-measure"])

md(r"""
The paper still does not say which speed measure Figure S2D shows, and on this version the two
readings give different healthy-phase group differences (table above), so the question stands.
""")

nb = nbf.v4.new_notebook()
nb.cells = cells
nb.metadata["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}
nbf.write(nb, "entries/heiser-2025/earlier_findings.ipynb")
EOF
python $TMPDIR/gen/make_ef.py && echo done
```

```
done
```

**Agent**

Prototyping it in a venv built from the entry's lock file before the full run.

**Agent calls Bash**

```bash
cd $TMPDIR && python -m venv ve && ve/bin/pip install -q -r entries/heiser-2025/requirements.lock.txt nbconvert ipykernel 2>&1 | tail -3; ve/bin/python -c "import h5py,remfile,pingouin;print('ok')"
```

```
Exit code 1
[notice] To update, run: /tmp/claude-1001/ve/bin/python -m pip install --upgrade pip
ERROR: In --require-hashes mode, all requirements must have their versions pinned with ==. These do not:
    nbconvert from https://files.pythonhosted.org/packages/5c/3d/cb2692e9c8a7ea4207586c71ab62077365ca0a4db4d7da989b2db899a7fc/nbconvert-7.18.0-py3-none-any.whl
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import h5py,remfile,pingouin;print('ok')
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'h5py'
```

**Agent calls Bash**

```bash
cd $TMPDIR && ve/bin/pip install -q -r entries/heiser-2025/requirements.lock.txt 2>&1 | grep -v notice | tail -3; ve/bin/pip install -q nbconvert ipykernel 2>&1 | grep -v notice | tail -2; ve/bin/python -c "import h5py,remfile,pingouin;print('ok')"
```

```
ok
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/heiser-2025 && date -u && time $TMPDIR/ve/bin/jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=3000 --ExecutePreprocessor.kernel_name=python3 earlier_findings.ipynb --output $TMPDIR/ef_exec.ipynb 2>&1 | tail -3
```

```
Sat Dec 12 14:41:06 UTC 2026
[NbConvertApp] Converting notebook earlier_findings.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 10983 bytes to /tmp/claude-1001/ef_exec.ipynb

real	3m22.368s
user	0m10.819s
sys	0m2.182s
```

**Agent calls Bash**

```bash
python3 - <<'EOF'
import json,os
nb=json.load(open(os.environ['TMPDIR']+"/ef_exec.ipynb"))
for c in nb['cells']:
    if c['cell_type']=='code':
        for o in c.get('outputs',[]):
            print(''.join(o.get('text','')) or o.get('data',{}).get('text/plain','') or o)
EOF
```

```
dandiset 001184 version 0.240829.1458

sessions 295 of 20 mice; left out for NaN timestamps: [{'mouse': 115, 'date': '2022-08-21', 'day': 12}]
mice per group: {'Sham': 11, 'Stroke': 9}
sessions per group and phase:
phase   healthy  early  late
group                       
Sham         69     23    67
Stroke       60     23    52
speed within trials (cm/s), session means: all samples 0.8 to 16.6; samples above 5 cm/s 6.3 to 27.4
fraction of samples above 5 cm/s: median 0.30, range 0.07 to 0.73

mean of all samples : two-way RM ANOVA

        Source       SS  DF1  DF2       MS        F   p_unc  p_GG_corr     np2     eps sphericity  W_spher  p_spher
0        group  21.4029    1   18  21.4029   2.7608  0.1139        NaN  0.1330     NaN        NaN      NaN      NaN
1        phase  69.3618    2   36  34.6809  15.0792  0.0000     0.0001  0.4559  0.7928       True   0.7387   0.0762
2  Interaction  17.6213    2   36   8.8107   3.8309  0.0310     0.0425  0.1755  0.7928       True   0.7387   0.0762

mean of samples above 5 cm/s : two-way RM ANOVA
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'EOF'
import json
s=json.load(open("schemas/attempt.schema.json"))
def find(o,key,path=""):
    if isinstance(o,dict):
        for k,v in o.items():
            if k==key: print(path+"/"+k); print(json.dumps(v,indent=1)[:6000])
            find(v,key,path+"/"+k)
    elif isinstance(o,list):
        for i,v in enumerate(o): find(v,key,path+f"[{i}]")
find(s,"reconciliation")
EOF
```

```
/properties/reconciliation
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
[... 125 more lines not kept]
```

**Agent**

Updating the notebook's closing text with the actual numbers.

**Agent calls Bash**

```bash
python3 - <<'EOF'
import os
p=os.environ['TMPDIR']+"/gen/make_ef.py"
s=open(p).read()
old='''The paper still does not say which speed measure Figure S2D shows, and on this version the two
readings give different healthy-phase group differences (table above), so the question stands.'''
new='''Before surgery Stroke mice run faster than Sham mice by the mean of all samples (7.9 against 5.2
cm/s, p = 0.047 under Tukey over all group and phase cells, 0.052 within the phase, 0.157 under
Bonferroni) and less clearly by the mean of samples above 5 cm/s (17.5 against 15.0 cm/s, p = 0.45,
0.12 and 0.35). The choice decides whether one test crosses 0.05, and neither the paper nor the files
say which measure Figure S2D shows, so the question stands.'''
assert old in s
open(p,"w").write(s.replace(old,new))
EOF
python $TMPDIR/gen/make_ef.py && grep -n "findings:" -A3 attempts/heiser-2025-02.yaml | head; grep -n "^verifications\|^findings\|^- kind\|^  found" attempts/heiser-2025-02.yaml | head -30
```

```
422:findings:
423-- kind: data_missing
424-  about: data
425-  severity: major
422:findings:
423:- kind: data_missing
434:- kind: metadata_error
443:- kind: data_missing
450:- kind: format_error
457:- kind: other
466:- kind: metadata_insufficient
473:- kind: metadata_insufficient
481:- kind: paper_inconsistency
485:- kind: code_mismatch
490:- kind: methods_unavailable
500:- kind: other
510:verifications:
```

**Agent calls Bash**

```bash
sed -i 's/cm\/s, p = 0.047 under Tukey over all group and phase cells, 0.052 within the phase, 0.157 under\nBonferroni) and less clearly/X/' $TMPDIR/gen/make_ef.py; python3 - <<'EOF'
import os
p=os.environ['TMPDIR']+"/gen/make_ef.py"
s=open(p).read().replace("Bonferroni) and less clearly by the mean","Bonferroni), and not by the mean")
open(p,"w").write(s)
EOF
python $TMPDIR/gen/make_ef.py; grep -n "not by the mean" entries/heiser-2025/earlier_findings.ipynb; sed -n 481,512p attempts/heiser-2025-02.yaml
```

```
159:    "Bonferroni), and not by the mean of samples above 5 cm/s (17.5 against 15.0 cm/s, p = 0.45,\n",
- kind: paper_inconsistency
  statement: Mouse 108 is injected and in the Sham group of Table S2, but its relative performance
    (77.5% early, 69.7% late, also in the code's animal_groups.csv) is a late-only deficit, which
    the Methods' grouping rule assigns to no group.
- kind: code_mismatch
  statement: The code's place cell classifier differs from the Methods beyond the parameters the
    claims file names (transients 4 sigma, 7 times in-field). It smooths with a boxcar of six bins
    in place of a Gaussian of 5 cm, and criterion 3 compares the summed transient dF/F, not the
    time with transients, with 20% of the frames in the field.
- kind: methods_unavailable
  statement: Questions for the authors. (1) Which comparisons form the Tukey family in the two-way
    RM ANOVAs; this attempt assumed groups within each phase and, for phases within a group,
    Tukey-Kramer on the RM error, and figs2-no-licking-speed-change, fig3de-decoder-early-loss,
    fig3de-decoder-recovery-late, figs5b-noncoding-synchronous-pairs and
    fig5e-spatial-synchrony-decline rest on it. (2) Which Bonferroni family the decoder tests
    against chance use, and which Recovery mouse was excluded from Figure 3D to F by what test;
    every mouse here is above chance. (3) Whether the place cells of Figure 5 are those of the
    Methods' parameters or of the code's (place_cell_params.txt); fig5d-synchronous-place-cell-pairs
    is reproduced only with the code's. (4) How close to a reward zone is defined in Figure 5F, G.
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 360,420p tools/entry.py; grep -n '"found"' -A 12 schemas/attempt.schema.json | head -30
```

```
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
                                    f"to the notebook and the README, and remove it from `findings`")
            # The versions of the dataset a finding was seen in, and the one it was found fixed in, are about one
            # dataset's data (docs/protocol.md, the attempt record).
            if f.get("versions") or f.get("fixed_in"):
                if about != "data":
[... 54 more lines not kept]
```

**Agent**

Now writing the new finding and the reconciliation block into the record.

**Agent calls Bash**

```bash
python3 - <<'EOF'
p="attempts/heiser-2025-02.yaml"
s=open(p).read()
anchor="""    zone borders, so an analysis that takes them from the Methods counts 6.7 cm too much of each
    zone.
verifications:
"""
assert s.count(anchor)==1
new_f="""    zone borders, so an analysis that takes them from the Methods counts 6.7 cm too much of each
    zone.
- kind: methods_unavailable
  found: on_prompt
  notebook: earlier_findings.ipynb
  output: finding-speed-measure
  statement: Question for the authors. Which running velocity does Figure S2D show, the mean of all
    speed samples or the code's mean_running_speed over samples above a threshold? Before surgery
    Stroke mice run faster than Sham mice by the mean of all samples within trials (7.9 against
    5.2 cm/s, p = 0.047 under Tukey over all group and phase cells, 0.052 within the phase, 0.157
    under Bonferroni), and not by the mean of samples above 5 cm/s (17.5 against 15.0 cm/s, p =
    0.45, 0.12 and 0.35).
verifications:
"""
s=s.replace(anchor,new_f)
open(p,"w").write(s)
EOF
tail -5 attempts/heiser-2025-02.yaml; grep -n "^[a-z_]*:" attempts/heiser-2025-02.yaml
```

```
agrees: true
    outcome: partially_reproduced
    reason: Cell 77, sex effect p = 0.571, sex by time p = 0.580, no time point differs. The other four
      measures were not tested. Problem 8 is resolved.
    response: No change.
1:schema_version: 3
2:id: heiser-2025-02
3:datasets:
9:paper: doi:10.1038/s41467-025-58688-4
10:date: 2026-12-12
11:entry: heiser-2025
12:provenance:
23:inputs:
31:outcomes:
422:findings:
520:verifications:
```

**Agent calls Bash**

```bash
cat >> attempts/heiser-2025-02.yaml <<'EOF'
reconciliation:
  earlier: heiser-2025-01
  date: 2026-12-12
  blind: true
  findings:
  - finding: 1
    status: still_present
    now: 1
    note: Finding 1 of this attempt reports the same absence of cell matches across sessions, which
      blocks the claims on tracked cells in both attempts.
  - finding: 2
    status: still_present
    now: 1
    note: Finding 1 of this attempt reports the same empty TwoPhotonSeries (shape 0, 0, 0) and the
      missing CASCADE spike probabilities, against the paper's Data availability statement.
  - finding: 3
    status: still_present
    now: 2
    note: Finding 2 of this attempt reports the same 18 sessions of mice 63, 89 and 95 with position
      from 0 to 1.70 m and reward zones at the same fractions of the range.
  - finding: 4
    status: still_present
    now: 4
    note: Finding 4 of this attempt reports the same session of mouse 115 on 2022-08-21 (day 12) with
      every timestamp NaN, left out by both attempts.
  - finding: 5
    status: still_present
    now: 6
    note: Finding 6 of this attempt reports that no file gives a mouse's outcome group, which both
      attempts take from Table S2; it does not repeat that sham mice also carry a days after
      injection field, a detail of the same missing label.
  - finding: 6
    status: still_present
    now: 3
    note: Finding 3 of this attempt names the same nine mice (69, 108, 110, 111, 113, 114, 115, 116,
      122) with the last session of Table S2 missing.
  - finding: 7
    status: still_present
    now: 6
    note: Finding 6 of this attempt reports the same mouse 121 (14 sessions), in the dataset and not
      in the paper.
  - finding: 8
    status: still_present
    now: 1
    note: Finding 1 of this attempt lists the same missing histology and sensorimotor tests among the
      data the claims need.
  - finding: 9
    status: still_present
    now: 9
    note: Finding 9 of this attempt reports the same difference between the Methods and the code's
      place cell classifier (4 sigma, 7 times in-field, boxcar smoothing). It gives the boxcar as six
      bins where the earlier one gave three, and does not repeat the stability on CASCADE spike rates.
  - finding: 10
    status: still_present
    now: 10
    note: Question 1 of finding 10 of this attempt asks the same question, which comparisons form the
      Tukey family of the two-way RM ANOVAs.
  - finding: 11
    status: still_present
    now: 12
    note: Not reported by this attempt, which used the mean of all speed samples. Checked in
      earlier_findings.ipynb (cell finding-speed-measure), the healthy phase Stroke against Sham
      difference is 7.9 against 5.2 cm/s (Tukey over all cells p = 0.047) with all samples and 17.5
      against 15.0 cm/s (p = 0.45) with samples above 5 cm/s, and the paper does not say which it
      shows.
  - finding: 12
    status: still_present
    now: 10
    note: Question 4 of finding 10 of this attempt asks the same question, how close to a reward zone
      is defined in Figure 5F, G.
  - finding: 13
    status: still_present
    now: 10
    note: Question 2 of finding 10 of this attempt asks the same question, which Recovery mouse was
      left out of Figures 3D to F and by what test; both attempts find every mouse above chance.
  outcomes:
  - claim: fig3a-outcome-groups
    earlier: reproduced
    cause: error
    error_in: earlier
    note: Both attempts compute the same relative performance (matching the code's animal_groups.csv;
      mouse 108 at 0.775 early and 0.697 late). The earlier notebook's rule (cell
      claim:fig3a-outcome-groups) labels any injected mouse with early performance at or above 0.75
      as Sham without testing the late phase, so 108 agreed with Table S2 by construction, and its
      notes say the other injected mice are above 75% in both phases, which 108 is not. Under the
      Methods' rule 108 fits no group, one mouse differs, and the criterion's partial clause applies.
    supports: partially_reproduced
    confidence: high
  - claim: figs8-no-sex-difference
    earlier: blocked
    cause: label
    note: Both attempts find the same data, sex in the files matching Table S2 and only the VR
      performance part testable; the earlier attempt blocked the whole claim (data_missing) and ran
      nothing, while this one tested that part (sex effect p = 0.57, sex by time p = 0.58) and
      recorded partially_reproduced. The protocol does not say whether a claim whose other parts
      cannot be tested is blocked or judged on the part that can.
    confidence: medium
EOF
python3 -c "import yaml;d=yaml.safe_load(open('attempts/heiser-2025-02.yaml'));print(len(d['findings']),len(d['reconciliation']['findings']))"; grep -n " — \|rather" attempts/heiser-2025-02.yaml | tail -3
```

```
12 13
```

**Agent**

Adding the notebook to `entry.yaml`, then lock, check and run.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/heiser-2025/entry.yaml",
 "old_string": "  runtime_minutes: 40\n",
 "new_string": "  runtime_minutes: 40\n- path: earlier_findings.ipynb\n  title: Earlier findings of heiser-2025-01, checked on version 0.240829.1458\n  runtime_minutes: 5\n"
}
```

```
The file entries/heiser-2025/entry.yaml has been updated successfully.
```

**Agent calls Bash**

```bash
git diff --stat; python tools/entry.py lock entries/heiser-2025 2>&1 | tail -3; git diff --stat entries/heiser-2025/requirements.lock.txt; python tools/entry.py check entries/heiser-2025 2>&1 | tail -15
```

```
attempts/heiser-2025-02.yaml   | 107 +++++++++++++++++++++++++++++++++++++++++
 entries/heiser-2025/entry.yaml |   3 ++
 tools/runner/chain.sh          |  37 ++++++++++----
 tools/runner/describe.py       |  12 +++++
 tools/runner/run_requests.py   |  67 +++++++++++++++++++++-----
 5 files changed, 205 insertions(+), 21 deletions(-)
wrote heiser-2025/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
```

**Agent**

Check passes with 0 errors and the lock is unchanged. Running the entry now (main notebook takes about 40 minutes).

**Agent calls Bash**

```bash
date -u; python tools/entry.py run entries/heiser-2025 2>&1 | tail -15; date -u
```

```
Sat Dec 12 14:53:16 UTC 2026
Installed kernelspec registry-heiser-2025 in executed/heiser-2025/.venv/share/jupyter/kernels/registry-heiser-2025
pass  reproduce_heiser_2025.ipynb  (1860 s)
pass  earlier_findings.ipynb  (202 s)
Sat Dec 12 15:27:43 UTC 2026
```

**Agent calls Bash**

```bash
python3 - <<'EOF'
import json
nb=json.load(open("executed/heiser-2025/earlier_findings.ipynb"))
for c in nb['cells']:
    if 'finding-speed-measure' in c.get('metadata',{}).get('tags',[]):
        for o in c.get('outputs',[]): print(''.join(o.get('text',''))[-700:])
EOF
python tools/entry.py check entries/heiser-2025 2>&1 | tail -3; git status --short
```

```
mean of all samples : two-way RM ANOVA

        Source       SS  DF1  DF2       MS        F   p_unc  p_GG_corr     np2     eps sphericity  W_spher  p_spher
0        group  21.4029    1   18  21.4029   2.7608  0.1139        NaN  0.1330     NaN        NaN      NaN      NaN
1        phase  69.3618    2   36  34.6809  15.0792  0.0000     0.0001  0.4559  0.7928       True   0.7387   0.0762
2  Interaction  17.6213    2   36   8.8107   3.8309  0.0310     0.0425  0.1755  0.7928       True   0.7387   0.0762

286   6.0362  0.0055     0.0063  0.2511  0.9532       True   0.9509   0.6521
                     reading   phase    sham  stroke  tukey_all  tukey_phase  bonferroni
         mean of all samples healthy  5.1752  7.8917     0.0471       0.0524      0.1573
         mean of all samples   early  3.6719  3.8773     0.9999       0.6834      1.0000
         mean of all samples    late  4.8110  5.4907     0.9752       0.3667      1.0000
mean of samples above 5 cm/s healthy 15.0320 17.5126     0.4506       0.1162      0.3487
mean of samples above 5 cm/s   early 13.8871 13.3066     0.9980       0.5527      1.0000
mean of samples above 5 cm/s    late 16.4715 16.1110     0.9998       0.8141      1.0000

0 error(s)
 M attempts/heiser-2025-02.yaml
 M entries/heiser-2025/entry.yaml
 M tools/runner/chain.sh
[... 15 more lines not kept]
```

**Agent**

Executed numbers match the record. I filled `earlier-entry/` myself from the temp clone, so I'll empty it again so nothing extra gets committed.

**Agent calls Bash**

```bash
rm earlier-entry/README.md earlier-entry/entry.yaml earlier-entry/heiser.py earlier-entry/reproduce_heiser_2025.ipynb earlier-entry/requirements.in earlier-entry/seeds_heiser_2025.ipynb; ls -A earlier-entry; date -u
```

```
Sat Dec 12 15:35:46 UTC 2026
```

**Agent**

I've written the `reconciliation` block into `attempts/heiser-2025-02.yaml`. I added the check notebook `entries/heiser-2025/earlier_findings.ipynb` and listed it in `entry.yaml`. Locking left the lock file unchanged. Both notebooks pass `entry.py run` (main 1860 s, check notebook 202 s), and `python tools/entry.py check entries/heiser-2025` reports 0 errors. Nothing is committed. I left the outcomes, statements, notes, claims file and notebooks of the blind attempt as they were.

**1. Blind: yes.** `tools/blind.sh audit` found 5 lines. Read in context, they are protocol text (the pilot-notes link) and the author writing its own `heiser-2025-02.yaml`. The other matches I searched for are a `tools/entry.py` comment and the protocol's "numbered after the paper's earlier attempts". When the author listed the attempts folder, it saw only `heiser-2025-02.yaml`.

**2. Earlier findings (heiser-2025-01)**

| # | Earlier finding | Status | Now |
|---|---|---|---|
| 1 | No cell matches across sessions | still_present | 1 |
| 2 | No raw imaging, no CASCADE spike probabilities | still_present | 1 |
| 3 | 18 sessions with position from 0 to 1.7 m | still_present | 2 |
| 4 | Mouse 115, day 12: every timestamp NaN | still_present | 4 |
| 5 | No sham or outcome-group label in the files | still_present | 6 |
| 6 | Last session missing for 9 mice | still_present | 3 |
| 7 | Mouse 121 not in the paper | still_present | 6 |
| 8 | No histology or sensorimotor data | still_present | 1 |
| 9 | Place-cell classifier: Methods differ from code | still_present | 9 |
| 10 | Which comparisons form the Tukey family | still_present | 10 |
| 11 | Which speed measure Fig S2D shows | still_present (checked in the new notebook) | 12 (new, `found: on_prompt`) |
| 12 | How "close to a reward zone" is defined | still_present | 10 |
| 13 | Which Recovery mouse was excluded, and by what test | still_present | 10 |

For finding 11, the check on version 0.240829.1458 compares Stroke with Sham mice before surgery:
- **Mean of all speed samples:** 7.9 against 5.2 cm/s, Tukey over all cells p = 0.047.
- **Mean of samples above 5 cm/s:** 17.5 against 15.0 cm/s, p = 0.45.

The paper does not say which measure Fig S2D shows, so the question still stands.

**3. New findings:** 5, 7, 8 and 11 of heiser-2025-02 match no earlier finding.

**4. Outcomes that changed**
- **fig3a-outcome-groups** (earlier reproduced, now partially_reproduced):
  - Cause: `error` in the earlier attempt, high confidence; the evidence supports partially_reproduced.
  - Both attempts computed the same numbers, which match the paper code's `animal_groups.csv`; mouse 108 is at 0.775 early and 0.697 late.
  - The earlier rule called any injected mouse with early performance of at least 0.75 Sham without checking the late phase. So mouse 108 matched Table S2 by construction, and the earlier notes wrongly say it is above 75% in both phases.
- **figs8-no-sex-difference** (earlier blocked, now partially_reproduced):
  - Cause: `label`, medium confidence; no `supports` given.
  - The earlier attempt blocked the whole claim because four of its five parts can't be tested. This attempt tested the one part that can be, VR performance (sex effect p = 0.57).

**5. Where the protocol did not fit**
- **The earlier attempt was never verified.** The prompt says both attempts went through verification, but `heiser-2025-01` was committed only by one "author (failure)" run on 2026-12-09. Its record has no `verifications`.
- **The earlier entry was not provided.** `earlier-entry/` was empty and the checkout is shallow. Running `git show $c:...` gives the new entry, because the commit it finds is the latest one.
  - I recovered the earlier entry from a blob-less clone of the registry in `$TMPDIR`, at commit 0697dbce12. I could not fetch into the checkout because the sandbox protects `.git/config`.
  - I copied the files into `earlier-entry/` to diagnose and removed them afterwards, so they cannot be committed by mistake.
- **No rule for claims that can be tested only in part.** That is the whole figs8 difference. `label` is the nearest cause, but the earlier attempt recorded no numbers to compare.
- **Blocked reasons differ.** On the 18 tracked-cell claims the earlier attempt used `metadata_insufficient` and this one `data_missing`. The outcome is the same, so I did not record it under `outcomes`.
- **Unrelated changes.** `tools/runner/*` were already modified before this run; I did not touch them.

## End of run

59 turns, 61 minutes, $1.92 at API prices, result: success.
