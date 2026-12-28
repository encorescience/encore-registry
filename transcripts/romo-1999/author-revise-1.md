# romo-1999 · author-revise-1 · run 50992924499

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls -R entries/romo-1999 transcripts/romo-1999 questions paper | head -80; wc docs/protocol.md; cat transcripts/romo-1999/verifier-1-report.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f43fa308-7417-4a17-914d-94494a23243e/tool-results/bl1inwqau.txt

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
Tue Dec 22 06:57:13 UTC 2026
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
entries
executed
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
[... 166 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "limit": 430
}
```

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
15	  it against the paper. Readers never see the dataset's data.
16	- The **author** tests the claims on the dataset. It reads the paper to
17	  understand the claims, but the claims file binds it: it cannot change a
18	  claim's statement, expected values or criterion. A method detail the file
19	  lacks it takes from the paper, citing the passage, and it asks a reader
20	  only when it believes the file misreads the paper.
[... 410 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 431
}
```

```
431	  run. The verifier's re-run and the pull request's checks allow eighty, as a
432	  download from the archive can be slower there; that margin is not for
433	  using. If the analysis
434	  runs many small model fits, limit linear-algebra threads to one.
435	- **Keep it within memory.** The runner has 16 GB of memory and 4 CPUs, shared
436	  with the agent itself. Read a large file as a stream (decompress and iterate
437	  over it, or read the slices needed), not whole into memory; hold one large
438	  file's contents at a time; and run in parallel only as many as fit. A run
439	  that exhausts the memory ends the whole job, with nothing saved: on
440	  2026-11-06 an author run was killed nine times this way, each time on its
441	  full run, by a helper that read four sequencing libraries at once into
442	  lists of lines. The runner now ends the largest Python process when
443	  almost no memory is free: a command that stops with `Terminated` or
444	  `Killed` was using too much, so read less at once before running it again.
445	- **Develop on a subset.** Build and debug each analysis on one or two
446	  sessions, or a few units, and run it on the whole dataset once, when it
447	  works; do not re-run whole notebooks to test a change. Time the subset and
448	  measure its peak memory (`resource.getrusage(resource.RUSAGE_SELF).ru_maxrss`,
449	  in kilobytes on Linux), and estimate the whole. If the estimate is over the
450	  notebook limit, over the time left (see "Time" above), or over 12 GB of
[... 370 more lines not kept]
```

**Agent calls Bash**

```bash
ls attempts/romo-1999* claims/romo* executed | head -40; ls executed/*romo* transcripts/romo-1999 questions/romo* ; cat entries/romo-1999/entry.yaml entries/romo-1999/README.md; wc entries/romo-1999/pwm.py claims/romo* attempts/romo*
```

```
attempts/romo-1999-01.yaml
claims/romo-1999.yaml

executed:
romo-1999
ls: cannot access 'questions/romo*': No such file or directory
executed/romo-1999:
reproduce_romo_1999.ipynb
result.json

transcripts/romo-1999:
author-report.md
author.md
claims-check-report.md
claims-check.md
claims-report.md
claims.md
verifier-1-report.md
verifier-1.md
schema_version: 1
[... 60 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/romo-1999-01.yaml
```

```
schema_version: 3
id: romo-1999-01
datasets:
- archive: crcns
  id: pfc-4
  version: unversioned
  doi: 10.6080/K0V40S4D
  relation: primary
missing_datasets:
- archive: mendeley
  id: 9zd4yhkgb3
  name: Single-neuron spike trains from macaque prefrontal and secondary somatosensory cortex during a
    vibrotactile frequency-discrimination working-memory task (Serrano-Fernandez, Romo and Parga, 2026)
  why: Public (doi:10.17632/9zd4yhkgb3.1, CC BY 4.0) and names this paper as an original publication,
    with PFC and S2 recordings of monkey RR13 and S2 recordings of RR11. The site answers automated file
    requests with a browser check (HTTP 403), and the registry has no reader for Mendeley Data. That RR13
    worked with set A is inferred from the companion paper, not checked in the files.
paper: doi:10.1038/20939
date: '2026-12-22'
entry: romo-1999
[... 360 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,250p claims/romo-1999.yaml
```

**Agent calls Bash**

```bash
sed -n 251,480p claims/romo-1999.yaml
```

```
# Claims for Romo, Brody, Hernandez & Lemus (1999), "Neuronal correlates of parametric working
# memory in the prefrontal cortex", Nature 399, 470-473, on CRCNS:pfc-4.
#
# Text read: the version of record, all four pages (main text, figure legends and Methods). The
# paper cites no supplement and links no code or data deposit, so no code was read. Figures 1b, 1c
# and 3 were read from the PDF, because the text garbles them. The file under paper/ begins with the
# end of another article that shares the first page; nothing here comes from it.
#
# Data the paper used:
# - Four macaques (Macaca mulatta) discriminating two vibrations given in sequence to one fingertip.
#   Base stimulus (500 ms in Figure 1a), delay, comparison stimulus, then key release (KU) and a push
#   button to say whether the comparison was higher or lower than the base.
# - Single neurons from seven microelectrodes in the inferior convexity of the prefrontal cortex
#   (PFC), left hemisphere of three monkeys and right hemisphere of two (Methods).
# - Stimulus set A (first three monkeys), base>comparison in Hz, read from Figure 1b: 10>18, 14>22,
#   18>26, 18>10, 22>30, 22>14, 26>34, 26>18, 30>22, 34>26. 493 neurons judged task-related during
#   recording, 318 of them monotonic in the delay, 260 of those studied with a fixed 3-s delay, and
#   43 also with a 6-s delay.
# - Stimulus set B (a fourth monkey), read from Figure 1c: 10>18, 10>6, 14>22, 14>8, 18>26, 18>10,
#   24>32, 24>16, 30>38, 30>22, 34>44, 34>26. The axis has no tick at 24, 8, 16, 32 or 44 Hz; these
[... 230 more lines not kept]
```

```
quote: the time at which ‘late’ neurons carry the strongest signal about the base stimulus is not
    locked to the beginning of the delay period, but shifts in proportion to the length of the delay
    period, thus anticipating its end
  criterion: Neurons recorded with both a 3-s and a 6-s delay and late in the 3-s runs (rule of
    setb-timing-groups). The paper shows no data and does not define "strongest signal". The readings
    are the delay time at which (a) the slope of the linear fit divided by its standard error, the
    quantity its Methods test, is largest in absolute value, and (b) the slope itself is largest in
    absolute value. Per neuron, the ratio of this time in the 6-s runs to that in the 3-s runs; 1
    means locked to the start of the delay and 2 means proportional. Reproduced when the median ratio
    is nearer 2 than 1, partially reproduced when it is above 1 but nearer 1. The paper gives no test
    and no number of late neurons among the 43.
- id: setb-monotonic-fraction
  statement: With set B, in which the base frequency does not predict the motor act, 85 of 123
    neurons with task-related responses (69%) still had delay firing rates that were significantly
    monotonic functions of the base stimulus frequency.
  source: Main text, page 472, paragraph beginning "Were PFC neurons of the inferior convexity"
  quote: 85 neurons (69%) had firing rates during the delay period that were significantly monotonic
    functions of the base stimulus frequency
  expected:
    quantity: fraction of task-related neurons marked monotonic in the delay, set B
[... 204 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/romo-1999/pwm.py"
}
```

```
1	"""Loading and measures for the prefrontal recordings of CRCNS pfc-4 (vibrotactile discrimination).
2	
3	Romo, Brody, Hernandez & Lemus (1999), Nature 399, 470-473, doi:10.1038/20939.
4	
5	The data set (crcns:pfc-4, version `unversioned`, doi 10.6080/K0V40S4D) is one archive,
6	pfc-4/live/data.tar.gz, with one MATLAB file per run. `load` streams it from the public bucket and
7	reads each file in memory; nothing is written to disk. Times in the files are in milliseconds.
8	
9	Where the parameters come from ("criterion" is claims/romo-1999.yaml, claim setb-monotonic-fraction,
10	which cites the paper's Methods, "Data analysis"; page numbers are the paper's):
11	
12	- Gaussian kernel of 150 ms in the delay and 50 ms in stimulus periods, each period computed apart
13	  from the others and corrected for edge effects: Methods, p. 473, and the criterion.
14	- Linear fit of the mean against base frequency, slope P < 0.01, goodness of fit Q > 0.05, linear or
15	  sigmoidal by the higher Q: Methods, p. 473. The open details (1) to (6) are arguments of `mark`
16	  and `Settings`, with the criterion's first reading as the default.
17	- Four-parameter logistic, division by the kernel's mass inside the period, 10-ms time step: standard
18	  choices named in the criterion.
19	- Early, persistent, late (`timing_group`): main text, p. 472, and criterion of setb-timing-groups.
20	- Soft and hard sigmoid (`soft`): the two operational readings of the criterion of setb-smooth-shape.
[... 464 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dump.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
a,b=int(sys.argv[2]),int(sys.argv[3])
for i,c in enumerate(nb['cells'][a:b],a):
    print(f"\n##### {i} {c['cell_type']} {c['metadata'].get('tags','')} {c.get('id')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain','')
        print('--- OUT\n'+''.join(t))
E
python3 $TMPDIR/dump.py executed/romo-1999/reproduce_romo_1999.ipynb 0 16
```

```
##### 0 markdown  m-header
# Reproducing Romo et al. (1999) from CRCNS pfc-4

Paper. Romo R, Brody CD, Hernandez A, Lemus L (1999). Neuronal correlates of parametric working memory in the
prefrontal cortex. *Nature* 399, 470-473. [doi:10.1038/20939](https://doi.org/10.1038/20939). The claims file
(`claims/romo-1999.yaml`) was written from the version of record: main text, legends and Methods.

Data set. CRCNS pfc-4, [doi:10.6080/K0V40S4D](https://doi.org/10.6080/K0V40S4D), version `unversioned`. CRCNS data
sets have no versions and the paper cites none, so the files in the public bucket today are used. They were read from
`pfc-4/live/data.tar.gz`, MD5 `a8b1607706ee9cf04f7832b6f602655b` in the data set's `checksums.md5`, so that a later
change can be detected. The archive is streamed; nothing is written to disk.

What it holds. 267 runs of two monkeys, RR014 and RR015, all with a 3-s delay. 205 runs use the paper's stimulus set B
and six, all of RR014, use set A. RR014 matches the performance the paper prints for its fourth monkey (Figure 1c).
The recordings of the first three monkeys are not here.

Method. The marking procedure (spike densities, line and sigmoid fitted to the mean rate against base frequency at each
time of the delay) is in `pwm.py`, whose docstring says where each parameter comes from. The claims file names two
readings for each detail the paper leaves open; every one is run.

[... 377 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py executed/romo-1999/reproduce_romo_1999.ipynb 16 29
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py executed/romo-1999/reproduce_romo_1999.ipynb 29 36
```

```
##### 16 markdown  m-r-perfB
**Result: reproduced.** In RR014 all 12 pairs are within 10% of the printed value under both readings; pooled over trials the
largest difference is 2.5 points and the mean 0.5 (r = 0.99). RR015 has 9 of 12 pairs within 10%, with a mean difference of
6.0 points. RR014 is therefore the likely fourth monkey of the paper. The paper does not name it, so this is an inference.

##### 17 markdown  m-c-perfA
## Performance with set A (fig1b-seta-performance)

> With stimulus set A performance was 91 to 97% correct per base and comparison pair.

The paper's values come from its first three monkeys. The only set A trials here are 452 of RR014.

##### 18 code ['claim:fig1b-seta-performance'] c11
seta = trials[trials.set == "A"]
p = performance(seta, PAPER_A)
print(f"Set A: {seta.file.nunique()} runs, {len(seta)} trials, monkeys {seta.monkey.unique().tolist()}"); print(p.T.round(1).to_string())
print("Binomial standard error of the pooled values (points):", (100 * np.sqrt(p.pooled / 100 * (1 - p.pooled / 100) / p.trials)).round(1).tolist())
for reading in ("pooled", "sessions"):
    inside = (p[reading] - p.paper).abs() <= .1 * p.paper
    print(f"{reading}: {inside.sum()} of 10 pairs within 10%; outside: {[k for k in p.index if not inside[k]]}")
[... 192 more lines not kept]
```

```
##### 29 code ['claim:shuffle-false-positive-rate'] c16
rows = []
for m in MONKEYS + ("A",):
    r = select("main", m); k = r[r.marked]
    rows.append({"neurons": "set A" if m == "A" else "set B, " + m, "marked": len(k), **{f"seed +{1000 * i}": shuffled_share(k, i) for i in range(5)}})
print("Main reading: share of the marked neurons marked again after shuffling (paper 0.04, tolerance 0.022):")
print(pd.DataFrame(rows).round(3).to_string(index=False))
print("\nOther readings, claim's seed:")
print(marking.pivot(index="reading", columns="monkey", values="shuffled, marked neurons").loc[list(results)].round(3).to_string())
print("\nEvery reading, five seeds: lowest, mean and highest share, and seeds within 0.04 +- 0.022:")
rows = []
for name in pwm.READINGS:
    for m in MONKEYS:
        k = select(name, m); k = k[k.marked]; v = np.array([shuffled_share(k, i) for i in range(5)])
        rows.append((name, m, len(k), v[0], v.min(), v.mean(), v.max(), int((abs(v - .04) <= .022).sum())))
print(pd.DataFrame(rows, columns=["reading", "monkey", "marked", "claim's seed", "lowest", "mean", "highest", "seeds within"]).round(3).to_string(index=False))
r = select("main", "both"); r = r.assign(sh=[np.mean([x[i]["marked"] for i in range(5)]) for x in r.shuffled],
        times=[np.mean([x[i]["share_of_times"] for i in range(5)]) for x in r.shuffled], bin=pd.cut(r.min_trials, [1, 4, 6, 8, 11, 15, 19, 30]))
print("\nMain reading, all set B neurons, mean of five shuffles, by the fewest trials per base frequency:")
print(r.groupby(["monkey", "bin"], observed=True).agg(neurons=("sh", "size"), shuffled_marked=("sh", "mean"), share_of_times=("times", "mean"), marked=("marked", "mean")).round(3).to_string())
[... 278 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py executed/romo-1999/reproduce_romo_1999.ipynb 36 60
```

```
<persisted-output>
Output too large (47.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f43fa308-7417-4a17-914d-94494a23243e/tool-results/b1zg0y4al.txt

Preview (first 2KB):
##### 36 code ['claim:setb-encodes-base-not-motor'] c21
rows = []
for name in results:
    for m in MONKEYS:
        r = select(name, m)
        for i in (range(5) if name in pwm.READINGS else range(1)):
            k = i + (5 if name in pwm.READINGS else 1)    # the shuffles made with this claim's seeds
            rows.append((name, m, f"+{1000 * i}", len(r), r.marked.mean(), shuffled_share(r, k), (r.group == "late").mean(), shuffled_share(r, k, "late")))
enc = pd.DataFrame(rows, columns=["reading", "monkey", "seed", "neurons", "monotonic", "shuffled", "late", "late, shuffled"])
enc["both exceed"] = (enc.monotonic > enc.shuffled) & (enc.late > enc["late, shuffled"])
print("Main reading, each seed:"); print(enc[enc.reading == "main"].round(3).to_string(index=False))
short = enc.groupby(["reading", "monkey"], sort=False).agg(seeds=("seed", "size"), monotonic=("monotonic", "first"), shuffled_max=("shuffled", "max"),
        late=("late", "first"), late_shuffled_mean=("late, shuffled", "mean"), late_shuffled_max=("late, shuffled", "max"), seeds_where_both_exceed=("both exceed", "sum"))
print("\nEvery reading and variant:"); print(short.round(3).to_string())
--- OUT
Main reading, each seed:
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py executed/romo-1999/reproduce_romo_1999.ipynb 36 43 | cut -c1-900 | head -230
```

```
##### 36 code ['claim:setb-encodes-base-not-motor'] c21
rows = []
for name in results:
    for m in MONKEYS:
        r = select(name, m)
        for i in (range(5) if name in pwm.READINGS else range(1)):
            k = i + (5 if name in pwm.READINGS else 1)    # the shuffles made with this claim's seeds
            rows.append((name, m, f"+{1000 * i}", len(r), r.marked.mean(), shuffled_share(r, k), (r.group == "late").mean(), shuffled_share(r, k, "late")))
enc = pd.DataFrame(rows, columns=["reading", "monkey", "seed", "neurons", "monotonic", "shuffled", "late", "late, shuffled"])
enc["both exceed"] = (enc.monotonic > enc.shuffled) & (enc.late > enc["late, shuffled"])
print("Main reading, each seed:"); print(enc[enc.reading == "main"].round(3).to_string(index=False))
short = enc.groupby(["reading", "monkey"], sort=False).agg(seeds=("seed", "size"), monotonic=("monotonic", "first"), shuffled_max=("shuffled", "max"),
        late=("late", "first"), late_shuffled_mean=("late, shuffled", "mean"), late_shuffled_max=("late, shuffled", "max"), seeds_where_both_exceed=("both exceed", "sum"))
print("\nEvery reading and variant:"); print(short.round(3).to_string())
--- OUT
Main reading, each seed:
reading monkey  seed  neurons  monotonic  shuffled  late  late, shuffled  both exceed
   main  RR014    +0      310      0.506     0.216 0.094           0.077         True
   main  RR014 +1000      310      0.506     0.213 0.094           0.100        False
   main  RR014 +2000      310      0.506     0.174 0.094           0.058         True
[... 181 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py executed/romo-1999/reproduce_romo_1999.ipynb 43 47 | head -260
```

```
##### 43 markdown  m-r-fig2
**Result: reproduced.** With set B, 23 positive and 5 negative neurons of RR014 meet both thresholds with a soft sigmoid by rule
(a), and 17 and 5 by rule (b); after shuffling none does. RR015 has 23 and 36 by rule (a), 3 and 0 after shuffling. Every
reading gives neurons of both signs. The set A runs have none that is positive under the main reading, so the claim rests on
set B neurons, which are not the paper's examples.

##### 44 markdown  m-c-fig3
## Both signs in each timing group (fig3af-both-signs-per-group)

> Each timing group, early, persistent and late, contains both positive and negative monotonic neurons.

##### 45 code ['claim:fig3af-both-signs-per-group'] c24
rows = []
for name in results:
    for m in ("A",) + MONKEYS:
        r = select(name, m); k = r[r.marked]
        for kind in ("true",) + (("shuffled (mean of 5)",) if name == "main" else ()):
            row = {"reading": name, "set": m if m == "A" else "B, " + m, "labels": kind}
            for g in ("early", "persistent", "late"):
                for s in ("positive", "negative"):
[... 75 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py executed/romo-1999/reproduce_romo_1999.ipynb 47 60; cat executed/romo-1999/result.json | head -40; cat transcripts/romo-1999/author-report.md; date -u
```

```
##### 47 markdown  m-c-fig3g
## Number of neurons with signal over the delay (fig3g-signal-time-course)

> The number of neurons carrying a significant monotonic signal falls after the start of a fixed 3-s delay and rises markedly
> towards its end, with a maximum of 105 in the first second, a minimum of 45 in the middle second and a maximum of 106 in the
> last second.

##### 48 code ['claim:fig3g-signal-time-course'] c25
def three(course):
    k = len(course) // 3
    return course[:k].max(), course[k:2 * k].min(), course[2 * k:].max()


def masks(r, pick=None):
    size = len(next(m for m in r["mask"] if isinstance(m, np.ndarray)))
    return np.array([(m if isinstance(m, np.ndarray) else np.zeros(size, bool)) for m in (r["mask"] if pick is None else [x[pick]["mask"] for x in r.shuffled])])


rows, courses = [], {}
for name, s in (pwm.READINGS | pwm.VARIANTS).items():
[... 259 more lines not kept]
```

**Agent calls Bash**

```bash
cat questions/README.md | head -60; python3 - <<'E'
import json
s=json.load(open('schemas/'+[f for f in __import__('os').listdir('schemas') if 'attempt' in f][0]))
print(json.dumps(s.get('properties',{}).get('verifications') ,indent=1)); print(list(s.get('$defs',{}))); print(json.dumps(s.get('properties',{}).get('outcomes'))[:3500])
E
f=$(grep -l "round: 1" attempts/*.yaml | tail -3); echo $f; awk '/^verifications:/{p=1} p' $(echo $f | cut -d' ' -f1) | head -70; grep -n "depends_on\|blocked" tools/entry.py tools/*.py | head -50
```

**Agent calls Bash**

```bash
sed -n '/Data analysis/,$p' paper/10.1038-20939.txt | head -80; grep -n "Forty per cent\|soft\|shuffl" paper/10.1038-20939.txt
```

```
Exit code 143
Command timed out after 1h 0m 0s
# Questions

`<dandiset>.yaml` holds an attempt's questions to a reader: places where the author or a verifier
believes the claims file misreads the paper (docs/protocol.md, "Author", step 1.6, and "Hand over for
verification"), and the reader's answers ("Reader", step 6), which say whether the claims file was
amended and why. Each question has `claim`, `question`, `passage`, `why` (how the misreading could
change the outcome), and, once answered, `answer` and `answered` (a date). Method details the claims
file lacks are not asked here: the author takes them from the paper, and a detail the paper does not
settle is a question for the paper's authors, recorded in the claim's notes and as a
`methods_unavailable` finding in the attempt. Files from before protocol `pilot-11` also hold
questions about method details, asked under the earlier rule.
{
 "type": "array",
 "items": {
  "type": "object",
  "additionalProperties": false,
  "required": [
   "date",
[... 104 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent**

My command hung for an hour: a file search found nothing, so `awk` sat waiting on stdin. I'll guard against empty matches and use short timeouts from here on.

**Agent calls Bash**

```bash
date -u; timeout 20 grep -ln "^verifications:" attempts/*.yaml </dev/null | tail -5; timeout 20 grep -n "depends_on\|blocked\|verif" tools/entry.py </dev/null | head -60
```

```
Tue Dec 22 07:57:35 UTC 2026
attempts/zhong-2026-01.yaml
attempts/zhu-2022-01.yaml
attempts/zhu-2023-02.yaml
attempts/zhuang-2025-01.yaml
attempts/zynudheen-2026-01.yaml
8:    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies
35:`handover` builds what a verifier is given in its first round
267:            for other in c.get("depends_on", []):
325:                report.error(where, f"claim {claim!r} has no outcome; give every claim one, blocked included")
416:        # A verification round's review of a finding points at the finding by its number in the record.
417:        for r, rnd in enumerate(attempt.get("verifications") or [], 1):
420:                    report.error(where, f"verification round {r} reviews finding {item['finding']}, and the record "
425:        for rnd in (attempt.get("verifications") or [])[1:]:
430:            # A claim on data in another archive names where they are, so it is never blocked for missing data,
434:                if outcome.get("blocked_by") == "data_missing":
438:                if outcome.get("outcome") != "blocked" and not attempt.get("inputs"):
441:            if outcome.get("blocked_by") == "dataset_missing" and not attempt.get("missing_datasets"):
442:                report.error(where, f"claim {outcome.get('claim')!r} is blocked for a missing dataset; list the "
444:            verified = agreed.get(outcome.get("claim"))
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
timeout 20 grep -rn "depends_on\|blocked_by" tools/*.py tests </dev/null | head -40; nproc; free -g | head -2; git status --short | head
```

```
tools/agent_run.py:108:                     f'`blocked_by: dataset_missing` (docs/protocol.md).')
tools/build_site.py:425:                "blocked_by": o.get("blocked_by"),
tools/build_site.py:676:                "blocked_by": rng.choice(list(BLOCKED_BY)) if outcome == "blocked" else None,
tools/build_site.py:1192:            "blocked_by": sorted({o["blocked_by"] for o in outcomes if o["blocked_by"]}),
tools/build_site.py:1234:                               "outcome": o["outcome"], "blocked_by": o["blocked_by"], "notes": o["notes"],
tools/build_site.py:1882:            "blocked_by": sorted({o["blocked_by"] for o in outcomes if o["blocked_by"]}),
tools/build_site.py:2060:    blocked = f'<span class="why">{e(BLOCKED_BY.get(o["blocked_by"], o["blocked_by"]))}</span>' \
tools/build_site.py:2061:        if o["blocked_by"] else ""
tools/build_site.py:2565:            blocked[c["blocked_by"]] = blocked.get(c["blocked_by"], 0) + 1
tools/build_site.py:2583:                  ordered(blocked, BLOCKED_BY, lambda k: f"../papers/?blocked_by={k}"),
tools/build_site.py:2764:            blocked[c["blocked_by"]] = blocked.get(c["blocked_by"], 0) + 1
tools/build_site.py:3019:                reasons[o["blocked_by"]] = reasons.get(o["blocked_by"], 0) + 1
tools/build_site.py:3857:        {"def": "blocked_by", "title": "Blocked reasons", "fields": "<code>blocked_by</code>",
tools/build_site.py:4061:               f"  | jq '.outcomes[] | select(.claim == \"{example['claim']}\") | {{outcome, blocked_by, notes}}'",
tools/build_site.py:4066:               '        shown = {key: outcome[key] for key in ("outcome", "blocked_by", "notes")}\n'
tools/build_site.py:4613:                   ("has", "Has a claim that is"), ("blocked_by", "Has a claim blocked by"), ("tier", "Cross-check"),
tools/build_site.py:4671:            "blocked_by": {**BLOCKED_BY, "(none)": "No blocked claim"},
tools/build_site.py:5466:                reasons[o["blocked_by"]] = reasons.get(o["blocked_by"], 0) + 1
tools/build_sit
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/patch1.py <<'E'
p='entries/romo-1999/pwm.py'; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep("import io\nimport tarfile","import hashlib\nimport io\nimport itertools\nimport tarfile")
rep('''def load() -> tuple[pd.DataFrame, dict]:
    """All trials (one row each) and all spike trains, {(file, row): [9 arrays of ms]}."""
''','''class _Hashed:
    """A stream that hashes what is read from it."""

    def __init__(self, raw):
        self.raw, self.md5, self.size = raw, hashlib.md5(), 0

    def read(self, n=-1):
        data = self.raw.read(n)
        self.md5.update(data)
        self.size += len(data)
        return data


LOADED = {}      # filled by `load`: MD5 and size of the streamed bytes, each file's header row, one raw example


def load() -> tuple[pd.DataFrame, dict]:
    """All trials (one row each) and all spike trains, {(file, row): [9 arrays of ms]}."""
''')
rep('''    rows, spikes = [], {}
    with tarfile.open(fileobj=response.raw, mode="r|gz") as archive:''','''    rows, spikes = [], {}
    stream = _Hashed(response.raw)
    headers = {}
    with tarfile.open(fileobj=stream, mode="r|gz") as archive:''')
rep('''            region = "/".join(member.name.split("/")[1:-1])
''','''            region = "/".join(member.name.split("/")[1:-1])
            headers[file] = tuple(names)
            LOADED.setdefault("example", (member.name, names, result[1]))
''')
rep('''    trials = pd.DataFrame(rows)
    trials["monkey"]''','''    while stream.read(1 << 20):      # what follows the end of the tar, so that the hash covers every byte
        pass
    LOADED.update(md5=stream.md5.hexdigest(), size=stream.size, headers=headers)
    trials = pd.DataFrame(rows)
    trials["monkey"]''')
rep('''

@njit(cache=False)
def _fit_at''','''

def combinations() -> dict:
    """All 16 combinations of the readings of open details 1 to 4. The criterion runs the readings one at a
    time, so the combined ones are variants; they show whether any reaches the paper's chance rate."""
    out = {}
    for one, two, three, four in itertools.product((False, True), repeat=4):
        name = "+".join(n for n, on in (("1b", one), ("2b", two), ("3b", three), ("4b", four)) if on) or "main"
        out[name] = replace(MAIN, correct_only=one, slope_test="residuals" if two else "sem", literal_dof=three,
                            drop_zero_sem=four)
    return out


@njit(cache=False)
def _fit_at''')
rep('''def summarise(prepared''','''def sign_of(slope, marked) -> str:
    """Criterion of seta-sign: the sign of the slope at the significant times."""
    up, down = (slope[marked] > 0).any(), (slope[marked] < 0).any()
    return "changes" if up and down else "positive" if up else "negative"


def fano(p: "Prepared") -> float:
    """Variance over mean of the delay spike count within base frequencies (1 for a Poisson unit)."""
    counts = np.array([len(p.neuron.trains[i]) for i in np.flatnonzero(p.keep)])
    if counts.sum() == 0:
        return np.nan
    within = sum(((counts[p.base == f] - counts[p.base == f].mean()) ** 2).sum() for f in p.freqs)
    return within / (len(counts) - len(p.freqs)) / counts.mean()


def summarise(prepared''')
rep('''        up, down = (f["slope"][m] > 0).any(), (f["slope"][m] < 0).any()
        row["sign"] = "changes" if up and down else "positive" if up else "negative"
''','''        row["sign"] = sign_of(f["slope"], m)
''')
rep('''        row["wilcoxon_p"] = first_last_test(p)
''','''        row["wilcoxon_p"], row["fano"] = first_last_test(p), fano(p)
''')
rep('''                 "group": timing_group(p.times, m) if m.any() else None,''','''                 "group": timing_group(p.times, m) if m.any() else None,
                 "sign": sign_of(f["slope"], m) if m.any() else None,''')
rep('''def time_course(masks''','''def untuned_units(n: int, trials: int, rate: float, gain_cv: float, rng) -> list[Neuron]:
    """Synthetic Poisson units whose rate does not depend on the base frequency, `trials` per set B base
    frequency. With gain_cv > 0 each trial's rate is multiplied by a gamma variable of mean 1 and that
    coefficient of variation. A control of the marking procedure, not data."""
    base = np.repeat(np.array([10, 14, 18, 24, 30, 34.0]), trials)
    k = len(base)
    out = []
    for i in range(n):
        gain = rng.gamma(1 / gain_cv ** 2, gain_cv ** 2, k) if gain_cv else np.ones(k)
        trains = [np.sort(rng.uniform(0, DELAY_S, c)) for c in rng.poisson(rate * DELAY_S * gain)]
        out.append(Neuron(f"synthetic{i}", 1, "none", "none", "B", "none", base, np.ones(k, bool), np.ones(k, bool),
                          trains, np.full(k, DELAY_S)))
    return out


def time_course(masks''')
open(p,'w').write(s)
E
python3 $TMPDIR/patch1.py; ls -a ~ 2>/dev/null | head -30; which uv python3.13 python; sed -n '/def cmd_run\|def run/,/^def /p' tools/entry.py | head -120
```

```
.
..
.bash_aliases
.bash_login
.bash_logout
.bash_profile
.bashrc
.bunfig.toml
.cache
.cargo
.claude
.claude-custom-oauth.json
.claude-local-oauth.json
.claude-staging-oauth.json
.claude.json
.composer
.config
.docker
.dotnet
.ghcup
[... 72 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q --python 3.13 venv && uv pip install -q --python venv/bin/python -r $OLDPWD/entries/romo-1999/requirements.lock.txt && echo ok; cd $OLDPWD
cat > $TMPDIR/base.py <<'E'
import sys,json,pickle,os,time
sys.path.insert(0,'entries/romo-1999')
import matplotlib; matplotlib.use('Agg')
nb=json.load(open('entries/romo-1999/reproduce_romo_1999.ipynb')); src={c['id']:''.join(c['source']) for c in nb['cells']}
exec(src['c01'])
population, dropped = pwm.neurons(trials, spikes)
exec(src['c10'].split("fig, ax")[0])
exec(src['c14'])
pickle.dump((trials,population,results,dict(pwm.LOADED)),open(os.environ['TMPDIR']+'/st.pkl','wb'))
print(pwm.LOADED['md5'],pwm.LOADED['size'])
E
time timeout 900 $TMPDIR/venv/bin/python $TMPDIR/base.py 2>&1 | tail -50; date -u
```

```
ok
pooled      91.7    95.9    97.2    96.2    97.9    97.8    96.2    96.7    96.3    93.3    93.4    92.3
sessions    91.2    95.9    97.5    96.0    98.0    97.5    95.7    96.5    96.1    92.8    93.6    92.2
trials    1309.0  1023.0  1033.0  1305.0  1027.0  1302.0  1309.0  1032.0  1027.0  1305.0  1025.0  1307.0
  pooled: 9 of 12 pairs within 10%; largest difference 12.2 points; mean absolute difference 6.0; r with the paper 0.71
  sessions: 9 of 12 pairs within 10%; largest difference 12.5 points; mean absolute difference 5.8; r with the paper 0.68
both: 205 runs
              10      14      18      24      30      34      10      14      18      24      30      34
              18      22      26      32      38      44      6       8       10      16      22      26
paper       82.0    89.0    85.0    89.0    94.0    95.0    93.0    91.0    94.0    90.0    89.0    82.0
pooled      87.1    94.0    93.9    94.6    96.4    96.9    94.7    95.1    95.5    92.5    91.2    87.4
sessions    88.6    93.9    94.3    94.5    97.1    96.9    95.2    95.2    95.6    92.1    92.1    88.4
trials    2521.0  1428.0  1437.0  1709.0  1836.0  2108.0  2520.0  1437.0  1430.0  1710.0  1838.0  2117.0
  pooled: 11 of 12 pairs within 10%; largest difference 8.9 points; mean absolute difference 3.8; r with the paper 0.88
  sessions: 11 of 12 pairs within 10%; largest difference 9.3 points; mean absolute difference 4.2; r with the paper 0.88
10 settings in 146 s
Set B. Paper: 85 of 123 neurons (0.69); shuffled 13 of 318 (0.04). The first five are readings, the rest variants.
                   reading monkey  neurons  too few trials  marked  fraction by criterion alone  shuffled, marked neurons  shuffled, all
                      main  RR014      310               0     157     0.506            partial                     0.146          0.165
                      main  RR015      986              10     575     0.583            partial                     0.398          0.357
[... 36 more lines not kept]
```

**Agent**

The hash matches, and every earlier number is unchanged. I've cached the loaded state, so new cells can be tried in seconds.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/cells; cd $TMPDIR/cells
cat > n_header.py <<'E'
# The raw cell array `result` as deposited: its header row, one data row, and whether every file has the same header.
path, names, first = pwm.LOADED["example"]
print("File", path)
for name, value in zip(names, first):
    print(f"  {name:7s} {'cell array ' + str(value.shape) if name == 'spikes' else np.asarray(value).ravel().tolist()}")
print("Different header rows over the", len(pwm.LOADED["headers"]), "files:", len(set(pwm.LOADED["headers"].values())))
E
cat > n_combo.py <<'E'
# The readings of open details 1 to 4 combined (variants: the criterion runs them one at a time against the main reading).
setb_units = [n for n in population if n.set == "B"]
single = dict(zip(("main", "1b", "2b", "3b", "4b"), pwm.READINGS))
rows = []
for name, s in pwm.combinations().items():
    r = pd.concat([select(single[name], m) for m in ("RR014", "RR015")]) if name in single else pwm.analyse(setb_units, s, FPR)
    r = r[r.enough]
    for m in MONKEYS:
        q = r[r.monkey.eq(m) | (m == "both")]; k = q[q.marked]; v = [shuffled_share(k, i) for i in range(5)]
        rows.append({"combination": name, "monkey": m, "fraction": q.marked.mean(), "shuffled": v[0], "lowest": min(v), "highest": max(v)})
combined = pd.DataFrame(rows)
print("Fraction marked, and share of the marked neurons marked again after shuffling (claim's seed, and range over five seeds):")
print(combined.pivot(index="combination", columns="monkey").swaplevel(axis=1).sort_index(axis=1, level=0, sort_remaining=False).round(3).to_string())
print("Combinations, monkeys and seeds whose shuffled share is within 0.04 +- 0.022:", int((combined.lowest <= .062).sum()), "of", len(combined), "rows have one or more seeds;",
      "largest fraction among them:", combined[combined.lowest <= .062].fraction.max())
E
cat > n_why.py <<'E'
# Why the chance rate differs between the monkeys. All set B neurons, main reading, mean of five shuffles, by the delay rate
# and by the Fano factor of the delay count (variance over mean within base frequencies; 1 for a Poisson unit).
r = select("main", "both"); r = r.assign(sh=[np.mean([x[i]["marked"] for i in range(5)]) for x in r.shuffled])
r["rate_bin"] = pd.cut(r.rate, [-1, 2, 5, 10, 20, 100]); r["fano_bin"] = pd.cut(r.fano, [-1, 1, 2, 4, 8, 1000])
for column, title in (("rate_bin", "delay rate (spikes/s)"), ("fano_bin", "Fano factor")):
    t = r.groupby([column, "monkey"], observed=True).sh.agg(["size", "mean"]).unstack()
    print(f"\nShuffled share marked, by {title}:"); print(t.round(3).to_string())
print("\nMedian by monkey:"); print(r.groupby("monkey")[["rate", "fano", "min_trials"]].median().round(2).to_string())
print("Spearman correlation of the shuffled share with:", {c: round(stats.spearmanr(r.sh, r[c], nan_policy="omit").statistic, 2) for c in ("rate", "fano", "min_trials", "usable")})
same = r[r.min_trials.between(9, 15)]
print("Neurons with 9 to 15 trials per base frequency at least:"); print(same.groupby("monkey").agg(neurons=("sh", "size"), shuffled=("sh", "mean"), rate=("rate", "median"), fano=("fano", "median"), usable=("usable", "mean")).round(3).to_string())
# The same procedure on synthetic Poisson units with no tuning, 200 per condition.
rng = np.random.default_rng(pwm.seed("shuffle-false-positive-rate", 2))
rows = []
for cv in (0, .4):
    for k in (5, 10, 20):
        for rate_hz in (3, 10, 30):
            units = pwm.untuned_units(200, k, rate_hz, cv, rng)
            rows.append({"trial-to-trial gain, CV": cv, "trials": k, "rate": rate_hz} | {
                name: pwm.analyse(units, pwm.READINGS[name]).marked.mean() for name in ("main", "2b t test on residuals")})
print("\nSynthetic untuned Poisson units, share marked monotonic (200 units each):"); print(pd.DataFrame(rows).round(3).to_string(index=False))
E
cat > n_beyond.py <<'E'
# How far false positives distort the signs and timing groups: the same shares among neurons marked after shuffling
# (all neurons shuffled, five seeds pooled), and the number of neurons in each class, true labels against shuffled.
rows = []
for name in ("main", "2b t test on residuals"):
    for m in MONKEYS:
        r = select(name, m); k = r[r.marked]; sh = pd.DataFrame([x[i] for x in r.shuffled for i in range(5) if x[i]["marked"]])
        for what, classes in (("sign", ("positive", "negative", "changes")), ("group", ("early", "persistent", "late", "none"))):
            for c in classes:
                rows.append({"reading": name, "monkey": m, "class": c, "share, true": (k[what] == c).mean(), "share, shuffled": (sh[what] == c).mean(),
                             "neurons, true": int((k[what] == c).sum()), "neurons, shuffled": (sh[what] == c).sum() / 5})
print(pd.DataFrame(rows).round(3).to_string(index=False))
E
cat > n_400.py <<'E'
rows = []
for m in ("RR014", "RR015"):
    r = select("main", m)
    for g in ("early", "persistent", "late"):
        for s in ("positive", "negative"):
            hit = [sum(x[i]["longest"] >= 40 and x[i]["group"] == g and x[i]["sign"] == s for x in r.shuffled) for i in range(5)]
            anyd = [sum(x[i]["group"] == g and x[i]["sign"] == s for x in r.shuffled) for i in range(5)]
            k = r[r.marked & (r.group == g) & (r.sign == s)]
            rows.append({"monkey": m, "group": g, "sign": s, "true": len(k), "shuffled, mean of 5": np.mean(anyd), "true, 400 ms": int((k.longest >= 40).sum()), "shuffled, 400 ms": np.mean(hit)})
print("\nMain reading, set B, neurons per combination against shuffled labels:"); print(pd.DataFrame(rows).round(1).to_string(index=False))
E
cat > n_3g.py <<'E'
# Reading (a) against its tolerances, how much 25 neurons can say, and reading (b) without the runs that may repeat units.
def inside(shares):
    return bool(np.all(np.abs(np.asarray(shares) - [.404, .173, .408]) <= np.array([.04, .017, .041]) + 1e-12))


rows = []
for name, s in (pwm.READINGS | pwm.VARIANTS).items():
    r = select(name, "A")
    for width in ((.05, .1) if name == "main" else (.05,)):
        shares = [v / r.marked.sum() for v in three(pwm.time_course(masks(r), s.times(), width))]
        rows.append((name, width, int(r.marked.sum()), *shares, inside(shares)))
print("Reading (a), set A alone, against 0.404 +- 0.040, 0.173 +- 0.017, 0.408 +- 0.041:")
print(pd.DataFrame(rows, columns=["reading", "bin (s)", "marked", "first", "middle", "last", "all three within"]).round(3).to_string(index=False))
times = pwm.MAIN.times()
r = select("main", "A"); own = masks(r[r.marked]); other = masks(select("main", "both").query("marked"))
print("\nShare of 2000 draws of 25 neurons whose three shares are all within tolerance, for five seeds:")
for label, source, replace in (("the 25 set A neurons, drawn with replacement", own, True), ("25 of the 732 marked set B neurons", other, False)):
    share = []
    for extra in (0, 1000, 2000, 3000, 4000):
        rng = np.random.default_rng(pwm.seed("fig3g-signal-time-course", extra))
        share.append(np.mean([inside([v / 25 for v in three(pwm.time_course(source[rng.choice(len(source), 25, replace)], times))]) for _ in range(2000)]))
    print(f"  {label}: {np.round(share, 3).tolist()}")
print("  all 732 marked set B neurons:", np.round([v / len(other) for v in three(pwm.time_course(other, times))], 3).tolist())
b_sessions = set(select("main", "both").session)
r = select("main", "A"); apart = r[~r.session.isin(b_sessions)]
print(f"\nSet A runs in a session that also has a set B run: {sorted(set(r[r.session.isin(b_sessions)].file))}")
for label, q in (("A and B without those set A runs", pd.concat([apart, select("main", "both")])), ("set B alone, both monkeys", select("main", "both"))):
    print(f"  {label}: {q.marked.sum()} marked, max first, min middle, max last second {[int(v) for v in three(pwm.time_course(masks(q), times))]}")
E
cat > n_time.py <<'E'
print("\nReading (b) on shuffled labels (five seeds pooled): share not persistent among the neurons marked by chance, main reading:")
for m in ("A",) + MONKEYS:
    groups = [x[i]["group"] for x in select("main", m).shuffled for i in range(5) if x[i]["marked"]]
    print(f"  {m if m == 'A' else 'B, ' + m}: {np.mean([g != 'persistent' for g in groups]):.3f} of {len(groups)}")
E
cd - >/dev/null
cat > $TMPDIR/proto.py <<'E'
import sys,os,pickle,json,time
sys.path.insert(0,'entries/romo-1999')
import numpy as np,pandas as pd
from scipy import stats
import pwm
T=os.environ['TMPDIR']
trials,population,results,L=pickle.load(open(T+'/st.pkl','rb')); pwm.LOADED.update(L)
nb=json.load(open('entries/romo-1999/reproduce_romo_1999.ipynb')); src={c['id']:''.join(c['source']) for c in nb['cells']}
FPR=[pwm.seed("shuffle-false-positive-rate",k) for k in (0,1000,2000,3000,4000)]
MONKEYS=("RR014","RR015","both")
c=src['c14']; exec(c[c.index('def select'):c.index('rows = []')])
c=src['c25']; exec(c[:c.index('rows, courses')])
if 'n_combo' in sys.argv:
    population=[n for n in population if n.set=='B'][::12]
    results={k:results[k] for k in results}
for n in sys.argv[1:]:
    t=time.time(); print('=====',n); exec(open(f'{T}/cells/{n}.py').read()); print('sec',time.time()-t)
E
P=$TMPDIR/venv/bin/python
(timeout 300 $P $TMPDIR/proto.py n_header n_beyond n_400 n_3g n_time > $TMPDIR/o1 2>&1 &  timeout 300 $P $TMPDIR/proto.py n_why > $TMPDIR/o2 2>&1 & timeout 300 $P $TMPDIR/proto.py n_combo > $TMPDIR/o3 2>&1 & wait); cat $TMPDIR/o1 $TMPDIR/o2 $TMPDIR/o3; date -u
```

```
===== n_header
File data/rr014/prefront/R14002_001.mat
  class   [2]
  trial   [1]
  hit     [1]
  f1      [34]
  f2      [44]
  spikes  cell array (1, 9)
  PD      [498.1]
  KD      [1182.9]
  SO1     [3071.1]
  SO2     [6571.1]
  SF1     [3571.1]
  SF2     [7071.1]
  KU      [7421.5]
  PU      [7657.1]
  PK      [7657.1]
  RW      [7657.1]
  of1     [34]
  of2     [0]
[... 182 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/patch2.py <<'E'
p='entries/romo-1999/pwm.py'; s=open(p).read()
a=s.index("def untuned_units"); b=s.index("def time_course")
s=s[:a]+'''def untuned_units(bases, rates, gain_cv: float, rng) -> list[Neuron]:
    """Synthetic Poisson units whose rate does not depend on the base frequency, one per entry of `bases`
    (its trials' base frequencies) and `rates` (spikes/s). With gain_cv > 0 each trial's rate is multiplied
    by a gamma variable of mean 1 and that coefficient of variation. A control of the procedure, not data."""
    out = []
    for i, (base, rate) in enumerate(zip(bases, rates)):
        k = len(base)
        gain = rng.gamma(1 / gain_cv ** 2, gain_cv ** 2, k) if gain_cv else np.ones(k)
        trains = [np.sort(rng.uniform(0, DELAY_S, c)) for c in rng.poisson(rate * DELAY_S * gain)]
        out.append(Neuron(f"synthetic{i}", 1, "none", "none", "B", "none", base, np.ones(k, bool), np.ones(k, bool),
                          trains, np.full(k, DELAY_S)))
    return out


'''+s[b:]
open(p,'w').write(s)
E
python3 $TMPDIR/patch2.py
cd $TMPDIR/cells
cat > n_why.py <<'E'
# Why the chance rate differs between the monkeys. All set B neurons, main reading, mean of five shuffles, by the delay rate,
# by the Fano factor of the delay count (variance over mean within base frequencies; 1 for a Poisson unit) and by all trials.
r = select("main", "both"); r = r.assign(sh=[np.mean([x[i]["marked"] for i in range(5)]) for x in r.shuffled])
r["rate_bin"] = pd.cut(r.rate, [-1, 2, 5, 10, 20, 100]); r["fano_bin"] = pd.cut(r.fano, [-1, 1, 2, 4, 8, 1000]); r["trial_bin"] = pd.cut(r.trials, [0, 48, 72, 96, 120, 160, 400])
for column, title in (("rate_bin", "delay rate (spikes/s)"), ("fano_bin", "Fano factor"), ("trial_bin", "trials of the neuron")):
    t = r.groupby([column, "monkey"], observed=True).sh.agg(["size", "mean"]).unstack()
    print(f"\nShuffled share marked, by {title}:"); print(t.round(3).to_string())
print("\nMedian by monkey:"); print(r.groupby("monkey")[["rate", "fano", "min_trials", "trials"]].median().round(2).to_string())
print("Trials per base frequency, share of all set B trials:"); print(pd.crosstab(setb.monkey, setb.f1, normalize="index").round(3).to_string())
# The same procedure on synthetic untuned Poisson units. (1) One unit per recorded neuron, with that neuron's own trials per base
# frequency and mean delay rate. (2) 200 units per condition with equal trials per base frequency.
rng = np.random.default_rng(pwm.seed("shuffle-false-positive-rate", 2))
unit = {n.key: n for n in population}
rows = []
for m in ("RR014", "RR015"):
    q = r[r.monkey == m]; bases = [unit[k].base[unit[k].recorded] for k in zip(q.file, q.electrode)]
    rows.append({"monkey": m, "recorded, shuffled": q.sh.mean()} | {f"synthetic, gain CV {cv}": pwm.analyse(pwm.untuned_units(bases, q.rate, cv, rng)).marked.mean() for cv in (0, .4)})
print("\nShare marked, recorded neurons with shuffled labels against synthetic untuned units with the same trials and rates:"); print(pd.DataFrame(rows).round(3).to_string(index=False))
rows = []
for cv in (0, .4):
    for k in (5, 10, 20):
        for hz in (3, 10, 30):
            units = pwm.untuned_units([np.repeat(x, k)] * 200, [hz] * 200, cv, rng)
            rows.append({"gain CV": cv, "trials per frequency": k, "rate": hz} | {name: pwm.analyse(units, pwm.READINGS[name]).marked.mean() for name in ("main", "2b t test on residuals")})
print("\nSynthetic untuned units, share marked (200 per row):"); print(pd.DataFrame(rows).round(3).to_string(index=False))
E
cat >> n_beyond.py <<'E'
# Timing groups with a least duration of the significant times (not a reading), and under the combined readings' settings above.
rows = []
for ms in (10, 100, 200, 300, 400, 500):
    for m in MONKEYS:
        r = select("main", m); k = r[r.marked & (r.longest * 10 >= ms)]; e, p, l = ((k.group == g).mean() for g in ("early", "persistent", "late"))
        rows.append({"least duration (ms)": ms, "monkey": m, "marked": len(k), "early": e, "persistent": p, "late": l, "positive": (k.sign == "positive").mean(), "negative": (k.sign == "negative").mean(),
                     "early > persistent > late": e > p > l})
print("\nWith a least duration of the significant times (a variant, not a reading):"); print(pd.DataFrame(rows).round(3).to_string(index=False))
E
sed -i 's/, and under the combined readings. settings above//' n_beyond.py
sed -i 's/range(2000)/range(1000)/; s/Share of 2000 draws/Share of 1000 draws/' n_3g.py
python3 - <<'E'
s=open('n_combo.py').read()
i=s.index('print("Combinations, monkeys')
s=s[:i].replace('"lowest": min(v), "highest": max(v)})','"lowest": min(v), "highest": max(v), "within": sum(abs(x - .04) <= .022 for x in v)})').replace('combined.pivot(','combined.drop(columns="within").pivot(')+'''print("Seeds, of five, whose share is within 0.04 +- 0.022:", int(combined.within.sum()), "over all", len(combined), "rows; lowest share anywhere:", round(combined.lowest.min(), 3))
print("Fraction marked under the t test on residuals (2b, alone or combined), lowest and highest:", combined[combined.combination.str.contains("2b")].fraction.agg(["min", "max"]).round(3).tolist())
'''
open('n_combo.py','w').write(s)
E
cd - >/dev/null
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/proto.py'; s=open(p).read()
s=s.replace("if 'n_combo'","setb=trials[trials.set=='B']; x=np.array([10,14,18,24,30,34.0])\nif 'n_combo'").replace("[::12]","[::40]")
open(p,'w').write(s)
E
P=$TMPDIR/venv/bin/python
(timeout 200 $P $TMPDIR/proto.py n_beyond > $TMPDIR/o1 2>&1 &  timeout 200 $P $TMPDIR/proto.py n_why > $TMPDIR/o2 2>&1 & timeout 200 $P $TMPDIR/proto.py n_combo > $TMPDIR/o3 2>&1 & wait); tail -22 $TMPDIR/o1; cat $TMPDIR/o2; tail -5 $TMPDIR/o3; date -u
```

```
With a least duration of the significant times (a variant, not a reading):
 least duration (ms) monkey  marked  early  persistent  late  positive  negative  early > persistent > late
                  10  RR014     157  0.299       0.357 0.185     0.618     0.293                      False
                  10  RR015     575  0.270       0.193 0.323     0.414     0.471                      False
                  10   both     732  0.276       0.228 0.294     0.458     0.433                      False
                 100  RR014     143  0.294       0.392 0.168     0.615     0.287                      False
                 100  RR015     516  0.246       0.215 0.333     0.401     0.477                      False
                 100   both     659  0.256       0.253 0.297     0.448     0.436                      False
                 200  RR014     120  0.283       0.458 0.150     0.650     0.250                      False
                 200  RR015     417  0.223       0.261 0.329     0.398     0.470                      False
                 200   both     537  0.236       0.305 0.289     0.454     0.421                      False
                 300  RR014      99  0.222       0.556 0.141     0.636     0.253                      False
                 300  RR015     314  0.188       0.318 0.331     0.401     0.490                      False
                 300   both     413  0.196       0.375 0.286     0.458     0.433                      False
                 400  RR014      85  0.176       0.624 0.129     0.671     0.235                      False
                 400  RR015     249  0.153       0.369 0.325     0.398     0.498                      False
                 400   both     334  0.159       0.434 0.275     0.467     0.431                      False
                 500  RR014      73  0.137       0.671 0.123     0.685     0.247                      False
                 500  RR015     194  0.108       0.448 0.299     0.392     0.500         
[... 87 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ins.py <<'E'
import json,os
p='entries/romo-1999/reproduce_romo_1999.ipynb'; raw=open(p).read(); nb=json.loads(raw)
T=os.environ['TMPDIR']+'/cells/'
rd=lambda n: open(T+n+'.py').read().rstrip('\n')
lines=lambda s:s.splitlines(keepends=True)
cs=nb['cells']; idx=lambda i: next(k for k,c in enumerate(cs) if c['id']==i)
def after(i,new,name,tags=()):
    cs.insert(idx(i)+1,{"cell_type":"code","execution_count":None,"id":new,"metadata":{"tags":list(tags)} if tags else {},"outputs":[],"source":lines(rd(name))})
after('c02','c02b','n_header',['sanity']); after('c17','c17b','n_combo'); after('c17b','c17c','n_why')
after('c20','c20b','n_beyond'); after('c25','c25b','n_3g')
def app(i,n):
    c=cs[idx(i)]; c['source']=lines(''.join(c['source']).rstrip('\n')+'\n'+rd(n))
app('c24','n_400'); app('c26','n_time')
c=cs[idx('c01')]; s=''.join(c['source']).rstrip('\n')
s+='\nprint("MD5 of the bytes streamed here:", pwm.LOADED["md5"], "over", pwm.LOADED["size"], "bytes; equal to the published one:", pwm.LOADED["md5"] == pwm.published_md5())'
c['source']=lines(s)
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
E
head -c 300 entries/romo-1999/reproduce_romo_1999.ipynb; python3 $TMPDIR/ins.py; git diff --stat -- entries; time timeout 1500 python tools/entry.py all entries/romo-1999 </dev/null; date -u
```

```
{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "m-header",
   "metadata": {},
   "source": [
    "# Reproducing Romo et al. (1999) from CRCNS pfc-4\n",
    "\n",
    "Paper. Romo R, Brody CD, Hernandez A, Lemus L (1999). Neuronal correlates of parametric working memory in the\n",
    "prefro entries/romo-1999/pwm.py                    |  75 ++++++++++++-
 entries/romo-1999/reproduce_romo_1999.ipynb | 163 +++++++++++++++++++++++++++-
 2 files changed, 230 insertions(+), 8 deletions(-)
Installed kernelspec registry-romo-1999 in executed/romo-1999/.venv/share/jupyter/kernels/registry-romo-1999
0 error(s)
pass  reproduce_romo_1999.ipynb  (407 s)

real	7m6.821s
user	22m28.559s
sys	0m31.913s
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - > $TMPDIR/new.txt <<'E'
import json
nb=json.load(open('executed/romo-1999/reproduce_romo_1999.ipynb'))
for c in nb['cells']:
    if c['id'] in ('c01','c02b','c17b','c17c','c20b','c25b','c24','c26','c27'):
        t=''.join(''.join(o.get('text','')) for o in c['outputs'])
        if c['id']=='c24': t=t[-1100:]
        if c['id']=='c26': t=t[-500:]
        print('####',c['id']); print(t)
E
cat $TMPDIR/new.txt; python3 - <<'E'
import json,subprocess
new=json.load(open('executed/romo-1999/reproduce_romo_1999.ipynb'))
print([ (c['id']) for c in new['cells'] if any(o.get('output_type')=='error' for o in c.get('outputs',[]))])
E
git ls-files executed | head -3; sed -n 12,24p entries/romo-1999/entry.yaml
```

```
#### c01
MD5 of data.tar.gz in checksums.md5 today: a8b1607706ee9cf04f7832b6f602655b ; recorded here: a8b1607706ee9cf04f7832b6f602655b
loaded 267 runs and 28891 trials in 3 s
MD5 of the bytes streamed here: a8b1607706ee9cf04f7832b6f602655b over 72944015 bytes; equal to the published one: True

#### c02b
File data/rr014/prefront/R14002_001.mat
  class   [2]
  trial   [1]
  hit     [1]
  f1      [34]
  f2      [44]
  spikes  cell array (1, 9)
  PD      [498.1]
  KD      [1182.9]
  SO1     [3071.1]
  SO2     [6571.1]
  SF1     [3571.1]
  SF2     [7071.1]
  KU      [7421.5]
[... 231 more lines not kept]
```

**Agent calls Bash**

```bash
timeout 20 python3 - <<'E'
import yaml,glob
n=0
for f in sorted(glob.glob('attempts/*.yaml')):
    d=yaml.safe_load(open(f))
    if d.get('verifications') and str(d['provenance'].get('agent',{}).get('protocol'))=='pilot-20':
        v=d['verifications'][0]; print(f,{k:v[k] for k in v if k!='results'}); print(v['results'][:2]); n+=1
        if n==3: break
p='attempts/romo-1999-01.yaml'; raw=open(p).read()
for w in (100,105,110):
    out=yaml.safe_dump(yaml.safe_load(raw),sort_keys=False,width=w,allow_unicode=True)
    print(w,out==raw,sum(a!=b for a,b in zip(out.splitlines(),raw.splitlines())))
E
cat > $TMPDIR/q.py <<'E'
exec(open(__import__('os').environ['TMPDIR']+'/proto.py').read().split("for n in sys.argv")[0])
c=pwm.combinations(); u=[n for n in population if n.set=='B' and n.monkey=='RR014']
for name in ('1b+2b','2b+3b'):
    r=pwm.analyse(u,c[name],FPR); k=r[r.marked]
    print(name,len(k),[sum(x[i]['marked'] for x in k.shuffled) for i in range(5)],[round(shuffled_share(k,i),4) for i in range(5)])
E
timeout 100 $TMPDIR/venv/bin/python $TMPDIR/q.py
```

```
attempts/adams-2017-01.yaml {'date': '2026-12-03', 'kind': 'agent', 'by': 'Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)', 'reviewed': "Round 1. The first executed notebook with the conclusion cells and the summary removed, the helper module tappy.py and the claims file, with the paper's full text. The verifier re-ran parts of the analysis (evaluate and welch_anova on pure-noise features, a hand-written Welch ANOVA, synthetic separable data) and checked the nqmitcsxpd file list. It had no attempt record. Its report is transcripts/adams-2017/verifier-1-report.md."}
[{'claim': 'table3-all-participants', 'agrees': True, 'outcome': 'reproduced', 'reason': 'Cell 16 gives 217 participants, 162 PD, 55 non-PD; Mild 64, Medium 70, Severe 24. All are within tolerance (Mild 64 against 68 +/- 6.8).', 'response': 'No change.'}, {'claim': 'table3-analysis-subset', 'agrees': True, 'outcome': 'reproduced', 'reason': 'Cell 18 gives 53 / 20 / 33, 26 M / 27 F, tremors 10, sidedness 7/8/5. This holds under O6 a and O6 b (after clean), with the stated assumption that an empty Impact field counts as Mild. Without that assumption "sided None" is 4 against 5 +/- 0.5, which fails. (Problem 10) The assumption is stated and fits Table 3 (68 = 64 + 4); the extra clean reading is stated, run both ways, and reasonable, since without it hold_R_mean reaches -5142 ms.', 'response': 'No change; the record already marks the outcome as assumed.'}]
attempts/aimon-2019-01.yaml {'date': '2026-12-15', 'kind': 'agent', 'by': 'Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)', 'reviewed': "The first executed notebook with the conclusion cells and the summary removed, the helper module and the claims file, with the paper's full text. The verifier checked the CRCNS bucket listing for the blocked claims, tested the helpers xcorr_peak_lag and r2_ols on synthetic inputs and re-parsed S1 Data. It had no attemp
[... 8 more lines not kept]
```

**Agent**

Now the conclusions, README and entry metadata.

**Agent calls Bash**

```bash
cat > $TMPDIR/text.py <<'E'
import json
p='entries/romo-1999/reproduce_romo_1999.ipynb'; nb=json.load(open(p)); C={c['id']:c for c in nb['cells']}
def rep(i,*prs):
    s=''.join(C[i]['source'])
    for a,b in prs:
        assert s.count(a)==1,(i,s.count(a),a); s=s.replace(a,b)
    C[i]['source']=s.splitlines(keepends=True)
def full(i,s): C[i]['source']=s.strip('\n').splitlines(keepends=True)
def add_md(after,new,s):
    k=next(k for k,c in enumerate(nb['cells']) if c['id']==after)
    c={"cell_type":"markdown","id":new,"metadata":{},"source":s.strip('\n').splitlines(keepends=True)}; nb['cells'].insert(k+1,c); C[new]=c
rep('m-header',("in the data set's `checksums.md5`, so that a later\nchange can be detected. The archive is streamed; nothing is written to disk.",
"in the data set's `checksums.md5`; the bytes streamed\nare hashed below and give the same value. Nothing is written to disk."),
("The recordings of the first three monkeys are not here.\n","""The recordings of the first three monkeys are not here.

How the six set A runs are used. Which pairs were shown is a property of the stimulus set, so any set A run can test
seta-motor-probability. Performance (fig1b-seta-performance) is a property of the animal: the criterion asks only for set A trials,
so the 452 trials are tested, but they are a weak test, since the paper's values come from three other monkeys. The set A neuron
claims are shares of a sampled population of 493 neurons. For them 38 usable neurons of another animal, most from runs with 4 to 7
trials for some base frequency, are not a sample of that population, and the numbers are shown without a verdict.
"""),
("Method. The marking","Dependent claims. Four set B claims depend, in the claims file, on setb-monotonic-fraction. The protocol blocks a claim that\ndepends on a blocked claim, for the same reason, so they are blocked with it. What each would be by its own criterion is printed.\n\nMethod. The marking"))
rep('m-check1',("No\nspike train is unsorted and none is deposited twice.","No\nspike train is unsorted and none is deposited twice. All 267 files have the same 18 columns. None of them gives a recording\nsite, a depth or whether a neuron was judged task-related."))
add_md('c17b','m-r-combo','''
What the combined readings show. Three combinations reach the paper's chance rate in RR014 under the claim's seed: correct trials
with the t test on residuals (0.062, with or without the literal degrees of freedom) and the t test with the literal degrees of
freedom (0.051). They mark only 0.313 to 0.316 of its neurons, against the paper's 0.69. In RR015 and in both monkeys together no
combination reaches it. So no combination gives both of the paper's numbers. These are variants: the criterion runs the readings
one at a time.
''')
add_md('c17c','m-r-why','''
Why the monkeys differ. The chance rate falls with the number of trials, and RR015 has fewer (median 89 per neuron against 120).
Comparing the fewest trials per base frequency hides this, because RR014 was given 10, 30 and 34 Hz two to three times as often as
14, 18 and 24 Hz. The delay rate has a smaller part and the Fano factor almost none. Synthetic Poisson units with no tuning, given
each neuron's own trials and mean rate, are marked in 0.206 to 0.226 (RR014) and 0.293 to 0.402 (RR015) of cases, against 0.199 and
0.344 for the recorded neurons with shuffled labels. The high chance rate is thus what the procedure as published gives at these
trial counts, and not a property of these recordings.
''')
rep('m-r-shuffle',("falls within 0.04 +- 0.022. The nearest is the t test on residuals in RR014, 0.071 to 0.143.",
"falls within 0.04 +- 0.022. The nearest is the t test on residuals in RR014, 0.071 to 0.143. Combining readings, which the\ncriterion does not do, brings RR014 to 0.051 to 0.062 under the claim's seed, with only 0.313 to 0.316 of its neurons marked."))
rep('m-c-setbdep',("These four claims depend on setb-monotonic-fraction, so they are blocked with it. The numbers are shown under every reading.",
"""These four claims depend on setb-monotonic-fraction, so they are blocked with it. The numbers are shown under every reading.

The reading 3b contradicts the paper. The logistic includes a near-straight line, so its chi-squared is almost never above the
line's, and with literal degrees of freedom it gets 4 against the line's 2. Its Q is then always the higher one, and no time can be
linear (the column "linear" is 0.000), while the paper reports 40% linear with set A. It is run because the criterion names it."""))
full('m-r-setbdep','''
**Result: all four blocked, methods underspecified, with setb-monotonic-fraction.** What the runs give:

- Sign. RR014, main reading: 0.618 positive, 0.293 negative, 0.089 changing (paper 0.69, 0.29 and 1 of 85). RR015 has more
  negative (0.471) than positive (0.414) neurons. Neurons marked by chance are 0.399 positive and 0.571 negative in RR014, so false
  positives pull its share of positive neurons down.
- Timing. RR014, main reading: 0.299 early, 0.357 persistent, 0.185 late (paper 0.38, 0.35, 0.19). RR015: 0.270, 0.193, 0.323.
  By the criterion alone the claim would not be reproduced, under every reading, variant and monkey, and no least duration up to
  500 ms gives the paper's order either. The shares lean on the chance rate: neurons marked by chance are early or late and
  seldom persistent (0.052 in RR014, 0.059 in RR015), and in RR014 shuffled labels give 20.6 late neurons where the true ones give 29.
- Shape. Linear or soft sigmoid for 0.559 (rule a) or 0.535 (rule b) of the time in RR014, against 0.69. Pooled over time it is
  0.684 to 0.785 with the t test on residuals, and 0.217 to 0.305 with literal degrees of freedom, a reading that contradicts the
  paper's 40% linear.
- Motor act. The share of monotonic neurons exceeds its shuffled value under every reading, monkey and seed (RR014 0.506
  against at most 0.216, main reading). For late neurons it does so in RR015 and in both monkeys together under every seed.
  In RR014 alone the late share, 0.094, is close to chance (mean 0.068) and falls below it under one seed of five in the
  main reading; with the t test on residuals it is 0.068 against at most 0.042. By the criterion alone, with the claim's own seed,
  this claim would be reproduced under every reading. The comparison carries its own chance level, so what blocks it is the
  protocol's rule on dependent claims and not a doubt about these numbers.
''')
rep('m-r-fig3af',("Chance\nmatters here: shuffled labels give 21 late neurons in RR014, where the true labels give 29 in all. All six\ncombinations remain in both monkeys, with 3 or more neurons each, when the significant times must last 400 ms.",
"Chance\nmatters here: shuffled labels give 21 late neurons in RR014, where the true labels give 29 in all, and 57.6 early positive neurons\nin RR015, where the true labels give 57. The better support is the 400-ms variant: all six combinations remain in both monkeys,\nwith 3 or more neurons each, and every one exceeds its shuffled count (late in RR014, 3 positive and 8 negative against 0.6 and 1.2)."))
full('m-r-fig3g','''
**Result: partially reproduced.** Over all neurons with a 3-s delay (reading b, sets A and B, 757 marked) the counts are 250, 144 and
280, and both maxima exceed the minimum by more than half of it under every reading. RR014 with set B alone has 79, 47 and 72.
With shuffled labels the course is much flatter (54, 40 and 50, where neither maximum is half above the minimum), so chance does not
make the shape. Leaving out the two set A runs that share a session with a set B run, whose units may count twice, gives 249, 141 and
277. Reading (b) can reach only the partial outcome.

Reading (a), set A alone, taken literally says "reproduced": the main reading gives 0.400, 0.160 and 0.440, all within the
tolerances, as do two other readings (1b and 4b). This attempt does not adopt it, which is an assumption, for three reasons.

- It is not stable. It fails with the t test on residuals, literal degrees of freedom, 0.1-s bins, a 50-ms step, a kernel cut at 6
  standard deviations, and empty trials kept.
- 25 neurons cannot fix three shares this closely. Drawing 25 again from the same 25 meets the tolerances in about 0.02 of draws.
- The neurons are of another monkey than the paper's, and 0.760 of them are marked again after shuffling.
''')
rep('m-r-time',("0.23, under every reading. The first measure hardly depends","0.23, under every reading. The first measure, the change of rate, carries the claim. The second cannot tell signal from chance, as\n0.948 (RR014) and 0.941 (RR015) of the neurons marked after shuffling are not persistent either. The first hardly depends"))
rep('m-summary',("some step of the paper's procedure is not known.","some step of the paper's procedure is not known.\nSynthetic untuned units with the same trials and rates are marked about as often, so the excess comes from the procedure at these\ntrial counts. The four set B claims that depend on the marked fraction are blocked with it by the protocol's rule. By their own criteria\nalone, with the claim's seed, setb-encodes-base-not-motor would be reproduced and setb-timing-groups not reproduced, under every reading."))
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
def f(p,*prs):
    s=open(p).read()
    for a,b in prs:
        assert s.count(a)==1,(p,a); s=s.replace(a,b)
    open(p,'w').write(s)
f('entries/romo-1999/entry.yaml',('runtime_minutes: 4','runtime_minutes: 7'))
f('entries/romo-1999/README.md',('about three minutes','about seven minutes'),
('Claims whose numbers come from that selection are therefore blocked, with the numbers shown.','''The paper's marked fraction for set B, and the four claims that depend on it, are therefore blocked, with the numbers shown. By their
own criteria alone, "base and not motor act" would be reproduced and "timing" not reproduced, under every reading. Synthetic
untuned units with the same trials and rates are marked about as often as shuffled neurons, so the excess comes from the
procedure at these trial counts.'''),
('Checks made: units','Checks made: MD5 of the streamed archive against the published one; units'))
E
python3 $TMPDIR/text.py && grep -n "—\|rather" -i entries/romo-1999/* | head; time timeout 1500 python tools/entry.py all entries/romo-1999 </dev/null; date -u
```

```
grep: entries/romo-1999/__pycache__: Is a directory
Installed kernelspec registry-romo-1999 in executed/romo-1999/.venv/share/jupyter/kernels/registry-romo-1999
0 error(s)
pass  reproduce_romo_1999.ipynb  (408 s)

real	7m5.426s
user	22m35.732s
sys	0m31.008s
Tue Dec 22 08:22:10 UTC 2026
```

**Agent**

A few sentences say slightly more than the outputs show, so I'll tighten those. After that I'll write the attempt record and do the final run.

**Agent calls Bash**

```bash
cat > $TMPDIR/fix.py <<'E'
import json,yaml,re
p='entries/romo-1999/reproduce_romo_1999.ipynb'; nb=json.load(open(p)); C={c['id']:c for c in nb['cells']}
def rep(i,*prs):
    s=''.join(C[i]['source'])
    for a,b in prs:
        assert s.count(a)==1,(i,a); s=s.replace(a,b)
    C[i]['source']=s.splitlines(keepends=True)
C['m-r-why']['source']='''Why the monkeys differ. The chance rate falls with the number of trials (in RR015 from 0.561 with up to 48 trials to 0.189 with more
than 160), and RR015 has fewer (median 89 per neuron against 120). The fewest trials per base frequency hide this, because RR014
was given 10, 30 and 34 Hz two to three times as often as 14, 18 and 24 Hz. The rate is lower for neurons above 10 spikes/s, and shows
no trend with the Fano factor above 2. At equal totals RR015 is still higher (0.278 against 0.189 at 97 to 120 trials), so the
total is not the whole of it. Synthetic Poisson units with no tuning, given each neuron's own trials per base frequency and
mean rate, are marked in 0.206 to 0.226 (RR014) and 0.293 to 0.402 (RR015) of cases, against 0.199 and 0.344 for the recorded neurons
with shuffled labels. The high chance rate, and its difference between the monkeys, is thus what the procedure as published gives
with these trials and rates.'''.splitlines(keepends=True)
rep('m-header',("38 usable neurons of another animal, most from runs with 4 to 7\ntrials for some base frequency, are not","38 usable neurons of another animal, from six runs of which\nfour have 4 to 7 trials for some base frequency, are not"))
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')

p='attempts/romo-1999-01.yaml'; d=yaml.safe_load(open(p)); O={o['claim']:o for o in d['outcomes']}
def note(c,a,b=None):
    n=O[c]['notes']
    if b is None: O[c]['notes']=n+' '+a
    else:
        assert n.count(a)==1,(c,a); O[c]['notes']=n.replace(a,b)
note('fig1b-seta-performance','The criterion asks only for set A trials, so these are tested, as a weak test. The set A neuron claims are shares of a sampled population of 493 neurons and are not tested on this animal.')
note('seta-motor-probability','P depends only on the pairs shown, so any set A run can test it.')
O['fig1b-seta-performance']['deviations'][0]+=' The outcome describes this animal and is weak evidence about theirs.'
note('fig3af-both-signs-per-group','with at least 3 neurons each.','with at least 3 neurons each, and every one exceeds its shuffled count (late in RR014, 3 positive and 8 negative against 0.6 and 1.2).')
note('fig3g-signal-time-course','With shuffled labels the course is flat (54, 40, 50).','With shuffled labels the course is much flatter (54, 40, 50). Without the two set A runs that share a session with a set B run the counts are 249, 141 and 277.')
note('fig3g-signal-time-course','within the tolerances, on 25 marked','all three within the tolerances, as under readings 1b and 4b, so taken literally the criterion says reproduced. It rests on 25 marked')
note('fig3g-signal-time-course','under the t test on residuals it gives 0.500, 0.100 and 0.300.','it fails under the t test on residuals (0.500, 0.100, 0.300), literal degrees of freedom, 0.1-s bins, a 50-ms step, a kernel cut at 6 standard deviations and empty trials kept. Drawing 25 neurons again from the same 25 meets the tolerances in 0.017 to 0.025 of 1000 draws over five seeds.')
O['fig3g-signal-time-course']['deviations'][0]='Assumption. The match under reading (a) is not taken as a reproduction, because it rests on 25 marked neurons of one monkey that is probably not among the paper\'s first three, most of them marked again by chance, is not stable when the neurons are drawn again, and fails under two of the five readings and with 0.1-s bins. Reading (b) decides and can reach only the partial outcome.'
note('setb-monotonic-fraction','Combining readings (variants) reaches the paper\'s chance rate only in RR014, 0.051 to 0.062 under the claim\'s seed, and then marks 0.313 to 0.316 of its neurons, so no combination gives both numbers either. RR014 sits at the 0.50 mark, so three variants turn its outcome by criterion alone from partial to not reproduced.')
note('setb-sign','Neurons marked after shuffling are 0.399 positive and 0.571 negative in RR014, and 0.455 and 0.463 in RR015.')
note('setb-timing-groups','No reading meets the criterion.','By the criterion alone the outcome would be not reproduced under every reading, variant and monkey, and no least duration up to 500 ms gives the paper\'s order. Neurons marked after shuffling are early or late and seldom persistent (0.370, 0.334 and 0.052 in RR014), so the chance rate bears on these shares.')
O['setb-timing-groups']['deviations']=['Blocked because the protocol blocks a claim that depends on a blocked claim, though every reading gives the same outcome by the criterion alone.']
note('setb-encodes-base-not-motor','Under the t test on residuals the late share of RR014 is 0.068 against at most 0.042.')
note('shuffle-false-positive-rate','0.071 to 0.143.','0.071 to 0.143. Combined readings, which the criterion does not ask for, give RR014 0.051 to 0.062 under the claim\'s seed, with 0.313 to 0.316 of its neurons marked. Synthetic untuned Poisson units with each neuron\'s own trials and rate are marked in 0.206 to 0.226 (RR014) and 0.293 to 0.402 (RR015) of cases, against 0.199 and 0.344 for all recorded neurons after shuffling, so the rate and its difference between the monkeys follow from the procedure with these trials and rates.')
note('firing-depends-on-time','Reading (a) carries the claim. Reading (b) cannot tell signal from chance, as 0.948 (RR014) and 0.941 (RR015) of the neurons marked after shuffling are not persistent.')
note('inferior-convexity-only','All 267 files have the same 18 columns, none of them a site or a depth.')

S='blocked'
nd="It is blocked in both. The reason stays dataset_missing, as a deposit by one of the paper's authors with recordings that fit set A exists (Mendeley Data, missing_datasets) and could not be read here. The verifier's materials did not include the record that lists it."
rule="docs/protocol.md says that a claim that depends on a blocked claim is blocked for the same reason (author, step 1.5), and that a chance rate far from the paper's blocks the claim even though the analysis ran (step 5). The verifier notes that it did not have the protocol. "
V=[
('fig1b-seta-performance',1,'partially_reproduced',"Cell 17: 6 of 10 pairs pooled and 7 of 10 by session. These are 452 trials of RR014, not the paper's first three monkeys, so this is a weak test. (Problem 4) The performance claim does not depend only on the design, and needs an explicit caveat.","Outcome kept. The caveat is now explicit in the notebook's header, the notes and the deviation, with why the six set A runs are used for this claim and the motor claim and not for the set A neuron claims."),
('fig1c-setb-performance',1,'reproduced',"Cell 15: RR014 has 12 of 12 pairs within 10% under both readings, with a mean difference of 0.5 points pooled. RR015 has 9 of 12 and both monkeys together 11 of 12. One reading is enough.","No change."),
('seta-motor-probability',1,'reproduced',"Cell 19: P is 0 at 10 and 14 Hz, about 0.5 at 18 to 26 Hz, and 1 at 30 and 34 Hz. It never falls. (Problem 4) The motor claim depends only on the design.","No change of outcome. The header and the notes now say that the claim depends only on the pairs shown."),
('setb-motor-probability',1,'reproduced',"Cell 20: 0.5 over pairs and 0.499 to 0.502 over trials, at every base frequency.","No change."),
('seta-monotonic-fraction',1,S,"Blocked (data_missing). The first three monkeys are absent. Only 38 usable neurons of RR014 exist (cell 33), and shuffled labels mark 0.605 of them against 0.658 with true labels.",nd),
('seta-sign',1,S,"Blocked (data_missing). The first three monkeys are absent. Only 38 usable neurons of RR014 exist (cell 33).",nd),
('seta-fit-shape',1,S,"Blocked (data_missing). The first three monkeys are absent. Only 38 usable neurons of RR014 exist (cell 33).",nd),
('fig2-example-neurons',1,'reproduced',"Reproduced, on set B neurons. Cell 35, main reading: RR014 has 23 positive and 5 negative neurons under soft rule (a), and 17 and 5 under (b). Shuffled labels give 0 and 0. Set A alone gives no positive neuron in the main reading.","No change; the notes already say that set B neurons were used."),
('seta-timing-groups',1,S,"Blocked (data_missing). The first three monkeys are absent. Only 38 usable neurons of RR014 exist (cell 33).",nd),
('fig3af-both-signs-per-group',1,'reproduced',"Cell 37: all six combinations are filled for set B in every reading. They remain filled for RR014 and RR015 when signals must last 400 ms or more. Set A drops to five of six under 1b. (Problem 8) Late neurons of RR014 are close to chance: 12 positive and 16 negative, against about 21 of both signs when shuffled. The 400 ms table (3 and 8) gives better support.","Outcome kept. A table of each combination against its shuffled count, with and without the 400-ms least duration, was added, and the conclusion now rests on the 400-ms variant, where every combination exceeds chance."),
('fig3g-signal-time-course',1,'partially_reproduced',"Cell 39, reading (b): 250, 144 and 280 neurons, so both maxima are at least 1.5 times the minimum. The shuffled curve is flat. Reading (a) literally meets all three tolerances, but on 25 marked neurons. (Problem 3) I do not accept that. It rests on 25 neurons and bins of 4 to 11, and the shuffled rate for these neurons is 0.76. It also fails with a 0.1-s bin, a 50-ms step, 2b and 3b. The author must state and justify the choice.","Outcome kept. A new cell compares reading (a) with its tolerances under every reading and variant and draws the 25 neurons again. The conclusion now says that the criterion taken literally gives reproduced, and why that is not adopted; the assumption says the same. For problem 12, reading (b) is also given without the two set A runs that share a session with a set B run (249, 141, 277)."),
('late-neurons-scale-with-delay',1,S,"Blocked (data_missing). The longest delay in any run is 3.1 s (cell 7).","No change."),
('setb-monotonic-fraction',1,S,"Blocked (methods_underspecified). Cell 22: the main reading is partial (0.506, 0.583, 0.565), but 2b is not reproduced (0.316 to 0.350) and neither is 1b for RR014 (0.494). No reading reaches 0.69 or the paper's chance rate.","No change of outcome. All 16 combinations of the readings were added, as asked. Three reach the paper's chance rate in RR014 under the claim's seed, with 0.313 to 0.316 of its neurons marked, and none reaches both numbers. The denominator (problem 7) is the one the criterion asks for."),
('setb-sign',1,S,"Blocked (methods_underspecified). Cell 28: by criterion alone it is partial for RR014 and for both, and not reproduced for RR015, in every reading. It rests on a marking procedure that misses the paper's own control.","No change of outcome. The shares of each sign among neurons marked after shuffling were added."),
('setb-timing-groups',0,'not_reproduced',"Cell 29: \"not\" in all 30 rows. In the main reading RR014 has persistent (0.357) above early (0.299), and RR015 has late largest. (Problem 2) It is blocked although its outcome is the same in every reading, variant and monkey. The 400 ms table in cell 37 also fails the required order. The unmatched chance rate is a caveat, not an ambiguity between outcomes.","Kept blocked, with the disagreement recorded. "+rule+"The verifier is right that no reading disagrees, and the notebook, the notes and the README now say that the criterion alone would give not reproduced. Shuffled group shares were added, as asked, and show that chance adds early and late neurons and few persistent ones. Least durations up to 500 ms were added and none gives the paper's order."),
('setb-smooth-shape',1,S,"Blocked (methods_underspecified). Cell 30: the outcome depends on the reading. The main reading is partial (0.535 to 0.570), 2b pooled is mostly within tolerance (e.g. 0.684 and 0.717), and 3b is not reproduced (0.15 to 0.31). (Problem 6) Reading 3b makes \"linear\" impossible. The paper reports 40% linear for set A, so 3b contradicts the paper. The notebook does not say this.","No change of outcome. The notebook now says it before the results as well as in the conclusion, which the verifier's copy did not have."),
('setab-similar-responses',1,S,"Blocked (data_missing). It needs the set A shares.",nd),
('setb-encodes-base-not-motor',0,'reproduced',"Cell 31: both shares exceed their shuffled values for both monkeys pooled and for RR015, in every reading and seed. For RR014 the late share is weak: 0.094 against a shuffled mean of 0.068, failing at 1 of 5 seeds in the main reading. (Problem 1) It should not be blocked. Its criterion compares true labels with shuffled labels under the same procedure, so an inflated chance rate is already accounted for. The dependency on setb-monotonic-fraction alone is not a reason.","Kept blocked, with the disagreement recorded. "+rule+"The claims file, which the author may not change, lists setb-monotonic-fraction under depends_on. On the numbers the author agrees with the verifier, and the notebook, the notes and the README now say that the criterion alone, with the claim's seed, would give reproduced under every reading, and that the block comes from the protocol's rule."),
('shuffle-false-positive-rate',1,'not_reproduced',"Cell 25: the main reading gives 0.146 (RR014), 0.398 (RR015) and 0.344 (both), against 0.04 +/- 0.022. No reading, monkey or seed is within tolerance; the lowest is 0.071 (2b, RR014). (Problem 5) The main slope test has the wrong size at these trial counts. The high chance rate is therefore a property of the stated procedure, not a coding error.","No change of outcome. Added, as asked, the shuffled rate by firing rate, by spike-count variability and by trials, the combined readings, and synthetic untuned Poisson units. Units with each neuron's own trials and rate give about the rates of both monkeys, which also answers why RR015 is higher."),
('firing-depends-on-time',1,'reproduced',"Cell 41: the rate changes in 0.50 to 0.83 of marked neurons, and in 0.50 to 0.61 of all neurons, against a 0.23 threshold. (Problem 9) Reading (b) cannot discriminate. Shuffled neurons are almost never persistent, so false positives count as support. Reading (a) carries the claim.","Outcome kept. The share not persistent among neurons marked after shuffling is now printed (0.948 and 0.941), and the conclusion rests on reading (a) alone."),
('inferior-convexity-only',1,S,"Blocked (data_missing). Folders give only \"prefront\" with left or right. No site or depth field appears in the columns or the description.","No change of outcome. The raw header row and an example row of `result` are now printed, as asked, and all 267 files have the same header, without a site or depth."),
('s2-early-like-neurons',1,S,"Blocked (data_missing). pfc-4 holds PFC recordings only.","It is blocked in both. The reason stays dataset_missing, as S2 recordings in this task are on Mendeley Data (missing_datasets) and could not be read here."),
('s1-no-delay-response',1,S,"Blocked (data_missing). pfc-4 holds PFC recordings only.","No change."),
]
assert [v[0] for v in V]==list(O) or set(v[0] for v in V)==set(O), set(O)^set(v[0] for v in V)
d['verifications']=[{'date':'2026-12-22','kind':'agent','by':'Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
'reviewed':"Round 1. The first executed notebook with the conclusion cells and the summary removed, the helper module and the claims file, with the paper. The verifier checked the CRCNS bucket listing and the other CRCNS pages for the blocked claims, and tested the helpers on synthetic inputs. It did not load the data and did not have docs/protocol.md. It found no misreading in the claims file. Its report is transcripts/romo-1999/verifier-1-report.md. Points of the report that belong to no single claim. The streamed bytes are now hashed and match the published MD5 (problem 11). The author's own choices, which it finds stated and reasonable, turn RR014 between partial and not reproduced for the marked fraction, and the notes of that claim now say so (problem 10). The status table in the notebook's header, which showed it the blocked claims, stays, as the protocol asks for it (problem 13).",
'results':[{'claim':c,'agrees':bool(a),'outcome':o,'reason':r,'response':s} for c,a,o,r,s in V]}]
out=yaml.safe_dump(d,sort_keys=False,width=100,allow_unicode=True)
assert '—' not in out and not re.search(r'\brather\b',out)
open(p,'w').write(out)
E
python3 $TMPDIR/fix.py && git diff --stat && time timeout 1500 python tools/entry.py all entries/romo-1999 </dev/null; date -u
```

```
attempts/romo-1999-01.yaml                  | 278 +++++++++++++++++++++++++---
 entries/romo-1999/README.md                 |   9 +-
 entries/romo-1999/entry.yaml                |   2 +-
 entries/romo-1999/pwm.py                    |  75 +++++++-
 entries/romo-1999/reproduce_romo_1999.ipynb | 255 +++++++++++++++++++++++--
 5 files changed, 568 insertions(+), 51 deletions(-)
Installed kernelspec registry-romo-1999 in executed/romo-1999/.venv/share/jupyter/kernels/registry-romo-1999
0 error(s)
pass  reproduce_romo_1999.ipynb  (409 s)

real	7m3.736s
user	22m39.651s
sys	0m31.099s
Tue Dec 22 08:30:12 UTC 2026
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='attempts/romo-1999-01.yaml'; import yaml
d=yaml.safe_load(open(p))
for o in d['outcomes']:
    if o['claim']=='setb-monotonic-fraction':
        a="so three variants turn its outcome by criterion alone from partial to not reproduced."
        assert a in o['notes']; o['notes']=o['notes'].replace(a,"so correct trials only (0.494), a 50-ms step (0.494) and a kernel cut at 3 standard deviations (0.500) turn its outcome by the criterion alone from partial to not reproduced.")
open(p,'w').write(yaml.safe_dump(d,sort_keys=False,width=100,allow_unicode=True))
E
timeout 200 python tools/entry.py check entries/romo-1999 </dev/null; git diff attempts | grep '^-' | head -60
python3 - <<'E'
import json,re,yaml
nb=json.load(open('executed/romo-1999/reproduce_romo_1999.ipynb'))
out=' '.join(''.join(o.get('text','')) for c in nb['cells'] for o in c.get('outputs',[]))
nums=set(re.findall(r'\d+\.\d+',out))
f=lambda t:sorted({x for x in re.findall(r'(?<![\d./])\d\.\d{3}\b',t) if x not in nums and x.rstrip('0') not in nums})
print('nb not in outputs',f(' '.join(''.join(c['source']) for c in nb['cells'] if c['cell_type']=='markdown')))
d=yaml.safe_load(open('attempts/romo-1999-01.yaml'))
print('record',f(json.dumps(d['outcomes'])+json.dumps(d['findings'])))
from collections import Counter; print(Counter(o['outcome'] for o in d['outcomes']),[(r['claim']) for r in d['verifications'][0]['results'] if not r['agrees']])
old={r['claim'] for r in d['outcomes']}
for i in ('c17b','c25b','c17c'):
    c=next(c for c in nb['cells'] if c['id']==i); t=''.join(''.join(o.get('text','')) for o in c['outputs']); print(i, t.strip() in open(__import__('os').environ['TMPDIR']+'/new.txt').read())
E
grep -n "—" entries/romo-1999/*.* attempts/romo-1999-01.yaml; git status --short | grep -v '^?? \.'
```

```
0 error(s)
--- a/attempts/romo-1999-01.yaml
-    the paper's values are from its first three, so the difference says little about the paper.
-    recordings are not in the data set.
-    and 34 Hz; it never falls.
-    with at least 3 neurons each. The set A runs have all six under the main reading, among 25 marked
-    neurons.
-    last second) and RR015 166, 87 and 203. With shuffled labels the course is flat (54, 40, 50). Reading
-    (a), set A alone, gives 0.400, 0.160 and 0.440 under the main reading, within the tolerances, on 25
-    marked neurons of which 0.760 are marked again after shuffling; under the t test on residuals it gives
-    0.500, 0.100 and 0.300.
-    neurons of one monkey, most of them marked by chance, and does not hold under every reading of the
-    slope test. Reading (b) decides and can reach only the partial outcome.
-    would be partial under every reading, RR015 not reproduced.
-    0.294. No reading meets the criterion. All set B runs have a 3-s delay, so the two denominators are
-    the same.
-    is 0.5 holds (setb-motor-probability).
-    t test on residuals, 0.071 to 0.143. The s.e.m. of few trials taken as exact makes the slope test
-    fire in 0.033 (10 trials) and 0.017 (20 trials) of null cases at P < 0.01, and the test is repeated
-    over the delay; a regression over trials still marks 0.094 (RR014) and 0.113 (RR015) of shuffled neurons
[... 17 more lines not kept]
```

**Agent**

No outcome changed in the round 1 revision. The record still has 6 claims reproduced, 2 partially reproduced, 1 not reproduced and 14 blocked. The entry was re-run from a clean environment (409 s) and its checks give 0 errors. The main results came out the same as before.

## Outcomes
The verifier agreed on 21 of 23 claims. I kept my outcome on the other two and recorded the disagreement:

| Claim | Verifier | Kept as |
|---|---|---|
| `setb-encodes-base-not-motor` | reproduced | blocked, `methods_underspecified` |
| `setb-timing-groups` | not reproduced | blocked, `methods_underspecified` |

Both depend on `setb-monotonic-fraction`, which is blocked, and the protocol says a dependent claim is blocked for the same reason. The verifier said it did not have the protocol. By their own criteria alone, the verifier's outcomes would hold under every reading. The notebook, the notes and the README now say so.

For six claims (the set A neuron claims, `setab-similar-responses` and `s2-early-like-neurons`) we agree on "blocked" but not on the reason. I kept `dataset_missing` because a Mendeley deposit that appears to fit exists but could not be read.

## Added or corrected
- **`fig3g-signal-time-course`:** set A alone literally meets the criterion for "reproduced". The notebook now says this and why I don't adopt it: the match fails under several readings and variants, and redrawing the 25 neurons meets the tolerances only about 2% of the time.
- **Chance rate:**
  - Synthetic untuned units with the same trials and rates are marked about as often as the shuffled neurons. The excess, and the gap between the two monkeys, therefore comes from the procedure at these trial counts.
  - Some combined readings bring RR014 to 0.051 to 0.062, near the paper's 0.04, but mark only about 0.31 of its neurons against the paper's 0.69.
- **Other outputs asked for:**
  - the hash of the streamed data, which matches the published one
  - the raw header and an example row
  - signs and timing groups after shuffling
  - set A and B counts without units that may repeat
- **Text:**
  - why the set A runs are used for some claims and not others
  - that reading 3b contradicts the paper
  - that `firing-depends-on-time` rests on reading (a)

## Not done
- There is no question for a reader, because the verifier found no misreading in the claims file.
- The status table in the notebook header stays, although it shows the verifier which claims are blocked, because the protocol requires it.
- There are no `critical` findings to review in round 2.
- Nothing is committed.

One of my commands hung for an hour, but this cost no analysis.

## End of run

31 turns, 94 minutes, $2.54 at API prices, result: success.
