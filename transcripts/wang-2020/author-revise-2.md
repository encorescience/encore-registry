# wang-2020 · author-revise-2 · run 51864972446

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls -R entries/wang-2020 | head -80; ls transcripts/wang-2020 paper questions; cat transcripts/wang-2020/verifier-2-report.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3fc3bba2-3387-4f35-ab8a-0441dc714b02/tool-results/bx39a1d9n.txt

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
Fri Dec 25 23:48:15 UTC 2026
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
[... 433 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3fc3bba2-3387-4f35-ab8a-0441dc714b02/tool-results/bx39a1d9n.txt; head -c 26000 $F | tail -c 24000
```

```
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
Do not look at the dataset's data: its title and description on the archive
[... 364 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3fc3bba2-3387-4f35-ab8a-0441dc714b02/tool-results/bx39a1d9n.txt; tail -c +26000 $F
```

```
t)
  is computed under the claim's seed and under four more: the seed plus 1000,
  2000, 3000 and 4000. Give the range of the measured value over the five in
  the notes. The outcome is the one under the claim's own seed: the criterion
  is applied as it is written. When the five do not all give that outcome,
  set `seed_sensitive: true` on the outcome (step 5).
- **Put loading and reusable measures in a helper module**, so later notebooks
  on the dataset can import it. Say in its docstring where a parameter comes
  from: the claim's criterion (which cites the paper or its code), the
  passage of the paper it was taken from (author, step 1.6), an assumption
  (say what and why), or a standard choice for a detail that cannot change a
  result (say so).
- **Keep it fast.** Reduce the data to what the analysis needs as it loads.
  Aim for under ten minutes, and keep every notebook under sixty in your own
  run. The verifier's re-run and the pull request's checks allow eighty, as a
  download from the archive can be slower there; that margin is not for
  using. If the analysis
  runs many small model fits, limit linear-algebra threads to one.
- **Keep it within memory.** The runner has 16 GB of memory and 4 CPUs, shared
  with the agent itself. Read a large file as a stream (decompress and iterate
[... 383 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/wang-2020/README.md entries/wang-2020/entry.yaml; ls attempts executed summaries| grep -i wang; ls questions/wang-2020* claims/wang-2020*; cat transcripts/wang-2020/author-revise-1-report.md; wc attempts/wang-2020*; git status --short; git log --oneline | head -3; sed -n 1,80p tools/entry.py; ls ~/.cache targets | head -50
```

```
# Wang, Liu & Yao (2020) from DRYAD:1c59zw3rs

Tests the findings of [Wang, Liu and Yao (2020)](https://doi.org/10.7554/elife.54474) on
[DRYAD:1c59zw3rs](https://doi.org/10.5061/dryad.1c59zw3rs) (version id 74099), which holds 1176
behaviour sessions of mice that switch between two category boundaries, and the spikes of tracked M2
units in 11 of them.

Of 61 claims, 43 are reproduced, 9 partially reproduced, 5 not reproduced and 4 blocked.

| Finding | Outcome | |
|---|---|---|
| Trials per block, 61.9 | Reproduced |  |
| Switches per session, 6.91 | Reproduced |  |
| The boundary switch influences both stimulus types | Reproduced |  |
| The subjective boundary is lower in low-boundary blocks | Reproduced |  |
| Trials to reverse choice, 6.41 | Reproduced |  |
| gamma1 above zero in both periods | Reproduced |  |
| alpha1 not different from zero | Reproduced |  |
| alpha2 above zero in the stable period only | Reproduced |  |
| gamma2 above zero in both periods | Reproduced |  |
[... 275 more lines not kept]
```

**Agent calls Bash**

```bash
cd attempts; head -c 45000 wang-2020-01.yaml | head -c 24500
```

```
schema_version: 3
id: wang-2020-01
datasets:
- archive: dryad
  id: 1c59zw3rs
  version: '74099'
  doi: 10.5061/dryad.1c59zw3rs
  relation: primary
paper: doi:10.7554/elife.54474
date: 2026-12-25
entry: wang-2020
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 365 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +24501 attempts/wang-2020-01.yaml | head -c 24500
```

```
tail: cannot open 'attempts/wang-2020-01.yaml' for reading: No such file or directory
```

**Agent calls Bash**

```bash
tail -c +49001 attempts/wang-2020-01.yaml | head -c 24500
```

```
tail: cannot open 'attempts/wang-2020-01.yaml' for reading: No such file or directory
```

**Agent calls Bash**

```bash
tail -c +73501 attempts/wang-2020-01.yaml
```

```
Exit code 1
tail: cannot open 'attempts/wang-2020-01.yaml' for reading: No such file or directory
```

**Agent calls Bash**

```bash
cd  tail -c +24400 attempts/wang-2020-01.yaml | head -c 24500
```

```
22). The latency falls by 29 ms over all SF4 trials without reaching significance (p = 0.2012,
    paper 0.019). Over correct trials the mean falls by 61 ms with p = 0.0329, which would make the claim
    reproduced; the medians give p = 0.1942 and 0.0967. The correct rate depends on the error term, with
    p = 0.0342 for a pooled one and 0.1130 for a paired t test. The latency over correct trials needs
    the residual error term too (0.0681 pooled, 0.1199 paired). The ANOVA has no significant effect of
    treatment or interaction for the correct rate (p = 0.0926 and 0.0979) or for any of the four latencies
    (p of at least 0.0542). Open for the paper's authors, whether response latency was taken over all
    reversing-stimulus trials or correct ones, whether it was averaged by mean or median, and what the
    factors and error term of the ANOVA were.
  deviations:
  - Assumed, that latency is the mean over all SF4 trials of the period. The paper speaks of "response
    latency for the reversing stimulus" and of no exclusion or median.
  - Sidak's test uses the residual mean square of the two-way repeated measures ANOVA, as GraphPad Prism,
    which the paper names, is understood to do. Two other error terms are shown.
  assumed: true
- claim: fig4c-m2-stable-unaffected
  outcome: reproduced
  notebook: reproduce_wang_2020.ipynb
  output: claim:fig4c-m2-stable-unaffected
  notes: In the stable period CNO changes the correct rate by -0.004 (p = 0.9289) and the mean latency
[... 331 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -c +48900 attempts/wang-2020-01.yaml | head -c 24500
```

```
paper's rule and number 150 for choice and 96 for the previous stimulus,
    where the paper has 113 and 72. Seven units that still meet the paper's rule for duplicates are kept,
    as deposited. Leaving them out changes no outcome of Figure 5K to 5M, 6A or 6B.
  - That a unit is the same neuron across sessions is the depositors' tracking and is assumed. Results
    per session cannot be given, as no single session has more than 6 trials in the rarest group and the
    rule asks for 10.
- claim: fig5s7-ipsi-contra-not-correlated
  outcome: blocked
  blocked_by: metadata_insufficient
  notes: The files, their names and the Readme do not give the hemisphere of any recording, which this
    test needs. Of the 955 ways of assigning the 11 mice to hemispheres with at least 20 neurons a side,
    15.9% would give no correlation in all four conditions, so the data cannot settle it without the labels.
- claim: fig6a-choice-switching-over-stable
  outcome: reproduced
  notebook: reproduce_wang_2020.ipynb
  output: claim:fig6a-choice-switching-over-stable
  notes: Choice is decoded at 0.701 in the switching and 0.673 in the stable period in correct trials
    (p = 6.5e-12). The five seeds give 0.701 to 0.712 against 0.662 to 0.673, and z-scoring within a condition
    0.696 against 0.668. The difference stays positive when any one mouse is left out (+0.009 to +0.063).
    It is small, and p counts resamples of the same neurons. With shuffled labels the accuracies are 0.485
[... 347 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -c +73400 attempts/wang-2020-01.yaml; ls -la executed/wang-2020
```

```
ed
    reason: Stable +0.212, p = 0.0098; switching p = 0.70.
    response: Unchanged.
  - claim: fig2bc-gamma2-positive
    agrees: true
    outcome: reproduced
    reason: p = 0.037 and 0.002.
    response: Unchanged.
  - claim: fig2bc-beta-switching-only
    agrees: true
    outcome: reproduced
    reason: Switching p = 0.002; stable p = 0.49.
    response: Unchanged.
  - claim: fig3a-stable-only-gamma1-needed
    agrees: true
    outcome: reproduced
    reason: Only model 6 is lower (p = 0.002); the others have p ≥ 0.19.
    response: Unchanged.
  - claim: fig3b-switching-beta-gamma1-gamma2-needed
    agrees: true
[... 342 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR; cat > $TMPDIR/dump.py <<'E'
import nbformat,sys
nb=nbformat.read(sys.argv[1],4)
out=open(sys.argv[2],'w')
for i,c in enumerate(nb.cells):
    out.write(f"\n##### [{i}] {c.cell_type} id={c.get('id')} tags={c.metadata.get('tags')}\n{c.source}\n")
    if c.cell_type=='code':
        for o in c.outputs:
            t=o.get('text') or o.get('data',{}).get('text/plain','')
            out.write('--- OUT\n'+str(t)[:6000]+'\n')
E
python $TMPDIR/dump.py executed/wang-2020/reproduce_wang_2020.ipynb $TMPDIR/ex.txt; wc $TMPDIR/ex.txt; wc entries/wang-2020/flexcat.py; cat executed/wang-2020/result.json executed/wang-2020/.clean-run.json; nproc; free -g|head -2; cat entries/wang-2020/flexcat.py
```

```
<persisted-output>
Output too large (42KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3fc3bba2-3387-4f35-ab8a-0441dc714b02/tool-results/bx0ximtgq.txt

Preview (first 2KB):
  2953  37697 244115 /tmp/claude-1001/ex.txt
  896  6370 42241 entries/wang-2020/flexcat.py
{
 "entry": "wang-2020",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_wang_2020.ipynb",
   "ok": true,
   "seconds": 1811,
   "error": null
  }
 ]
}
{
 "entry": "wang-2020",
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/^##### \[0\]/{p=1} /^##### \[42\]/{p=0} p' $TMPDIR/ex.txt | head -c 48000 | head -c 24500
```

```
##### [0] markdown id=cfcd2084 tags=None
# Wang, Liu & Yao (2020) on DRYAD:1c59zw3rs

**Paper.** Wang TY, Liu J, Yao H. Control of adaptive action selection by secondary motor cortex during flexible visual categorization. eLife 9:e54474, [doi:10.7554/elife.54474](https://doi.org/10.7554/elife.54474).

**Dataset.** DRYAD:1c59zw3rs, [doi:10.5061/dryad.1c59zw3rs](https://doi.org/10.5061/dryad.1c59zw3rs), version id 74099. The paper cites the DOI without a version, and 74099 is the only published version the archive lists. The one file, `Shared_data.zip`, is read in place where the registry stages it, and its SHA-256 is compared below with the archive's.

**Claims.** From `claims/wang-2020.yaml`, written from the version of record in PubMed Central (PMC7343391, main text, Methods and legends). The shared methods S1 to S10 named below are in that file's opening comment.

**Seeds.** Each claim's generator is seeded with the crc32 of its id, and results that depend on random draws are repeated under that seed plus 1000, 2000, 3000 and 4000. The first decides the outcome. Model fits and decodings used by several claims are made once per seed, seeded from the first claim that uses them.

| Claim | Finding | Here |
|---|---|---|
| `fig1e-trials-per-block` | Trials per block, 61.9 | tested |
| `fig1f-switches-per-session` | Switches per session, 6.91 | tested |
| `fig1g-both-stimuli-influenced` | The boundary switch influences both stimulus types | tested |
| `fig1h-decision-boundary-shifts` | The subjective boundary is lower in low-boundary blocks | tested |
| `fig1j-trials-to-reverse` | Trials to reverse choice, 6.41 | tested |
| `fig2bc-gamma1-positive` | gamma1 above zero in both periods | tested |
| `fig2bc-alpha1-not-different` | alpha1 not different from zero | tested |
[... 311 more lines not kept]
```

**Agent**

The verifier agreed with all 61 outcomes in round 2, so this round is text corrections plus the extra outputs it asked for. I'm reading the remaining notebook cells before planning those.

**Agent calls Bash**

```bash
sed -n 30,420p entries/wang-2020/flexcat.py
```

```
LOGIT70, LOGIT80 = np.log(0.7 / 0.3), np.log(0.8 / 0.2)
PERIOD = 15      # trials in the stable and the switching period (S1)
THREADS = 4


def seed_of(claim, k=0):
    """Seed of a claim's generator (docs/protocol.md): crc32 of '<paper>/<claim>', plus k."""
    return zlib.crc32(f"wang-2020/{claim}".encode()) + k


# ------------------------------------------------------------------ loading

GROUPS = {"Example mice": ("fig1", ""),
          "M2 DREADD manipulation mice/Saline": ("m2", "saline"), "M2 DREADD manipulation mice/CNO": ("m2", "cno"),
          "M2 GFP control mice/Saline": ("gfp", "saline"), "M2 GFP control mice/CNO": ("gfp", "cno"),
          "mPFC DREADD manipulation mice/Saline": ("mpfc", "saline"), "mPFC DREADD manipulation mice/CNO": ("mpfc", "cno"),
          "OFC DREADD manipulation mice/Saline": ("ofc", "saline"), "OFC DREADD manipulation mice/CNO": ("ofc", "cno"),
          "M2 recording mice": ("rec", "")}


[... 372 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 420,896p entries/wang-2020/flexcat.py
```

```
in which the DC model is not a convex logistic regression, starts at 0.1 and 0.7."""
    if model == "RL":
        return 1, np.array([[0.1, 3.0], [0.5, 2.0], [0.03, 8.0]]), np.array([1e-6, 1e-3]), np.array([1 - 1e-6, 100.0])
    lo, hi = _LO.copy(), _HI.copy()
    starts = np.array([[0.0, 0, 0.1, 2, 0.1], [0.0, 0, 0.7, 2, 0.1]])
    for i, v in _FIXED[model].items():
        lo[i] = hi[i] = v; starts[:, i] = v
    return 0, starts, lo, hi


def design(t, period, p_switch=0.3, init="a", model=1):
    """Trials of a period as the array the fits read, with the block of each trial.

    period 'stable' or 'switching': every block's first trial gets the DC for 70% (stable) or
    p_switch (switching) correct on SF4 (Methods, Behavioral models). 'all': DC runs through a
    session; at its first trial it is 0 (init 'a') or the value for 70% correct (init 'b').
    For the RL model init is 'a' (both values 0) or 'b' (0.5 -+ d, S7); for 'all' it is 'a', 'b0'
    (both 0.5, d = 0) or 'b' (d for 70% correct)."""
    if period == "all":
        use = np.ones(len(t["stim"]), bool); start = t["first"].copy(); odds = LOGIT70
[... 457 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/^##### \[12\]/{p=1} /^##### \[45\]/{p=0} p' $TMPDIR/ex.txt | cut -c1-900 | tail -n +14 | head -c 30000
```

```
--- OUT
gfp   first 3 trials of the stable period 0.821; first trial of the switching period 0.345, first 3 trials 0.320
rec   first 3 trials of the stable period 0.788; first trial of the switching period 0.331, first 3 trials 0.339
mpfc  first 3 trials of the stable period 0.805; first trial of the switching period 0.348, first 3 trials 0.323
ofc   first 3 trials of the stable period 0.807; first trial of the switching period 0.269, first 3 trials 0.301


##### [13] markdown id=560c0b0e tags=None
The mice are correct on 73 to 82% of SF4 trials at the start of the stable period, where the models start at 70%, and on 27 to 35% on the first trial of the switching period, where they start at 30% for the Figure 1 mice and at 20% for the others. For the groups other than the Figure 1 mice the stated start of 20% is therefore lower than what they do.

##### [14] code id=d3d94468 tags=['finding-egfp-stimuli']
# Stimulus set shown to each EGFP control mouse (Methods: 0.06 to 0.2 cycles per degree for this group)
sets = collections.defaultdict(set)
for s in sessions:
    if s["group"] == "gfp":
        sets[s["sfs"]].add(s["mouse"])
for sf, mice in sets.items():
    print(sf, len(mice), "mice:", sorted(mice))
--- OUT
(0.06, 0.0733, 0.0896, 0.1095, 0.1339, 0.1636, 0.2) 6 mice: ['C57#259', 'C57#260', 'C57#261', 'C57#262', 'C57#263', 'C57#264']
[... 410 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/^##### \[84\]/{p=1} /^##### \[114\]/{p=0} p' $TMPDIR/ex.txt | cut -c1-1800 | head -c 30000
```

```
##### [84] markdown id=ad61ab14 tags=None
**Result: reproduced.** Fitted to all trials, the RL model is below model 1 and below model 4 in 10 of 10 mice (p = 0.002) under every reading of the starting values and every seed.

##### [85] markdown id=d09bf415 tags=None
### fig3s1g-model4-wins-all-trials

> When fitted to choices in all trials, model 4 remained the winning model.

Results, Behavioral strategies revealed by computational modeling, paragraph 6; Figure 3, figure supplement 1D and 1G.

##### [86] code id=fbd7939d tags=['claim:fig3s1g-model4-wins-all-trials']
print("Mice for which models 1, 2, 3, 4, 5, 6, 7 and RL are best")
for init in "ab":
    for scale in ("cvll", "cvlik"):
        print(f"DC start ({init}), {scale}:", {rl: best(FIT[0]["all"], "all", rl, init, scale) for rl in (("a", "b0") if init == "a" else ("a", "b"))})
    print("   each reduced model against model 1 (difference, p):", {m: (round(d, 5), round(p, 4)) for m, (d, p) in compare(FIT[0]["all"], "all", init=init).items()})
print("DC start (a), five seeds:", [best(F["all"], "all") for F in FIT])
--- OUT
Mice for which models 1, 2, 3, 4, 5, 6, 7 and RL are best
DC start (a), cvll: {'a': [2, 4, 1, 3, 0, 0, 0, 0], 'b0': [2, 4, 1, 3, 0, 0, 0, 0]}
[... 300 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/^##### \[132\]/{p=1} /^##### \[150\]/{p=0} p' $TMPDIR/ex.txt | cut -c1-1800 | head -c 30000
```

```
##### [132] code id=a0a080f4 tags=['claim:fig4eg-m2-stable-model-unchanged']
show_params("m2", ("stable",)); show_dc("stable")
--- OUT
stable    model 1 alpha1: saline -0.065, CNO -0.093, p = 0.2754; five seeds [0.2754, 0.2754, 0.2754, 0.2754, 0.3223]
stable    model 1 alpha2: saline +0.488, CNO +0.335, p = 0.1934; five seeds [0.1934, 0.1934, 0.1934, 0.2324, 0.2324]
stable    model 1 beta  : saline +0.092, CNO +0.128, p = 0.7695; five seeds [0.7695, 0.7695, 0.7695, 0.7695, 0.7695]
stable    model 1 gamma1: saline +4.700, CNO +4.147, p = 0.0645; five seeds [0.0645, 0.0645, 0.0645, 0.0645, 0.0645]
stable    model 1 gamma2: saline +0.405, CNO +0.481, p = 0.5566; five seeds [0.5566, 0.4922, 0.5566, 0.4922, 0.4922]
stable    model 4 beta  : saline +0.065, CNO +0.114, p = 0.2754; five seeds [0.2754, 0.2754, 0.2324, 0.2324, 0.2754]
stable    model 4 gamma1: saline +4.588, CNO +4.101, p = 0.0840; five seeds [0.084, 0.084, 0.084, 0.084, 0.084]
stable    model 4 gamma2: saline +0.343, CNO +0.440, p = 0.4316; five seeds [0.4316, 0.4316, 0.4316, 0.4316, 0.4316]

--- OUT
model 1, (a) aligned: treatment p = 0.1476, treatment x trial p = 0.2215; mean |change of DC from trial 1 to 15| saline 0.705, CNO 0.608; five seeds treatment [0.148, 0.149, 0.166, 0.16, 0.159], interaction [0.221, 0.224, 0.265, 0.244, 0.266], change of DC (saline, CNO) [(0.705, 0.608), (0.702, 0.604), (0.694, 0.607), (0.701, 0.608), (0.707, 0.614)]
model 1, (b) low: treatment p = 0.1969, treatment x trial p = 0.5245; mean |change of DC from trial 1 to 15| saline 0.685, CNO 0.596; five seeds treatment [0.197, 0.2, 0.221, 0.21, 0.213], interaction [0.525, 0.53, 0.583, 0.548, 0.569], change of DC (saline, CNO) [(0.685, 0.596), (0.682, 0.593), (0.675, 0.595), (0.68, 0.596), (0.687, 0.602)]
model 1, (b) high: treatment p = 0.1293, treatment x trial p = 0.2185; mean |change of DC from trial 1 to 15| saline 0.725, CNO 0.620; five seeds treatment [0.129, 0.13, 0.145, 0.141, 0.139], interaction [0.218, 0.221, 0.253, 0.2
[... 172 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/^##### \[107\]/{p=1} /^##### \[131\]/{p=0} p' $TMPDIR/ex.txt | cut -c1-1500 | tail -n +18 | head -c 29000
```

```
actual: low-boundary blocks low SFs 0.917, high SFs 0.973; high-boundary blocks 0.991, 0.868; |difference of means| 0.055 and 0.123; larger in high-boundary blocks in 9 of 10 mice

--- OUT
  model 1, seed + 0: low-boundary 0.803, 0.942; high-boundary 0.956, 0.792
  model 4, seed + 0: low-boundary 0.778, 0.936; high-boundary 0.944, 0.785
  model 1, seed + 1000: low-boundary 0.781, 0.953; high-boundary 0.955, 0.791
  model 4, seed + 1000: low-boundary 0.775, 0.946; high-boundary 0.948, 0.796
  model 1, seed + 2000: low-boundary 0.792, 0.955; high-boundary 0.939, 0.796
  model 4, seed + 2000: low-boundary 0.788, 0.940; high-boundary 0.937, 0.798
  model 1, seed + 3000: low-boundary 0.787, 0.952; high-boundary 0.964, 0.790
  model 4, seed + 3000: low-boundary 0.793, 0.948; high-boundary 0.950, 0.787
  model 1, seed + 4000: low-boundary 0.798, 0.947; high-boundary 0.942, 0.778
  model 4, seed + 4000: low-boundary 0.788, 0.948; high-boundary 0.952, 0.794
(b) all trials
  actual: low-boundary blocks low SFs 0.922, high SFs 0.973; high-boundary blocks 0.991, 0.871; |difference of means| 0.051 and 0.120; larger in high-boundary blocks in 9 of 10 mice

--- OUT
  model 1, seed + 0: low-boundary 0.823, 0.926; high-boundary 0.941, 0.822

--- OUT
[... 310 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/^##### \[166\]/{p=1} /^##### \[193\]/{p=0} p' $TMPDIR/ex.txt | cut -c1-2200 | head -c 29900
```

```
##### [166] code id=1c9ac015 tags=['claim:discussion-win-shift-alpha1']
for name, key in (("M2 mice, saline", ("m2", "saline")), ("recorded mice", "rec")):
    x = [par(F[key], "switching", 1)[:, 0] for F in FIT]
    print(f"{name}: alpha1 mean {x[0].mean():.3f}, median {np.median(x[0]):.3f}, below zero in {np.sum(x[0] < 0)} of {len(x[0])}, p = {fc.signrank(x[0]):.4f}; five seeds p {[round(fc.signrank(v), 4) for v in x]}")
--- OUT
M2 mice, saline: alpha1 mean -0.209, median -0.209, below zero in 9 of 10, p = 0.0137; five seeds p [0.0137, 0.0137, 0.0137, 0.0137, 0.0137]
recorded mice: alpha1 mean -0.494, median -0.579, below zero in 11 of 11, p = 0.0010; five seeds p [0.001, 0.001, 0.001, 0.001, 0.001]


##### [167] markdown id=6c4b761a tags=None
**Result: reproduced.** alpha1 is below zero in the switching period in the M2 mice under saline (mean -0.209, 9 of 10 mice, p = 0.0137) and in the recorded mice (mean -0.494, 11 of 11, p = 0.001), under all five seeds.

##### [168] markdown id=06409663 tags=None
### fig5s3-recording-mice-history-bias

> In the mice used for recordings, the right choice bias was larger after a lower-SF than after a higher-SF stimulus.

Results, Information about choice and sensory history encoded by M2 neurons, paragraph 2; Figure 5, figure supplement 3.

##### [169] code id=140f6969 tags=['claim:fig5s3-recording-mice-history-bias']
[... 335 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/^##### \[185\]/{p=1} /^##### \[206\]/{p=0} p' $TMPDIR/ex.txt | cut -c1-2200 | head -c 29900
```

```
##### [185] markdown id=82161242 tags=None
### fig5m-not-correlated-wrong

> In wrong trials, choice preference and previous-stimulus preference were not correlated in either period.

Results, Information about choice and sensory history encoded by M2 neurons, paragraph 3; Figure 5M.

##### [186] code id=38af8613 tags=['claim:fig5m-not-correlated-wrong']
show_history((2, 3)); print("paper r = -0.15 and 0.08, n = 72")
show_reference("prev", (2, 3), "fig5m-not-correlated-wrong")
--- OUT
wrong, stable: r, p = (0.04902860875830163, 0.6352339416818078), n = 96; by mouse {'C57#250': -0.26, 'C57#269': 0.23, 'C57#272': 0.23, 'C57#310': -0.56, 'C57#311': 0.2, 'C57#312': 0.3, 'C57#316': 0.17, 'C57#317': 0.05, 'C57#318': -0.46, 'C57#330': 0.02}

--- OUT
   stricter selections: {'12 trials': (83, 0.06971, 0.53119), '15 trials': (66, 0.02456, 0.84484), '1 spike/s': (83, 0.02481, 0.82383)}
wrong, switching: r, p = (0.12430570557637169, 0.22755761207798844), n = 96; by mouse {'C57#250': -0.48, 'C57#269': 0.56, 'C57#272': -0.28, 'C57#310': 0.74, 'C57#311': 0.34, 'C57#312': -0.06, 'C57#316': 0.62, 'C57#317': 0.46, 'C57#318': -0.77, 'C57#330': 0.59}

--- OUT
   stricter selections: {'12 trials': (83, 0.15088, 0.17334), '15 trials': (66, 0.19974, 0.10785), '1 spike/s': (83, 0.13929, 0.20915)}
paper r = -0.15 and 0.08, n = 72
[... 221 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/^##### \[206\]/{p=1} p' $TMPDIR/ex.txt | cut -c1-3500 | head -c 29900
```

```
##### [206] code id=a597e505 tags=None
TIME = {}
for kind, owner in (("choice", "fig6ce-choice-accuracy-rises"), ("prev", "fig6fh-history-peaks-at-entry")):
    us = [units[i] for i in sel[kind]]
    for k in SEEDS:
        for z in ("ab" if k == 0 else "a"):
            TIME[kind, k, z] = fc.decode_all(us, kind, fc.BINS, fc.seed_of(owner, k), z, NBIN)
print(f"{time.time() - T0:.0f} s since the start")
X = fc.CENTERS
def courses(kind):
    return {(k, z): a for (kd, k, z), a in TIME.items() if kd == kind}
for kind in ("choice", "prev"):
    print(kind); print(pd.DataFrame({COND[c]: TIME[kind, 0, "a"][c].mean(0) for c in range(4)}, index=X).round(3).T.to_string())
--- OUT
1574 s since the start
choice
                     -675   -650   -625   -600   -575   -550   -525   -500   -475   -450   -425   -400   -375   -350   -325   -300   -275   -250   -225   -200   -175   -150   -125   -100   -75    -50    -25     0      25     50     75     100    125    150    175
correct, stable     0.564  0.536  0.546  0.542  0.535  0.512  0.549  0.532  0.516  0.507  0.518  0.525  0.504  0.477  0.481  0.524  0.533  0.511  0.548  0.556  0.541  0.569  0.605  0.631  0.627  0.664  0.683  0.709  0.726  0.699  0.719  0.751  0.732  0.717  0.704
correct, switching  0.600  0.581  0.575  0.578  0.544  0.552  0.565  0.555  0.577  0.551  0.529  0.534  0.520  0.522  0.566  0.524  0.503  0.489  0.506  0.581  0.579  0.587  0.553  0.592  0.584  0.611  0.672  0.645  0.652  0.689  0.715  0.780  0.745  0.740  0.727
wrong, stable       0.463  0.542  0.621  0.543  0.443  0.453  0.485  0.579  0.520  0.551  0.486  0.540  0.542  0.472  0.425  0.473  0.481  0.548  0.534  0.444  0.493  0.636  0.553  0.576  0.623  0.668  0.674  0.666  0.625  0.597  0.662  0.749  0.723  0.713  0.666
[... 280 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; sed -n 1,140p claims/wang-2020.yaml; grep -n "simulat" claims/wang-2020.yaml | cut -c1-200
```

```
Fri Dec 25 23:48:53 UTC 2026
# Claims for Wang, Liu & Yao (2020), "Control of adaptive action selection by secondary motor
# cortex during flexible visual categorization", eLife, doi:10.7554/elife.54474, on
# DRYAD:1c59zw3rs.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-25, protocol pilot-20 as stated in docs/protocol.md, reader role.
#
# Text read: the version of record in PubMed Central (PMC7343391, JATS XML flattened), with
# Results, Methods, and the legends of all figures and figure supplements. No PDF was supplied,
# so no figure was seen. The source data files (Figure 1 source data 1 to Figure 6 source data
# 1), which hold the "complete statistics", are named in the text but not supplied. Claims rest
# on the text and legends; a p-value printed only there or as an asterisk whose comparison the
# text does not name is not recorded.
#
# Code: the paper links none. It names psignifit (Wichmann and Hill 2001), Matlab 2017b fmincon
# with the sqp option, fitcsvm, and GraphPad Prism. Every method below is from the text.
#
# The archive's description (title, abstract, usage notes; no file opened) lists two parts.
# "Behavior": one file per session, with outcome, block type and stimulus per trial, and response
# latency per trial. "Recording": one file per mouse, tracked units after duplicate screening,
[... 138 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/^##### \[227\]/{p=1} p' $TMPDIR/ex.txt | tail -45; python - <<'E'
import nbformat
nb=nbformat.read('entries/wang-2020/reproduce_wang_2020.ipynb',4)
s=nb.cells[227].source; print(s[s.index('fig6gh'):] )
E
for c in fig3s2b fig3s3 fig3s4to6 fig4h fig4s5 fig3s7; do grep -n -A45 "id: $c" claims/wang-2020.yaml | sed -n 1,46p; done
```

```
| `fig5s6ab-correlation-all-bins` | Anticorrelation in all time bins | Reproduced |  |
| `fig5s6cd-earlier-trial-not-coupled` | Choice not coupled to the trial before last | Not reproduced |  |
| `fig5m-not-correlated-wrong` | No correlation in wrong trials | Reproduced |  |
| `fig5s7-ipsi-contra-not-correlated` | Ipsi-contra preference not coupled to history | Blocked: metadata insufficient |  |
| `fig6a-choice-switching-over-stable` | Choice decoded better in the switching period | Reproduced |  |
| `fig6a-choice-correct-over-wrong` | Choice decoded better in correct trials | Reproduced |  |
| `fig6b-history-switching-over-stable` | Previous stimulus decoded better in the switching period | Reproduced |  |
| `fig6b-history-correct-over-wrong` | Previous stimulus decoded better in correct trials | Reproduced |  |
| `fig6ce-choice-accuracy-rises` | Choice accuracy rises during holding | Partially reproduced |  |
| `fig6c-choice-switching-around-onset` | Switching advantage for choice near stimulus onset | Reproduced |  |
| `fig6fh-history-peaks-at-entry` | Previous stimulus accuracy peaks at port entry | Reproduced | seed-sensitive |
| `fig6f-history-switching-entry-and-go` | Switching advantage for history at entry and after Go | Reproduced |  |
| `fig6gh-history-correct-over-wrong-late` | History accuracy falls more in wrong trials | Reproduced |  |

### Blocked claims

- `fig4b-cno-reduces-firing`. The recordings before and after a CNO injection in two mice are not in the dataset. Its recording files hold spikes aligned to the Go signal of task trials for the 11 recorded mice only, and the paper names no other deposit.
- `fig5s4-hemispheres-equal`. The files, their names and the Readme do not give the hemisphere of any recording, which this test needs. Over the 955 ways of assigning the 11 mice to hemispheres with at least 20 neurons a side, 43.5% would give no difference in any of the eight tests, so the data cannot settle it without the labels.
- `fig5s5-correl
[... 335 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "simulat" paper/*.txt | cut -c1-1800 | head -40; ls -la /tmp/dryad/1c59zw3rs/74099/
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/edit_helper.py <<'E'
p='entries/wang-2020/flexcat.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('''def _simulate(th, rng, mode, dc_low, nblocks, maxlen):
    """mode 0: whole session of alternating blocks; a block ends at >= 60 trials with >= 7 of the
    last 10 SF4 trials correct, DC carried over, 0 at the start. mode 1: blocks of 15 trials, each
    starting at DC = dc_low (low-boundary) or -dc_low. Returns signed codes and block ends."""''',
'''def _simulate(th, rng, mode, dc_low, nblocks, maxlen, lead):
    """mode 0: whole session of alternating blocks; a block ends at >= 60 trials with >= 7 of the
    last 10 SF4 trials correct, DC carried over. mode 1: blocks of 15 trials. DC starts at dc_low
    (low-boundary block) or -dc_low, at the first trial of the session (mode 0) or of every block
    (mode 1). The first `lead` trials after a switch show SF4; with 0 every stimulus is drawn from
    STIM_P. Returns signed codes and block ends."""''')
r('''    dc = 0.0; ends = np.empty(nblocks, np.int64); last''','''    dc = dc_low if b == 0 else -dc_low; ends = np.empty(nblocks, np.int64); last''')
r('''                s += 1
            S = (s - 3) / 3
''','''                s += 1
            if L < lead and (j > 0 or mode == 1):
                s = 3
            S = (s - 3) / 3
''')
r('''def simulate_session(par, rng, maxlen=2000):
    """100 blocks as one session, first block type random; returns a trial table and the number of
    blocks stopped at maxlen because 70% was never reached."""
    code, _, capped = _simulate(np.asarray(par), rng, 0, 0.0, 100, maxlen)''',
'''def simulate_session(par, rng, maxlen=2000, init="a", lead=0):
    """100 blocks as one session, first block type random; returns a trial table and the number of
    blocks stopped at maxlen because 70% was never reached. DC at the first trial of the session is
    0 (init 'a') or the value for 70% correct (init 'b'), as in design (S5). lead: number of trials
    after each switch that show SF4. The paper describes none (0); the files have 2, which the
    notebook runs as a variant."""
    code, _, capped = _simulate(np.asarray(par), rng, 0, -LOGIT70 if init == "b" else 0.0, 100, maxlen, lead)''')
r('''def simulate_period(par, rng, period, p_correct):
    """50 low- and 50 high-boundary blocks of 15 trials, as the (D, blk, types) that design gives."""''',
'''def simulate_period(par, rng, period, p_correct, lead=0):
    """50 low- and 50 high-boundary blocks of 15 trials, as the (D, blk, types) that design gives.
    lead: number of first trials of each block that show SF4 (see simulate_session)."""''')
r("_simulate(np.asarray(par), rng, 1, dc_low, 100, PERIOD)","_simulate(np.asarray(par), rng, 1, dc_low, 100, PERIOD, lead)")
open(p,'w').write(s)
E
python $TMPDIR/edit_helper.py; git diff --stat entries; cat > $TMPDIR/dev.py <<'E'
# run chosen notebook cells (by index), with FIT and DEC cached
import sys,os,pickle,io,contextlib,time
import nbformat
ROOT=''
sys.path.insert(0,ROOT+'entries/wang-2020')
T=os.environ['TMPDIR']
def load(cells):
    nb=nbformat.read(T+'/orig.ipynb',4); g={'__name__':'__main__'}
    for i in cells:
        src=nb.cells[i].source
        f=T+f'/cell{i}.pkl'
        buf=io.StringIO()
        with contextlib.redirect_stdout(buf):
            if i==41:
                if os.path.exists(f):
                    src=src.replace("for k in SEEDS:","for k in []:").replace('for g, r in FIT[0].items():\n    print(g, sum(v["fits"] for v in r.values()), sum(v["bad"] for v in r.values()), sum(v["bound"] for v in r.values()))','')
                    exec(src,g); g['FIT'][:]=pickle.load(open(f,'rb'))
                else:
                    exec(src,g); pickle.dump(g['FIT'],open(f,'wb'))
            else: exec(src,g)
    return g
E
cp entries/wang-2020/reproduce_wang_2020.ipynb $TMPDIR/orig.ipynb
PY=executed/wang-2020/.venv/bin/python; ls executed/wang-2020/.venv/bin | head -5
cat > $TMPDIR/d1.py <<'E'
import sys,os; sys.path.insert(0,os.environ['TMPDIR'])
from dev import load; import time
t=time.time(); g=load([1,9,24,35,41,91,99]); print('loaded',time.time()-t)
E
export PYTHONPYCACHEPREFIX=$TMPDIR/pyc NUMBA_CACHE_DIR=$TMPDIR/numba; time $PY $TMPDIR/d1.py; git status --short entries
```

```
entries/wang-2020/flexcat.py | 28 ++++++++++++++++++----------
 1 file changed, 18 insertions(+), 10 deletions(-)
activate
activate.bat
activate.csh
activate.fish
activate.nu
loaded 810.3390138149261

real	13m32.282s
user	50m47.156s
sys	0m3.863s
 M entries/wang-2020/flexcat.py
```

**Agent**

The fits are cached now, so later steps skip that 13-minute wait. Next I'm timing the simulation variants on the claim's own seed, before scaling up.

**Agent calls Bash**

```bash
cat > $TMPDIR/d2.py <<'E'
import sys,os,time; sys.path.insert(0,os.environ['TMPDIR'])
from dev import load
g=load([1,9,24,35,41,91,99])
exec('''
def simulate(claim, k, model, init="a", lead=0):
    rng = np.random.default_rng(fc.seed_of(claim, SEEDS[k]))
    for m in ([1, 4] if model == 4 else [1]):
        out = [fc.simulate_session(FIT[k]["all"][x, "all", m, init]["par"], rng, init=init, lead=lead) for x in mice]
    return {x: o[0] for x, o in zip(mice, out)}, sum(o[1] for o in out)
t0=time.time()
c="fig3s2b-simulated-reversal"
for k,i,l in [(0,"a",0),(0,"b",0)]+[(k,"a",2) for k in range(5)]:
    for m in (1,4):
        sim,cap=simulate(c,k,m,i,l); line=[]
        for r in "ab":
            s=np.array([fc.trials_to_reverse(t,r) for t in sim.values()])
            line.append(f"({r}) {np.nanmean(s):.2f} v {rev[r].mean():.2f} p {fc.signrank(s,rev[r]):.4f} out {outside(sim.values(),s,r)}")
        print(k,i,l,m,line)
print("t",time.time()-t0,flush=True)
c="fig3s2d-simulated-boundary"
for i,l in (("b",0),("a",2)):
    for m in (1,4):
        sim=simulate(c,0,m,i,l)[0]; b=boundaries(sim,sf_fig1,*fc.BOUNDARY_READINGS["log, free"]); a=bound1["log, free"] if "bound1" in globals() else boundaries(fig1,sf_fig1)
        print(i,l,m,b.mean(0),[fc.signrank(b[:,j],a[:,j]) for j in (0,1)])
print("t",time.time()-t0,flush=True)
''',g)
exec('''
def recover(jobs):
    return {key: f["par"] for key, f in fc.fit_many({key: (D, blk, fc.make_folds(types, rng, RUNS), m) for key, (D, blk, types, m) in jobs.items()}, RUNS).items()}
def agreement(orig, rec, model):
    out = {}
    for i in fc.FREE[model]:
        r, p = stats.pearsonr(orig[:, i], rec[:, i]); out[fc.PARAMS[i]] = (r, p, fc.signrank(orig[:, i], rec[:, i]))
    return out
t0=time.time(); rng=np.random.default_rng(fc.seed_of("fig3s4to6-parameter-recovery",0)); jobs={}
for m in (1,4):
    for j,x in enumerate(mice):
        D,blk,ty=fc.design(fc.simulate_session(par(FIT[0]["all"],"all",m,"b")[j],rng,init="b")[0],"all",init="b"); jobs["all",m,j]=(D,blk,ty,m)
rec=recover(jobs)
for m in (1,4): print("b",m,agreement(par(FIT[0]["all"],"all",m,"b"),np.array([rec["all",m,j] for j in range(10)]),m))
print("recovery all, one seed",time.time()-t0,flush=True)
t0=time.time(); jobs={}
for m in (1,4):
    for j in range(10): jobs[m,j]=(*fc.simulate_period(par(FIT[0]["fig1"],"switching",m)[j],rng,"switching",.3,2),m)
rec=recover(jobs)
for m in (1,4): print("switching lead",m,agreement(par(FIT[0]["fig1"],"switching",m),np.array([rec[m,j] for j in range(10)]),m))
print("recovery switching, one seed",time.time()-t0,flush=True)
t0=time.time()
o={s: np.mean([t["ok"][(t["stim"]==4)&t["switching"]&(t["pos"]<1)].mean() for t in TAB["m2"][s].values()]) for s in ("saline","cno")}; print(o)
gen=np.random.default_rng(fc.seed_of(OWNER["m2"],0))
R={tr: fc.fit_group(TAB["m2"][tr],SPEC2,gen,0.2,RUNS) for tr in ("saline","cno")}
print("m2 refit",time.time()-t0, "same as main:", max(abs(R[tr][k]["par"]-FIT[0]["m2",tr][k]["par"]).max() for tr in R for k in R[tr]))
''',g)
E
time $PY $TMPDIR/d2.py
```

```
Exit code 126
/bin/bash: line 56: /tmp/claude-1001/d2.py: Permission denied

real	0m0.001s
user	0m0.001s
sys	0m0.000s
```

**Agent calls Bash**

```bash
cat > $TMPDIR/run.sh <<'E'
export PYTHONPYCACHEPREFIX=$TMPDIR/pyc NUMBA_CACHE_DIR=$TMPDIR/numba
exec executed/wang-2020/.venv/bin/python -u "$@"
E
time bash $TMPDIR/run.sh $TMPDIR/d2.py
```

```
0 a 0 1 ['(a) 7.49 v 6.43 p 0.0273 out 0', '(b) -1.48 v 4.21 p 0.0039 out 2']
0 a 0 4 ['(a) 6.77 v 6.43 p 0.0645 out 0', '(b) -4.09 v 4.21 p 0.0020 out 2']
0 b 0 1 ['(a) 7.76 v 6.43 p 0.0137 out 0', '(b) -1.21 v 4.21 p 0.0059 out 2']
0 b 0 4 ['(a) 6.86 v 6.43 p 0.0645 out 0', '(b) -4.02 v 4.21 p 0.0020 out 2']
0 a 2 1 ['(a) 8.97 v 6.43 p 0.0020 out 0', '(b) 5.06 v 4.21 p 0.0020 out 0']
0 a 2 4 ['(a) 7.65 v 6.43 p 0.0039 out 0', '(b) 4.60 v 4.21 p 0.1309 out 0']
1 a 2 1 ['(a) 9.06 v 6.43 p 0.0020 out 0', '(b) 4.99 v 4.21 p 0.0488 out 0']
1 a 2 4 ['(a) 7.26 v 6.43 p 0.0039 out 0', '(b) 3.41 v 4.21 p 0.5566 out 1']
2 a 2 1 ['(a) 8.74 v 6.43 p 0.0020 out 0', '(b) 5.08 v 4.21 p 0.0039 out 0']
2 a 2 4 ['(a) 7.40 v 6.43 p 0.0371 out 0', '(b) 4.29 v 4.21 p 0.7695 out 0']
3 a 2 1 ['(a) 8.78 v 6.43 p 0.0039 out 0', '(b) 9.27 v 4.21 p 0.0273 out 1']
3 a 2 4 ['(a) 7.68 v 6.43 p 0.0098 out 0', '(b) 4.70 v 4.21 p 0.0371 out 0']
4 a 2 1 ['(a) 8.61 v 6.43 p 0.0020 out 0', '(b) 4.80 v 4.21 p 0.0371 out 0']
4 a 2 4 ['(a) 7.47 v 6.43 p 0.0098 out 0', '(b) 4.54 v 4.21 p 0.3750 out 0']
t 2.7812273502349854
b 0 1 [0.07570494 0.12054943] [0.001953125, 0.064453125]
b 0 4 [0.07610236 0.12258845] [0.001953125, 0.009765625]
a 2 1 [0.0762528  0.12149472] [0.001953125, 0.083984375]
a 2 4 [0.07524286 0.12299426] [0.001953125, 0.00390625]
t 2.9061825275421143
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit_nb.py <<'E'
import nbformat,os
src=os.environ['TMPDIR']+'/orig.ipynb'; nb=nbformat.read(src,4); C=nb.cells
def r(i,a,b):
    assert C[i].source.count(a)==1,(i,C[i].source.count(a),a); C[i].source=C[i].source.replace(a,b)
new=[]  # (after index, cell)
def add(after,kind,src,id,tags=None):
    c=(nbformat.v4.new_code_cell if kind=='code' else nbformat.v4.new_markdown_cell)(src); c['id']=id
    if tags: c.metadata['tags']=tags
    new.append((after,c))
# neuron counts: the nearest alternatives in the finding's own cell
C[18].source+='''
low = [min(fc.counts(u, -700, 0)[np.r_[p]].mean() / 0.7 if len(np.r_[p]) else 0 for p in fc.groups(u, "choice")) for u in units]
print("nearest rules, choice / previous stimulus: more than 1 spike/s in every condition", tuple(sum(low[i] > 1 for i in fc.select(units, k, 10, 0)) for k in ("choice", "prev")),
      "; at least 13 trials", tuple(len(fc.select(units, k, 13, 0.5)) for k in ("choice", "prev")))'''
add(9999,'code','''# Response latencies by group: no unit in the Readme or in the variable's name (rsp_vector_cw), values of the size of milliseconds
import re
with zipfile.ZipFile(fc.ZIP) as z:
    text = z.read(next(n for n in z.namelist() if n.endswith("Readme.txt"))).decode("utf8", "replace")
print("lines of the Readme on latency:", [l.strip() for l in text.splitlines() if re.search("latenc|rsp_vector", l, re.I)])
for g in ("fig1", "m2", "gfp", "rec", "mpfc", "ofc"):
    x = np.concatenate([s["latency"] for s in sessions if s["group"] == g]); print(f"{g:5s} median {np.median(x):.0f}, 1st to 99th percentile {np.quantile(x, .01):.0f} to {np.quantile(x, .99):.0f}")''','lat0unit',['finding-latency-unit'])
# simulations
r(99,'def simulate(claim, k, model, init="a"):','def simulate(claim, k, model, init="a", lead=0):')
r(99,'"""Simulated session (50 + 50 blocks) of each mouse, from its fit to all trials under seed k"""','''"""Simulated session (50 + 50 blocks) of each mouse, from its fit to all trials under seed k. lead: trials after each switch
    that show SF4. The claims file draws every stimulus at random (0); in the files the first two are always SF4 (2, a variant)"""''')
r(99,'["par"], rng) for x in mice]','["par"], rng, init=init, lead=lead) for x in mice]')
r(101,'''for k in range(5):
    for init in ("ab" if k == 0 else "a"):
        for model in (1, 4):
            sim, capped = simulate("fig3s2b-simulated-reversal", k, model, init)
''','''for k, init, lead in [(k, i, 0) for k in range(5) for i in ("ab" if k == 0 else "a")] + [(k, "a", 2) for k in range(5)]:
        if (k, lead) == (0, 2): print("\\nVariant, the first two trials after every switch show SF4, as in the files:")
        for model in (1, 4):
            sim, capped = simulate("fig3s2b-simulated-reversal", k, model, init, lead)
''')
r(104,'''for k in range(5):
    for init in ("ab" if k == 0 else "a"):
        sims = {m: simulate("fig3s2d-simulated-boundary", k, m, init)[0] for m in (1, 4)}
''','''for k, init, lead in [(k, i, 0) for k in range(5) for i in ("ab" if k == 0 else "a")] + [(0, "a", 2)]:
        if lead: print("\\nVariant, the first two trials after every switch show SF4, as in the files:")
        sims = {m: simulate("fig3s2d-simulated-boundary", k, m, init, lead)[0] for m in (1, 4)}
''')
r(107,'''    for k in range(5):
        for model in (1, 4):
            m = low_high(simulate("fig3s3-performance-asymmetry", k, model)[0], skip).mean(0)
            print(f"  model {model}, seed + {SEEDS[k]}: low''','''    for k, init, lead in [(k, "a", 0) for k in range(5)] + [(0, "b", 0), (0, "a", 2)]:
        for model in (1, 4):
            m = low_high(simulate("fig3s3-performance-asymmetry", k, model, init, lead)[0], skip).mean(0)
            print(f"  model {model}, seed + {SEEDS[k]}, DC start ({init}){', variant with SF4 on the first two trials after a switch' if lead else ''}: low''')
C[110].source+='''
# The other reading of DC at the first trial of a session (b, 70% correct), for the fits to all trials: simulated and refitted with it
def passed(o, rec): return {name: (round(r, 3), round(ps, 3), bool(r > 0 and pr < 0.05 and ps >= 0.05)) for name, (r, pr, ps) in agreement(*o, rec).items()}
def refit_all(k, init, lead=0):
    """{model: {parameter: (r, signed rank p, agrees)}}; originals from the fits under the claim's seed, simulation and folds under seed k"""
    global rng
    rng = np.random.default_rng(fc.seed_of("fig3s4to6-parameter-recovery", SEEDS[k])); o = {m: par(FIT[0]["all"], "all", m, init) for m in (1, 4)}
    jobs = {(m, j): (*fc.design(fc.simulate_session(o[m][j], rng, init=init, lead=lead)[0], "all", init=init), m) for m in (1, 4) for j in range(10)}
    rec = recover(jobs); return {m: passed((o[m],), np.array([rec[m, j] for j in range(10)]), m) for m in (1, 4)}
def passed(o, rec, m): return {name: (round(r, 3), round(ps, 3), bool(r > 0 and pr < 0.05 and ps >= 0.05)) for name, (r, pr, ps) in agreement(o[0], rec, m).items()}
def n_agree(res): return sum(v[2] for d in res.values() for v in d.values()), sum(len(d) for d in res.values())
B = [refit_all(k, "b") for k in range(5)]
print("\\nDC start (b), fits to all trials, claim's seed (r, signed rank p, agrees):", B[0]); print("DC start (b), parameters that agree under the five seeds:", [n_agree(x) for x in B])
print("Variant, the first two trials after a switch show SF4, DC start (a), fits to all trials:", n_agree(refit_all(0, "a", 2)))'''
# tidy the helper trio above
s=C[110].source
s=s.replace('''def passed(o, rec): return {name: (round(r, 3), round(ps, 3), bool(r > 0 and pr < 0.05 and ps >= 0.05)) for name, (r, pr, ps) in agreement(*o, rec).items()}
''','').replace('''def passed(o, rec, m): return {name: (round(r, 3), round(ps, 3), bool(r > 0 and pr < 0.05 and ps >= 0.05)) for name, (r, pr, ps) in agreement(o[0], rec, m).items()}
''','').replace('passed((o[m],), np.array','passed(o[m], np.array').replace('def refit_all(','''def passed(o, rec, m): return {name: (round(r, 3), round(ps, 3), bool(r > 0 and pr < 0.05 and ps >= 0.05)) for name, (r, pr, ps) in agreement(o, rec, m).items()}
def refit_all(''')
C[110].source=s
r(147,'''for pc in (0.3, 0.2):
    for k in (range(5) if pc == 0.3 else [0]):
''','''for pc, lead in ((0.3, 0), (0.2, 0), (0.3, 2)):
    if lead: print("Variant, the first two trials of every block show SF4, as in the files:")
    for k in (range(5) if pc == 0.3 else [0]):
''')
r(147,'"switching", pc), m)','"switching", pc, lead), m)')
# starting DC
add(222,'markdown','''### Check: the DC at which the switching period starts

Methods start the models at 20% correct for the mice of Figures 4 to 6. On the first trial after a switch these mice are correct on 27 to 35% (table above). This cell refits the switching period with a start of 30%, and with each mouse's own correct rate on that trial (saline and CNO pooled), and repeats the tests of Figure 4, its controls and the recorded mice. The folds are drawn anew.''','start0md')
add(222,'code','''def own_rate(g, m):
    t = [TAB["rec"][m]] if g == "rec" else [TAB[g][tr][m] for tr in ("saline", "cno")]
    return float(np.concatenate([x["ok"][x["switching"] & (x["pos"] == 0)] for x in t]).mean())
ALT = {}
for start in ("30%", "own"):
    gen = {c: np.random.default_rng(fc.seed_of(c, 1)) for c in dict.fromkeys(OWNER.values())}
    for g in ("m2", "gfp", "mpfc", "ofc", "rec"):
        for tr in (("saline", "cno") if g != "rec" else (None,)):
            tabs = TAB["rec"] if g == "rec" else TAB[g][tr]; R = {}
            for m, t in tabs.items(): R.update(fc.fit_group({m: t}, [("switching", 1, "a"), ("switching", 4, "a")], gen[OWNER[g]], 0.3 if start == "30%" else own_rate(g, m), RUNS))
            ALT[start, g, tr] = R
print("own correct rate on the first trial after a switch, M2 mice:", [round(own_rate("m2", m), 2) for m in TAB["m2"]["cno"]], "; recorded mice:", [round(own_rate("rec", m), 2) for m in TAB["rec"]])
for start in ("20%", "30%", "own"):
    F = lambda g, tr: FIT[0][(g, tr) if tr else g] if start == "20%" else ALT[start, g, tr]
    print(f"\\nswitching period starts at {start}{' correct rate' if start == 'own' else ' correct'}")
    for g in ("m2", "gfp", "mpfc", "ofc"):
        P = {(m, fc.PARAMS[i]): (a[:, i].mean(), b[:, i].mean(), fc.signrank(a[:, i], b[:, i])) for m in (1, 4) for a, b in [(par(F(g, "saline"), "switching", m), par(F(g, "cno"), "switching", m))] for i in fc.FREE[m]}
        if g == "m2": print("  M2, saline, CNO, p:", {f"model {m} {n}": tuple(round(float(x), 4) for x in v) for (m, n), v in P.items()})
        else: print(f"  {g}, parameters with p < 0.05:", {f"model {m} {n}": tuple(round(float(x), 4) for x in v) for (m, n), v in P.items() if v[2] < 0.05}, f"; smallest p {min(v[2] for v in P.values()):.4f}")
    for m in (1, 4):
        c = np.array([[fc.dc_curve(TAB["m2"][tr][x], "switching", F("m2", tr)[x, "switching", m, "a"]["par"], dict(zip(("20%", "30%"), (0.2, 0.3))).get(start) or own_rate("m2", x)) for tr in ("saline", "cno")] for x in TAB["m2"]["cno"]])
        c = (c[:, :, 0] - c[:, :, 1]) / 2; A = fc.rm_anova2(c)[0]; move = np.abs(c - c[:, :, :1]).mean(0)
        print(f"  M2, DC of model {m}: treatment p = {A['A'][3]:.4f}, treatment x trial p = {A['AxB'][3]:.4f}, change by trial 15 saline {move[0, -1]:.3f}, CNO {move[1, -1]:.3f}; by trial 5 {move[0, 4]:.3f}, {move[1, 4]:.3f}")
    print("  recorded mice:", {n: (round(float(x.mean()), 3), round(fc.signrank(x), 4)) for n, x in (("gamma1, model 4", par(F("rec", None), "switching", 4)[:, 3]), ("gamma2, model 4", par(F("rec", None), "switching", 4)[:, 4]), ("alpha1, model 1", par(F("rec", None), "switching", 1)[:, 0]))},
          "; M2 mice under saline, alpha1 of model 1:", (round(float(par(F("m2", "saline"), "switching", 1)[:, 0].mean()), 3), round(fc.signrank(par(F("m2", "saline"), "switching", 1)[:, 0]), 4)))''','start0code',['check-starting-dc'])
# duplicates
C[223].source=C[223].source.replace("this cell repeats the neuronal numbers without the seven.","this cell repeats the test of every neuronal claim, under the claim's seed, without the seven.")
s=C[224].source; j=s.index('for kind, owner in')
C[224].source=s[:j]+'''print("Figure 5, figure supplement 6A and 6B:"); show_sliding(sel_d["prev"], "prev"); print("Figure 5, figure supplement 6C and 6D:"); show_sliding(sel_d["prev"], "prev2")
D6 = {kind: {c: x[:, 0] for c, x in fc.decode_all([units[i] for i in sel_d[kind]], kind, [(-700, 0)], fc.seed_of(o), "a", NRES).items()} for kind, o in (("choice", "fig6a-choice-switching-over-stable"), ("prev", "fig6b-history-switching-over-stable"))}
for kind, x in D6.items():
    print(f"Figure 6 accuracy, {kind}:", {COND[c]: round(float(v.mean()), 3) for c, v in x.items()}, "; rank sum p:", {f"{COND[p]} against {COND[q]}": float(f"{stats.ranksums(x[p], x[q]).pvalue:.1e}") for p, q in PAIRS[kind]})
TD = {kind: fc.decode_all([units[i] for i in sel_d[kind]], kind, fc.BINS, fc.seed_of(o), "a", NBIN) for kind, o in (("choice", "fig6ce-choice-accuracy-rises"), ("prev", "fig6fh-history-peaks-at-entry"))}
print("Figure 6C to 6E, r and p of accuracy for choice with time:", {COND[c]: tuple(float(f"{v:.3g}") for v in stats.pearsonr(X[hold], TD["choice"][c].mean(0)[hold])) for c in range(4)})
d, p = fc.sidak_bins(TD["choice"][1], TD["choice"][0]); up = (d > 0) & (p < 0.05)
print("Figure 6C, bins higher in the switching period:", X[up].tolist(), "; within 200 ms of stimulus onset:", int(np.sum(up & (X >= -700) & (X <= -300))), "of", int(up.sum()))
print("Figure 6F to 6H, bin of highest accuracy for the previous stimulus:", {COND[c]: int(X[TD["prev"][c].mean(0).argmax()]) for c in range(4)})
d, p = fc.sidak_bins(TD["prev"][1], TD["prev"][0]); up = (d > 0) & (p < 0.05)
print("Figure 6F, bins higher in the switching period: port entry to stimulus", int(np.sum(up & (X >= -700) & (X <= -500))), "of 8, after Go", int(np.sum(up & (X > 0) & (X <= 200))), "of 7")
for j, period in enumerate(PER):
    d, p = fc.sidak_bins(TD["prev"][j], TD["prev"][j + 2]); f = [TD["prev"][c].mean(0)[pre].mean() - TD["prev"][c].mean(0)[late].mean() for c in (j, j + 2)]
    print(f"Figure 6G and 6H, {period}: fall to Go in correct {f[0]:+.3f}, wrong {f[1]:+.3f}; bins correct > wrong after stimulus onset {int(np.sum((d > 0) & (p < 0.05) & late))} of 20")'''
order=[]
for i,c in enumerate(C):
    order.append(c)
    order+= [n for a,n in new if a==i]
    if i==22: order+=[n for a,n in new if a==9999]
nb.cells=order
nbformat.validate(nb); nbformat.write(nb,'entries/wang-2020/reproduce_wang_2020.ipynb')
print(len(nb.cells))
E
python $TMPDIR/edit_nb.py
cat > $TMPDIR/dev2.py <<'E'
import sys,os,pickle,io,contextlib,time,nbformat
sys.path.insert(0,'entries/wang-2020'); T=os.environ['TMPDIR']
C=nbformat.read('entries/wang-2020/reproduce_wang_2020.ipynb',4).cells
ids={c['id']:c for c in C}; old=nbformat.read(T+'/orig.ipynb',4).cells
def run(quiet,loud):
    g={'__name__':'__main__'}
    for q,lst in ((1,quiet),(0,loud)):
        for i in lst:
            c=ids[i] if isinstance(i,str) else ids[old[i]['id']]; s=c.source; t=time.time()
            with (contextlib.redirect_stdout(io.StringIO()) if q else contextlib.nullcontext()):
                if i==41:
                    s=s.replace("for k in SEEDS:","for k in []:"); a=s.index('for g, r in FIT[0]'); b=s.index('print("\\nTrials per mouse'); s=s[:a]+s[b:]
                    exec(s,g); g['FIT'][:]=pickle.load(open(T+'/cell41.pkl','rb'))
                else: exec(s,g)
            if not q: print(f'=== cell {i}: {time.time()-t:.1f} s\n',flush=True)
E
printf 'from dev2 import run\nrun([1,9,24,35,41,91,99],[101,104,107,110])' > $TMPDIR/a.py
printf 'from dev2 import run\nrun([1,9,24,41,99,110,113,130],[147,"start0code"])' > $TMPDIR/b.py
sed -i 's/recover_dummy//' $TMPDIR/b.py
(time bash $TMPDIR/run.sh $TMPDIR/a.py) 2>&1 | cut -c1-900 | grep -v "seed + [1-4]000.*DC start (a), \(log\|SF\)"
```

**Agent calls Bash**

```bash
printf 'from dev2 import run\nrun([1,9,24,41,99,110,113,130],[147,"start0code"])' > $TMPDIR/b.py; (time bash $TMPDIR/run.sh $TMPDIR/b.py) 2>&1 | cut -c1-1500
```

**Agent calls Bash**

```bash
cat > $TMPDIR/c.py <<'E'
from dev2 import run
run([1,18,22,41,171,178],["lat0unit",18])
E
(time bash $TMPDIR/run.sh $TMPDIR/c.py) 2>&1 | cut -c1-900; date -u
```

```
231
seed + 0, DC start (a), model 1: (a) simulated 7.49, actual 6.43, p = 0.0273, no crossing 0, outside the data 0; (b) simulated -1.48, actual 4.21, p = 0.0039, no crossing 0, outside the data 2; blocks cut at 2000 trials 0
seed + 0, DC start (a), model 4: (a) simulated 6.77, actual 6.43, p = 0.0645, no crossing 0, outside the data 0; (b) simulated -4.09, actual 4.21, p = 0.0020, no crossing 0, outside the data 2; blocks cut at 2000 trials 0
seed + 0, DC start (b), model 1: (a) simulated 7.76, actual 6.43, p = 0.0137, no crossing 0, outside the data 0; (b) simulated -1.21, actual 4.21, p = 0.0059, no crossing 0, outside the data 2; blocks cut at 2000 trials 0
seed + 0, DC start (b), model 4: (a) simulated 6.86, actual 6.43, p = 0.0645, no crossing 0, outside the data 0; (b) simulated -4.02, actual 4.21, p = 0.0020, no crossing 0, outside the data 2; blocks cut at 2000 trials 0
seed + 1000, DC start (a), model 1: (a) simulated 7.34, actual 6.43, p = 0.3750, no crossing 0, outside the data 0; (b) simulated 1.07, actual 4.21, p = 0.0137, no crossing 0, outside the data 2; blocks cut at 2000 trials 0
seed + 1000, DC start (a), model 4: (a) simulated 6.32, actual 6.43, p = 0.5566, no crossing 0, outside the data 0; (b) simulated 0.60, actual 4.21, p = 0.0020, no crossing 0, outside the data 2; blocks cut at 2000 trials 0
seed + 2000, DC start (a), model 1: (a) simulated 7.18, actual 6.43, p = 0.0645, no crossing 0, outside the data 0; (b) simulated 1.61, actual 4.21, p = 0.0020, no crossing 0, outside the data 2; blocks cut at 2000 trials 0
seed + 2000, DC start (a), model 4: (a) simulated 6.43, actual 6.43, p = 1.0000, no crossing 0, outside the data 0; (b) simulated 2.76, actual 4.21, p = 0.0020, no crossing 0, outside the data 0; blocks cut at 2000 trials 0
seed + 3000, DC start (a), model 1: (a) simulated 7.26, actual 6.43, p = 0.4316, no crossing 0, outside the data 0; (b) simulated 5.23, actual 4.21, p = 0.1055, no crossing 0, outside the data 3; blocks cut at 20
[... 104 more lines not kept]
```

```
first DC for 30% correct, seed + 0: model 1: recovered gamma2 saline 0.478, CNO 0.178, p = 0.0098; model 4: recovered gamma2 saline 0.434, CNO 0.247, p = 0.0273
first DC for 30% correct, seed + 1000: model 1: recovered gamma2 saline 0.479, CNO 0.198, p = 0.0137; model 4: recovered gamma2 saline 0.411, CNO 0.254, p = 0.0195
first DC for 30% correct, seed + 2000: model 1: recovered gamma2 saline 0.513, CNO 0.238, p = 0.0137; model 4: recovered gamma2 saline 0.444, CNO 0.279, p = 0.0273
first DC for 30% correct, seed + 3000: model 1: recovered gamma2 saline 0.458, CNO 0.291, p = 0.0645; model 4: recovered gamma2 saline 0.421, CNO 0.270, p = 0.0137
first DC for 30% correct, seed + 4000: model 1: recovered gamma2 saline 0.488, CNO 0.249, p = 0.0273; model 4: recovered gamma2 saline 0.438, CNO 0.261, p = 0.0645
first DC for 20% correct, seed + 0: model 1: recovered gamma2 saline 0.468, CNO 0.183, p = 0.0098; model 4: recovered gamma2 saline 0.436, CNO 0.258, p = 0.0098
Variant, the first two trials of every block show SF4, as in the files:
first DC for 30% correct, seed + 0: model 1: recovered gamma2 saline 0.477, CNO 0.203, p = 0.0371; model 4: recovered gamma2 saline 0.429, CNO 0.259, p = 0.0195
first DC for 30% correct, seed + 1000: model 1: recovered gamma2 saline 0.505, CNO 0.207, p = 0.0039; model 4: recovered gamma2 saline 0.406, CNO 0.253, p = 0.0645
first DC for 30% correct, seed + 2000: model 1: recovered gamma2 saline 0.497, CNO 0.244, p = 0.0488; model 4: recovered gamma2 saline 0.427, CNO 0.256, p = 0.0371
first DC for 30% correct, seed + 3000: model 1: recovered gamma2 saline 0.470, CNO 0.295, p = 0.0488; model 4: recovered gamma2 saline 0.426, CNO 0.262, p = 0.0137
first DC for 30% correct, seed + 4000: model 1: recovered gamma2 saline 0.498, CNO 0.238, p = 0.0137; model 4: recovered gamma2 saline 0.436, CNO 0.259, p = 0.0645
=== cell 147: 75.9 s

own correct rate on the first trial after a switch, M2 mice: [0.42, 0.31, 0.29, 0.3, 0.24, 0.45, 0.19, 0.22, 0.
[... 33 more lines not kept]
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/c.py", line 2, in <module>
    run([1,18,22,41,171,178],["lat0unit",18])
    ~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/dev2.py", line 13, in run
    exec(s,g); g['FIT'][:]=pickle.load(open(T+'/cell41.pkl','rb'))
    ~~~~^^^^^
  File "<string>", line 9, in <module>
NameError: name 'fig1' is not defined

real	0m9.519s
user	0m9.735s
sys	0m0.352s
Sat Dec 26 00:14:11 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/c.py <<'E'
import dev2, os
from dev2 import ids, old
C={i:(ids[i] if isinstance(i,str) else ids[old[i]['id']]) for i in (224,)}
class X(dict): pass
stub={'cell_type':'code','id':'stub','source':'''
NRES,NBIN=80,8
PAIRS = dict(choice=((1, 0), (0, 2), (1, 3)), prev=((1, 0), (1, 3), (0, 2)))
X=fc.CENTERS; hold=X<0; pre=(X>=-700)&(X<=-500); late=(X>-500)&(X<=0); PER=("stable","switching")
'''}
class N:
    def __init__(s,d): s.source=d['source']
ids['stub']=N(stub)
dev2.run([1,18,22,171,178,'stub'],['lat0unit',18,224])
E
sed -i 's/^    for q,lst/    for q,lst/' $TMPDIR/dev2.py
(time bash $TMPDIR/run.sh $TMPDIR/c.py) 2>&1 | cut -c1-700; date -u
grep -n "assumed\|agrees" tools/entry.py | head -30
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/c.py", line 13, in <module>
    dev2.run([1,18,22,171,178,'stub'],['lat0unit',18,224])
    ~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/dev2.py", line 14, in run
    else: exec(s,g)
          ~~~~^^^^^
  File "<string>", line 3, in <module>
NameError: name 'zipfile' is not defined. Did you forget to import 'zipfile'?

real	0m10.232s
user	0m10.441s
sys	0m0.366s
Sat Dec 26 00:14:37 UTC 2026
427:                agreed[r["claim"]] = r.get("outcome") if r.get("agrees") else None
```

**Agent calls Bash**

```bash
sed -i 's/^import re$/import re, zipfile/; s/treatment p = {A\[.A.\]\[3\]:.4f}, treatment x trial p = {A\[.AxB.\]\[3\]:.4f}/treatment p = {A["A"][3]:.3g}, treatment x trial p = {A["AxB"][3]:.3g}/' $TMPDIR/edit_nb.py; grep -c 'AxB"\]\[3\]:.3g' $TMPDIR/edit_nb.py; python $TMPDIR/edit_nb.py; (time bash $TMPDIR/run.sh $TMPDIR/c.py) 2>&1 | cut -c1-600
sed -n 395,470p tools/entry.py
```

```
1
231
lines of the Readme on latency: ['log.rsp_vector_cw: response latency of each trial.']
fig1  median 1180, 1st to 99th percentile 832 to 3129
m2    median 1490, 1st to 99th percentile 1140 to 4380
gfp   median 1480, 1st to 99th percentile 1190 to 3400
rec   median 1490, 1st to 99th percentile 1087 to 3581
mpfc  median 1960, 1st to 99th percentile 840 to 4701
ofc   median 1870, 1st to 99th percentile 849 to 5621
=== cell lat0unit: 0.0 s

tracked for at least 2 sessions: 397 ; pass for choice: 150 (paper 113); for previous stimulus: 96 (paper 72)
stricter rules, choice / previous stimulus: {'10 trials, 0 spikes/s': (167, 106), '10 trials, 1 spikes/s': (122, 83), '12 trials, 0.5 spikes/s': (122, 83), '15 trials, 0.5 spikes/s': (101, 66)}
nearest rules, choice / previous stimulus: more than 1 spike/s in every condition (111, 76) ; at least 13 trials (107, 76)
=== cell 18: 1.0 s

units left out: [('C57#247', 3), ('C57#272', 8), ('C57#272', 47), ('C57#272', 51), ('C57#272', 57), ('C57#311', 57), ('C57#318', 11)] ; neurons for choice 146 , previous stimulus 93
Figure 5K r, p: [(0.27995, 0.00062), (0.20364, 0.01369)] ; 5L: [(-0.83072, 0.0), (-0.87593, 0.0)] ; 5M: [(0.04697, 0.65485), (0.13844, 0.1857)]
Figure 5, figure supplement 6A and 6B:
stable: 93 neurons, bins with r < 0 and p < 0.05: 35 of 35; bins with p >= 0.05: 0; r from -0.93 to -0.78, largest p 1.6e-20
[... 98 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import os
p=os.environ['TMPDIR']+'/edit_nb.py'; s=open(p).read()
a=s.index("C[18].source+='''"); b=s.index("add(9999,'code'")
s=s[:a]+"""C[18].source+='''
def lowest_rate(u, kind): return min(fc.counts(u, -700, 0)[np.r_[p]].mean() / 0.7 for p in fc.groups(u, kind))
print("nearest rules, choice / previous stimulus: more than 1 spike/s in every condition", tuple(sum(lowest_rate(units[i], k) > 1 for i in fc.select(units, k, 10, 0)) for k in ("choice", "prev")),
      "; at least 13 trials", tuple(len(fc.select(units, k, 13, 0.5)) for k in ("choice", "prev")))'''
r(19,'''    rate = [c[np.r_[p]].mean() if len(np.r_[p]) else 0 for p in g["choice"]]
''','''    rate, rate_prev = ([c[np.r_[p]].mean() if len(np.r_[p]) else 0 for p in g[k]] for k in ("choice", "prev"))
''')
r(19,'peak=max(rate), low=min(rate))','peak=max(rate), low=min(rate), peak_prev=max(rate_prev), low_prev=min(rate_prev))')
r(19,'(NT[col] > rate)','(NT[col + "_prev" * (k == "prev")] > rate)')
"""+s[b:]
open(p,'w').write(s)
E
python $TMPDIR/edit_nb.py
cat > $TMPDIR/e.py <<'E'
import dev2; dev2.run([1],[18,19])
E
bash $TMPDIR/run.sh $TMPDIR/e.py | grep -A12 "nearest\|Other rules"
```

```
231
nearest rules, choice / previous stimulus: more than 1 spike/s in every condition (111, 77) ; at least 13 trials (107, 76)
=== cell 18: 1.1 s

unit: sessions, smallest choice group, smallest previous-stimulus group, peak rate
C57#247 1: 8, 24, 16, 6.0; 3: 5, 14, 9, 0.3; 5: 4, 10, 7, 5.4; 6: 3, 10, 7, 1.0; 17: 8, 34, 25, 0.2; 19: 3, 11, 9, 2.2; 22: 2, 10, 8, 4.5; 24: 6, 27, 19, 4.4; 25: 4, 17, 14, 1.0; 27: 5, 21, 16, 2.0
C57#250 3: 9, 19, 15, 0.3; 9: 8, 18, 11, 0.8; 11: 18, 53, 37, 29.6; 14: 4, 10, 5, 0.6; 19: 6, 15, 9, 0.3; 26: 5, 15, 11, 0.5; 27: 4, 11, 7, 0.8; 30: 13, 40, 31, 3.4; 31: 4, 12, 9, 1.2; 39: 7, 24, 16, 0.9; 42: 10, 31, 23, 0.3; 44: 6, 20, 12, 1.2; 46: 6, 20, 12, 0.4; 57: 6, 16, 11, 0.6; 59: 3, 10, 7, 2.4; 61: 5, 11, 6, 0.7
C57#269 2: 30, 74, 41, 1.1; 6: 21, 53, 30, 1.2; 7: 12, 31, 22, 7.4; 11: 10, 27, 17, 0.2; 12: 4, 10, 5, 0.9; 15: 8, 18, 9, 0.5; 17: 7, 15, 7, 0.3; 19: 8, 17, 5, 13.0; 20: 13, 30, 15, 1.3; 22: 12, 25, 11, 18.8; 28: 7, 16, 4, 5.7
C57#272 1: 5, 10, 6, 10.1; 3: 15, 27, 14, 1.6; 8: 9, 16, 10, 2.5; 14: 23, 33, 24, 0.8; 24: 10, 17, 9, 4.9; 44: 7, 15, 6, 0.3; 47: 10, 18, 12, 3.0; 49: 5, 10, 5, 0.8; 54: 16, 25, 20, 3.7; 60: 14, 20, 17, 2.1; 67: 12, 17, 15, 1.2; 82: 6, 11, 7, 2.1
C57#310 2: 12, 28, 19, 8.1; 3: 13, 30, 20, 3.0; 4: 19, 48, 31, 2.9; 7: 6, 13, 7, 18.0; 17: 8, 21, 14, 5.4; 19: 16, 43, 28, 11.9; 28: 13, 36, 23, 13.3; 29: 9, 26, 18, 4.8; 35: 4, 10, 6, 0.7; 41: 3, 11, 6, 5.2
C57#311 1: 19, 43, 29, 13.6; 2: 3, 11, 5, 5.7; 3: 8, 19, 12, 3.9; 4: 3, 11, 5, 4.0; 5: 3, 11, 5, 5.1; 6: 14, 30, 22, 20.5; 11: 3, 11, 5, 2.2; 14: 10, 17, 13, 1.0; 17: 7, 11, 8, 0.9; 19: 8, 13, 11, 0.7; 20: 14, 27, 22, 3.3; 21: 15, 29, 23, 0.1; 22: 9, 15, 11, 2.6; 43: 8, 17, 15, 0.8; 44: 8, 17, 15, 0.3; 48: 7, 16, 14, 6.3; 49: 7, 16, 14, 0.6; 57: 5, 12, 9, 7.9; 58: 5, 12, 9, 2.3
C57#312 1: 14, 29, 18, 4.5; 3: 19, 39, 28, 1.4; 4: 9, 16, 11, 0.5; 9: 13, 26, 16, 1.7; 12: 19, 39, 28, 5.1; 22: 16, 31, 22, 15.3; 31: 8, 11, 4, 0.4; 42: 8, 16, 12, 2.1; 43: 6, 11, 7, 1.1
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/NRES,NBIN=80,8/NRES,NBIN=1500,100/; s/\[.lat0unit.,18,224\]/[224]/' $TMPDIR/c.py; (time bash $TMPDIR/run.sh $TMPDIR/c.py) 2>&1 | cut -c1-900 | grep -v "r by bin"; date -u; cat schemas/attempt*.json | python -c "
import json,sys; s=json.load(sys.stdin); print(json.dumps(s['properties']['verifications'],indent=1)[:4000])"; ls schemas
```

```
units left out: [('C57#247', 3), ('C57#272', 8), ('C57#272', 47), ('C57#272', 51), ('C57#272', 57), ('C57#311', 57), ('C57#318', 11)] ; neurons for choice 146 , previous stimulus 93
Figure 5K r, p: [(0.27995, 0.00062), (0.20364, 0.01369)] ; 5L: [(-0.83072, 0.0), (-0.87593, 0.0)] ; 5M: [(0.04697, 0.65485), (0.13844, 0.1857)]
Figure 5, figure supplement 6A and 6B:
stable: 93 neurons, bins with r < 0 and p < 0.05: 35 of 35; bins with p >= 0.05: 0; r from -0.93 to -0.78, largest p 1.6e-20
switching: 93 neurons, bins with r < 0 and p < 0.05: 35 of 35; bins with p >= 0.05: 0; r from -0.93 to -0.77, largest p 2.5e-19
Figure 5, figure supplement 6C and 6D:
stable: 93 neurons, bins with r < 0 and p < 0.05: 35 of 35; bins with p >= 0.05: 0; r from -0.90 to -0.29, largest p 4.2e-03
switching: 93 neurons, bins with r < 0 and p < 0.05: 35 of 35; bins with p >= 0.05: 0; r from -0.84 to -0.34, largest p 8.3e-04
Figure 6 accuracy, choice: {'correct, stable': 0.668, 'correct, switching': 0.706, 'wrong, stable': 0.539, 'wrong, switching': 0.642} ; rank sum p: {'correct, switching against correct, stable': 1.2e-20, 'correct, stable against wrong, stable': 2.6e-194, 'correct, switching against wrong, switching': 9.5e-55}
Figure 6 accuracy, prev: {'correct, stable': 0.79, 'correct, switching': 0.868, 'wrong, stable': 0.685, 'wrong, switching': 0.761} ; rank sum p: {'correct, switching against correct, stable': 6e-116, 'correct, switching against wrong, switching': 4.7e-189, 'correct, stable against wrong, stable': 2e-163}
Figure 6C to 6E, r and p of accuracy for choice with time: {'correct, stable': (0.501, 0.00772), 'correct, switching': (0.11, 0.585), 'wrong, stable': (0.5, 0.00786), 'wrong, switching': (0.808, 3.55e-07)}
Figure 6C, bins higher in the switching period: [-650, -625, -475, -350, -325] ; within 200 ms of stimulus onset: 5 of 5
Figure 6F to 6H, bin of highest accuracy for the previous stimulus: {'correct, stable': -650, 'correct, switching': -675, 'wrong, stable': -675, '
[... 124 more lines not kept]
```

**Agent**

All duplicate-unit checks give the same outcomes at full size. Next I'm writing the conclusions, summary and README text.

**Agent calls Bash**

```bash
grep -n -A25 "def entry_hash" tools/entry.py
python - <<'E'
import os
p=os.environ['TMPDIR']+'/edit_nb.py'; s=open(p).read()
mark="order=[]\n"
txt=r'''
r(13,"is therefore lower than what they do.","is therefore lower than what they do. A check near the end of the notebook refits the switching period with other starts.")
r(20,"the nearest are 111 and 76, and 107 and 75.","the nearest are 111 and 77, and 107 and 76.")
r(94,"Reading (a) is not free of the recovery either and gives +0.070 and -0.069 in such choices.","Reading (a) is not free of the recovery either. It gives +0.070 and -0.069 in such choices, and p < 0.05 with the larger bias after a low SF in all 100 draws, so meeting the criterion is no evidence of an effect of the previous stimulus.")
C[102].source+=""" DC starting a session at the value for 70% correct gives the same outcome. The result depends on how stimuli are drawn after a switch. The simulation draws every stimulus at random, as the claims file says, while in the files the first two trials after a switch are always SF4. With that order in the simulation both models are above the data under (a), model 1 with 8.97 and model 4 with 7.65 trials (p = 0.002 and 0.0039), and model 4 differs from the data under all five seeds, so the claim would be partially reproduced. Under (b) with that order model 1 is above the data (5.06 against 4.21, p = 0.002) and model 4 is not different (4.60, p = 0.1309), which holds under four of the five seeds."""
C[105].source+=""" With SF4 on the first two trials after each switch, as in the files, three of the four agree in every one of the four fits (claim's seed)."""
r(108,"Using all trials gives the same pattern, and so do all five seeds.","Using all trials gives the same pattern, and so do all five seeds, DC starting a session at the value for 70% correct, and SF4 on the first two trials after each switch.")
C[111].source+=""" These fits start DC at 0 at the first trial of a session (a). With the other reading (b, the value for 70% correct) 6 of 8 parameters agree in the fits to all trials under the claim's seed, which is 75% and would be reproduced, and 7 or 8 of 8 under the other seeds. The two readings differ no more than two seeds do. (a) is assumed, as the reading used for the other fits to all trials. With SF4 on the first two trials after each switch 6 of 8 agree as well."""
C[139].source+=""" gamma2 also falls when the models start at 30% correct or at each mouse's own rate in place of the paper's 20% (p from 0.0098 to 0.0195, see the check of the starting DC), while alpha1 no longer changes with p < 0.05."""
r(145,"Taking each block type apart gives the same, as do all five seeds.","Taking each block type apart gives the same outcome, as do all five seeds, though for model 1 in low-boundary blocks treatment has p = 0.0961.")
C[145].source+=""" The outcome also depends on the DC at which the period starts. The paper gives 20% correct for these mice, and they are correct on 32% of the first trials after a switch. With a start of 30%, or of each mouse's own rate, treatment has p < 0.05 and the DC moves less with CNO by trial 15 in both models (30%, model 1 1.434 against 1.514, p = 0.0338, and model 4 1.287 against 1.591, p = 0.0177), so the claim would be reproduced (see the check of the starting DC). The outcome is the one with the paper's 20%."""
C[148].source+=""" With SF4 on the first two trials of every block, as in the files, p is 0.0371 and 0.0195 under the claim's seed, and two of the five seeds again miss in model 4 (p = 0.0645)."""
r(170,"and larger biases of one sign","with p < 0.05 and the larger bias after a low SF in 6 and 100 of 100 draws, and larger biases of one sign")
C[170].source+=""" The matched comparison, and not the criterion, is what supports an effect of the previous stimulus in the switching period."""
C[174].source+=""" The 96 neurons that also pass the rule for the previous stimulus give r = 0.452 and 0.420, above the paper's values."""
C[225].source="""Without the seven units every neuronal claim that is tested (Figure 5K to 5M, Figure 5, figure supplement 6, and Figure 6A to 6H) has the outcome given above, under the claim's seed. Choice preferences in correct and wrong trials give r = 0.280 and 0.204, choice is decoded at 0.706 against 0.668 (switching and stable, p = 1.2e-20), and accuracy for choice again rises in three of the four conditions."""
add(222,'markdown',"""With a start of 30% or the mouse's own rate, gamma2 of the M2 mice still falls with CNO in both models (p from 0.0098 to 0.0195) and gamma1 does not change, no parameter changes in the EGFP or the OFC mice, gamma1 still rises in the mPFC mice, and gamma1, gamma2 and alpha1 of the recorded mice keep their signs with p < 0.05. The outcomes of those claims do not depend on the start. The one that does is Figure 4H, where the DC of model 1 also moves less with CNO by trial 15 when the period starts at a higher rate.""",'start0end')
def both_texts(f):
    f("### Results that hold by the criterion and need care","### Results that need care")
    f("At matched trial positions it is +0.020 and -0.029 (p = 0.0645). In the recorded mice it stays at matched positions (p = 0.001).","Choices drawn without any effect of the previous stimulus meet the criterion in all of 100 draws. At matched trial positions the bias is +0.020 and -0.029 (p = 0.0645). In the recorded mice it stays at matched positions (p = 0.001).")
    f("and neurons that code only the choice give the same correlation.","and neurons that code only the choice give a correlation at least as strong (-0.881 in both periods, against -0.830 and -0.872 recorded).")
    f("- Figure 6A. The higher accuracy for choice in the switching period (0.701 against 0.673) could vanish with another draw of neurons (95% range -0.029 to +0.104).","- Figure 6. Several differences could vanish with another draw of neurons, as their 95% ranges include zero. They are the higher accuracy for choice in the switching period (Figure 6A, 0.701 against 0.673, range -0.029 to +0.104) and in correct trials (-0.022 to +0.209 in the stable and -0.040 to +0.164 in the switching period), the switching advantage near stimulus onset (Figure 6C, -0.013 to +0.063) and near port entry (Figure 6F, -0.003 to +0.111), and the larger fall in wrong trials (Figure 6G and 6H, -0.028 to +0.127 and -0.046 to +0.055).\\n- Figure 5K. The outcome may come from the set of neurons, which is not the paper's. The 96 neurons that also pass for the previous stimulus give r = 0.452 and 0.420, where all 150 give 0.272 and 0.209.")
    f("- Figure 4H. The outcome is partial because model 1 is read at trial 15. Between trials 2 and 14 its DC also moves more slowly with CNO.","- Figure 4H. The outcome is partial because of model 1, whose DC has moved less with CNO since trial 1 at trials 2 to 14 and has caught up by trial 15, where the criterion reads it. With the models started at 30% correct, or at each mouse's own rate, in place of the paper's 20%, the claim would be reproduced.\\n- Figure 3, figure supplement 2B. The simulation draws every stimulus at random. With SF4 on the first two trials after each switch, as in the files, model 4 also takes longer than the mice (7.65 against 6.43 trials) and the claim would be partially reproduced.")
    f("- Where the paper leaves a choice open, every reading is run.","- Where the paper leaves a choice open, every reading the claims file names is run, for some of them under the claim's own seed only.")
    f("Leaving the seven units out changes no outcome.","Leaving the seven units out changes no outcome of the neuronal claims tested.")
C[227].source=C[227].source.replace("`fig3s4to6-parameter-recovery` | Parameters recovered from simulated data | Partially reproduced | seed-sensitive |","`fig3s4to6-parameter-recovery` | Parameters recovered from simulated data | Partially reproduced | rests on an assumption, seed-sensitive |")
both_texts(lambda a,b: r(227,a,b.replace("\\n","\n")))
R=open(os.environ['TMPDIR']+'/README.orig').read()
def rr(a,b):
    global R
    assert R.count(a)==1,(R.count(a),a); R=R.replace(a,b.replace("\\n","\n"))
both_texts(lambda a,b: rr(a.replace("### ","## "),b.replace("### ","## ")))
rr("| Parameters recovered from simulated data | Partially reproduced | seed-sensitive |","| Parameters recovered from simulated data | Partially reproduced | rests on an assumption, seed-sensitive |")
rr("""It takes about 24 minutes on 4 CPUs, most of it the
  cross-validated fits under five seeds.""","""It takes a little over half an hour on 4 CPUs. The
  cross-validated fits under five seeds take about a third of it, and the decoding most of the rest.""")
rr("""- Decoding is compared""","""- The switching period is refitted with other starting values of the DC, the simulations are repeated with the
  stimulus order found in the files, and every neuronal claim is repeated without the possible duplicates.
- Decoding is compared""")
open('entries/wang-2020/README.md','w').write(R)
'''
s=s.replace(mark,txt+mark,1); open(p,'w').write(s)
E
cp entries/wang-2020/README.md $TMPDIR/README.orig
python $TMPDIR/edit_nb.py && git diff entries/wang-2020/README.md | grep '^[+-]' ; python tools/entry.py check entries/wang-2020 | tail -5; grep -n "—\|rather" entries/wang-2020/README.md
```

```
601:def entry_hash(entry_dir: Path) -> str:
602-    """A hash of everything a run of the entry's notebooks reads from the repository: every file of the entry (its
603-    notebooks, helpers, lock and entry.yaml, which names the Python and the dataset versions), the packages `run`
604-    adds, and RUN_VERSION. Two runs from the same hash execute the same code on the same data versions."""
605-    import hashlib
606-    h = hashlib.sha256(f"run {RUN_VERSION}; harness {' '.join(HARNESS)}; python {python_of(entry_dir)}\n".encode())
607-    for path in sorted(p for p in entry_dir.rglob("*") if p.is_file()):
608-        rel = path.relative_to(entry_dir)
609-        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
610-            continue
611-        h.update(f"{rel.as_posix()}\0{file_hash(path)}\n".encode())
612-    return h.hexdigest()
613-
614-
615-def reusable(entry_dir: Path, output_dir: Path, max_minutes: float) -> dict | None:
616-    """The stamp of executed copies that a run now would only make again: made from this hash, each copy still as
617-    the run left it, each within the time limit asked for now, and not older than REUSE_DAYS. Else None."""
618-    try:
619-        stamp = json.loads((output_dir / STAMP).read_text())
620-        entry = yaml.safe_load((entry_dir / "entry.yaml").read_text())
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
grep -o -i "[^.]*20%[^.]*correct[^.]*\." paper/*.txt | head -3
sed -i 's/The outcomes of those claims do not depend on the start. The one that does is Figure 4H,/None of these tests depends on the start. The outcome that does is that of Figure 4H,/' $TMPDIR/edit_nb.py
sed -i 's/runtime_minutes: 24/runtime_minutes: 36/' entries/wang-2020/entry.yaml
python $TMPDIR/edit_nb.py; python tools/entry.py check entries/wang-2020 | tail -2; head -40 attempts/wang-2020-01.yaml | tail -12; python - <<'E'
import yaml
s=open('attempts/wang-2020-01.yaml').read(); d=yaml.safe_load(s)
t=yaml.safe_dump(d,sort_keys=False,width=100,allow_unicode=True)
print(t==s, len(t),len(s))
E
```

Result: not kept, because it reads the paper's text.

**Agent**

The record round-trips cleanly through YAML, so I can edit it by script. I'm starting the full run now. It has to execute the notebook in one go, so I'll write the attempt record in parallel.

**Agent calls Bash**

```bash
date -u; python tools/entry.py all entries/wang-2020 2>&1 | tail -15; date -u
```

**Agent calls Bash**

```bash
grep -o -i "[^.]*20%[^.]*\." paper/*.txt | cut -c1-500 | head -4
cat > $TMPDIR/rec.py <<'E'
import yaml,os,copy
P='attempts/wang-2020-01.yaml'; B=os.environ['TMPDIR']+'/attempt.orig'
if not os.path.exists(B): open(B,'w').write(open(P).read())
d=yaml.safe_load(open(B)); O={o['claim']:o for o in d['outcomes']}; F=d['findings']
def n(c,a,b):
    s=O[c]['notes']; assert s.count(a)==1,(c,s.count(a),a); O[c]['notes']=s.replace(a,b)
def addn(c,t,before=' Open for'):
    s=O[c]['notes']; i=s.find(before)
    O[c]['notes']=(s[:i]+' '+t+s[i:]) if i>=0 else s+' '+t
for o in d['outcomes']:
    o['deviations']=[x.replace('Leaving them out changes no outcome of Figure 5K to 5M, 6A or 6B.','Leaving them out changes no outcome of a neuronal claim that is tested (claim\'s seed).') for x in o.get('deviations',[])]
    if not o['deviations']: del o['deviations']
lead='The files show SF4 on the first two trials after every switch, which the paper does not describe and the claims file\'s simulation does not have. It is run as a variant.'
addn('fig3s2b-simulated-reversal','DC starting a session at the value for 70% correct gives the same outcome. The simulation draws every stimulus at random, while in the files the first two trials after a switch are always SF4. With that order in the simulation both models are above the data under (a), 8.97 trials for model 1 and 7.65 for model 4 (p = 0.002 and 0.0039), and model 4 differs from the data under all five seeds, so the claim would be partially reproduced. Under (b) with that order model 1 is above the data (5.06, p = 0.002) and model 4 is not different (4.60, p = 0.1309), which holds under four of the five seeds.')
O['fig3s2b-simulated-reversal']['deviations'].append(lead)
addn('fig3s2d-simulated-boundary','With SF4 on the first two trials after each switch, as in the files, three of the four agree in each of the four fits (claim\'s seed).')
O['fig3s2d-simulated-boundary']['deviations'].append(lead)
n('fig3s3-performance-asymmetry','Using all trials gives the same pattern, and so do all five seeds.','Using all trials gives the same pattern, and so do all five seeds, DC starting a session at the value for 70% correct, and SF4 on the first two trials after each switch.')
O['fig3s3-performance-asymmetry']['deviations'].append('DC at the start of a session is not given. Both readings of S5 are run, (b) under the claim\'s seed, and agree.')
O['fig3s3-performance-asymmetry']['deviations'].append(lead)
c='fig3s4to6-parameter-recovery'
addn(c,'These fits start DC at 0 at the first trial of a session (a). With the other reading (b, the value for 70% correct) 6 of 8 parameters agree in the fits to all trials under the claim\'s seed, which is 75% and would be reproduced, and 7 or 8 of 8 under the other seeds. The two readings differ no more than two seeds do. With SF4 on the first two trials after each switch 6 of 8 agree. Open for the paper\'s authors, what DC is at the first trial of a session in the fits to all trials.')
O[c]['deviations'].insert(0,'Assumed, that DC is 0 at the first trial of a session in the fits to all trials (a). The paper gives a starting value for the stable and switching periods only, and 0 favors neither choice for SF4. The same reading is used for the other claims on these fits. Reading (b) is shown.')
O[c]['deviations'].append(lead); O[c]['assumed']=True
s=O[c].pop('seed_sensitive'); O[c]['seed_sensitive']=s
n('fig3s7-history-bias-switching','Reading (a) is not free of the recovery either and gives +0.070 and -0.069 in such choices.','Reading (a) is not free of the recovery either. It gives +0.070 and -0.069 in such choices, and p < 0.05 with the larger bias after a low SF in all 100 draws, so meeting the criterion is no evidence of an effect of the previous stimulus.')
addn('fig4f-m2-gamma2-reduced','gamma2 also falls when the models start at 30% correct or at each mouse\'s own rate in place of the paper\'s 20% (p from 0.0098 to 0.0195), while alpha1 no longer changes with p < 0.05.')
n('fig4h-m2-slows-dc','Taking each block type apart gives the same, as do all five seeds.','Taking each block type apart gives the same outcome, as do all five seeds, though for model 1 in low-boundary blocks treatment has p = 0.0961.')
addn('fig4h-m2-slows-dc','The outcome also depends on the DC at which the period starts. The paper gives 20% correct for these mice, and they are correct on 32% of the first trials after a switch. With a start of 30%, or of each mouse\'s own rate, treatment has p < 0.05 and the DC moves less with CNO by trial 15 in both models (30%, model 1 1.434 against 1.514, p = 0.0338, and model 4 1.287 against 1.591, p = 0.0177), so the claim would be reproduced. The outcome is the one with the paper\'s 20%.')
O['fig4h-m2-slows-dc']['deviations'].append('Starts of 30% correct and of each mouse\'s own correct rate on the first trial after a switch are variants of this attempt. The paper\'s 20% decides the outcome.')
addn('fig4s5-gamma2-change-recovered','With SF4 on the first two trials of every block, as in the files, p is 0.0371 and 0.0195 under the claim\'s seed, and two of the five seeds again miss in model 4 (p = 0.0645).')
O['fig4s5-gamma2-change-recovered']['deviations'].append(lead)
n('fig5s3-recording-mice-history-bias','under (a, c), and larger biases','under (a, c), with p < 0.05 and the larger bias after a low SF in 6 and 100 of 100 draws, and larger biases')
addn('fig5s3-recording-mice-history-bias','The matched comparison, and not the criterion, is what supports an effect of the previous stimulus in the switching period.')
addn('fig5k-choice-preference-correct-wrong','The 96 neurons that also pass the rule for the previous stimulus give r = 0.452 and 0.420, above the paper\'s values.')
# findings
def f(i,a,b):
    assert F[i-1]['statement'].count(a)==1,(i,a); F[i-1]['statement']=F[i-1]['statement'].replace(a,b)
f(3,'111 and 76 (more than 1 spike/s in every condition) and 107 and 75 (at least 13 trials)','111 and 77 (more than 1 spike/s in every condition) and 107 and 76 (at least 13 trials)')
f(7,'Leaving out the unit of lower rate of each pair changes no outcome.','Leaving out the unit of lower rate of each pair changes no outcome of a neuronal claim that is tested, under the claims\' own seeds (cell tagged check-duplicates).')
F[7]['output']='finding-latency-unit'
f(17,'It matters for measures of the previous stimulus in the 15 trials after a switch,','It matters for simulations of the task (with this order simulated mice take one to two trials longer to reverse, fig3s2b-simulated-reversal) and for measures of the previous stimulus in the 15 trials after a switch,')
f(18,'because trials after a non-reversing SF come later after the switch.','because trials after a non-reversing SF come later after the switch. Such choices meet the criterion in all of 100 draws. In the recorded mice the bias is still larger after a low SF at matched trial positions (+0.062 and -0.075, p = 0.001, fig5s3-recording-mice-history-bias), so there it does not come from the position alone.')
F.append(dict(kind='methods_unavailable',statement='In the simulated behavior, was the stimulus of every trial drawn at random, or were the first two trials after a switch the reversing stimulus, as in the deposited sessions? With the second, simulations of model 4 also take longer to reverse than the mice (7.65 against 6.43 trials), and fig3s2b-simulated-reversal would be partially reproduced.'))
F.append(dict(kind='methods_unavailable',statement='What value does the DC take at the first trial of a session in the fits to all trials? 0 is assumed. With the value for 70% correct fig3s4to6-parameter-recovery would be reproduced under the claim\'s seed.'))
F.append(dict(kind='methods_unavailable',statement='Was the DC at the start of the switching period set to 20% correct for the M2 mice when the curves of Figure 4H were made? These mice are correct on 32% of the first trials after a switch. With a start of 30% the DC of both models moves less with CNO, and fig4h-m2-slows-dc would be reproduced, while with 20% it does so in model 4 only.'))
# round 2
common='I agree with all 61 outcomes.'
R={}
def v(c,reason,resp): R[c]=(reason,resp)
v('fig3s2b-simulated-reversal','Reasonable. n counting all trials gives 6.43 for Figure 1J (paper 6.41); the other reading gives 4.21. The simulator draws stimuli at random from the first trial, whereas in the data the first two trials after a switch are always SF4. This could affect simulated against actual comparisons just after a switch, fig3s2b above all. It is not stated as a limitation.','Outcome unchanged. The simulation is repeated with SF4 on the first two trials after each switch, under five seeds. Model 4 then also takes longer than the mice under reading (a) (7.65 against 6.43 trials, p = 0.0039), which would be partially reproduced. The criterion\'s simulation, with stimuli drawn at random, decides the outcome. The conclusion, notes, summary and README say so, and a question to the authors was added.')
v('fig3s2d-simulated-boundary','Reasonable (log SF, asymptotes up to 0.5), but the least favourable of the four readings. It matches fully under 1 of 5 seeds, against 5, 3 and 3 for the others. The notes say so.','Outcome unchanged. The variant with SF4 on the first two trials after a switch was added (three of four agree in every fit).')
v('fig3k-gamma2-predicts-reversal','Reasonable. n counting all trials after the switch gives 6.43 for Figure 1J (paper 6.41); the other reading gives 4.21.','Unchanged.')
v('fig3s3-performance-asymmetry','DC at the start of a session, reading (b), is not run for fig3s3. The record entry does not say so.','Outcome unchanged. Reading (b) is now run under the claim\'s seed and gives the same pattern. The sentence that every reading is run now says that some are run under the claim\'s seed only.')
v('fig3s4to6-parameter-recovery','DC at the start of a session, reading (b), is not run for the all-trial fits of fig3s4to6. The record entry does not say so.','Reading (b) is now run under five seeds. Under the claim\'s seed 6 of 8 parameters agree (75%), which would be reproduced, where (a) gives 5 of 8. The outcome is kept, as (a) is the reading used for all fits to all trials and the readings differ no more than two seeds do. It is now marked as resting on an assumption, and a question to the authors was added.')
v('fig3s7-history-bias-switching','The same-period baseline is acceptable, but not free of the recovery artifact. With no history effect, the assumed reading still gives p < 0.05 in the claimed direction in 100 of 100 draws. Meeting the criterion is therefore no evidence of a history effect. The conclusion gives the null means but not this rate, and should. At matched trial positions p = 0.0645.','Outcome unchanged. The conclusion, notes, README, summary and finding 18 now give the rate and say that meeting the criterion is no evidence of an effect of the previous stimulus.')
v('fig4d-m2-switching-impaired','Mean latency over all SF4 trials is reasonable. The other readings and error terms are shown.','Unchanged.')
v('fig4c-m2-stable-unaffected','Mean latency over all SF4 trials is reasonable. The other readings and error terms are shown.','Unchanged.')
v('fig4h-m2-slows-dc','Reasonable that the effect of treatment is judged. The interaction would give not reproduced, as stated. The "by trial 15" endpoint is the claims file\'s own reading, and model 1\'s result depends on it. Model 1\'s DC has moved less since trial 1 at trials 2 to 14, but between trials 2 and 14 it moves more with CNO (1.42 against 1.27). "Taking each block type apart gives the same" is true of the outcome, but for model 1 in low-boundary blocks treatment has p = 0.0961. No fit with another start than 20% tests how much this matters for Figure 4.','Outcome unchanged. The sentence in the README and the summary was corrected, and the p-value of low-boundary blocks added. The switching period was refitted with starts of 30% and of each mouse\'s own rate. With either, both models meet the criterion, so the claim would be reproduced. The paper\'s 20% decides the outcome, and a question to the authors was added.')
v('fig4s7d-ofc-more-trials-per-block','Reasonable to leave out the last block of a session, and consistent with Figure 1E.','Unchanged.')
v('fig5s3-recording-mice-history-bias','The same-period baseline and the matching block type are acceptable, but not free of the recovery artifact. The switching period has the same null rate, but its matched comparison holds in 11 of 11 mice.','Outcome unchanged. The conclusion and notes now give the null rate and say that the matched comparison is what supports the effect.')
v('fig5k-choice-preference-correct-wrong','The outcome may reflect a different set of neurons. The 96 neurons that also pass for the previous stimulus give r = 0.452 and 0.420, which the notes do not mention.','Outcome unchanged. The conclusion, notes, summary and README now give these values.')
v('fig5l-choice-history-correlated-correct','"Neurons that code only the choice give the same correlation" is not supported. In the stable period the recorded r is -0.830. The choice-only value is -0.881, with a 95% range of -0.916 to -0.848. The recorded value is weaker and outside that range. "No stronger" in the conclusion is correct.','Outcome unchanged. The README and the summary now say that such neurons give a correlation at least as strong, with the values.')
dup='The check without the seven duplicate units does not repeat Figure 5, figure supplement 6, or the time courses of Figure 6C to 6H.'
dupr='The check without the seven units now repeats this claim and gives the same outcome.'
v('fig5s6ab-correlation-all-bins',dup,'Outcome unchanged. '+dupr)
v('fig5s6cd-earlier-trial-not-coupled',dup,'Outcome unchanged. '+dupr)
ran=' The notes give this range, but the README cautions only about the switching-over-stable comparison.'
pv='The check without the seven duplicate units prints decoding accuracies without p-values.'
rp='Outcome unchanged. The check without the seven units now gives p-values, and the outcome is the same.'
v('fig6a-choice-switching-over-stable',pv,rp)
v('fig6b-history-switching-over-stable',pv,rp)
v('fig6b-history-correct-over-wrong',pv,rp)
v('fig6a-choice-correct-over-wrong','The ranges over neurons also include zero (-0.022 to +0.209 and -0.040 to +0.164).'+ran,'Outcome unchanged. The README and the summary now list every comparison of Figure 6 whose range includes zero. The check without the seven units now gives p-values, and the outcome is the same.')
v('fig6c-choice-switching-around-onset','The range over neurons for the onset window also includes zero.'+ran+' '+dup,'Outcome unchanged. The README and the summary now say so. '+dupr)
v('fig6gh-history-correct-over-wrong-late','The range over neurons for the extra fall also includes zero.'+ran+' '+dup,'Outcome unchanged. The README and the summary now say so. '+dupr)
for x in ('fig6ce-choice-accuracy-rises','fig6fh-history-peaks-at-entry'): v(x,dup,'Outcome unchanged. '+dupr)
v('fig6f-history-switching-entry-and-go',dup,'Outcome unchanged. '+dupr+' The README and the summary now say that the range over neurons near port entry includes zero.')
v('fig4f-m2-gamma2-reduced','Mice outside the Figure 1 group are at 27 to 35% on the first switching trial. Following the paper\'s start of 20% is right, but no fit with another start tests how much this matters for Figure 4.','Outcome unchanged. With starts of 30% and of each mouse\'s own rate gamma2 still falls in both models (p from 0.0098 to 0.0195).')
res=[]
for o in d['outcomes']:
    a,b=R.pop(o['claim'],(common,'Unchanged.'))
    if a!=common: a=common+' '+a
    res.append(dict(claim=o['claim'],agrees=True,outcome=o['outcome'],reason=a,response=b))
assert not R,R
d['verifications'].append(dict(date=os.environ.get('RDATE','2026-12-25'),kind='agent',by=d['verifications'][0]['by'],
 reviewed='Round 2: the full executed notebook of the round-1 revision, the README and the attempt record. The verifier re-ran nothing. No finding is rated critical, and the verifier would rate none so. Report transcripts/wang-2020/verifier-2-report.md.',results=res))
open(P,'w').write(yaml.safe_dump(d,sort_keys=False,width=100,allow_unicode=True))
print(len(res),len(F))
E
python $TMPDIR/rec.py; head -5 transcripts/wang-2020/verifier-2.md | cut -c1-300; git log -1 --format=%ad
```

```
Sat Dec 26 00:18:16 UTC 2026
Installed kernelspec registry-wang-2020 in executed/wang-2020/.venv/share/jupyter/kernels/registry-wang-2020
0 error(s)
pass  reproduce_wang_2020.ipynb  (2274 s)
Sat Dec 26 00:56:27 UTC 2026
```

Result: not kept, because it reads the paper's text.

**Agent**

The full run passed in 38 minutes. Now I'm checking that the earlier outputs didn't move, and that every number in the changed text appears in a printed output.

**Agent calls Bash**

```bash
git show HEAD:entries/wang-2020/README.md >/dev/null; python $TMPDIR/dump.py executed/wang-2020/reproduce_wang_2020.ipynb $TMPDIR/new.txt
sed -i 's/take one to two trials longer/take about one to two trials longer/' $TMPDIR/rec.py; python $TMPDIR/rec.py
cat > $TMPDIR/cmp.py <<'E'
import nbformat,re,os,yaml,difflib
T=os.environ['TMPDIR']
def outs(p):
    t=open(p).read(); L=[]
    on=False
    for l in t.split('\n'):
        if l.startswith('--- OUT'): on=True; continue
        if l.startswith('##### ['): on=False
        if on and l.strip(): L.append(l)
    return L
a,b=outs(T+'/ex.txt'),outs(T+'/new.txt')
print("LINES GONE FROM OLD OUTPUT:"); B=set(b)
for l in a:
    if l not in B: print('  -',l[:230])
nb=nbformat.read('executed/wang-2020/reproduce_wang_2020.ipynb',4)
old=nbformat.read(T+'/orig.ipynb',4)
txt=' '.join(str(o.get('text') or o.get('data',{}).get('text/plain','')) for c in nb.cells if c.cell_type=='code' for o in c.outputs)
nums=[float(x) for x in re.findall(r'-?\d+\.?\d*(?:e-?\d+)?',txt)]
oldmd=' '.join(c.source for c in old.cells)
def ok(x):
    v=float(x); dec=len(x.split('.')[1]) if '.' in x else 0
    return any(abs(abs(n)-abs(v))<=0.5*10**-dec+1e-9 for n in nums)
for c in nb.cells:
    if c.cell_type=='markdown':
        for x in set(re.findall(r'(?<![\w#])[-+]?\d+\.\d+',c.source)):
            if x not in oldmd and not ok(x): print('UNBACKED',x,c.source[:60])
E
python $TMPDIR/cmp.py
grep -n "check-starting-dc" $TMPDIR/new.txt | head -2; awk '/tags=\[.check-starting-dc/{p=1} /^##### .*start0end/{p=0} p' $TMPDIR/new.txt | grep "treatment p\|start\|mpfc" | grep -v "^ .*for\|print" | tail -14; tail -5 <(awk '/total run time/' $TMPDIR/new.txt)
awk '/tags=\[.check-duplicates/{p=1} p' $TMPDIR/new.txt | grep "^Figure\|^stable\|^switching" | grep -v "print" | cut -c1-330
```

```
61 21
LINES GONE FROM OLD OUTPUT:
  -   rate above 0.5 in every condition: 135 / 90
  -   rate above 1 in every condition: 111 / 76
  -   13 trials: 107 / 75
  -   14 trials: 105 / 73
  - seed + 0: 167 s
  - seed + 1000: 128 s
  - seed + 2000: 127 s
  - seed + 3000: 128 s
  - seed + 4000: 128 s
  - seed + 0, DC start (b), log, free: 3 of 4 agree; model 1: low 0.0758 against 0.0890 (p 0.0020), high 0.1206 against 0.1138 (p 0.0645); model 4: low 0.0762 against 0.0890 (p 0.0020), high 0.1224 against 0.1138 (p 0.0098)
  - seed + 0, DC start (b), log, tight: 3 of 4 agree; model 1: low 0.0756 against 0.0854 (p 0.0098), high 0.1206 against 0.1161 (p 0.3223); model 4: low 0.0755 against 0.0854 (p 0.0137), high 0.1225 against 0.1161 (p 0.0195)
  - seed + 0, DC start (b), SF, free: 4 of 4 agree; model 1: low 0.0778 against 0.0898 (p 0.0020), high 0.1170 against 0.1150 (p 0.6250); model 4: low 0.0779 against 0.0898 (p 0.0020), high 0.1190 against 0.1150 (p 0.0645)
  - seed + 0, DC start (b), SF, tight: 3 of 4 agree; model 1: low 0.0783 against 0.0873 (p 0.0020), high 0.1217 against 0.1159 (p 0.2754); model 4: low 0.0780 against 0.0873 (p 0.0020), high 0.1241 against 0.1159 (p 0.0371)
  -   model 1, seed + 0: low-boundary 0.803, 0.942; high-boundary 0.956, 0.792
  -   model 4, seed + 0: low-boundary 0.778, 0.936; high-boundary 0.944, 0.785
  -   model 1, seed + 1000: low-boundary 0.781, 0.953; high-boundary 0.955, 0.791
  -   model 4, seed + 1000: low-boundary 0.775, 0.946; high-boundary 0.948, 0.796
  -   model 1, seed + 2000: low-boundary 0.792, 0.955; high-boundary 0.939, 0.796
[... 54 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/entry.py check entries/wang-2020; ls tests tools | head -60; grep -nP "—|\brather\b|–" attempts/wang-2020-01.yaml entries/wang-2020/README.md | head; python - <<'E'
import json
nb=json.load(open('entries/wang-2020/reproduce_wang_2020.ipynb'))
bad=[i for i,c in enumerate(nb['cells']) if c['cell_type']=='markdown' and any(w in ''.join(c['source']) for w in ('—','rather '))]; print('style',bad)
print([i for i,c in enumerate(nb['cells']) if c.get('outputs')])
E
git status --short | grep -v '^??'; git diff --stat
```

```
0 error(s)
tests:
conftest.py
test_build_site.py
test_build_targets.py
test_intake.py
test_notify.py
test_protocol_pin.py
test_publish_site.py
test_readme_row.py
test_replicates.py
test_reuse_targets.py
test_run_requests.py
test_runner.py

tools:
__pycache__
agent_run.py
api_schemas
archive_transcripts.sh
[... 60 more lines not kept]
```

**Agent**

The round-2 revision of `wang-2020-01` is finished, and no outcome changed. The verifier agreed with all 61: 43 reproduced, 9 partially reproduced, 5 not reproduced and 4 blocked. I proposed no changes either. The entry re-ran cleanly in 38 minutes and passes its check, and the numbers behind the existing outcomes came out the same.

**Outcomes that depend on a choice**
- **Figure 3, figure supplement 2B (reproduced):** in the files, the first two trials after every switch are always the reversing stimulus. If the simulation does the same, model 4 also reverses later than the mice (7.65 against 6.43 trials), which would be partially reproduced. The claims file draws stimuli at random, so the outcome stands.
- **Figure 4H (partially reproduced):** the paper starts the models at 20% correct, but these mice are at 32%. Starting at 30%, or at each mouse's own rate, would give reproduced. The paper's 20% decides the outcome.
- **Parameter recovery (partially reproduced):** the other reading of the starting decision criterion (DC) gives 6 of 8 parameters, which would be reproduced. The outcome is now marked as resting on an assumption.

I added a question to the paper's authors for each of these three.

**Corrected**
- The README and summary sentences on Figures 4H and 5L, on which readings were run, and on run time.
- The right choice bias (`fig3s7`) now says that choices with no history effect meet the criterion in 100 of 100 draws, so meeting it is no evidence of a history effect.
- The README now lists every Figure 6 comparison that could vanish with other neurons, and the notes for Figure 5K give the values for the 96-neuron set.
- Findings 3, 7, 8, 17 and 18 were updated. In finding 3 I also fixed an error of my own: the nearest neuron counts are 111 and 77, and 107 and 76.

**Added**
- The check without the seven possible duplicate units now covers every tested neuronal claim, with p-values. No outcome changes.
- The round is recorded under `verifications`. No finding is rated critical, so there were none to review.

**Not done**
- The cause of 150 and 96 neurons against the paper's 113 and 72 is still unknown.
- The other starting DCs were not used to repeat the comparison of models in the recorded mice, only the tests of their parameters.
- I added no reader question, as the verifier found no misreading that changes a test.
- I left the existing changes under `tools/` alone, and committed nothing.

## End of run

43 turns, 69 minutes, $3.89 at API prices, result: success.
