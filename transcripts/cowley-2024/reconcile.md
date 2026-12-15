# cowley-2024 · reconcile · run 48982184834

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; grep -n "Repeat attempts" -A80 docs/protocol.md | head -150
```

```
Sat Dec 12 14:04:50 UTC 2026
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
cat docs/agents/reconcile.md 2>/dev/null | head -200; ls attempts | grep cowley; ls entries/cowley-2024 earlier-entry 2>&1
```

```
You reconcile a repeat attempt in the reproduction registry, checked out in the current directory. Read docs/protocol.md, "Repeat attempts", first. Attempt `{attempt}` on paper `{key}` (data: {dataset}; entry `entries/{entry}`, dataset version {version}) was made blind: its author did not see `{earlier}` (made on version {earlier_version}). Its record is `attempts/{earlier}.yaml`. Its entry is `entries/{earlier_entry}` as it was when that record was last changed: `c=$(git log -1 --format=%H -- attempts/{earlier}.yaml)`, then `git show $c:entries/{earlier_entry}/<file>`. Both have been through their verification rounds. Your job is to say how the two compare, in a `reconciliation` block of `attempts/{attempt}.yaml` (its schema is in `schemas/attempt.schema.json`). Do not change the outcomes, statements or notes that the blind attempt recorded, its claims file or its notebooks.

1. Run `tools/blind.sh audit {folder}`. It prints the lines of this attempt's author transcripts that point at an earlier attempt. Read each in context. Set `blind: true` if the author never saw an earlier attempt's results, else `blind: false` with what it saw under `blind_note`.
2. For each finding of `{earlier}`, in order (`finding` is its number, from 1), decide whether one of `{attempt}`'s findings reports the same problem: the same files, fields or values, not only the same kind. If so, set `status` to `still_present` or `partly_fixed`, and `now` to that finding's number in `{attempt}`. If not, check the earlier finding directly on version {version}, in a new notebook `entries/{entry}/earlier_findings.ipynb` (add it to `entry.yaml`, one short section per finding, each opening with the earlier statement, and lock, check and run the entry). Then:
   - `fixed`, when the check shows the problem is gone;
   - `still_present`, when it is still there: add it to `{attempt}`'s findings with `found: on_prompt` and a statement in the protocol's usual style, and point `now` at it;
   - `not_checked`
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
tools/blind.sh audit cowley-2024
```

```
transcripts/cowley-2024/author-revise-1.md:110:([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
transcripts/cowley-2024/author-revise-2.md:50:9:([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
transcripts/cowley-2024/author.md:52:9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
transcripts/cowley-2024/author.md:498:cd $TMPDIR && git clone -q https://github.com/murthylab/one2one-mapping.git && cd one2one-mapping && git checkout -q 211e49886f74bd954866ded2474cace72187f4a6 && git log -1 --format='%H %cd' && ls -R | head -80 && du -sh .
transcripts/cowley-2024/author.md:3065: "content": "schema_version: 3\nid: cowley-2024-02\ndatasets:\n- archive: dandi\n  id: \"000951\"\n  version: 0.240418.2218\n  doi: 10.48324/dandi.000951/0.240418.2218\n  relation: primary\npaper: doi:10.1038/s41586-024-07451-8\ndate: 2026-12-11\nentry: cowley-2024\nprovenance:\n  kind: agent\n  accountable:\n    name: CatalystNeuro\n  agent:\n    harness: Claude Code\n    model: claude-opus-5-5\n    protocol: pilot-20\n  runner:\n    platform: GitHub Actions\n    url: https://github.com/encorescience/encore-registry/actions/runs/48867644273\ninputs:\n- what: The trained KO, DO and noKO networks (saved_models/<kind>_models/<kind>_model<run>.weights.h5,\n    runs 0 to 9), the output scaling constants of classes/class_model.py, the three simple stimulus\n    sequences and their parameters (stimuli/simple_seqs), and the 361 rotated female patches\n    (data/stripes360deg) with the drawing procedure of classes/class_reconstruct.py.\n  source: https://github.com/murthylab/one2one-mapping at commit 211e49886f74bd954866ded2474cace72187f4a6\noutcomes:\n- claim: methods-courtship-sessions\n  outcome: reproduced\n  notebook: 01_behaviour_and_data.ipynb\n  o
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i cowley docs/pilot-notes.md docs/*.md | head; sed -n 105,112p transcripts/cowley-2024/author-revise-1.md; grep -n "pilot-notes" transcripts/cowley-2024/*.md | head; grep -n -i "cowley-2024-01\|earlier attempt\|attempts/cowley" transcripts/cowley-2024/author*.md | head
```

```
This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:
transcripts/cowley-2024/author-revise-1.md:110:([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
transcripts/cowley-2024/author-revise-2.md:50:9:([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
transcripts/cowley-2024/author.md:52:9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
transcripts/cowley-2024/claims.md:40:9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
transcripts/cowley-2024/author-report.md:1:I've built and run the entry at `entries/cowley-2024`, written the record at `attempts/cowley-2024-02.yaml`, and built the verifier's handover with `tools/entry.py handover`. `tools/entry.py check` reports 0 errors, and all four notebooks pass in a clean run (about 67 min in total). I checked every conclusion against the executed outputs. I did not come across any earlier attempt.
transcripts/cowley-2024/author-revise-1.md:128:cat attempts/cowley-2024-02.yaml; cat entries/cowley-2024/entry.yaml; wc -l entries/cowley-2024/cowley.py; ls executed/cowley-2024
transcripts/cowley-2024/author-revise-1.md:1615:p="attempts/cowley-2024-02.yaml"; R=yaml.safe_load(open(p))
transcripts/cowley-2024/author-revise-2.md:98:ls att
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 96,106p transcripts/cowley-2024/author-revise-2.md; ls transcripts/cowley-2024/
```

````
```bash
ls attempts | grep cowley; wc -l attempts/cowley-2024-02.yaml; cat entries/cowley-2024/README.md; cat questions/cowley-2024.yaml
```

```
cowley-2024-02.yaml
693 attempts/cowley-2024-02.yaml
# Cowley, Calhoun, Rangarajan, Ireland, Turner, Pillow & Murthy (2024) from dandiset 000951

Tests the findings of [Cowley et al. (2024)](https://doi.org/10.1038/s41586-024-07451-8) that can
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
[... 4 more lines not kept]
````

**Agent calls Bash**

```bash
cat attempts/cowley-2024-01.yaml
```

```
schema_version: 3
id: cowley-2024-01
datasets:
- archive: dandi
  id: "000951"
  version: 0.240418.2218
  doi: 10.48324/dandi.000951/0.240418.2218
  relation: primary
paper: doi:10.1038/s41586-024-07451-8
date: 2026-12-09
entry: cowley-2024
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-5
    protocol: pilot-20
  runner:
[... 400 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml
r=yaml.safe_load(open('attempts/cowley-2024-02.yaml'))
print([k for k in r])
for o in r['outcomes']: print(o['claim'], o['outcome'], o.get('measured'))
for i,f in enumerate(r['findings'],1): print(i, f.get('kind'), f.get('severity'), f.get('output'), f['statement'][:300])
E
python - <<'E'
import yaml
r=yaml.safe_load(open('attempts/cowley-2024-01.yaml'))
for o in r['outcomes']: print(o['claim'], o['outcome'])
E
```

```
['schema_version', 'id', 'datasets', 'paper', 'date', 'entry', 'provenance', 'inputs', 'outcomes', 'findings', 'verifications']
methods-courtship-sessions reproduced [459, 75]
methods-courtship-frames not_reproduced [78.2, 59.4, 81.7]
fig1e-distance-changes partially_reproduced None
extfig1c-distance-values not_reproduced [1.051, -1.819]
extfig1c-blind-larger blocked None
fig1e-sine-proportion partially_reproduced None
extfig1f-lc10a-lc9-less-song reproduced None
extfig1b-female-in-front reproduced None
extfig1g-control-years reproduced None
fig1f-behaviour-prediction not_reproduced [0.431, 0.159, 0.094]
fig1gh-mean-change-prediction reproduced None
extfig4d-ko-beats-do-nok-means partially_reproduced None
extfig3d-ko-vs-do-nok-runs reproduced [8, 4]
methods-imaging-flies blocked None
extfig8a-reliable-combinations blocked None
fig2-artificial-responses blocked None
fig2e-noise-corrected-r2 blocked None
fig2e-ko-beats-other-networks blocked None
extfig8b-all-runs blocked None
[... 59 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml
r=yaml.safe_load(open('attempts/cowley-2024-02.yaml'))
for i,f in enumerate(r['findings'],1): print(i, yaml.safe_dump(f, width=120))
print(yaml.safe_dump(r['verifications'],width=120)[:3000])
E
grep -n "reconciliation" -A80 schemas/attempt.schema.json | head -150
```

```
1 about: data
kind: other
notebook: 01_behaviour_and_data.ipynb
output: finding-empty-files
severity: minor
statement: 459 of the 1,413 assets are NWB files named sub-X_ses-(-...--).nwb, all 187,360 bytes, one beside each courtship
  file. They hold subject and session metadata only (session description "Processed SLEAP pose data") and no acquisition or
  processing data.

2 kind: metadata_insufficient
notebook: 01_behaviour_and_data.ipynb
output: finding-imaging-unlabelled
severity: major
statement: The 36 two-photon imaging files do not say which LC type was imaged (no genotype; the subject description is one
  text, the same in all 36 files), and hold no record of when each stimulus was shown; the 32 stimulus image series in each
  file are templates that all start at time 0 at 30 Hz, with no timestamps or intervals, and the dF/F trace is split into
  108 to 173 segments without labels. The dF/F is sampled at 30 Hz, where the paper imaged at 50 Hz. Subject ids are recording
  dates (27 for 36 files, where the paper reports 25 flies), and the single ROI mask covers the whole 256 x 256 frame in place
  of the hand-drawn glomerulus ROI. No imaging claim can be tested.

[... 172 more lines not kept]
```

**Agent calls Bash**

```bash
c=$(git log -1 --format=%H -- attempts/cowley-2024-01.yaml); echo $c; git show --stat $c | head; git ls-tree -r --name-only $c entries/cowley-2024; ls -la earlier-entry
```

```
1d42eec9df6420042f1a50cf2f9f2d94796244dd
commit 1d42eec9df6420042f1a50cf2f9f2d94796244dd
Author: github-actions[bot] <github-actions[bot]@users.noreply.github.com>
Date:   Sat Dec 12 13:52:43 2026 +0000

    Agent run on cowley-2024: author-revise-2 (success)
    
    Run: https://github.com/encorescience/encore-registry/actions/runs/48962073099
    
    Account: verified

entries/cowley-2024/01_behaviour_and_data.ipynb
entries/cowley-2024/02_networks_on_courtship.ipynb
entries/cowley-2024/03_networks_on_simple_stimuli.ipynb
entries/cowley-2024/04_knockout_simulations.ipynb
entries/cowley-2024/README.md
entries/cowley-2024/cowley.py
entries/cowley-2024/entry.yaml
entries/cowley-2024/requirements.in
entries/cowley-2024/requirements.lock.txt
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
git log --format='%H %ad %s' --date=iso -- attempts/cowley-2024-01.yaml | head -20; git log --format='%H %s' -- entries/cowley-2024/reproduce_cowley_2024.ipynb | head
```

```
1d42eec9df6420042f1a50cf2f9f2d94796244dd 2026-12-12 13:52:43 +0000 Agent run on cowley-2024: author-revise-2 (success)
```

**Agent calls Bash**

```bash
git rev-parse --is-shallow-repository; git rev-list --count HEAD; git branch -a | head; git log --all --oneline -- entries/cowley-2024/reproduce_cowley_2024.ipynb | head
```

```
true
1
* attempt/cowley-2024
  main
  remotes/origin/attempt/cowley-2024
  remotes/origin/main
```

**Agent calls Bash**

```bash
git ls-tree -r --name-only origin/main entries/cowley-2024 | head; git log -1 --format='%H %ad' origin/main -- attempts/cowley-2024-01.yaml
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
git log -3 --oneline origin/main; timeout 120 git fetch --deepen=50 origin attempt/cowley-2024 2>&1 | tail -3; git log --format='%h %ad %s' --date=iso -- attempts/cowley-2024-01.yaml | head
```

```
036fa84 Merge pull request #1203 from encorescience/attempt/tanmy-2026
From https://github.com/encorescience/encore-registry
 * branch              attempt/cowley-2024 -> FETCH_HEAD
1393a3c7 2026-12-09 14:00:43 +0000 Agent run on cowley-2024: author (failure)
```

**Agent calls Bash**

```bash
timeout 300 git fetch --unshallow origin attempt/cowley-2024 2>&1 | tail -2; git log --format='%h %ad %s' --date=iso -- attempts/cowley-2024-01.yaml | head; c=$(git log -1 --format=%H -- attempts/cowley-2024-01.yaml); git ls-tree -r --name-only $c entries/cowley-2024
```

```
From https://github.com/encorescience/encore-registry
 * branch              attempt/cowley-2024 -> FETCH_HEAD
1393a3c7 2026-12-09 14:00:43 +0000 Agent run on cowley-2024: author (failure)
entries/cowley-2024/README.md
entries/cowley-2024/cowley.py
entries/cowley-2024/entry.yaml
entries/cowley-2024/network_courtship.ipynb
entries/cowley-2024/network_runs.ipynb
entries/cowley-2024/network_simple.ipynb
entries/cowley-2024/reproduce_cowley_2024.ipynb
entries/cowley-2024/requirements.in
entries/cowley-2024/requirements.lock.txt
```

**Agent calls Bash**

```bash
c=1393a3c7; for f in $(git ls-tree -r --name-only $c entries/cowley-2024); do git show $c:$f > earlier-entry/$(basename $f); done; ls -la earlier-entry; git status --short | head; python -c "import yaml;print(list(yaml.safe_load(open('attempts/cowley-2024-01.yaml'))))"
```

```
total 408
drwxr-xr-x  2 runner runner   4096 Dec 12 14:05 .
drwxr-xr-x 21 runner runner   4096 Dec 12 14:05 ..
-rw-r--r--  1 runner runner   3812 Dec 12 14:05 README.md
-rw-r--r--  1 runner runner  23539 Dec 12 14:05 cowley.py
-rw-r--r--  1 runner runner   1264 Dec 12 14:05 entry.yaml
-rw-r--r--  1 runner runner  27304 Dec 12 14:05 network_courtship.ipynb
-rw-r--r--  1 runner runner  12664 Dec 12 14:05 network_runs.ipynb
-rw-r--r--  1 runner runner  40409 Dec 12 14:05 network_simple.ipynb
-rw-r--r--  1 runner runner  33710 Dec 12 14:05 reproduce_cowley_2024.ipynb
-rw-r--r--  1 runner runner     90 Dec 12 14:05 requirements.in
-rw-r--r--  1 runner runner 249663 Dec 12 14:05 requirements.lock.txt
 M tools/runner/chain.sh
 M tools/runner/describe.py
 M tools/runner/run_requests.py
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
ls executed/ 2>&1 | head; ls executed/cowley-2024* 2>&1; cat entries/cowley-2024/entry.yaml; cat earlier-entry/entry.yaml; sed -n 1,80p docs/entries.md 2>/dev/null | head -5; python tools/entry.py --help 2>&1 | head -30
```

```
ls: cannot access 'executed/': No such file or directory
ls: cannot access 'executed/cowley-2024*': No such file or directory
schema_version: 1
name: cowley-2024
type: reproduction
title: Courtship behaviour and the 1-to-1 network of Cowley et al. (2024) on dandiset 000951
description: Tests the findings of Cowley, Calhoun, Rangarajan, Ireland, Turner, Pillow and Murthy
  (2024) on dandiset 000951, which holds the courtship tracking, song and reconstructed visual
  input of 459 male-female pairs (23 silenced LC types and control) and 36 two-photon imaging
  sessions. It tests the behavioural effects of silencing, the released knockout-trained networks
  on the dataset's reconstructed visual input and on the paper's simple stimulus sequences, and
  checks the files against their description. The imaging files carry no LC type and no stimulus
  onsets, so the neural claims are blocked.
license: Apache-2.0
python: "3.13"
notebooks:
- path: 01_behaviour_and_data.ipynb
  title: Courtship behaviour and the dataset's contents
  runtime_minutes: 6
- path: 02_networks_on_courtship.ipynb
[... 75 more lines not kept]
```

**Agent calls Bash**

```bash
ls claims/ | grep cowley; python - <<'E'
import yaml,glob
f=[p for p in glob.glob('claims/cowley-2024*')][0]
c=yaml.safe_load(open(f))
print(list(c))
ids=['fig1e-distance-changes','fig1e-sine-proportion','extfig3d-ko-vs-do-nok-runs','fig4-single-inactivation-small','fig4bc-clip-contributors','extfig2-simulation-recovery']
for cl in c['claims']:
    if cl['id'] in ids: print(yaml.safe_dump(cl,width=120))
for k in c:
    if k not in ('claims',): print(k, yaml.safe_dump(c[k],width=120)[:6000])
E
```

```
cowley-2024.yaml
['schema_version', 'paper', 'claims', 'checks']
criterion: Per session, the mean over all frames of the thorax-to-thorax distance (Extended Data Figure 1c, "averaged across
  the entire session"; thorax as in the Methods' courtship-frame criterion; the head-to-head distance is a variant). Each
  LC type against the 75 control sessions by a two-sided non-paired permutation test with 1,000 runs (statistic per shared
  detail T), Benjamini-Hochberg at alpha 0.05 over the 23 LC types. Reproduced when LC10a and LC9 are significantly above
  control and LC6 and LC26 significantly below; partially reproduced when three of the four are significant in the stated
  direction and the fourth has the stated sign. The list of other significant types is reported.
id: fig1e-distance-changes
quote: we found that silencing LC10a neurons resulted in failures to initiate chasing, as male-to-female distances remained
  large over time ... we found similar results with silencing LC9 ... silencing LC6 and LC26 neurons resulted in stronger
  and more persistent chasing, as male-to-female distances remained small over time
source: Results, A deep network model of vision to behaviour, paragraph 3; Figure 1e (top) and Extended Data Figure 1c
statement: Silencing LC10a or LC9 increases the session-averaged male-to-female distance (failures to initiate chasing), while
  silencing LC6 or LC26 decreases it (stronger, more persistent chasing).
statistics:
- corrected: Benjamini-Hochberg false discovery rate
  n: more than 12 sessions per LC type
  p: 0.05
  p_relation: <
[... 138 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "shared detail\|shared_details\|^  T\b\|detail T" claims/cowley-2024.yaml | head; grep -n "Readings\|readings" docs/protocol.md | head -30
```

```
134:    Courtship frames as in shared detail C, on the 30 Hz tracks. The share is pooled frames over
160:    two-sided non-paired permutation test with 1,000 runs (statistic per shared detail T),
236:    control by a two-sided permutation test (1,000 runs, statistic per shared detail T),
292:    dates. Two-sided permutation test (1,000 runs, statistic per shared detail T), uncorrected as
319:    most recent frames at 30 Hz, courtship frames per shared detail C, the network of shared
320:    detail R and frames per shared detail S. Outputs as in Methods, Courtship experiments (forward
346:    Figure 4a). Frames per shared detail S, network per R. Pearson correlation across the 23 types
396:    (shared detail S), the KO model with the type's unit knocked out, DO and noKO with none.
642:    test frames, reading a, per shared detail S; all control courtship frames, reading b), the folds
757:    control courtship frames (shared details C and S; the paper's draw is not published). Per unit,
116:     readings the paper's text plausibly allows, before the analysis. The
130:     is chosen), the criterion names the readings the paper's text allows,
141:     several readings does not apply: absence is judged on the paper's test
328:     change the outcome, run every reading, as for the readings a criterion
330:   - When the readings give different outcomes, or the paper does not settle
343:     notes (what is open, the passages that bear on it, how the readings
542:  order. When several readings match, record the first reading the criterion
```

**Agent calls Bash**

```bash
sed -n 110,145p docs/protocol.md; sed -n 320,350p docs/protocol.md; sed -n 535,550p docs/protocol.md; grep -n "Shared detail T\|^  *T[.:)]\|(T)" -i claims/cowley-2024.yaml paper/cowley-2024* 2>/dev/null | head; ls claims | head -3; grep -rn "detail T" claims/ docs/ --include=*.md | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1,60p claims/cowley-2024.yaml | cut -c1-200; grep -n "^ *[A-Z]\. \|^  - [A-Z]:\|  [A-Z]: " claims/cowley-2024.yaml | head
```

```
# Claims for Cowley, Calhoun, Rangarajan, Ireland, Turner, Pillow & Murthy (2024), Nature,
# "Mapping model units to visual neurons reveals population code for social behaviour",
# doi:10.1038/s41586-024-07451-8, on dandiset 000951 ("Dataset for Mapping model units to visual
# neurons reveals population code for social behavior"; behavioural and cell population imaging
# data of Drosophila melanogaster).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-09,
# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The version of record, as the open access JATS text from Europe PMC (PMC11136655):
# main text, Methods, the legends of Figures 1 to 5 and of Extended Data Figures 1 to 12, data and
# code availability. The supplement read is the Supplementary Tables PDF (41586_2024_7451_MOESM1_ESM;
# genetic lines of the silencing and imaging experiments). The figures themselves are not under
# paper/ (no PDF of the article), so no value below is read from a figure: values shown only in a
# figure (the R2 of Figure 1f, the correlations of Figure 1g,h and Extended Data Figure 4) have no
# expected number. The reference list is not in the text read; references cited by number (for
# example ref. 59 for the noise-corrected R2) are named by number.
#
# Code read. github.com/murthylab/one2one-mapping at commit 211e49886f74bd954866ded2474cace72187f4a6
# (2025-01-10), linked in Code availability. It holds the trained weights of the 10 knockout (KO),
# 10 dropout (DO) and 10 no-knockout (noKO) networks (saved_models/, Keras), the network class
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^# *T\b\|# T\.\|(T)\|Shared details\|# [A-Z]\. \|^# [A-Z] " claims/cowley-2024.yaml | head -20
```

```
67:#   T. The test statistic of the permutation tests is not named. Readings: (a) difference of means
```

**Agent calls Bash**

```bash
sed -n 60,100p claims/cowley-2024.yaml
```

```
# usually 3 to 4 rounds, 9 or more repeats per sequence per fly. Measured variable: dF/F0 of a hand
# drawn glomerulus ROI with a far, unresponsive baseline ROI. (4) The FlyWire connectome, public
# release 630 (codex.flywire.ai), for Figure 5b,c. (5) The trained networks, from the code above.
#
# Shared methods and open details. Statistics are permutation tests with 1,000 runs, two-sided
# and non-paired unless stated, P < 0.001 the floor (Methods, Statistical analysis). Shared open
# details, cited by letter in the criteria:
#   T. The test statistic of the permutation tests is not named. Readings: (a) difference of means
#      (the legends show means); (b) difference of medians. Same for paired tests (mean of paired
#      differences).
#   S. The released networks were trained on all courtship frames outside a random test set (3-s
#      windows, 15 min per LC type and control) and a control validation set; the split is not
#      published. Readings for any "held-out" evaluation: (a) the released KO_model0 (and DO/noKO
#      models) on 3-s windows drawn from courtship frames as the Methods describe, knowing most were
#      training frames for these weights; (b) networks retrained as the Methods describe on a new
#      split, evaluated on that split's test set. The notes say which was run.
#   C. Courtship frames (Methods, Courtship experiments). A frame counts when, in the 20-s window
#      centred on it, any one holds: mean thorax-to-thorax distance below 5 mm; song (any of sine,
#      Pfast, Pslow) in more than 0.1 of frames; mean angle of the female from the male's heading,
#      taken at the male's head, no more than 45 degrees; mean speed of the male towards the female
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "def \|seed\|rng" earlier-entry/cowley.py | head -80; echo ----; grep -n "def \|seed\|rng" entries/cowley-2024/cowley.py | head -120
```

```
70:def assets() -> list[dict]:
79:def genotype(path: str) -> str:
84:def open_nwb(url: str) -> h5py.File:
90:def _window_mean(x: np.ndarray, w: int = WINDOW) -> np.ndarray:
101:def female_angle(mh, mb, fb) -> np.ndarray:
115:def load_session(asset: dict) -> dict:
181:def load_sessions(asset_list: list[dict], workers: int = 4) -> list[dict]:
191:def session_measures(s: dict) -> dict:
214:def perm_test(x, y, rng, n=1000, stat="mean"):
223:        p = rng.permutation(z)
229:def paired_perm_test(d, rng, n=1000, one_sided=True):
233:    flips = rng.choice([-1.0, 1.0], size=(n, len(d)))
239:def bh(p, alpha=0.05):
254:def fetch(path: str) -> bytes:
260:def _bn(x, w, eps=1e-3):
271:    def __init__(self, kind: str, run: int):
278:        def w(name, sub=False):
306:    def embed(self, frames: np.ndarray, batch: int = 1024) -> np.ndarray:
314:    def units(self, emb: np.ndarray, idx: np.ndarray) -> np.ndarray:
320:    def units_static(self, emb: np.ndarray) -> np.ndarray:
[... 70 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 214,253p earlier-entry/cowley.py; echo ----; sed -n 228,268p entries/cowley-2024/cowley.py
```

```
def perm_test(x, y, rng, n=1000, stat="mean"):
    """Two-sided non-paired permutation test of x against y; returns (difference, p)."""
    f = np.mean if stat == "mean" else np.median
    x, y = np.asarray(x, float), np.asarray(y, float)
    x, y = x[~np.isnan(x)], y[~np.isnan(y)]
    obs = f(x) - f(y)
    z = np.concatenate([x, y])
    k = 0
    for _ in range(n):
        p = rng.permutation(z)
        if abs(f(p[:len(x)]) - f(p[len(x):])) >= abs(obs) - 1e-12:
            k += 1
    return obs, (k + 1) / (n + 1)


def paired_perm_test(d, rng, n=1000, one_sided=True):
    """Paired permutation (sign-flip) test of the mean of differences d (> 0 for one-sided)."""
    d = np.asarray(d, float)
    obs = d.mean()
    flips = rng.choice([-1.0, 1.0], size=(n, len(d)))
[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml
r=yaml.safe_load(open('attempts/cowley-2024-02.yaml'))
for o in r['outcomes']:
    if o['claim'] in ('extfig2-simulation-recovery','fig4bc-clip-contributors','fig4-single-inactivation-small','extfig3d-ko-vs-do-nok-runs'): print(yaml.safe_dump(o,width=120))
for v in r['verifications']:
    for x in v['results']:
        if x['claim'] in ('extfig2-simulation-recovery','fig4bc-clip-contributors','fig4-single-inactivation-small','extfig3d-ko-vs-do-nok-runs'): print(v['date'], yaml.safe_dump(x,width=120))
E
```

```
claim: extfig3d-ko-vs-do-nok-runs
deviations:
- The legend does not say whether "outperformed" means significant; the claims file names both readings and the claim matches
  under reading b only.
- Test frames as in fig1f-behaviour-prediction.
measured:
- 8
- 4
notebook: 02_networks_on_courtship.ipynb
notes: Under reading b (higher mean forward R2 over the 23 types) KO is above DO in 8 of 10 runs and above noKO in 4 of 10,
  both within one run of 8 and 5. Under reading a (significant paired one-sided permutation test per run) the counts are 5
  and 1. The counts are the same under all five seeds. Mean forward R2 per run is 0.411 to 0.447 for KO, 0.415 to 0.436 for
  DO and 0.422 to 0.439 for noKO.
outcome: reproduced
output: claim:extfig3d-ko-vs-do-nok-runs

claim: fig4-single-inactivation-small
deviations:
- Control test frames as in fig1f-behaviour-prediction; inactivation to the mean over these frames.
notebook: 02_networks_on_courtship.ipynb
[... 81 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/cells.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
pat=sys.argv[2] if len(sys.argv)>2 else None
for i,c in enumerate(nb['cells']):
    tags=c.get('metadata',{}).get('tags',[])
    src=''.join(c['source'])
    if pat is None or any(pat in t for t in tags) or (pat.startswith('~') and pat[1:] in src):
        print(f'=== cell {i} [{c["cell_type"]}] tags={tags}'); print(src)
E
python $TMPDIR/cells.py earlier-entry/network_simple.ipynb extfig2; grep -n "extfig2\|def sim\|def train" earlier-entry/cowley.py | head
```

```
=== cell 26 [code] tags=['claim:extfig2-simulation-recovery']
def glorot(rng, a, b):
    lim = np.sqrt(6 / (a + b)); return rng.uniform(-lim, lim, (a, b))

class Lin:
    def __init__(self, rng, nin, nh):
        self.p = [glorot(rng, nin, nh), np.zeros(nh), glorot(rng, nh, 1), np.zeros(1)]
        self.m = [np.zeros_like(q) for q in self.p]; self.v = [np.zeros_like(q) for q in self.p]; self.t = 0
    def hidden(self, X):
        return X @ self.p[0] + self.p[1]
    def out(self, X, mask):
        return ((self.hidden(X) * mask) @ self.p[2] + self.p[3])[:, 0]
    def step(self, X, mask, y, lr=1e-2, b1=0.9, b2=0.999, eps=1e-7):
        h = self.hidden(X); hm = h * mask; yhat = (hm @ self.p[2] + self.p[3])[:, 0]
        g = 2 * (yhat - y)[:, None] / len(y)
        grads = [X.T @ ((g @ self.p[2].T) * mask), ((g @ self.p[2].T) * mask).sum(0), hm.T @ g, g.sum(0)]
        self.t += 1
        for i, gr in enumerate(grads):
            self.m[i] = b1 * self.m[i] + (1 - b1) * gr; self.v[i] = b2 * self.v[i] + (1 - b2) * gr ** 2
            mh = self.m[i] / (1 - b1 ** self.t); vh = self.v[i] / (1 - b2 ** self.t)
[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
python $TMPDIR/cells.py entries/cowley-2024/04_knockout_simulations.ipynb | head -250
```

```
=== cell 0 [markdown] tags=[]
# Cowley et al. (2024): the knockout-training simulations of Extended Data Figure 2

Paper: doi:10.1038/s41586-024-07451-8. Claims: `claims/cowley-2024.yaml`, claim extfig2-simulation-recovery (`data: elsewhere`). The simulations are the paper's own scripts, `code/extfig2_KO_simulations/script_linearnetwork_samebottleneck.py` (8 hidden units, all silenced) and `script_linearnetwork_diffbottleneck.py` (16 hidden units, the first 8 silenced), from github.com/murthylab/one2one-mapping at commit 211e49886f74bd954866ded2474cace72187f4a6. They use no data from dandiset 000951 (DANDI:000951 version 0.240418.2218, the dataset of this entry).

Each script is run as published except for its random seed (`seed_index = 314159` in the script), which is replaced by the claim's seed plus 1000 k for k = 0 to 9 (the criterion asks for 10 seeds); the script's own seed is run as a variant. The scripts' printed progress is discarded; their result lists (`R2s_behavior_KO`, `R2s_behavior_noKO`, `R2s_neural_KO`, `R2s_neural_noKO`) are read.

| claim | status |
|---|---|
| extfig2-simulation-recovery | tested |
=== cell 1 [code] tags=[]
import os, io, zlib, contextlib, time
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"
import matplotlib
matplotlib.use("Agg")
import numpy as np
import pandas as pd
import cowley as c

PAPER = "cowley-2024"
[... 53 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 269,285p entries/cowley-2024/cowley.py; cd $TMPDIR && for f in script_linearnetwork_diffbottleneck.py script_linearnetwork_samebottleneck.py; do curl -sfL https://raw.githubusercontent.com/murthylab/one2one-mapping/211e49886f74bd954866ded2474cace72187f4a6/code/extfig2_KO_simulations/$f -o $f; wc -l $f; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && grep -v "^\s*#" script_linearnetwork_diffbottleneck.py | grep -v "^\s*$" | grep -v "plt\.\|ax\.\|axes\[" | head -230
```

```
"""script_linearnetwork_diffbottleneck.ipynb
Automatically generated by Colab.
Original file is located at
    https://colab.research.google.com/drive/15ek-TkpNbt_UcgvOihWCPfIPUttm3K8s
**Two-layer linear network, different bottleneck**
Please see "script_linearnetwork_samebottleneck" for a simple case of knockout training with helpful documentation.
Here, we are interested to see how knockout training performs when our KO network's bottleneck has fewer hidden units than those of the ground truth model's bottleneck. This is likely the case for the fruit fly visual system, where we cannot silence all possible cell types between the optic lobe and the central brain.
Our prediction is that having extra hidden units in the ground truth model's bottleneck will not interfere too strongly with the KO network's ability to identify the behavioral contributions and responses of the inactivated hidden units. The KO network will fail to identify the hidden units that were not inactivated (e.g., the extra hidden units).
This simulation follows that in Extended Data Figure 2d-e in our paper "Mapping model units to visual neurons reveals population code for social behaviour.", Cowley, B.R., Calhoun, A.J., Rangarajan, N., Ireland, E., Turner, M.H., Pillow, J.W. and Murthy, M., 2024. *Nature*, pp.1-9.
"""
import numpy as np
import tensorflow as tf
from keras import backend as K
from keras import utils
from keras.models import Model
from keras import layers
from keras.layers import Activation, BatchNormalization, Dense, Flatten, Input, Multiply
from keras.optimizers import Adam
import matplotlib.pyplot as plt
def initialize_network(num_input_variables=48, num_hidden_units=8):
[... 172 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && grep -n "num_epochs\|seed\|for iunit\|range(num\|shuffle\|clear_session\|initialize_network(" script_linearnetwork_samebottleneck.py | head -40
```

```
49:def initialize_network(num_input_variables=48, num_hidden_units=8):
166:seed_index = 314159
167:utils.set_random_seed(seed_index)
174:model_ground_truth = initialize_network(num_input_variables, num_hidden_units)
181:for iunit in range(num_hidden_units+1):  # +1 for control
191:for iunit in range(num_hidden_units+1):
226:K.clear_session()  # clears space (including ground truth model)
227:utils.set_random_seed(seed_index)
228:model_KO = initialize_network(num_input_variables, num_hidden_units)
230:num_epochs = 15
231:for iepoch in range(num_epochs): # number of passes through entire dataset
232:  for iunit in range(num_hidden_units+1): # +1 for control
262:for iunit in range(num_hidden_units+1):
285:for iunit in range(num_hidden_units):
308:K.clear_session()  # clears space (including ground truth model)
309:utils.set_random_seed(seed_index)
310:model_noKO = initialize_network(num_input_variables, num_hidden_units)
312:num_epochs = 15
313:for iepoch in range(num_epochs): # number of passes through entire dataset
314:  for iunit in range(num_hidden_units+1): # +1 for control
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
ls -a entries/cowley-2024/ ~/.cache 2>/dev/null | head -30; grep -i "^tensorflow\|^keras" entries/cowley-2024/requirements.lock.txt; which python; python -c "import tensorflow" 2>&1 | tail -1; ls /tmp/claude* $TMPDIR 2>/dev/null | head
```

```
entries/cowley-2024/:
.
..
01_behaviour_and_data.ipynb
02_networks_on_courtship.ipynb
03_networks_on_simple_stimuli.ipynb
04_knockout_simulations.ipynb
README.md
cowley.py
entry.yaml
requirements.in
requirements.lock.txt
keras==3.16.0 \
tensorflow-cpu==2.20.0 \
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
ModuleNotFoundError: No module named 'tensorflow'
/tmp/claude-http-24211b8b8931ed44.sock

/tmp/claude-1001:
-home-runner-work--temp
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; python tools/entry.py --help 2>&1 | sed -n 30,90p; grep -n "notebook\b\|--only\|argv\|add_argument" tools/entry.py | head -40
```

```
Sat Dec 12 14:07:14 UTC 2026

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

Requires `uv` on PATH, and `pyyaml`, `jsonschema` and `nbformat` to run this
script itself. The entry's own dependencies come only from its lock file.
[... 59 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q -p 3.13 env && VIRTUAL_ENV=$TMPDIR/env uv pip install -q -r entries/cowley-2024/requirements.lock.txt 2>&1 | tail -3; ls env/bin | head -40 | tr '\n' ' '
```

```
activate activate.bat activate.csh activate.fish activate.nu activate.ps1 activate.xsh activate_this.py deactivate.bat debugpy debugpy-adapter f2py fonttools idna import_pb_to_tensorboard ipython ipython3 jupyter jupyter-kernel jupyter-kernelspec jupyter-migrate jupyter-run jupyter-troubleshoot markdown-it markdown_py normalizer numpy-config pydoc.bat pyftmerge pyftsubset pygmentize python python3 python3.13 saved_model_cli tensorboard tf_upgrade_v2 tflite_convert toco ttx
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && TF_CPP_MIN_LOG_LEVEL=3 env/bin/python - <<'E' 2>&1 | grep -v Warning | tail -5
import numpy as np
from keras import utils, backend as K
from keras.models import Model
from keras.layers import Dense, Input, Multiply
def init(n_in=48, nh=16):
    x=Input((n_in,)); m=Input((nh,)); h=Dense(nh,name='bottleneck')(x); h=Multiply()([h,m]); y=Dense(1,name='output')(h)
    return Model([x,m],y)
utils.set_random_seed(314159); gt=init()
np.random.standard_normal((17000,48))
K.clear_session(); utils.set_random_seed(314159); ko=init()
print("bottleneck weights identical:", np.allclose(gt.get_layer('bottleneck').get_weights()[0], ko.get_layer('bottleneck').get_weights()[0]))
print("output weights identical:", np.allclose(gt.get_layer('output').get_weights()[0], ko.get_layer('output').get_weights()[0]))
E
```

```
bottleneck weights identical: True
output weights identical: True
Shell cwd was reset to
```

**Agent calls Bash**

```bash
python $TMPDIR/cells.py earlier-entry/network_runs.ipynb | head -150
```

```
=== cell 0 [markdown] tags=[]
# Cowley et al. (2024): ten training runs of KO, DO and noKO networks on the dataset's courtship frames

**Paper.** Cowley et al. (2024), *Nature*, [doi:10.1038/s41586-024-07451-8](https://doi.org/10.1038/s41586-024-07451-8);
claims in `claims/cowley-2024.yaml`. **Dandiset.** [DANDI:000951](https://dandiarchive.org/dandiset/000951/0.240418.2218),
version 0.240418.2218 (see `reproduce_cowley_2024.ipynb`). **Outside input.** The 30 saved networks of
github.com/murthylab/one2one-mapping at commit 211e49886f74bd954866ded2474cace72187f4a6.

To fit the time limit, the test frames here are 30 random 3-s windows (90 s) per LC type and control,
drawn as in `network_courtship.ipynb` (courtship frames, reading a of shared detail C; shared detail S,
reading a) with the generator of claim `extfig4d-ko-beats-do-nok-means`; the paper's test sets are 15 min
per type. The same notebook draws five further test sets of the same size with the generator of
`fig1f-behaviour-prediction` and that seed plus 1000 to 4000, to show how the R2 values of that claim
depend on the draw.

| Claim | Here |
|---|---|
| extfig4d-ko-beats-do-nok-means | tested on 90 s per type |
| extfig3d-ko-vs-do-nok-runs | tested on 90 s per type |
| fig1f-behaviour-prediction | seed dependence only (main test in `network_courtship.ipynb`) |
[... 130 more lines not kept]
```

**Agent calls Bash**

```bash
python $TMPDIR/cells.py entries/cowley-2024/02_networks_on_courtship.ipynb claim:extfig3d; python $TMPDIR/cells.py entries/cowley-2024/02_networks_on_courtship.ipynb claim:fig4; python $TMPDIR/cells.py entries/cowley-2024/02_networks_on_courtship.ipynb ~def clip
```

```
=== cell 16 [code] tags=['claim:extfig3d-ko-vs-do-nok-runs']
R = {k: np.array([fwd_r2[k, r] for r in range(10)]) for k in ("KO", "DO", "noKO")}
for k in R:
    print(k, "mean forward R2 over the 23 types, per run:", R[k].mean(1).round(3))
for s0 in (0, 1000, 2000, 3000, 4000):
    rng = np.random.default_rng(seed("extfig3d-ko-vs-do-nok-runs") + s0)
    out = {}
    for other in ("DO", "noKO"):
        sig = [c.paired_perm_test(R["KO"][r], R[other][r], rng)[1] < 0.05 for r in range(10)]
        higher = [R["KO"][r].mean() > R[other][r].mean() for r in range(10)]
        out[other] = dict(significant=int(sum(sig)), higher_mean=int(sum(higher)))
    print("seed +%d" % s0, out, "| expected DO 8 +- 1, noKO 5 +- 1")
=== cell 26 [code] tags=['claim:fig4-single-inactivation-small']
single = np.array([(p_none - perf(inactivate([k]))) / (p_none - p_all) for k in range(23)])
S1 = pd.DataFrame(single, index=c.LC_TYPES, columns=c.OUTPUTS)
print(S1.round(3).to_string())
print("unit-output pairs below 0.30:", int((S1.values < 0.30).sum()), "of 138; largest", round(float(S1.values.max()), 3),
      "at", S1.stack().idxmax())
print("inactivating all units lowers performance for every output:", bool((p_all < p_none).all()))
=== cell 28 [code] tags=['claim:fig4bc-clip-contributors']
[... 276 more lines not kept]
```

**Agent**

Now the earlier attempt's fig4 and CLIP cells.

**Agent calls Bash**

```bash
python $TMPDIR/cells.py earlier-entry/network_courtship.ipynb claim:fig4; python $TMPDIR/cells.py earlier-entry/network_courtship.ipynb ~def perf; python $TMPDIR/cells.py earlier-entry/network_courtship.ipynb sanity | head -60
```

```
=== cell 12 [code] tags=['claim:fig4-single-inactivation-small']
Uc = U[G == c.CONTROL]; Yc = Y[0][G == c.CONTROL]
means = Uc.mean(0)

def perf(lc):
    o = c.unz(net.decide(lc))
    return np.array([c.r2(Yc[:, j], o[:, j]) for j in range(3)] + [c.bce_perf(Yc[:, j], o[:, j]) for j in range(3, 6)])

def inact(units):
    x = Uc.copy(); x[:, list(units)] = means[list(units)]; return x

p_none = perf(Uc); p_all = perf(inact(range(23)))
print("Performance with no inactivation:", dict(zip(c.OUTPUTS, np.round(p_none, 4))))
print("With all 23 inactivated:         ", dict(zip(c.OUTPUTS, np.round(p_all, 4))))
print("All inactivated drops each output:", bool((p_all < p_none).all()))
single = np.array([perf(inact([k])) for k in range(23)])
norm = (p_none - single) / (p_none - p_all)
N1 = pd.DataFrame(norm, index=c.LC_TYPES, columns=c.OUTPUTS)
print("\nNormalized change, single unit inactivated (none minus K over none minus all):")
print(N1.round(3).to_string())
[... 228 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,66p entries/cowley-2024/cowley.py; sed -n 470,600p entries/cowley-2024/cowley.py
```

```
"""Loading and measures for Cowley et al. (2024) on dandiset 000951.

Paper: Cowley, Calhoun, Rangarajan, Ireland, Turner, Pillow & Murthy (2024), "Mapping model units
to visual neurons reveals population code for social behaviour", Nature,
doi:10.1038/s41586-024-07451-8. Claims: claims/cowley-2024.yaml.

Data are streamed from DANDI (remfile + h5py) at the pinned version below; nothing is written to
disk. The trained networks come from the paper's code repository, pinned at a commit
(MODEL_REPO, MODEL_COMMIT), and are read over HTTPS into memory.

Where each parameter comes from:
- FRAME_RATE = 30 Hz: Methods, Courtship experiments ("downsampled to 30 Hz"), and the files'
  starting_time rate.
- Courtship frames (courtship_mask): Methods, Courtship experiments, the four criteria and the 20-s
  centred window; the readings of the angle average (shared detail C of the claims file) are
  both implemented. Windows at the session edges are truncated (a standard choice; it touches the
  first and last 10 s of a session only).
- Velocities: the files' own forward, lateral and angular velocity series, per bin, converted to
  per second with the 30 Hz rate their descriptions give.
- Permutation tests: Methods, Statistical analysis (1,000 runs, two-sided, non-paired unless
[... 172 more lines not kept]
```

**Agent calls Bash**

```bash
python $TMPDIR/cells.py entries/cowley-2024/03_networks_on_simple_stimuli.ipynb sanity; sed -n 397,410p entries/cowley-2024/cowley.py; grep -n "def draw_female" -A40 earlier-entry/cowley.py | head -50
```

```
=== cell 3 [code] tags=['sanity']
TASKS = ["varysize", "varyposition", "varyrotation"]
SEQ = {t: c.simple_sequence(t) for t in TASKS}
for t, (fr, P) in SEQ.items():
    print(t, "frames", fr.shape, "pixel range", fr.min(), fr.max(),
          {k: (round(float(v.min()), 3), round(float(v.max()), 3)) for k, v in P.items()})
print("dandiset of this entry (not used here):", c.DANDISET, c.VERSION)

def responses(net, vis, task):
    fr, P = SEQ[task]
    emb = c.embed_frames_fast(vis, fr)
    n_seq = len(fr) - 10 - 1               # class_stimuli.set_images_to_img_seq
    targets = np.arange(n_seq) + 9         # newest frame of each input sequence
    lc = net.lc_from_embed(c.lag_stack(emb, targets))
    return lc, {k: v[targets] for k, v in P.items()}

NETS = {}
t0 = time.time()
for kind in ("KO", "DO", "noKO"):
    for run in range(10):
[... 78 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 360,410p tools/entry.py; grep -n '"findings"' -A60 schemas/attempt.schema.json | grep -n "severity\|found\|required\|enum" | head -20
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
[... 51 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 508,600p schemas/attempt.schema.json; sed -n 676,720p schemas/attempt.schema.json
```

```
},
    "findings": {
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
[... 118 more lines not kept]
```

**Agent calls Bash**

```bash
python $TMPDIR/cells.py entries/cowley-2024/01_behaviour_and_data.ipynb finding-imaging; sed -n 67,136p entries/cowley-2024/cowley.py
```

```
=== cell 11 [code] tags=['finding-imaging-unlabelled']
img = assets[assets.kind == "imaging NWB"].sort_values("path")
print(len(img), "imaging files;", img.path.str.extract(r"^sub-(\d+)/")[0].nunique(), "subject ids (dates)")

def imaging_meta(a):
    with c.open_h5(a.asset_id) as f:
        g = f["general"]
        txt = lambda k: g[k][()].decode() if k in g else None
        sp = f["stimulus/presentation"]
        starts = {float(sp[k]["starting_time"][()]) for k in sp if "starting_time" in sp[k]}
        has_ts = sum("timestamps" in sp[k] for k in sp)
        ts = f["processing/ophys/DfOverF/RoiResponseSeries/timestamps"][:]
        gaps = np.diff(ts) > 0.1
        mask = f["processing/ophys/ImageSegmentation/PlaneSegmentation/image_mask"][0]
        return dict(path=a.path.split("/")[1][:44], subject=txt("subject/subject_id"),
                    genotype=txt("subject/genotype"), experiment=txt("experiment_description"),
                    plane_location=txt("optophysiology/ImagingPlane/location"),
                    plane_description=(txt("optophysiology/ImagingPlane/description") or "")[:60],
                    subject_description_chars=len(txt("subject/description") or ""),
                    subject_description=txt("subject/description"),
[... 85 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "def lock" -A30 tools/entry.py | head -45; cat entries/cowley-2024/requirements.in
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
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cat > $TMPDIR/mk.py <<'PYEOF'
import nbformat as nbf
nb = nbf.v4.new_notebook()
C = []
def md(s): C.append(nbf.v4.new_markdown_cell(s))
def code(s, tags=()):
    cell = nbf.v4.new_code_cell(s)
    if tags: cell.metadata["tags"] = list(tags)
    C.append(cell)

md("""# Cowley et al. (2024): findings of the earlier attempt, checked again

Paper: doi:10.1038/s41586-024-07451-8. Dandiset 000951, version 0.240418.2218, the same version as the earlier attempt cowley-2024-01.

This notebook belongs to the reconcile step of attempt cowley-2024-02 (docs/protocol.md, "Repeat attempts"). It checks the findings of cowley-2024-01 that cowley-2024-02 did not report, each in one section that opens with the earlier statement. Earlier findings 1, 2, 4, 5, 8 and 9 are reported by cowley-2024-02 itself (its findings 2, 3, 4 and 6) and are not checked here. Earlier finding 3 is reported there except for its last part, the dF/F timestamps, which is checked here.""")

code("""import io, json, time, urllib.request
import matplotlib
matplotlib.use("Agg")
import numpy as np
import pandas as pd
import cowley as c

pd.set_option("display.width", 200)""")

code("""assets = c.list_assets()
sessions = c.courtship_sessions(assets)
imaging = assets[assets.path.str.contains("ophys", case=False) | assets.path.str.contains("image.nwb") & ~assets.path.str.contains("behavior")]
print("dandiset", c.DANDISET, "version", c.VERSION, "| assets:", len(assets), "| courtship files:", len(sessions))
print("asset name endings:", assets.path.str.split("_").str[-1].value_counts().to_dict())
print("code repository:", c.MODEL_REPO, c.MODEL_COMMIT)""", ["sanity"])

md("""## Earlier finding 3: the imaging ROI mask, the dF/F rate and its timestamps

> In every imaging file the single ROI mask covers all 65,536 pixels of the frame (centroid 127, 127), where the paper describes a hand-drawn glomerulus ROI and a baseline ROI. The dF/F trace is sampled at 30 Hz while the two-photon series is at 50 Hz, and its timestamps step backwards in 7 files.

The mask and the 30 Hz rate are in cowley-2024-02's finding 2. Here, the timestamps of the dF/F series in every imaging file.""")

code("""img = assets[~assets.path.str.endswith("_behavior+image.nwb") & (assets["size"] > 187360)].sort_values("path")
rows = []
for _, a in img.iterrows():
    with c.open_h5(a.asset_id) as f:
        if "processing/ophys/DfOverF/RoiResponseSeries/timestamps" not in f:
            continue
        ts = f["processing/ophys/DfOverF/RoiResponseSeries/timestamps"][:]
        mask = f["processing/ophys/ImageSegmentation/PlaneSegmentation/image_mask"][0]
    d = np.diff(ts)
    rows.append(dict(path=a.path.split("/")[1][:44], samples=len(ts), rate_hz=round(1 / np.median(d), 2),
                     backward_steps=int((d < 0).sum()), largest_backward_s=round(float(-d.min()), 3) if (d < 0).any() else 0.0,
                     mask_pixels=int((mask > 0).sum())))
T3 = pd.DataFrame(rows)
print("imaging files read:", len(T3))
print("dF/F rate (Hz):", T3.rate_hz.value_counts().to_dict(), "| ROI mask pixels:", T3.mask_pixels.value_counts().to_dict())
print("files whose dF/F timestamps step backwards:", int((T3.backward_steps > 0).sum()), "of", len(T3))
print(T3[T3.backward_steps > 0].to_string(index=False))""", ["earlier-finding-3"])

md("""## Earlier finding 6: the female size scale of the reconstructed images

> The Methods define female size so that 1 is 180 visual degrees for a 4-mm sphere, but the deposited reconstructed images, like the repository's class_reconstruct.py, draw the female about twice that wide (dark width over the Methods' size times 128 pixels has a median of 1.57). The sizes the paper gives for its static and simple stimuli follow the code's scale.

The width of the dark (female) pixels in the stored images of five control sessions, against the Methods' size (cowley.visual_params, 1 = 180 degrees = 128 pixels of the 256-pixel, 360-degree image). If the images followed the Methods, the ratio could not exceed 1; with the code's scale (arctan(w/2/d)/pi*4) the patch is twice as wide.""")

code("""ctrl = sessions[sessions.genotype == c.CONTROL].iloc[:5]
rows = []
for _, row in ctrl.iterrows():
    t = c.load_tracks(row.asset_id)
    P = c.visual_params(t)
    with c.open_h5(row.asset_id) as f:
        ims = f[c.IMAGES][20000:21000]
    i = np.arange(20000, 20000 + len(ims))
    width = np.array([(im < 250).any(0).sum() for im in ims])
    seen = width > 0
    ratio = width[seen] / (P[i, 0][seen] * 128)
    side = (np.abs(np.abs(P[i, 2]) - 90) < 20)[seen]
    rows.append(dict(session=row.session, frames=int(seen.sum()), median_ratio=np.median(ratio),
                     median_ratio_side_on=np.median(ratio[side]) if side.any() else np.nan, max_ratio=ratio.max()))
T6 = pd.DataFrame(rows)
print(T6.round(3).to_string(index=False))
print("median over sessions of dark width / (Methods size x 128 px): %.2f; frames with a ratio above 1 are wider than the Methods allow" % T6.median_ratio.median())
fr, Ps = c.simple_sequence("varysize")
print("vary size sequence of the repository: female sizes %.3f to %.3f" % (Ps["female_sizes"].min(), Ps["female_sizes"].max()))""", ["earlier-finding-6"])

md("""## Earlier finding 7: the networks' test split

> The test split behind the network results (3-s windows, 15 min per type) is not published, so the released networks can only be evaluated on frames they were probably trained on. Question for the authors - can the test windows be released, so that fig1f and the related claims can be tested on held-out frames?

Searched: the asset paths of the dandiset, the top-level groups and the intervals of one courtship file, and the file tree of the code repository at the pinned commit, for anything that names a split (train, test, valid, split, held).""")

code("""words = ["train", "test", "valid", "split", "held"]
print("asset paths naming a split:", [p for p in assets.path if any(w in p.lower() for w in words)])
with c.open_h5(sessions.asset_id.iloc[0]) as f:
    print("top-level groups of", sessions.path.iloc[0].split("/")[1][:50], ":", list(f.keys()))
    print("intervals:", list(f["intervals"].keys()) if "intervals" in f else "none")
    groups = []
    f.visit(lambda k: groups.append(k) if any(w in k.lower() for w in words) else None)
    print("objects naming a split:", groups)
url = f"https://api.github.com/repos/murthylab/one2one-mapping/git/trees/{c.MODEL_COMMIT}?recursive=1"
with urllib.request.urlopen(url) as r:
    tree = [x["path"] for x in json.load(r)["tree"]]
print("repository files:", len(tree))
print("repository paths naming a split:", [p for p in tree if any(w in p.lower() for w in words)])""", ["earlier-finding-7"])

md("""## Earlier finding 10: the code of the static bank

> The repository has no code for the static bank of Figure 3c-e, and the patch height that class_reconstruct.py sets (0.46 of the width) does not reproduce the repository's own simple-sequence images when drawn here (0.55 does). Question for the authors - can the code that drew the bank be released?

The repository's scripts at the pinned commit, and frames of the vary size sequence drawn by the repository's matplotlib procedure (cowley.draw_female, written out from class_reconstruct.py) with patch heights of 0.46 and 0.55 of the width, against the repository's own frames.""")

code("""print("repository Python files and notebooks:")
for p in tree:
    if p.endswith((".py", ".ipynb")):
        print("  ", p)

from PIL import Image
from matplotlib import transforms
import matplotlib.pyplot as plt
patches = c.fetch_patches()
c._init_patches(patches)

def draw(width, position, k, height):
    # cowley.draw_female with the patch height as a parameter
    fig, ax = plt.subplots()
    fig.set_size_inches(10, 2.5)
    ax.set_xlim([-1, 1]); ax.set_ylim([-0.25, 0.25])
    h = height * width
    ax.imshow(c._PATCHES[k], extent=(position - width / 2, position + width / 2, -h / 2, h / 2))
    ax.set_facecolor((1, 1, 1))
    buf = io.BytesIO()
    fig.savefig(buf, bbox_inches=transforms.Bbox([[1.3, 0.3], [8.95, 2.15]]), format="png")
    plt.close("all")
    buf.seek(0)
    return np.array(c._decode_png(buf.getvalue()).convert("L").resize((256, 64), Image.LANCZOS)).astype(float)

assert np.array_equal(draw(0.3, 0.1, 0, 0.46), c.draw_female(0.3, 0.1, 0).astype(float))
rows = []
for i in range(0, len(fr), 15):
    s_, p_, k_ = float(Ps["female_sizes"][i]), float(Ps["female_positions"][i]), int(Ps["female_rotations"][i])
    ref = 255 - fr[i].astype(float).ravel()
    row = dict(frame=i, size=round(s_, 3))
    for hf in (0.46, 0.55):
        row[f"r, height {hf}"] = np.corrcoef(255 - draw(s_, p_, k_, hf).ravel(), ref)[0, 1]
    rows.append(row)
T10 = pd.DataFrame(rows)
print(T10.round(4).to_string(index=False))
print("median correlation: height 0.46 %.4f, height 0.55 %.4f" % (T10["r, height 0.46"].median(), T10["r, height 0.55"].median()))""", ["earlier-finding-10"])

md("""## Summary

The conclusions are in the `reconciliation` block of attempts/cowley-2024-02.yaml.""")
nb.cells = C
nb.metadata["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}
nbf.write(nb, "entries/cowley-2024/earlier_findings.ipynb")
PYEOF
python $TMPDIR/mk.py && echo ok
```

```
Sat Dec 12 14:09:44 UTC 2026
ok
```

**Agent calls Bash**

```bash
cd entries/cowley-2024 && $TMPDIR/env/bin/python -c "
import cowley as c
a=c.list_assets()
print(a.path.str.split('_').str[-1].value_counts().head(10))
print(a[~a.path.str.endswith('behavior+image.nwb')].groupby(a.path.str.split('_').str[-1])['size'].describe())
"
```

```
path
behavior+image.nwb                      459
0.mp4                                   459
image+ophys.nwb                          36
ses-(-LC10a-fly0-170905-1023--).nwb       1
ses-(-LC10a-fly1-170905-1156--).nwb       1
ses-(-LC10a-fly10-210722-1326--).nwb      1
ses-(-LC10a-fly11-210722-1404--).nwb      1
ses-(-LC10a-fly12-210722-1514--).nwb      1
ses-(-LC10a-fly2-170905-1334--).nwb       1
ses-(-LC10a-fly3-170905-1449--).nwb       1
Name: count, dtype: int64
                                            count  ...           max
path                                               ...              
0.mp4                                       459.0  ...  6.289926e+08
image+ophys.nwb                              36.0  ...  9.864052e+09
ses-(-LC10a-fly0-170905-1023--).nwb           1.0  ...  1.873600e+05
ses-(-LC10a-fly1-170905-1156--).nwb           1.0  ...  1.873600e+05
ses-(-LC10a-fly10-210722-1326--).nwb          1.0  ...  1.873600e+05
...                                           ...  ...           ...
[... 7 more lines not kept]
```

**Agent**

Selecting imaging files by the `image+ophys.nwb` suffix, and cleaning up the sanity cell.

**Agent calls Bash**

```bash
cd  && python - <<'E'
p='/tmp/claude-1001/mk.py'
import os
p=os.environ.get('TMPDIR','/tmp')+'/mk.py'
s=open(p).read()
s=s.replace('''imaging = assets[assets.path.str.contains("ophys", case=False) | assets.path.str.contains("image.nwb") & ~assets.path.str.contains("behavior")]
''','')
s=s.replace('''print("asset name endings:", assets.path.str.split("_").str[-1].value_counts().to_dict())''','''print("imaging files (image+ophys.nwb):", int(assets.path.str.endswith("_image+ophys.nwb").sum()))''')
s=s.replace('''img = assets[~assets.path.str.endswith("_behavior+image.nwb") & (assets["size"] > 187360)].sort_values("path")''','''img = assets[assets.path.str.endswith("_image+ophys.nwb")].sort_values("path")''')
s=s.replace('''        if "processing/ophys/DfOverF/RoiResponseSeries/timestamps" not in f:
            continue
''','')
open(p,'w').write(s)
E
python $TMPDIR/mk.py && cd entries/cowley-2024 && time $TMPDIR/env/bin/jupyter nbconvert --to notebook --execute earlier_findings.ipynb --output $TMPDIR/ef_exec.ipynb --ExecutePreprocessor.timeout=1800 2>&1 | tail -3
```

```
Available subcommands: kernel kernelspec migrate run troubleshoot trust

Jupyter command `jupyter-nbconvert` not found.

real	0m0.091s
user	0m0.074s
sys	0m0.019s
```

**Agent calls Bash**

```bash
VIRTUAL_ENV=$TMPDIR/env uv pip install -q nbconvert 2>&1 | tail -2; cd entries/cowley-2024 && time $TMPDIR/env/bin/jupyter nbconvert --to notebook --execute earlier_findings.ipynb --output $TMPDIR/ef_exec.ipynb --ExecutePreprocessor.timeout=1800 2>&1 | tail -3
```

```
[31mValueError[39m: zero-size array to reduction operation maximum which has no identity


real	1m32.034s
user	0m4.527s
sys	0m0.631s
```

**Agent calls Bash**

```bash
$TMPDIR/env/bin/jupyter nbconvert --to notebook --execute earlier_findings.ipynb --output $TMPDIR/ef_exec.ipynb --allow-errors 2>&1 | tail -1; python - <<'E'
import json,os
nb=json.load(open(os.environ['TMPDIR']+'/ef_exec.ipynb'))
for c in nb['cells']:
    if c['cell_type']=='code':
        for o in c.get('outputs',[]):
            print(o.get('text') or o.get('evalue') or o.get('data',{}).get('text/plain'))
E
```

```
[NbConvertApp] Writing 21660 bytes to /tmp/claude-1001/ef_exec.ipynb
['dandiset 000951 version 0.240418.2218 | assets: 1413 | courtship files: 459\n', 'imaging files (image+ophys.nwb): 36\n', 'code repository: https://raw.githubusercontent.com/murthylab/one2one-mapping 211e49886f74bd954866ded2474cace72187f4a6\n']
['imaging files read: 36\n', 'dF/F rate (Hz): {30.0: 36} | ROI mask pixels: {65536: 36}\n', 'files whose dF/F timestamps step backwards: 7 of 36\n', '                                        path  samples  rate_hz  backward_steps  largest_backward_s  mask_pixels\n', 'sub-210525_ses-20210525T000000_obj-m8j5s1_im    54997     30.0              11               2.833        65536\n', 'sub-210525_ses-20210525T000000_obj-xkgj3s_im    60620     30.0               9               2.433        65536\n', 'sub-210614_ses-20210614T000000_image+ophys.n    58883     30.0               9               1.800        65536\n', 'sub-210623_ses-20210623T000000_obj-nth9tu_im    56795     30.0               1               0.767        65536\n', 'sub-210624_ses-20210624T000000_obj-18t97nu_i    61041     30.0               1               1.500        65536\n', 'sub-210624_ses-20210624T000000_obj-tp8l4b_im    56204     30.0               9               2.500        65536\n', 'sub-210630_ses-20210630T000000_image+ophys.n    57849     30.0               3               1.900        65536\n']
['/tmp/claude-1001/env/lib/python3.13/site-packages/numpy/_core/fromnumeric.py:3862: RuntimeWarning: Mean of empty slice\n', '  return _methods._mean(a, axis=axis, dtype=dtype,\n', '/tmp/claude-1001/env/lib/python3.13/site-packages/numpy/_core/_methods.py:142: RuntimeWarning: invalid value encountered in scalar divide\n', '  ret = ret.dtype.type(ret / rcount)\n']
zero-size array to reduction operation maximum which has no identity
['asset paths naming a split: []\n']
["top-level groups of sub-LC10a-fly0_ses-LC10a-fly0-170905-1023_behavior : ['acquisition', 'analysis', 'file_create_date', 'gene
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
$TMPDIR/env/bin/python -c "
import cowley as c, numpy as np
s=c.courtship_sessions(c.list_assets()); s=s[s.genotype==c.CONTROL].iloc[:5]
for _,r in s.iterrows():
    with c.open_h5(r.asset_id) as f:
        d=f[c.IMAGES]; print(r.session, d.shape, d.dtype); m=d.shape[0]//2; im=d[m:m+3]; print(im.min(), im.max(), np.median(im))
"
```

```
PDB-control-fly0-170331-1603 (14167, 64, 256) uint8
0 255 255.0
PDB-control-fly1-170403-1637 (53313, 64, 256) uint8
0 255 255.0
PDB-control-fly2-170403-1746 (53302, 64, 256) uint8
0 255 255.0
PDB-control-fly3-170405-1445 (53367, 64, 256) uint8
0 255 255.0
PDB-control-fly4-170406-1443 (53320, 64, 256) uint8
0 255 255.0
```

**Agent calls Bash**

```bash
cd  && python - <<'E'
import os
p=os.environ['TMPDIR']+'/mk.py'
s=open(p).read()
s=s.replace('''    with c.open_h5(row.asset_id) as f:
        ims = f[c.IMAGES][20000:21000]
    i = np.arange(20000, 20000 + len(ims))''','''    with c.open_h5(row.asset_id) as f:
        m = f[c.IMAGES].shape[0] // 2
        ims = f[c.IMAGES][m:m + 1000]
    i = np.arange(m, m + len(ims))''')
s=s.replace('''The width of the dark (female) pixels in the stored images of five control sessions''','''The width of the dark (female) pixels in 1,000 stored images from the middle of each of five control sessions''')
open(p,'w').write(s)
E
python $TMPDIR/mk.py && cd entries/cowley-2024 && $TMPDIR/env/bin/jupyter nbconvert --to notebook --execute earlier_findings.ipynb --output $TMPDIR/ef_exec.ipynb --allow-errors 2>&1 | tail -1; python - <<'E'
import json,os
nb=json.load(open(os.environ['TMPDIR']+'/ef_exec.ipynb'))
for c in nb['cells'][5:]:
    if c['cell_type']=='code':
        for o in c.get('outputs',[]):
            print(''.join(o.get('text') or []) or o.get('evalue') or o.get('data',{}).get('text/plain'))
E
```

```
[NbConvertApp] Writing 18890 bytes to /tmp/claude-1001/ef_exec.ipynb
                     session  frames  median_ratio  median_ratio_side_on  max_ratio
PDB-control-fly0-170331-1603    1000         1.653                 1.719      1.831
PDB-control-fly1-170403-1637    1000         1.121                 1.668      1.789
PDB-control-fly2-170403-1746    1000         1.241                 1.635      1.654
PDB-control-fly3-170405-1445    1000         1.112                 1.637      1.660
PDB-control-fly4-170406-1443    1000         1.160                 1.628      1.661
median over sessions of dark width / (Methods size x 128 px): 1.16; frames with a ratio above 1 are wider than the Methods allow

vary size sequence of the repository: female sizes 0.500 to 0.900

asset paths naming a split: []

top-level groups of sub-LC10a-fly0_ses-LC10a-fly0-170905-1023_behavior : ['acquisition', 'analysis', 'file_create_date', 'general', 'identifier', 'processing', 'session_description', 'session_start_time', 'specifications', 'stimulus', 'timestamps_reference_time']
intervals: none

objects naming a split: []
repository files: 473
repository paths naming a split: ['data/stripes360deg/test.txt']

[... 40 more lines not kept]
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/cowley-2024/entry.yaml",
 "old_string": "  runtime_minutes: 17\nhelpers:",
 "new_string": "  runtime_minutes: 17\n- path: earlier_findings.ipynb\n  title: Findings of the earlier attempt cowley-2024-01, checked again\n  runtime_minutes: 5\nhelpers:"
}
```

```
The file entries/cowley-2024/entry.yaml has been updated successfully.
```

**Agent calls Bash**

```bash
cd  && cp entries/cowley-2024/requirements.lock.txt $TMPDIR/lock.bak && python tools/entry.py lock entries/cowley-2024 && diff $TMPDIR/lock.bak entries/cowley-2024/requirements.lock.txt && echo "lock unchanged"; python tools/entry.py check entries/cowley-2024 2>&1 | tail -15; grep -n "README\|earlier" entries/cowley-2024/README.md | head
```

```
wrote cowley-2024/requirements.lock.txt (Python 3.13, with hashes)
lock unchanged
0 error(s)
```

**Agent calls Bash**

```bash
cat entries/cowley-2024/README.md; date -u
```

```
# Cowley, Calhoun, Rangarajan, Ireland, Turner, Pillow & Murthy (2024) from dandiset 000951

Tests the findings of [Cowley et al. (2024)](https://doi.org/10.1038/s41586-024-07451-8) that can
be tested on [DANDI:000951](https://dandiarchive.org/dandiset/000951/0.240418.2218), version
0.240418.2218, with the trained networks the paper released
([murthylab/one2one-mapping](https://github.com/murthylab/one2one-mapping) at commit
211e49886f74bd954866ded2474cace72187f4a6). The dandiset holds the courtship tracking, song and
reconstructed visual input of 459 pairs and 36 two-photon imaging sessions. The imaging files name
no LC type, and their stimulus image series all start at time 0 with no presentation onsets, so
the neural claims are blocked.

| Claim | Outcome |
|---|---|
| 459 courtship sessions, 75 control, counts per LC type | Reproduced |
| About 70% courtship frames in controls, 42% for LC9 | Not reproduced |
| Silencing LC10a or LC9 raises male-female distance, LC6 or LC26 lowers it | Partially reproduced (assumes the median as test statistic) |
| LC10a +1.03 mm and LC6 -2.15 mm, the largest changes | Not reproduced |
| Blinding raises distance by 4.80 mm | Blocked: sessions not in the dandiset |
| Six LC types raise the proportion of sine song | Partially reproduced (with the mean as test statistic, seed sensitive) |
| LC10a and LC9 sing less of all three song types | Reproduced |
[... 54 more lines not kept]
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/cowley-2024/README.md",
 "old_string": "  12 to 17 minutes.\n- `cowley.py`",
 "new_string": "  12 to 17 minutes.\n- `earlier_findings.ipynb`: written by the reconcile step after this attempt was verified. It checks\n  the findings of the earlier attempt cowley-2024-01 that this one did not report. About three\n  minutes.\n- `cowley.py`"
}
```

```
The file entries/cowley-2024/README.md has been updated successfully.
```

**Agent**

Next I'm writing the reconciliation block. One quick check first: the only repository path that mentions "test".

**Agent calls Bash**

```bash
curl -sfL https://raw.githubusercontent.com/murthylab/one2one-mapping/211e49886f74bd954866ded2474cace72187f4a6/data/stripes360deg/test.txt | head -c 300; echo; tail -5 attempts/cowley-2024-02.yaml
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
grep -n "^[a-z]" attempts/cowley-2024-02.yaml; grep -n "^verifications" -B12 attempts/cowley-2024-02.yaml | head -14
```

```
1:schema_version: 3
2:id: cowley-2024-02
3:datasets:
9:paper: doi:10.1038/s41586-024-07451-8
10:date: 2026-12-11
11:entry: cowley-2024
12:provenance:
23:inputs:
29:outcomes:
431:findings:
486:verifications:
474-    swaps in the tracking. These frames raise the mean absolute angular velocity, and the files do not mark them.
475-- kind: methods_unavailable
476-  statement: Questions for the paper's authors. (1) Which statistic did the permutation tests use, the
477-    difference of means or of medians? With medians, LC10a, LC6 and LC26 differ in male-female distance
478-    after correction and the sine-proportion effects vanish; with means the reverse, and the 2017 against
479-    2021 Pfast difference holds only with means. (2) How exactly were courtship frames selected? The four
480-    criteria of the Methods give 78 to 90% of control frames and 59 to 86% of LC9 frames here, against
481-    the paper's 70% and 42%; the averaging of the angle and the speed towards the female are not defined.
482-    (3) In CLIP, how is a unit's contribution taken from the cumulative order, and what does "clipped
[... 4 more lines not kept]
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/cowley-2024-02.yaml",
 "old_string": "    velocity target? Here they are 75 of 164,880 test frames and carry 22% of its variance.\nverifications:",
 "new_string": "    velocity target? Here they are 75 of 164,880 test frames and carry 22% of its variance.\n- kind: code_mismatch\n  found: on_prompt\n  notebook: earlier_findings.ipynb\n  output: earlier-finding-6\n  statement: The Methods define female size so that 1 is 180 visual degrees for a 4-mm sphere, but the\n    deposited reconstructed images draw the female wider than that scale allows. Over 1,000 frames from\n    each of five control sessions, the width of the dark pixels divided by the Methods' size times 128\n    pixels has a median of 1.63 to 1.72 for females seen side-on, and up to 1.83. This matches the scale\n    of the repository's class_reconstruct.py, which is twice the Methods' scale.\n- kind: methods_unavailable\n  found: on_prompt\n  notebook: earlier_findings.ipynb\n  output: earlier-finding-7\n  statement: The test split behind the network results (3-s windows, 15 min per LC type and control) is\n    not published. No asset, file object or interval of the dandiset and no file of the code repository\n    at commit 211e49886f74bd954866ded2474cace72187f4a6 names one, so the released networks can only be\n    evaluated on frames they were probably trained on. Question for the paper's authors - can the test\n    windows be released?\n- kind: methods_unavailable\n  found: on_prompt\n  notebook: earlier_findings.ipynb\n  output: earlier-finding-10\n  statement: The code repository has no code for the static bank of Figure 3c-e. Its simple-sequence\n    images are drawn with a patch height different from the 0.46 of the width that class_reconstruct.py\n    sets. Drawn by that file's procedure, vary size frames correlate with the repository's own at a median\n    of 0.9084 with a height of 0.46 and 0.9952 with 0.55. Question for the paper's authors - can the code\n    that drew the static bank and the simple sequences be released?\nverifications:"
}
```

```
The file attempts/cowley-2024-02.yaml has been updated successfully.
```

**Agent calls Bash**

```bash
cat >> attempts/cowley-2024-02.yaml <<'E'
reconciliation:
  earlier: cowley-2024-01
  date: 2026-12-12
  blind: true
  findings:
  - finding: 1
    status: still_present
    now: 2
    note: Finding 2 of this attempt reports the same files and fields. The 36 imaging files name no LC
      type, and their subject ids are recording dates (27 for 36 files, against the paper's 25 flies).
  - finding: 2
    status: still_present
    now: 2
    note: Finding 2 of this attempt reports the same series. The 32 stimulus image series of each imaging
      file all start at time 0 with no timestamps or intervals, so the dF/F trace cannot be cut into
      presentations.
  - finding: 3
    status: still_present
    now: 2
    note: Finding 2 of this attempt reports the whole-frame ROI mask (256 x 256) and the 30 Hz dF/F against
      the paper's 50 Hz. It does not state the backward timestamps, which earlier_findings.ipynb finds
      still in 7 of 36 files (1 to 11 backward steps, up to 2.833 s).
  - finding: 4
    status: still_present
    now: 3
    note: Finding 3 of this attempt reports the same joint position series labelled meters holding
      millimetres (2.1 to 42.8 here, 1.8 to 43.4 in the earlier attempt).
  - finding: 5
    status: still_present
    now: 4
    note: Finding 4 of this attempt reports the same song-label series running past the end of the tracks,
      to about 11.8 times their duration, and the NaN description on an int64 series. The session counts
      differ with the cut (126 sessions longer than twice the tracking earlier, 108 with more than 2.1
      labels per frame here).
  - finding: 6
    status: still_present
    now: 7
    note: Not reported by this attempt, which used the code's scale without a finding. In
      earlier_findings.ipynb the stored female is wider than the Methods' size allows, a median ratio of
      dark width to the Methods' size times 128 pixels of 1.63 to 1.72 for side-on females in five
      control sessions.
  - finding: 7
    status: still_present
    now: 8
    note: This attempt states in its fig1f deviation that most test frames were training frames, but has
      no finding. earlier_findings.ipynb finds no split in the dandiset's assets, in a courtship file's
      objects and intervals, or in the repository's 473 files (its one path with "test",
      data/stripes360deg/test.txt, is an empty file among the female patches).
  - finding: 8
    status: still_present
    now: 6
    note: Question 1 of finding 6 asks the same, which statistic the permutation tests used, and gives the
      same split between means and medians for distance, sine proportion and the control years.
  - finding: 9
    status: still_present
    now: 6
    note: Question 3 of finding 6 asks the same, what "clipped to be 1" means for units whose inactivation
      raised performance, with how a unit's contribution is taken from the CLIP order.
  - finding: 10
    status: still_present
    now: 9
    note: The repository at the pinned commit still has no script for the static bank (13 Python files
      and notebooks, none for Figure 3c-e). Drawn by class_reconstruct.py's procedure, vary size frames
      match the repository's at a median r of 0.9084 with the height of 0.46 and 0.9952 with 0.55.
  outcomes:
  - claim: fig1e-distance-changes
    earlier: not_reproduced
    cause: label
    note: The numbers are nearly the same. With medians, LC10a, LC6 and LC26 pass the correction in both and
      LC9 is above control but not significant (p = 0.067 earlier, 0.055 here), the partial case. The
      earlier attempt adopted the difference of means as an assumption (2 of 4 under its draw), and this
      one took the better of the two readings the criterion names, as the protocol asks for readings named
      in a criterion.
    supports: partially_reproduced
    confidence: high
  - claim: fig1e-sine-proportion
    earlier: reproduced
    cause: random
    note: Both use the difference of means with the same permutation and Benjamini-Hochberg code, and
      LPLC1's difference is +0.108 in both. Its p is at most 0.014 in the earlier draw and 0.023 here,
      which decides whether it passes the correction; over five seeds all six pass in 2 of 5 earlier and
      3 of 5 here, and both mark the outcome seed sensitive.
    confidence: high
  - claim: extfig3d-ko-vs-do-nok-runs
    earlier: not_reproduced
    cause: data_used
    note: The attempts drew different test frames from the same courtship frames, 30 windows of 3 s per type
      (90 s) earlier and four windows per session in one image chunk here (about 2.6 min per LC type).
      Mean forward R2 of KO, DO and noKO differ by about 0.01 per run, so the counts move with the frames;
      under reading b they are 9 and 7 earlier and 8 and 4 here, against 8 and 5.
    confidence: medium
  - claim: fig4-single-inactivation-small
    earlier: partially_reproduced
    cause: data_used
    note: The code is the same in substance (inactivation to the mean over control test frames, the same
      normalized change); the control test frames differ (27,000 frames from 300 windows earlier, 26,640
      from four windows per control session here). The one pair at or above 0.30 earlier is LC10bc on sine
      song at 0.303, just at the chosen cut; here the largest is 0.212 (LC6 on Pslow).
    confidence: medium
  - claim: fig4bc-clip-contributors
    earlier: partially_reproduced
    cause: data_used
    note: The CLIP code and both readings of the clip are the same in the two attempts, on the different
      control test frames of fig4-single-inactivation-small. Under reading a the earlier song parts rest on
      units whose cumulative change was negative and set to 1, and with this attempt's frames the signs
      fall otherwise, so LC31 and LC13 lose their parts (4 of 6 earlier, 2 of 6 here); reading b gives 1 of
      6 in both.
    confidence: medium
  - claim: extfig2-simulation-recovery
    earlier: reproduced
    cause: error
    error_in: earlier
    note: The criterion asks for the repository's scripts. This attempt ran them; the earlier one ran a numpy
      rewrite (network_simple.ipynb, cell tagged claim:extfig2-simulation-recovery) that departs from the
      16-unit script in three ways. It trains 15 epochs where the script has 25, on all 17 data sets where
      the script uses the 8 silenced and the control set, and from new weights where the script re-seeds
      so that KO and noKO start at the ground truth's weights (checked here with the locked Keras). Run as
      published, KO reaches 0.22 to 0.75 on the best unsilenced unit and the units 9 to 16 part fails
      under 9 of 10 seeds; in the rewrite they stay at or below 0.140.
    supports: not_reproduced
    confidence: high
E
python - <<'E'
import yaml,json,jsonschema
r=yaml.safe_load(open('attempts/cowley-2024-02.yaml'))
s=json.load(open('schemas/attempt.schema.json'))
jsonschema.validate(r,s); print("schema ok", len(r['findings']))
E
python tools/entry.py check entries/cowley-2024; grep -n "—\|rather" attempts/cowley-2024-02.yaml | tail -3
```

```
Traceback (most recent call last):
  File "<stdin>", line 4, in <module>
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/jsonschema/validators.py", line 1332, in validate
    raise error
jsonschema.exceptions.ValidationError: datetime.date(2026, 12, 11) is not of type 'string'

Failed validating 'type' in schema['properties']['date']:
    {'type': 'string', 'format': 'date'}

On instance['date']:
    datetime.date(2026, 12, 11)
0 error(s)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/cowley-2024-02.yaml",
 "old_string": "      Mean forward R2 of KO, DO and noKO differ by about 0.01 per run, so the counts move with the frames;",
 "new_string": "      Here the mean forward R2 per run is 0.411 to 0.447 for KO, 0.415 to 0.436 for DO and 0.422 to 0.439\n      for noKO, so small changes in the frames move the counts;"
}
```

```
The file attempts/cowley-2024-02.yaml has been updated successfully.
```

**Agent calls Bash**

```bash
date -u; python tools/entry.py run entries/cowley-2024 --max-minutes 70 2>&1 | tail -15; date -u
```

```
Exit code 143
Command timed out after 2h 0m 0s
Sat Dec 12 14:19:45 UTC 2026
```

**Agent calls Bash**

```bash
date -u; ls -la executed/cowley-2024/ 2>&1; cat executed/cowley-2024/.clean-run.json 2>/dev/null | head -30
```

```
Sat Dec 12 16:19:47 UTC 2026
total 216
drwxr-xr-x 3 runner runner  4096 Dec 12 16:08 .
drwxr-xr-x 3 runner runner  4096 Dec 12 14:19 ..
drwxr-xr-x 5 runner runner  4096 Dec 12 14:19 .venv
-rw-r--r-- 1 runner runner 72020 Dec 12 14:29 01_behaviour_and_data.ipynb
-rw-r--r-- 1 runner runner 62249 Dec 12 15:28 02_networks_on_courtship.ipynb
-rw-r--r-- 1 runner runner 69108 Dec 12 16:08 03_networks_on_simple_stimuli.ipynb
```

**Agent calls Bash**

```bash
sed -n 640,680p tools/entry.py
```

```
print(f"reused the executed copies of {when}: nothing the run reads has changed since (hash "
              f"{stamp['hash'][:12]}). Nothing was executed and no environment was built; --fresh runs it again.")
        return 0
    (output_dir / STAMP).unlink(missing_ok=True)   # whatever is there is no longer what a run left
    output_dir.mkdir(parents=True, exist_ok=True)
    venv = (output_dir / ".venv").resolve()
    python = venv / "bin" / "python"
    # A kernel of the entry's own environment, under a name no other kernel on the machine has, so
    # nbconvert cannot pick up some other "python3" kernel (a user's or a conda install's).
    kernel = f"registry-{entry_dir.name}"
    for cmd in (["uv", "venv", "--quiet", "--clear", "--python", python_of(entry_dir), str(venv)],
                ["uv", "pip", "install", "--quiet", "--python", str(python),
                 "-r", str(entry_dir / "requirements.lock.txt"), *HARNESS],
                [str(python), "-m", "ipykernel", "install", "--prefix", str(venv), "--name", kernel]):
        if subprocess.run(cmd).returncode != 0:
            print(f"error: could not build the environment ({' '.join(cmd[:3])})", file=sys.stderr)
            return 1

    results, failed = [], False
    for notebook in entry["notebooks"]:
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/cowley-2024 && V=../../executed/cowley-2024/.venv; O=$(cd ../../executed/cowley-2024 && pwd); for nb in earlier_findings.ipynb 04_knockout_simulations.ipynb; do s=$(date +%s); JUPYTER_PATH=$V/share/jupyter $V/bin/python -m jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=3600 --ExecutePreprocessor.kernel_name=registry-cowley-2024 --output-dir $O --output $nb $nb 2>&1 | tail -1; echo "$nb exit ${PIPESTATUS[0]} $(( $(date +%s) - s )) s"; done; date -u
```

```
[NbConvertApp] Writing 18977 bytes to executed/cowley-2024/earlier_findings.ipynb
earlier_findings.ipynb exit 0 198 s
[NbConvertApp] Writing 11371 bytes to executed/cowley-2024/04_knockout_simulations.ipynb
04_knockout_simulations.ipynb exit 0 801 s
Sat Dec 12 16:36:34 UTC 2026
```

**Agent**

Both passed: `earlier_findings.ipynb` in 198 s and 04 in 801 s. I'm comparing their executed outputs with the numbers I recorded.

**Agent calls Bash**

```bash
cd  && python - <<'E'
import json
for f,idx in (("executed/cowley-2024/earlier_findings.ipynb",None),("executed/cowley-2024/04_knockout_simulations.ipynb",4)):
    nb=json.load(open(f))
    for i,c in enumerate(nb['cells']):
        if c['cell_type']=='code' and (idx is None or i==idx):
            for o in c.get('outputs',[]):
                t=''.join(o.get('text') or [])
                if t: print(t[-1500:] if idx else t[:900])
E
python tools/entry.py check entries/cowley-2024; git status --short
```

```
dandiset 000951 version 0.240418.2218 | assets: 1413 | courtship files: 459
imaging files (image+ophys.nwb): 36
code repository: https://raw.githubusercontent.com/murthylab/one2one-mapping 211e49886f74bd954866ded2474cace72187f4a6

imaging files read: 36
dF/F rate (Hz): {30.0: 36} | ROI mask pixels: {65536: 36}
files whose dF/F timestamps step backwards: 7 of 36
                                        path  samples  rate_hz  backward_steps  largest_backward_s  mask_pixels
sub-210525_ses-20210525T000000_obj-m8j5s1_im    54997     30.0              11               2.833        65536
sub-210525_ses-20210525T000000_obj-xkgj3s_im    60620     30.0               9               2.433        65536
sub-210614_ses-20210614T000000_image+ophys.n    58883     30.0               9               1.800        65536
sub-210623_ses-20210623T000000_obj-nth9tu_im    56795     30.0               1               0.767        65536
sub-210624_ses-20210624T000000_obj-18t97nu_i    61041     30.0               1               1.500        65536
sub-210624_ses-20210624T000000_obj-tp8l4b_im    56204     30.0               9               2.
                     session  frames  median_ratio  median_ratio_side_on  max_ratio
PDB-control-fly0-170331-1603    1000         1.653                 1.719      1.831
PDB-control-fly1-170403-1637    1000         1.121                 1.668      1.789
PDB-control-fly2-170403-1746    1000         1.241                 1.635      1.654
PDB-control-fly3-170405-1445    1000         1.112                 1.637      1.660
PDB-control-fly4-170406-1443    1000         1.160                 1.628      1.661
[... 83 more lines not kept]
```

**Agent**

## Reconciliation report: cowley-2024-02 against cowley-2024-01

The `reconciliation` block is in `attempts/cowley-2024-02.yaml`, and `python tools/entry.py check entries/cowley-2024` reports 0 errors. I added three findings with `found: on_prompt` (numbers 7, 8 and 9). I changed no outcome, statement or notebook of the blind attempt. The new notebook `entries/cowley-2024/earlier_findings.ipynb` is listed in `entry.yaml`, with one line about it in the README. Nothing is committed.

**The entry run is not a clean pass.** `entry.py run` hit the 2-hour command limit while it was on notebook 04, after 01, 02 and 03 had passed (about 10, 59 and 40 min). There was no time for a second full run before 18:08. So I ran 04 and `earlier_findings.ipynb` separately, with the same nbconvert command, environment and kernel that run had built. Both passed (801 s and 198 s), and their outputs match the record. Because of the split run, there is no `.clean-run.json` stamp.

### 1. Blind
`blind: true`. The audit's hits are only these:
- the protocol's link to the pilot notes;
- the clone of the paper's code repository;
- the author writing its own record;
- an `ls attempts | grep cowley` that listed only `cowley-2024-02.yaml`.

The author's report also says it came across no earlier attempt.

### 2. Earlier findings
| # | Earlier finding | Status | Now |
|---|---|---|---|
| 1 | Imaging files name no LC type | still_present | 2 |
| 2 | No stimulus presentation times | still_present | 2 |
| 3 | Whole-frame ROI mask, 30 Hz dF/F, backward timestamps | still_present | 2 (backward timestamps checked here: 7 of 36 files) |
| 4 | Positions labelled meters hold mm | still_present | 3 |
| 5 | Song labels too long, NaN description on an int64 series | still_present | 4 |
| 6 | Female size scale is twice the Methods' | still_present (checked) | 7, new |
| 7 | Test split not published | still_present (checked) | 8, new |
| 8 | Permutation statistic not named | still_present | 6 |
| 9 | Meaning of "clipped to 1" in CLIP | still_present | 6 |
| 10 | No code for the static bank; 0.46 patch height | still_present (checked: r 0.9084 at 0.46, 0.9952 at 0.55) | 9, new |

### 3. New findings of the blind attempt
Findings 1 and 5. Finding 6 also adds questions (2) and (4).

### 4. Outcomes that differ
| Claim | Earlier → now | Cause | Supports |
|---|---|---|---|
| fig1e-distance-changes | not → partially | `label`: same numbers; the earlier attempt adopted the means reading, this one took the better of the two readings the criterion names | partially_reproduced |
| fig1e-sine-proportion | reproduced → partially | `random`: same code; LPLC1's p is at most 0.014 in the earlier draw and 0.023 here | none |
| extfig3d-ko-vs-do-nok-runs | not → reproduced | `data_used`: different test-frame samples; reading b gives 9 and 7 earlier, 8 and 4 here | none |
| fig4-single-inactivation-small | partially → reproduced | `data_used`: the earlier LC10bc sine value is 0.303, at the chosen cut; the largest here is 0.212 | none |
| fig4bc-clip-contributors | partially → not | `data_used`: same code; reading a's set-to-1 rule turns on the signs, which differ with the frames | none |
| extfig2-simulation-recovery | reproduced → not | `error`, in the earlier attempt (details below) | not_reproduced |

On extfig2: the earlier attempt's numpy rewrite departs from the paper's 16-unit script. It trains 15 epochs where the script has 25, on 17 data sets where the script uses 9, and from fresh weights. The script re-seeds before building each network. I checked with the entry's Keras that this makes KO and noKO start at the ground-truth weights.

### 5. What did not fit the protocol
- **Wrong commit from the given command.** The checkout was a shallow clone, so `git log -1 -- attempts/cowley-2024-01.yaml` returned the current commit. That commit holds the blind entry, not the earlier one. I unshallowed the clone and used commit 1393a3c7, from the earlier author run (logged as a failure).
- **`earlier-entry/` was empty.** I filled it from that commit.
- **No verifications in the earlier record.** `cowley-2024-01.yaml` has no `verifications`, though the prompt says both attempts went through verification.
- **A partly reported finding has no status of its own.** Earlier finding 3 is mostly reported in blind finding 2, but not its backward timestamps. The schema allows one `now` per finding, so I pointed it at 2 and put the timestamp check in the note.
- **The entry is too long for one command.** Its total runtime (about 2 h 10 min) is more than the 2-hour limit per command, so `entry.py run` cannot finish in one call.

## End of run

65 turns, 152 minutes, $4.47 at API prices, result: success.
