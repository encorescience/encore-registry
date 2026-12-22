# meyer-2011 · author-revise-2 · run 51005898896

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/meyer-2011/verifier-2-report.md; ls -R entries/meyer-2011 transcripts/meyer-2011 paper questions | head -80; cat questions/meyer-2011.yaml
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2547d00e-b2a2-4adc-a33b-c7591a953d9a/tool-results/bmme1k0e7.txt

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
Exit code 1
Tue Dec 22 08:15:58 UTC 2026
**Verification report, round 2: doi:10.1523/jneurosci.6798-10.2011 on CRCNS pfc-3**

I did not download the recordings or re-run the notebook. I recomputed the count and range statements for the grid claims I list in section 2 from the full grid printed in cell 132. `docs/protocol.md` was again not in the directory, so I worked from the instructions in the request.

## 1. Outcomes and assumptions

The claims file and the attempt record both have 52 claims, with the same ids in the same order. The record gives 17 reproduced, 11 partially reproduced, 1 not reproduced and 23 blocked (14 data missing, 8 metadata insufficient, 1 methods underspecified). **I agree with all 52 outcomes.**

**Reproduced (17)**

| Claims | Basis |
|---|---|
| `fig4-example-neuron`, `integrative-neurons-all-monkeys`, `fig5c-shape-si-no-difference-post` | Hold without an assumption (cells 61, 64, 103) |
| `fig8-stimulus-rate-post` (83/96), `fig8-baseline-erodes-contrast` (96/192), `fig9a-both-selective-dorsal-decrease` (19/24), `fig5c-si-decrease-post` (79/96), `fig5c-spatial-si-region-post` (36/48) | Hold under the main reading too |
| `spatial-incidence-pre` (4/48), `fig5a-spatial-si-pre` (4/48), `fig5a-shape-si-pre` (23/48), `fig3c-visual-incidence-post` (3/12), `fig9-selective-proportions-decline` (14/48), `spatial-incidence-post` (6/48), `fig8-delay-rate-post` (18/96), `delay-shape-incidence-post` (8/48), `recruitment-ventral-delay` (7/96) | Hold only under readings other than the main one |

**Partially reproduced (11)**
- `fig3a-visual-incidence-pre`
[... 184 more lines not kept]
```

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2547d00e-b2a2-4adc-a33b-c7591a953d9a/tool-results/bmme1k0e7.txt; wc -l $f; head -c 25000 $f | tail -c 23000
```

```
819 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2547d00e-b2a2-4adc-a33b-c7591a953d9a/tool-results/bmme1k0e7.txt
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
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
can be supplied. Never write claims from the abstract. Do not copy figures.
[... 349 more lines not kept]
```

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2547d00e-b2a2-4adc-a33b-c7591a953d9a/tool-results/bmme1k0e7.txt; tail -c +25001 $f
```

```
nts.in`, one or more notebooks, and usually a helper
module.

- **Stream the data** from the archive, at a pinned version of the dataset
  ([archives.md](archives.md)). Do not download files to disk or read local
  paths.
- **Compute every result from the data.** No embedded numbers, arrays or
  images, and no figures read from files.
- **Take every random seed from the claim.** Do not choose one. The seed of a
  claim's generator is `zlib.crc32(b"<paper key>/<claim id>")`, for example
  `np.random.default_rng(zlib.crc32(b"sohn-2019/initial-speed-biased"))`. A
  second generator for the same claim adds 1 to the seed, a third adds 2. Two
  attempts on a claim then start from the same seed, and each claim's section
  has its own generator, so that adding a cell earlier does not change its
  numbers. Never make a generator without a seed.
- **Say how much the seed matters.** A result that depends on random draws (a
  shuffle or permutation test, a bootstrap, a random split, a random start)
  is computed under the claim's seed and under four more: the seed plus 1000,
  2000, 3000 and 4000. Give the range of the measured value over the five in
  the notes. The outcome is the one under the claim's own seed: the criterion
[... 399 more lines not kept]
```

**Agent calls Bash**

```bash
ls registry* attempts* records* transcripts/meyer-2011 2>/dev/null | head -40; git ls-files | grep meyer-2011; cat entries/meyer-2011/entry.yaml entries/meyer-2011/README.md; wc entries/meyer-2011/*; python tools/entry.py --help; ls ~/.cache | head; nproc; df -h . | tail -1
```

```
attempts:
adams-2017-01.yaml
aimon-2019-01.yaml
alasfour-2024-01.yaml
allen-2026-01.yaml
alonso-2020-01.yaml
alvarez-estevez-2022-01.yaml
amjad-2025-01.yaml
amjad-2025-02.yaml
andreassen-2022-01.yaml
andrews-2024-01.yaml
arbabi-2023-01.yaml
arbabi-2023-02.yaml
armstrong-2026-01.yaml
arsenault-2019-01.yaml
asari-2009-01.yaml
asari-2009-02.yaml
ashworth-2025-01.yaml
athalye-2023-01.yaml
azcorra-2023-01.yaml
[... 226 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la executed/meyer-2011 2>/dev/null; wc attempts/meyer-2011-01.yaml; sed -n 1,420p attempts/meyer-2011-01.yaml
```

```
total 540
drwxr-xr-x 3 runner runner   4096 Dec 22 07:45 .
drwxr-xr-x 3 runner runner   4096 Dec 22 08:15 ..
-rw-r--r-- 1 runner runner    314 Dec 22 07:45 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 22 07:43 .venv
-rw-r--r-- 1 runner runner 530739 Dec 22 07:45 reproduce_meyer_2011.ipynb
-rw-r--r-- 1 runner runner    168 Dec 22 07:45 result.json
 1405 14329 92596 attempts/meyer-2011-01.yaml
schema_version: 3
id: meyer-2011-01
datasets:
- archive: crcns
  id: pfc-3
  version: unversioned
  doi: 10.6080/K0ZW1HVD
  relation: primary
paper: doi:10.1523/jneurosci.6798-10.2011
date: 2026-12-22
entry: meyer-2011
provenance:
[... 408 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '420,1500p' attempts/meyer-2011-01.yaml | head -c 60000 | sed -n '1,330p'
```

```
for AD make the paper''s 80. For AD alone, not a test of the claim: delay activity above fixation
    over all shapes is 0.79 before and 0.09 spikes/s after in dorsal, and 0.19 and 0.81 in ventral neurons.'
- claim: delay-spatial-incidence-spatial-training
  outcome: blocked
  blocked_by: data_missing
  notebook: reproduce_meyer_2011.ipynb
  output: claim:delay-spatial-incidence-spatial-training
  notes: 'The recordings of monkey BE after spatial training are not in the data set. It holds 73 neurons
    of monkey AD where the paper has 339 of AD and BE, and the claim is about the two monkeys pooled.
    The data set''s list of responsive neurons names 60 neurons that have no file, which with the 20 listed
    for AD make the paper''s 80. For AD alone, not a test of the claim: 32.3% before and 9.1% after of
    dorsal neurons with delay activity are spatially selective, and 30.8% of ventral ones after.'
- claim: delay-shape-incidence-spatial-training
  outcome: blocked
  blocked_by: data_missing
  notebook: reproduce_meyer_2011.ipynb
  output: claim:delay-shape-incidence-spatial-training
  notes: 'The recordings of monkey BE after spatial training are not in the data set. It holds 73 neurons
    of monkey AD where the paper has 339 of AD and BE, and the claim is about the two monkeys pooled.
    The data set''s list of responsive neurons names 60 neurons that have no file, which with the 20 listed
[... 310 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '750,2500p' attempts/meyer-2011-01.yaml | grep -n -v '^$' | head -c 29000
```

```
1:    a trial. Leaving out the trials without a reward time gives the same outcome.
2:  - Where a neuron has two sets of one kind (90 cases), the first is used. The last gives the same outcome.
3:- claim: fig8-delay-rate-post
4:  outcome: reproduced
5:  notebook: reproduce_meyer_2011.ipynb
6:  output: claim:fig8-delay-rate-post
7:  assumed: true
8:  notes: 'This outcome depends on the reading. Delay rates rise in both areas and sets under 94 of 96
9:    combinations, but the rise is larger in ventral neurons for both sets under only 18, of which 16 count
10:    only the neurons recorded with both sets. One is the main reading with that count, where location
11:    rises by 2.41 in dorsal and 3.55 spikes/s in ventral neurons and shape by 2.70 and 2.93. In the main
12:    reading the ventral rise is larger for location (3.34 against 2.24) and not for shape (2.10 against
13:    2.29). The part of the claim about ventral cortex is weakly supported for shapes. With the data set''s
14:    own list of responsive neurons as the selection (a variant, not deciding), it holds under 22 of 32
15:    combinations. Question for the paper''s authors: which test, on which stimuli and trials, defined
16:    a responsive neuron, how were unstable recordings truncated, and over which neurons was this taken?'
17:  deviations:
18:  - Assumption. The outcome holds under some of the readings the criterion names and not under others;
19:    the reading adopted is one that matches (the main reading with count-both, that is the mean over all
20:    stimuli, resp-any, stable-cut, base-either, pre-same). The paper does not say which it used.
[... 380 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/meyer-2011/pfc3.py
```

```
"""Loading and measures for the prefrontal recordings of CRCNS pfc-3.

Meyer, Qi, Stanford & Constantinidis (2011), J Neurosci 31:6266-6276,
doi:10.1523/jneurosci.6798-10.2011. Data set crcns:pfc-3/unversioned, doi:10.6080/K0ZW1HVD.

`data.tar.gz` holds one MATLAB file per neuron and stimulus set, with spike times per trial.
`SummaryDatabase.xlsx` gives the area (dorsal, ventral) and training stage of the neurons it lists,
and in its sheet TaskResponses two lists of neuron numbers, CUE and DELAY. Both are streamed and
nothing is written to disk.

Where each parameter comes from
- Windows: 1 s of fixation before the first stimulus, 0.5 s stimulus, 1.5 s delay (paper, Methods,
  "Stimulus presentation in pretraining phase" and "Data analysis").
- Responsive: paired t test against fixation, p < 0.05, increases (Methods, "Data analysis";
  Results, "Visual responses", paragraph 1). Readings resp-any, resp-pooled, resp-best: claims file.
- Selective: one-way ANOVA over nine locations or eight shapes, p < 0.05; SI = (Max - Min)/(Max +
  Min) of the mean rates per stimulus (Methods, "Data analysis").
- Correct trials only (Methods, "Only trials that resulted in correct behavioral responses to the
  task are presented in this paper"). ASSUMPTION: every trial in the files is a correct one, since no
  field gives the outcome of a trial.
[... 397 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR; python - <<'E' > $TMPDIR/nb.txt
import json
nb=json.load(open('executed/meyer-2011/reproduce_meyer_2011.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n##### {i} {c['cell_type']} {c['metadata'].get('tags','')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        print('--- out'); print(''.join(o.get('text',o.get('data',{}).get('text/plain',''))))
E
wc $TMPDIR/nb.txt; grep -n '^#####' $TMPDIR/nb.txt | awk 'NR%10==1'; sed -n 1,420p $TMPDIR/nb.txt | head -c 29000
```

```
5613  55064 352311 /tmp/claude-1001/nb.txt
2:##### 0 markdown 
307:##### 10 markdown 
456:##### 20 code ['finding-conjunction-sets-unlabelled']
548:##### 30 code ['finding-only-correct-trials']
721:##### 40 code ['claim:fig3a-visual-incidence-pre']
996:##### 50 markdown 
1248:##### 60 markdown 
1456:##### 70 code ['claim:delay-spatial-incidence-pre']
1702:##### 80 markdown 
2050:##### 90 markdown 
2280:##### 100 code ['claim:fig5c-spatial-si-region-post']
2559:##### 110 markdown 
2809:##### 120 markdown 
3156:##### 130 markdown 
5042:##### 140 markdown 
5202:##### 150 markdown 
5299:##### 160 markdown 
5399:##### 170 markdown 
5488:##### 180 markdown 
[... 420 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '1240,1410p' attempts/meyer-2011-01.yaml; cat claims/meyer-2011.yaml | grep -n "criterion\|^- id\|^  - id" | head -120; ls transcripts/meyer-2011; sed -n 1,60p questions/adams-2017.yaml
```

```
reason: No trial outcome field exists. The second reading (correct trials over all trials started)
      can be approximated. The shares are about 63% (spatial) and 57% (feature), far from 92 and 84%.
      The notebook prints them by monkey but does not compare them with the claim. The first reading stays
      untestable.
    response: No change to the outcome. Added a cell that compares the second reading with the claim for
      the three tasks (62.9, 56.7 and 43.8% against 92, 84 and 82%).
  - claim: response-bias
    agrees: true
    outcome: blocked
    reason: It needs error trials and the choice made.
    response: No change.
  - claim: fig3c-visual-incidence-post
    agrees: true
    outcome: reproduced
    reason: 'resp-best gives 44.2 and 23.1% (3 of 12). Main: 52.1 and 30.5% (cell 62).'
    response: No change to the outcome. The assumption that every trial in the files is a correct one
      is now stated and tested (problem 8).
  - claim: fig8-stimulus-rate-post
    agrees: true
    outcome: reproduced
[... 302 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E' > $TMPDIR/md.txt
import json
nb=json.load(open('executed/meyer-2011/reproduce_meyer_2011.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    if i>14 and (c['cell_type']=='markdown'):
        print(f"\n##### {i}"); print(s)
E
head -c 28000 $TMPDIR/md.txt
```

**Agent calls Bash**

```bash
tail -c +28001 $TMPDIR/md.txt
```

```
##### 15
### Recordings of monkey BE after spatial training are missing

##### 17
### No position within dorsal cortex, hemisphere, electrode or waveform

##### 19
### The conjunction sets have no labels

##### 21
### Units deposited twice under two numbers

##### 23
The sheets never list both files of a pair (their notes say "Duplicates Removed"), so the analysis below is
not affected. Someone who takes all files counts these units twice.

##### 24
### Neurons listed in both areas

##### 26
[... 460 more lines not kept]
```

```
<persisted-output>
Output too large (36.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2547d00e-b2a2-4adc-a33b-c7591a953d9a/tool-results/bhbgis2ui.txt

Preview (first 2KB):
ainst 0.32).

> We observed a higher percentage of dorsal (44%) than ventral prefrontal neurons (11%) with spatial selectivity in the delay period and a greater magnitude of spatial selectivity among neurons with delay period activity

(Results, Feature and conjunction task training, Delay responses, paragraph 2)

##### 113
**Result: partially reproduced.** Under all 96 combinations dorsal neurons are more often selective
and have the higher index (p at most 0.033), but the four values never match together, and the
ventral index is always above its tolerance (0.364 or more, against 0.352). The main reading gives
38.3 and 7.0% selective and indices of 0.506 and 0.427 (p = 9.8e-05), against 44, 11, 0.45 and 0.32.
With the data set's own list of responsive neurons as the selection (a variant, not deciding), 45.1,
12.0%, 0.473 and 0.339 match all four (p = 3.1e-08). The shortfall reflects a responsiveness test
that the paper does not specify more than a conflict with the data.

##### 114
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/show.py <<'E'
import json,sys
nb=json.load(open('executed/meyer-2011/reproduce_meyer_2011.ipynb'))
for i in map(int,sys.argv[1:]):
    c=nb['cells'][i]
    print(f"\n##### {i} {c['cell_type']} {c['metadata'].get('tags','')}"); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        print('--- out'); print(''.join(o.get('text',o.get('data',{}).get('text/plain','')))[:9000])
E
python $TMPDIR/show.py 22 49 52 55 58 | head -c 29000
```

```
##### 22 code ['finding-duplicate-units']
h = trials.dropna(subset=["hash"])  # trials with at least three spikes
size = h.groupby("key", observed=True).size()
shared = h.merge(h, on="hash", suffixes=("", "_2"))
shared = shared[shared.key.astype(str) < shared.key_2.astype(str)].groupby([shared.key.astype(str), shared.key_2.astype(str)]).size()
pairs = pd.DataFrame(dict(same=shared.to_numpy()), index=shared.index).reset_index()
pairs["share"] = pairs.same / np.minimum(pairs.key.map(size).astype(float), pairs.key_2.map(size).astype(float))
twice = pairs[(pairs.share > 0.9) & (pairs.same >= 5)].sort_values("same", ascending=False)
print("Pairs of files whose spike times are identical in over 90% of trials:", len(twice), "in", twice.key.str[:6].nunique(), "sessions of", sorted(twice.key.str[:3].unique()))
print("Of these pairs, both files are in the sheets for", int((twice.key.isin(listed.key) & twice.key_2.isin(listed.key)).sum()), ", one for",
      int((twice.key.isin(listed.key) ^ twice.key_2.isin(listed.key)).sum()), ", neither for", int((~twice.key.isin(listed.key) & ~twice.key_2.isin(listed.key)).sum()))
print(twice.head(6).to_string(index=False))
--- out
Pairs of files whose spike times are identical in over 90% of trials: 186 in 23 sessions of ['ADR', 'BEN', 'ELV']
Of these pairs, both files are in the sheets for 0 , one for 30 , neither for 156
          key         key_2  same  share
BEN068_2_4534 BEN068_2_4543   241    1.0
ELV159_1_2422 ELV159_1_2426   180    1.0
ELV159_1_2421 ELV159_1_2425   180    1.0
ELV162_1_2432 ELV162_1_2436   180    1.0
[... 251 more lines not kept]
```

**Agent calls Bash**

```bash
python $TMPDIR/show.py 67 73 115 171 184 121| head -c 29000
```

```
##### 67 code ['claim:fig3a-delay-incidence-pre']
def fn(c):
    (kd, nd), (kv, nv) = resp(c, "pre", "dorsal", "d"), resp(c, "pre", "ventral", "d")
    p, d, v = chi2(kd, nd, kv, nv, c["corr"]), pct(kd, nd), pct(kv, nv)
    test = p < 0.05 and d > v
    return dict(status=2 if test and ok(d, 22, 2.2) and ok(v, 14, 1.4) else int(test),
                dorsal=d, ventral=v, n_dorsal=kd, of_dorsal=nd, n_ventral=kv, of_ventral=nv, p=p)

report("fig3a-delay-incidence-pre", N | CORR | DELAY, fn)
split("resp", "d")
--- out
48 combinations of readings: reproduced in 0, partially reproduced in 8, not reproduced in 40

Main reading:
resp stab count  corr delay  status  dorsal  ventral  n_dorsal  of_dorsal  n_ventral  of_ventral     p
 any  cut   all False first       0      47     43.6       359        764        252         578 0.217

Best status (partially reproduced), first 4 of 8:
resp stab count  corr delay  status  dorsal  ventral  n_dorsal  of_dorsal  n_ventral  of_ventral        p
best  cut   all False first       1    33.1     24.7       253        764        143         578 0.000866
[... 224 more lines not kept]
```

**Agent calls Bash**

```bash
python $TMPDIR/show.py 127 129 132 | cut -c1-400 | head -c 29000; sed -n 218,277p claims/meyer-2011.yaml; sed -n 1,78p claims/meyer-2011.yaml
```

```
<persisted-output>
Output too large (30KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2547d00e-b2a2-4adc-a33b-c7591a953d9a/tool-results/b87imi6pj.txt

Preview (first 2KB):
##### 127 code ['overview']

# Percentages of responsive and selective neurons: the paper, the main reading, and the data set's own lists.
ITEMS = [("Visual, before", "c", "pre", None, (37, 9)), ("Visual, after all tasks", "c", "all", None, (47, 22)),
         ("Delay, before", "d", "pre", None, (22, 14)), ("Location selective, before", "c", "pre", "sp", (70, 25)),
         ("Location selective, after all tasks", "c", "all", "sp", (58, 24)), ("Location selective in delay, before", "d", "pre", "sp", (43, 4)),
         ("Location selective in delay, after all tasks", "d", "all", "sp", (44, 11)), ("Shape selective in delay, before", "d", "pre", "fe", (27, 9)),
         ("Shape selective in delay, after all tasks", "d", "all", "fe", (17, 10))]
INK, MUTED = "#1f1f1f", "#6b6b6b"
fig, axes = plt.subplots(1, 2, figsize=(11, 4.6), sharey=True)
table = []
for i, (ax, area) in enumerate(zip(axes, AREAS)):
    for y, (label, e, stage, s, paper) in enumerate(ITEMS):
        v = [pct(*(resp(c, stage, area, e) if s is None else sel(c, stage, area, e, s))) for c in (pfc3.MAIN, pfc3.MAIN | dict(resp="list"))]
        table.append((area, label, paper[i], *v))
        ax.plot([min(paper[i], *v), max(paper[i], *v)], [y, y], color="#d9d9d9", lw=2, zorder=1)
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +2000 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2547d00e-b2a2-4adc-a33b-c7591a953d9a/tool-results/bhbgis2ui.txt | sed -n '/^##### 117/,$p' | grep -v '^$' | sed -n '1,60p' | cut -c1-900
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
sed -n '/^##### 125$/,/^##### 146$/p;/^##### 170$/,$p' $TMPDIR/md.txt | head -c 28000
```

```
##### 125
**Result: reproduced.** This outcome depends on the reading. All parts of the criterion hold under 7
of 96 combinations, all with the four monkeys before training and the rise in percentage points, for
example (resp-any, stable-cut) 5.4 dorsal and 7.5 ventral for the stimulus and 5.8 and 11.5 points
for the delay. Under the main reading, with the same monkeys, the dorsal share of visual responses
does not rise (-0.7 points), and none of the 48 combinations with the same monkeys meets the
criterion even in part. The named readings therefore support the claim weakly. With the data set's
own list of responsive neurons as the selection (a variant, not deciding), it holds under all 32
combinations (rises of 3.4, 11.5, 16.4 and 19.3 points with the same monkeys).

##### 126
### Percentages against the paper

The paper's values are those in the claims file.

##### 128
### How far the outcomes depend on the choices

##### 130
The columns are the claims as judged; the data set's own lists as the responsive neurons; blocks of twice the size in
[... 323 more lines not kept]
```

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2547d00e-b2a2-4adc-a33b-c7591a953d9a/tool-results/b87imi6pj.txt; sed -n '35,175p' $f | cut -c1-260
```

```
print("Mean absolute difference from the paper (percentage points): main reading", round((table["main reading"] - table.paper).abs().mean(), 1), "; own lists", round((table["own lists"] - table.paper).abs().mean(), 1))

--- out
<Figure size 1100x460 with 2 Axes>
--- out
   area                                     quantity  paper  main reading  own lists
 dorsal                               Visual, before     37          46.7       37.4
 dorsal                      Visual, after all tasks     47          52.1       45.9
 dorsal                                Delay, before     22          47.0       22.3
 dorsal                   Location selective, before     70          51.3       66.0
 dorsal          Location selective, after all tasks     58          49.8       54.5
 dorsal          Location selective in delay, before     43          27.4       39.7
 dorsal Location selective in delay, after all tasks     44          38.3       45.1
 dorsal             Shape selective in delay, before     27          16.0       23.0
 dorsal    Shape selective in delay, after all tasks     17          15.3       17.3
ventral                               Visual, before      9          23.0        9.5
ventral                      Visual, after all tasks     22          30.5       21.6
ventral                                Delay, before     14          43.6       13.8
ventral                   Location selective, before     25          13.5       25.6
ventral          Location selective, after all tasks     24          16.9       22.9
[... 121 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 218,277p claims/meyer-2011.yaml; sed -n 1,78p claims/meyer-2011.yaml; python $TMPDIR/show.py 37 132 32 88| head -c 14000
```

```
- id: shape-si-pre-spatially-selective
  statement: Before training, among spatially selective neurons whose feature set was shown inside the
    receptive field, shape selectivity is higher in ventral than in dorsal prefrontal cortex, with a
    25% difference between the mean indices.
  source: Results, Pretraining results, Visual responses, paragraph 4
  quote: we relied on responses obtained from stimulus presentations in the receptive field at locations
    where firing rates with ... of the maximum response were obtained during presentation of the
    spatial set. This analysis confirmed that shape selectivity was significantly higher for ventral
    than for dorsal prefrontal neurons before training
  statistics:
  - test: t test
    p: 0.05
    p_relation: "<"
  depends_on:
  - fig3a-visual-incidence-pre
  - spatial-incidence-pre
  - fig5a-shape-si-pre
  expected:
  - quantity: difference in mean shape SI between ventral and dorsal, spatially selective neurons
    value: 25
[... 380 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "'findings'\|\"findings\"" -r schemas schema tools 2>/dev/null | head -20; ls tools schemas schema 2>/dev/null | head -60; grep -rn "critical" tools/*.py | head -20; grep -ln "severity: critical" attempts/*.yaml | head
```

```
schemas/record.schema.json:8:               "attempt", "outcomes", "claims", "findings", "files"],
schemas/record.schema.json:120:    "findings": {
schemas/attempt.schema.json:466:          "findings": {
schemas/attempt.schema.json:509:    "findings": {
schemas/attempt.schema.json:604:        "findings"
schemas/attempt.schema.json:623:        "findings": {
schemas/attempt.schema.json:770:        "findings"
schemas/attempt.schema.json:782:        "findings": {
tools/conversion_issue.py:42:    findings = record.get("findings") or []
tools/entry.py:291:                n_then, n_now = len(earlier.get("findings") or []), len(attempt.get("findings") or [])
tools/entry.py:292:                numbers = [f.get("finding") for f in rec.get("findings") or []]
tools/entry.py:296:                for f in rec.get("findings") or []:
tools/entry.py:309:            kinds = {f.get("kind") for f in attempt.get("findings") or []}
tools/entry.py:355:        for n, f in enumerate(attempt.get("findings") or [], 1):
tools/entry.py:408:        for item in (attempt.get("findings_review") or {}).get("findings") or []:
tools/entry.py:409:            number, its = item["finding"], attempt.get("findings") or []
tools/entry.py:418:            for item in rnd.get("findings") or []:
tools/entry.py:419:                if item["finding"] > len(attempt.get("findings") or []):
tools/entry.py:421:                                        f"has {len(attempt.get('findings') or [])} findings")
tools/api_schemas/common.schema.json:1145:        "findings": {
[... 77 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json,re
nb=json.load(open('executed/meyer-2011/reproduce_meyer_2011.ipynb'))
o=''.join(''.join(x.get('text','')) for x in nb['cells'][132]['outputs'])
for k in ['shape-si-pre-spatially-selective','shape-si-pre-fovea','delay-spatial-si-pre','fig3a-delay-incidence-pre','fig9-selective-proportions-decline','fig8-delay-rate-post']:
    b=o.split('\n'+k+' (')[1].split('\n\n')[0].split('\n')
    i=b[1].split().index('status')
    mx=max(l.split()[i] for l in b[2:] if l)
    print(k); print(b[1]); print('\n'.join(l for l in b[2:] if l and l.split()[i]==mx))
E
sed -n 372,386p claims/meyer-2011.yaml; sed -n 795,812p claims/meyer-2011.yaml; sed -n 321,336p claims/meyer-2011.yaml; python $TMPDIR/show.py 88 32 | grep -v '^$' | tail -90 | cut -c1-1500
```

```
shape-si-pre-spatially-selective
resp stab count base test relative status dorsal ventral n_dorsal n_ventral diff_pct p
any cut all set student dorsal 1 0.391 0.601 103 3 53.9 0.0402
any cut all set student ventral 1 0.391 0.601 103 3 35 0.0402
any cut all set student mean 1 0.391 0.601 103 3 42.4 0.0402
any cut both set student dorsal 1 0.391 0.601 103 3 53.9 0.0402
any cut both set student ventral 1 0.391 0.601 103 3 35 0.0402
any cut both set student mean 1 0.391 0.601 103 3 42.4 0.0402
any all all set student dorsal 1 0.384 0.665 108 2 73.2 0.0188
any all all set student ventral 1 0.384 0.665 108 2 42.3 0.0188
any all all set student mean 1 0.384 0.665 108 2 53.6 0.0188
any all both set student dorsal 1 0.384 0.665 108 2 73.2 0.0188
any all both set student ventral 1 0.384 0.665 108 2 42.3 0.0188
any all both set student mean 1 0.384 0.665 108 2 53.6 0.0188
best all all set student dorsal 1 0.387 0.665 96 2 71.8 0.0207
best all all set student ventral 1 0.387 0.665 96 2 41.8 0.0207
best all all set student mean 1 0.387 0.665 96 2 52.9 0.0207
best all both set student dorsal 1 0.387 0.665 96 2 71.8 0.0207
best all both set student ventral 1 0.387 0.665 96 2 41.8 0.0207
best all both set student mean 1 0.387 0.665 96 2 52.9 0.0207
[... 252 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/^##### 118/,/^##### 125/p' $TMPDIR/nb.txt | grep -A14 "markdown\|Result" | head -70; git status --short; git diff HEAD --stat
```

```
##### 119 markdown 
**Result: partially reproduced.** The share selective for both does not change, 4.3% (14 of 328)
before and 5.1% (26 of 505) after training, chi-square p = 0.56, but both values are below 7% by
more than the tolerance. With the data set's own list of responsive neurons as the selection (a
variant, not deciding), the shares are 7.0% (9 of 129) and 7.6% (26 of 344), p = 0.83, both
matching. With the four monkeys before training, some readings give an increase with p down to
0.030. The shortfall reflects a responsiveness test that the paper does not specify more than a
conflict with the data.

##### 120 markdown 
### shape-no-region-difference-trained

At the trained stages, neither the percentage of shape-selective neurons nor the shape selectivity index differs significantly between dorsal and ventral prefrontal cortex.

> the percentages of selective neurons and SI values at other training intervals were not found to be significantly different between the two areas

(Discussion, Dorsal versus ventral differences, paragraph 2; Figures 5B and 9)

##### 121 code ['claim:shape-no-region-difference-trained']
def fn(c):
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; python - <<'E'
import yaml
s=open('attempts/meyer-2011-01.yaml').read(); d=yaml.safe_load(s)
for w in (98,99,100,101,102,103,104,105):
    for ind in (None,):
        t=yaml.safe_dump(d,width=w,sort_keys=False,allow_unicode=True)
        a,b=s.split('\n'),t.split('\n'); print(w,t==s,len(a),len(b),sum(x!=y for x,y in zip(a,b)))
E
ls -d executed/meyer-2011/.venv/bin/python
cat > $TMPDIR/chk.py <<'E'
import sys; sys.path.insert(0,'entries/meyer-2011')
import pfc3, numpy as np, pandas as pd, io
if __name__=="__main__":
    listed,lists=pfc3.load_summary(); trials,empty=pfc3.load_trials(); listed=pfc3.add_feature_files(listed,trials)
    pre=listed[(listed.stage=="pre")&(listed.area=="dorsal")&listed.Neuron.isin(lists["CUE"])].drop_duplicates("neuron")
    print(len(pre), pre[pre.session=="SCR001"][["neuron","key","area"]])
    trials.to_pickle(sys.argv[1]+"/t.pkl"); listed.to_pickle(sys.argv[1]+"/l.pkl")
    h=trials.dropna(subset=["hash"]); size=h.groupby("key",observed=True).size()
    s=h.merge(h,on="hash",suffixes=("","_2")); s=s[s.key.astype(str)<s.key_2.astype(str)]
    print("same trialnum share",(s.trialnum==s.trialnum_2).mean())
    g=s.groupby([s.key.astype(str),s.key_2.astype(str)]).size(); p=pd.DataFrame(dict(same=g.to_numpy()),index=g.index).reset_index()
    p["a"]=p.key.map(size).astype(float);p["b"]=p.key_2.map(size).astype(float)
    p["share"]=p.same/np.minimum(p.a,p.b); p["share_max"]=p.same/np.maximum(p.a,p.b)
    t=p[(p.share>.9)&(p.same>=5)]
    print(len(t),t[["same","share","share_max"]].describe().round(3))
    print("all",(t.share==1).sum(),(t.share_max==1).sum(),"cross-session",(t.key.str[:8]!=t.key_2.str[:8]).sum())
    print(p.share.pipe(lambda x:np.histogram(x,bins=[0,.1,.3,.5,.7,.9,.99,1.01])))
    print(t.sort_values("share").head(12).to_string())
    print(pfc3.chi2(.305147*340,340,.203704*130,130), pfc3.chi2(83,272,11,54))
    n=t[["key","key_2"]].stack().str[:6]+"_"+t[["key","key_2"]].stack().str.split("_").str[2]
    print("neuron numbers",n.nunique(), "files", t[["key","key_2"]].stack().nunique())
    un=set(listed.key); print("files unlisted among pairs", sum(k not in un for k in set(t.key)|set(t.key_2)))
E
executed/meyer-2011/.venv/bin/python $TMPDIR/chk.py $TMPDIR
```

```
Tue Dec 22 08:17:20 UTC 2026
98 False 1406 1418 1296
99 False 1406 1410 1226
100 True 1406 1406 0
101 False 1406 1402 1223
102 False 1406 1396 1330
103 False 1406 1393 1333
104 False 1406 1387 1342
105 False 1406 1382 1326
executed/meyer-2011/.venv/bin/python
287      neuron         key    area
0  SCR001_1  SCR001_1_1  dorsal
same trialnum share 1.0
186           same  share  share_max
count  186.000  186.0    186.000
mean   111.097    1.0      0.995
std     38.394    0.0      0.032
min      7.000    1.0      0.747
25%     96.000    1.0      1.000
50%    109.000    1.0      1.000
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 170,205p tools/build_site.py; sed -n 405,440p tools/entry.py; sed -n 395,508p schemas/attempt.schema.json; python - <<'E'
import yaml,glob
for f in glob.glob('attempts/*.yaml'):
    d=yaml.load(open(f),Loader=yaml.CSafeLoader)
    for r in d.get('verifications') or []:
        for x in r.get('findings') or []:
            if not x['agrees'] and x.get('severity')=='critical': print(f,{k:str(v)[:400] for k,v in x.items()},d['findings'][x['finding']-1].get('severity'))
import json
s=open('entries/meyer-2011/reproduce_meyer_2011.ipynb').read(); nb=json.loads(s)
for a in (True,False):
    print(json.dumps(nb,indent=1,ensure_ascii=a)+'\n'==s, json.dumps(nb,indent=1,ensure_ascii=a)==s)
E
```

```
"format_error": "File format error",
    "code_mismatch": "Published code disagrees",
    "paper_inconsistency": "Paper inconsistent",
    "other": "Other",
}
# What a finding is about when its record does not say (schemas/attempt.schema.json, `about`): the paper for these
# kinds, the data for the others. A finding about the data belongs to its dataset, one about the paper to the paper.
ABOUT_PAPER = {"methods_unavailable", "code_mismatch", "paper_inconsistency"}
STATUS = {"attempted": "Attempted", "pilot": "In the pilot", "open": "Not yet attempted",
          "no_match": "No matching paper"}
VERIFICATION_TIER = {"agent": "agent_verified", "person": "human_verified",
                     "paper_author": "author_endorsed"}
CAUTION = "A failure to reproduce is not a finding that the paper is wrong."


def finding_severity(record: dict, finding: dict, n: int) -> dict:
    """How severe finding `n` of an attempt record is, and whether it is one to present as a problem that changes
    results (docs/protocol.md, the attempt record): rated `critical`, and checked against the notebook's outputs by
    someone other than the attempt's author. The rating is the attempt's own (from pilot-18), checked by the verifier
    in round 2; or, for an earlier attempt, the one a later review gave it (`findings_review` in the record), checked
[... 185 more lines not kept]
```

**Agent**

Precedent is clear: record `agrees: false` with the verifier's severity and raise the rating. Now I'm editing the notebook.

**Agent calls Bash**

```bash
cat > $TMPDIR/ed.py <<'E'
import json,textwrap
P='entries/meyer-2011/reproduce_meyer_2011.ipynb'
nb=json.load(open(P)); C=nb['cells']
get=lambda i:''.join(C[i]['source'])
def put(i,s): C[i]['source']=s.splitlines(keepends=True)
def sub(i,*prs,wrap=False):
    s=get(i)
    if wrap: s=' '.join(s.split())
    for a,b in prs:
        assert s.count(a)==1,(i,a,s.count(a)); s=s.replace(a,b)
    if wrap: s=textwrap.fill(s,100,break_long_words=False,break_on_hyphens=False)
    put(i,s)
R=lambda i,*p: sub(i,*p,wrap=True)
# code: outputs asked for
put(11,get(11)+'''
listed_before = listed[(listed.stage == "pre") & (listed.area == "dorsal") & listed.Neuron.isin(lists["CUE"])].drop_duplicates("neuron")
print(f"\\nDorsal neurons before training in the list CUE: {len(listed_before)} in the sheets; not in the table above, as they cannot be measured:",
      listed_before[~listed_before.neuron.isin(t0.index)].neuron.tolist())''')
sub(12,("as one belongs to session SCR001","as one, SCR001_1, belongs to the session without a fixation period"))
s=get(22)
put(22,s+'''
print("Pairs identical in every trial with at least three spikes of the shorter file:", int((twice.share == 1).sum()),
      "; largest share among all other pairs of files that have any trial in common:", round(pairs.share.drop(twice.index).max(), 2))
notes = pd.read_excel(io.BytesIO(pfc3.fetch("SummaryDatabase.xlsx")), sheet_name="Notes", header=None).stack().dropna().astype(str)
print("Sheet Notes on duplicates:", notes[notes.str.contains("uplicate")].str.strip().tolist())''')
put(23,'''The sheets never list both files of a pair (their notes say "Duplicates Removed"), so the analysis below is
not affected. For 156 pairs neither file is in the sheets, and nothing in the files marks them. Someone who takes
all files counts these units twice.''')
put(49,get(49)+'''
r, o = fn(pfc3.MAIN), fn(pfc3.MAIN | dict(resp="list"))
n = (r["of_dorsal"], r["of_ventral"])
print(f"\\nThe shares found with the data set's own lists ({o['dorsal']:.1f} and {o['ventral']:.1f}%), had they come from the numbers of neurons of the main reading {n}: "
      f"p = {chi2(o['dorsal'] / 100 * n[0], n[0], o['ventral'] / 100 * n[1], n[1]):.3f}")''')
put(115,get(115)+'''
own = pfc3.run_grid(B | DELAY | dict(resp=["list"]), fn)
print("\\nThe data set's own list under every combination:")
print(own.to_string(index=False, float_format=lambda v: f"{v:.3g}"))''')
put(129,get(129)+'''

rows = []
for claim, g in results.items():
    if g.status.iloc[0] < g.status.max():
        rows.append((claim, pfc3.NAMES[g.status.max()], int((g.status == g.status.max()).sum()), len(g), 100 * (g.status == g.status.max()).mean(), pfc3.NAMES[g.status.iloc[0]]))
weak = pd.DataFrame(rows, columns=["claim", "outcome", "combinations", "of", "%", "main reading"]).sort_values(["outcome", "%"], ascending=[False, True], kind="stable")
print("\\nOutcomes that the main reading does not give, from the smallest share of combinations up:")
print(weak.round(1).to_string(index=False))
print("\\nTests used in the combinations that give shape-si-pre-spatially-selective its outcome:")
g = results["shape-si-pre-spatially-selective"]
print(g[g.status == g.status.max()].groupby(["resp", "stab", "base", "test"]).agg(combinations=("p", "size"), n_ventral=("n_ventral", "first"), diff_min=("diff_pct", "min"), diff_max=("diff_pct", "max"), p=("p", "first")).round(3).to_string())
w = g[g.test == "welch"]
print(f"Welch, smallest p over its {len(w)} combinations: {w.p.min():.3f}")''')
# conclusions
R(44,("66.0 and 25.6% match.","66.0 and 25.6% match, as do 8 of 16 combinations."))
R(50,("Neurons selected by chance dilute the ventral share. The disagreement therefore comes from which neurons count as responsive, and is not evidence against the paper's result on its own selection.",
 "Neurons selected by chance dilute the ventral share. The disagreement therefore comes at least in part from which neurons count as responsive. It may not do so entirely. The shares still differ with the lists, and p is higher partly because the lists hold fewer neurons (272 and 54, against 340 and 130). The same shares in as many neurons as the main reading has would give p = 0.028."))
R(53,("**Result: reproduced.** ","**Result: reproduced.** This outcome depends on the reading. "),("(p = 0.0011) match, and","(p = 0.0011) match, as do 12 of 16 combinations, and"))
R(56,("under 18 of 144 (for example","under 18 of 144, all with Student's test and none with Welch's (for example"),("p = 0.040), but","p = 0.040, a difference of 53.9% of the dorsal mean), but"))
R(59,("a difference of 15 to 18% where","a difference of 15 to 18% (18.2% of the dorsal mean) where"))
R(74,("The main reading gives 0.524","The first combination that is significant (resp-any, all trials, base-set, either delay) gives 0.506 and 0.456 (p = 0.016), and resp-pooled with all trials, base-either and the first delay 0.491 and 0.431 (p = 0.017). The main reading gives 0.524"))
R(80,("**Result: reproduced.** ","**Result: reproduced.** This outcome depends on the reading. "))
R(89,("close to Figure 9 except for shape in ventral cortex before training.","close to Figure 9 except in ventral cortex before training, where the shares for shape (28.6%, about 37% in the figure) and for both (8.7%, about 13%) are lower than the figure's."))
R(92,("**Result: reproduced.** ","**Result: reproduced.** This outcome depends on the reading. "),("54.5 and 22.9% match.","54.5 and 22.9% match, as do 12 of 16 combinations."))
R(107,("(p below 1e-08), as in the paper.","(p below 1e-08), as in the paper, and 8 of 16 combinations match."))
R(113,("match all four (p = 3.1e-08).","match all four (p = 3.1e-08), as do 16 of 32 combinations."))
R(116,("**Result: reproduced.** ","**Result: reproduced.** This outcome depends on the reading. "),("16.5 and 10.9% match with p = 0.16.","16.5 and 10.9% match with p = 0.16 when all trials are kept, and 4 of 16 combinations match in all. With stable-cut the lists give 17.3 and 11.8%, where the ventral share is above the tolerance."))
sub(130,("fig8-delay-rate-post (18 of 96) and","fig8-delay-rate-post (18 of 96) and") ) if False else None
s=get(130)
a=s.index("The selection of responsive neurons matters most.")
put(130,s[:a]+'''The selection of responsive neurons matters most. With the authors' own lists seven claims would be reproduced that are
partially or not reproduced here (fig3a-visual-incidence-pre, shape-incidence-no-difference-pre, fig3a-delay-incidence-pre,
delay-spatial-si-pre, delay-incidence-post, delay-spatial-selectivity-post and delay-both-selective-pre-post), and two would
not be reproduced (fig5a-spatial-si-pre and shape-si-pre-spatially-selective). The lists are not a reading the claims file
names, so they do not decide. They show that those shortfalls reflect a test the paper does not specify more than a
conflict with the data. For shape-incidence-no-difference-pre this holds only in part, since the lists also hold fewer neurons.

Nine of the 17 reproduced outcomes are not reproduced under the main reading, and depend on the reading. From the smallest
share of matching combinations up they are recruitment-ventral-delay (7 of 96), spatial-incidence-pre and
fig5a-spatial-si-pre (4 of 48 each), spatial-incidence-post (6 of 48), delay-shape-incidence-post (8 of 48),
fig8-delay-rate-post (18 of 96), fig3c-visual-incidence-post (3 of 12), fig9-selective-proportions-decline (14 of 48) and
fig5a-shape-si-pre (23 of 48). Four partially reproduced outcomes are not given by the main reading either. The rule that
one matching combination is enough is the claims file's, and makes no allowance for the number tried. The outcome of
shape-si-pre-spatially-selective also depends on Student's test: no combination with Welch's test is significant.''')
R(172,("None is within tolerance, so the paper's values are not of that kind, and the claim rests on the reading that cannot be tested.","None is within tolerance, so the paper's values are probably not of that kind. This is an approximation, so it does not settle the second reading, and the first cannot be tested."))
s=get(185)
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r('''reproduced here would be reproduced. Those shortfalls, the one "not reproduced" among them, reflect a test
the paper does not specify more than a conflict with the data. Two claims''','''reproduced here would be reproduced. Those shortfalls reflect a test the paper does not specify more than a
conflict with the data. For the one "not reproduced" among them, shape-incidence-no-difference-pre, this holds
only in part: the shares still differ with the lists, which hold fewer neurons. Two claims''')
r('''The table gives that number. The outcomes
of spatial-incidence-pre, fig5a-spatial-si-pre, fig8-delay-rate-post, recruitment-ventral-delay and
fig9-selective-proportions-decline are the weakest in this sense.''','''The table gives that number.
Nine of the 17 reproduced outcomes are not reproduced under the main reading. The share of combinations that
match is smallest for recruitment-ventral-delay (7%), spatial-incidence-pre and fig5a-spatial-si-pre (8% each),
spatial-incidence-post (12%), delay-shape-incidence-post (17%) and fig8-delay-rate-post (19%), then
fig3c-visual-incidence-post (25%), fig9-selective-proportions-decline (29%) and fig5a-shape-si-pre (48%).
Under the main reading fig5a-spatial-si-pre, delay-shape-incidence-post and recruitment-ventral-delay are not
reproduced, and the other six are partially reproduced.''')
put(185,s)
open(P,'w').write(json.dumps(nb,indent=1)+'\n')
E
python $TMPDIR/ed.py && git diff --stat && date -u && time python tools/entry.py all entries/meyer-2011 2>&1 | tail -25
```

```
entries/meyer-2011/reproduce_meyer_2011.ipynb | 175 ++++++++++++++++----------
 1 file changed, 109 insertions(+), 66 deletions(-)
Tue Dec 22 08:18:48 UTC 2026
Installed kernelspec registry-meyer-2011 in executed/meyer-2011/.venv/share/jupyter/kernels/registry-meyer-2011
0 error(s)
pass  reproduce_meyer_2011.ipynb  (109 s)

real	2m5.584s
user	4m43.158s
sys	0m11.186s
```

**Agent**

The re-run passed. Checking the new outputs, and comparing every existing output with the run the verifier saw.

**Agent calls Bash**

```bash
cat > $TMPDIR/cmp.py <<'E'
import json,subprocess,re
new=json.load(open('executed/meyer-2011/reproduce_meyer_2011.ipynb'))['cells']
txt=open(__import__('os').environ['TMPDIR']+'/nb.txt').read()
old={int(m[1]):m[2] for m in re.finditer(r'\n##### (\d+) [^\n]*\n(.*?)(?=\n##### \d+ |\Z)',txt,re.S)}
for i,c in enumerate(new):
    if c['cell_type']!='code': continue
    t=''.join(''.join(o.get('text',o.get('data',{}).get('text/plain',''))) for o in c['outputs'])
    seen=set(old[i].split('\n')); d=[l for l in t.split('\n') if l and l not in seen]
    if d: print('#####',i); print('\n'.join(d)[:5000])
E
python $TMPDIR/cmp.py
```

```
##### 1
loaded 7931 files with trials from CRCNS pfc-3 in 34 s
measured 4622 listed files in 47 s
##### 11
Dorsal neurons before training in the list CUE: 287 in the sheets; not in the table above, as they cannot be measured: ['SCR001_1']
##### 22
Pairs identical in every trial with at least three spikes of the shorter file: 186 ; largest share among all other pairs of files that have any trial in common: 0.34
Sheet Notes on duplicates: ['Duplicates Removed']
##### 49
The shares found with the data set's own lists (30.5 and 20.4%), had they come from the numbers of neurons of the main reading (340, 130): p = 0.028
##### 115
The data set's own list under every combination:
resp stab count   base  delay  status  dorsal  ventral  n_dorsal  of_dorsal  n_ventral  of_ventral     p
list  cut   all either  first       1    17.3     11.8        41        237         14         119 0.173
list  cut   all either either       0    17.3     11.8        41        237         14         119 0.173
list  cut   all    set  first       0    17.3     11.8        41        237         14         119 0.173
list  cut   all    set either       0    17.3     11.8        41        237         14         119 0.173
list  cut  both either  first       0    16.7       12        38        227         14         117 0.242
list  cut  both either either       0    16.7       12        38        227         14         117 0.242
list  cut  both    set  first       0    16.7       12        38        227         14         117 0.242
[... 34 more lines not kept]
```

**Agent**

Only the added lines are new; every earlier number is identical. Now the attempt record and README, after two small wording fixes.

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import json,subprocess,yaml,textwrap
P='entries/meyer-2011/reproduce_meyer_2011.ipynb'
nb=json.load(open(P)); C=nb['cells']; g=lambda c:' '.join(''.join(c['source']).split())
def sub(i,a,b,wrap):
    s=g(C[i]) if wrap else ''.join(C[i]['source']); assert s.count(a)==1,(i,a); s=s.replace(a,b)
    if wrap: s=textwrap.fill(s,100,break_long_words=False,break_on_hyphens=False)
    C[i]['source']=s.splitlines(keepends=True)
sub(116,"when all trials are kept, and 4 of 16","when all trials are kept and all neurons counted, and 4 of 16",True)
sub(185,"spatial-incidence-post (12%)","spatial-incidence-post (12.5%)",False)
open(P,'w').write(json.dumps(nb,indent=1)+'\n')
old=json.loads(subprocess.check_output(['git','show','HEAD:'+P]))['cells']
A='attempts/meyer-2011-01.yaml'; d=yaml.safe_load(open(A)); O={o['claim']:o for o in d['outcomes']}
claim=None
strip=lambda s:s.split('.** ',1)[1]
for a,b in zip(old,C):
    t=''.join(b['source'])
    if b['cell_type']=='markdown' and t.startswith('### '): claim=t.split('\n')[0][4:]
    if t.startswith('**Result') and g(a)!=g(b):
        n=' '.join(O[claim]['notes'].split()); assert n.startswith(strip(g(a))),(claim,n[:80])
        O[claim]['notes']=n.replace(strip(g(a)),strip(g(b)),1); print('notes',claim)
def dev(c,a,b):
    L=O[c]['deviations']; k=[i for i,x in enumerate(L) if a in x]; assert len(k)==1,(c,k); L[k[0]]=L[k[0]].replace(a,b)
O['fig3a-delay-incidence-pre']['measured']=[33.1,24.7]
dev('fig3a-delay-incidence-pre','(resp-best, first delay)','(resp-best, stable-cut, count-all, first delay)')
O['delay-spatial-si-pre']['measured']=[0.506,0.456]
dev('delay-spatial-si-pre','(for example resp-pooled, base-either, first delay)','(resp-any, stable-all, count-all, base-set, either delay, Student), the first in the order of the readings. Others that match use the first delay, for example resp-pooled, stable-all, base-either')
O['shape-si-pre-spatially-selective']['measured']=53.9
dev('shape-si-pre-spatially-selective','(resp-any, base-set)',"(resp-any, stable-cut, base-set, Student's test, the difference as a share of the dorsal mean). The matching readings are resp-any with base-set (12) and resp-best with stable-all and base-set (6), all with Student's test. With Welch's test none is significant (p at least 0.083), and with 2 or 3 ventral neurons the assumption of equal variances matters")
O['shape-si-pre-fovea']['measured']=18.2
dev('shape-si-pre-fovea','(resp-any, stable-all, base-either)','(resp-any, stable-all, base-either, the difference as a share of the dorsal mean)')
f=d['findings'][3]; assert f['output']=='finding-duplicate-units'
f['severity']='critical'
f['statement']=("186 pairs of files in 23 sessions hold the same unit under two neuron numbers. In every pair the spike times are identical in every trial "
 "with at least three spikes of the shorter file. Nothing in the files marks them. SummaryDatabase.xlsx never lists both files of a pair, and its notes say "
 "duplicates were removed, but it does not name them, and for 156 pairs it lists neither file. An analysis of all files counts these units twice without "
 "warning. An analysis restricted to the neurons in the sheets does not.")
# round 2
AG="I agree with all 52 outcomes. "
H="Holds without an assumption"; M="Holds under the main reading too"; N="Holds only under readings other than the main one"
rs={}
def put(ids,reason,resp="No change."):
    for c in ids: rs[c]=[reason,resp]
put(['integrative-neurons-all-monkeys'],H+" (cell 64)."); put(['fig4-example-neuron'],H+" (cell 61)."); put(['fig5c-shape-si-no-difference-post'],H+" (cell 103).")
for c,n in dict([('fig8-stimulus-rate-post','83/96'),('fig8-baseline-erodes-contrast','96/192'),('fig9a-both-selective-dorsal-decrease','19/24'),('fig5c-si-decrease-post','79/96'),('fig5c-spatial-si-region-post','36/48')]).items(): put([c],f"{M} ({n}).")
Y="No change to the outcome. "
lab=Y+"The conclusion now says that the outcome depends on the reading. The summary and the README now name all nine reproduced outcomes that fail under the main reading, in order of the share of combinations that match, which a cell prints."
lab0=Y+"The summary and the README now name all nine reproduced outcomes that fail under the main reading, in order of the share of combinations that match, which a cell prints."
for c,n in [('spatial-incidence-pre','4/48'),('fig5a-spatial-si-pre','4/48'),('fig5a-shape-si-pre','23/48'),('fig3c-visual-incidence-post','3/12'),('fig9-selective-proportions-decline','14/48'),('spatial-incidence-post','6/48'),('fig8-delay-rate-post','18/96'),('delay-shape-incidence-post','8/48'),('recruitment-ventral-delay','7/96')]:
    put([c],f"{N} ({n}).",lab if c in ('fig5a-shape-si-pre','fig3c-visual-incidence-post','spatial-incidence-post','delay-shape-incidence-post') else lab0)
rs['fig5a-spatial-si-pre'][0]+=" The README omits that this claim would no longer be met with the data set's own lists (cell 129)."
rs['fig5a-spatial-si-pre'][1]+=" The README now says that two claims would no longer be met with the lists."
rs['spatial-incidence-post'][0]+=" 6/48 (12.5%) is weaker than fig8-delay-rate-post (19%) and fig9-selective-proportions-decline (29%), which the Summary listed among the weakest."
rs['fig3c-visual-incidence-post'][0]+=" 25% is weaker than fig9-selective-proportions-decline (29%), which the Summary listed among the weakest."
rs['fig9-selective-proportions-decline'][0]+=' "close to Figure 9 except for shape in ventral cortex before training" is not supported as written. The own lists give 8.7% for ventral "both" before training, against about 13% in the figure. That is a larger relative gap than for shape (28.6 against 37%).'
rs['fig9-selective-proportions-decline'][1]+=" The conclusion now names both ventral shares, shape and both, as lower than the figure's before training."
rs['delay-shape-incidence-post'][0]+=' It is also "not reproduced" under the main reading, and is weaker than two of the outcomes the Summary listed as weakest. That 16.5 and 10.9% match with the data set\'s own list is true for 4 of 16 combinations only, and the row shown keeps all trials. Under stable-cut the own lists give 17.3 and 11.8% (cell 127), which do not match. The sentence should say so.'
rs['delay-shape-incidence-post'][1]+=" The conclusion now says that the lists match in 4 of 16 combinations and gives the values under stable-cut, and the section prints the lists' result under every combination. Conclusions of other claims that match the lists in only part of the combinations now give the count too."
put(['fig3a-visual-incidence-pre','delay-spatial-incidence-pre','delay-shape-incidence-pre','delay-incidence-post','delay-spatial-selectivity-post','delay-both-selective-pre-post'],AG+"Partially reproduced.")
rs['fig3a-visual-incidence-pre'][0]=AG+"Partially reproduced. The false-positive rate (B3) is resolved: simulated in cell 13, resp-any selects 16 to 22% (stimulus)."
for c in ('delay-spatial-incidence-pre','delay-shape-incidence-pre'): rs[c][0]=AG+"Partially reproduced. count-both (B2) is resolved. No combination raises the four delay claims (cell 132)."
for c in ('delay-incidence-post','delay-spatial-selectivity-post'): rs[c][1]=Y+"The conclusion now gives the number of combinations that match with the data set's own lists."
ms="`measured` does not match the adopted reading. The values given are the main reading's, which does not meet the criterion: "
put(['fig3a-delay-incidence-pre'],AG+ms+"47.0, 43.6, where the value under the adopted reading is 33.1, 24.7.",Y+"`measured` is now 33.1 and 24.7, and the deviation names the full reading.")
put(['delay-spatial-si-pre'],AG+ms+"0.524, 0.492, where the value under the adopted reading is e.g. 0.491, 0.431 (pooled, all trials).",Y+"`measured` is now 0.506 and 0.456, the first matching combination in the order of the readings, as the protocol asks when several match. The deviation now names that combination as the adopted one, where it named resp-pooled as an example. The verifier's example is given in the conclusion.")
put(['shape-si-pre-spatially-selective'],AG+ms+"32.7, where the values under the adopted reading are 35 to 73. The claim leaves out part of its assumption. All 18 significant combinations use Student's test; none uses Welch (cell 132). With 2 or 3 ventral neurons this matters. The deviation names only \"resp-any, base-set\", and 6 of the 18 are resp-best.",Y+"`measured` is now 53.9, the first matching combination. The deviation and the conclusion now state the dependence on Student's test, and the deviation names the resp-best combinations. A new output lists the tests, neurons and differences of the 18 combinations and the smallest p with Welch's test (0.083).")
put(['shape-si-pre-fovea'],AG+ms+"14.6, where the values under the adopted reading are 15.4 to 18.2.",Y+"`measured` is now 18.2, the first matching combination, with the difference as a share of the dorsal mean.")
put(['shape-incidence-no-difference-pre'],'The main reading alone decides (p = 0.0014, cell 49). "The disagreement therefore comes from which neurons count as responsive" is too strong. The own lists still show 30.5 against 20.4%, and p = 0.13 rests partly on fewer neurons (272 and 54, against 340 and 130). By my calculation, the same shares with the main reading\'s counts give p of about 0.03. "At least in part" would be supported. The Summary\'s "the one \'not reproduced\' among them" needs the same caution.',Y+"The conclusion now says at least in part, with the reason, and the section prints the p value for the lists' shares in the main reading's numbers of neurons (0.028). The summary, the table of choices and the README carry the same caution.")
put(['shape-no-region-difference-trained'],"The assumption is the block size. That is reasonable, and the record says the outcome fails with double blocks (p = 0.036, cell 121). B1 is resolved. Now partially reproduced, with its own section (cells 120 to 122).")
B="All blocked claims are justified."
put([c for c,o in O.items() if o['outcome']=='blocked'],B)
rs['behavioral-performance']=[B+' "so the paper\'s values are not of that kind" is not supported as written. The second reading is only approximated from the last trial number, so "probably not" is what the output supports.',Y+"The conclusion now says probably not, and that the approximation does not settle the second reading."]
for c in ('fig10a-conjunction-spatial-contrast','fig10b-conjunction-shape-contrast'): rs[c][0]=B+" B10 is resolved. 260 of 265 files share a pattern, five are excluded, and the text says this is not proof (cells 20, 159)."
assert set(rs)==set(O) and len(rs)==52
d['verifications'].append(dict(date='2026-12-22',kind='agent',by=d['verifications'][0]['by'],
 reviewed=("Round 2. The full executed notebook with the conclusions and the summary, the helper module pfc3.py, the claims file and the attempt record. The verifier did not download the recordings or "
 "re-run the notebook, and recomputed the count and range statements for the grid claims it lists from the printed grid. It agreed with all 52 outcomes, found no wrong number in the conclusions and no misreading of the paper in the claims file. "
 "Cell numbers in its reasons are those of that notebook. Its report is transcripts/meyer-2011/verifier-2-report.md. In reply to its points that concern no single claim, cell 11 now prints that the listed "
 "neuron missing from the table is SCR001_1, and the README says that two claims would no longer be met with the data set's own lists. No outcome changed and none is proposed for change."),
 results=[dict(claim=c,agrees=True,outcome=O[c]['outcome'],reason=rs[c][0],response=rs[c][1]) for c in O],
 findings=[dict(finding=4,agrees=False,severity='critical',reason=("No finding is rated critical. I would rate one differently. Finding 4 (duplicate units, rated major): I would rate it critical. Cell 22 shows 186 pairs of files in 23 sessions with identical spike times in over 90% of trials. "
 "Neither file is in the sheets for 156 pairs, one is for 30, and both are for none. The note \"Duplicates Removed\" is printed in cell 32, not cell 22. One unit deposited as two is the definition's own example. Nothing identifies the 156 unlisted pairs, so an analysis of all files counts those units twice without warning. "
 "An analysis restricted to the sheets, like this one, is not affected."),
 response=("Severity changed from major to critical, the verifier's rating. The cell now also prints that all 186 pairs are identical in every trial with at least three spikes of the shorter file, that no other pair of files shares more than 34% of such trials, and the note on duplicates. The statement says so, and says that an analysis restricted to the sheets is not affected. "
 "The verifier reviewed it as a major finding, so its answer is recorded as given (agrees false)."))]))
open(A,'w').write(yaml.safe_dump(d,width=100,sort_keys=False,allow_unicode=True))
R='entries/meyer-2011/README.md'; s=open(R).read()
a=s.index("they are shown beside each claim"); b=s.index("Checks made on the data:")
s=s[:a]+"""they are shown beside each claim and do not decide outcomes. Seven claims that are partially or not
reproduced here would be reproduced with them, so those shortfalls reflect a test the paper does not specify
more than a conflict with the data. For the one that is not reproduced (shape-incidence-no-difference-pre) this
holds only in part, since the lists also hold fewer neurons. Two claims would no longer be met with the lists
(fig5a-spatial-si-pre and shape-si-pre-spatially-selective).

A claim counts as reproduced when one combination of readings matches. Nine of the 17 reproduced outcomes are not
reproduced under the main reading and depend on the reading. From the smallest share of matching combinations up
they are recruitment-ventral-delay (7 of 96), spatial-incidence-pre and fig5a-spatial-si-pre (4 of 48 each),
spatial-incidence-post (6 of 48), delay-shape-incidence-post (8 of 48), fig8-delay-rate-post (18 of 96),
fig3c-visual-incidence-post (3 of 12), fig9-selective-proportions-decline (14 of 48) and fig5a-shape-si-pre
(23 of 48). The notebook's summary gives the number for each claim.

"""+s[b:]
open(R,'w').write(s)
E
python $TMPDIR/rec.py && git diff --stat && git diff attempts | grep '^[-+]' | sed -n 1,150p; (time python tools/entry.py all entries/meyer-2011) 2>&1 | tail -12
```

```
notes spatial-incidence-pre
notes shape-incidence-no-difference-pre
notes fig5a-shape-si-pre
notes shape-si-pre-spatially-selective
notes shape-si-pre-fovea
notes delay-spatial-si-pre
notes fig3c-visual-incidence-post
notes fig9-selective-proportions-decline
notes spatial-incidence-post
notes delay-incidence-post
notes delay-spatial-selectivity-post
notes delay-shape-incidence-post
notes behavioral-performance
 attempts/meyer-2011-01.yaml                   | 538 ++++++++++++++++++++++----
 entries/meyer-2011/README.md                  |  14 +-
 entries/meyer-2011/reproduce_meyer_2011.ipynb | 175 +++++----
 3 files changed, 576 insertions(+), 151 deletions(-)
--- a/attempts/meyer-2011-01.yaml
+++ b/attempts/meyer-2011-01.yaml
-    not deciding), 66.0 and 25.6% match. Question for the paper''s authors: which test, on which stimuli
[... 154 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/fix.py <<'E'
import json,re,textwrap,yaml
P='entries/meyer-2011/reproduce_meyer_2011.ipynb'; nb=json.load(open(P)); n=0
f1=lambda s:re.sub(r'match( all four \(p = 3\.1e-08\)|), as do (\d+) of (\d+) combinations',r'match\1, and \2 of \3 combinations match in all',re.sub(r'\(p = 0\.0011\) match, as do 12 of 16 combinations, and Figure','(p = 0.0011) match, and 12 of 16 combinations match in all. Figure',s))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    if c['cell_type']=='markdown' and s.startswith('**Result'):
        a=' '.join(s.split()); b=f1(a)
        if a!=b: n+=1; c['source']=textwrap.fill(b,100,break_long_words=False,break_on_hyphens=False).splitlines(keepends=True)
    for a,b in (("Nine of the 17 reproduced outcomes are not reproduced under the main reading, and depend","Nine of the 17 reproduced outcomes do not hold under the main reading, and depend"),
                ("Nine of the 17 reproduced outcomes are not reproduced under the main reading. The","Nine of the 17 reproduced outcomes do not hold under the main reading. The")):
        if a in s: s=s.replace(a,b); c['source']=s.splitlines(keepends=True); n+=1
print(n); open(P,'w').write(json.dumps(nb,indent=1)+'\n')
A='attempts/meyer-2011-01.yaml'; d=yaml.safe_load(open(A)); m=0
C=[' '.join(''.join(c['source']).split()).split('.** ',1)[1] for c in nb['cells'] if ''.join(c['source']).startswith('**Result')]
for o in d['outcomes']:
    x=f1(o['notes']); m+=x!=o['notes']; o['notes']=x
    if o['outcome']!='blocked': assert any(x.startswith(t) for t in C),o['claim']
print(m)
open(A,'w').write(yaml.safe_dump(d,width=100,sort_keys=False,allow_unicode=True))
R='entries/meyer-2011/README.md'; s=open(R).read()
a="Nine of the 17 reproduced outcomes are not\nreproduced under the main reading and depend"; assert a in s
open(R,'w').write(s.replace(a,"Nine of the 17 reproduced outcomes do not\nhold under the main reading and depend"))
E
python $TMPDIR/fix.py; grep -nE "as do [0-9]|—|\brather\b" attempts/meyer-2011-01.yaml entries/meyer-2011/README.md entries/meyer-2011/*.ipynb | head
grep -c "do not hold under the main" entries/meyer-2011/*.ipynb
python tools/entry.py all entries/meyer-2011 2>&1 | tail -3; python $TMPDIR/cmp.py | sed -n '/##### 129/,$p' | head -8
python - <<'E'
import yaml,subprocess,collections
d=yaml.safe_load(open('attempts/meyer-2011-01.yaml')); o=yaml.safe_load(subprocess.check_output(['git','show','HEAD:attempts/meyer-2011-01.yaml']))
print([x['outcome'] for x in d['outcomes']]==[x['outcome'] for x in o['outcomes']], collections.Counter(x['outcome'] for x in d['outcomes']), len(d['verifications']), d['verifications'][0]==o['verifications'][0])
E
git status --short -uno; date -u
```

```
6
4
2
Installed kernelspec registry-meyer-2011 in executed/meyer-2011/.venv/share/jupyter/kernels/registry-meyer-2011
0 error(s)
pass  reproduce_meyer_2011.ipynb  (108 s)
##### 129
Outcomes that the main reading does not give, from the smallest share of combinations up:
                             claim              outcome  combinations  of    %         main reading
         recruitment-ventral-delay           reproduced             7  96  7.3       not reproduced
             spatial-incidence-pre           reproduced             4  48  8.3 partially reproduced
              fig5a-spatial-si-pre           reproduced             4  48  8.3       not reproduced
            spatial-incidence-post           reproduced             6  48 12.5 partially reproduced
        delay-shape-incidence-post           reproduced             8  48 16.7       not reproduced
True Counter({'blocked': 23, 'reproduced': 17, 'partially_reproduced': 11, 'not_reproduced': 1}) 2 True
 M attempts/meyer-2011-01.yaml
 M entries/meyer-2011/README.md
 M entries/meyer-2011/reproduce_meyer_2011.ipynb
Tue Dec 22 08:26:07 UTC 2026
```

**Agent**

The round-2 revision of `meyer-2011-01` is finished. The final `entry.py all` run passed with 0 errors, and nothing is committed.

## Outcomes
- **No outcome changed, and none is proposed for change.** The verifier agreed with all 52: 17 reproduced, 11 partially reproduced, 1 not reproduced and 23 blocked.
- **Earlier numbers:** every number from the version the verifier reviewed came out the same in the re-run.

## Corrected
- **`measured` values:** four outcomes gave the main reading's values, which do not meet the criterion. They now give the adopted reading's:

| Claim | Was | Now |
|---|---|---|
| `fig3a-delay-incidence-pre` | 47.0, 43.6 | 33.1, 24.7 |
| `delay-spatial-si-pre` | 0.524, 0.492 | 0.506, 0.456 |
| `shape-si-pre-spatially-selective` | 32.7 | 53.9 |
| `shape-si-pre-fovea` | 14.6 | 18.2 |

- **`delay-spatial-si-pre`:** I recorded the first matching combination, as the protocol asks, and not the verifier's example (0.491, 0.431). The notes give both. The adopted reading named in the deviation changed to match.
- **`shape-si-pre-spatially-selective`:** the record now says the outcome depends on Student's test.
- **Weakest outcomes:** the summary and README now list all nine reproduced outcomes that fail under the main reading, in the right order.
- **`shape-incidence-no-difference-pre`:** the conclusion now says the disagreement comes "at least in part" from which neurons count as responsive.
- **Other wording:** I also corrected the sentences the verifier quoted on Figure 9, delay shape selectivity, behavioural performance and session SCR001. The README now names the two claims that would fail with the authors' own neuron lists.
- **Finding 4 (duplicate units):** raised from major to `critical`, as the verifier rated it. All 186 pairs match in every trial that could be compared. The verifier reviewed it as major, so its answer is recorded as `agrees: false`, and the site will not present it as a checked critical finding.

## Added outputs
- The SCR001 neuron missing from the table.
- How exact the duplicate files are.
- The p value the verifier calculated (0.028).
- The authors' lists under every combination for `delay-shape-incidence-post`.
- The ranking of reading-dependent outcomes.
- The tests behind the 18 significant combinations of `shape-si-pre-spatially-selective`.

## Not done
- **No `questions/meyer-2011.yaml`:** the verifier found no place where the claims file misreads the paper.
- **Conjunction set layout:** still unproved, because the dataset does not label those sets. The two claims that need it stay blocked.

## End of run

30 turns, 10 minutes, $2.37 at API prices, result: success.
