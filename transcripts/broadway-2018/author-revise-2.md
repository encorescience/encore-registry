# broadway-2018 · author-revise-2 · run 52969588763

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/broadway-2018/verifier-2-report.md; ls -R entries/broadway-2018 | head -80; ls paper transcripts/broadway-2018 questions
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/664872c2-adbb-4ae0-87db-b6c59a9884d7/tool-results/bsab0ikkk.txt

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
Thu Dec 31 13:13:22 UTC 2026
# Verifier report, round 2: broadway-2018-01

Cell indices are 0-based positions in the re-executed notebook. My round-1 numbers referred to the stripped copy.

I did not re-run the notebook or download the data. I recomputed the K means, the three Ospan correlations with KΔ and KΔDD, and the within-group t tests from the per-person table in cell 19. They match cells 31, 79, 82, 85 and 91.

## 1. Outcomes and assumptions

**I agree with all 33 outcomes.** The attempt record has 24 reproduced, 3 partially reproduced, 6 not reproduced and 0 blocked, for the same 33 claims in the same order as the claims file.

- **Partially reproduced:** dprime-same-results, fig3c-ospan-kdeltadd, table3-ospan-kdeltadd-subsample.
- **Not reproduced:** fig2b-group-tests-not-significant, fig3a-ospan-kdelta-placebo, fig4-partial-correlations, fa-in-subsample, fig5a-fa-in-cabergoline-kdeltadd, fig5ab-correlations-differ.
- **Reproduced:** all the others.

**Assumptions.** Twelve outcomes have `assumed: true`. Each assumption is stated and reasonable.

| Assumption | Claims | Judgement |
|---|---|---|
| Drug order of `Placebo_Sessions.mat` | table1, fig4-ospan-k3, table2-other-cells, kdelta-drug-effect, fig2b-crossover, fig3b, fig3ab, fig3c, table3-subsample, both table4 claims | Reasonable for testing the paper's own analysis. The record says the true direction is unresolved. |
[... 504 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,400p docs/protocol.md | tail -n +45 | head -c 29000
```

```
### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
can be supplied. Never write claims from the abstract. Do not copy figures.
Do not look at the dataset's data: its title and description on the archive
are enough to know which paper and which experiments it is meant to hold. A
data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
documentation) is a longer description, to be read for that alone; it is not
the paper, and no claim comes from it.

### 2. Read the paper's code

Read the code the paper links to before writing criteria. Say what it holds,
and record the repository and commit read. Where the Methods leave a choice
open and the code settles it, follow the code and say so. Where they disagree,
follow the Methods for the main result and name the code's choice as a
[... 336 more lines not kept]
```

**Agent calls Bash**

```bash
tail -n +45 docs/protocol.md | tail -c +29000
```

```
tasets as can be loaded.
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
    When the paper states a chance level or false-positive rate for a
    selection, compute it with your procedure. If yours is far from the
    paper's, the procedures differ, and the outcome is `blocked` with
    `methods_underspecified` even though the analysis ran.

[... 291 more lines not kept]
```

**Agent calls Bash**

```bash
grep -rl "broadway-2018" --include=* . 2>/dev/null | grep -v '^./.git/' | head -20; git log --oneline | head; wc entries/broadway-2018/*; cat entries/broadway-2018/README.md entries/broadway-2018/entry.yaml
```

```
./executed/broadway-2018/result.json
./executed/broadway-2018/reproduce_broadway_2018.ipynb
./executed/broadway-2018/.venv/lib/python3.13/site-packages/zmq/eventloop/__pycache__/__init__.cpython-313.pyc
./executed/broadway-2018/.venv/lib/python3.13/site-packages/zmq/eventloop/__pycache__/zmqstream.cpython-313.pyc
./executed/broadway-2018/.venv/lib/python3.13/site-packages/zmq/__pycache__/asyncio.cpython-313.pyc
./executed/broadway-2018/.venv/lib/python3.13/site-packages/zmq/__pycache__/error.cpython-313.pyc
./executed/broadway-2018/.venv/lib/python3.13/site-packages/zmq/__pycache__/constants.cpython-313.pyc
./executed/broadway-2018/.venv/lib/python3.13/site-packages/zmq/__pycache__/__init__.cpython-313.pyc
./executed/broadway-2018/.venv/lib/python3.13/site-packages/zmq/__pycache__/_typing.cpython-313.pyc
./executed/broadway-2018/.venv/lib/python3.13/site-packages/zmq/__pycache__/_future.cpython-313.pyc
./executed/broadway-2018/.venv/lib/python3.13/site-packages/zmq/sugar/__pycache__/socket.cpython-313.pyc
./executed/broadway-2018/.venv/lib/python3.13/site-packages/zmq/sugar/__pycache__/attrsettr.cpython-313.pyc
./executed/broadway-2018/.venv/lib/python3.13/site-packages/zmq/sugar/__pycache__/stopwatch.cpython-313.pyc
./executed/broadway-2018/.venv/lib/python3.13/site-packages/zmq/sugar/__pycache__/context.cpython-313.pyc
./executed/broadway-2018/.venv/lib/python3.13/site-packages/zmq/sugar/__pycache__/version.cpython-313.pyc
./executed/broadway-2018/.venv/lib/python3.13/site-packages/zmq/sugar/__pycache__/__init__.cpython-313.pyc
./executed/broadway-2018/.venv/lib/python3.13/site-packages/zmq/sugar/__pycache__/poll.cpython-313.pyc
./executed/broadway-2018/.venv/lib/python3.13/site-packages/zmq/sugar/__pycache__/tracker.cpython-313.pyc
./executed/broadway-2018/.venv/lib/python3.13/site-packages/zmq/sugar/__pycache__/frame.cpython-313.pyc
./executed/broadway-2018/.venv/lib/python3.13/site-packages/zmq/backend/__pycache__/select.cpython-313.pyc
[... 101 more lines not kept]
```

**Agent calls Bash**

```bash
wc -c attempts/broadway-2018-01.yaml; head -c 29000 attempts/broadway-2018-01.yaml
```

```
58450 attempts/broadway-2018-01.yaml
schema_version: 3
id: broadway-2018-01
datasets:
- archive: openneuro
  id: ds003519
  version: 1.1.0
  doi: 10.18112/openneuro.ds003519.v1.1.0
  relation: primary
paper: doi:10.3758/s13415-018-0584-6
date: '2026-12-31'
entry: broadway-2018
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
[... 445 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 attempts/broadway-2018-01.yaml | head -c 29500
```

```
essions.mat, against participants.tsv and NSF_Metadata.xlsx,
    which give the opposite order for all 27 people. The outcome is the same under either order.
  - The probe's place is not in the events files. It is recovered from the task code's shuffle, exactly
    for 46 of the 50 sessions used and from the errors and the onset jitter for 3 more; one trial of sub-008
    stays open and is run both ways.
  - Run on 22 people, where the paper has 20.
- claim: fig5ab-correlations-differ
  outcome: not_reproduced
  notebook: reproduce_broadway_2018.ipynb
  output: claim:fig5ab-correlations-differ
  notes: 'Z = -1.245, p = .213, interval -1.178 to .263 (a, N = 22); the smallest p over all readings
    is .072, and .053 with N = 25. On the 12 probes not on a distractor, with the task code''s score,
    Z is -2.858 with N = 20 and -3.251 with N = 25, against the printed -3.224, so the paper''s test seems
    to have used N = 25 with correlations from 20 people. Question for the authors: which N was used?'
  deviations:
  - Drug and placebo sessions are taken from Placebo_Sessions.mat, against participants.tsv and NSF_Metadata.xlsx,
    which give the opposite order for all 27 people. The outcome is the same under either order.
  - The probe's place is not in the events files. It is recovered from the task code's shuffle, exactly
    for 46 of the 50 sessions used and from the errors and the onset jitter for 3 more; one trial of sub-008
    stays open and is run both ways.
[... 452 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58501 attempts/broadway-2018-01.yaml | head -c 29500; echo; echo =====; cat questions/broadway-2018.yaml; sed -n 1,60p docs/protocol.md | tail -5; ls docs/agents; cat docs/agents/author-revise-2.md docs/agents/author-revise.md 2>/dev/null; ls executed/broadway-2018
```

```
=====
# Question from attempt broadway-2018-01 about the claims file claims/broadway-2018.yaml, asked under
# docs/protocol.md, "Author", step 1.6.
dataset: openneuro:ds003519
paper: doi:10.3758/s13415-018-0584-6
questions:
- claim: fig2b-group-tests-not-significant
  asked: 2026-12-31
  question: M4 of the opening comment says high Ospan is a score of 68 or more, "as the group sizes
    require". The paper prints the median (68) and the group sizes (13 high, 12 low) but not on which
    side a score of 68 falls. Should M4 give the sizes alone, with high as above 68 where the data
    need that to give 13 and 12? The same applies to fig2a-no-drug-difference-by-group and
    fig2b-crossover-means.
  passage: Results, Distractor-filtering versus load, paragraph 4, "median split; Mdn = 68; high span N
    = 13, low span N = 12".
  why: In the data two people score 68. High as 68 or more gives groups of 15 and 10, and high as
    above 68 gives 13 and 12. The attempt used the printed sizes and shows both. With 68 or more,
    fig2b-group-tests-not-significant would be reproduced under reading (a) of O1, where it is now
    not reproduced, and fig2b-crossover-means would be partially reproduced, where it is now
    reproduced.
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/show.py <<'E'
import json,sys
nb=json.load(open('executed/broadway-2018/reproduce_broadway_2018.ipynb'))
sel=[int(x) for x in sys.argv[1:]]
for i,c in enumerate(nb['cells']):
    if sel and i not in sel: continue
    print(f"=== {i} {c['cell_type']} {c['metadata'].get('tags','')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        print('--- out'); print(''.join(o.get('text',o.get('data',{}).get('text/plain',''))))
E
python3 $TMPDIR/show.py 0 1 2 3 4 5 6 7 8 13 14 15 16 17 18 19 20 | head -c 29500
```

```
=== 0 markdown 
# Reproducing Broadway et al. (2018) from ds003519

Paper: Broadway JM, Frank MJ, Cavanagh JF (2018). Dopamine D2 agonist affects visuospatial working memory distractor interference depending on individual differences in baseline working memory span. *Cognitive, Affective, & Behavioral Neuroscience*. [doi:10.3758/s13415-018-0584-6](https://doi.org/10.3758/s13415-018-0584-6). The claims file was written from the full text in PubMed Central (PMC6686845).

Dataset: [OPENNEURO:ds003519](https://openneuro.org/datasets/ds003519/versions/1.1.0), snapshot 1.1.0, DOI 10.18112/openneuro.ds003519.v1.1.0. The paper cites no version. 1.1.0 is the newest, and it differs from the only other one, 1.0.0, in `CHANGES` and `dataset_description.json` alone (shown below).

What it holds: EEG and trigger codes of the visuospatial working memory task for 27 people in two sessions, the task code with its trial list, and spreadsheets with Ospan. The paper reports behaviour only, so the EEG is not read. Nothing comes from outside the dataset.

How K is scored here: from the trigger codes, by the claims file's methods M1 to M8 and its readings O1 to O5. Two things are not in the events files and are worked out below: which negative probes lay on a distractor, and which session was the drug, on which the dataset's files disagree.

No random numbers are drawn for any result. The random numbers in the search for each session's trial order repeat those of the task code.

All 33 claims of `claims/broadway-2018.yaml` are tested and none is blocked. They are the headings of the sections below.

| Claim | Status |
|---|---|
| ospan-final-sample | tested |
| k-condition-main-effect | tested |
| distractor-decrement | tested |
[... 413 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/show.py 76 77 78 79 80 81 82 83 84 95 96 97 98 99 100 101 102 103 104| head -c 29500
```

```
=== 76 code ['claim:fig2b-crossover-means']
def fig2b(r, split):
    hi = SPLITS[split](r.os)
    m = [r.D.C[hi].mean(), r.D.P[hi].mean(), r.D.C[~hi].mean(), r.D.P[~hi].mean()]
    ok = all(within(x, w, t) for x, w, t in zip(m, (-.222, -.046, -.100, -.210), (.049, .105, .010, .021)))
    return graded(ok, m[0] < m[1] and m[2] > m[3]), dict(zip(["high cab", "high plac", "low cab", "low plac"], m))
for s in SPLITS:
    print(f"\nhigh = {s} ({'decides' if s == SPLIT else 'shown only'}):")
    show("fig2b-crossover-means", lambda r: fig2b(r, s), "any", variant=SPLIT_LABEL[s])
print("paper: -.222, -.046, -.100, -.210 (tolerance .049, .105, .010, .021)")
--- out

high = above 68 (decides):
drug order   O1  high cab  high plac  low cab  low plac
       mat    a    -0.222      0.000   -0.100    -0.220
       mat    b    -0.231      0.009   -0.060    -0.260
       mat    c    -0.222      0.044   -0.094    -0.240
       mat task    -0.222     -0.046   -0.100    -0.210
       tsv    a     0.000     -0.222   -0.220    -0.100
       tsv    b     0.009     -0.231   -0.260    -0.060
[... 287 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/show.py 105 106 107 108 109 126 127 128 129 130 131 132| head -c 29500
```

```
=== 105 markdown 
**Result: reproduced.** Error rates are .108 (placebo) and .101 (cabergoline) in 22 people, t = 0.26, p = .800 under (a), and p is .323 or more under every reading. The rates are below the paper's .171 and .154 under every reading of O3.
=== 106 markdown 
### fig5a-fa-in-cabergoline-kdeltadd

> People with a larger increase of the capacity decrement under cabergoline make more FA-in errors under cabergoline (r = -.535 with KΔDD).

(Results, Distractor-location encoding, paragraph 2; Figure 5A; Table 3)
=== 107 code ['claim:fig5a-fa-in-cabergoline-kdeltadd']
def f5a(q):
    x, p = v.pearson(q.r.C, q.DD)
    return graded(within(x, -.535, .0535) and p < .05, x < 0 and p < .05), {"N": len(q.r), "r": x, "p": p}
show("fig5a-fa-in-cabergoline-kdeltadd", f5a, "any", fa)
print("paper: r(18) = -.535, p = .015 (tolerance .0535)")
--- out
drug order             O1  N      r     p
       mat    a O3a 8:out 22 -0.347 0.113
       mat    a O3b 8:out 22 -0.347 0.113
       mat    a O3c 8:out 22 -0.347 0.113
       mat    b O3a 8:out 22 -0.329 0.135
[... 146 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; python3 $TMPDIR/show.py 9 10 11 12 16 17 18 19 20 21 | head -c 29000
```

```
Thu Dec 31 13:13:43 UTC 2026
=== 9 markdown 
### The order of trials in each session

The events files do not say whether a negative probe fell on a distractor, which the FA-in claims need. The task code has what is needed to recover it: `T=Shuffle([1:150])` orders both the trial list and the onset jitter (10 to 500 ms). MATLAB starts its generator from a fixed state, and the scripts reseed it with `sum(100*clock)`. `find_shuffles` searches those states for one whose shuffle gives the session's recorded sequence of conditions and probe types in every trial. The jitter, which the search does not use, then checks the result.
=== 10 code ['finding-distractor-location']
t0 = time.time()
found = v.find_shuffles(raw, seq)
print(f"search: {time.time() - t0:.0f} s; sessions matched {len(found)} of {len(raw)}; largest number of generator states that match one session: {max(f['matches'] for f in found.values())}")
order = {k: v.shuffle_order(f["seed"], f["offset"]) for k, f in found.items()}
rows, residuals = [], []
for k, p in order.items():
    g, d, t = v.gaps(raw[k]), seq.delay.to_numpy()[p], raw[k]
    ok = ~np.isnan(g)
    residuals.append((g - d)[ok])
    known = t.type.notna() & t.target.notna()
    rows.append(dict(session=k, seed=found[k]["seed"], offset=found[k]["offset"], trials_compared=int(known.sum()),
                     agree=int(((seq.type.to_numpy()[p] == t.type) & (seq.target.to_numpy()[p] == t.target))[known].sum()),
                     r_gap_jitter=np.corrcoef(g[ok], d[ok])[0, 1], resid_min=(g - d)[ok].min(), resid_max=(g - d)[ok].max()))
residuals = np.concatenate(residuals)
[... 268 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/show.py 22 23 24 25 26 53 54 55 56 65 73 74 75 85 86 87 88 89 90 91 92 93 94 | head -c 29000; grep -n "sub-009\|capacity_table\|def " entries/broadway-2018/vswm.py
```

```
=== 22 code ['claim:ospan-final-sample']
x, y = people.ospan, final.ospan
got = [x.mean(), x.std(), len(y), y.mean(), y.std(), y.min(), y.max()]
want = [(64.963, 6.4963), (11.315, 1.1315), (25, 0), (67.76, 6.776), (5.348, .5348), (54, 0), (75, 0)]
for n, g, (w, tol) in zip(["mean, 27", "SD, 27", "people left", "mean, 25", "SD, 25", "lowest", "highest"], got, want):
    print(f"{n:12s} {g:8.3f}  paper {w}  within tolerance {within(g, w, tol)}")
same = all(within(g, w, tol) for g, (w, tol) in zip(got, want))
decided["ospan-final-sample", ""] = dict(rule="one result", outcome=graded(same, False), readings="", task="", tsv="")
print("cut-off (mean - 2 SD):", round(x.mean() - 2 * x.std(), 2), " excluded:", people[~people.index.isin(final.index)].ospan.to_dict())
print(f"skew {stats.skew(y, bias=False):.3f} (paper -1.008), excess kurtosis {stats.kurtosis(y, bias=False):.3f} (paper .841)")
print("age", round(final.age.mean(), 2), round(final.age.std(), 3), final.age.min(), final.age.max(), " women", int((final.sex == "Female").sum()), "(paper 20.56, 2.256, 18 to 26, 12)")
--- out
mean, 27       64.963  paper 64.963  within tolerance True
SD, 27         11.315  paper 11.315  within tolerance True
people left    25.000  paper 25  within tolerance True
mean, 25       67.760  paper 67.76  within tolerance True
SD, 25          5.349  paper 5.348  within tolerance True
lowest         54.000  paper 54  within tolerance True
highest        75.000  paper 75  within tolerance True
cut-off (mean - 2 SD): 42.33  excluded: {'sub-015': 29, 'sub-027': 31}
[... 215 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/show.py 110 111 112 113 114 115 116 117 118 119 120 121 122 123 124 125 | grep -v "^ *\(mat\|tsv\)" | head -c 14000; git ls-files | grep broadway-2018; python tools/entry.py --help; sed -n 1,60p transcripts/broadway-2018/author-revise-1-report.md; grep -rln "kind: agent" attempts | head -200 | xargs grep -l "^  findings:" | head -3
```

```
=== 110 code ['claim:fig5b-fa-in-placebo-kdeltadd']
def f5b(q):
    x, p = v.pearson(q.r.P, q.DD)
    return absent(p), {"N": len(q.r), "r": x, "p": p}
show("fig5b-fa-in-placebo-kdeltadd", f5b, "all", fa)
print("paper: r(18) = .363, p = .116")
--- out
drug order             O1  N     r     p
paper: r(18) = .363, p = .116

=== 111 markdown 
**Result: reproduced.** r = .095, p = .674 in 22 people under (a), or .120 with the open trial on a distractor. No reading is significant (smallest p .175).
=== 112 markdown 
### fig5ab-correlations-differ

> The correlation of KΔDD with FA-in errors under cabergoline differs from that with FA-in errors under placebo.

(Results, Distractor-location encoding, paragraph 2; Figure 5 legend)
=== 113 code ['claim:fig5ab-correlations-differ']
def f5ab(q):
[... 199 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/broadway-2018/verifier-1-report.md; f=$(grep -ln "^  findings:" attempts/*.yaml | head -40 | xargs grep -l "Round 2" | head -1); echo "## $f"; grep -n -A25 "^  findings:" $f | head -50; grep -n "reviewed: *Round 2\|reviewed: Round 2" -A4 $f | head; grep -rln '"proposed"' --include=*.json . | grep -v venv | head
```

```
## A. Outcomes

These are judged on the `Placebo_Sessions.mat` drug order (`mat`) and readings a, b and c of O1. The claims file holds 33 claims. I get 24 reproduced, 3 partially reproduced, 6 not reproduced and 0 blocked.

† marks claims whose stated direction reverses, or whose outcome changes, under the drug order of `participants.tsv` (problem 1).

| Claim | Outcome | Reason |
|---|---|---|
| ospan-final-sample | reproduced | Cell 19: 64.963 / 11.315, N = 25, 67.760 / 5.349, range 54–75. All within tolerance. |
| k-condition-main-effect | reproduced | Cell 21: F = 48.9–63.1, all corrected pairs p ≤ .007, and the three means are within tolerance under a, b and c. |
| distractor-decrement | reproduced | Cell 23: −0.126 to −0.134, corrected p = .002–.007. |
| table1-k-condition-by-drug † | reproduced | Cell 25: 6 of 6 means within tolerance and cabergoline higher in every condition. Under `tsv`, only 2–4 means fit and the order flips. |
| k-no-drug-main-effect | reproduced | Cell 27: p = .259–.489. |
| k-no-condition-by-drug | reproduced | Cell 29: F < 1, p ≥ .704. |
| dprime-same-results † | partially_reproduced | Cell 31: 8 of 9 tests match under a, b and c with both O4 corrections. Ospan with placebo KΔ is significant (p = .018–.043), unlike the paper. |
| omnibus-condition-drug-ospan | reproduced | Cell 33: p = .004–.005. |
| omnibus-ancova-condition-by-drug | reproduced | Cell 35, raw Ospan (assumption O2a): Condition x Drug p = .004–.006, others ≥ .80. With z-scored Ospan, p = .60–.85 and condition is significant. |
| filtering-condition-drug-ospan | reproduced | Cell 37: three-way p = .001; Condition x Drug (z-scored) p = .36–.72. |
| load-no-interactions | reproduced | Cell 39: all p ≥ .55. |
| fig2a-no-drug-difference-by-group | reproduced | Cell 44: smallest p = .054–.061, so none is below .05. This is close, and far from the printed "p > .319". |
[... 106 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "201\|200\|swap\|unanswered" entries/broadway-2018/vswm.py; mkdir -p $TMPDIR/w && cat > $TMPDIR/w/wm.py <<'E'
import sys; sys.path.insert(0,'entries/broadway-2018')
import vswm as v, io, pandas as pd
f=v.list_files()
for i,l in enumerate(v.read(f,"stimuli/McNabb WM/WM.m").decode(errors='replace').splitlines()):
    if 'lptwrite' in l or 'CorSeq' in l: print(i,l)
for n,d in pd.read_excel(io.BytesIO(v.read(f,"code/NSF_Metadata.xlsx")),sheet_name=None,header=None).items():
    print(n,d.shape); print(d.iloc[0].tolist()); print(d.tail(4).to_string())
E
executed/broadway-2018/.venv/bin/python $TMPDIR/w/wm.py
```

```
4:Broadway et al. (2018), cited through the letters M1 to M8 and O1 to O5 of the claims file
5:(claims/broadway-2018.yaml).
10:- `201` is sent for a correct answer and `200` for an error; nothing is sent without an answer.
66:        elif code in ("S200", "S201"):
67:            cur["correct"], cur["rt"] = int(code[1:]) - 200, t - cur["probe"]
124:def find_shuffles(trials, seq, clock_seeds=range(201200, 220000), n_off=10_000, n_off_default=20_000):
129:    2012 or 2013 is an integer between 201200 and 220000. Both are searched. A match must agree on
164:    for each unanswered target probe into the hits; it is a variant, not a reading of the paper.
23 % % % lptwrite(888, 0);
81 CorSeq=-ones(1,taille);
231         % lptwrite(888, type); WaitSecs(0.15); % lptwrite(888, 0);
252         % lptwrite(888, 100+in); WaitSecs(0.15); % lptwrite(888, 0);
291             CorSeq(t)=-1;
293             CorSeq(t)=1;
294             % lptwrite(888, 201); WaitSecs(0.15); % lptwrite(888, 0);
296             CorSeq(t)=0;
297             % lptwrite(888, 200); WaitSecs(0.15); % lptwrite(888, 0);
308     data.Cor=CorSeq;
310     Hit3=sum(CorSeq(TypeSeq==1 & InSeq==1));%%%Hit pour 3 targets
316     Hit5=sum(CorSeq(TypeSeq==3 & InSeq==1));%%%Hit pour 3 targets
[... 8 more lines not kept]
```

**Agent**

The verifier agrees with all 33 outcomes, so what's left is corrections and a few added outputs. I'm checking its new numbers on the data before I write them in.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/loo.py <<'E'
import json,re,time
nb=json.load(open('executed/broadway-2018/reproduce_broadway_2018.ipynb'))
import sys; sys.path.insert(0,'entries/broadway-2018')
C=nb['cells']; src=lambda i:''.join(C[i]['source'])
import io as _io, contextlib
with contextlib.redirect_stdout(_io.StringIO()):
    exec(src(1)); exec(src(3))
    # K does not need the shuffle; missing condition from the 50 per condition design
    trials={}
    for k,t in raw.items():
        t=t.copy(); t["type"]=t.type.fillna(t.type.value_counts().idxmin()); trials[k]=t
    exec(src(14)); exec(src(17))
print("probe-target missing", {k:int(t.target.isna().sum()) for k,t in trials.items() if t.target.isna().any()})
for o in ("a","b","c","task"):
    r=runs["mat",o]
    for nm,f in (("above",lambda x:x>68),("68+",lambda x:x>=68)):
        hi=f(r.os); H=r.os.index[hi]
        d=lambda s: stats.ttest_rel(r.D.P[hi].drop(s),r.D.C[hi].drop(s))
        x={s:d(s) for s in H}
        g=lambda s: stats.ttest_ind(r.D.DD[~hi].drop(s,errors='ignore'),r.D.DD[hi].drop(s,errors='ignore')).pvalue
        y={s:g(s) for s in r.os.index}
        print(o,nm,'high p',round(stats.ttest_rel(r.D.P[hi],r.D.C[hi]).pvalue,4),'loo p>=.05:',{s:(round(t.statistic,2),round(t.pvalue,3)) for s,t in x.items() if t.pvalue>=.05},'range',round(min(t.pvalue for t in x.values()),3),round(max(t.pvalue for t in x.values()),3),'p<.05 n',[s for s,t in x.items() if t.pvalue<.05])
        print('    between groups p<.05 in',sum(p<.05 for p in y.values()),'max',round(max(y.values()),3), '; any of three tests <.05 in', sum(min(g(s), (d(s) if s in H else stats.ttest_rel(r.D.P[hi],r.D.C[hi])).pvalue)<.05 for s in r.os.index),'of 25')
r=runs["mat","task"]; print([ (s,v.pearson(r.os.drop(s),r.D.P.drop(s))) for s in r.os.index if v.pearson(r.os.drop(s),r.D.P.drop(s))[1]<.05])
E
executed/broadway-2018/.venv/bin/python $TMPDIR/w/loo.py; date -u
```

```
probe-target missing {('sub-016', 1): 2, ('sub-027', 1): 1}
a above high p 0.0346 loo p>=.05: {'sub-001': (np.float64(2.09), np.float64(0.06)), 'sub-002': (np.float64(2.02), np.float64(0.068)), 'sub-005': (np.float64(2.18), np.float64(0.052)), 'sub-007': (np.float64(1.99), np.float64(0.072)), 'sub-011': (np.float64(2.03), np.float64(0.067)), 'sub-012': (np.float64(2.18), np.float64(0.052)), 'sub-023': (np.float64(2.18), np.float64(0.052)), 'sub-025': (np.float64(2.18), np.float64(0.052))} range 0.01 0.072 p<.05 n ['sub-004', 'sub-008', 'sub-009', 'sub-020', 'sub-021']
    between groups p<.05 in 7 max 0.111 ; any of three tests <.05 in 17 of 25
a 68+ high p 0.0506 loo p>=.05: {'sub-001': (np.float64(1.88), np.float64(0.082)), 'sub-002': (np.float64(1.76), np.float64(0.101)), 'sub-005': (np.float64(1.96), np.float64(0.072)), 'sub-007': (np.float64(1.76), np.float64(0.101)), 'sub-011': (np.float64(1.83), np.float64(0.091)), 'sub-012': (np.float64(1.96), np.float64(0.072)), 'sub-018': (np.float64(1.88), np.float64(0.082)), 'sub-020': (np.float64(2.05), np.float64(0.061)), 'sub-021': (np.float64(2.16), np.float64(0.05)), 'sub-023': (np.float64(1.96), np.float64(0.072)), 'sub-025': (np.float64(1.96), np.float64(0.072))} range 0.019 0.101 p<.05 n ['sub-004', 'sub-008', 'sub-009', 'sub-019']
    between groups p<.05 in 5 max 0.167 ; any of three tests <.05 in 7 of 25
b above high p 0.0255 loo p>=.05: {'sub-007': (np.float64(2.16), np.float64(0.054)), 'sub-011': (np.float64(2.2), np.float64(0.05))} range 0.012 0.054 p<.05 n ['sub-001', 'sub-002', 'sub-004', 'sub-005', 'sub-008', 'sub-009', 'sub-012', 'sub-020', 'sub-021', 'sub-023', 'sub-025']
    between groups p<.05 in 25 max 0.046 ; any of three tests <.05 in 25 of 25
b 68+ high p 0.0385 loo p>=.05: {'sub-001': (np.float64(2.03), np.float64(0.063)), 'sub-002': (np.float64(1.95), np.float64(0.073)), 'sub-007': (np.float64(1.91), np.float64(0.078)), 'sub-011': (np.float64(1.97), np.float64(0.07)), 'sub-012': (np.float64(2.
[... 11 more lines not kept]
```

**Agent**

The verifier's numbers hold. It also turns out the claim's outcome survives leaving anyone out under readings (b) and (c), but not under (a). Now I'll make the notebook edits.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/edit.py <<'E'
import json
P='entries/broadway-2018/reproduce_broadway_2018.ipynb'
raw0=open(P).read(); nb=json.loads(raw0); C=nb['cells']
def sub(i,*pairs):
    s=''.join(C[i]['source'])
    for a,b in pairs:
        assert s.count(a)==1,(i,s.count(a),a[:70]); s=s.replace(a,b)
    C[i]['source']=s.splitlines(keepends=True)
sub(5,("`WM.m` sends 201 for a correct answer and 200 for an error. The","`WM.m` pairs 201 with a correct answer and 200 with an error. In the deposited copy the lines that send triggers are commented out, these two included, so the pairing is read from the commented lines. The"))
sub(6,("""accuracy would be {(r.trial_type == 'Response: Correct').mean():.3f} (chance 0.5).")""",
"""accuracy would be {(r.trial_type == 'Response: Correct').mean():.3f} (chance 0.5).")
answered = allt[allt.correct.notna() & allt.type.notna()]
print("The same by condition, with the labels as given:", (1 - answered.groupby(answered.type.map(v.CONDS)).correct.mean()).round(3).to_dict())"""))
sub(7,("The task code says so, and accuracy would otherwise be far below chance in every condition.","The commented trigger lines of the task code say so, and accuracy would otherwise be far below chance in every condition, as printed above."))
# drug order: everything finding 1 states is printed in its cell
s15=''.join(C[15]['source'])
a=s15.index('raw_nsf = '); b=s15.index('print("Placebo_Sessions.mat as stored'); nsfblock=s15[a:b]
g=s15.index('\nprint("\\nBP_Affect.xlsx, \'DrugGuess\''); guess=s15[g:].strip('\n')
C[15]['source']=(s15[b:g].rstrip('\n')).splitlines(keepends=True)
sub(14,('readme = v.read(files, "README")', nsfblock+'''print("NSF_Metadata.xlsx, sheets and columns (no legend):", {n: d.columns.tolist() for n, d in pd.read_excel(io.BytesIO(v.read(files, "code/NSF_Metadata.xlsx")), sheet_name=None).items()})
readme = v.read(files, "README")'''),
('print("\\nDoes the body tell?','''print("\\nThe paper's main result, r of Ospan with KDD (drug effect on the decrement; paper -.543), under each order:")
for lab, col in (("Placebo_Sessions.mat", "placebo_mat"), ("participants.tsv", "placebo_tsv")):
    for o in ("a", "task"):
        D = v.decrement(v.capacity_table(by_drug(col), o))
        print(f"  {lab}, {o}: r = {v.pearson(final.ospan.reindex(D.index).astype(float), D.DD)[0]:.3f}")
print("\\nDoes the body tell?'''))
C[14]['source']=(''.join(C[14]['source'])+'\n'+guess).splitlines(keepends=True)
sub(17,('''    task_ = sorted({out for l, o, out in outs if l == "mat" and "task" in o}, key=RANK.get)
''','''    def variant_(other):     # "off+task": the negative probes that were not on a distractor
        return ", ".join(sorted({out for l, o, out in outs if l == "mat" and "task" in o and o.startswith("off") == other}, key=RANK.get))
'''),('task=", ".join(task_), tsv=','task=variant_(False), off=variant_(True), tsv='))
sub(22,('task="", tsv=""','task="", off="", tsv=""'))
sub(19,("p < .05 in {sum(p < .05 for _, p in x.values())} of 25\")","p < .05 in {sum(p < .05 for _, p in x.values())} of 25\" + (f\", without {[s for s in x if x[s][1] < .05]}\" if lab == \"task\" else \"\"))"))
s=''.join(C[79]['source']); i=s.index('m = T.D.index != "sub-009"'); j=s.index('print("paper: KDD .110')
C[79]['source']=(s[:i]+'''print(f"\\nLeaving out one person at a time, high = {SPLIT} (order of Placebo_Sessions.mat). High group, P against C, and the smallest p of the three tests:")
for o in READ:
    r = runs["mat", o]
    hi = SPLITS[SPLIT](r.os)
    one, least = {}, {}
    for s in r.os.index:
        k = r.os.index != s
        one[s] = stats.ttest_rel(r.D.P[hi & k], r.D.C[hi & k])
        least[s] = min(one[s].pvalue, stats.ttest_rel(r.D.P[~hi & k], r.D.C[~hi & k]).pvalue, stats.ttest_ind(r.D.DD[~hi & k], r.D.DD[hi & k]).pvalue)
    high = r.os.index[hi]
    print(f"  {o}: high group p < .05 in {sum(one[s].pvalue < .05 for s in high)} of {len(high)} (p {min(one[s].pvalue for s in high):.3f} to {max(one[s].pvalue for s in high):.3f}); some test p < .05 in {sum(p < .05 for p in least.values())} of 25")
    if o in ("a", "task"):
        print("     ", {s: f"t({hi.sum() - 2}) = {one[s].statistic:.2f}, p = {one[s].pvalue:.3f}" for s in high})
'''+s[j:]).splitlines(keepends=True)
sub(80,("The task code's score gives","The result under (a) is fragile: leaving out any one of 8 of the 13 high-span people takes the p of the high group above .05 (largest .072, without sub-007), and then none of the three tests is significant. Under (b) and (c) some test stays significant whoever is left out. The task code's score gives"),
("That depends on one person: sub-009 left 19 trials unanswered under placebo, and without this person the high group differs with the task code's score too.","That depends on one person, sub-009, who left 19 trials unanswered under placebo: without this person the high group differs with the task code's score too (p = .008), and without any other it does not."))
sub(83,("Without this person the task code's score gives r = .498, p = .013.","Without this person the task code's score gives r = .498, p = .013. It is not the only such person: that score also gives p below .05 without sub-010 or without sub-013, and p of .05 or more without any of the other 22."))
sub(96,("which scores the *other* negative probes, those not on a distractor, with the task code's score.","which scores the *other* negative probes, those not on a distractor, with the task code's score, and a row `on+task`, which scores the probes on a distractor with it. Neither row decides."))
sub(97,('''        fa[lab, f"off+task {s8}"] = SimpleNamespace(run=runs[lab, "task"], e=e, r=r)
''','''        fa[lab, f"off+task {s8}"] = SimpleNamespace(run=runs[lab, "task"], e=e, r=r)
        e, r = v.fa_table(cnt, "task", "a", "in")
        fa[lab, f"on+task {s8}"] = SimpleNamespace(run=runs[lab, "task"], e=e, r=r)
'''))
sub(99,("`off+task 8:in` below).","`off+task 8:in` below). If that error was off a distractor, these probes give N = 21 and rates of .167 and .147, near the printed values but not equal to them. Its place cannot be told from the files."))
sub(108,("The probes that were not on a distractor give the paper's -.535.","The probes that were not on a distractor, with the task code's score, give the paper's -.535 if the open error of sub-008 lay on a distractor, and -.532 if not."))
sub(128,("the paper's absence of an effect does not survive leaving out one person, sub-009, who left 19 trials unanswered under placebo.","the paper's absence of an effect does not survive leaving out sub-009, who left 19 trials unanswered under placebo. For the correlation under placebo the same holds for sub-010 and for sub-013."),
("- FA-in errors. The paper's numbers are matched by the negative probes that were not on a distractor.","- A fragile result. `fig2b-group-tests-not-significant` is not reproduced on p = .035 under (a). Leaving out any one of 8 of the 13 high-span people takes that above .05, and with high as 68 or more it is .051, which would reproduce the claim. Under (b) and (c) the outcome holds in all these cases. The attempt's result is as sensitive under (a) as the paper's is.\n- FA-in errors. The paper's numbers are matched by the negative probes that were not on a distractor, with the task code's score, if the one open error of sub-008 lay on a distractor. If it did not, N is 21, not 20, and the rates are .167 and .147."),
("The next cell gives the outcome of each claim under the readings.","The next cell gives the outcome of each claim under the readings. For the FA-in claims the column \"task code score\" scores the probes on a distractor with the task code's score, so it shows the effect of the score alone. The column \"other probes, task score\" also changes the probes, to the 12 that were not on a distractor. Two outcomes in a column are those of the two places of sub-008's open error."))
sub(129,('"task code score", "part','"task code score", "other probes, task score", "part'))
out=json.dumps(nb,indent=1,ensure_ascii=False)+('\n' if raw0.endswith('\n') else '')
open(P,'w').write(out)
p='entries/broadway-2018/vswm.py'; s=open(p).read()
a="- `201` is sent for a correct answer and `200` for an error; nothing is sent without an answer."
assert a in s
open(p,'w').write(s.replace(a,"- `201` stands for a correct answer and `200` for an error, by the trigger lines of WM.m, which are\n  commented out in the deposited copy; nothing is sent without an answer."))
E
python3 $TMPDIR/w/edit.py && git diff --stat && sed -n 1,30p entries/broadway-2018/vswm.py && time python tools/entry.py all entries/broadway-2018 2>&1 | tail -20
```

```
.../broadway-2018/reproduce_broadway_2018.ipynb    | 86 +++++++++++++---------
 entries/broadway-2018/vswm.py                      |  3 +-
 2 files changed, 55 insertions(+), 34 deletions(-)
"""Loading and measures for the visuospatial working memory task of OPENNEURO:ds003519.

Reads snapshot 1.1.0 from OpenNeuro into memory (nothing is written to disk). Methods are those of
Broadway et al. (2018), cited through the letters M1 to M8 and O1 to O5 of the claims file
(claims/broadway-2018.yaml).

What the task's own code (stimuli/McNabb WM/WM.m, in the dataset) fixes and is used here:
- `lptwrite(888, type)`: trigger 1 = Condition 3, 2 = Condition 3+2, 3 = Condition 5.
- `lptwrite(888, 100+in)`: 101 = probe on a target, 100 = probe elsewhere.
- `201` stands for a correct answer and `200` for an error, by the trigger lines of WM.m, which are
  commented out in the deposited copy; nothing is sent without an answer.
- `T=Shuffle([1:150])` orders the trial list (SequenceWM.mat) and the onset jitter (DELAY) alike.
"""
import io

import numba
import numpy as np
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; python3 $TMPDIR/show.py 6 14 15 129; python3 $TMPDIR/show.py 19 79 | grep -A25 "Ospan with KD\|Leaving out"
```

```
Thu Dec 31 13:17:30 UTC 2026
=== 6 code ['finding-response-labels']
task = v.read(files, "stimuli/McNabb WM/WM.m").decode(errors="replace").splitlines()
i = next(i for i, l in enumerate(task) if "2-code==in" in l)
print("WM.m:\n" + "\n".join(task[i - 1:i + 7]))
e = pd.concat(events.values())
e["code"] = e["value"].astype(str).str.replace(" ", "")
r = e[e.code.isin(["S200", "S201"])]
print("\nLabel given to each response code, all sessions:\n" + pd.crosstab(r.code, r.trial_type).to_string())
print(f"\nShare of answers coded 201: {(r.code == 'S201').mean():.3f}. With the labels as given, accuracy would be {(r.trial_type == 'Response: Correct').mean():.3f} (chance 0.5).")
answered = allt[allt.correct.notna() & allt.type.notna()]
print("The same by condition, with the labels as given:", (1 - answered.groupby(answered.type.map(v.CONDS)).correct.mean()).round(3).to_dict())
--- out
WM.m:
            CorSeq(t)=-1;
        elseif 2-code==in
            CorSeq(t)=1;
            % lptwrite(888, 201); WaitSecs(0.15); % lptwrite(888, 0);
        else
            CorSeq(t)=0;
[... 282 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/show.py 101 104 107 110 113 116 119 122 125 | grep "=== \|drug order\|mat.*task"; grep -n "severity\|^  - finding\|versions" tools/entry.py | head -20; python3 - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json'));
def f(o,p=''):
    if isinstance(o,dict):
        for k,x in o.items():
            if k=='verifications': print(json.dumps(x,indent=1)[:5000])
            else: f(x)
    elif isinstance(o,list): [f(x) for x in o]
f(s)
E
```

```
=== 101 code ['claim:fa-in-subsample']
drug order             O1  people with an error  none under either drug
       mat off+task 8:out                    21                       4
       mat  on+task 8:out                    22                       3
       mat  off+task 8:in                    20                       5
       mat   on+task 8:in                    22                       3
=== 104 code ['claim:fa-in-no-drug-effect']
drug order             O1  N  rate plac  SE plac  rate cab  SE cab      t     p
       mat off+task 8:out 21      0.167    0.031     0.147   0.027  0.521 0.608
       mat  on+task 8:out 22      0.150    0.033     0.101   0.018  1.243 0.228
       mat  off+task 8:in 20      0.171    0.032     0.154   0.027  0.418 0.681
       mat   on+task 8:in 22      0.154    0.032     0.101   0.018  1.345 0.193
=== 107 code ['claim:fig5a-fa-in-cabergoline-kdeltadd']
drug order             O1  N      r     p
       mat off+task 8:out 21 -0.532 0.013
       mat  on+task 8:out 22 -0.357 0.103
       mat  off+task 8:in 20 -0.535 0.015
       mat   on+task 8:in 22 -0.357 0.103
=== 110 code ['claim:fig5b-fa-in-placebo-kdeltadd']
drug order             O1  N      r     p
[... 161 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
s=open('attempts/broadway-2018-01.yaml').read(); d=yaml.safe_load(s)
for w in (100,104,105,106,110):
    t=yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=w); print(w,t==s)
E
python3 $TMPDIR/show.py 31 | head -4
cat > $TMPDIR/w/edit2.py <<'E'
import json,re
src=open(__import__('os').environ['TMPDIR']+'/w/edit.py').read()
exec(src[:src.index('sub(5,')])
sub(120,("Both are outside tolerance, on the stronger side.","Both are outside tolerance, on the stronger side. With the task code's score on the same probes r is -.508 and R squared .258, within tolerance, so with that score the claim would be reproduced."))
sub(108,("and -.532 if not.","and -.532 if not. That score on the probes that were on a distractor gives -.357, p = .103, so the score alone does not account for the difference."))
sub(114,("(smallest .053).","(smallest .053). The task code's score alone, on the same probes, does not change this (p of .453 or more)."))
sub(128,("and `fig3c-ospan-kdeltadd` would all be reproduced.","`fig3c-ospan-kdeltadd` and `table3-ospan-kdeltadd-subsample` would all be reproduced."),
("`fig2b-group-tests-not-significant`, `fig4-partial-correlations` `fig3c","`fig2b-group-tests-not-significant`, `fig4-partial-correlations`, `fig3c") ) if False else None
s=''.join(C[128]['source'])
a="`fig4-partial-correlations` and `fig3c-ospan-kdeltadd` would all be reproduced."
assert s.count(a)==1
s=s.replace(a,"`fig4-partial-correlations`, `fig3c-ospan-kdeltadd` and `table3-ospan-kdeltadd-subsample` would all be reproduced. It does not change the outcome of any other claim on the probes that were on a distractor.")
C[128]['source']=s.splitlines(keepends=True)
open(P,'w').write(json.dumps(nb,indent=1,ensure_ascii=False)+('\n' if raw0.endswith('\n') else ''))
p='entries/broadway-2018/README.md'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("""- The labels of the correct and incorrect response codes are exchanged in the events files.
""","""- The labels of the correct and incorrect response codes are exchanged in the events files.
- `fig2b-group-tests-not-significant` is a fragile outcome. It rests on p = .035 under reading (a),
  which leaving out any one of 8 of the 13 high-span people takes above .05. With high span as 68 or
  more it is .051, which would reproduce the claim.
""")
r("""  distractor location. This is inferred from the match. The claims are tested""","""  distractor location, scored as the task code does, if one error of sub-008 whose place cannot be told
  lay on a distractor (if not, N is 21 and the rates are .167 and .147, near the printed .171 and
  .154). This is inferred from the match. The claims are tested""")
r("""`fig3a-ospan-kdelta-placebo`, `fig4-partial-correlations`) and `fig3c-ospan-kdeltadd` would be
  reproduced.""","""`fig3a-ospan-kdelta-placebo`, `fig4-partial-correlations`) and two partially reproduced
  (`fig3c-ospan-kdeltadd`, `table3-ospan-kdeltadd-subsample`) would be reproduced.""")
open(p,'w').write(s)
E
python3 $TMPDIR/w/edit2.py && git diff entries/broadway-2018/README.md; python3 -c "
import json;n=json.load(open('entries/broadway-2018/reproduce_broadway_2018.ipynb'))
for i in (99,102,105,120,128): print(i,''.join(n['cells'][i]['source'])[-5200:])"
```

```
100 True
104 False
105 False
106 False
110 False
=== 31 code ['claim:table1-k-condition-by-drug']
def table1(r):
    m = r.K.mean()
    ok = [within(m[c], paper_K.loc[c, "paper mean"], paper_K.loc[c, "paper SE"]) for c in v.CELLS]
diff --git a/entries/broadway-2018/README.md b/entries/broadway-2018/README.md
index 92ef57be..d3a790d1 100644
--- a/entries/broadway-2018/README.md
+++ b/entries/broadway-2018/README.md
@@ -49,14 +49,19 @@ Read these before using the outcomes:
   direction of every drug effect is reversed. The dataset's README, signed by an author, points to
   `participants.tsv`. The files do not show which is true, so the direction is unresolved.
 - The labels of the correct and incorrect response codes are exchanged in the events files.
+- `fig2b-group-tests-not-significant` is a fragile outcome. It rests on p = .035 under reading (a),
+  which leaving out any one of 8 of the 13 high-span people takes above .05. With high span as 68 or
+  more it is .051, which would reproduce the claim.
[... 68 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/edit3.py <<'E'
import json,os
src=open(os.environ['TMPDIR']+'/w/edit.py').read()
exec(src[:src.index('sub(5,')])
sub(99,(" This suggests that the paper's FA-in errors are"," Either way, the match suggests that the paper's FA-in errors are"))
sub(128,("It does not change the outcome of any other claim on the probes that were on a distractor.","It does not change the outcome of any other FA-in claim, as long as the probes are those that were on a distractor."),
(" The attempt's result is as sensitive under (a) as the paper's is."," So under (a) this result depends on single people, as the paper's result of no difference does."),
("Two outcomes in a column are those of","Two outcomes in one of these two columns are those of"))
open(P,'w').write(json.dumps(nb,indent=1,ensure_ascii=False)+('\n' if raw0.endswith('\n') else ''))
E
python3 $TMPDIR/w/edit3.py
cat > $TMPDIR/w/rec.py <<'E'
import yaml
P='attempts/broadway-2018-01.yaml'
d=yaml.safe_load(open(P)); O={o['claim']:o for o in d['outcomes']}; F=d['findings']; V=d['verifications']; assert len(V)==1
def r(o,k,a,b):
    assert o[k].count(a)==1,(o.get('claim'),a); o[k]=o[k].replace(a,b)
def n(c,a,b): r(O[c],'notes',a,b)
def add(c,t): O[c]['notes']+=' '+t
COND=' if the open error of sub-008 lay on a distractor'
n('fig3a-ospan-kdelta-placebo','so the paper\'s absence of a correlation comes from scoring unanswered target probes as -1.','so the paper\'s absence of a correlation comes from scoring unanswered target probes as -1. The claim would then be reproduced.')
n('fig3a-ospan-kdelta-placebo','r is -.490 and also significant. The claim would then be reproduced.','r is -.490 and also significant, so the claim is not reproduced with that order either.')
n('fig3a-ospan-kdelta-placebo','gives r = .498, p = .013.','gives r = .498, p = .013. That score also gives p below .05 without sub-010 (.030) or without sub-013 (.039), and not without any of the other 22.')
n('fig2b-group-tests-not-significant','reading (a) finds none (smallest p .051) and b and c do.','reading (a) finds none (smallest p .051), which would reproduce the claim, and b and c do.')
n('fig2b-group-tests-not-significant','without this person that score gives t(11) = 3.235, p = .008 in the high group.','without this person that score gives t(11) = 3.235, p = .008 in the high group, and without any other it stays above .05. The outcome is fragile under (a). Leaving out any one of 8 of the 13 high-span people takes the p of .035 to between .052 and .072 (sub-007, t(11) = 1.99), and then none of the three tests is significant. Under b and c some test stays significant whoever is left out.')
n('fa-in-subsample','(20 or 21, by the place of the open trial)','(20 if the open error of sub-008 lay on a distractor, 21 if not)')
n('fa-in-no-drug-effect','N = 20, the printed values.','N = 20, the printed values,'+COND+'. If it did not, they give .167, .147, t = .521 and N = 21. The task code\'s score on the 13 probes gives .154 and .101 or .150 and .101.')
n('fig5a-fa-in-cabergoline-kdeltadd','with the task code\'s score (N = 20).','with the task code\'s score (N = 20),'+COND+' (-.532, N = 21, if not). That score on the 13 probes gives -.357 (p = .103).')
n('fig5b-fa-in-placebo-kdeltadd','on the 12 probes not on a distractor.','on the 12 probes not on a distractor, with the task code\'s score,'+COND+' (.350 if not).')
n('fig5ab-correlations-differ','so the paper\'s test seems','with the open error of sub-008 on a distractor (-2.931 with N = 21 and -3.241 with N = 25 if not), so the paper\'s test seems')
n('table3-ospan-fa-in','on the 12 probes not on a distractor.','on the 12 probes not on a distractor, with the task code\'s score,'+COND+' (.170 and -.237 if not).')
n('table3-ospan-kdeltadd-subsample','with an error on a probe not on a distractor.','with an error on a probe not on a distractor,'+COND+' (-.491, N = 21, if not). With the task code\'s score on the 22 people used here r is -.508 and R squared .258, so with that score the claim would be reproduced.')
n('table4-fa-in-cabergoline-unique','come from the 12 probes not on a distractor.','come from the 12 probes not on a distractor, with the task code\'s score,'+COND+'.')
# findings
f=F[1]; f['severity']='major'
r(f,'statement','while the task code WM.m sends 201 for a correct answer and 200 for an error.','while the task code WM.m pairs 201 with a correct answer and 200 with an error (in the deposited copy the lines that send triggers are commented out).')
r(f,'statement','in a task with a chance level of 50%.','in a task with a chance level of 50% (8.5%, 10.4% and 16.0% in Conditions 3, 3+2 and 5).')
r(F[4],'statement','with an unanswered probe counted as two errors.','with an unanswered probe counted as two errors, if one error of sub-008 whose place cannot be told lay on a distractor. If it did not, N is 21 and the rates are .167 and .147.')
r(F[5],'statement','depend on one person, sub-009, with 19 unanswered trials under placebo: without this person they are significant with the task code\'s score too (r = .498, p = .013, and p = .008).','are sensitive to single people, most of all to sub-009, with 19 unanswered trials under placebo. Without this person they are significant with the task code\'s score too (r = .498, p = .013, and p = .008). For the high-span test sub-009 is the only such person. For the correlation the same holds without sub-010 (p = .030) or without sub-013 (p = .039).')
# round 1: what the verifier said and the record left out
R1={x['claim']:x for x in V[0]['results']}
for c in ('dprime-same-results','table2-ospan-other-cells','kdelta-drug-effect','fig3c-ospan-kdeltadd','table3-ospan-kdeltadd-subsample','table4-fa-in-cabergoline-unique','table4-fa-in-placebo-not-unique'):
    R1[c]['reason']+=' (Problem 1) The claim is among those marked as having a stated direction that reverses, or an outcome that changes, under the drug order of participants.tsv.'
R1['fa-in-subsample']['reason']+=' It did not download the events files, and said that one raw excerpt around a missing trigger would confirm the trigger parsing.'
r(R1['fig3a-ospan-kdelta-placebo'],'response','show that the paper\'s p of .080 depends on sub-009.','show that the paper\'s p of .080 is most sensitive to sub-009 (as corrected in round 2, it also falls below .05 without sub-010 or without sub-013).')
# round 2
ORDER='The assumption on the drug order (Placebo_Sessions.mat) is reasonable for testing the paper\'s own analysis, and the record says the true direction is unresolved.'
UNF='Correctly unflagged, as the criterion gives the same outcome under either drug order (cell 129).'
RAW='Raw Ospan is set by the criterion, and the z-scored result is shown.'
KM='It recomputed the K means from the per-person table in cell 19, and they match.'
RC='It recomputed this correlation from the per-person table in cell 19, and it matches.'
S8='(Section 2, item 3) The printed values need sub-008\'s open error to be placed on a distractor; otherwise N = 21 and the rates are .167 and .147 (cell 98).'
COL='(Section 2, item 6) In cell 129 the column "task code score" also switches to the probes not on a distractor for the FA-in claims, so "reproduced" there is not the effect of the score alone. The table needs a note.'
OM=' Its round-1 reason left out that it had marked the claim as dependent on the drug order.'
OMR='The round-1 reason now includes it. '
SP='The table in cell 129 now has a column for the score alone and one for the score on the other probes, with a note.'
spec={
'table1-k-condition-by-drug':(ORDER+' '+KM,None),
'dprime-same-results':(UNF+OM,OMR),
'omnibus-ancova-condition-by-drug':(RAW,None),
'fig4-ospan-k3-cabergoline':(ORDER,None),
'table2-ospan-other-cells':(ORDER+' That reading (a) decides when readings differ is now stated as the attempt\'s own rule.'+OM,OMR),
'kdelta-drug-effect':(ORDER+' '+RAW+OM,OMR),
'fig2b-crossover-means':(ORDER,None),
'fig2b-group-tests-not-significant':('The most fragile outcome. It is right under the criterion, but two things are not said. With high as 68 or more, reading (a) gives "reproduced" (smallest p .051); the notes give the p-values but not that the outcome would flip. Under reading (a), leaving out any one of 8 of the 13 high-span people takes p = .035 above .05 (for example sub-007, t(11) = 1.99); it did not check readings (b) and (c) this way. Its recomputed within-group t tests match cell 79.',
 'Both are now said in the notes, the result, the summary and the README. Cell 79 prints the leave-one-out tests under every reading and confirms the 8 of 13. Under (b) and (c) some test stays significant whoever is left out.'),
'fig3a-ospan-kdelta-placebo':('Agrees with the outcome. (Section 2, item 1) The notes have an error: "With the order of participants.tsv r is -.490 and also significant. The claim would then be reproduced." Cells 82 and 129 show it is not reproduced with that order; the second sentence belongs after the one on the task code\'s score. (Item 2) That the paper\'s p of .080 depends on sub-009 is too strong. Cell 19 prints "p < .05 in 3 of 25" for the task score, and its recomputation gives sub-009, sub-010 and sub-013. sub-009 has the largest effect but is not the only such person. '+RC,
 'Both corrected. The sentence is moved, and the notes, the result, the summary, finding 6 and the round-1 response now name all three people, whom cell 19 now prints.'),
'fig3b-ospan-kdelta-cabergoline':(ORDER+' '+RC,None),
'fig3ab-correlations-differ':(ORDER,None),
'fig3c-ospan-kdeltadd':(ORDER+' '+RC+OM,OMR),
'fig4-partial-correlations':(UNF+' The grading in the criterion is unchanged since round 1, and no outcome is wrong because of it.',None),
'fa-in-subsample':(UNF+' The round-1 response says an excerpt was printed "as asked", but the reason does not record that request. '+COL,'The round-1 reason now records the request. '+SP),
'fa-in-no-drug-effect':(UNF+' '+S8+' The notes for this claim do not say this.','The notes, finding 5, the README and the summary now give the condition and the values without it.'),
'fig5a-fa-in-cabergoline-kdeltadd':(UNF+' '+COL,SP+' With the score alone r is -.357 (p = .103), so the claim is still not reproduced. The notes now give the condition on sub-008 for the printed value.'),
'fig5b-fa-in-placebo-kdeltadd':(UNF,'The notes now give the condition on sub-008 for the printed value.'),
'fig5ab-correlations-differ':(UNF+' '+COL,SP+' With the score alone p is .453 or more, so the claim is still not reproduced. The notes now give the condition on sub-008 for the printed value.'),
'table3-ospan-fa-in':(UNF,'The notes now give the condition on sub-008 for the printed values.'),
'table3-ospan-kdeltadd-subsample':(ORDER+OM,OMR+'The new column of cell 129 shows that the task code\'s score alone would reproduce this claim, which the notes, the result, the summary and the README now say. The notes now give the condition on sub-008 for the printed values.'),
'table4-fa-in-cabergoline-unique':(ORDER+OM,OMR+'The notes now give the condition on sub-008 for the printed values.'),
'table4-fa-in-placebo-not-unique':(ORDER+OM,OMR),
}
res=[]
for o in d['outcomes']:
    a,b=spec.pop(o['claim'],(UNF,None))
    if not a.startswith('Agrees'): a='Agrees with the outcome. '+a
    if o['claim']=='k-condition-main-effect': a+=' '+KM if False else ''
    resp='No change.' if b is None else b.strip()+' Outcome unchanged.'
    res.append(dict(claim=o['claim'],agrees=True,outcome=o['outcome'],reason=a,response=resp))
assert not spec
V.append(dict(date='2026-12-31',kind='agent',by=V[0]['by'],
 reviewed='Round 2. The full executed notebook with its conclusions and summary, the README, the attempt record, the helper module and the claims file, with the paper. The verifier did not re-run the notebook or download the data; it recomputed the K means, three Ospan correlations and the within-group t tests from the per-person table in cell 19. It found no misreading of the paper in the claims file, and all its round-1 points resolved except the condition on sub-008, which was missing in places. It also asked for two corrections that belong to no single claim. That accuracy is far below chance "in every condition" was not printed (cell 6 now prints it), and that WM.m "sends" 201 and 200 left out that both trigger lines are commented out (now said in the notebook, the helper and finding 2). Cell numbers are 0-based positions in the executed notebook. Its report is transcripts/broadway-2018/verifier-2-report.md.',
 results=res,
 findings=[
 dict(finding=1,agrees=True,reason='Shown, and critical is right. Cell 14 shows that participants.tsv agrees with NSF_Metadata.xlsx in 27 of 27 people and with Placebo_Sessions.mat in 0 of 27, that Table 1 is exchanged between the drugs under the other order, the README sentence, and no difference in blood pressure, heart rate or symptoms. Parts of the statement are shown elsewhere. The guess of the drug (p = .136) and the raw NSF column are in cell 15, which has no tag, and the reversal of the main result is in cells 73 and 91. That the NSF file has no legend is stated in cell 16, not printed. Versions 1.0.0 and 1.1.0 differ only in CHANGES and dataset_description.json, so the problem is in both. At least one file is wrong for every person, and a user who opens only one gets no sign of it. Which file is wrong is unknown, and the finding says so.',
  response='Severity kept. The tagged cell now also prints the raw NSF column, the sheets and columns of that file (no legend), the guess of the drug, and the main correlation under both orders (-.616 and .616), so it shows the whole statement.'),
 dict(finding=2,agrees=False,severity='major',reason='Shown, but critical is too high. Cell 6 shows all 938 S200 codes labelled "Correct", all 7,089 S201 codes labelled "Inorrect", and accuracy of .117 with the labels as given. Both versions have it. The files do show the problem. Accuracy of 11.7% against a chance level of 50% is evident at once, and the task code gives the mapping. An analysis using the labels would be inverted, but the user would notice. Since swapping the labels fixes it, minor could also be defended.',
  response='Severity changed from critical to major.')]))
s=yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=100)
assert '—' not in s and 'rather' not in s
open(P,'w').write(s)
E
python3 $TMPDIR/w/rec.py && sed -i "s/^    if o\['claim'\]=='k-condition.*$//" $TMPDIR/w/rec.py
time python tools/entry.py all entries/broadway-2018 2>&1 | tail -8; date -u; git status --short
```

```
Installed kernelspec registry-broadway-2018 in executed/broadway-2018/.venv/share/jupyter/kernels/registry-broadway-2018
0 error(s)
pass  reproduce_broadway_2018.ipynb  (118 s)

real	2m15.980s
user	6m53.344s
sys	0m3.427s
Thu Dec 31 13:20:59 UTC 2026
 M attempts/broadway-2018-01.yaml
 M entries/broadway-2018/README.md
 M entries/broadway-2018/reproduce_broadway_2018.ipynb
 M entries/broadway-2018/vswm.py
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
grep -nwi "rather\|—" entries/broadway-2018/{README.md,vswm.py,reproduce_broadway_2018.ipynb} attempts/broadway-2018-01.yaml | head
python3 - <<'E'
import yaml,subprocess,collections
n=yaml.safe_load(open('attempts/broadway-2018-01.yaml')); o=yaml.safe_load(subprocess.check_output(['git','show','HEAD:attempts/broadway-2018-01.yaml']))
print([(a['claim']) for a,b in zip(n['outcomes'],o['outcomes']) if (a['claim'],a['outcome'],a.get('measured'))!=(b['claim'],b['outcome'],b.get('measured'))], collections.Counter(a['outcome'] for a in n['outcomes']))
print([len(v['results']) for v in n['verifications']],[f.get('severity') for f in n['findings']])
for c in n['outcomes']:
    if c['claim'] in('fig3a-ospan-kdelta-placebo','fig2b-group-tests-not-significant','fig5ab-correlations-differ','fa-in-no-drug-effect'): print('\n',c['claim'],c['notes'])
for i in (1,4,5): print('\n',n['findings'][i]['statement'])
E
python3 $TMPDIR/show.py 129 | grep "fa-in\|fig5\|table3\|table4\|claim  "; python3 - <<'E'
import json
n=json.load(open('executed/broadway-2018/reproduce_broadway_2018.ipynb')); print([o['ename'] for c in n['cells'] for o in c.get('outputs',[]) if o['output_type']=='error'])
E
ls -la scripts .bashrc | head -4
```

```
[] Counter({'reproduced': 24, 'not_reproduced': 6, 'partially_reproduced': 3})
[33, 33] ['critical', 'major', 'major', 'minor', None, None, None, None, None, None]

 fig2b-group-tests-not-significant The high group differs between drugs, t(12) = 2.382, p = .035 (a), .025 (b), .007 (c); the groups differ in KDD with p = .055 (a), .023 (b) and .022 (c); the low group does not (p = .422). Mean KDD is .120 (SE .144) low and -.222 (.093) high. The effect the paper calls not significant is stronger here. With high as 68 or more, reading (a) finds none (smallest p .051), which would reproduce the claim, and b and c do. The task code's score gives the printed t of 1.485, 1.334 and -.783, so the difference comes from scoring unanswered target probes as -1. The drug order changes only signs. A reader answered this attempt's question on the median split by amending M4, so that the printed sizes of 13 and 12 decide it. In the data that is high as above 68, the split already used, so the numbers and the outcome are unchanged. The outcome no longer rests on an assumption, and 68 or more is a variant that does not decide. With the task code's score the claim would be reproduced, but that depends on sub-009, who left 19 trials unanswered under placebo; without this person that score gives t(11) = 3.235, p = .008 in the high group, and without any other it stays above .05. The outcome is fragile under (a). Leaving out any one of 8 of the 13 high-span people takes the p of .035 to between .052 and .072 (sub-007, t(11) = 1.99), and then none of the three tests is significant. Under b and c some test stays significant whoever is left out.

 fig3a-ospan-kdelta-placebo r = .490, p = .013 (a); .492, .012 (b); .501, .011 (c), against the paper's .357, p = .080. The task code's score gives .357, p = .080, so the paper's absence of a correlation comes from scoring unanswered target probes as -1. The claim would then be reproduced. With the order of participants.tsv r is -.490 and also signif
[... 23 more lines not kept]
```

**Agent**

Round 2 is answered and **no outcome changed**. The verifier agreed with all 33: 24 reproduced, 3 partially reproduced, 6 not reproduced, 0 blocked. Nothing is `proposed`, so no third round is needed. The entry re-ran cleanly with 0 errors, and nothing is committed.

**Corrected**
- **Figure 3A notes:** a misplaced sentence said the claim would be reproduced with the drug order of `participants.tsv`. It would not, and the sentence now refers to the task code's score.
- **Single-person dependence:** with the task code's score, the Figure 3A correlation becomes significant without sub-009, sub-010 or sub-013, not sub-009 alone. For the high-span test, sub-009 is the only such person.
- **Errors at distractor locations:** the match to the paper's printed values depends on one error of sub-008, whose location can't be recovered. The notes, finding 5, the README and the summary now say so.
- **Response codes:** the text now says that the `WM.m` lines sending 200 and 201 are commented out in the deposited copy.
- **Finding 2 (swapped response labels):** severity lowered from `critical` to `major`, as the verifier rated it. Finding 1 (drug order) stays `critical`, with the verifier's agreement.
- **Round-1 record:** the parts of the verifier's reasons I had left out are added.

**Added output**
- **Fragility of `fig2b-group-tests-not-significant`:** under reading (a), leaving out any one of 8 of the 13 high-span people takes p = .035 above .05. Under (b) and (c) the outcome holds whoever is left out.
- **Task code's score alone:** the outcome table now separates this from the switch to the other 12 probes. The score alone would also reproduce `table3-ospan-kdeltadd-subsample`, but not the two Figure 5 claims that fail.
- **Smaller additions:** accuracy by condition is printed, and the drug-order cell now shows everything finding 1 states.

**Not done**
- **Question for a reader:** none added, because the verifier found no misreading of the paper.
- **True drug order:** still unresolved. Only the paper's authors can settle it, and the record asks them.

## End of run

24 turns, 8 minutes, $1.97 at API prices, result: success.
