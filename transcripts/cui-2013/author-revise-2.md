# cui-2013 · author-revise-2 · run 51689673739

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; git status --short; ls -R entries/cui-2013 transcripts/cui-2013 paper questions 2>/dev/null | head -120; cat transcripts/cui-2013/verifier-2-report.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9b90f369-0196-4cd3-a274-bab7189c02ac/tool-results/bb8p8ak51.txt

Preview (first 2KB):
# Protocol for an attempt

Version: `pilot-20`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:

- The **reader** reads the paper and writes the claims file: every finding,
  and how each is to be tested, taken from the paper. A second reader checks
  it against the paper. Readers never see the dataset's data.
- The **author** tests the claims on the dataset. It reads the paper to
[... 19 more lines not kept]
```

```
Fri Dec 25 00:00:49 UTC 2026
 M tools/api_schemas/common.schema.json
 M tools/build_site.py
 M tools/site_assets/app.css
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
?? scripts
entries/cui-2013:
README.md
entry.yaml
fit_checks.ipynb
fit_readings.ipynb
[... 253 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9b90f369-0196-4cd3-a274-bab7189c02ac/tool-results/bb8p8ak51.txt; wc $F; head -c 27000 $F | tail -c 25200
```

```
819  8295 50016 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9b90f369-0196-4cd3-a274-bab7189c02ac/tool-results/bb8p8ak51.txt
lows/attempt.yml) workflow, one role at a time:
`author`, `author-answers` when a reader answered a question on the claims
file, `verifier-1`, `author-revise-1`, `verifier-2`, `author-revise-2`, and,
when the last of these proposes changes of outcome, `verifier-3` and `author-revise-3`. Each run's
transcript and final report are kept in
[`transcripts/<paper>/`](https://github.com/encorescience/encore-registry/tree/main/transcripts). Records are filed under the paper's
key, its first author's surname and year (`tingley-2021`; papers/keys.yaml),
and the datasets it is tested on are listed in `papers/datasets/<paper>.yaml`
([paper-first.md](paper-first.md)). A dataset's folder name is its identifier
on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
pipeline is described in [pipeline.md](pipeline.md).

## Reader

### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
[... 383 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9b90f369-0196-4cd3-a274-bab7189c02ac/tool-results/bb8p8ak51.txt; tail -c +27000 $F
```

```
load from the archive can be slower there; that margin is not for
  using. If the analysis
  runs many small model fits, limit linear-algebra threads to one.
- **Keep it within memory.** The runner has 16 GB of memory and 4 CPUs, shared
  with the agent itself. Read a large file as a stream (decompress and iterate
  over it, or read the slices needed), not whole into memory; hold one large
  file's contents at a time; and run in parallel only as many as fit. A run
  that exhausts the memory ends the whole job, with nothing saved: on
  2026-11-06 an author run was killed nine times this way, each time on its
  full run, by a helper that read four sequencing libraries at once into
  lists of lines. The runner now ends the largest Python process when
  almost no memory is free: a command that stops with `Terminated` or
  `Killed` was using too much, so read less at once before running it again.
- **Develop on a subset.** Build and debug each analysis on one or two
  sessions, or a few units, and run it on the whole dataset once, when it
  works; do not re-run whole notebooks to test a change. Time the subset and
  measure its peak memory (`resource.getrusage(resource.RUSAGE_SELF).ru_maxrss`,
  in kilobytes on Linux), and estimate the whole. If the estimate is over the
  notebook limit, over the time left (see "Time" above), or over 12 GB of
  memory, record the claim as blocked, `too_large`, with the estimate, and do
[... 368 more lines not kept]
```

**Agent calls Bash**

```bash
git log --oneline | head; ls transcripts | head -5; ls -la transcripts/cui-2013 scripts entries/cui-2013; grep -rl "cui-2013" --include=* . 2>/dev/null | grep -v '^./.git/' | head -30; nproc; free -g
```

```
7a6beb90 Agent run on cui-2013: verifier-2 (success)
000165
000230
001212
001777
001871
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 24 23:53 scripts

entries/cui-2013:
total 360
drwxr-xr-x   2 runner runner   4096 Dec 24 23:54 .
drwxr-xr-x 515 runner runner  20480 Dec 24 23:54 ..
-rw-r--r--   1 runner runner   5754 Dec 24 23:54 README.md
-rw-r--r--   1 runner runner   1209 Dec 24 23:54 entry.yaml
-rw-r--r--   1 runner runner  18950 Dec 24 23:54 fit_checks.ipynb
-rw-r--r--   1 runner runner  10670 Dec 24 23:54 fit_readings.ipynb
-rw-r--r--   1 runner runner   4327 Dec 24 23:54 mtchecks.py
-rw-r--r--   1 runner runner  23598 Dec 24 23:54 mtclaims.py
-rw-r--r--   1 runner runner  31013 Dec 24 23:54 mtflow.py
-rw-r--r--   1 runner runner  13794 Dec 24 23:54 mtsim.py
[... 54 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la --time-style=full-iso executed/cui-2013 executed/cui-2013/handover; cat executed/cui-2013/result.json | head -c 3000; cat entries/cui-2013/entry.yaml entries/cui-2013/README.md; cat transcripts/cui-2013/author-revise-1-report.md; ls questions/cui-2013.yaml; wc attempts/cui-2013-01.yaml claims/cui-2013.yaml
```

```
ls: cannot access 'executed/cui-2013/handover': No such file or directory
executed/cui-2013:
total 764
drwxr-xr-x 3 runner runner   4096 2026-12-23 00:26:28.887550418 +0000 .
drwxr-xr-x 3 runner runner   4096 2026-12-25 00:00:38.061180912 +0000 ..
-rw-r--r-- 1 runner runner    631 2026-12-23 00:26:28.888675509 +0000 .clean-run.json
drwxr-xr-x 5 runner runner   4096 2026-12-22 22:34:29.250447449 +0000 .venv
-rw-r--r-- 1 runner runner  53333 2026-12-23 00:26:28.816359006 +0000 fit_checks.ipynb
-rw-r--r-- 1 runner runner  25929 2026-12-22 23:46:05.644616013 +0000 fit_readings.ipynb
-rw-r--r-- 1 runner runner 673828 2026-12-22 23:16:01.082036083 +0000 reproduce_cui_2013.ipynb
-rw-r--r-- 1 runner runner    359 2026-12-23 00:26:28.881541677 +0000 result.json
{
 "entry": "cui-2013",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_cui_2013.ipynb",
   "ok": true,
   "seconds": 2490,
   "error": null
[... 157 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/cui-2013-01.yaml
```

```
<persisted-output>
Output too large (68.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9b90f369-0196-4cd3-a274-bab7189c02ac/tool-results/b622sgik8.txt

Preview (first 2KB):
schema_version: 3
id: cui-2013-01
datasets:
- archive: crcns
  id: mt-1
  version: unversioned
  doi: 10.6080/K0X63JTX
  relation: primary
paper: doi:10.1523/jneurosci.0203-13.2013
date: 2026-12-22
entry: cui-2013
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 60,420p attempts/cui-2013-01.yaml | head -c 29500
```

```
notebook: reproduce_cui_2013.ipynb
  output: claim:subunit-formulation-equivalent
  notes: Rank-sum p = 0.95 between the MO model with Eq. 3 and with Eq. 4 (67 responses); 0.97, 0.92,
    0.87 and 0.94 on the other splits. The median paired difference is 0.0014 bits/spike (signed-rank
    p = 0.57). With tents on positive projections only the rank-sum p is 0.51, but Eq. 3 is better in
    the paired test (p = 9e-6, median 0.0105 bits/spike).
  deviations:
  - The function of Eq. 4 is not described. Ten tents on the signed log of the projected velocity are
    used, an assumption, following the ten tents of Eq. 3.
  - The penalty strengths are not in the paper. The kernel, speed tuning and sparseness penalties are
    common to all units (300, 300, 30), and smoothness is chosen from 10, 100 and 1000 on a reserved 20%
    of the fitting data (Methods, Modeling of MT neurons, gives the form of the penalties). Assumed, as
    the paper says only that the first two are the same for all cells; fit_readings.ipynb shows the predictions
    under other strengths and the claims with sparseness chosen per unit, and fit_checks.ipynb the claims
    with each strength changed up and down. The strengths were raised during development, and the zero
    ends of the kernel added, because many kernels first peaked at the first or last lag; the earlier
    settings are not run in the notebooks.
  - The kernel has 40 lags of 25 ms from 0 ms, as the Methods state (Modeling of MT neurons, Eq. 5), with
    its curvature penalty taking it as zero outside this range. Ten speed tents are equally spaced in
    log(1 + speed), the scale of LogSpeedTune.m in the data set. Both are assumptions.
[... 341 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 60,1052p attempts/cui-2013-01.yaml | tail -c +29501 | head -c 29500
```

```
because many kernels first peaked at the first or last lag; the earlier
    settings are not run in the notebooks.
  - The kernel has 40 lags of 25 ms from 0 ms, as the Methods state (Modeling of MT neurons, Eq. 5), with
    its curvature penalty taking it as zero outside this range. Ten speed tents are equally spaced in
    log(1 + speed), the scale of LogSpeedTune.m in the data set. Both are assumptions.
  - 68 distinct responses of monkey M1, less those for which the null model wins, in place of 94 units
    of two monkeys.
  assumed: true
  seed_sensitive: true
- claim: fig7b-dssup-drives-divergence
  outcome: reproduced
  notebook: reproduce_cui_2013.ipynb
  output: claim:fig7b-dssup-drives-divergence
  notes: In the adopted reading the NS-Sup model is closer to the MO model than the full model at all
    ten nonzero levels (paired and unpaired t test), and the DS-Sup model has rho = -0.375. This is not
    a firm result, as this split is the most favourable of the five. With stimuli on the whole grid the
    first part holds at 4 of 10 levels. On the other splits rho and the number of levels are -0.50 and
    0 (not reproduced), -0.40 and 10 (partially reproduced), -0.39 and 0 (not reproduced) and -0.40 and
    1 (not reproduced). It is not reproduced when the alternation runs to convergence, and it is partially
    reproduced without the five files with a repeated stimulus block.
[... 408 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 60,1052p attempts/cui-2013-01.yaml | tail -c +59001
```

```
ponse: No change of outcome. fit_checks.ipynb adds other penalty strengths and an alternation run
      to convergence, all with the same outcome (B7, B13).
  - claim: best-model-likelihood-gain
    agrees: true
    outcome: reproduced
    reason: 'Reproduced, weakly. Cell 22: only one of eight readings passes (O1b, O2b, median, with 15.2,
      8.7, 7.4%). The plain reading gives 23.2, 10.1, 14.1%.'
    response: No change of outcome. The conclusion now says that it rests on one of eight ways to compute
      the percentage and on the split.
  - claim: fig5a-both-components-add
    agrees: true
    outcome: partially_reproduced
    reason: 'Cell 23: both tests give p = 1.5e-8, which the selection builds in. No reading matches all
      three means.'
    response: No change.
  - claim: fig5b-circular-variance
    agrees: true
    outcome: partially_reproduced
    reason: 'Cell 24: with the other parts held fixed, medians are 0.55, 0.56, 0.96. NS-Sup exceeds DS-Sup
      (p = 1e-7). The alternated refit (0.65, 0.66, 0.94) would be reproduced.'
[... 127 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cat > $TMPDIR/w/dump.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells'],1):
    print(f"##### CELL {i} [{c['cell_type']}] id={c.get('id')} {c['metadata'].get('tags','')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain','')
        print('--- OUT\n'+''.join(t))
E
for n in reproduce_cui_2013 fit_checks fit_readings; do python3 $TMPDIR/w/dump.py executed/cui-2013/$n.ipynb > $TMPDIR/w/$n.txt; wc $TMPDIR/w/$n.txt; done
cat executed/cui-2013/.clean-run.json
python3 - <<'E'
import json
for n in ['reproduce_cui_2013','fit_checks','fit_readings']:
    a=json.load(open(f'executed/cui-2013/{n}.ipynb'));b=json.load(open(f'entries/cui-2013/{n}.ipynb'))
    print(n,[''.join(c['source']) for c in a['cells']]==[''.join(c['source']) for c in b['cells']])
E
head -c 29000 $TMPDIR/w/reproduce_cui_2013.txt
```

```
1566  19721 136049 /tmp/claude-1001/w/reproduce_cui_2013.txt
  594  5216 41101 /tmp/claude-1001/w/fit_checks.txt
  340  2350 17784 /tmp/claude-1001/w/fit_readings.txt
{
 "entry": "cui-2013",
 "hash": "63d5df964ca6832c13b31eae2dfa99c724d5e2a46572382b9fd02c36dae5241c",
 "finished": 1797985589,
 "results": [
  {
   "notebook": "reproduce_cui_2013.ipynb",
   "ok": true,
   "seconds": 2490,
   "sha256": "b0f73d75be01192e480c4a6ad3e06f31276487a1215b8a95935ac7361a6af69e"
  },
  {
   "notebook": "fit_readings.ipynb",
   "ok": true,
   "seconds": 1805,
   "sha256": "f29a997fff35857aff55f468a9e892c1c6dd797706ed76f9530b7ab28536d78a"
  },
[... 315 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/w/reproduce_cui_2013.txt | head -c 29500
```

```
of the frames; aperture path too: True

--- OUT
Cell13: 43128 frames; the stimulus from frame 21564 on equals its start in 1.0 of the frames; aperture path too: True

--- OUT
Cell14: 72190 frames; the stimulus from frame 36095 on equals its start in 1.0 of the frames; aperture path too: True

--- OUT
Cell15: 72192 frames; the stimulus from frame 36096 on equals its start in 1.0 of the frames; aperture path too: True

##### CELL 10 [code] id=c009 ['finding-bin-width']
# The description says spkbinned and eyeloc are at 25 ms.
import mtflow as F
o = F.load_raw(26)
print("dt", o["dt"], "ms; frames", len(o["opticflows"]), "; spkbinned", len(o["spkbinned"]), "; eyeloc", len(o["eyeloc"]),
      f"; stimulus {len(o['opticflows']) * o['dt'] / 1000:.0f} s, last spike {o['spkt'].max():.0f} s; at 25 ms spkbinned would last {len(o['spkbinned']) * .025:.0f} s")
--- OUT
dt 16.7 ms; frames 86256 ; spkbinned 86256 ; eyeloc 86256 ; stimulus 1440 s, last spike 1438 s; at 25 ms spkbinned would last 2156 s

[... 284 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58501 $TMPDIR/w/reproduce_cui_2013.txt | head -c 29500
```

```
or DS-Sup is below 0.3, so that component is almost untuned and its preferred direction is poorly determined. These points bear on the latencies and on the groups below.
##### CELL 22 [markdown] id=c018 
## Claims on the models and their selection

> `methods-exclusions` (blocked). Eight of the 102 units were excluded, two from M1 because a null model predicting the mean rate outperformed all stimulus-dependent models and six
> from M2 because the fitted receptive field did not align with the hand-mapped center.
##### CELL 23 [code] id=c019 
print("responses for which the null model beats all four models, by split:", {0: P.cells[P.null].tolist(), **{k: SEEDS[k]["null"] for k in SEEDS}})
print("M1 units in the paper 84; distinct responses here", len(P.cells), "; M2 units here 0")
--- OUT
responses for which the null model beats all four models, by split: {0: [4], 1000: [4, 54], 2000: [], 3000: [3, 5, 52, 53], 4000: [59]}
M1 units in the paper 84; distinct responses here 68 ; M2 units here 0

##### CELL 24 [markdown] id=c020 
The six M2 units are not in the data set, and 16 of the 84 M1 responses are missing behind the duplicated multisite files. In the 68 there are, the null model wins in 0 to 4 responses depending on the
split (one, Cell4, in the first), so the paper's two are within what random splits give. The claim is blocked for missing data. Later claims leave out the responses that fail on the split in use.

> `subunit-formulation-equivalent`. A model whose subunits respond to the velocity projected onto the preferred direction (Eq. 4) does not perform differently from the model with separate speed and direction tuning (Eq. 3).
##### CELL 25 [code] id=c021 ['claim:subunit-formulation-equivalent']
x = C.equivalent(P, True)
[... 340 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +88001 $TMPDIR/w/reproduce_cui_2013.txt | head -c 29500
```

```
tially_reproduced
amplitude/peak/grid/rate     r at 0 = 0.782, at 1 = 0.457, rho = -0.434 (p = 4e-15); partially_reproduced
amplitude/peak/grid/signal   r at 0 = 0.790, at 1 = 0.450, rho = -0.397 (p = 1e-12); partially_reproduced
amplitude/peak/aperture/rate r at 0 = 0.915, at 1 = 0.601, rho = -0.385 (p = 7e-12); partially_reproduced
amplitude/peak/aperture/signal r at 0 = 0.904, at 1 = 0.594, rho = -0.357 (p = 2e-10); partially_reproduced
seed +0    partially_reproduced   [ 0.93  0.61 -0.38]
seed +1000 reproduced             [ 0.86  0.62 -0.41]
seed +2000 reproduced             [ 0.91  0.64 -0.35]
seed +3000 partially_reproduced   [ 0.85  0.57 -0.35]
seed +4000 partially_reproduced   [ 0.9   0.6  -0.34]

--- OUT
<Figure size 950x340 with 2 Axes>
--- OUT
adopted reading: power/sum/aperture/rate ; mean correlation with MO, full ES at 0 to 100%: [0.93 0.93 0.93 0.93 0.93 0.92 0.91 0.9  0.88 0.84 0.61]

##### CELL 50 [markdown] id=c046 
**Result: partially reproduced.** The correlation of the two models falls with the share of nontranslational flow under every reading (Spearman rho -0.27 to -0.50, all p < 1e-5). With stimuli in the unit's aperture and the share taken in power it goes from 0.93 to 0.61 with rho = -0.38, close to the paper's
0.91, 0.67 and -0.38; the second value is just outside its tolerance (0.607 against a limit of 0.61). On two other splits all three values are within tolerance under some reading.

[... 359 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/w/fit_checks.txt | head -c 29900
```

```
##### CELL 1 [markdown] id=c00 
# Checks of the fit for Cui et al. (2013)

Paper. Cui Y, Liu LD, Khawaja FA, Pack CC, Butts DA (2013). Diverse suppressive influences in area MT and
selectivity to complex motion features. *J Neurosci* 33(42):16715-16728.
[doi:10.1523/jneurosci.0203-13.2013](https://doi.org/10.1523/jneurosci.0203-13.2013). The claims file was written from the
version of record.

Dataset. CRCNS mt-1, [doi:10.6080/K0X63JTX](https://crcns.org/data-sets/vc/mt-1), version `unversioned`: CRCNS does not
version its data sets, so there is one version to read. The files are streamed from the public bucket.

The claims are tested in `reproduce_cui_2013.ipynb`. No outcome is decided here. This notebook answers questions of the first verification round:

1. Is the velocity field the one of the data set's own script, and what do the README files say?
2. Does the scale of the translation agree across files?
3. Does the fit recover components that are known?
4. How far do the claims depend on the penalty strengths, on the limit of the alternation, and on the free sign of the speed tuning?
##### CELL 2 [code] id=c01 
import time
from concurrent.futures import ProcessPoolExecutor
[... 423 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29901 $TMPDIR/w/fit_checks.txt; cat $TMPDIR/w/fit_readings.txt | tail -c 22000
```

```
speed penalty / 10   reproduced             [0.26 0.27 0.5 ]
   speed penalty x 10   reproduced             [0.22 0.3  0.46]
   sparseness / 3       reproduced             [0.4  0.36 0.58]
   sparseness x 3       reproduced             [0.06 0.   0.33]
   30 rounds            reproduced             [0.25 0.3  0.44]
   speed tuning >= 0    reproduced             [0.25 0.3  0.47]

fig6a-antagonistic-with-nssup
   main                 not_reproduced         [0.25 0.5 ]
   kernel penalty / 10  not_reproduced         [0.33 0.5 ]
   kernel penalty x 10  reproduced             [0.36 0.57]
   speed penalty / 10   not_reproduced         [0.2  0.33]
   speed penalty x 10   not_reproduced         [0.14 0.25]
   sparseness / 3       reproduced             [0.5  0.83]
   sparseness x 3       not_reproduced         [0.25 0.33]
   30 rounds            not_reproduced         [0.25 0.5 ]
   speed tuning >= 0    not_reproduced         [0.25 0.5 ]

fig7a-flow-correlations

[... 471 more lines not kept]
```

**Agent**

I've read the report, the record and the executed outputs. Next I'll read the rest of the notebook and the helper code behind the decoding numbers, which moved between machines.

**Agent calls Bash**

```bash
tail -c +117400 $TMPDIR/w/reproduce_cui_2013.txt
```

```
ed reading the gain is largest for opponent units (45, 47 and 20%), smaller for orthogonal ones (9, 12 and 6%), and negative for vx and vy in antagonistic ones. No other reading of the decoding printed above changes the outcome. Only 4 antagonistic units have both components, and the sizes of the gains change
much between splits; on one split the antagonistic and orthogonal groups gain in all three dimensions, and the opponent group in vz.

> `decoding-degrades-off-center`. Decoding by both models gets significantly worse when the stimulus is not at the center of the receptive field.
##### CELL 61 [code] id=c057 ['claim:decoding-degrades-off-center']
x = C.off_centre(D, True)
seeds("decoding-degrades-off-center", x)
--- OUT
decoder fitted at the centre, object 5 deg away: MO [  8.49   8.74 121.41] against [ 2.24  2.11 13.47]; ES [  8.36   8.7  120.28] against [ 1.89  1.83 11.73]; worse at p < 0.05 in 6 of 6

--- OUT
decoder fitted at the centre, object 10 deg away: MO [ 13.22  14.07 137.81] against [ 2.24  2.11 13.47]; ES [ 13.44  15.46 138.55] against [ 1.89  1.83 11.73]; worse at p < 0.05 in 6 of 6

--- OUT
decoder fitted off centre  , object 5 deg away: MO [ 2.22  2.2  13.99] against [ 2.24  2.11 13.47]; ES [ 1.97  1.95 12.48] against [ 1.89  1.83 11.73]; worse at p < 0.05 in 2 of 6

--- OUT
decoder fitted off centre  , object 10 deg away: MO [ 2.67  2.53 15.01] against [ 2.24  2.11 13.47]; ES [ 2.3   2.17 13.34] against [ 1.89  1.83 11.73]; worse at p < 0.05 in 6 of 6
seed +0    reproduced             {'centre': True, 'moved': False}
seed +1000 reproduced             {'centre': True, 'moved': False}
[... 204 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 170,420p entries/cui-2013/mtsim.py; cat entries/cui-2013/mtchecks.py | head -60
```

```
vt = np.degrees(vel[:, :2] / Z)
    e = -vel[:, 2] / Z
    ge = gradients(0 * e, 0 * e, e, 0 * e) if flip else gradients(e, 0 * e, 0 * e, 0 * e)
    c = centre(models["E"]["comps"][0].w)
    out = {k: [] for k in keys}
    for q in range(4):
        r = q * np.pi / 2
        X = np.cos(r) * (GX - c[0]) - np.sin(r) * (GY - c[1])
        Y = np.sin(r) * (GX - c[0]) + np.cos(r) * (GY - c[1])
        for sx in range(-10, 11, 5):
            for sy in range(-10, 11, 5):
                for k in keys:
                    out[k].append(respond(models[k], top, vt, ge, (X + sx, Y + sy), (offset, 0.0), 10.0, r, gain))
    return {k: np.array(v) for k, v in out.items()}


def lstsq_fit(X, V):
    A = np.c_[X, np.ones(len(X))]
    return np.linalg.lstsq(A, V, rcond=1e-10)[0]

[... 166 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 225,480p entries/cui-2013/mtclaims.py
```

```
return out


def simulate(P, k, claim="fig7b-mo-es-diverge"):
    """The simulation of Figure 7B and 7C under every reading, stacked over units."""
    out, I = {}, np.flatnonzero(P.both)
    for mix in ("power", "amplitude"):
        for gain in ("sum", "peak"):
            for ext in ("grid", "aperture"):
                rng = np.random.default_rng(seed_of(claim, k))
                M = [S.flow_simulation(P.R[i]["models"], P.R[i]["top"], P.R[i]["sd"], P.R[i]["diam"], rng, mix, gain, ext) for i in I]
                for o in ("rate", "signal"):
                    key = (mix, gain, ext, o)
                    out[key] = {m: np.array([x[o, m] for x in M]) for m in ("ESN", "ES", "EN")}
                    out[key].update({("t", m): np.array([x[o, "trans", m] for x in M]) for m in S.KEYS})
    return out


# The reading adopted for the simulations (assumption): fraction of power (the axis of Figure 7B), stimulus
# held constant, output the firing rate, and stimuli within the unit's aperture, as every optic flow stimulus
[... 219 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 415,470p attempts/cui-2013-01.yaml; grep -n -A45 "id: fig8c-nssup-no-further-gain\|id: fig8c-es\|id: fig5c-supp\|id: fig7c" claims/cui-2013.yaml | head -230; sed -n 1,60p claims/cui-2013.yaml; cat questions/README.md | head -40
```

```
seed_sensitive: true
- claim: size-tuning-nssup-strength
  outcome: blocked
  blocked_by: data_missing
  notebook: reproduce_cui_2013.ipynb
  notes: The random-dot size tuning is not in the data set.
- claim: opponent-below-baseline
  outcome: blocked
  blocked_by: data_missing
  notebook: reproduce_cui_2013.ipynb
  notes: The random-dot direction tuning and the baseline rate are not in the data set.
- claim: fig7a-flow-correlations
  outcome: not_reproduced
  notebook: reproduce_cui_2013.ipynb
  output: claim:fig7a-flow-correlations
  notes: On the held-out segments the model with both components predicts the correlation better than
    the MO model for 1 of 6 flow components, vertical translation (p = 0.02), and for the same one under
    the two other lags. It is 0 to 2 of 6 on the other splits, over all readings. On all the data, the
    other reading of the criterion, it is again 1 of 6 at every lag. At the lag of the kernel's peak,
    25 of the 27 units have a measured correlation with a nontranslational component at p < 0.05 taking
[... 261 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "decod\|linear\|velocity of" paper/10*.txt | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 405,470p paper/10*.txt; sed -n 795,870p paper/10*.txt; sed -n 980,1000p paper/10*.txt; sed -n 60,110p claims/cui-2013.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1,185p entries/cui-2013/mtsim.py
```

```
"""Measures on fitted models and simulations for the claims of Cui et al. (2013).

Eq. numbers are the paper's. Choices the paper leaves open are named in the docstrings; the claims
file (claims/cui-2013.yaml) lists the readings."""
import numba as nb
import numpy as np
from scipy.interpolate import CubicSpline

from mtflow import GX, GY, NX, NSP, softplus

KEYS = ("E", "ES", "EN", "ESN")


def latency(k, lobe="largest"):
    """Peak of a cubic spline through five points around the kernel's peak, ms (paper, Measurement of the
    properties of suppressive components, last paragraph). Lag 0 is the bin of the response itself. The sign of a
    kernel is not constrained in the fit: the peak is that of the lobe with the largest absolute value, or, with
    lobe='positive', the largest positive value, which is a smaller lobe when the main one is negative."""
    k = k * np.sign(k[np.abs(k).argmax()]) if lobe == "largest" else k
    i = int(np.clip(np.argmax(k), 2, len(k) - 3))
[... 163 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cat > $TMPDIR/w/cache.py <<'E'
import sys,time,pickle,os
sys.path.insert(0,'entries/cui-2013')
sys.dont_write_bytecode=True
import mtflow as F
D=sys.argv[1]
if __name__=='__main__':
    t=time.time()
    one = dict(free=True, eq4=("signed",), tents=True)
    r=F.run_units({0: dict(k=0, free=True, eq4=("signed", "rect"), tents="all"), **{k: dict(k=k, **one) for k in (1000, 2000, 3000, 4000)}})
    pickle.dump(r,open(D+'/main.pkl','wb')); print('main',time.time()-t,flush=True)
E
P=executed/cui-2013/.venv/bin/python; $P -c "import numba,scipy,numpy;print(numpy.__version__)"
(nohup $P $TMPDIR/w/cache.py $TMPDIR/w > $TMPDIR/w/cache.log 2>&1 &) ; sleep 1; grep -n "def \|stamp\|fresh\|clean-run" tools/entry.py | head -80; grep -n "def run_units" -A30 entries/cui-2013/mtflow.py; sed -n 1,40p transcripts/cui-2013/verifier-1-report.md | cut -c1-400; grep -n -i "NS-Sup-only\|2 of 4\|criterion\|fig8d\|incomplete" transcripts/cui-2013/verifier-1-report.md
```

**Agent calls Bash**

```bash
ls attempts/*.yaml | wc -l; grep -l "round" attempts/*.yaml | head -0; grep -rn "\"findings\"" -A40 tools/schemas/attempt*.json schemas/attempt*.json 2>/dev/null | head -20; ls schema* tools | head -40; grep -ln "finding: 1" attempts/*.yaml | head -5
```

```
Fri Dec 25 00:02:23 UTC 2026
2.5.5
25:`run` builds a fresh virtual environment from the lock file and executes each
30:A run that passes leaves a stamp beside the executed copies (.clean-run.json):
33:so, without executing anything; --fresh executes all the same.
68:STAMP = ".clean-run.json"                 # beside the executed copies: what they were made from (entry_hash)
80:    def __init__(self):
83:    def error(self, where, message: str) -> None:
88:def dataset_id(record: dict) -> str | None:
97:def dataset_ids(record: dict) -> list[str]:
102:def claims_paths() -> list[Path]:
108:def claims_target(data: dict) -> tuple:
113:def lookup(index: dict, attempt: dict):
122:def schema(name: str) -> Draft202012Validator:
133:def _parsed(text: str):
141:def _schema_errors(text: str, schema_name: str) -> tuple[str, ...]:
147:def load(report: Report, path: Path):
155:def validate(report: Report, path: Path, schema_name: str) -> dict | None:
164:def _plain(value):
175:def code_of(notebook_path: Path) -> str:
[... 81 more lines not kept]
```

```
582
schemas/attempt.schema.json:466:          "findings": {
schemas/attempt.schema.json-467-            "description": "From protocol pilot-18, in round 2: what the verifier said of each finding the record rates `critical` (docs/protocol.md, the attempt record).",
schemas/attempt.schema.json-468-            "type": "array",
schemas/attempt.schema.json-469-            "items": {
schemas/attempt.schema.json-470-              "type": "object",
schemas/attempt.schema.json-471-              "additionalProperties": false,
schemas/attempt.schema.json-472-              "required": [
schemas/attempt.schema.json-473-                "finding",
schemas/attempt.schema.json-474-                "agrees"
schemas/attempt.schema.json-475-              ],
schemas/attempt.schema.json-476-              "properties": {
schemas/attempt.schema.json-477-                "finding": {
schemas/attempt.schema.json-478-                  "description": "The finding's number in this record's `findings`, from 1.",
schemas/attempt.schema.json-479-                  "type": "integer",
schemas/attempt.schema.json-480-                  "minimum": 1
schemas/attempt.schema.json-481-                },
schemas/attempt.schema.json-482-                "agrees": {
schemas/attempt.schema.json-483-                  "description": "Whether the verifier agreed that the outputs show the finding and that it is critical.",
schemas/attempt.schema.json-484-                  "type": "boolean"
[... 46 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1523-jneurosci.0203-13.2013.pdf",
 "pages": "12"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 486,520p schemas/attempt.schema.json; grep -n -i "split\|part of" attempts/*.yaml | grep -i "critical\|finding" | grep -i "would split\|split it\|split the finding\|split in" | head -20; grep -n "agrees" tools/entry.py | head -20; grep -n "critical" tools/build_site.py | head; cat $TMPDIR/w/cache.log; executed/cui-2013/.venv/bin/python -c "import fitz" ; which mutool pdftocairo gs
```

```
Exit code 1
                "severity": {
                  "description": "The severity the verifier would give, where it differs.",
                  "enum": [
                    "critical",
                    "major",
                    "minor",
                    "none"
                  ]
                },
                "reason": {
                  "description": "The verifier's reason, in its own words.",
                  "type": "string"
                },
                "response": {
                  "description": "What the author changed or replied.",
                  "type": "string"
                }
              }
            }
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 340,420p tools/entry.py; sed -n 596,632p tools/entry.py; sed -n 1,40p entries/cui-2013/mtsim.py >/dev/null; grep -n "def seed_of" -A6 entries/cui-2013/*.py; pip list 2>/dev/null | grep -i -E "pymupdf|pypdf|nbformat|yaml"
```

```
# by listing none: the latest attempt names each note that was there when it was made (docs/protocol.md,
        # "Notes from the paper's authors"), so that the authors' input is never used unseen.
        if path == mine[-1] and version and int(version[1]) >= 17:
            import author_notes
            import paper_records
            key = paper_records.key_of_doi(attempt["paper"])
            there = [n["issue"] for n in (author_notes.load(key) if key else []) if str(n["date"]) <= str(attempt.get("date"))]
            named = (attempt.get("provenance") or {}).get("author_notes") or []
            for issue in named:
                if issue not in there:
                    report.error(where, f"`provenance: author_notes` names {issue}, which is not a note in "
                                        f"papers/author-notes/{key}.yaml")
            if there and not named:
                report.error(where, f"the paper's authors had sent notes (papers/author-notes/{key}.yaml) when this "
                                    "attempt was made; list those it used under `provenance: author_notes`")
        for n, f in enumerate(attempt.get("findings") or [], 1):
            if told and f.get("kind") in ("other", "selection_undocumented") and not f.get("about"):
                report.error(where, f"finding {n} ({f.get('kind')}): say what it is about, `about: data` or `about: paper`")
            about = f.get("about") or ("paper" if f.get("kind") in ("methods_unavailable", "code_mismatch",
                                                                   "paper_inconsistency") else "data")
[... 107 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/edit1.py <<'E'
import re
p='entries/cui-2013/mtsim.py'; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
rep('''def decode(G, V, rng, reading="heldout", units=None, draws=20, ncell=200, share=True, G2=None, V2=None, nrep=10, win=1.0):
''','''@nb.njit(cache=False)
def _poisson(u, lam):
    """Poisson counts by inversion: the smallest n whose cumulative probability reaches u."""
    out = np.empty(u.shape)
    for i in range(u.shape[0]):
        for j in range(u.shape[1]):
            m, n = lam[i, j], 0
            p = c = np.exp(-m)
            while c < u[i, j] and n < m + 12 * np.sqrt(m) + 40:
                n += 1
                p *= m / n
                c += p
            out[i, j] = n
    return out


def poisson_counts(rng, lam):
    """Poisson counts from one uniform number per value. A generator's own Poisson method uses a number of draws that depends
    on the rates, so rates that differ in the last digits between machines change every later draw. Here they change a count only
    where the uniform number lies next to a step. Above 600 the count is a rounded normal value of the same mean and variance."""
    u = rng.random(lam.shape)
    big = lam > 600
    n = _poisson(u, np.where(big, 1.0, lam))
    if big.any():
        n[big] = np.maximum(np.round(lam[big] + np.sqrt(lam[big]) * ndtri(u[big])), 0)
    return n


def decode(G, V, rng, reading="heldout", units=None, draws=20, ncell=200, share=True, G2=None, V2=None, nrep=10, win=1.0, noise=None):
''')
rep('''    error without noise. With G2 the thresholds are those set on the training motions."""
''','''    error without noise. With G2 the thresholds are those set on the training motions. `noise` is the generator of
    the counts; without it they come from `rng` by its own Poisson method, so that the cells drawn depend on the rates."""
    count = rng.poisson if noise is None else lambda x: poisson_counts(noise, x)
''')
rep("rng.poisson(win * np.tile(X, (nrep, 1))).astype(float)","count(win * np.tile(X, (nrep, 1))).astype(float)")
rep("rmse(rng.poisson(win * np.tile(X2, (nrep, 1))), W","rmse(count(win * np.tile(X2, (nrep, 1))), W")
rep("from scipy.interpolate import CubicSpline\n","from scipy.interpolate import CubicSpline\nfrom scipy.special import ndtri\n")
open(p,'w').write(s)

p='entries/cui-2013/mtclaims.py'; s=open(p).read()
rep('''def _errors(D, gain, reading, claim, share=True, units=None):
    rng = np.random.default_rng(seed_of(claim, D["k"]))
''','''def _errors(D, gain, reading, claim, share=True, units=None, own=False, add=0):
    """Errors of the decoder. The cells come from the claim's generator and the Poisson counts from its second one (seed + 1).
    own=True takes the counts from the first one too. add moves both seeds."""
    rng = np.random.default_rng(seed_of(claim, D["k"]) + add)
    noise = None if own else np.random.default_rng(seed_of(claim, D["k"]) + add + 1)
''')
rep('''"noise", units, share=share)
''','''"noise", units, share=share, noise=noise)
''')
rep('''D["V"], rng, reading, units, share=share, **kw)''','''D["V"], rng, reading, units, share=share, noise=noise, **kw)''')
rep('''    res = {}
    base = S.decode(D["G"]["sum", 0.0], D["V"], np.random.default_rng(seed_of(claim, D["k"])), "noise")
''','''    res, gen = {}, lambda j=0: np.random.default_rng(seed_of(claim, D["k"]) + j)
    base = S.decode(D["G"]["sum", 0.0], D["V"], gen(), "noise", noise=gen(1))
''')
rep('''            rng = np.random.default_rng(seed_of(claim, D["k"]))
            if mode == "centre":
                e = S.decode(D["G"]["sum", 0.0], D["V"], rng, "noise", G2=D["G"]["sum", off], V2=D["V"])
            else:
                e = S.decode(D["G"]["sum", off], D["V"], rng, "noise")
''','''            if mode == "centre":
                e = S.decode(D["G"]["sum", 0.0], D["V"], gen(), "noise", G2=D["G"]["sum", off], V2=D["V"], noise=gen(1))
            else:
                e = S.decode(D["G"]["sum", off], D["V"], gen(), "noise", noise=gen(1))
''')
rep('''def nssup_gain(D, show=False):''','''def draws_check(D, n=20):
    """fig8c-es-decodes-better and fig8c-nssup-no-further-gain in the adopted reading under other draws of cells and counts, for
    both ways a constant motion can drive the kernels, and with the counts taken from the generator of the cells."""
    t = lambda e, a: (np.array([ttest_ind(e[:, a, c], e[:, 2, c]).pvalue for c in range(3)]), 100 * (1 - e[:, 2].mean(0) / e[:, a].mean(0)))
    e = _errors(D, "sum", "noise", DEC, own=True)
    for a, nme in ((0, "MO"), (1, "DS only")):
        p, r = t(e, a)
        print(f"counts from the generator of the cells, gain sum: full ES error lower than {nme} by {f2(r)} %, p {np.round(p, 3)}")
    for g in ("sum", "peak"):
        E = [_errors(D, g, "noise", DEC, add=2 * j) for j in range(n)]
        for a, nme in ((0, "MO"), (1, "DS only")):
            p, r = map(np.array, zip(*(t(e, a) for e in E)))
            low = (p < 0.05) & (r > 0)
            print(f"{n} draws, gain {g}: full ES error lower than {nme} by {f2(r.min(0))} to {f2(r.max(0))} % (vx, vy, vz); lower at p < 0.05 in {low.sum(0)} draws, in all three dimensions in {low.all(1).sum()}, in none in {(~low.any(1)).sum()}")


def nssup_gain(D, show=False):''')
open(p,'w').write(s)
E
python3 $TMPDIR/w/edit1.py; git diff --stat; date -u; cat $TMPDIR/w/cache.log; grep -n "decode(" entries/cui-2013/*.py
```

```
entries/cui-2013/mtclaims.py         |  36 ++++++---
 entries/cui-2013/mtsim.py            |  39 ++++++++-
 tools/api_schemas/common.schema.json |   6 +-
 tools/build_site.py                  | 151 +++++++++++++++++------------------
 tools/site_assets/app.css            |   9 +--
 5 files changed, 141 insertions(+), 100 deletions(-)
Fri Dec 25 00:03:00 UTC 2026
entries/cui-2013/mtclaims.py:343:        return S.decode(D["G"]["sum", "many"], D["Vm"], rng, "heldout", units, share=share, G2=D["G"]["sum", "test"], V2=D["V2"])
entries/cui-2013/mtclaims.py:346:        return S.decode(D["G"]["sum", "flip"], D["V"], rng, "noise", units, share=share, noise=noise)
entries/cui-2013/mtclaims.py:350:    return S.decode(D["G"][gain, 0.0], D["V"], rng, reading, units, share=share, noise=noise, **kw)
entries/cui-2013/mtclaims.py:436:    base = S.decode(D["G"]["sum", 0.0], D["V"], gen(), "noise", noise=gen(1))
entries/cui-2013/mtclaims.py:441:                e = S.decode(D["G"]["sum", 0.0], D["V"], gen(), "noise", G2=D["G"]["sum", off], V2=D["V"], noise=gen(1))
entries/cui-2013/mtclaims.py:443:                e = S.decode(D["G"]["sum", off], D["V"], gen(), "noise", noise=gen(1))
entries/cui-2013/mtsim.py:233:def decode(G, V, rng, reading="heldout", units=None, draws=20, ncell=200, share=True, G2=None, V2=None, nrep=10, win=1.0, noise=None):
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/cache2.py <<'E'
import sys,time,pickle,os
sys.path.insert(0,'entries/cui-2013')
sys.dont_write_bytecode=True
import mtflow as F
D=sys.argv[1]
if __name__=='__main__':
    while not os.path.exists(D+'/main.pkl'): time.sleep(5)
    time.sleep(5); t=time.time()
    B = dict(F.PEN)
    SETS = {"main": {}, "kernel penalty / 10": dict(pen=dict(B, kernel=30.0)), "kernel penalty x 10": dict(pen=dict(B, kernel=3000.0)), "speed penalty / 10": dict(pen=dict(B, speed=30.0)),
        "speed penalty x 10": dict(pen=dict(B, speed=3000.0)), "sparseness / 3": dict(pen=dict(B, sparse=10.0)), "sparseness x 3": dict(pen=dict(B, sparse=100.0)),
        "30 rounds": dict(maxit=30), "speed tuning >= 0": dict(pos_speed=True)}
    r=F.run_units({n: dict(k=0, **kw) for n, kw in SETS.items()})
    pickle.dump(r,open(D+'/sets.pkl','wb')); print('sets',time.time()-t,flush=True)
E
P=$PWD/executed/cui-2013/.venv/bin/python
(nohup $P $TMPDIR/w/cache2.py $TMPDIR/w > $TMPDIR/w/cache2.log 2>&1 &)
cat > $TMPDIR/w/t.py <<'E'
import sys; sys.dont_write_bytecode=True
sys.path.insert(0,'entries/cui-2013')
import mtsim as S,numpy as np,time
from scipy.stats import poisson
r=np.random.default_rng(1); lam=np.exp(r.uniform(-8,np.log(590),(300,200))); lam[0,:5]=0
u=r.random(lam.shape); a=S._poisson(u,lam); print('match ppf',(a==poisson.ppf(u,lam))[1:].mean(), a[0,:5])
L=np.tile(np.r_[0.01,1,20,300,599,900,5000],(200000,1)); t=time.time(); n=S.poisson_counts(np.random.default_rng(2),L); print(n.mean(0),n.var(0),time.time()-t)
E
$P $TMPDIR/w/t.py
```

```
match ppf 1.0 [0. 0. 0. 0. 0.]
[9.63000000e-03 9.95280000e-01 1.99876450e+01 3.00060335e+02
 5.99036740e+02 9.00103285e+02 5.00025706e+03] [9.63726310e-03 9.91277722e-01 2.00076124e+01 3.00904015e+02
 6.01012640e+02 8.94878497e+02 4.98394401e+03] 0.32393693923950195
```

**Agent**

The sampler matches SciPy's quantile function exactly. While the fits run, I'll make the notebook edits that don't depend on the decoding numbers.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/nb.py <<'E'
import nbformat
class NB:
    def __init__(s,n): s.p=f'entries/cui-2013/{n}.ipynb'; s.nb=nbformat.read(s.p,4); s.c={c.get('id'):c for c in s.nb.cells}
    def rep(s,i,a,b):
        c=s.c[i]; assert c.source.count(a)==1,(i,c.source.count(a),a[:70]); c.source=c.source.replace(a,b)
    def after(s,i,cell):
        k=[c.get('id') for c in s.nb.cells].index(i); s.nb.cells.insert(k+1,cell); s.c[cell.id]=cell
    def save(s): nbformat.validate(s.nb); nbformat.write(s.nb,s.p)
def code(i,src,tags): 
    c=nbformat.v4.new_code_cell(src.strip('\n')); c.id=i; c.metadata={'tags':tags}; return c
E
cat > $TMPDIR/w/edit2.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]); from nb import *
m=NB('reproduce_cui_2013')
c=m.c['c005']; c.source='''# spkt goes on after the stimulus ends in 18 files. Cell6 is the 19th: its excess spikes come before the stimulus (next cells).
import numpy as np, pandas as pd, mtflow as F
rows = []
for i in F.UNITS:
    o = F.load_raw(i); s = np.sort(o["spkt"]); n = len(o["spkbinned"]); T = n * o["dt"] / 1000
    h = np.histogram(s * 1000, np.arange(n + 1) * o["dt"])[0]
    rows.append(dict(file=i, spikes=len(s), after=int((s > T).sum()), last_min=(s[-1] - T) / 60, r_during=np.corrcoef(h, o["spkbinned"])[0, 1]))
late = pd.DataFrame(rows)
over = late[late.after > 0.05 * late.spikes]
print("files with over 5% of spkt after the length of the stimulus:", len(over), over.file.tolist())
o18 = over[over.file != 6]
print(f"without Cell6: {len(o18)} files, {o18.after.min()} to {o18.after.max()} spikes after the stimulus ({(o18.after / o18.spikes).min():.2f} to {(o18.after / o18.spikes).max():.2f} of spkt), the last one {o18.last_min.min():.1f} to {o18.last_min.max():.1f} min after its end")
print(f"during the stimulus spkt matches spkbinned in these files: correlation {o18.r_during.min():.3f} to {o18.r_during.max():.3f}")
print("largest share after the stimulus in the other files:", round(float((late.after / late.spikes)[~late.file.isin(over.file)].max()), 4))'''
m.after('c005',code('r2-shared','''
# Cell33 and Cell34, labelled as two units, hold the same spikes after their stimuli.
import numpy as np, mtflow as F
end, isi = {}, {}
for i in (33, 34):
    o = F.load_raw(i); s = np.sort(o["spkt"]); T = len(o["spkbinned"]) * o["dt"] / 1000
    end[i] = s[s > T] - T
    isi[i] = np.round(np.diff(end[i]) * 1e4).astype(int)
    print(f"Cell{i} {o['cellid']}, RFloc {np.ravel(o['RFloc'])}: stimulus {T:.1f} s, {(s <= T).sum()} spikes in it, {len(end[i])} after it, the last at {s[-1]:.1f} s")
n = min(map(len, isi.values()))
print("intervals between the spikes after the stimulus equal, from the last one back:", int((isi[33][-n:] == isi[34][-n:]).sum()), "of", n)
''',['finding-shared-spikes']))
m.c['c005'].metadata['tags']=['finding-spikes-after-stimulus']
m.rep('c014','''- *Split (O7).*''','''- *Alternation.* The paper gives no stopping rule. Each fit stops when a round adds almost nothing, or after 8 rounds. `fit_checks.ipynb` repeats the claims with 30 rounds.
- *Split (O7).*''')
m.rep('c032','''The way the peak is taken does not rescue the claim.''','''Of the other penalty strengths tried on this split (`fit_checks.ipynb`), a kernel penalty ten times stronger makes it a partial reproduction, with NS-Sup 56 ms late.
The way the peak is taken does not rescue the claim.''')
m.rep('c034',''' (p = 0.006), because its weights are larger.''',''' (p = 0.006).''')
m.rep('c038','''On two splits the two outer bins are the largest, which would be a partial reproduction.''','''On two splits the two outer bins are the largest, which would be a partial reproduction; so it is on this split without the fixation rule, and on three of the five splits with 24 lags (`fit_readings.ipynb`).''')
m.rep('c042','''On one other split it is 4 of 5 with NS-Sup, which would be a reproduction.''','''On one other split the shares are 0.44 and 0.80, which would be a reproduction. So they are on this split with a kernel penalty ten times stronger (0.36 and 0.57) or a sparseness penalty three times weaker (0.50 and 0.83).''')
m.rep('c048','''and on the fourth rho is outside its tolerance.''','''and on the fourth rho is outside its tolerance.
It also depends on the settings of the fit. Of the eight changes in `fit_checks.ipynb` it holds under two, a kernel penalty ten times weaker and a sparseness penalty three times stronger. It is not reproduced with a kernel or a speed penalty ten times stronger or with 30 rounds, and partially reproduced under the other three.''')
m.rep('c050','''The unpaired test finds nothing.''','''The claims file lists both a paired and an unpaired t test, as the paper says only "t test". The paired one is adopted, an assumption, since the two models are of the same units. The unpaired test finds a difference at 0 of 4 levels, which would be no reproduction, so the outcome rests on this choice.''')
m.rep('c050','''which would be a failure to reproduce.''','''which would be a failure to reproduce. So it is on this split under four of the six changes of the penalties (`fit_checks.ipynb`).''')
m.rep('c060','''19 files have spikes with no stimulus, two of these the same ones,''','''18 files have spikes after the stimulus ends, Cell33 and Cell34 the same ones,''')
m.rep('c060','''the function of Eq. 4, the stimuli of Figure 7 and the noise of Figure 8 are assumptions.''','''the limit of the alternation, the function of Eq. 4, the stimuli of Figure 7, and the noise and the kernel gain of Figure 8 are assumptions.''')
m.save()
k=NB('fit_checks')
k.c['c15b' if 'c15b' in k.c else 'c16'].source+='''
print("\\nOutcomes that differ from the main fit, over the eight changes")
for c in EV["main"][1]:
    if c not in ("null", "latency"):
        diff = {n: SHORT[e[c][0]] for n, (_, e) in EV.items() if e[c][0] != EV["main"][1][c][0]}
        print(f"   {c:31}{SHORT[EV['main'][1][c][0]]:12}{len(diff)} differ", diff or "")'''
k.save()
r=NB('fit_readings')
r.rep('c008','''where the two outer bins of the direction difference are the largest.''','''where the two outer bins of the direction difference are the largest, and on three of the five splits with 24 lags.''')
r.save()
E
grep -n "maxit\|MAXIT" entries/cui-2013/mtflow.py | head; python3 $TMPDIR/w/edit2.py $TMPDIR/w && git diff --stat -- entries; date -u; cat $TMPDIR/w/*.log
```

```
16:- Alternation: at most MAXIT rounds, stopped when a round gains under TOL nats: standard choice;
47:MAXIT, TOL = 8, 2.0
363:    def __init__(self, d, train, L=NLAG, pen=PEN, sparse_grid=None, smooth_grid=SMOOTH, res=None, maxit=MAXIT, pos_speed=False):
364:        self.d, self.L, self.pen, self.maxit, self.pos_speed = d, L, pen, maxit, pos_speed
513:                                    options=dict(maxiter=10, xatol=0.01))
533:                         bounds=[(0.05, 8), (None, None), (None, None), (-3, 3)], options=dict(maxiter=25))
562:        for it in range(self.maxit):
572:        m["converged"] = bool(it + 1 < self.maxit)
681:def fit_unit(d, seed, L=NLAG, sparse_grid=None, free=False, eq4=(), tents=False, pen=PEN, maxit=MAXIT, pos_speed=False):
685:    F = Fitter(d, tr, L, pen, sparse_grid, res=res, maxit=maxit, pos_speed=pos_speed)
 entries/cui-2013/fit_checks.ipynb         | 29 ++++++-----
 entries/cui-2013/fit_readings.ipynb       |  4 +-
 entries/cui-2013/mtclaims.py              | 36 +++++++++----
 entries/cui-2013/mtsim.py                 | 39 ++++++++++++--
 entries/cui-2013/reproduce_cui_2013.ipynb | 87 +++++++++++++++++++++----------
 5 files changed, 140 insertions(+), 55 deletions(-)
Fri Dec 25 00:03:46 UTC 2026
```

**Agent calls Bash**

```bash
P=$PWD/executed/cui-2013/.venv/bin/python; sed -n 8,30p entries/cui-2013/mtflow.py
cat > $TMPDIR/w/edit3.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]); from nb import *
m=NB('reproduce_cui_2013'); m.rep('c014','Each fit stops when a round adds almost nothing, or after 8 rounds.','Each fit stops when a round gains under 2 nats, or after 8 rounds.'); m.save()
p='entries/cui-2013/mtflow.py'; s=open(p).read()
a="stopped when a round gains under TOL nats: standard choice;"; assert s.count(a)==1
s=s.replace(a,"stopped when a round gains under TOL nats: an assumption (fit_checks.ipynb runs 30 rounds);"); open(p,'w').write(s)
E
python3 $TMPDIR/w/edit3.py $TMPDIR/w
cat > $TMPDIR/w/run_cells.py <<'E'
import sys,nbformat; sys.dont_write_bytecode=True; sys.path.insert(0,'entries/cui-2013')
nb=nbformat.read('entries/cui-2013/reproduce_cui_2013.ipynb',4) if 0 else __import__('json').load(open('entries/cui-2013/reproduce_cui_2013.ipynb'))
g={}
for c in nb['cells']:
    if c.get('id') in sys.argv[1:]: exec(''.join(c['source']),g)
E
sed -i 's/import sys,nbformat/import sys/' $TMPDIR/w/run_cells.py; $P $TMPDIR/w/run_cells.py c005 r2-shared; sed -n 8,30p entries/cui-2013/mtflow.py
```

```
to it: claims O5 (a), and the data set's own DemoScript.m and GetVelField.m.
- Speed on a log(1 + speed) scale: the data set's LogSpeedTune.m; the ticks of the paper's Figure 3B
  (0, 1, 2, 4, 8, 16) are spaced this way. Ten tents equally spaced on it up to the 99th percentile of
  the unit's stimulus speed, and zero output at zero speed: standard choice (claims O5, O6).
- The kernel is taken as zero outside its range, before lag 0 and after the last lag, in its curvature
  penalty; without this the penalty leaves a linear trend free: standard choice.
- Penalties: kernel and speed curvature and sparseness common to all units (claims O3 a), values are
  assumptions, stated in PEN below; smoothness from SMOOTH, per unit and component, on the reserved 20%.
- Alternation: at most MAXIT rounds, stopped when a round gains under TOL nats: standard choice;
  fit_checks.ipynb repeats the fit with 30 rounds.
- Signs: only the spatial weights are constrained (paper, Modeling of MT neurons, "rectified spatial
  weighting functions"). Kernels and speed tunings are free in sign, so a component with weights <= 0 can
  raise the rate at some lags; mtsim.main_sign says which do. pos_speed=True bounds the speed tunings at
  zero, a variant.
"""
import io
import os
import zipfile
import zlib

[... 33 more lines not kept]
```

**Agent**

Noted. I'll split the decoding checks into independent parts and run them side by side. First I'll tidy a duplicated docstring phrase, then see how far the fits have got.

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/cui-2013/mtflow.py'; s=open(p).read()
a="an assumption (fit_checks.ipynb runs 30 rounds);\n"; assert s.count(a)==1
open(p,'w').write(s.replace(a,"an assumption;\n"))
E
cat > $TMPDIR/w/dec.py <<'E'
# one independent part of the decoding section on the cached fits: python dec.py <part>
import sys,pickle,os; sys.dont_write_bytecode=True; sys.path.insert(0,'entries/cui-2013')
import mtclaims as C, mtsim as S, warnings
warnings.simplefilter("ignore",RuntimeWarning)
D0=os.path.dirname(os.path.abspath(__file__)); part=sys.argv[1]
FITS=pickle.load(open(D0+'/main.pkl','rb'))
def dec(k,**kw): return C.decoding(S.Pop(FITS[k]),k,**kw)
if part=='es': C.es_decodes(dec(0,many=1000,offsets=(0.0,)),True)
if part=='ns': C.nssup_gain(dec(0,many=1000,offsets=(0.0,)),True)
if part=='type': C.gain_by_type(dec(0,many=1000,offsets=(0.0,)),True)
if part=='off': C.off_centre(dec(0,gains=("sum",)),True)
if part=='draws': C.draws_check(dec(0,offsets=(0.0,)))
if part.startswith('s'):
    if part[1:].isdigit():
        k=int(part[1:]); D=dec(k,gains=("sum",))
        for n,f in (("es",C.es_decodes),("ns",C.nssup_gain),("type",C.gain_by_type),("off",C.off_centre)):
            o,v=f(D); print(k,n,o,v if isinstance(v,dict) else v.round(2).tolist())
E
date -u; cat $TMPDIR/w/*.log; ls -la $TMPDIR/w/*.pkl; uptime
```

```
Fri Dec 25 00:05:06 UTC 2026
ls: cannot access '/tmp/claude-1001/w/*.pkl': No such file or directory
 00:05:06 up 11 min,  0 users,  load average: 0.33, 0.34, 0.22
```

**Agent calls Bash**

```bash
P=$PWD/executed/cui-2013/.venv/bin/python; cat > $TMPDIR/w/cache.py <<'E'
import sys,time,pickle
sys.path.insert(0,'entries/cui-2013'); sys.dont_write_bytecode=True
import mtflow as F
D,mode=sys.argv[1:3]
if __name__=='__main__':
    t=time.time(); cfg={k:dict(k=k) for k in (0,1000,2000,3000,4000)}
    units=F.UNITS[10:14] if mode=='time' else F.UNITS
    r=F.run_units(cfg,units); print(mode,len(units),'units',round(time.time()-t),'s')
    if mode!='time': pickle.dump(r,open(D+'/main.pkl','wb'))
E
$P $TMPDIR/w/cache.py $TMPDIR/w time
```

```
time 4 units 40 s
```

**Agent**

Four units took 40 s, so all 68 should take about 9 minutes. That's already spread over every core, and the text needs these numbers, so I'll run it once and save the result.

**Agent calls Bash**

```bash
P=$PWD/executed/cui-2013/.venv/bin/python; date -u; $P $TMPDIR/w/cache.py $TMPDIR/w all; date -u; ls -la $TMPDIR/w/main.pkl
```

```
Fri Dec 25 00:06:05 UTC 2026
all 68 units 1077 s
Fri Dec 25 00:24:04 UTC 2026
-rw-r--r-- 1 runner runner 6848460 Dec 25 00:24 /tmp/claude-1001/w/main.pkl
```

**Agent**

The fits are cached. The decoding checks are independent of each other, so I'll run them four at a time.

**Agent calls Bash**

```bash
P=$PWD/executed/cui-2013/.venv/bin/python; cd $PWD; time (echo es ns type off draws s0 s1000 s2000 s3000 s4000 | tr ' ' '\n' | xargs -P4 -I{} sh -c "$P $TMPDIR/w/dec.py {} > $TMPDIR/w/o_{}.txt 2>&1"); for i in es ns off draws; do echo "== $i"; cat $TMPDIR/w/o_$i.txt; done; cat $TMPDIR/w/o_s*.txt; echo == type; grep -v "heldout\|many" $TMPDIR/w/o_type.txt
```

```
Exit code 143
Command timed out after 1h 0m 0s
```

**Agent**

That hit the one-hour limit, so something is wrong beyond the size of the job. I'll look at what finished and time a single piece before running anything else.

**Agent calls Bash**

```bash
date -u; ps aux | grep dec.py | grep -v grep | head; ls -la --time-style=full-iso $TMPDIR/w/o_*; head -20 $TMPDIR/w/o_es.txt; sed -n 1,40p entries/cui-2013/mtclaims.py | grep -n import
cat > $TMPDIR/w/prof.py <<'E'
import sys,time,os; sys.dont_write_bytecode=True; sys.path.insert(0,'entries/cui-2013')
import mtflow as F
import mtsim as S, numpy as np
r=np.random.default_rng(0); X=r.uniform(1,60,(2000,200)); V=r.normal(size=(2000,3))
for f,n in ((lambda:S.poisson_counts(r,X),"counts"),(lambda:r.poisson(X),"numpy counts"),(lambda:S.lstsq_fit(X,V),"lstsq")):
    f(); t=time.time(); f(); f(); print(n,round((time.time()-t)/2,3),'s',flush=True)
E
timeout 60 executed/cui-2013/.venv/bin/python $TMPDIR/w/prof.py
```

```
Fri Dec 25 01:24:15 UTC 2026
-rw-r--r-- 1 runner runner    0 2026-12-25 00:30:48.252666391 +0000 /tmp/claude-1001/w/o_draws.txt
-rw-r--r-- 1 runner runner 3647 2026-12-25 00:47:56.885192894 +0000 /tmp/claude-1001/w/o_es.txt
-rw-r--r-- 1 runner runner 1844 2026-12-25 00:44:58.144965425 +0000 /tmp/claude-1001/w/o_ns.txt
-rw-r--r-- 1 runner runner  736 2026-12-25 00:30:47.563674740 +0000 /tmp/claude-1001/w/o_off.txt
-rw-r--r-- 1 runner runner  232 2026-12-25 01:05:08.491022792 +0000 /tmp/claude-1001/w/o_s0.txt
-rw-r--r-- 1 runner runner  255 2026-12-25 01:07:42.167180015 +0000 /tmp/claude-1001/w/o_s1000.txt
-rw-r--r-- 1 runner runner  247 2026-12-25 01:24:06.804306828 +0000 /tmp/claude-1001/w/o_s2000.txt
-rw-r--r-- 1 runner runner    0 2026-12-25 01:07:42.983170550 +0000 /tmp/claude-1001/w/o_s3000.txt
-rw-r--r-- 1 runner runner    0 2026-12-25 01:20:36.637187636 +0000 /tmp/claude-1001/w/o_s4000.txt
-rw-r--r-- 1 runner runner 6288 2026-12-25 01:20:36.125191783 +0000 /tmp/claude-1001/w/o_type.txt
(b) training motions with Poisson noise, gain sum, one draw for all models: error vx, vy, vz (%)
    MO [ 2.17  2.1  13.33], DS only [ 2.05  1.99 12.32], full ES [ 1.92  1.91 11.54]; p unpaired [0.01 0.01 0.  ], paired [0. 0. 0.]; reproduced
(b) training motions with Poisson noise, gain sum, own draw per model: error vx, vy, vz (%)
    MO [ 2.1   2.03 13.29], DS only [ 1.97  1.92 12.22], full ES [ 1.82  1.86 11.91]; p unpaired [0.   0.02 0.  ], paired [0.   0.03 0.  ]; reproduced
(a) held-out motions, gain sum, one draw for all models: error vx, vy, vz (%)
    MO [ 35.92  27.4  242.93], DS only [ 23.34  29.07 229.32], full ES [ 36.36  58.13 280.66]; p unpaired [0.97 0.11 0.76], paired [0.97 0.12 0.77]; not_reproduced
(c) training motions, no noise, gain sum, one draw for all models: error vx, vy, vz (%)
    MO [0. 0. 0.], DS only [0. 0. 0.], full ES [0. 0. 0.]; p unpaired [0.05 0.8  0.12], paired [0.06 0.82 0.16]; partially_reproduced
(b) training motions with Poisson noise, gai
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
P=$PWD/executed/cui-2013/.venv/bin/python; sed -i 's/^import mtclaims as C, mtsim/import mtflow as F  # first: one thread per process\nimport mtclaims as C, mtsim/' $TMPDIR/w/dec.py
time (echo ns type draws off s0 s1000 s2000 s3000 s4000 es | tr ' ' '\n' | timeout 600 xargs -P4 -I{} sh -c "$P $TMPDIR/w/dec.py {} > $TMPDIR/w/o_{}.txt 2>&1"); for i in ns off draws; do echo "== $i"; cat $TMPDIR/w/o_$i.txt; done; for k in 0 1000 2000 3000 4000; do cat $TMPDIR/w/o_s$k.txt; done; echo == type; cat $TMPDIR/w/o_type.txt; echo == es; tail -14 $TMPDIR/w/o_es.txt
```

```
real	6m41.228s
user	21m51.530s
sys	0m10.215s
== ns
(b) training motions with Poisson noise, gain sum: full ES error lower than DS only by [6.47 4.28 6.35] % (vx, vy, vz), p [0.11 0.29 0.  ]
(a) held-out motions, gain sum: full ES error lower than DS only by [-55.81 -99.98 -22.39] % (vx, vy, vz), p [0.19 0.15 0.72]
(c) training motions, no noise, gain sum: full ES error lower than DS only by [ -7.24 -35.12   3.11] % (vx, vy, vz), p [0.84 0.45 0.95]
(b) training motions with Poisson noise, gain peak: full ES error lower than DS only by [-2.84 -4.74  1.83] % (vx, vy, vz), p [0.2  0.06 0.06]
(a) held-out motions, gain peak: full ES error lower than DS only by [ -69.25  -52.79 -187.93] % (vx, vy, vz), p [0.37 0.16 0.24]
variant: fitted on 1000 motions, held-out test, gain sum: full ES error lower than DS only by [-34.99 -44.91  -8.65] % (vx, vy, vz), p [0.   0.   0.31]
variant: Poisson noise, tested on held-out motions with noise, gain sum: full ES error lower than DS only by [6.49 4.4  5.15] % (vx, vy, vz), p [0.14 0.28 0.  ]
variant: Poisson noise, tested on held-out motions with noise, gain peak: full ES error lower than DS only by [-4.92 -5.07  0.91] % (vx, vy, vz), p [0.05 0.07 0.3 ]
variant of (b): counts in 0.25 s, gain sum: full ES error lower than DS only by [7.56 6.47 4.31] % (vx, vy, vz), p [0.04 0.09 0.  ]
variant of (b): counts in 4 s, gain sum: full ES error lower than DS only by [4.52 0.85 7.91] % (vx, vy, vz), p [0.26 0.83 0.  ]
variant of (b): 3 repeats per motion, gain sum: full ES error lower than DS only by [5.3  3.78 4.95] % (vx, vy, vz), p [0.22 0.36 0.  ]
variant of (b): 30 repeats per motion, gain sum: full ES error lower than DS only by [6.86 5.21 5.46] % (vx, vy, vz), p [0.1  0.19 0.  ]
variant of (b): vertical axis reversed as in GetVelField.m, gain sum: full ES error lower than DS only by [6.55 4.33 6.54] % (vx, vy, vz), p [0.09 0.29 0.  ]
== off
decoder fitted at the centre, object 5 deg away: MO [  9.08   9.27 100.05] against [ 2.16  2.1  13
[... 94 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/edit4.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]); from nb import *
m=NB('reproduce_cui_2013')
m.after('c053',code('r2-draws','''
# The two claims above under 20 other draws of the cells and of the counts, for both kernel gains. The adopted draw decides.
C.draws_check(D)
''',['decoding-draws']))
def setmd(i,start,end,new):
    c=m.c[i]; a=c.source.index(start); b=c.source.index(end,a) if end else len(c.source); c.source=c.source[:a]+new+c.source[b:]
setmd('c052','**Result: reproduced.**','\n> `fig8c-nssup','''**Result: reproduced.** With Poisson noise in the responses (reading b) the full ES model has the lower error for vx, vy and vz (1.92, 1.91 and 11.5% of the range against 2.17, 2.10 and 13.3% for the MO model, p at most 0.01). This holds on four of five splits; on the other it holds for vz only. It holds in all 20 repeated draws of cells and counts printed below the next claim.

Two choices the paper does not make lie behind these numbers.

- *Noise.* Reading (b) is adopted because the other two cannot give errors of the size the paper plots (about 4 to 6%). The training error without noise is zero to rounding, so its p values say nothing. On held-out motions, 200 cells fitted without noise to 200 motions, 201 parameters to 200 points, give errors from above 20% to several hundred percent, which say nothing about the models. A decoder fitted to 1000 motions without noise shows no advantage of the ES model.
- *Gain.* A constant motion drives each kernel by its sum. The size of the errors does not support this choice: read at the kernel's peak the errors for vx and vy are 4.3 to 4.9%, nearer the paper than the 1.9 to 2.2% of the sum, while those for vz are 16 to 17% against 12 to 13%, both far from the paper. The sum is adopted because it is what the paper's model gives for a motion that lasts: the response is the stimulus convolved with the kernel (Eq. 5), and the object moves at a constant velocity. The paper does not give the duration. This claim holds with either gain.

The error of reading (b) is measured on the motions the decoder was fitted to. Tested on other motions, with noise in both, the full model is still better in all three dimensions (2.33, 2.25 and 13.4% against 2.64, 2.47 and 14.9%), so the result does not come from testing on the training motions; it does need the noise. Count windows of 0.25 and 4 s and 3 or 30 repeats, in place of 1 s and 10, give the same outcome, and so does the grid read upside down, as `GetVelField.m` returns it.
The cells and the counts have separate random generators, so that small differences in the fits between machines do not change which cells are drawn.
''')
setmd('c054','**Result: not reproduced.**','\n> `fig8d','''**Result: not reproduced.** In the adopted reading the full model has 6.5, 4.3 and 6.4% less error for vx, vy and vz than the model with DS-Sup only. The difference is significant for vz (p < 0.01) and not for vx and vy (p = 0.11 and 0.29); the criterion asks for no significant gain in any dimension. In the 20 repeated draws the gain is significant for vz in all 20, for vx in 5 and for vy in 3, so the outcome rests on vz. It is the same on all five splits.
The paper's Figure 8C also draws a lower median for vz with the full model (about 4.4 against 4.9), which its text does not discuss.

The outcome rests on the gain. With the response read at the kernel's peak the full model has more error for vx and vy and no significant gain for vz (p = 0.06), and the claim would be reproduced; so it would in 16 of the 20 repeated draws. As said above, the size of the errors does not favour the sum over the peak. The sum is kept for the reason given there, the paper's own Eq. 5, and the outcome is no firmer than that choice.
Other count windows, numbers of repeats and a test on other motions with noise leave the outcome as it is; without noise the full model has no significantly lower error.
''')
setmd('c056','**Result: not reproduced.**','\n> `decoding','''**Result: not reproduced.** In the adopted reading the gain is largest for opponent units (45, 46 and 21%), smaller for orthogonal ones (9, 12 and 7%), and negative for vx and vy in antagonistic ones (-22 and -25%). No other reading of the decoding printed above changes the outcome. Only 4 antagonistic units have both components, and the sizes of the gains change
much between splits; on one split the antagonistic and orthogonal groups gain in all three dimensions, and the opponent group in vz, which would be a partial reproduction.
The antagonistic group may also be distorted by the fit. In simulated responses with antagonistic DS-Sup and NS-Sup the model with both is selected in 1 of 8, and its DS-Sup loses most of its tuning (`fit_checks.ipynb`), so the few units that enter this group need not be typical, and their components need not be right.
''')
m.rep('c058','(vx error 8 to 13% against about 2%, vz error above 100%)','(vx error 9 to 14% against about 2%, vz error 100% or more against 12 to 13%)')
m.save()
k=NB('fit_checks'); c=k.c['c17']; a=c.source.index('Same outcome'); 
c.source=c.source[:a]+'''The last table lists, for every claim, the changes that give another outcome than the main fit. `best-model-likelihood-gain` is judged here against the excitation-only model alone, as the sign-free reference of the main notebook is not refitted, so its main outcome here is partial.

Same outcome under all eight changes: `suppression-improves-most`, `fig5d-nssup-farther`, `fig5e-nssup-more-dispersed`, `fig5f-group-counts`, `fig5f-opponent-overlaps`, `fig7a-flow-correlations` and `decoding-degrades-off-center`.

The others depend on at least one setting: `best-model-likelihood-gain`, `fig5a-both-components-add`, `fig5c-suppression-delayed` (partially reproduced with a kernel penalty ten times stronger; no change reproduces it, whichever way the peak is taken), `fig6a-antagonistic-with-nssup` (reproduced with a kernel penalty ten times stronger and with a sparseness penalty three times weaker), `fig7b-mo-es-diverge`, `fig7b-dssup-drives-divergence` (it holds under two of the eight changes),
`fig7c-mo-follows-translation` (not reproduced under four), `fig8c-es-decodes-better`, `fig8c-nssup-no-further-gain` and `fig8d-gain-depends-on-type`. These rest on the penalty strengths, which the paper does not give, as well as on the split.

With 30 rounds every fit converges, where 13% of the fits stop at the limit of 8. Three outcomes in the table then differ from the main fit: `best-model-likelihood-gain` (reproduced, against the reference used here), `fig7b-mo-es-diverge` (reproduced) and `fig7b-dssup-drives-divergence` (not reproduced). Bounding the speed tunings at zero leaves 8 NS-Sup components with a main lobe that raises the rate, against 9, so the free sign of the kernel is what allows it.'''
k.save()
p='entries/cui-2013/README.md'; s=open(p).read()
def rep(a,b):
    global s; assert s.count(a)==1,a[:50]; s=s.replace(a,b)
rep('''The fits repeat to about three digits between machines. The decoding errors of Figure 8 move by up to about 0.1 points for
vx and vy, because tiny differences in the rates change the Poisson draws.''','''The fits repeat to about three digits between machines. The decoder's cells and Poisson counts have separate random
generators, so that these differences do not change which cells are drawn. Its errors on held-out motions without noise, tens to
hundreds of percent, come from an ill-conditioned fit, may move much more, and decide nothing.''')
rep('''which weakens the test of `fig6a-antagonistic-with-nssup`.''','''which weakens the test of `fig6a-antagonistic-with-nssup` and may distort the antagonistic group in
`fig8d-gain-depends-on-type`.

Two outcomes also rest on a choice the paper leaves open. `fig8c-nssup-no-further-gain` would be reproduced if a constant motion drove
each kernel by its peak and not its sum, and `fig7c-mo-follows-translation` would not be reproduced with an unpaired t test.''')
open(p,'w').write(s)
E
python3 $TMPDIR/w/edit4.py $TMPDIR/w && python tools/entry.py check entries/cui-2013 | tail -15; git diff entries/cui-2013/*.ipynb entries/cui-2013/README.md | grep '^+' | grep -n -i "rather\|—\|–"; date -u
```

```
error: attempts/cui-2013-01.yaml: finding 1: no cell tagged 'finding-multisite-duplicates' in reproduce_cui_2013.ipynb
1 error(s)
Fri Dec 25 01:31:47 UTC 2026
```

**Agent**

The check caught my mistake: I had overwritten the multisite-duplicates cell instead of the spikes cell. I'll restore it from git and put the new code where it belongs.

**Agent calls Bash**

```bash
git show HEAD:entries/cui-2013/reproduce_cui_2013.ipynb > $TMPDIR/w/old.ipynb
cat > $TMPDIR/w/edit5.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]); from nb import *
o={c.get('id'):c for c in nbformat.read(sys.argv[1]+'/old.ipynb',4).cells}
m=NB('reproduce_cui_2013')
new=m.c['c005'].source; assert 'late = pd.DataFrame' in new
m.c['c006'].source=new; m.c['c005'].source=o['c005'].source; m.c['c005'].metadata=o['c005'].metadata
i=[c.id for c in m.nb.cells]; cell=m.nb.cells.pop(i.index('r2-shared')); m.after('c006',cell)
m.save()
ids=[c.id for c in m.nb.cells]
for c in m.nb.cells:
    if c.id not in o: print('new',c.id,'after',ids[ids.index(c.id)-1])
    elif c.source!=o[c.id].source or c.metadata!=o[c.id].metadata: print('changed',c.id,c.metadata.get('tags'),c.source[:50].replace('\n',' '))
E
python3 $TMPDIR/w/edit5.py $TMPDIR/w; python tools/entry.py check entries/cui-2013 | tail -4
grep -c . /dev/null; executed/cui-2013/.venv/bin/python $TMPDIR/w/run_cells.py c006 r2-shared | head -3
git diff --stat -- entries; ls -la entries/cui-2013; head -30 tools/entry.py | tail -10; python tools/entry.py --help | tail -20
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/smoke.py <<'E'
# fast syntax/run test of changed cells: the draws cell on cached fits with n small, and the fit_checks table on mocked EV
import sys,pickle,json; sys.dont_write_bytecode=True; sys.path.insert(0,'entries/cui-2013')
import mtflow as F, mtclaims as C, mtsim as S
nb=json.load(open('entries/cui-2013/fit_checks.ipynb')); src=''.join([c for c in nb['cells'] if c.get('id')=='c16'][0]['source'])
tail=src[src.index('print("\\nOutcomes that differ'):]
SHORT={C.REP:"reproduced",C.PART:"partial",C.NOT:"not"}
EV={"main":(0,{"a":(C.REP,1),"b":(C.NOT,1),"null":[],"latency":{}}),"x":(0,{"a":(C.PART,1),"b":(C.NOT,1),"null":[],"latency":{}})}
exec(tail)
nb=json.load(open('entries/cui-2013/reproduce_cui_2013.ipynb'))
for c in nb['cells']:
    if c['cell_type']=='code': compile(''.join(c['source']),c['id'],'exec')
FITS=pickle.load(open(sys.argv[1]+'/main.pkl','rb')); D=C.decoding(S.Pop(FITS[0]),0,offsets=(0.0,)); C.draws_check(D,2)
E
executed/cui-2013/.venv/bin/python $TMPDIR/w/smoke.py $TMPDIR/w; date -u
```

```
changed c006 ['finding-spikes-after-stimulus'] # spkt goes on after the stimulus ends in 18 files
new r2-shared after c006
changed c014 None **Blocked, with part of it approximated.** The cri
changed c032 None **Result: not reproduced.** Latency is that of the
changed c034 None **Result: reproduced.** NS-Sup lies farther out in
changed c038 None **Result: not reproduced.** Of 43 units with DS-Su
changed c042 None **Result: not reproduced.** Of 8 antagonistic unit
changed c048 None **Result: reproduced, on this split only.** In the
changed c050 None **Result: partially reproduced, on this split only
changed c052 None **Result: reproduced.** With Poisson noise in the 
new r2-draws after c053
changed c054 None **Result: not reproduced.** In the adopted reading
changed c056 None **Result: not reproduced.** In the adopted reading
changed c058 None **Result: reproduced.** A decoder fitted with the 
changed c060 None ## Summary  | Claim | Outcome | |---|---| | `metho
0 error(s)
0
files with over 5% of spkt after the length of the stimulus: 19 [1, 6, 10, 23, 25, 31, 32, 33, 34, 35, 36, 37, 38, 39, 41, 44, 48, 49, 55]
without Cell6: 18 files, 244 to 18173 spikes after the stimulus (0.11 to 0.70 of spkt), the last one 3.0 to 24.0 min after its end
during the stimulus spkt matches spkbinned in these files: correlation 0.998 to 1.000
[... 52 more lines not kept]
```

```
Outcomes that differ from the main fit, over the eight changes
   a                              reproduced  1 differ {'x': 'partial'}
   b                              not         0 differ 
counts from the generator of the cells, gain sum: full ES error lower than MO by [12.18 11.94 10.65] %, p [0.    0.002 0.   ]
counts from the generator of the cells, gain sum: full ES error lower than DS only by [4.41 4.86 4.52] %, p [0.075 0.17  0.   ]
2 draws, gain sum: full ES error lower than MO by [11.66  9.14 11.98] to [15.   12.92 13.44] % (vx, vy, vz); lower at p < 0.05 in [2 2 2] draws, in all three dimensions in 2, in none in 0
2 draws, gain sum: full ES error lower than DS only by [6.47 4.28 5.83] to [8.12 6.72 6.35] % (vx, vy, vz); lower at p < 0.05 in [0 0 2] draws, in all three dimensions in 0, in none in 0
2 draws, gain peak: full ES error lower than MO by [7.49 6.88 4.61] to [7.76 7.02 5.7 ] % (vx, vy, vz); lower at p < 0.05 in [2 2 2] draws, in all three dimensions in 2, in none in 0
2 draws, gain peak: full ES error lower than DS only by [-3.35 -6.54  1.23] to [-2.84 -4.74  1.83] % (vx, vy, vz); lower at p < 0.05 in [0 0 0] draws, in all three dimensions in 0, in none in 2
Fri Dec 25 01:33:46 UTC 2026
```

**Agent calls Bash**

```bash
sed -i 's/, p at most 0.01)\. This holds on four/, p < 0.02). This holds on four/' entries/cui-2013/reproduce_cui_2013.ipynb; grep -c "p < 0.02). This holds on four" entries/cui-2013/reproduce_cui_2013.ipynb
cat > $TMPDIR/w/bench.py <<'E'
import sys,time
sys.path.insert(0,'entries/cui-2013'); sys.dont_write_bytecode=True
import mtflow as F
if __name__=='__main__':
    one=dict(free=True, eq4=("signed",), tents=True)
    t=time.time(); F.run_units({0: dict(k=0, free=True, eq4=("signed","rect"), tents="all"), **{k: dict(k=k,**one) for k in (1000,2000,3000,4000)}}, F.UNITS[10:14]); print('full config, 4 units',round(time.time()-t),'s (lean was 40 s; lean for 68 was 1077 s)')
E
executed/cui-2013/.venv/bin/python $TMPDIR/w/bench.py; sed -n 633,690p tools/entry.py
```

```
1
full config, 4 units 66 s (lean was 40 s; lean for 68 was 1077 s)
def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
    entry = yaml.safe_load((entry_dir / "entry.yaml").read_text())
    stamp = None if fresh else reusable(entry_dir, output_dir, max_minutes)
    if stamp:
        when = time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime(stamp["finished"]))
        for r in stamp["results"]:
            print(f"pass  {r['notebook']}  ({r['seconds']} s, reused)")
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
[... 39 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/edit6.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]); from nb import *
p='entries/cui-2013/mtclaims.py'; s=open(p).read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:70]); s=s.replace(a,b)
rep('''READ = (("sum", "noise")''','''_D = None


def _job(a):
    return _errors(_D, *a[0], **a[1])


def _all_errors(D, jobs):
    """_errors for each of jobs (arguments, keywords), in four processes that share D. Every job has its own generators, so
    the numbers are those of one process."""
    global _D
    _D = D
    with ProcessPoolExecutor(4, mp_context=get_context("fork")) as ex:
        return list(ex.map(_job, jobs))


READ = (("sum", "noise")''')
rep('''import numpy as np
from scipy.stats''','''from concurrent.futures import ProcessPoolExecutor
from multiprocessing import get_context

import numpy as np
from scipy.stats''')
# es_decodes
rep('''    out = None
    for g, r in READ:
        if r in ("many", "flip") and "Vm" not in D or (not show and out):
            continue
        for share in ((True, False) if show and r == "noise" else (True,)):
            e = _errors(D, g, r, DEC, share)
''','''    out = None
    jobs = [(g, r, share) for g, r in (READ if show else READ[:1]) if r not in ("many", "flip") or "Vm" in D for share in ((True, False) if show and r == "noise" else (True,))]
    E = _all_errors(D, [((g, r, DEC, share), {}) for g, r, share in jobs]) if show else [_errors(D, g, r, DEC, share) for g, r, share in jobs]
    if True:
        for (g, r, share), e in zip(jobs, E):
''')
s=s.replace('''    if True:
        for (g, r, share), e in zip(jobs, E):
''','''    for (g, r, share), e in zip(jobs, E):
''')
a=s.index('    for (g, r, share), e in zip(jobs, E):\n')+len('    for (g, r, share), e in zip(jobs, E):\n'); b=s.index('    return out',a)
s=s[:a]+''.join(l[4:] if l.startswith('            ') else l for l in s[a:b].splitlines(True))+s[b:]
# nssup_gain
rep('''    out = None
    for g, r in READ if show else READ[:1]:
        if r in ("many", "flip") and "Vm" not in D:
            continue
        e = _errors(D, g, r, DEC)
''','''    out = None
    jobs = [(g, r) for g, r in (READ if show else READ[:1]) if r not in ("many", "flip") or "Vm" in D]
    E = _all_errors(D, [((g, r, DEC), {}) for g, r in jobs]) if show else [_errors(D, g, r, DEC) for g, r in jobs]
    for (g, r), e in zip(jobs, E):
''')
# gain_by_type
rep('''    out = None
    for g, r in READ if show else READ[:1]:
        if r in ("many", "flip") and "Vm" not in D:
            continue
        pos, red = [], []
''','''    out = None
    jobs = [(g, r) for g, r in (READ if show else READ[:1]) if r not in ("many", "flip") or "Vm" in D]
    todo = [(g, r, j) for g, r in jobs for j in range(3) if D["units"][j]]
    args = [((g, r, claim), dict(units=D["units"][j])) for g, r, j in todo]
    E = dict(zip(todo, _all_errors(D, args) if show else [_errors(D, *a, **k) for a, k in args]))
    for g, r in jobs:
        pos, red = [], []
''')
rep('''            e = _errors(D, g, r, claim, units=D["units"][j])
''','''            e = E[g, r, j]
''')
rep('''        E = [_errors(D, g, "noise", DEC, add=2 * j) for j in range(n)]
''','''        E = _all_errors(D, [((g, "noise", DEC), dict(add=2 * j)) for j in range(n)])
''')
open(p,'w').write(s)
r=NB('fit_readings')
r.rep('c006','''"no fixation rule": dict(k=0, use_fix=False)})
LONG = F.run_units({k: dict(k=k, L=24) for k in (1000, 2000, 3000, 4000)})''','''"no fixation rule": dict(k=0, use_fix=False), **{k: dict(k=k, L=24) for k in (1000, 2000, 3000, 4000)}})
LONG = {k: FITS.pop(k) for k in (1000, 2000, 3000, 4000)}''')
r.save()
E
python3 $TMPDIR/w/edit6.py $TMPDIR/w
mkdir -p $TMPDIR/w/old; cp $TMPDIR/w/o_* $TMPDIR/w/old/
P=$PWD/executed/cui-2013/.venv/bin/python
time (for i in es ns draws type s1000; do timeout 300 $P $TMPDIR/w/dec.py $i > $TMPDIR/w/o_$i.txt 2>&1; cmp $TMPDIR/w/o_$i.txt $TMPDIR/w/old/o_$i.txt && echo "$i identical"; done)
sed -n '/^def es_decodes/,/^def draws/p' entries/cui-2013/mtclaims.py
```

```
es identical
ns identical
draws identical
type identical
s1000 identical

real	6m56.610s
user	14m14.646s
sys	0m20.254s
def es_decodes(D, show=False):
    out = None
    jobs = [(g, r, share) for g, r in (READ if show else READ[:1]) if r not in ("many", "flip") or "Vm" in D for share in ((True, False) if show and r == "noise" else (True,))]
    E = _all_errors(D, [((g, r, DEC, share), {}) for g, r, share in jobs]) if show else [_errors(D, g, r, DEC, share) for g, r, share in jobs]
    for (g, r, share), e in zip(jobs, E):
        p = np.array([ttest_ind(e[:, 0, c], e[:, 2, c]).pvalue for c in range(3)])
        pp = np.array([ttest_rel(e[:, 0, c], e[:, 2, c]).pvalue for c in range(3)])
        n = int(((p < 0.05) & (e[:, 2].mean(0) < e[:, 0].mean(0))).sum())
        o = (NOT, PART, PART, REP)[n]
        out = (o, np.r_[e[:, 0].mean(0), e[:, 2].mean(0)]) if out is None else out
        if show:
[... 5 more lines not kept]
```

**Agent**

The output is identical line for line, so the entry is final. I'll start the full run now. While it runs, I'll draft the record edits, which don't affect the entry's hash.

**Agent calls Bash**

```bash
date -u; python tools/entry.py all entries/cui-2013; date -u; cat executed/cui-2013/result.json
```

**Agent calls Bash**

```bash
sleep 45; cat > $TMPDIR/w/rec.py <<'E'
import yaml,sys,copy
p='attempts/cui-2013-01.yaml'; src=open(p).read(); d=yaml.safe_load(src)
def dump(d): return yaml.dump(d,sort_keys=False,width=100,allow_unicode=True)
print('roundtrip identical', dump(d)==src)
O={o['claim']:o for o in d['outcomes']}; F=d['findings']; R1={r['claim']:r for r in d['verifications'][0]['results']}
def rep(o,k,a,b):
    assert o[k].count(a)==1,(o.get('claim'),o[k].count(a),a); o[k]=o[k].replace(a,b)
GRID="The 30-degree grid is centred on the mean position of the aperture, reading (a) of O5 in the claims file. The other reading, a grid centred on the screen, cannot be run, as the files give no screen position of the fixation point. Assumed."
ROUND="The alternation stops after at most 8 rounds. The paper gives no stopping rule. Assumed. 13% of the fits stop at the limit. With 30 rounds all converge, and under the main reading fig7b-mo-es-diverge is reproduced and fig7b-dssup-drives-divergence is not (fit_checks.ipynb)."
NOISE="Poisson noise of the count in 1 s is added to the responses and the decoder is tested on the 200 motions it was fitted to. The paper describes neither noise nor a held-out test. Assumed, because it is the only one of the three readings that can give errors of the size of Figure 8C (about 4 to 6%). Without noise the training error is zero, and on held-out motions 200 cells fitted to 200 motions give errors from above 20% to several hundred percent of the range. The 1-s window and 10 repeats of each motion are also choices of this attempt; other values give the same outcomes."
GAIN="A constant motion drives each kernel by its sum. The paper does not say, and gives no duration for the motion. Assumed, because the response in the paper's model is the stimulus convolved with the kernel (Methods, Eq. 5), and the object moves at a constant velocity, so its steady response is the sum. The size of the errors does not support this choice. With the gain at the kernel's peak the errors for vx and vy are nearer those of Figure 8C (4.3 to 4.9%, against 1.9 to 2.2% with the sum), and those for vz are farther (16 to 17% against 12 to 13%). The peak is shown beside it, and it decides fig8c-nssup-no-further-gain."
n=[0,0,0]
for o in d['outcomes']:
    dv=o.get('deviations') or []; new=[]
    for x in dv:
        if x.startswith('Poisson noise of the count'): x=NOISE; n[0]+=1
        if x.startswith('A constant motion drives'): x=GAIN; n[1]+=1
        new.append(x)
        if x.startswith('The kernel has 40 lags'): new+=[GRID,ROUND]; n[2]+=1
    if dv: o['deviations']=new
print('noise, gain, fit deviations',n)
rep(O['subunit-formulation-equivalent'],'notes','0.87 and 0.94 on','0.87 and 0.95 on')
rep(O['fig5a-both-components-add'],'notes','on the other splits.','on the other splits. Of the eight changes of the fit in fit_checks.ipynb one, a speed penalty ten times stronger, reproduces it.')
O['fig5a-both-components-add']['measured'][0]=15.53
rep(O['fig5c-suppression-delayed'],'notes','No change of the penalties reproduces it (fit_checks.ipynb).','No change of the penalties reproduces it, and a kernel penalty ten times stronger makes it partially reproduced (11.8 and 56.3 ms, p = 0.03 for both; fit_checks.ipynb).')
O['fig5f-group-counts']['notes']+=' On the first split it is partially reproduced without the fixation rule, and with 24 lags it is partially reproduced on three of the five splits (fit_readings.ipynb).'
O['fig6a-antagonistic-with-nssup']['notes']+=' On this split the claim is reproduced with a kernel penalty ten times stronger (0.36 and 0.57) and with a sparseness penalty three times weaker (0.50 and 0.83).'
rep(O['fig7b-dssup-drives-divergence'],'notes','It is not reproduced when the alternation runs to convergence, and it is','It holds under two of the eight changes of the fit in fit_checks.ipynb, a kernel penalty ten times weaker and a sparseness penalty three times stronger. It is not reproduced with a kernel or a speed penalty ten times stronger or when the alternation runs to convergence, and partially reproduced with a speed penalty ten times weaker, a sparseness penalty three times weaker or speed tunings bounded at zero. It is also')
rep(O['fig7c-mo-follows-translation'],'notes','The unpaired test finds no difference,','The outcome rests on the paired test. The unpaired one finds the difference at 0 of 4 levels, which is not reproduced,')
O['fig7c-mo-follows-translation']['notes']+=' On this split it is not reproduced under four of the six changes of the penalties, a kernel penalty ten times stronger, a speed penalty ten times weaker or stronger, and a sparseness penalty three times weaker (fit_checks.ipynb).'
O['fig7c-mo-follows-translation']['deviations'].insert(2,'The t test is paired by unit. The paper says only "t test" (legend of Figure 7), and the claims file lists both. Assumed, as the two models are of the same units. With the unpaired test the claim would not be reproduced.')
O['fig8c-es-decodes-better']['notes']="Errors for vx, vy and vz of 1.92, 1.91 and 11.54% of the range with the full models against 2.17, 2.10 and 13.33% with the MO models, all p < 0.02. On the other splits, 1.65, 1.75, 10.67 against 1.66, 1.77, 12.19 (partially reproduced, vz only); 1.97, 2.05, 10.06 against 2.15, 2.31, 12.41; 1.70, 1.77, 11.23 against 2.02, 2.03, 13.29; and 1.70, 1.59, 10.84 against 1.99, 1.86, 12.29 (reproduced). In 20 repeated draws of cells and counts on the first split it holds in all, with the sum and with the peak gain. It holds under reading (b) only. Without noise there is no advantage on held-out motions, whether 200 or 1000 motions are fitted. With noise in both, it also holds on held-out motions (2.33, 2.25, 13.40 against 2.64, 2.47, 14.92). Count windows of 0.25 and 4 s and 3 or 30 repeats give the same outcome. @ES@"
O['fig8c-nssup-no-further-gain']['notes']="The full models have 6.5, 4.3 and 6.4% less error for vx, vy and vz than the models with only DS-Sup (p = 0.11, 0.29 and below 0.01), so the outcome rests on vz. In 20 repeated draws of cells and counts the gain is significant for vz in 20, for vx in 5 and for vy in 3. The outcome is the same on the other four splits. It rests on the gain of the kernels. If the response is read at the kernel's peak in place of its sum, the error is higher for vx and vy (2.8 and 4.7%) and not significantly lower for vz (1.8%, p = 0.06), and the claim would be reproduced, as in 16 of 20 repeated draws. The size of the errors does not favour the sum (see the deviations). The claim would also be reproduced without the 15 files of low translation. @NS@ Without noise the full model is not significantly better. The medians in the paper's Figure 8C for vz are also lower for the full model (about 4.4 against 4.9)."
O['fig8d-gain-depends-on-type']['notes']="The reduction of the error for vx, vy and vz is -22, -25 and 5% for antagonistic (4 units), 9, 12 and 7% for orthogonal (13) and 45, 46 and 21% for opponent units (10). On the other splits, in the same order, 4, 5, 17; -39, -43, 0; 22, 20, 16 (not reproduced); -14, -15, 19; 39, 42, 20; 4, 6, 19 (not reproduced); 29, 34, 14; 30, 30, 16; -1, 1, 13 (partially reproduced); and -38, -34, 0; 20, 20, 11; 22, 23, 12 (not reproduced). The antagonistic group is too small for a firm result, and the fit may distort it. In simulated responses with antagonistic DS-Sup and NS-Sup the model with both is selected in 1 of 8, and its DS-Sup loses most of its tuning (fit_checks.ipynb). @TY@"
rep(O['decoding-degrades-off-center'],'notes','2.1 to 8.0% (MO) and from 1.9 to 10.0% (full), and those for vz from below 14% to about 115%','2.2 to 9.1% (MO) and from 1.8 to 8.7% (full), and those for vz from below 14% to 100% (MO) and 108% (full)')
# findings
F[0]['statement']="The 21 multisite files, Cell64 to Cell84, hold only five distinct responses, one per recording. The files of a recording are identical (clu209 has 7 files, clu216 1, clu221 5, clu223 5 and clu229 3). In every one spkt holds all 16 channels and spkbinned is channel 1. Taken as 21 units, they are five responses counted up to seven times. Nothing says which channel is the unit each file stands for, so 16 of the 84 units cannot be analysed."
F[1]['statement']+=" Only analyses that use spkt are affected, as spkbinned is aligned with the stimulus."
F[2].update(statement="Cell33 (clu095) and Cell34 (clu096), given as two units, hold the same spikes after their stimuli end, 3,903 each with all 3,902 intervals equal. If the two are different units, as their labels say, at least one of the files holds spikes of another unit there. The spikes during the stimulus match spkbinned in each file.",output='finding-shared-spikes')
for f in F:
    if 'Temporal kernel.' in f['statement']: rep(f,'statement','is partially reproduced or reproduced with the shorter range on one split of five, and not reproduced with 40 lags on that split.','is partially reproduced with the shorter range on one split of five, and not reproduced with 40 lags on that split. With latency taken at the largest positive value it is reproduced on that split and partially reproduced on a second.')
    if 'gives no unit or amplitude' in f['statement']: rep(f,'statement','Scaling it up by 3 or 10 makes it worse in all ten, so','Scaling it up by 10 makes it worse in all ten, and by 3 in nine, so')
    if f['statement'].startswith('Figure 8. A linear'): rep(f,'statement','are not given either.','are not given either, nor how long the motion lasts, which sets whether a kernel acts by its sum or its peak and decides fig8c-nssup-no-further-gain.')
F.append(dict(kind='other',about='data',statement="In 18 files 11 to 70% of the spikes in spkt come after the stimulus ends, the last of them 3 to 24 minutes after it, and no stimulus or description is given for them. The spikes during the stimulus match spkbinned. Comparing the spike times with the length of the stimulus shows them, and they are easy to leave out.",severity='minor',notebook='reproduce_cui_2013.ipynb',output='finding-spikes-after-stimulus'))
# round 1 corrections
v1=d['verifications'][0]
rep(v1,'reviewed','The verifier found no misreading of the paper in the claims file, so no question was added.','The verifier found no misreading of the paper in the claims file, so no question was added. It called two criteria incomplete, as methods-recordings has no partial rule and fig5b-circular-variance does not say which refit decides. The cell numbers in its reasons are those of the notebook of that round.')
rep(R1['fig6a-antagonistic-with-nssup'],'reason','a DS-Sup centre on the wrong side.','a DS-Sup centre on the wrong side. Two of the 4 selected the NS-Sup-only model.')
rep(R1['fig6a-antagonistic-with-nssup'],'reason','so it shows a risk and not a rate.','so it shows a risk and not a rate. It bears on the low antagonistic count and on fig5f-group-counts, fig6a and fig8d.')
a=R1['fig8c-nssup-no-further-gain']['response']; i=a.index('In this run, on another machine'); R1['fig8c-nssup-no-further-gain']['response']=a[:i]+'(Corrected in round 2. This reply also gave p values of a run on another machine, which the deposited notebook did not print.)'
rep(R1['fig8d-gain-depends-on-type'],'response','three changes of the penalties give a partial reproduction, which the notes say.','some changes of the penalties give a partial reproduction, which the notes say. (Corrected in round 2. The reply said three changes, and the notebook of that round printed two.)')
# round 2
GEN="I agree with all 29 outcomes. Each follows from the printed outputs and the criterion under the adopted reading."
A={}
A['best-model-likelihood-gain']=("Passes under one of eight readings (cell 28). With 30 rounds it goes from partial to reproduced, against the excitation-only reference used in the checks notebook.","No change of outcome. fit_checks.ipynb now counts it among the three outcomes in its table that differ with 30 rounds.")
A['fig5d-nssup-farther']=("Holds on 2 of 5 splits (cell 36). With 24 lags, per-unit sparseness or no fixation rule it fails on this split (readings cell 7).","No change; the conclusion, the summary and the notes say this. An explanation of the result with raw weights that no output supported is removed.")
A['fig7b-dssup-drives-divergence']=("Holds on 1 of 5 splits (cell 50) and under only 2 of 8 fit settings (checks cell 16).","No change of outcome. The conclusion and the notes now name the settings under which it holds, is partial and fails.")
A['fig7c-mo-follows-translation']=("Holds only with the paired t test. The unpaired test gives 0 of 4 levels, so not reproduced (cell 52). The paired test is in the notes but is not listed as a deviation or assumption, although the outcome depends on it. Not reproduced under four penalty settings.","The paired test is now a recorded assumption, and the conclusion, the README and the notes say that the outcome rests on it. The four penalty settings are named, where the notebook had said three.")
A['fig8c-nssup-no-further-gain']=("Reverses with the \"peak\" gain (cell 56). The size argument does not support the sum, as the peak gain fits vx and vy better and the sum fits vz better, though both are far from the paper, and the sum decides this claim. The record should say so. The text has p = 0.06 and 0.05 for vx and vy where cell 56 prints 0.04, 0.02 and 0.00. The notes name only the stronger sparseness penalty and omit kernel x 10.","The outcome stays. The sum is kept for another reason, the convolution of Eq. 5 with a motion of constant velocity, and the conclusion and the record now say that the size of the errors does not favour it. The p values moved between runs because the cells drawn depended on the rates through a shared random generator. The cells and the counts now have separate generators. This changes the numbers (p = 0.11, 0.29 and below 0.01) and no outcome on any split. A new cell repeats the test in 20 draws and prints the result of the earlier generator. The gain is significant for vz in 20 of 20 draws with the sum, and with the peak the claim would be reproduced in 16 of 20. The settings of the fit that change it are printed by the notebook and listed in the notes.")
A['fig5b-circular-variance']=("Would be reproduced with the alternated refit (cell 32). The criterion does not say which refit decides.","No change; the conclusion and the notes say that the outcome rests on this choice. The gap in the criterion is not a misreading of the paper, so no question is added.")
A['methods-recordings']=(GEN+" The criterion is incomplete, as methods-recordings has no partial rule.","No change. The gap in the criterion is not a misreading of the paper, so no question is added.")
A['subunit-formulation-equivalent']=(GEN+" 0.94 on the last split is printed as 0.95 (cell 24).","The value is corrected.")
A['fig5a-both-components-add']=(GEN+" Measured 15.51 is printed as 15.53 (cell 30).","The value is corrected.")
A['fig5c-suppression-delayed']=(GEN+" The checks notebook lists it as the same under all eight changes, and prints it as partially reproduced with the kernel penalty x 10. In 9 of 27 units the main lobe of the \"NS-Sup\" kernel raises the rate (cell 19), which limits every claim about NS-Sup and is disclosed.","Corrected in both notebooks and added to the notes. The question to the authors on the temporal kernel now says that a second split is partial with the largest positive value.")
A['fig5f-group-counts']=(GEN+" The notes omit that it is partial without the fixation rule, and on 3 of 5 splits with 24 lags.","Added to the notes and to the conclusion.")
A['fig6a-antagonistic-with-nssup']=(GEN+" The fit selects both components in only 1 of 8 simulated responses with antagonistic DS-Sup and NS-Sup (checks cell 11), which makes fig6a weak evidence, as stated. The notes omit that it is reproduced under two penalty settings (kernel x 10, sparseness / 3).","The two settings are added to the notes and to the conclusion.")
A['fig7b-mo-es-diverge']=(GEN+" The 8-round limit is missing from the deviations and changes this outcome under the main reading (checks cell 16).","The limit of the alternation and the position of the grid are now recorded as assumptions of every claim that uses the fit.")
A['fig8c-es-decodes-better']=(GEN+" The text gives errors that cell 54 does not print, and the record's per-split values have the same problem. The checks notebook says partial in two settings and prints one.","All decoding values are taken again from the deposited notebook, after the change of the random generators described under fig8c-nssup-no-further-gain. The checks notebook now prints which settings change each outcome.")
A['fig8d-gain-depends-on-type']=(GEN+" The checks notebook and the record say partial in three settings, and two are printed. The failure to recover antagonistic DS-Sup with NS-Sup could also distort the antagonistic group in fig8d, where the record cites only the group's small size.","The count is corrected, and the conclusion, the README and the notes now give the possible distortion by the fit beside the small group.")
A['decoding-degrades-off-center']=(GEN+" The record's errors are not those of cell 60, which prints 2.24 to 8.49 (MO), 1.89 to 8.36 (full) and about 120 to 121% for vz.","The values are taken again from the deposited notebook.")
res=[]
for o in d['outcomes']:
    r,resp=A.get(o['claim'],(GEN,'No change.'))
    res.append(dict(claim=o['claim'],agrees=True,outcome=o['outcome'],reason=r,response=resp))
d['verifications'].append(dict(date='2026-12-25',kind='agent',by=v1['by'],
 reviewed="The executed notebooks with their conclusions and summary, the README, the helper modules, the claims file and the attempt record, with the paper. It had no protocol and did not re-run anything. It agreed with all 29 outcomes and found the stated assumptions reasonable, and listed statements that the outputs contradict, stale decoding numbers, omissions from the notes and missing assumptions. All were corrected, and no outcome changed or is proposed to change. Its report is transcripts/cui-2013/verifier-2-report.md. The cell numbers in its reasons are those of the notebooks of that round. It found no misreading of the paper in the claims file, so no question was added. Two of its remaining points are not resolved. The values that the claims file reads from the paper's figures were not measured again, as the PDF could not be drawn here, and the low translation in Cell16 to Cell25 is still unexplained.",
 results=res,findings=[
 dict(finding=1,agrees=True,reason="Shown. I agree with critical. All 21 files are identical to the first file of their recording, with 16 channels in spkt and spkbinned matching the count of channel 1. There are five recordings, with 7, 1, 5, 5 and 3 files. One \"set\" (clu216) is therefore a single file. The repeated cellid is a hint, but nothing says the responses are the same. Taking the files as given counts one response up to seven times.",response="The statement now gives the number of files of each recording."),
 dict(finding=2,agrees=True,reason="Shown. I agree with critical. The correlation is 0.03 at zero offset and 0.999 at 57,504 frames (960.3 s). It affects only analyses that use spkt. spkbinned is aligned with the stimulus, and the finding could say so.",response="The finding now says so."),
 dict(finding=3,agrees=True,reason="Partly shown. I would split it. The cell shows the shared train, 3,903 spikes each, with 3,902 of 3,902 intervals equal. It lists 19 files with spikes outside the stimulus; the finding's 18 is right once Cell6 is excluded, but the cell does not say so. \"At least one of the two files holds spikes of another unit\" is an inference, which holds only if clu095 and clu096 are different units, as their labels say. My rating is critical for the Cell33/Cell34 shared train, and minor for the trailing spikes in the 18 files, because comparing spike times with the stimulus length reveals them and they are easy to drop.",response="Split as asked. Finding 3 is now the shared train alone, the part the verifier rates critical, and `agrees` is for that part. It states the condition on the labels and has its own cell. The trailing spikes are a new finding at the end of the list, rated minor, and their cell now prints the 18 files, the minutes and the match with spkbinned.")]))
out=dump(d); open(sys.argv[1],'w').write(out); print(len(out), 'placeholders', out.count('@ES@'),out.count('@NS@'),out.count('@TY@'))
E
python3 $TMPDIR/w/rec.py $TMPDIR/w/rec_draft.yaml; grep -n -i "rather\|—\|–" $TMPDIR/w/rec_draft.yaml | head; ls executed/cui-2013
```

```
Fri Dec 25 01:42:47 UTC 2026
Installed kernelspec registry-cui-2013 in executed/cui-2013/.venv/share/jupyter/kernels/registry-cui-2013
0 error(s)
pass  reproduce_cui_2013.ipynb  (2535 s)
pass  fit_readings.ipynb  (1963 s)
pass  fit_checks.ipynb  (2682 s)
Fri Dec 25 03:42:45 UTC 2026
{
 "entry": "cui-2013",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_cui_2013.ipynb",
   "ok": true,
   "seconds": 2535,
   "error": null
  },
  {
   "notebook": "fit_readings.ipynb",
   "ok": true,
[... 11 more lines not kept]
```

```
roundtrip identical True
noise, gain, fit deviations [4, 4, 19]
99939 placeholders 1 1 1
fit_checks.ipynb
fit_readings.ipynb
reproduce_cui_2013.ipynb
result.json
```

**Agent calls Bash**

```bash
for n in reproduce_cui_2013 fit_checks fit_readings; do python3 $TMPDIR/w/dump.py executed/cui-2013/$n.ipynb > $TMPDIR/w/n_$n.txt; done
python3 - $TMPDIR/w <<'E'
import json,sys,re,difflib
D=sys.argv[1]
def outs(p):
    r={}
    for c in json.load(open(p))['cells']:
        t=''
        for o in c.get('outputs',[]): 
            if o.get('name')=='stderr': continue
            t+=''.join(o.get('text') or o.get('data',{}).get('text/plain',''))
        r[c['id']]=t
    return r
N=outs('executed/cui-2013/reproduce_cui_2013.ipynb')
for i in ('c006','r2-shared','c051','c053','r2-draws','c057','r1-03-59'): print('##',i); print(N[i] if i!='c051' else N[i][:1500]+' ... '+N[i][-420:])
K=outs('executed/cui-2013/fit_checks.ipynb'); t=K['c16']; print(t[t.index('fig8c-es-dec'):t.index('decoding-degrades')]); print(t[t.index('Outcomes that differ'):])
# compare with my draft runs
for part,i in (('es','c051'),('ns','c053'),('type','c055'),('off','c057'),('draws','r2-draws')):
    a=open(f'{D}/o_{part}.txt').read().strip().splitlines(); b=[l for l in N[i].splitlines() if not l.startswith('seed')]
    print(part,'lines differing from draft:',sum(x!=y for x,y in zip(a,b)),len(a),len(b))
E
grep -n "^seed\|^stimulus" $TMPDIR/w/n_reproduce_cui_2013.txt | head -0; diff <(grep "^seed" $TMPDIR/w/reproduce_cui_2013.txt) <(grep "^seed" $TMPDIR/w/n_reproduce_cui_2013.txt); diff <(sed -n '/fig5c-suppression-delayed$/,$p' $TMPDIR/w/fit_readings.txt | grep "produced") <(sed -n '/fig5c-suppression-delayed$/,$p' $TMPDIR/w/n_fit_readings.txt | grep "produced")
```

```
## c006
files with over 5% of spkt after the length of the stimulus: 19 [1, 6, 10, 23, 25, 31, 32, 33, 34, 35, 36, 37, 38, 39, 41, 44, 48, 49, 55]
without Cell6: 18 files, 244 to 18173 spikes after the stimulus (0.11 to 0.70 of spkt), the last one 3.0 to 24.0 min after its end
during the stimulus spkt matches spkbinned in these files: correlation 0.998 to 1.000
largest share after the stimulus in the other files: 0.0

## r2-shared
Cell33 clu095, RFloc [-6 -9]: stimulus 1080.2 s, 6239 spikes in it, 3903 after it, the last at 1799.8 s
Cell34 clu096, RFloc [-3 -9]: stimulus 720.1 s, 3351 spikes in it, 3903 after it, the last at 1439.7 s
intervals between the spikes after the stimulus equal, from the last one back: 3902 of 3902

## c051
(b) training motions with Poisson noise, gain sum, one draw for all models: error vx, vy, vz (%)
    MO [ 2.17  2.1  13.33], DS only [ 2.05  1.99 12.32], full ES [ 1.92  1.91 11.54]; p unpaired [0.01 0.01 0.  ], paired [0. 0. 0.]; reproduced
(b) training motions with Poisson noise, gain sum, own draw per model: error vx, vy, vz (%)
    MO [ 2.1   2.03 13.29], DS only [ 1.97  1.92 12.22], full ES [ 1.82  1.86 11.91]; p unpaired [0.   0.02 0.  ], paired [0.   0.03 0.  ]; reproduced
(a) held-out motions, gain sum, one draw for all models: error vx, vy, vz (%)
    MO [ 35.92  27.4  242.93], DS only [ 23.34  29.07 229.32], full ES [ 36.36  58.13 280.66]; p unpaired [0.97 0.11 0.76], paired [0.97 0.12 0.77]; not_reproduced
(c) training motions, no noise, gain sum, one draw for all models: error vx, vy, vz (%)
    MO [0. 0. 0.], DS only [0. 0. 0.], full ES [0. 0. 0.]; p unpaired [0.05 0.8  0.12], paired [0.06 0.82 0.16]; partially_reproduced
[... 198 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; diff <(sed -n '/fit-settings/,$p' $TMPDIR/w/fit_checks.txt | grep "^   \|^ *setting\|penalty\|sparseness" ) <(sed -n '/fit-settings/,$p' $TMPDIR/w/n_fit_checks.txt | grep "^   \|^ *setting\|penalty\|sparseness") | grep -v "^[0-9]"; echo ==== other cells; diff <(sed '/fit-settings/,$d' $TMPDIR/w/fit_checks.txt) <(sed '/fit-settings/,$d' $TMPDIR/w/n_fit_checks.txt); diff $TMPDIR/w/reproduce_cui_2013.txt $TMPDIR/w/n_reproduce_cui_2013.txt | grep "^>" | grep -v "error\|reduction\|MO \[" | cut -c1-230 | head -60
```

```
Fri Dec 25 03:43:50 UTC 2026
< kernel penalty x 10           0.1329                 0.12               31                    (0, 0, 7)          18 of 43
---
> kernel penalty x 10           0.1329                 0.11               32                    (0, 0, 8)          18 of 43
<    kernel penalty x 10  partially_reproduced   [0.84 0.46 0.18 0.21]
---
>    kernel penalty x 10  partially_reproduced   [0.84 0.47 0.16 0.21]
<    main                 partially_reproduced   [23.16 10.11 14.08]
<    kernel penalty / 10  partially_reproduced   [22.39 10.12  7.38]
<    kernel penalty x 10  reproduced             [16.89  9.3  16.86]
---
>    main                 partially_reproduced   [23.16 10.11 14.24]
>    kernel penalty / 10  partially_reproduced   [22.4  10.12  7.38]
>    kernel penalty x 10  reproduced             [15.14  9.19 16.01]
<    speed tuning >= 0    partially_reproduced   [23.15  9.86 14.08]
<    main                 partially_reproduced   [15.53 10.72 30.7 ]
<    kernel penalty / 10  partially_reproduced   [21.48 17.3  38.1 ]
<    kernel penalty x 10  partially_reproduced   [15.5  13.83 27.32]
---
>    speed tuning >= 0    partially_reproduced   [23.15  9.86 14.24]
[... 182 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/^fig6a-antag/,/^$/p' $TMPDIR/w/n_fit_checks.txt; cat > $TMPDIR/w/edit7.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]); from nb import *
m=NB('reproduce_cui_2013')
m.rep('c032','''Of the other penalty strengths tried on this split (`fit_checks.ipynb`), a kernel penalty ten times stronger makes it a partial reproduction, with NS-Sup 56 ms late.''','''No other penalty strength tried on this split reproduces it (`fit_checks.ipynb`). With a kernel penalty ten times stronger it is at the edge of a partial reproduction: p = 0.07 for the lag of DS-Sup in that notebook, and 0.03 in an earlier run on another machine, not shown here, where NS-Sup was 56 ms late.''')
m.rep('c048','''It is not reproduced with a kernel or a speed penalty ten times stronger or with 30 rounds, and partially reproduced under the other three.''','''It is not reproduced with a speed penalty ten times stronger or with 30 rounds, and partially reproduced under the other four. With a kernel penalty ten times stronger the first part holds at 6 of 10 levels, and at 5, which is not a reproduction, in an earlier run on another machine, not shown here.''')
m.rep('c050','''So it is on this split under four of the six changes of the penalties (`fit_checks.ipynb`).''','''So it is on this split under three of the six changes of the penalties (`fit_checks.ipynb`), and under a fourth, a kernel penalty ten times stronger, in an earlier run on another machine, not shown here.''')
m.save()
k=NB('fit_checks')
k.rep('c17','`fig5d-nssup-farther`, `fig5e-nssup-more-dispersed`, `fig5f-group-counts`','`fig5c-suppression-delayed`, `fig5d-nssup-farther`, `fig5e-nssup-more-dispersed`, `fig5f-group-counts`')
k.rep('c17','''`fig5c-suppression-delayed` (partially reproduced with a kernel penalty ten times stronger; no change reproduces it, whichever way the peak is taken), ''','')
k.rep('c17','`fig7c-mo-follows-translation` (not reproduced under four)','`fig7c-mo-follows-translation` (not reproduced under three)')
k.rep('c17','''With 30 rounds every fit''','''The row of the kernel penalty ten times stronger is less firm than the others. Its fits differ slightly between machines, which is enough to change the best model of a unit. In an earlier run on another machine, not shown here, 31 units had both components in place of 32, and three outcomes were on the other side of their limits: `fig5c-suppression-delayed` was partially reproduced (p = 0.03 for the lag of DS-Sup, against 0.07 here), and `fig7b-dssup-drives-divergence` (5 levels of 10, against 6) and `fig7c-mo-follows-translation` were not reproduced. The fits of the main setting agree between the two runs.

With 30 rounds every fit''')
k.save()
p='entries/cui-2013/README.md'; s=open(p).read(); a="The fits repeat to about three digits between machines."; assert s.count(a)==1
s=s.replace(a,a+" With a kernel penalty ten times stronger (`fit_checks.ipynb`)\nthis is enough to change the best model of a unit and the outcome of some claims under that setting. It does not change the main fit."); open(p,'w').write(s)
import json
for n in ('reproduce_cui_2013','fit_checks','fit_readings'):
    a,b=(json.load(open(f'{d}/cui-2013/{n}.ipynb'))['cells'] for d in ('entries','executed'))
    print(n,'same cells',[c['id'] for c in a]==[c['id'] for c in b],'code identical to the executed run:',all(''.join(x['source'])==''.join(y['source']) for x,y in zip(a,b) if x['cell_type']=='code'),'changed prose:',[x['id'] for x,y in zip(a,b) if ''.join(x['source'])!=''.join(y['source'])])
E
python3 $TMPDIR/w/edit7.py $TMPDIR/w; git diff HEAD --stat -- entries; find entries/cui-2013 -newer executed/cui-2013/result.json -type f; date -u
```

```
fig6a-antagonistic-with-nssup
   main                 not_reproduced         [0.25 0.5 ]
   kernel penalty / 10  not_reproduced         [0.33 0.5 ]
   kernel penalty x 10  reproduced             [0.36 0.57]
   speed penalty / 10   not_reproduced         [0.2  0.33]
   speed penalty x 10   not_reproduced         [0.14 0.25]
   sparseness / 3       reproduced             [0.5  0.83]
   sparseness x 3       not_reproduced         [0.25 0.33]
   30 rounds            not_reproduced         [0.25 0.5 ]
   speed tuning >= 0    not_reproduced         [0.25 0.5 ]

reproduce_cui_2013 same cells True code identical to the executed run: True changed prose: ['c032', 'c048', 'c050']
fit_checks same cells True code identical to the executed run: True changed prose: ['c17']
fit_readings same cells True code identical to the executed run: True changed prose: []
 entries/cui-2013/README.md                |  12 ++-
 entries/cui-2013/fit_checks.ipynb         |  41 ++++++----
 entries/cui-2013/fit_readings.ipynb       |   8 +-
 entries/cui-2013/mtclaims.py              |  94 +++++++++++++++-------
 entries/cui-2013/mtflow.py                |   2 +-
 entries/cui-2013/mtsim.py                 |  39 ++++++++-
[... 6 more lines not kept]
```

**Agent**

Code cells are identical to the executed run and only the prose changed. Now I'll finish the record with the deposited numbers, including the unstable setting, and run the checks.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/edit8.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]); from nb import *
m=NB('reproduce_cui_2013'); m.rep('c022','0.87 to 0.97 over','0.87 to 0.96 over'); m.save()
def f(p,a,b):
    s=open(p).read(); assert s.count(a)==1,a; open(p,'w').write(s.replace(a,b))
f('entries/cui-2013/README.md','made in reply to the first verification round. About 40 minutes.','made in reply to the first verification round. About 45 minutes.')
f('entries/cui-2013/entry.yaml','runtime_minutes: 42','runtime_minutes: 45')
p=sys.argv[1]+'/rec.py'
f(p,"No change of the penalties reproduces it, and a kernel penalty ten times stronger makes it partially reproduced (11.8 and 56.3 ms, p = 0.03 for both; fit_checks.ipynb).","No change of the penalties reproduces it (fit_checks.ipynb). A kernel penalty ten times stronger puts it at the edge of a partial reproduction, with 11.6 and 57.9 ms and p = 0.07 for DS-Sup in the deposited run, and p = 0.03, partially reproduced, in the run the second verification round read.")
f(p,"It is not reproduced with a kernel or a speed penalty ten times stronger or when the alternation runs to convergence, and partially reproduced with a speed penalty ten times weaker, a sparseness penalty three times weaker or speed tunings bounded at zero.","It is not reproduced with a speed penalty ten times stronger or when the alternation runs to convergence, and partially reproduced with a kernel penalty ten times stronger, a speed penalty ten times weaker, a sparseness penalty three times weaker or speed tunings bounded at zero. With the stronger kernel penalty it was not reproduced in the run the second verification round read (5 levels of 10, against 6).")
f(p,"On this split it is not reproduced under four of the six changes of the penalties, a kernel penalty ten times stronger, a speed penalty ten times weaker or stronger, and a sparseness penalty three times weaker (fit_checks.ipynb).","On this split it is not reproduced under three of the six changes of the penalties, a speed penalty ten times weaker or stronger and a sparseness penalty three times weaker (fit_checks.ipynb). A fourth, a kernel penalty ten times stronger, gave the same in the run the second verification round read, and a partial reproduction in the deposited one.")
f(p,"The four penalty settings are named, where the notebook had said three.","The penalty settings are named. The run the verifier read printed four, where its text said three. In the deposited run the kernel penalty x 10 gives a partial reproduction, which leaves three; the text gives both runs.")
f(p,"Corrected in both notebooks and added to the notes.","The statement was wrong for the run the verifier read. In the deposited run the outcome with the kernel penalty x 10 is not reproduced (p = 0.07 for DS-Sup, against 0.03), because small differences between machines change the best model of one unit under that setting. The notebooks and the notes give both runs.")
f(p,"now name the settings under which it holds, is partial and fails.","now name the settings under which it holds, is partial and fails. It holds under the same two in the deposited run.")
f(p,"is still unexplained.\"","is still unexplained. After the final run a few sentences of the notebooks and the README were corrected to match its outputs; no code cell was changed after it.\"")
f(p,"out=dump(d);","""def fill(c,t,b): rep(O[c],'notes',t,b)
fill('fig8c-es-decodes-better','@ES@','Of the eight changes of the fit in fit_checks.ipynb, a sparseness penalty three times weaker and speed tunings bounded at zero make it partially reproduced.')
fill('fig8c-nssup-no-further-gain','@NS@','So it would with a kernel penalty ten times stronger and with a sparseness penalty three times stronger (fit_checks.ipynb).')
fill('fig8d-gain-depends-on-type','@TY@','A kernel penalty and a speed penalty ten times weaker make it partially reproduced (fit_checks.ipynb).')
rep(O['subunit-formulation-equivalent'],'notes','0.97, 0.92','0.96, 0.92')
O['fig5a-both-components-add']['measured'][2]=30.69
out=dump(d);""")
E
python3 $TMPDIR/w/edit8.py $TMPDIR/w && python3 $TMPDIR/w/rec.py $TMPDIR/w/rec_draft.yaml && ! grep -n -i "rather\|—\|–\|@..@" $TMPDIR/w/rec_draft.yaml && cp $TMPDIR/w/rec_draft.yaml attempts/cui-2013-01.yaml
python tools/entry.py check entries/cui-2013; python tools/claims_check.py --help >/dev/null 2>&1; git diff attempts | grep '^[-+]  outcome\|^[-+]  claim' | head
python3 - <<'E'
import yaml,collections
d=yaml.safe_load(open('attempts/cui-2013-01.yaml')); print(collections.Counter(o['outcome'] for o in d['outcomes']), len(d['findings']), [(len(v['results']),sum(r['agrees'] for r in v['results'])) for v in d['verifications']])
import subprocess; o=yaml.safe_load(subprocess.run(['git','show','HEAD:attempts/cui-2013-01.yaml'],capture_output=True,text=True).stdout)
print('outcomes unchanged',[(x['claim'],x['outcome']) for x in o['outcomes']]==[(x['claim'],x['outcome']) for x in d['outcomes']])
for c in ('fig5c-suppression-delayed','fig7b-dssup-drives-divergence','fig8c-nssup-no-further-gain'): print([x['notes'] for x in d['outcomes'] if x['claim']==c][0],'\n')
E
git status --short | grep -v '^??'; date -u
```

```
roundtrip identical True
noise, gain, fit deviations [4, 4, 19]
101373 placeholders 0 0 0
0 error(s)
Counter({'blocked': 9, 'reproduced': 7, 'not_reproduced': 7, 'partially_reproduced': 6}) 21 [(29, 29), (29, 29)]
outcomes unchanged True
DS-Sup lags excitation by a median of 11.3 ms (mean 22.7) and NS-Sup by 73.8 ms (mean 199.6). Excitation against DS-Sup has p = 0.18, DS-Sup against NS-Sup p = 0.004. On the other splits the medians are 12.1 and 72.4, 18.5 and 50.4, 14.5 and 129.9, and 24.0 and 49.8 ms; excitation against DS-Sup has p < 0.05 on all four, and DS-Sup against NS-Sup only on the third, which is partially reproduced. With the largest positive value of each kernel (11.3 and 48.8 ms) or peaks within 300 ms the claim is not reproduced on any split. In the 18 units whose main lobes all have the sign of their component the medians are 11.5 and 27.6 ms, within tolerance, with p = 0.054 and 0.2. With a kernel of 24 lags, to the 600 ms the figures plot (O4 b), it is partially reproduced on this split (11.9 and 85.8 ms), or reproduced with the largest positive value (11.9 and 32.4 ms), and not reproduced on the other four with the main reading (fit_readings.ipynb). No change of the penalties reproduces it (fit_checks.ipynb). A kernel penalty ten times stronger puts it at the edge of a partial reproduction, with 11.6 and 57.9 ms and p = 0.07 for DS-Sup in the deposited run, and p = 0.03, partially reproduced, in the run the second verification round read. 

In the adopted reading the NS-Sup model is closer to the MO model than the full model at all ten nonzero levels (paired and unpaired t test), and the DS-Sup model has rho = -0.375. This is not a firm result, as this split is the most favourable of the five. With stimuli on the whole grid the first part holds at 4 of 10 levels. On the other splits rho and the number of levels are -0.50 and 0 (not reproduced), -0.40 and 10 (partially reproduced), -0.39 and 0 (not reproduced) and -0.40 and 1 (not reproduced). It h
[... 16 more lines not kept]
```

**Agent**

# Round 2 revision: `cui-2013-01`

The verifier agreed with all 29 outcomes. None has changed and I propose no changes: 7 reproduced, 6 partially reproduced, 7 not reproduced, 9 blocked.

**The notebooks need one more run.** The full run passed (42, 33 and 45 min), but its outputs contradicted a few of my sentences. I corrected those afterwards, plus one README caveat and one runtime figure. No code changed, and the entry check gives 0 errors. There wasn't time for another two-hour run, so the executed copies hold the older wording in five text cells, and the next `run` will execute everything again.

## Corrected or added
- **Stale decoding numbers:** cell picks and Poisson counts shared one random generator, so tiny differences between machines changed which cells were drawn. They now have separate generators. The numbers moved, but no outcome did on any of the five splits.
- **`fig8c-nssup-no-further-gain`:** the text and record now say that the size of the errors does not favour the summed gain. I kept the sum because the paper's Eq. 5 implies it for a constant motion.
    - A new cell repeats the test in 20 draws. With the sum, NS-Sup lowers the vz error significantly in all 20.
    - With the peak gain, the claim would be reproduced in 16 of 20.
- **Assumptions:** the paired t test (`fig7c-mo-follows-translation`), the grid position and the 8-round limit are now recorded.
- **Penalty settings:** the miscounts are fixed, and the notebook now prints which settings change each outcome.
- **Other points:** the remaining contradicted statements and omissions in the report are also fixed.

## New in this run
With the kernel penalty ten times stronger, some outcomes differ between machines. For example, `fig5c-suppression-delayed` was partial in the run the verifier read and is not reproduced here. The main fit is stable, and the text gives both results.

## Critical findings
The verifier agreed with findings 1 and 2, and asked to split finding 3. Finding 3 is now only the spikes shared by Cell33 and Cell34 (critical). The trailing spikes in 18 files are a new minor finding at the end. I recorded `agrees: true` for finding 3 for the part the verifier rated critical, with its full reasoning quoted.

## Not done
- **Values read from the paper's figures** were not re-measured, because the PDF could not be rendered here.
- **The low translation in Cell16 to Cell25** is still unexplained.
- **No reader question** was added: the verifier found two incomplete criteria but no misreading of the paper.

The modified files under `tools/` and the untracked files at the repository root are not part of this work.

## End of run

50 turns, 224 minutes, $6.32 at API prices, result: success.
