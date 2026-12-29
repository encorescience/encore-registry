# jernigan-2026 · reconcile · run 52427182505

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; grep -n "Repeat attempts" -A 90 docs/protocol.md; ls entries/jernigan-2026 attempts/jernigan* earlier-entry; tools/blind.sh audit jernigan-2026
```

**Agent calls Bash**

```bash
cat attempts/jernigan-2026-01.yaml
```

**Agent calls Bash**

```bash
cat attempts/jernigan-2026-02.yaml
```

```
Tue Dec 29 01:56:24 UTC 2026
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
[... 92 more lines not kept]
```

```
<persisted-output>
Output too large (41.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/809226fc-e76b-4640-9a83-d4f7f40e4420/tool-results/bvefnfi0q.txt

Preview (first 2KB):
schema_version: 3
id: jernigan-2026-01
datasets:
- archive: dandi
  id: 000578
  version: 0.261027.1550
  doi: 10.48324/dandi.000578/0.261027.1550
  relation: primary
paper: doi:10.1016/j.cell.2026.10.052
date: '2026-12-09'
entry: jernigan-2026
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 26 more lines not kept]
```

```
<persisted-output>
Output too large (91.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/809226fc-e76b-4640-9a83-d4f7f40e4420/tool-results/ba0abzy61.txt

Preview (first 2KB):
schema_version: 3
id: jernigan-2026-02
datasets:
- archive: dandi
  id: 000578
  version: 0.261027.1550
  doi: 10.48324/dandi.000578/0.261027.1550
  relation: primary
paper: doi:10.1016/j.cell.2026.10.052
date: '2026-12-11'
entry: jernigan-2026
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la earlier-entry; git log --oneline -8 -- attempts/ entries/jernigan-2026; git log -1 --format='%H %ad' -- attempts/jernigan-2026-01.yaml; sed -n 40,330p attempts/jernigan-2026-01.yaml
```

```
total 8
drwxr-xr-x  2 runner runner 4096 Dec 29 01:42 .
drwxr-xr-x 21 runner runner 4096 Dec 29 01:56 ..
b699db3d Agent run on jernigan-2026: author-revise-3 (success)
b699db3dbb7b539626760f39cd9a9672e39d5e1a Tue Dec 29 01:40:58 2026 +0000
    0.05 for 748 of 753 set 1 units (99.3%) and 277 of 278 set 2 units (99.6%); S(b) and S(c) agree for 85.8% and
    63.9% (set 1), so S(a) is the table's reading. 5 of the table's 35 set 1 Wasp_cell units and 1 of 26 set 2 ones
    are not found. At a match threshold of 0.02, 90.7% (set 1) and 81.7% (set 2) are found, all within 0.05 on front
    wasp SI.
  deviations:
  - The criterion matches by recording date and unit number; the unit numbers are not in the dandiset, so units
    are matched by the table's SI values (the protocol's summary values). The matching threshold of 0.05 is chosen
    here, on the scale of the criterion's SI tolerance; 0.02 is shown.
  - For set 2, the held-out group of reading S is the front wasp photos, patterns, front silhouettes and scrambles,
    the grouping that reproduces the table's indices; the claims' reading S names the photos or the patterns as
    set 2's front wasp category.
- claim: methods-unit-counts
  outcome: blocked
  blocked_by: metadata_insufficient
  notebook: reproduce_jernigan_2026.ipynb
[... 276 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,900p attempts/jernigan-2026-01.yaml
```

```
- Sets 2 and 4 variants not run (set 2 shows each face on one body; set 4 has no wasp cells here).
  - Units are the preprint table's units (reading U(b)) matched to the dandiset by their published SI values, since
    the dandiset's unit ids are not the paper's cluster numbers. 30 of the paper's 35 set 1 wasp cells are found;
    the set 1 wasp cell population is 30 cells from 3 wasps.
- claim: fig4d-scramble-si-declines
  outcome: reproduced
  notebook: reproduce_jernigan_2026.ipynb
  output: claim:fig4d-scramble-si-declines
  notes: SI per 40 ms bin from 0 to 1080 ms for the 30 set 1 wasp cells (326 of 2430 cell, bin and category values
    undefined for lack of spikes, dropped). Pooled GAM, scramble below front wasp by 0.368 (p = 2.5e-24) and below
    silhouette by 0.178 (p = 7.6e-07); with cell offsets 0.371 and 0.176 (p = 4.1e-27 and 2.5e-07). The fitted scramble
    curve peaks at 60 ms and lies below both others from 100 to 500 ms (11 of 25 later bins); after the image goes
    off (from 540 ms) the curves converge. Per-cell GAMs give the scramble below both, significant after correction,
    in 5 of 30 cells.
  deviations:
  - GAM by least squares with B-spline regression splines of 6 degrees of freedom per category, centred as mgcv
    centres its smooths, in place of mgcv's penalized thin plate splines (not available in Python).
  - Reading (b), cell as a random effect, is run with a fixed offset per cell, as statsmodels has no GAM with random
    effects.
  - Units are the preprint table's units (reading U(b)) matched to the dandiset by their published SI values, since
[... 325 more lines not kept]
```

**Agent calls Bash**

```bash
wc -l attempts/*jernigan*; sed -n 32,260p attempts/jernigan-2026-02.yaml
```

```
674 attempts/jernigan-2026-01.yaml
  1448 attempts/jernigan-2026-02.yaml
  2122 total
  outcome: partially_reproduced
  notebook: reproduce_jernigan_2026.ipynb
  output: claim:data-s1-unit-link
  measured:
  - 0.414
  - 0.24
  notes: 'By the criterion''s link (date and unit number), 635 of 794 set 1 table units (80.0%) and 233 of 311 set
    2 units (74.9%) have a dandiset unit of that id, and of those only 263 (41.4%) and 56 (24.0%) agree on the front
    wasp SI within 0.05; 228 table numbers exceed the file''s largest id. The table''s 9 units of 08Mar2022 have no
    file. Matched by selectivity indices instead, 763 set 1 units (96.1% of the table) and 298 set 2 units (95.8%)
    link with the front wasp SI within 0.05 (median difference 0.0000 and 0.0024); with the variant rule of all indices
    within 0.1, 754 (95.0%) and 292 (93.9%). Reading S(a) agrees best (front wasp SI within 0.05 for 98.5% of set
    1 units, against 85.2% for S(b) and 63.4% for S(c)). The outcome is partial by the letter of the criterion (50
    to 90% "matched or agree"), met on the share found and not on the share that agrees. The acceptance rule of the
    index link is weak by itself: 50.2% (set 1) and 46.7% (set 2) of table units pass it when matched to another session''s
    units, and the variant rule is not strict either (53.6% and 41.8%). The link rests on closeness over all indices
    (median largest difference 0.009, runner-up unit 0.052, other sessions 0.092 and 0.124), so single links can be
[... 212 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 260,520p attempts/jernigan-2026-02.yaml
```

```
- claim: fig3c-silhouette-and-scramble
  outcome: blocked
  blocked_by: metadata_insufficient
  notes: The count is over all 77 wasp cells; the set 3 and set 4 wasp cells cannot be found, as no unit is linked
    to a channel or neuropil and the set 3 units named in the preprint (media-3) carry no index to link them by. Among
    the 71 sets 1 and 2 wasp cells, 37 are co-selective for both.
  notebook: reproduce_jernigan_2026.ipynb
  output: claim:fig3c-silhouette-coselective
- claim: scramble-coselective-also-silhouette
  outcome: blocked
  blocked_by: metadata_insufficient
  notes: Depends on fig3c-scramble-coselective and fig3c-silhouette-and-scramble, which are blocked. Among the 71
    sets 1 and 2 wasp cells, no scramble co-selective cell lacks silhouette selectivity.
  notebook: reproduce_jernigan_2026.ipynb
  output: claim:fig3c-silhouette-coselective
- claim: fig3e-scramble-si-correlation
  outcome: reproduced
  notebook: reproduce_jernigan_2026.ipynb
  output: claim:fig3e-scramble-si-correlation
  notes: Over units r = 0.379 (282 set 1 lateral protocerebrum units, p = 4.7e-11) and 0.580 (1061 units, p = 1.7e-96).
[... 241 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 520,1200p attempts/jernigan-2026-02.yaml
```

```
<persisted-output>
Output too large (42.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/809226fc-e76b-4640-9a83-d4f7f40e4420/tool-results/bquyiykwx.txt

Preview (first 2KB):
    P(c), scaled or not), and the facial pattern space computed here 9 (first PC 32.1%); both are within 8.1 to 11.
    The face part rests on that computation (cell facial-pattern-space).
  deviations:
  - Units are the preprint table's (reading U(b)), linked to the dandiset by selectivity indices (one-to-one assignment
    on all indices, kept when the front wasp SI agrees within 0.05), as the dandiset's unit ids are not the paper's
    unit numbers (data-s1-unit-link).
  - Wasp 19 (sub-EXP2-4-18) is left out, as its stimulus onsets cannot be aligned; set 1 has 16 usable wasps.
  - 'The facial pattern space is computed from the dandiset''s own stimulus images by the procedure of Tumulty et
    al. (ref. 31, doi:10.1016/j.cub.2023.11.032), which the Methods follow, in Python in place of patternize: each
    pixel is assigned to the nearest of three colours (black, brown, yellow) of a palette taken from the images, the
    three binary rasters of the 30 faces (body 1, wasp 4''s file) go through one centred PCA, and distances are Euclidean
    over the PCs significant by parallel analysis (7). Assumed, as Data S5 is not available: the alignment is the
    identity (the images were made "with standardized face, antenna, eyes, and thorax positioning"), the mask is the
    pixels that differ between faces, the palette is the three commonest pixel values, and the parallel analysis is
    a plain permutation of pixels over faces. The PC count to 75% is 7 to 9 in the five other spaces shown (yellow
    alone gives 7, outside the range).'
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 535,760p attempts/jernigan-2026-02.yaml
```

```
alone gives 7, outside the range).'
  assumed: true
- claim: fig5f-mantel-neural-face
  outcome: not_reproduced
  notebook: reproduce_jernigan_2026.ipynb
  output: claim:fig5f-mantel-neural-face
  measured: 0.025
  notes: Over the 33 set 1 wasp cells, R lies between -0.032 and 0.060 over the six readings (P(b), P(c); all PCs,
    PCs to 75%, first 3), p 0.25 to 0.64, against R = 0.28 and p = 0.002. Under P(b) with all PCs R = 0.025 under
    all five seeds (p 0.379). The result is conditional on the facial pattern space computed here. Over 18 face distance
    matrices (six spaces, three choices of face PCs) and the six neural readings, none of 108 tests has p < 0.05 (R
    -0.164 to 0.140).
  deviations:
  - Units are the preprint table's (reading U(b)), linked to the dandiset by selectivity indices (one-to-one assignment
    on all indices, kept when the front wasp SI agrees within 0.05), as the dandiset's unit ids are not the paper's
    unit numbers (data-s1-unit-link).
  - Wasp 19 (sub-EXP2-4-18) is left out, as its stimulus onsets cannot be aligned; set 1 has 16 usable wasps.
  - 'The facial pattern space is computed from the dandiset''s own stimulus images by the procedure of Tumulty et
    al. (ref. 31, doi:10.1016/j.cub.2023.11.032), which the Methods follow, in Python in place of patternize: each
    pixel is assigned to the nearest of three colours (black, brown, yellow) of a palette taken from the images, the
[... 206 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 760,1010p attempts/jernigan-2026-02.yaml
```

```
only by a '_sil' suffix of the stimulus name, and three categories not in the paper (antennaless, face_sil, antennaless_sil)
    are undescribed; photos are 'wasp' and scrambles 'random'.
  versions:
  - 0.261027.1550
  notebook: reproduce_jernigan_2026.ipynb
  output: finding-set2-categories
- kind: other
  about: data
  severity: minor
  statement: Stimulus onsets are 1.4 s apart in the set 3 and set 4 files (800 ms of grey), where the Methods state
    1200 ms of grey between images for all sets; sets 1 and 2 have 1.8 s.
  versions:
  - 0.261027.1550
  notebook: reproduce_jernigan_2026.ipynb
  output: finding-onset-spacing
- kind: metadata_error
  about: data
  severity: minor
  notebook: reproduce_jernigan_2026.ipynb
  output: finding-scramble-names
[... 231 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1010,1448p attempts/jernigan-2026-02.yaml
```

```
response: Outcome changed from not_reproduced to partially_reproduced, as the part on shapes holds. It still rests
      on the reading of within 10%.
  - claim: fig4c-scramble-not-size-color
    agrees: true
    outcome: reproduced
    reason: 1/33 significant uncorrected, 0 after correction.
    response: No change of outcome.
  - claim: fig4d-scramble-si-declines
    agrees: true
    outcome: partially_reproduced
    reason: Scramble SI is lower than both (p < 1e-8). After its peak, the scramble curve is below both in only 12
      of 25 bins. Per-cell agreement is 4/33.
    response: No change of outcome. The category by time interaction, splines of 4 to 16 df, a penalised spline of
      mgcv's default kind and the observed means per bin are added, and the wording no longer rests on one spline.
  - claim: fig4f-scramble-u-shape
    agrees: true
    outcome: blocked
    reason: Set 4 wasp cells and unit 90 cannot be identified.
    response: No change of outcome. The notes now say that media-3 lists 29 set 3 units by number, with no index to
      link them by, and that the electrodes have locations but the units no channel.
[... 419 more lines not kept]
```

**Agent calls Bash**

```bash
git rev-parse --is-shallow-repository; git log --oneline | head; git remote -v | sed 's#//[^@/]*@#//#'; git show --stat HEAD | head -30; grep -rn "earlier-entry" --include=* . -l 2>/dev/null | grep -v '^./.git/' | head; cat tools/blind.sh; ls docs docs/agents
```

```
true
b699db3d Agent run on jernigan-2026: author-revise-3 (success)
origin	https://github.com/encorescience/encore-registry (fetch)
origin	https://github.com/encorescience/encore-registry (push)
commit b699db3dbb7b539626760f39cd9a9672e39d5e1a
Author: github-actions[bot] <github-actions[bot]@users.noreply.github.com>
Date:   Tue Dec 29 01:40:58 2026 +0000

    Agent run on jernigan-2026: author-revise-3 (success)
    
    Run: https://github.com/encorescience/encore-registry/actions/runs/52424187424
    
    Account: unverified

 .github/ISSUE_TEMPLATE/author-response.yml         |    88 +
 .github/ISSUE_TEMPLATE/outside-attempt.yml         |    39 +
 .github/ISSUE_TEMPLATE/outside-run.yml             |    22 +
 .github/ISSUE_TEMPLATE/run-request.yml             |    40 +
 .github/workflows/attempt-sequence.yml             |   149 +
 .github/workflows/attempt.yml                      |    63 +
[... 146 more lines not kept]
```

**Agent**

The checkout is a one-commit clone and `earlier-entry/` is empty, so I'll check what else holds the earlier attempt's code.

**Agent calls Bash**

```bash
date -u; ls -la transcripts/jernigan-2026 transcripts/jernigan-2026/*/ questions/jernigan-2026* claims* paper paper/* 2>/dev/null | head -80; git ls-files | grep -i jernigan; git status --short | head -20
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat docs/agents/reconcile.md | head -120; grep -n "earlier-entry\|fetch-depth\|unshallow\|reconcile" -r .github/workflows tools --include=*.yml --include=*.sh --include=*.py | head -40
```

```
You reconcile a repeat attempt in the reproduction registry, checked out in the current directory. Read docs/protocol.md, "Repeat attempts", first. Attempt `{attempt}` on paper `{key}` (data: {dataset}; entry `entries/{entry}`, dataset version {version}) was made blind: its author did not see `{earlier}` (made on version {earlier_version}). Its record is `attempts/{earlier}.yaml`. Its entry is `entries/{earlier_entry}` as it was when that record was last changed: `c=$(git log -1 --format=%H -- attempts/{earlier}.yaml)`, then `git show $c:entries/{earlier_entry}/<file>`. Both have been through their verification rounds. Your job is to say how the two compare, in a `reconciliation` block of `attempts/{attempt}.yaml` (its schema is in `schemas/attempt.schema.json`). Do not change the outcomes, statements or notes that the blind attempt recorded, its claims file or its notebooks.

1. Run `tools/blind.sh audit {folder}`. It prints the lines of this attempt's author transcripts that point at an earlier attempt. Read each in context. Set `blind: true` if the author never saw an earlier attempt's results, else `blind: false` with what it saw under `blind_note`.
2. For each finding of `{earlier}`, in order (`finding` is its number, from 1), decide whether one of `{attempt}`'s findings reports the same problem: the same files, fields or values, not only the same kind. If so, set `status` to `still_present` or `partly_fixed`, and `now` to that finding's number in `{attempt}`. If not, check the earlier finding directly on version {version}, in a new notebook `entries/{entry}/earlier_findings.ipynb` (add it to `entry.yaml`, one short section per finding, each opening with the earlier statement, and lock, check and run the entry). Then:
   - `fixed`, when the check shows the problem is gone;
   - `still_present`, when it is still there: add it to `{attempt}`'s findings with `found: on_prompt` and a statement in the protocol's usual style, and point `now` at it;
   - `not_checked`
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
timeout 300 git fetch --deepen=50 origin attempt/jernigan-2026 2>&1 | tail -5; git log --oneline FETCH_HEAD -- attempts/jernigan-2026-01.yaml entries/jernigan-2026 | head -20
```

```
From https://github.com/encorescience/encore-registry
 * branch              attempt/jernigan-2026 -> FETCH_HEAD
b699db3d Agent run on jernigan-2026: author-revise-3 (success)
1d0e0a11 Agent run on jernigan-2026: author-revise-2 (success)
27843a7e Agent run on jernigan-2026: author-revise-1 (success)
8401e155 jernigan-2026: read the preprint's tables from PubMed Central
40e96cc6 Agent run on jernigan-2026: author (success)
a74064a5 Agent run on jernigan-2026: author (failure)
```

**Agent**

The repo's own remote had the missing history, so deepening the clone fixes this. Next I'll find the earlier entry.

**Agent calls Bash**

```bash
git log --format='%h %ad %s' --date=iso -15 -- attempts/jernigan-2026-01.yaml; echo; git log --format='%h %ad %s' --date=iso -30 -- entries/jernigan-2026 questions/jernigan-2026.yaml; git rev-parse --is-shallow-repository; c=$(git log -1 --format=%H -- attempts/jernigan-2026-01.yaml); echo $c; git ls-tree -r --name-only $c | grep jernigan
```

```
a74064a5 2026-12-09 07:15:31 +0000 Agent run on jernigan-2026: author (failure)

b699db3d 2026-12-29 01:40:58 +0000 Agent run on jernigan-2026: author-revise-3 (success)
1d0e0a11 2026-12-29 00:18:42 +0000 Agent run on jernigan-2026: author-revise-2 (success)
27843a7e 2026-12-28 23:04:38 +0000 Agent run on jernigan-2026: author-revise-1 (success)
8401e155 2026-12-27 19:07:34 -0500 jernigan-2026: read the preprint's tables from PubMed Central
40e96cc6 2026-12-11 09:50:24 +0000 Agent run on jernigan-2026: author (success)
a74064a5 2026-12-09 07:15:31 +0000 Agent run on jernigan-2026: author (failure)
true
a74064a56822dadb371dce333b4bda25a47483ab
attempts/jernigan-2026-01.yaml
claims/jernigan-2026.yaml
entries/jernigan-2026/README.md
entries/jernigan-2026/entry.yaml
entries/jernigan-2026/inputs/preprint-media-1.csv
entries/jernigan-2026/inputs/preprint-media-2.csv
entries/jernigan-2026/inputs/preprint-media-4.csv
entries/jernigan-2026/inputs/preprint-media-5.csv
entries/jernigan-2026/reproduce_jernigan_2026.ipynb
entries/jernigan-2026/requirements.in
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
c=a74064a56822dadb371dce333b4bda25a47483ab; cat .git/shallow | head; git log --oneline | wc -l; git show --stat $c | head -60; git log --oneline -3 $c; git diff --stat $c HEAD -- attempts/jernigan-2026-01.yaml claims/jernigan-2026.yaml papers/datasets/jernigan-2026.yaml; grep -n "^verif\|^outcomes\|^findings\|^propos" attempts/jernigan-2026-01.yaml
for f in $(git ls-tree -r --name-only $c entries/jernigan-2026); do o=earlier-entry/${f#entries/jernigan-2026/}; mkdir -p $(dirname $o); git show $c:$f > $o; done; ls -R earlier-entry; git check-ignore earlier-entry; git status --short earlier-entry
git show $c:transcripts/jernigan-2026/author-report.md
```

```
00b9031870b8c75861156085cefc8c0131875177
0137501fa81861796df7584fc944658a27239be2
05317e86d270e2b85cf75848238cfb12c2bbb2e1
0621bbda3a070a0c891500b249804c6cf2af7c53
062ff4483f53caac0a60fa38ae99b662b4227478
0e906133e5578d657494c5571f4d60b93292ab72
0eb435e79396283d72b1242abbd28dc2ae5341c3
0ec0ad9a10548b5acea0cb6dee465bd04fe89f9c
0f996b7d1e027e1f0c11197ee23625f7026deec5
0fc026b322c05eb96ae93eea62299ec018de4b24
60
commit a74064a56822dadb371dce333b4bda25a47483ab
Author: github-actions[bot] <github-actions[bot]@users.noreply.github.com>
Date:   Wed Dec 9 07:15:31 2026 +0000

    Agent run on jernigan-2026: author (failure)
    
    Run: https://github.com/encorescience/encore-registry/actions/runs/48238946605
    
    Account: verified
[... 84 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/jernigan-2026/author-report.md transcripts/jernigan-2026/author-revise-*-report.md; head -80 transcripts/jernigan-2026/author.md; sed -n 2715,2735p transcripts/jernigan-2026/author.md | cut -c1-600; sed -n 520,560p transcripts/jernigan-2026/author-revise-2.md | cut -c1-800
```

```
## Report: jernigan-2026, attempt 02 (blind repeat)

The entry is at `entries/jernigan-2026/`, the record at `attempts/jernigan-2026-02.yaml`, and the handover package was built. `tools/entry.py check` reports 0 errors, and the notebook runs clean in 282 s. I did not see any earlier attempt on this paper.

### 1. Outcomes per claim

There are 45 claims: 12 reproduced, 5 partially reproduced, 13 not reproduced and 15 blocked.

| Claim | Outcome |
|---|---|
| data-s1-unit-link | Not reproduced (the criterion links by unit number, and that fails) |
| methods-unit-counts | Partially reproduced (wasp counts and set 1/2 unit counts match; sets 3/4 cannot be counted) |
| fig1-example-units | Reproduced |
| fig2a-other-categories-near-zero | Reproduced (sets 1 and 2 only) |
| fig2b-body-context-unit | Reproduced (t = 14.03 against 14.08) |
| figs4-body-context-population | Partially reproduced |
| fig2g-localization-set1 | Reproduced (45 / 33 / 11 against 47 / 35 / 11; rests on an assumption) |
| wasp-cell-count | Partially reproduced (33 set 1 wasp cells; sets 3/4 cannot be counted) |
| figs5-tip-of-shank | Not reproduced |
| fig3d-silhouette-si-correlation, fig3e-scramble-si-correlation | Reproduced |
[... 294 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/jernigan-2026/wasp.py; cat entries/jernigan-2026/entry.yaml; diff <(cat earlier-entry/wasp.py) entries/jernigan-2026/wasp.py | grep -c .; cat claims/jernigan-2026.yaml
```

```
<persisted-output>
Output too large (79.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/809226fc-e76b-4640-9a83-d4f7f40e4420/tool-results/bp8ripkhc.txt

Preview (first 2KB):
"""Loading and measures for Jernigan et al. (2026) on dandiset 000578.

Streams the NWB files of the pinned version with remfile and h5py, and reads
only the stimulus table and the units' spike times (the raw voltage traces and
the stimulus videos are not read).

Where the parameters come from:
- Total response window 0 to 1080 ms after onset: STAR Methods, "Stimulus
  category selectivity" and "Quantification and Statistical Analyses".
- Selectivity index (SI): STAR Methods, "Stimulus category selectivity". The
  handling of front wasp, front silhouette and scramble follows the readings
  S(a), S(b), S(c) of the claims file.
- Net rate: STAR Methods, "Quantification and Statistical Analyses" (mean rate
  in the 40 ms before onset over the session, subtracted per trial).
- Peak window: chosen by hand per unit in the paper and not given; the readings
  P(b) (0 to 600 ms) and P(c) (200 ms centred on the peak of the mean front wasp
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml
a,b=[yaml.safe_load(open(f'attempts/jernigan-2026-0{i}.yaml')) for i in(1,2)]
B={o['claim']:o for o in b['outcomes']}
print(set(B)^{o['claim'] for o in a['outcomes']})
C={c['id']:c for c in yaml.safe_load(open('claims/jernigan-2026.yaml'))['claims']} 
for o in a['outcomes']:
    n=B[o['claim']]
    if n['outcome']!=o['outcome']:
        print('=====',o['claim'],o['outcome'],'->',n['outcome']); print(yaml.safe_dump(C[o['claim']],width=200))
E
git log --format='%h %ad %s' -- claims/jernigan-2026.yaml docs/protocol.md| head; grep -n "^Version" docs/protocol.md; git show 40e96cc6:docs/protocol.md | grep ^Version
grep -n "earlier-entry" -r tools docs .gitignore transcripts/yang-2025/reconcile.md | head
grep -nE "WebFetch|WebSearch|curl|attempts/|transcripts/|jernigan-2026-01|earlier" transcripts/jernigan-2026/author*.md | cut -c1-220 | head -120
```

```
set()
===== data-s1-unit-link reproduced -> partially_reproduced
criterion: Units are matched by recording date and unit number (CellID date_unit) to the dandiset's sessions and unit ids. The link holds (reproduced) when at least 90% of the table's units are found and,
  for those, the front wasp SI computed here (0 to 1080 ms, reading S(a)) is within 0.05 of the table's front_wasp_index (set 1) or wasp_pic_index (set 2) for at least 90% of units. Partially reproduced
  when 50 to 90% are matched or agree. The other readings of S are shown; the one that agrees best is used by the claims that cite reading U(b).
data: with_labels
id: data-s1-unit-link
kind: link
source: Supplementary Data S1 (preprint version, paper/...supp-media-1.csv and -2.csv); Data and code availability
statement: The dandiset's units for stimulus sets 1 and 2 can be matched to the units of the paper's per-unit selectivity table (preprint version, media-1 and media-2), and the front wasp SI computed from
  the dandiset agrees with the table's.

===== methods-unit-counts blocked -> partially_reproduced
criterion: Count units and subjects per stimulus set under reading U (a, else b). The stimulus set of a session is taken from the dandiset's session metadata. The preprint Table S1 (media-5) lists 18 set
  1 wasps; if the dandiset holds 18, the count is reported both ways.
expected:
- quantity: visually responsive units, all sets
  tolerance: 161.6
  value: 1616
- quantity: wasps, all sets
[... 216 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
for p in ['schemas/attempt.schema.json']:
    s=json.load(open(p))
    def f(o,path=''):
        if isinstance(o,dict):
            for k,v in o.items():
                if k in('reconciliation','found','versions'): print(path,k,json.dumps(v,indent=1))
                f(v,path+'/'+k)
    f(s)
E
grep -n "reconciliation:" -A60 attempts/yang-2025-02.yaml attempts/churchland-2012-02.yaml | head -150; grep -ln "earlier_findings" entries/*/entry.yaml
```

```
/properties/findings/items/properties found {
 "description": "How the finding was found. Unset: by the attempt itself. `on_prompt`: by the reconcile step of a repeat attempt, which checked a finding of the earlier attempt that this one, made blind, did not report (docs/protocol.md, \"Repeat attempts\").",
 "enum": [
  "on_prompt"
 ]
}
/properties/findings/items/properties versions {
 "description": "For a finding about the data: the versions of the dataset the finding was seen in, as the archive names them (0.240503.0152). Unset: the version the attempt read. Give it when the finding was seen in another version, such as the one the paper cites, and list the version the attempt read too if the finding is there as well. With several `datasets`, the versions are of the one dataset the finding names.",
 "type": "array",
 "minItems": 1,
 "uniqueItems": true,
 "items": {
  "type": "string",
  "minLength": 1
 }
}
/properties reconciliation {
 "description": "A repeat attempt's comparison with the attempt before it, written by the reconcile step once this attempt, made blind, has been verified (docs/protocol.md, \"Repeat attempts\"). A finding of this attempt that no item of `findings` points at is new.",
 "type": "object",
 "additionalProperties": false,
[... 292 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
nb=json.load(open('earlier-entry/reproduce_jernigan_2026.ipynb'))
for i,c in enumerate(nb['cells']):
    t=c['metadata'].get('tags')
    out=''.join(''.join(o.get('text',o.get('data',{}).get('text/plain',''))) for o in c.get('outputs',[]))
    print(f'#### {i} {c["cell_type"]} {t}\n'+''.join(c['source'])+'\n---OUT\n'+out[:3500])
E
```

```
<persisted-output>
Output too large (79.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/809226fc-e76b-4640-9a83-d4f7f40e4420/tool-results/by38qcidi.txt

Preview (first 2KB):
#### 0 markdown None
# Reproducing Jernigan et al. (2026) from dandiset 000578

Paper: Jernigan, Freiwald and Sheehan, "Neural correlates of facial recognition in a social wasp", Cell (2026),
doi:10.1016/j.cell.2026.10.052. Claims: `claims/jernigan-2026.yaml`, written from the accepted author manuscript
(PMC13795034) and five supplementary tables of the bioRxiv preprint (doi:10.1101/2024.04.11.589095); the Cell
supplement (Data S1 to S9, Tables S1 to S3) was not supplied.

Dataset: DANDI:000578, version 0.261027.1550 (doi:10.48324/dandi.000578/0.261027.1550). The paper cites the
dandiset by its identifier and links the draft; it names no version. 0.261027.1550 is the only published
version (2026-10-27; its release note says only the funding information changed), so it is pinned.

Outside input: the preprint's per-unit tables (media-1, media-2), its Table S1 (media-5) and Table S2 (media-4),
kept in `inputs/` with their sha256, as bioRxiv refuses scripted downloads. They give the visually responsive
units, their neuropil and depth (claims, readings U(b) and L(b)), which the dandiset does not record.

[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cat earlier-entry/wasp.py
```

```
"""Loading dandiset 000578 (Jernigan et al. 2026, Cell) and the measures of the paper.

Sources of parameters. "Methods" is the STAR Methods of doi:10.1016/j.cell.2026.10.052 (paper/...txt in
the registry's checkout); "claims" is claims/jernigan-2026.yaml, whose readings (S, U, L, P, N, Z) are
named in its header.

- Total response window 0 to 1080 ms after onset: Methods, "Quantification and Statistical Analyses"
  ("total response window rates (0 to 1080 ms)").
- Net rate: the rate minus the session mean rate in the 40 ms before onset (Methods, same paragraph;
  defined there for stimulus set 4, reading N(a) of the claims for set 1).
- Selectivity index (SI): Methods, "Stimulus category selectivity"; which categories enter it is
  reading S of the claims (functions `si_table` and `SI_READINGS`).
- 10 ms bins for the peak window: the Methods' PSTH bin ("binned every 10 ms", "Within neuron stimulus
  category response differences"); the 200 ms peak window width of reading P(c) is the claims'.
- Visually responsive units and their neuropil: the preprint's per-unit tables (doi:10.1101/2024.04.11.589095,
  supplementary media-1 and media-2), shipped in inputs/ with their sha256 (reading U(b) and L(b)).
"""
import hashlib
import json
from pathlib import Path
[... 360 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/show.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1])); keys=sys.argv[2:]
for i,c in enumerate(nb['cells']):
    t=c['metadata'].get('tags') or []
    if any(k in ' '.join(t) for k in keys) :
        for j in (i-1,i,i+1):
            c=nb['cells'][j] if j<len(nb['cells']) else None
            if not c or (j!=i and c['cell_type']!='markdown'): continue
            out=''.join(''.join(o.get('text',o.get('data',{}).get('text/plain',''))) for o in c.get('outputs',[]))
            print(f'#### {j} {c["cell_type"]} {c["metadata"].get("tags")}\n'+''.join(c['source'])[:6000]+'\n---OUT\n'+out[:4500])
E
python $TMPDIR/show.py earlier-entry/reproduce_jernigan_2026.ipynb data-s1 fig2g figs5 figs6b
python - <<'E'
import json
for f in('earlier-entry','entries/jernigan-2026'):
    print(f);print([(i,c['metadata'].get('tags')) for i,c in enumerate(json.load(open(f+'/reproduce_jernigan_2026.ipynb'))['cells']) if c['metadata'].get('tags')])
E
```

```
#### 12 markdown None
## data-s1-unit-link

> The dandiset's units for stimulus sets 1 and 2 can be matched to the units of the paper's per-unit
> selectivity table (preprint version, media-1 and media-2), and the front wasp SI computed from the dandiset
> agrees with the table's.

The criterion matches by recording date and unit number. The dates map to sessions through the preprint's
Table S1 (media-5). The unit numbers do not: the files number their units 0..N-1 and the table's numbers run
past N (below), so a unit is found by its published SI values. The match uses the SI columns other than front
wasp (and the side views); the front wasp SI, which the claim compares, is left out of the matching. A unit is
found when its match differs by less than 0.05 on every matching column (0.02 shown as a variant).
---OUT

#### 13 code ['claim:data-s1-unit-link']
dates = wasp.experiment_dates()
link_rows = []
for set_no in (1, 2):
    T = wasp.table_units(set_no)
    for date, g in T.groupby("date"):
[... 137 more lines not kept]
```

**Agent calls Bash**

```bash
python $TMPDIR/show.py earlier-entry/reproduce_jernigan_2026.ipynb scramble-coselective scramble-mantel finding- unit-counts sanity
```

```
#### 2 markdown None
## Data check
---OUT

#### 3 code ['sanity']
files = wasp.assets()
summ = {}
for key in sorted(files):
    summ[key] = wasp.session_summary(files[key]["asset_id"])
rows = []
for key, s in summ.items():
    gaps = np.diff(s["onsets"])
    rows.append(dict(folder=key, session=s["session_id"], set=wasp.stimulus_set(s["subject"]), subject=s["subject"].split(" from")[0],
                     units=s["n_units"], unit_columns=s["unit_columns"], trials=s["n_trials"],
                     onset_first=round(float(s["onsets"].min()), 2), onset_last=round(float(s["onsets"].max()), 2),
                     median_gap=round(float(np.median(gaps)), 3), zero_gaps=int(np.sum(gaps == 0)),
                     duration_median=round(float(np.median(s["offsets"] - s["onsets"])), 3),
                     last_spike=round(s["last_spike"], 1), interval_says=s["interval_description"].split("presented ")[-1][:16],
                     locations=",".join(x for x in s["electrode_locations"] if x)))
survey = pd.DataFrame(rows).sort_values(["set", "session"]).reset_index(drop=True)
[... 161 more lines not kept]
```

**Agent calls Bash**

```bash
python $TMPDIR/show.py entries/jernigan-2026/reproduce_jernigan_2026.ipynb claim:data-s1 claim:fig2g claim:figs5 claim:wasp-cell
```

```
#### 15 markdown None
## data-s1-unit-link

> The dandiset's units for stimulus sets 1 and 2 can be matched to the units of the paper's per-unit
> selectivity table (preprint version, media-1 and media-2), and the front wasp SI computed from the
> dandiset agrees with the table's.

The criterion matches by recording date and unit number (CellID date_unit) to the dandiset's unit ids.
As a variant, used by every later claim (reading U(b)), the table's units are matched to the dandiset's
by their selectivity indices: each table unit is assigned to the dandiset unit of the same session whose
indices, all of them, differ least (largest absolute difference; a one-to-one assignment). A unit is
taken as linked when its front wasp SI then agrees with the table's within 0.05, the criterion's own
tolerance. A variant takes it as linked when the largest difference over all indices is at most 0.1
(0.05 and 0.15 also shown); the counts of fig2g and wasp-cell-count are given under both, and the claims on
set 1 wasp cells are repeated without the doubtful links near the end (cell `strict-link`). To show how much the
acceptance rule says by itself, the same matching is run between table units and the units of other sessions.
Wasp 19's units cannot be linked, as its stimulus table cannot be aligned. SI here is computed from the
dandiset with the 0 to 1080 ms window under each reading of S.
---OUT

[... 223 more lines not kept]
```

**Agent calls Bash**

```bash
python $TMPDIR/show.py entries/jernigan-2026/reproduce_jernigan_2026.ipynb claim:figs6b claim:scramble-mantel claim:figs4 claim:fig2b finding- sanity claim:methods
```

```
<persisted-output>
Output too large (44.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/809226fc-e76b-4640-9a83-d4f7f40e4420/tool-results/bwdpa2aht.txt

Preview (first 2KB):
#### 4 markdown None
## Data check
---OUT

#### 5 code ['sanity']
def trial_table(sub):
    with wasp.open_nwb(sub) as f:
        st = f["intervals/stimulus_timing"]
        t = pd.DataFrame({c: wasp._dec(st[c][:]) for c in ("start_time", "stop_time")})
        nu = len(f["units/id"])
        sp = f["units/spike_times"]
        last_spike = float(sp[sp.shape[0] - 1]) if sp.shape[0] else np.nan
        es = f["acquisition/ElectricalSeries"]
        dur = es["data"].shape[0] / es["starting_time"].attrs["rate"]
        ucols = list(f["units"].keys())
    return sub, t, nu, dur, ucols
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 60,420p entries/jernigan-2026/wasp.py; cat entries/jernigan-2026/entry.yaml entries/jernigan-2026/requirements.in; cat questions/jernigan-2026.yaml
```

```
if a["path"].endswith(".nwb"):
                out[a["path"].split("/")[0]] = a
        url, params = j["next"], None
    return out


def open_nwb(subject):
    a = assets()[subject]
    s3 = requests.head(f"{API}/assets/{a['asset_id']}/download/", allow_redirects=True, timeout=60).url
    return h5py.File(remfile.File(s3), "r")


def electrodes(subject):
    """Location and depth along the shank (y, um) of each electrode, sorted by y."""
    with open_nwb(subject) as f:
        el = f["general/extracellular_ephys/electrodes"]
        d = pd.DataFrame({"location": _dec(el["location"][:]), "y": el["y"][:]})
    return d.sort_values("y", kind="stable").reset_index(drop=True)


[... 333 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; ls executed 2>/dev/null | head; ls -la executed/jernigan-2026 2>/dev/null; grep -n -i "partially\|depends_on\|blocked too\|partly test\|absence\|summary values\|severity\|minor\b" docs/protocol.md | cut -c1-260 | head -80; python tools/entry.py --help | head -30; ls .venv ~/.venv 2>/dev/null | head; which uv python jupytext
```

```
Exit code 1
Tue Dec 29 01:57:51 UTC 2026
137:   - For a claim of absence ("no difference", "did not change"), the
141:     several readings does not apply: absence is judged on the paper's test
151:   - `depends_on`: the claims whose result this one uses, such as the cells
264:     link claim in `depends_on`, so it is blocked when the link fails. When
521:  - `partially_reproduced`: the effect is present but weaker, or holds only in
576:  Give each finding about the data its `severity`: how much it harms someone
580:  | `severity` | Meaning | Examples |
584:  | `minor` | The problem is evident from the values, or easy to work around. | A wrong unit label or conversion factor (volts that hold millivolts, meters that hold centimetres, degrees that hold radians). A small difference in counts. A missing descripti
590:  run to see it and to check their fix. A `minor` finding has one where a few
604:  A wrong unit is `minor` however large the factor, because the values show
612:  `agrees`, the `severity` the verifier would give where it differs, and its
634:If any outcome is `not_reproduced` or `partially_reproduced`, the entry's
702:  still present (added to the record's findings with its `severity` and
usage: entry.py [-h] [--output-dir OUTPUT_DIR] [--timeout TIMEOUT]
                [--max-minutes MAX_MINUTES] [--fresh] [--python PYTHON]
                [--before BEFORE]
                {lock,check,run,all,handover,upgrade-python,hash}
                entry [entry ...]
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,40p entries/yang-2025/earlier_findings.ipynb; grep -n "earlier_findings" -B3 -A6 entries/yang-2025/entry.yaml entries/churchland-2012/entry.yaml; grep -n -i "earlier_findings\|lock\b\|finding statement\|statement" docs/protocol.md | head -40; sed -n 1,40p entries/jernigan-2026/README.md; python - <<'E'
import json
nb=json.load(open('entries/jernigan-2026/reproduce_jernigan_2026.ipynb'))
print(nb['metadata'])
for c in nb['cells'][:4]: print('####',c['cell_type'],c['metadata']); print(''.join(c['source'])[:2500])
E
```

```
{
 "cells": [
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": "# Earlier findings on dandiset 001212, checked again\n\nThe reconcile step of attempt `yang-2025-02` (docs/protocol.md, \"Repeat attempts\") checks here,\non DANDI:001212 version `0.241023.0931` (doi:10.48324/dandi.001212/0.241023.0931), the findings\nof the earlier attempt `yang-2025-01` that `yang-2025-02`, made blind, did not report. Its other\nfindings are reported by `yang-2025-02` itself and are not repeated here. Only the files' metadata\nand the epochs named in the checks are read, streamed from the archive with the helpers of\n`yang.py`.",
   "id": "c00"
  },
  {
   "cell_type": "code",
   "metadata": {
    "tags": [
     "sanity"
    ]
   },
   "execution_count": null,
   "outputs": [],
   "source": "import re\nimport collections\nimport pandas as pd\nimport yang\n\n\ndef text(v):\n    \"\"\"A string from an HDF5 scalar or one-element array of bytes.\"\"\"\n    return (v[0] if getattr(v, \"shape\", ()) else v).decode()\n\n\npd.set_option(\"display.width\", 160)\npd.set_option(\"display.max_rows\", 200)\nassets = yang.list_assets()\nmeta = []\nfor a in assets:\n    with yang.open_asset(a[\"asset_id\"]) as f:\n        g = f[\"general\"]\n        el = g[\"extracellular_ephys/electrodes\"]\n        meta.append(dict(group=a[\"group\"], rat=a[\"rat\"], index=a[\"index\"], kind=a[\"kind\"], site=a[\"site\"],\n                         asset_id=a[\"asset_id\"], start=text(f[\"session_start_time\"][()])[:10],\n                         epochs=list(f[\"acquisition\"].keys()),\n                         labels=tuple(x.decode() for x in el[\"group_name\"][:]),\n                         locations=tuple(x.decode() for x in el[\"location\"][:]),\n                         age=text(g[\"subject/age\"][()]), weight=text(g[\"subject/weight\"][()])))\nmeta = pd.DataFrame(meta)\nprint(\"dandiset\", yang.DANDISET, \"version\", yang.VERSION, \"|\", len(meta), \"files,\",\n      int(meta.epochs.apply(len).
[... 188 more lines not kept]
```

**Agent**

Reading the protocol passages that govern the label disputes, and running a venv for both entries.

**Agent calls Bash**

```bash
sed -n 130,170p docs/protocol.md; echo ------; sed -n 245,300p docs/protocol.md; echo -----; sed -n 505,634p docs/protocol.md; cat papers/datasets/jernigan-2026.yaml | head -40; grep -n "^#" claims/jernigan-2026.yaml | head -70; free -g; nproc
```

```
is chosen), the criterion names the readings the paper's text allows,
     before the analysis, and the notebook runs each of them. The outcome is
     the one they all give; when they give different outcomes, the author
     adopts the reading the paper best supports, as an assumption, or blocks
     the claim as `methods_underspecified` when no choice is defensible
     (author, step 1.6), with every result shown. An outcome that rests on a
     choice the paper does not make is marked as resting on an assumption.
   - For a claim of absence ("no difference", "did not change"), the
     criterion names the test and threshold the paper used. The claim is
     reproduced when that test does not find the effect and not reproduced
     when it does; give the size of the effect either way. The rule for
     several readings does not apply: absence is judged on the paper's test
     alone, as written, even when the test mixes in a condition that does
     not belong (show the cleaner test as a variant).
   - If a criterion turns out unable to decide (two candidates tied), break
     the tie as the paper's methods or code imply, record it as a deviation,
     and show the other result.
   - `data`: what the paper's test of the finding uses, from the paper:
     `dataset` (the default: the data the paper describes recording),
     `with_labels`, `with_inputs` or `elsewhere` (step 4, and author, step
[... 291 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q --python 3.13 v && uv pip install -q --python v/bin/python -r $OLDPWD/entries/jernigan-2026/requirements.lock.txt nbclient ipykernel nbformat 2>&1 | tail -5; ls v/bin | head -30; diff $OLDPWD/entries/jernigan-2026/requirements.in $OLDPWD/earlier-entry/requirements.in
```

```
activate
activate.bat
activate.csh
activate.fish
activate.nu
activate.ps1
activate.xsh
activate_this.py
deactivate.bat
debugpy
debugpy-adapter
f2py
fonttools
idna
ipython
ipython3
jsonschema
jupyter
jupyter-execute
jupyter-kernel
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 70,150p claims/jernigan-2026.yaml; grep -n -i "blocked claim\|depends on a claim\|dependen" docs/protocol.md docs/agents/*.md | head -20
```

```
#      being directly contrasted against each other" and "treated ... as a single response
#      category when they were the non-target categories". Readings: (a) for a target among those
#      three, the other two are left out; for any other target, the three are pooled as one
#      non-target category; (b) as (a), but for a target among the three the other two are pooled
#      as one non-target category; (c) all categories separate (the Methods say no finding changes).
#      For set 2 the front wasp category is (a) the photos or (b) the patterns; set 3 leaves out
#      arthropod silhouettes and human faces; set 4 uses its core categories.
#   L. Where a unit is. The paper localized units by the stained tract (histology) and the channel
#      position. Readings: (a) the neuropil or region the dandiset records per unit or electrode;
#      (b) the est_neuropil column of the preprint table (media-1; "CB" read as central brain, the
#      lateral protocerebrum near the optic glomeruli), for set 1. The lateral protocerebrum for
#      sets 2 to 4 is taken as the dandiset records it.
#   P. The peak window. Chosen by hand per unit and not given. Readings: (a) a window the dandiset
#      records per unit; (b) the whole 'on' period, 0 to 600 ms; (c) a 200 ms window centred on the
#      peak of the unit's mean PSTH (10 ms bins) over front wasp trials within 0 to 600 ms (the
#      width is chosen here, not by the paper).
#   N. Net rate for sets 1 to 3, named but defined only for set 4. Readings: (a) the set 4
#      definition (session mean of the 40 ms before onset subtracted); (b) the total response
#      rate without subtraction.
#   Z. z-scored rate. Readings: (a) each unit's per-trial rates z-scored over all its trials of the
[... 70 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > ex.py <<'E'
import nbformat,sys,time
from nbclient import NotebookClient
src,cwd,dst=sys.argv[1:4]
nb=nbformat.read(src,4);t=time.time()
c=NotebookClient(nb,timeout=3600,kernel_name='python3',resources={'metadata':{'path':cwd}},allow_errors=True)
c.execute(); nbformat.write(nb,dst); print(dst,time.time()-t)
E
R=$OLDPWD; export JUPYTER_RUNTIME_DIR=$TMPDIR/jr JUPYTER_DATA_DIR=$TMPDIR/jd IPYTHONDIR=$TMPDIR/ipy MPLCONFIGDIR=$TMPDIR/mpl PATH=$TMPDIR/v/bin:$PATH
python ex.py $R/earlier-entry/reproduce_jernigan_2026.ipynb $R/earlier-entry old.ipynb 2>&1 | tail -5; date -u
python ex.py $R/entries/jernigan-2026/reproduce_jernigan_2026.ipynb $R/entries/jernigan-2026 new.ipynb 2>&1 | tail -5; date -u; cd $R; git status --short | grep -v "^??"; git status --short entries earlier-entry attempts
```

```
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
old.ipynb 621.6869478225708
Tue Dec 29 02:08:31 UTC 2026
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
new.ipynb 673.3653333187103
Tue Dec 29 02:19:45 UTC 2026
 M tools/api_schemas/common.schema.json
 M tools/backfill_summaries.py
 M tools/build_site.py
 M tools/runner/chain.sh
 M tools/runner/describe.py
 M tools/runner/run_requests.py
 M tools/site_assets/app.css
 M tools/site_assets/list.js
?? earlier-entry/
```

**Agent calls Bash**

```bash
cat >> $TMPDIR/show.py <<'E'
E
cat > $TMPDIR/out.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
for i in map(int,sys.argv[2:]):
    c=nb['cells'][i]
    print('####',i,c['metadata'].get('tags'))
    for o in c.get('outputs',[]):
        if o['output_type']=='error': print('ERR',o['evalue'])
        print(''.join(o.get('text',o.get('data',{}).get('text/plain','')))[:7000])
E
python - <<'E'
import json,os
for n in('old','new'):
    nb=json.load(open(os.environ['TMPDIR']+f'/{n}.ipynb')); print(n,[i for i,c in enumerate(nb['cells']) for o in c.get('outputs',[]) if o['output_type']=='error'])
E
python $TMPDIR/out.py $TMPDIR/old.ipynb 3 5 11 13 19 39 45 57 72 113
```

```
old []
new []
#### 3 ['sanity']
                folder         session  set  subject  units  trials  onset_first  onset_last  median_gap  zero_gaps  duration_median  last_spike     interval_says             locations
0         sub-EXP2-4-1        EXP2_4_1    1  Wasp 11    222    2450        27.37     4435.60         1.8          0              0.6      4563.4  stimulus set 1 i    AOTu,CB,MB,Opt_out
1        sub-EXP2-4-10       EXP2_4_10    1   Wasp 2    242    3040        28.33     5498.60         1.8          0              0.6      2582.5  stimulus set 1 i            AOTu,CB,MB
2        sub-EXP2-4-11       EXP2_4_11    1  Wasp 14    144    3040        38.57     5508.81         1.8          0              0.6      5544.6  stimulus set 1 i            AOTu,CB,MB
3        sub-EXP2-4-12       EXP2_4_12    1   Wasp 1    213    2464        21.54     4454.97         1.8          0              0.6      4516.7  stimulus set 1 i                      
4        sub-EXP2-4-14       EXP2_4_14    1  Wasp 15    171    2464        29.59     4463.02         1.8          0              0.6      4503.2  stimulus set 1 i     Lobula,MB,Medulla
5        sub-EXP2-4-15       EXP2_4_15    1  Wasp 16    296    2464        39.26     4470.98         1.8          0              0.6      4489.3  stimulus set 1 i            MB,Medulla
6        sub-EXP2-4-16       EXP2_4_16    1  Wasp 17    474    2464        30.11     4463.54         1.8          0              0.6      4497.2  stimulus set 1 i          CB,MB,ped_VL
7        sub-EXP2-4-17       EXP2_4_17    1  Wasp 18    226    2464        44.68     4478.18         1.8          0              0.6      4496.5  stimulus set 1 i   CX,MB,Med_CB,ped_VL
8        sub-EXP2-4-18       EXP2_4_18    1  Wasp 19    708    2464      4488.56     4489.76         0.0       2462              0.6      4488.6  stimulus set 1 i      CX,MB,Med_CB,Ped
9        sub-EXP2-4-19       EXP2_4_19    1  Wasp 20    294    2464        32.26     4465.71         1.8          0   
[... 130 more lines not kept]
```

**Agent calls Bash**

```bash
python $TMPDIR/out.py $TMPDIR/new.ipynb 5 8 16 18 24 43 46 49 63 114 124 127 40; grep -n -i "Pfus-11\|head-only\|face_only\|last_spike" entries/jernigan-2026/reproduce_jernigan_2026.ipynb | cut -c1-600
```

```
<persisted-output>
Output too large (29.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/809226fc-e76b-4640-9a83-d4f7f40e4420/tool-results/bdauqblai.txt

Preview (first 2KB):
#### 5 ['sanity']
               subject     wasp  set stim_table_says  units  trials  unique_onsets  dur_ms_med  isi_s_med  onsets_increasing  first_onset_s  last_stop_s  recording_s
0         sub-EXP2-4-1  Wasp 11    1               1    222    2450           2450         600        1.8               True           27.4       4436.2       4563.5
1        sub-EXP2-4-10   Wasp 2    1               1    242    3040           3040         600        1.8               True           28.3       5499.2       5534.5
2        sub-EXP2-4-11  Wasp 14    1               1    144    3040           3040         600        1.8               True           38.6       5509.4       5544.7
3        sub-EXP2-4-12   Wasp 1    1               1    213    2464           2464         600        1.8               True           21.5       4455.6       4516.7
4        sub-EXP2-4-14  Wasp 15    1               1    171    2464           2464         600        1.8               True           29.6       4463.6       4506.1
5        sub-EXP2-4-15  Wasp 16    1               1    296    2464           2464         600        1.8               True           39.3       4471.6       4491.2
6        sub-EXP2-4-16  Wasp 17    1               1    474    2464           2464         600        1.8               True           30.1       4464.1       4498.1
7        sub-EXP2-4-17  Wasp 18    1               1    226    2464           2464         600        1.8               True           44.7       4478.8       4501.7
8        sub-EXP2-4-18  Wasp 19    1               1    708    2464              2         600        0.0              False         4488.6       4490.4       4488.6
9        sub-EXP2-4-19  Wasp 20    1               1    294    2464           2464      
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
python $TMPDIR/out.py $TMPDIR/new.ipynb 5 | tail -24; python $TMPDIR/out.py $TMPDIR/new.ipynb 8 16 18 43 46 | cut -c1-330
```

```
15        sub-EXP2-4-7   Wasp 9    1               1    404    2960           2960         600        1.8               True           37.8       5364.6       5418.7
16        sub-EXP2-4-9  Wasp 13    1               1    180    2960           2960         600        1.8               True           30.6       5357.5       5508.9
17        sub-EXP2-3-3  Wasp 22    2               2    101    1832           1832         600        1.8               True           26.7       3323.1       3486.6
18        sub-EXP2-3-4   Wasp 5    2               2    306    1832           1832         600        1.8               True           28.5       3325.0       3379.6
19        sub-EXP2-3-5  Wasp 23    2               2    203    1832           1832         600        1.8               True           31.6       3328.0       3335.4
20  sub-EXP3-0-Pfus-01  Wasp 24    3               3    261    3568           3568         600        1.4               True           28.5       5022.9       5052.8
21  sub-EXP3-0-Pfus-07  Wasp 25    3               3    304    3568           3568         600        1.4               True           40.2       5034.6       5093.7
22  sub-EXP3-0-Pfus-08  Wasp 26    3               3    256    3568           3568         600        1.4               True           21.4       5015.8       5127.9
23  sub-EXP3-0-Pfus-09  Wasp 27    3               3    227    3568           3568         600        1.4               True           37.9       5032.5       5101.6
24  sub-EXP3-0-Pfus-10   Wasp 6    3               3    321    3568           3568         600        1.4               True           32.9       5027.4       5057.5
25  sub-EXP3-0-Pfus-11   Wasp 7    3               3    334    3568           3568         600        1.4               True           32.5       5026.9       5054.5
26  sub-EXP3-0-Pfus-12  Wasp 28    3               3    205    3568           3568         600        1.4               True           33.1       5027.6       5053.6
27      
[... 89 more lines not kept]
```

**Agent calls Bash**

```bash
python $TMPDIR/out.py $TMPDIR/new.ipynb 49 63 114 124 127 40 | cut -c1-300; python - <<'E'
import json
nb=json.load(open('entries/jernigan-2026/reproduce_jernigan_2026.ipynb'))
for i in (6,39,40,41,64,115): print('####',i,''.join(nb['cells'][i]['source'])[:3500])
E
```

```
#### 49 ['claim:figs5-tip-of-shank']
table depth (um) by tract and neuropil:
                      size    min  median    max
tract   est_neuropil                            
CB-OT   CB             292  200.0  600.00  930.0
        MB             181    0.0  150.00  450.0
Lateral Lobula           9  150.0  175.00  237.5
        MB              30    0.0   81.25  187.5
        Medulla        200  162.5  556.25  800.0
Medial  CX               5  412.5  500.00  512.5
        MB              29   12.5  162.50  287.5
        Med_CB          22  512.5  737.50  800.0
        Ped             26  262.5  375.00  625.0
shank span in the files (electrode y, um): [800.0, 930.0] ; files with the longer span: ['Wasp 4', 'Wasp 8']

set 1, all recordings, (a) the table's depth bins:
           units  selective  depth_min  depth_max  share
depth_bin                                               
bin1         161          2        0.0      187.5  0.012
bin2         187          9      200.0      390.0  0.048
[... 260 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/chk.py <<'E'
import sys; sys.path.insert(0,'entries/jernigan-2026')
import wasp, numpy as np, pandas as pd
from concurrent.futures import ThreadPoolExecutor
def one(s):
    with wasp.open_nwb(s) as f:
        idx=f['units/spike_times_index'][:].astype(np.int64); sp=f['units/spike_times'][:]
        on=f['intervals/stimulus_timing/start_time'][:]
        e=f['acquisition/ElectricalSeries']; dur=e['data'].shape[0]/e['starting_time'].attrs['rate']
        ends=np.array([x.max() if len(x) else np.nan for x in np.split(sp,idx[:-1])])
        return s,len(idx),round(np.nanmax(sp),1),round(float(sp[-1000:].max()),1),round(np.nanmedian(ends),1),round(on.max(),1),int((on>np.nanmax(sp)).sum()),round(dur,1)
subs=['sub-EXP3-0-Pfus-11','sub-EXP3-0-Pfus-10','sub-EXP2-4-10','sub-EXP2-4-18']
with ThreadPoolExecutor(4) as ex:
    print(pd.DataFrame(ex.map(one,subs),columns='s n max last1000 median_unit_end last_onset late dur'.split()).to_string())
def heads(s):
    with wasp.open_nwb(s) as f:
        st=f['intervals/stimulus_timing']; t=pd.DataFrame({k:wasp._dec(st[k][:]) for k in st.keys() if not k.endswith('_index')})
        return s,t,dict(st.attrs), {k:dict(st[k].attrs).get('description') for k in st.keys()}
s1=['sub-EXP2-4-%d'%i for i in (1,3,4,5,6,7,9,10,11,12,14,15,16,17,18,19,20)]
with ThreadPoolExecutor(6) as ex: H=list(ex.map(heads,s1))
for s,t,a,d in H:
    m=t.stim_cat.eq('face_only')
    print(s,len(t),m.sum(), t[m].groupby([c for c in ('face','body') if c in t]).size().shape if m.any() else '')
s,t,a,d=[h for h in H if h[0]=='sub-EXP2-4-10'][0]
print(a,d); m=t[t.stim_cat=='face_only']; print(m.nunique()); print(m.groupby(['face','body']).size().to_string()); print(m.head(3).T)
E
python $TMPDIR/chk.py; grep -n -i "without a body\|without body\|head-only\|for one wasp" paper/*.txt | cut -c1-200; grep -o -i ".\{400\}for one wasp cell.\{500\}" paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
time $TMPDIR/v/bin/python $TMPDIR/chk.py; sed -n 213,216p paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/c2.py <<'E'
import sys; sys.path.insert(0,'entries/jernigan-2026')
import wasp, pandas as pd
from concurrent.futures import ThreadPoolExecutor
def one(s):
    with wasp.open_nwb(s) as f:
        st=f['intervals/stimulus_timing']; t=pd.DataFrame({k:wasp._dec(st[k][:]) for k in ('stim_name','stim_cat','face','body','image_detail','PNG_file')})
        return s,t,[k for k in f['acquisition/image_collection'].keys() if 'sil' in k][:20] if 'image_collection' in f['acquisition'] else None
with ThreadPoolExecutor(4) as ex:
    for s,t,k in ex.map(one,['sub-EXP2-4-7','sub-EXP2-4-9','sub-EXP2-4-10','sub-EXP2-4-11']):
        m=t[t.stim_cat=='face_only']; fw=set(t.face[t.stim_cat=='face'])
        x=m[~((m.body=='NA')&m.stim_name.isin(fw))]
        print(s,m.stim_name.nunique(),x.value_counts().to_string()); print(k)
E
$TMPDIR/v/bin/python $TMPDIR/c2.py
grep -h -i -B4 -A3 "mistaken\|was wrong\|never there\|not a problem\|was an error\|does not hold\|earlier attempt's.*error" attempts/*-0[2-9].yaml | grep -A8 "finding: " | head -90
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml,glob
for p in glob.glob('attempts/*.yaml'):
    d=yaml.safe_load(open(p)); r=d.get('reconciliation')
    if not r: continue
    v=[x['version'] for x in d.get('datasets',[])]
    try: e=[x['version'] for x in yaml.safe_load(open(f"attempts/{r['earlier']}.yaml")).get('datasets',[])]
    except Exception: e=None
    if v==e:
        for f in r['findings']:
            if f['status'] in('fixed','not_checked'): print(p,f['finding'],f['status'],f['note'][:500],'\n')
E
```

```
sub-EXP2-4-7 31 stim_name  stim_cat   face      body  image_detail  PNG_file    
face_sil   face_only  face_sil  NA    face_sil      face_sil.png    16
['face_sil', 'sil_body1', 'sil_body2', 'sil_body3', 'sil_body41', 'sil_body42', 'sil_body43', 'sil_body44', 'sil_body46', 'sil_body48', 'sil_body49', 'waspside10_sil', 'waspside11_sil', 'waspside12_sil', 'waspside13_sil', 'waspside14_sil', 'waspside15_sil', 'waspside1_sil', 'waspside2_sil', 'waspside3_sil']
sub-EXP2-4-9 31 stim_name  stim_cat   face      body  image_detail  PNG_file    
face_sil   face_only  face_sil  NA    face_sil      face_sil.png    16
['face_sil', 'sil_body1', 'sil_body2', 'sil_body3', 'sil_body41', 'sil_body42', 'sil_body43', 'sil_body44', 'sil_body46', 'sil_body48', 'sil_body49', 'waspside10_sil', 'waspside11_sil', 'waspside12_sil', 'waspside13_sil', 'waspside14_sil', 'waspside15_sil', 'waspside1_sil', 'waspside2_sil', 'waspside3_sil']
sub-EXP2-4-10 36 stim_name                          stim_cat   face           body     image_detail   PNG_file                             
sil_face_pattern_2020_448_body4_9  face_only  face_2020_448  body4_9  face_2020_448  sil_face_pattern_2020_448_body4_9.png    16
sil_face_pattern_318_body2         face_only  face_318       body2    face_318       sil_face_pattern_318_body2.png           16
sil_face_pattern_2020_446_body4_3  face_only  face_2020_446  body4_3  face_2020_446  sil_face_pattern_2020_446_body4_3.png    16
sil_face_pattern_2019_75_body3     face_only  face_2019_75   body3    face_2019_75   sil_face_pattern_2019_75_body3.png       16
sil_face_pattern_2019_55_body1     face_only  face_2019_55   body1    face_2019_55   sil_face_pattern_2019_55_body1.png       16
face_sil                           face_only  face_sil       NA       face_sil       face_sil.png                             16
['face_sil', 'sil_body1', 'sil_body2', 'sil_body3', 'sil_body41', 'sil_body42', 'sil_body43', 'sil_body44', 'sil_body46', 'sil_body48', 'sil_body49', 'sil_face_patt
[... 37 more lines not kept]
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
grep -l "earlier_findings" entries/*/README.md | head; grep -h "earlier_findings" entries/*/README.md | head -5; sed -n 746,830p tools/build_site.py; grep -n "'fixed'\|\"fixed\"" tools/build_site.py | head -20; tail -25 entries/jernigan-2026/README.md
```

```
entries/fujisawa-2008/README.md
entries/senzai-2017/README.md
entries/tingley-2019/README.md
- `earlier_findings.ipynb`: the findings of the earlier attempt fujisawa-2008-02 that this attempt did not report,
- `earlier_findings.ipynb`: the findings of the earlier attempt, senzai-2017-01 (version 0.260218.2052),
- `earlier_findings.ipynb`: the findings of the earlier attempt, tingley-2019-01, checked on this version by the reconcile step; no outcome rests on it. About 5 minutes.
def reconcile(attempts: list[dict]) -> None:
    """Give a repeat attempt's findings their status against the attempt before it, from its reconciliation
    (docs/protocol.md, "Repeat attempts"), and list the earlier findings it found fixed or could not check."""
    by_id = {a["id"]: a for a in attempts}
    for a in attempts:
        rec = a.get("reconciliation")
        if not rec:
            continue
        earlier = by_id.get(rec["earlier"], {"findings": []})
        now = {f["now"]: f["status"] for f in rec["findings"] if f.get("now")}
        for i, f in enumerate(a["findings"], 1):
            f["status"] = now.get(i, "new")
        then = earlier["findings"]
        a["reconciliation"] = {
[... 110 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/mk.py <<'E'
import nbformat as nf
cells=[]
def md(s): c=nf.v4.new_markdown_cell(s); c.id=f"c{len(cells):02d}"; cells.append(c)
def code(s,tag=None):
    c=nf.v4.new_code_cell(s); c.id=f"c{len(cells):02d}"
    if tag: c.metadata['tags']=[tag]
    cells.append(c)
md("""# Earlier findings on dandiset 000578, checked again

The reconcile step of attempt `jernigan-2026-02` (docs/protocol.md, "Repeat attempts") checks here, on
DANDI:000578 version `0.261027.1550` (doi:10.48324/dandi.000578/0.261027.1550), the findings of the earlier
attempt `jernigan-2026-01` that `jernigan-2026-02`, made blind, did not report. Both attempts read this version.
The other earlier findings are reported by `jernigan-2026-02` itself and are not repeated here. Only stimulus
tables and spike times are read, streamed from the archive with the helpers of `wasp.py`.""")
code("""from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd
import wasp

pd.set_option("display.width", 200)
SET1 = [s for s in sorted(wasp.assets()) if s.startswith("sub-EXP2-4-")]
COLS = ("start_time", "stim_name", "stim_cat", "face", "body")


def stimuli(sub):
    with wasp.open_nwb(sub) as f:
        st = f["intervals/stimulus_timing"]
        return pd.DataFrame({c: wasp._dec(st[c][:]) for c in COLS})


with ThreadPoolExecutor(6) as ex:
    TRIALS = dict(zip(SET1, ex.map(stimuli, SET1)))
print("dandiset", wasp.DANDISET, "version", wasp.VERSION, "|", len(wasp.assets()), "files, of which set 1:", len(SET1))
print("trials per set 1 file:", {s: len(t) for s, t in TRIALS.items()})""","sanity")
md("""## Earlier finding 4

> In EXP3_0_Pfus_11 (wasp 7, stimulus set 3) the last spike of any unit is at 4328.9 s while stimuli run to
> 5026.3 s; 499 of 3568 trials have no spikes after them.

The spike times are stored unit after unit, so the end of the array is the last unit's train and not the end of
the recording. The last spike is taken here over all units, next to the largest of the array's last 1000 values,
for this file and, for comparison, one more set 3 file and one set 1 file.""")
code("""def spike_ends(sub):
    with wasp.open_nwb(sub) as f:
        idx = f["units/spike_times_index"][:].astype(np.int64)
        spikes = f["units/spike_times"][:]
        onsets = f["intervals/stimulus_timing/start_time"][:]
        es = f["acquisition/ElectricalSeries"]
        length = es["data"].shape[0] / es["starting_time"].attrs["rate"]
    ends = np.array([t.max() for t in np.split(spikes, idx[:-1]) if len(t)])
    late = onsets > 4328.9
    sorted_spikes = np.sort(spikes)
    n = np.searchsorted(sorted_spikes, onsets + 1.08) - np.searchsorted(sorted_spikes, onsets)
    return {"file": sub, "units": len(idx), "last spike, all units": round(ends.max(), 1),
            "last of the array's last 1000": round(spikes[-1000:].max(), 1), "last unit's last spike": round(ends[-1], 1),
            "median unit's last spike": round(float(np.median(ends)), 1), "last onset": round(onsets.max(), 1),
            "recording length": round(length, 1), "trials after the last spike": int((onsets > ends.max()).sum()),
            "trials after 4328.9 s": int(late.sum()), "of these without a spike in 0 to 1080 ms": int((n[late] == 0).sum()),
            "spikes per trial, after / before 4328.9 s": f"{n[late].mean():.0f} / {n[~late].mean():.0f}"}


with ThreadPoolExecutor(3) as ex:
    ends = pd.DataFrame(ex.map(spike_ends, ["sub-EXP3-0-Pfus-11", "sub-EXP3-0-Pfus-10", "sub-EXP2-4-10"]))
print(ends.set_index("file").T.to_string())""","earlier-finding-4")
md("""The problem is not in the file. In EXP3_0_Pfus_11 the spikes of all units run to the end of the recording, after
the last stimulus, and every trial after 4328.9 s has spikes. 4328.9 s is where the last unit's train ends. The
earlier attempt took the last 1000 values of the array for all units.""")
md("""## Earlier finding 7

> The Methods say the head-only faces were shown for one wasp cell; four set 1 files (EXP2_4_7, EXP2_4_9,
> EXP2_4_10, EXP2_4_11) hold them, and their face_only category also holds silhouette faces on a body, which the
> category name does not say.

The stimuli of category `face_only` are listed for every set 1 file. A head-only face is one named as a front
wasp face of the same file, with no body.""")
code("""rows, others = [], {}
for sub, t in TRIALS.items():
    m = t[t.stim_cat == "face_only"]
    head = (m.body == "NA") & m.stim_name.isin(set(t.face[t.stim_cat == "face"]))
    others[sub] = m[~head].groupby(["stim_name", "body"]).size()
    rows.append({"file": sub, "face_only trials": len(m), "head-only faces": m[head].stim_name.nunique(),
                 "their trials": int(head.sum()), "other stimuli": len(others[sub])})
print(pd.DataFrame(rows).to_string(index=False))
for sub, o in others.items():
    if len(o):
        print(f"\\n{sub}, face_only stimuli that are not head-only faces (trials):\\n{o.to_string()}")""","finding-head-only-faces")
md("""The problem is still there. Four files hold the 30 head-only faces. In all four the category also holds a head
silhouette, and in EXP2_4_10 and EXP2_4_11, not in the other two, five stimuli shown on a body, named
`sil_face_pattern`.""")
nb=nf.v4.new_notebook(cells=cells,metadata={"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"},"language_info":{"name":"python"}})
nf.write(nb,'entries/jernigan-2026/earlier_findings.ipynb')
p='entries/jernigan-2026/entry.yaml'; s=open(p).read()
if 'earlier_findings' not in s:
    s=s.replace("  runtime_minutes: 9\n","  runtime_minutes: 9\n- path: earlier_findings.ipynb\n  title: Findings of the earlier attempt jernigan-2026-01, checked again on version 0.261027.1550\n  runtime_minutes: 2\n"); open(p,'w').write(s)
E
$TMPDIR/v/bin/python $TMPDIR/mk.py
export JUPYTER_RUNTIME_DIR=$TMPDIR/jr JUPYTER_DATA_DIR=$TMPDIR/jd IPYTHONDIR=$TMPDIR/ipy MPLCONFIGDIR=$TMPDIR/mpl
PATH=$TMPDIR/v/bin:$PATH $TMPDIR/v/bin/python $TMPDIR/ex.py entries/jernigan-2026/earlier_findings.ipynb entries/jernigan-2026 $TMPDIR/ef.ipynb 2>&1 | tail -1; $TMPDIR/v/bin/python $TMPDIR/out.py $TMPDIR/ef.ipynb 1 3 6
```

```
/tmp/claude-1001/ef.ipynb 22.127671718597412
#### 1 ['sanity']
dandiset 000578 version 0.261027.1550 | 31 files, of which set 1: 17
trials per set 1 file: {'sub-EXP2-4-1': 2450, 'sub-EXP2-4-10': 3040, 'sub-EXP2-4-11': 3040, 'sub-EXP2-4-12': 2464, 'sub-EXP2-4-14': 2464, 'sub-EXP2-4-15': 2464, 'sub-EXP2-4-16': 2464, 'sub-EXP2-4-17': 2464, 'sub-EXP2-4-18': 2464, 'sub-EXP2-4-19': 2464, 'sub-EXP2-4-20': 2464, 'sub-EXP2-4-3': 2450, 'sub-EXP2-4-4': 2464, 'sub-EXP2-4-5': 2464, 'sub-EXP2-4-6': 2464, 'sub-EXP2-4-7': 2960, 'sub-EXP2-4-9': 2960}

#### 3 ['earlier-finding-4']
file                                      sub-EXP3-0-Pfus-11 sub-EXP3-0-Pfus-10 sub-EXP2-4-10
units                                                    334                321           242
last spike, all units                                 5054.5             5057.5        5534.5
last of the array's last 1000                         4328.9             5010.1        2582.5
last unit's last spike                                4328.9             5010.1        2582.5
median unit's last spike                              5044.1             4913.3        5531.3
last onset                                            5026.3             5026.8        5498.6
recording length                                      5054.5             5057.5        5534.5
trials after the last spike                                0                  0             0
trials after 4328.9 s                                    499                499           650
of these without a spike in 0 to 1080 ms                   0                  0             0
spikes per trial, after / before 4328.9 s          430 / 676          117 / 610     613 / 754

#### 6 ['finding-head-only-faces']
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/jernigan-2026; sed -n 74,168p author.md | cut -c1-400; echo =====R1; sed -n 5,135p author-revise-1.md | grep -n -i "jernigan\|attempt" | cut -c1-200; sed -n 940,1075p author-revise-1.md | cut -c1-500; echo ====R2; sed -n 98,128p author-revise-2.md | cut -c1-500; sed -n 5,30p author-revise-2.md | cut -c1-200; sed -n 556,580p author-revise-2.md | cut -c1-300; echo ===R3; sed -n 5,28p author-revise-3.md|cut -c1-300; sed -n 495,520p author-revise-3.md | cut -c1-300; grep -n "a74064a5\|48238946605\|753 of 794\|1031" author*.md | head; grep -n -A12 "ls attempts\|git log" author*.md | cut -c1-200 | head -60
```

```
<persisted-output>
Output too large (64.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a6f755cc-30d1-4f58-a3b0-1e9d9b001da9/tool-results/bti9a9jbx.txt

Preview (first 2KB):
# Claims for Jernigan et al. (2026), Cell, "Neural correlates of facial recognition in a social
# wasp", doi:10.1016/j.cell.2026.10.052, on dandiset 000578.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-09,
# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The accepted author manuscript as served by PubMed Central (PMC13795034, JATS
# flattened): Summary, Introduction, Results, Discussion, Limitations, STAR Methods, figure legends
# of Figures 1 to 6, the list of supplementary items and the Key Resources Table. Not supplied: the
# Cell supplement (Figures S1 to S12, Tables S1 to S3, Video S1) and Data S1 to S9, of which Data S9
# is the paper's R script for its statistics and figure panels. Supplied instead, and read: five
# tables of the bioRxiv preprint (doi:10.1101/2024.04.11.589095), stored as paper/...supp-media-1
# to -5.csv, which may differ from the Cell files. By their columns they are (1) per-unit
# selectivity indices, depth, neuropil and label for 794 stimulus set 1 units (the paper reports
# 785; 47 have front wasp SI > 0.33 and 35 are labelled Wasp_cell, as the paper reports); (2) the
# same for 311 stimulus set 2 units; (3) 472 units with stimulus set and tract, probably the ANOVA
# list of Data S3; (4) the per-cell face against body F-tests of Table S2 for 35 wasp cells; (5)
[... 384 more lines not kept]
```

**Agent**

The author was blind: the audit lines are only pilot-notes links in the protocol, the run's own URL, and a three-line `git log` made while `.git` was hidden. Now writing the reconciliation.

**Agent calls Bash**

```bash
cd  cp attempts/jernigan-2026-02.yaml $TMPDIR/orig.yaml
sed -i 's/on version 0.261027.1550\n  runtime_minutes: 2/&/' entries/jernigan-2026/entry.yaml
cat > $TMPDIR/rec.py <<'E'
import yaml,sys
p='attempts/jernigan-2026-02.yaml'; s=open(sys.argv[1]).read()
V=dict(width=116,sort_keys=False,allow_unicode=True)
new=[dict(kind='other',about='data',severity='minor',found='on_prompt',notebook='earlier_findings.ipynb',output='finding-head-only-faces',
 statement='Four stimulus set 1 files (EXP2_4_7, EXP2_4_9, EXP2_4_10 and EXP2_4_11; wasps 9, 13, 2 and 14) hold the 30 faces shown without a body, 16 presentations each, where the Methods say they were included for one wasp cell. Their stimulus category face_only also holds a head silhouette (face_sil) in all four files and, in EXP2_4_10 and EXP2_4_11, five stimuli shown on a body (sil_face_pattern), which the category name does not say.',
 versions=['0.261027.1550'])]
F=[(1,'still_present',2,'Finding 2 reports the same units tables, with spike times only, 8072 sorted units against 1616, no visually responsive mark and no channel, depth or neuropil per unit, which blocks the claims on sets 3 and 4.'),
(2,'still_present',1,'Finding 1 reports the same ids, 0 to n-1 in each file and not the paper\'s unit numbers, so that sets 1 and 2 are linked only by published selectivity indices. With its own link rule the blind attempt finds 1061 of the 1105 table units, where the earlier one found 1031.'),
(3,'still_present',3,'Finding 3 reports the same file and values, 2463 of the 2464 onsets of EXP2_4_18 at 4489.76 s and one at 4488.56 s, the end of the recording.'),
(4,'fixed',None,'Never in the file, and not a fix by its owners, as both attempts read the same version. In earlier_findings.ipynb the spikes of EXP3_0_Pfus_11 run to 5054.5 s over all units, past the last onset at 5026.3 s, and all 499 trials after 4328.9 s have spikes; the earlier attempt took the last 1000 values of an array stored unit after unit (wasp.py, session_summary), which end with the last unit\'s train at 4328.9 s.'),
(5,'still_present',4,'Finding 4 reports the same four set 4 files (wasps 29 to 32), whose stimulus table is described as stimulus set 3.'),
(6,'still_present',7,'Finding 7 reports the same names in all 17 set 1 files, face_659_side_edit on the scrambles of face_649_side_edit, and confirms by colour counts that they are that face\'s scrambles.'),
(7,'still_present',16,'Checked in earlier_findings.ipynb, EXP2_4_7, EXP2_4_9, EXP2_4_10 and EXP2_4_11 hold the 30 head-only faces and their face_only category holds other stimuli too. The stimuli on a body are in EXP2_4_10 and EXP2_4_11 only. The blind attempt gives the four recordings in its notes on figs4-body-context-population and not as a finding.'),
(8,'still_present',9,'Finding 9 reports the same about Table S2, whose face coefficients of variation match the dandiset and whose body coefficients do not and lie at the level of shuffled body labels (median 0.387 in the table, 0.431 shuffled, 0.822 with the dandiset\'s labels).'),
(9,'still_present',15,'Finding 15 reports that the facial pattern distances (Data S5) and the patternize settings are not available, and asks for the distance matrix.'),
(10,'still_present',10,'Finding 10 reports that the hand-chosen peak windows are not published and asks for them, with the unit lists of sets 3 and 4.')]
fs=[]
for n,st,now,note in F:
    d=dict(finding=n,status=st)
    if now: d['now']=now
    d['note']=note; fs.append(d)
def O(claim,earlier,cause,note,conf,supports=None,choice=None):
    d=dict(claim=claim,earlier=earlier,cause=cause)
    if choice: d['choice']=choice
    d['note']=note
    if supports: d['supports']=supports
    d['confidence']=conf
    return d
os=[
O('data-s1-unit-link','reproduced','label','Both attempts find that the table\'s unit numbers are not the dandiset\'s ids and that matching by selectivity indices works (1031 of 1105 units found earlier, 1061 here, front wasp SI within 0.05 for about 99% or more of the units each accepted). The earlier attempt judged the criterion on that match, and this one on the link the criterion names, by date and unit number, where 80.0% and 74.9% are found and 41.4% and 24.0% of those agree.','high','partially_reproduced'),
O('methods-unit-counts','blocked','label','The counts are the same in both (17, 3, 7 and 4 wasps; 785 set 1 table units in the dandiset\'s sessions and 311 set 2 units; no unit selection for sets 3 and 4). The earlier attempt blocked the claim because the set 3, set 4 and total unit counts cannot be made, and this one judged the counts that can.','high','partially_reproduced'),
O('fig2g-localization-set1','partially_reproduced','reading','The counts are 42, 30 and 11 in the earlier attempt and 45, 33 and 11 here, against lower limits of 42.3, 31.5 and 9.9. The difference is three wasp 3 units (14Mar2022_281, _394 and _412), whose front wasp SI agrees within 0.013 but which differ by 0.063, 0.143 and 0.073 on another index and so failed the earlier rule. This attempt\'s own check doubts 394 and 412 by their face coefficients of variation, and accepting only 281 would give 31 in the lateral protocerebrum, just below the limit, so the outcome rests on single doubtful links.','high',
  choice='When is a unit of the preprint table taken as found in the dandiset, given that no identifier links them; the earlier attempt asked that the indices other than front wasp and the side views all agree within 0.05, this one that the front wasp SI of the best match over all indices agree within 0.05.'),
O('wasp-cell-count','blocked','label','Neither attempt can count sets 3 and 4 or the total. The earlier attempt blocked the whole claim for that, and this one judged the set 1 count alone. The set 1 counts also differ, 30 against 33 (lower limit 31.5), by the three links described under fig2g-localization-set1, so with the earlier link no part would hold.','medium'),
O('figs5-tip-of-shank','not_reproduced','reading','The counts by depth are close (set 1, four equal bins, 3, 8, 1 and 27 earlier and 2, 9, 2 and 32 here; set 2, table bins, 2, 7, 21 and 5 against 3, 9, 21 and 5). With the tip at depth 0 the claim fails in both sets in both attempts; with the tip at large depth set 1 holds in four equal bins, also in the earlier numbers, and set 2 fails. The mushroom body units lie at small depths (median 150 um in the central tract, central brain 600 um), which supports the second orientation, and set 1 holds only because of wasp 3.','high','partially_reproduced',
  choice='Which end of the depth column in the preprint tables is the shank tip; the earlier attempt judged with depth 0 as the tip, as the claims file reads it, and this one with the largest depth as the tip.'),
O('scramble-coselective-also-silhouette','reproduced','label','Both find no exception, in 12 set 1 wasp cells and 22 set 2 units with scramble SI above 0.33 earlier and in 12 and 25 here. The earlier attempt judged that on sets 1 and 2, and this one blocked the claim because the two claims it depends on are blocked, which is the protocol\'s rule (author, a claim that depends on a blocked claim is blocked).','high','blocked'),
O('figs6b-scramble-lateral','not_reproduced','label','The numbers are nearly the same, 23 of 37 scramble selective units in the lateral protocerebrum (62.2%) earlier and 23 of 36 (63.9%) here, both outside 67.5 to 82.5%, and 8.5% against 11.0% and 8.2% against 11.7% of its units, with 1 and 2 shape selective units there. Both read within 10% as relative. The earlier attempt gave not reproduced because the similar proportion fails, and this one partially reproduced because the part on shapes holds.','high','partially_reproduced'),
O('scramble-mantel-null','reproduced','label','Both find no correlation with the scramble responses (R = 0.075, p = 0.22 earlier; R -0.030 to 0.083, p >= 0.20 here) and none with the front wasp responses either. The earlier attempt judged the absence alone, as the criterion and the protocol\'s rule for claims of absence do, and this one lowered the outcome because there is no correlation that could disappear, although it kept mb-mantel-null as reproduced in the same situation. The two facial pattern spaces differ and do not matter here.','high','reproduced')]
R={'reconciliation':dict(earlier='jernigan-2026-01',date='2026-12-29',blind=True,findings=fs,outcomes=os)}
i=s.index('\nverifications:\n')+1
out=s[:i]+yaml.safe_dump(new,**V)+s[i:].rstrip('\n')+'\n'+yaml.safe_dump(R,**V)
open(p,'w').write(out)
a,b=yaml.safe_load(s),yaml.safe_load(out)
assert a['outcomes']==b['outcomes'] and a['verifications']==b['verifications'] and a['findings']==b['findings'][:15] and len(b['findings'])==16
A=yaml.safe_load(open('attempts/jernigan-2026-01.yaml')); B={o['claim']:o['outcome'] for o in b['outcomes']}
diff={o['claim']:o['outcome'] for o in A['outcomes'] if o['outcome']!=B[o['claim']]}
assert diff=={o['claim']:o['earlier'] for o in os}; print('ok',len(diff))
E
$TMPDIR/v/bin/python $TMPDIR/rec.py $TMPDIR/orig.yaml
python - <<'E'
p='entries/jernigan-2026/entry.yaml'; s=open(p).read(); s=s.replace("on version 0.261027.1550\n  runtime_minutes: 2","on version 0.261027.1550\n  runtime_minutes: 1"); open(p,'w').write(s)
p='entries/jernigan-2026/README.md'; s=open(p).read()
if 'earlier_findings' not in s:
    s=s.replace("- `wasp.py`: streaming","- `earlier_findings.ipynb`: the findings of the earlier attempt, jernigan-2026-01, that this attempt did not report,\n  checked by the reconcile step; no outcome rests on it. It takes under a minute.\n- `wasp.py`: streaming"); open(p,'w').write(s)
E
git diff | grep '^+' | grep -nP "\x{2014}|\brather\b|\*\*"; $TMPDIR/v/bin/python - <<'E'
import json,os
nb=json.load(open(os.environ['TMPDIR']+'/new.ipynb'))
c=[c for c in nb['cells'] if 'strict-link' in (c['metadata'].get('tags') or [])]
print(''.join(c[0]['source'])[:1800])
E
python tools/entry.py check entries/jernigan-2026
```

**Agent calls Bash**

```bash
cd  cp entries/jernigan-2026/requirements.lock.txt $TMPDIR/lock.bak; sed -n '/^def lock/,/^def /p' tools/entry.py | head -60; sed -n '/^def run/,/^def /p' tools/entry.py | head -90; git status --short entries attempts
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/rec.py", line 1, in <module>
    import yaml,sys
ModuleNotFoundError: No module named 'yaml'
51:+            **({"read_from": a["paper"].removeprefix("doi:")}
89:+        relations = {**used.get(doi, {}), **relations}   # what the paper's own list says comes first
291:+        "sorts": [{"key": k, "label": label, **({"by": by[0]} if by else {})} for k, label, *by in spec["sorts"]],
292:+            "tier": {**TIERS, "runs": TIER_PENDING, "(none)": "Not attempted"},
578:+    return {**out, "html": html_}
802:+        "", "**Running:** " + (", ".join(f"#{i['number']} ({name(i['body'])})" for i in running) or "none"),
strict = [k for k in CT if WC1.set_index("CellID").link_dist[k] <= 0.1]
print("wasp cells left out:", sorted(set(CT) - set(strict)))
out = []
near = [k for k in CT if k not in FAR]
print("left out for a face CV more than 0.1 off Table S2:", FAR)
for nm, keys in (("33 cells", list(CT)), ("30, link within 0.1", strict), ("31, face CV near Table S2", near)):
    f_ = FB[FB.cell.isin(keys)]
    w1 = WC1[WC1.CellID.isin(keys)]
    row = {"cells": nm}
    row["fig3d r, p"] = "{:.3f}, {:.2g}".format(*stats.pearsonr(w1.si_a_front_wasp, w1.si_a_front_sil))
[... 18 more lines not kept]
```

```
def lock(entry_dir: Path, version: str | None = None) -> int:
    """Pin every package, with its hashes, for the entry's Python version, which entry.yaml then records."""
    version = version or python_of(entry_dir)
    r = subprocess.run(["uv", "pip", "compile", "--quiet", "--generate-hashes", "--python-version", version,
                        "requirements.in", "-o", "requirements.lock.txt"], cwd=entry_dir)
    if r.returncode == 0:
        set_python(entry_dir, version)
        print(f"wrote {entry_dir.name}/requirements.lock.txt (Python {version}, with hashes)")
    return r.returncode


def tagged_outputs(notebook: Path) -> dict[str, str]:
def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
    entry = yaml.safe_load((entry_dir / "entry.yaml").read_text())
    stamp = None if fresh else reusable(entry_dir, output_dir, max_minutes)
    if stamp:
        when = time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime(stamp["finished"]))
        for r in stamp["results"]:
            print(f"pass  {r['notebook']}  ({r['seconds']} s, reused)")
        print(f"reused the executed copies of {when}: nothing the run reads has changed since (hash "
[... 54 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import os
p=os.environ['TMPDIR']+'/rec.py'; s=open(p).read()
a="(1031 of 1105 units found earlier, 1061 here, front wasp SI within 0.05 for about 99% or more of the units each accepted)"
assert a in s
s=s.replace(a,"(1031 of 1105 units found earlier, with front wasp SI within 0.05 for 99.3% and 99.6% of them in sets 1 and 2; 1061 here, where that agreement is the acceptance rule)")
open(p,'w').write(s)
E
python $TMPDIR/rec.py $TMPDIR/orig.yaml && python tools/entry.py lock entries/jernigan-2026; git diff --stat -- entries attempts; diff $TMPDIR/orig.yaml attempts/jernigan-2026-02.yaml | grep -c '^<'; sed -n '/^findings/,$p' attempts/jernigan-2026-02.yaml | grep -nP "\x{2014}|\brather\b" ; python tools/entry.py check entries/jernigan-2026; date -u
```

**Agent calls Bash**

```bash
python tools/entry.py run entries/jernigan-2026 2>&1 | tail -8; date -u; git status --short | grep -v "^ M tools"
```

```
ok 8
wrote jernigan-2026/requirements.lock.txt (Python 3.13, with hashes)
 attempts/jernigan-2026-02.yaml   | 149 +++++++++++++++++++++++++++++++++++++++
 entries/jernigan-2026/README.md  |   2 +
 entries/jernigan-2026/entry.yaml |   3 +
 3 files changed, 154 insertions(+)
0
0 error(s)
Tue Dec 29 02:24:56 UTC 2026
```

```
Installed kernelspec registry-jernigan-2026 in executed/jernigan-2026/.venv/share/jupyter/kernels/registry-jernigan-2026
pass  reproduce_jernigan_2026.ipynb  (1017 s)
pass  earlier_findings.ipynb  (101 s)
Tue Dec 29 02:43:37 UTC 2026
 M attempts/jernigan-2026-02.yaml
 M entries/jernigan-2026/README.md
 M entries/jernigan-2026/entry.yaml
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
?? entries/jernigan-2026/earlier_findings.ipynb
?? scripts
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/entry.py hash entries/jernigan-2026; sed -i '/version 0.261027.1550$/{n;s/runtime_minutes: 1/runtime_minutes: 2/}' entries/jernigan-2026/entry.yaml; sed -i 's/It takes under a minute\./It takes up to two minutes./' entries/jernigan-2026/README.md; python tools/entry.py hash entries/jernigan-2026; git diff entries; python $TMPDIR/out.py executed/jernigan-2026/earlier_findings.ipynb 3 | head -14
rm -r earlier-entry/inputs earlier-entry/*; ls -A earlier-entry
python tools/entry.py check entries/jernigan-2026; git status --short entries attempts earlier-entry
```

```
217b9bab37929b269fafcd8f3f398d1fa2c25beb2fe58b0efb8ece0ed44cbd40
773c59c56bbdae90549a7a0f5b007d19ef8bf4c6efa41b02518b7d0515207cc2
diff --git a/entries/jernigan-2026/README.md b/entries/jernigan-2026/README.md
index ec8ded0c..06344ebd 100644
--- a/entries/jernigan-2026/README.md
+++ b/entries/jernigan-2026/README.md
@@ -68,5 +68,7 @@ the paper when units are chosen by their silhouette index, not their front wasp
 
 - `reproduce_jernigan_2026.ipynb`: the analysis. It takes about nine minutes, most of it streaming the
   stimulus tables and spike times of the 20 set 1 and set 2 files, and needs about 8 GB of memory.
+- `earlier_findings.ipynb`: the findings of the earlier attempt, jernigan-2026-01, that this attempt did not report,
+  checked by the reconcile step; no outcome rests on it. It takes up to two minutes.
 - `wasp.py`: streaming the files, binning spikes, selectivity indices under the claims file's readings,
   and the link to the preprint's per-unit tables. Other notebooks on this dandiset can import it.
diff --git a/entries/jernigan-2026/entry.yaml b/entries/jernigan-2026/entry.yaml
index 6533c143..da8ec236 100644
--- a/entries/jernigan-2026/entry.yaml
+++ b/entries/jernigan-2026/entry.yaml
@@ -13,6 +13,9 @@ notebooks:
 - path: reproduce_jernigan_2026.ipynb
[... 28 more lines not kept]
```

**Agent**

The reconciliation of `jernigan-2026-02` with `jernigan-2026-01` is written: one earlier finding was a mistake, nine are still present, and eight outcomes differ. `entry.py check` gives 0 errors, and both notebooks passed a clean run (1017 s and 101 s). After that run I changed only the new notebook's stated runtime in `entry.yaml` and the README, so the run stamp no longer matches and `entry.py run` would execute again. Nothing is committed.

## 1. Was the author blind?
Yes, `blind: true`. The audit lines are links to the pilot notes inside the protocol, the attempt's own run address, and one `git log` call. `tools/blind.sh` moves `.git` away for that run, and the output of the call was not kept in the transcript. I found no earlier results in the author's transcripts.

## 2. Earlier findings

| Earlier finding | Status | Now |
|---|---|---|
| 1. Units tables hold only spike times | still present | 2 |
| 2. Unit ids are not the paper's numbers | still present | 1 |
| 3. EXP2_4_18 stimulus onsets collapsed | still present | 3 |
| 4. EXP3_0_Pfus_11 spikes end early | `fixed`, but never real | none |
| 5. Set 4 files described as set 3 | still present | 4 |
| 6. Scramble face misnamed (659 for 649) | still present | 7 |
| 7. Head-only faces in four files | still present, found on prompt | 16 |
| 8. Table S2 body values do not match the data | still present | 9 |
| 9. Face pattern settings not available | still present | 15 |
| 10. Peak windows not published | still present | 10 |

- **Finding 4** was the earlier attempt's mistake. It read the end of an array stored unit after unit, which gives only the last unit's final spike (4328.9 s). Over all units, spikes run to 5054.5 s, past the last stimulus at 5026.3 s.
- **Finding 7** needed one correction, which finding 16 makes: the silhouettes shown on a body are in two of the four files, not all four.

## 3. New findings
5, 6, 8, 11, 12, 13 and 14.

## 4. Outcomes that changed

| Claim | Earlier → now | Cause | Evidence supports |
|---|---|---|---|
| `data-s1-unit-link` | reproduced → partial | label | partial |
| `methods-unit-counts` | blocked → partial | label | partial |
| `fig2g-localization-set1` | partial → reproduced | reading | not stated |
| `wasp-cell-count` | blocked → partial | label | not stated |
| `figs5-tip-of-shank` | not reproduced → partial | reading | partial |
| `scramble-coselective-also-silhouette` | reproduced → blocked | label | blocked |
| `figs6b-scramble-lateral` | not reproduced → partial | label | partial |
| `scramble-mantel-null` | reproduced → partial | label | reproduced |

- **`data-s1-unit-link`:** both find that unit numbers fail and matching by selectivity indices works. The earlier attempt judged the index match; this one judged the number match that the criterion names.
- **`methods-unit-counts` and `wasp-cell-count`:** sets 3 and 4 cannot be counted. The earlier attempt blocked the claims for that; this one judged the parts it could count.
- **`fig2g-localization-set1`:** the counts are 42/30/11 against 45/33/11. The gap is three wasp 3 units accepted under a looser matching rule, two of them doubtful, so the outcome rests on single links.
- **`figs5-tip-of-shank`:** the attempts took opposite ends of the shank as the tip. The mushroom body depths favour this attempt's choice.
- **`scramble-coselective-also-silhouette`:** neither attempt finds an exception. This one followed the rule that a claim depending on blocked claims is blocked.
- **`figs6b-scramble-lateral`:** the numbers are nearly the same (62.2% and 63.9%). This attempt gave credit for the part about shapes.
- **`scramble-mantel-null`:** both find no correlation. This attempt marked it down because there was no effect to disappear, yet kept `mb-mantel-null` as reproduced in the same situation.

## 5. Where the protocol did not fit
- **No status for a finding that was never true.** I used `fixed` for finding 4, and its note says it was never in the file. The site will show it as "Fixed", which wrongly suggests the owners repaired something; a `mistaken` status would help.
- **The earlier attempt was not verified.** The prompt says both went through verification, but `jernigan-2026-01` has no verification rounds and its author run is logged as a failure.
- **The earlier entry was missing.** `earlier-entry/` was empty and the clone held one commit, so I fetched more history from the repository's own remote. I removed my copy of the entry afterwards.
- **Partly countable claims have no clear rule.** That gap accounts for two of the eight differences.

## End of run

51 turns, 48 minutes, $3.03 at API prices, result: success.
