# theis-2016 · author-revise-3 · run 49236663344

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/theis-2016/verifier-3-report.md; ls entries/theis-2016; grep -n "step 6\|^## \|^### " docs/protocol.md | head -60
```

```
Mon Dec 14 07:41:25 UTC 2026
**Verifier report, round 3: theis-2016-01 (CRCNS cai-3)**

The claims file has 24 claims and the attempt record gives 24 outcomes. Six of them carry a `proposed` change, and I reviewed only those six. Cell indices refer to the re-executed notebooks.

| Claim | Proposed outcome | Agree? | My outcome if different | Reason |
|---|---|---|---|---|
| stm-correlation-improvement | blocked, methods_underspecified (now not_reproduced) | Yes | — | Competitors cell 11 gives medians of +0.178 [0.133, 0.201] over SI08 and +0.248 [0.215, 0.263] over PP13, and both come from the data. Competitors cell 8 shows the two substitutes are not what the paper describes. The paper (Results, paragraph 2) calls SI08 and PP13 the STM's "two closest competitors". Here they rank fourth and fifth of five on every dataset, below YF06 and VP10. The paper's 0.12 and 33% imply an SI08 correlation of about 0.36. Here the median is about 0.29 (61% relative). So the result measures the substitutes, and PP13, YF06 and SI08 were not published with the paper. Read literally, the criterion still accepts substitutes: open detail 1, reading (a), allows public implementations, and "blocked" is reserved for when there are none. The block is therefore a judgement beyond the letter of the criterion. I accept it because the paper's own text shows the substitutes fail its description. |
| stm-information-improvement | blocked, methods_underspecified (now partially_reproduced) | Yes, with a caveat | — | Competitors cell 14 gives 6.2, 7.1 and 7.4 percent points over SI08, inside 5.0 to 7.7, and 18.5, 16.7 and 17.1 over PP13 (AR(1): 16.1 to 14.3), outside 8.1 to 12.1. The reason is the same as for stm-correlation-improvement. Caveat: the proposal blocks a claim whose SI08 half matched. That is the opposite of choosing to reach a result, but the match over SI08 cannot be taken as evidence for the paper with a substitute this weak in correlation. |
| figs1-auc-similar | blocked, methods_un
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 503,680p docs/protocol.md; sed -n 795,840p docs/protocol.md
```

```
### 5. Record the attempt

Write `attempts/<paper>-<nn>.yaml`, numbered after the paper's earlier attempts.

- **`datasets`**: every dataset the attempt used, each with `archive`, `id`,
  the pinned `version`, its `doi` where the archive gives one, and
  `relation` as `papers/datasets/<paper>.yaml` gives it (`primary` or
  `reuses`). Use as many of the paper's datasets as can be loaded.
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
[... 183 more lines not kept]
```

**Agent calls Bash**

```bash
ls attempts | grep theis; wc -l attempts/theis-2016-01.yaml; grep -n "proposed\|^  - claim\|claim:\|^[a-z_]*:" attempts/theis-2016-01.yaml | head -120
```

```
theis-2016-01.yaml
765 attempts/theis-2016-01.yaml
1:schema_version: 3
2:id: theis-2016-01
3:datasets:
9:paper: doi:10.1016/j.neuron.2016.04.014
10:date: 2026-12-13
11:entry: theis-2016
12:provenance:
23:inputs:
30:outcomes:
31:- claim: table1-datasets
34:  output: claim:table1-datasets
66:- claim: fig2a-stm-best-correlation
75:  output: claim:fig2a-stm-best-correlation
87:- claim: fig2b-stm-best-information-gain
93:  output: claim:fig2b-stm-best-information-gain
98:- claim: stm-correlation-improvement
100:  proposed:
105:      to 0.257 for PP13, against the STM's 0.428 to 0.499; competitors notebook, claim:fig2a-stm-best-correlation),
[... 99 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 95,170p attempts/theis-2016-01.yaml; sed -n 270,360p attempts/theis-2016-01.yaml; sed -n 596,640p attempts/theis-2016-01.yaml; sed -n 690,765p attempts/theis-2016-01.yaml
```

```
measured: 4
  deviations:
  - As fig2a-stm-best-correlation.
- claim: stm-correlation-improvement
  outcome: not_reproduced
  proposed:
    outcome: blocked
    blocked_by: methods_underspecified
    reason: The claim compares the STM with SI08 and PP13 alone, and neither was published with the paper (finding 4).
      The substitutes run here are far weaker than the paper's (mean correlation 0.268 to 0.381 for SI08 and 0.142
      to 0.257 for PP13, against the STM's 0.428 to 0.499; competitors notebook, claim:fig2a-stm-best-correlation),
      so the result measures the substitutes, as the round-2 verifier found, and no closer implementation can be
      chosen from what is published. The analysis is in the competitors notebook, section Proposed change.
  notes: 'Median per-trace STM minus competitor over the 51 pooled traces: 0.178 [0.133, 0.201] over SI08 and 0.248
    [0.215, 0.263] over PP13 (AR(1) reading 0.212 [0.163, 0.240]), outside the paper''s 0.07 to 0.14 and 0.08 to
    0.13. Relative improvement 61% (a) and 61% (b) over SI08, 105% (a) and 114% (b) over PP13 (AR(1): 78% and 78%),
    against 33% and 32%. The STM is above SI08 in 49 of 51 traces and above PP13 in 50. The difference comes from
    the competitors: the STM''s means match the earlier STM runs, while the rebuilt SI08 (mean correlation 0.27
    to 0.38) and the OASIS successor of PP13 (0.14 to 0.28) are much weaker than the paper''s, which were within
    about 0.1 of the STM. Under the claim''s seed and four more for SI08 the median over SI08 is 0.173 to 0.178.'
[... 268 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "def \|argparse\|add_parser\|timeout" tools/entry.py | head -60; ls executed/theis-2016 2>/dev/null; cat entries/theis-2016/entry.yaml
```

```
47:import argparse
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
182:def check(entry_dir: Path) -> Report:
475:def _local_data(code: str, start: int) -> bool:
488:def _derivation_checks(report: Report, where, code: str) -> None:
507:def python_of(entry_dir: Path) -> str:
521:def set_python(entry_dir: Path, version: str) -> None:
[... 56 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 596,690p tools/entry.py; cat executed/theis-2016/result.json | head -40
```

```
def file_hash(path: Path) -> str:
    import hashlib
    return hashlib.sha256(path.read_bytes()).hexdigest()


def entry_hash(entry_dir: Path) -> str:
    """A hash of everything a run of the entry's notebooks reads from the repository: every file of the entry (its
    notebooks, helpers, lock and entry.yaml, which names the Python and the dataset versions), the packages `run`
    adds, and RUN_VERSION. Two runs from the same hash execute the same code on the same data versions."""
    import hashlib
    h = hashlib.sha256(f"run {RUN_VERSION}; harness {' '.join(HARNESS)}; python {python_of(entry_dir)}\n".encode())
    for path in sorted(p for p in entry_dir.rglob("*") if p.is_file()):
        rel = path.relative_to(entry_dir)
        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
            continue
        h.update(f"{rel.as_posix()}\0{file_hash(path)}\n".encode())
    return h.hexdigest()


def reusable(entry_dir: Path, output_dir: Path, max_minutes: float) -> dict | None:
[... 105 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 732,800p tools/entry.py; grep -n "executed" tools/entry.py | head -30
```

```
def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", choices=["lock", "check", "run", "all", "handover", "upgrade-python", "hash"])
    parser.add_argument("entry", type=Path, nargs="+",
                        help="the entry directory, e.g. entries/000582-sargolini-2006; `check` takes several")
    parser.add_argument("--output-dir", type=Path, help="where executed notebooks go")
    parser.add_argument("--timeout", type=int, default=3600, help="seconds allowed per cell")
    parser.add_argument("--max-minutes", type=float, default=60,
                        help="a notebook that takes longer than this fails")
    parser.add_argument("--fresh", action="store_true",
                        help="run: execute even when the executed copies were made from the entry as it is now")
    parser.add_argument("--python", help="lock: the Python version to lock for (default: the entry's); "
                                         "upgrade-python: the version to move to")
    parser.add_argument("--before", type=Path, help="upgrade-python: the executed notebooks to compare with "
                                                    "(default: executed/<entry>)")
    args = parser.parse_args()

    if args.command == "check" and len(args.entry) > 1:
        # Several entries in one process, so that the claims files and records are read once.
[... 69 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la executed/theis-2016/; cat executed/theis-2016/.clean-run.json 2>/dev/null | head; ls transcripts/theis-2016/; nproc
```

```
total 232
drwxr-xr-x 3 runner runner  4096 Dec 14 07:29 .
drwxr-xr-x 3 runner runner  4096 Dec 14 07:41 ..
-rw-r--r-- 1 runner runner   855 Dec 14 07:29 .clean-run.json
drwxr-xr-x 5 runner runner  4096 Dec 14 04:47 .venv
-rw-r--r-- 1 runner runner 63401 Dec 14 05:50 reproduce_theis_2016.ipynb
-rw-r--r-- 1 runner runner 18853 Dec 14 06:30 reproduce_theis_2016_checks.ipynb
-rw-r--r-- 1 runner runner 85853 Dec 14 07:15 reproduce_theis_2016_competitors.ipynb
-rw-r--r-- 1 runner runner 41236 Dec 14 07:29 reproduce_theis_2016_generalization.ipynb
-rw-r--r-- 1 runner runner   520 Dec 14 07:29 result.json
{
 "entry": "theis-2016",
 "hash": "63663da6a9b6161cf8b93584dbf749e5b5423f250d76e8ec44deefd9534c9393",
 "finished": 1797233379,
 "results": [
  {
   "notebook": "reproduce_theis_2016.ipynb",
   "ok": true,
   "seconds": 3768,
   "sha256": "18f9962d2c500511a04fe6b12b7360566746a860a3ed1c541d5d8b5ba4a856bc"
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/theis-2016; grep -o "max-minutes[^\"]\{0,80\}" *.md | head; grep -n "60-minute\|60 minute" ../../docs/protocol.md | head
```

```
author-revise-1.md:max-minutes\|max_minutes\
author-revise-1.md:max-minutes fails, even if it ran without error.
author-revise-1.md:max-minutes
author-revise-2.md:max-minutes fails, even if it ran without error.
author-revise-2.md:max-minutes
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import nbformat
for f,cells in [("reproduce_theis_2016_checks.ipynb",[8,9]),("reproduce_theis_2016.ipynb",[26,27,28])]:
    nb=nbformat.read("executed/theis-2016/"+f,4)
    for i in cells:
        c=nb.cells[i]; print("=====",f,i,c.cell_type,c.metadata.get("tags"))
        print(c.source[:3000])
        for o in c.get("outputs",[]):
            print("OUT:", (o.get("text") or str(o.get("data",{}).get("text/plain","")))[:4000])
EOF
```

```
===== reproduce_theis_2016_checks.ipynb 8 code ['claim:stm-insensitive-k-m']
SEED_KM = seed_of("stm-insensitive-k-m")
grid = [(K, Mf) for K in (1, 2, 3, 4) for Mf in (1, 2, 3, 4)]
km_result = {}
for d in (4, 3):
    tasks = [task for g, (K, Mf) in enumerate(grid) for task in S.loo_tasks(d, "stm", SEED_KM + 10 * g, max_iter=ITER_KM, K=K, M=Mf)]
    t = time.time()
    res = S.run_tasks(tasks)
    nf = len({r["cell"] for r in D[d]})
    km = {}
    for g, KM in enumerate(grid):
        km[KM] = S.correlation(S.collect(res[g * nf:(g + 1) * nf], d), D[d])
    print(f"dataset {d} ({len(D[d])} traces): {len(tasks)} folds in {time.time() - t:.0f} s")
    ref = km[(3, 2)]
    sem = S.loftus_masson_sem(np.c_[[km[g] for g in grid]].T)[0]
    means = {g: km[g].mean() for g in grid}
    print("  mean correlation, rows K = 1..4, columns M = 1..4:")
    for K in (1, 2, 3, 4):
        print("    K=%d " % K + " ".join(f"{means[(K, Mf)]:.4f}" for Mf in (1, 2, 3, 4)))
    rng_means = max(means.values()) - min(means.values())
[... 111 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/theis-2016; python - <<'EOF'
import nbformat,glob,re
for f in sorted(glob.glob("*.ipynb")):
    nb=nbformat.read(f,4)
    for i,c in enumerate(nb.cells):
        if c.cell_type=="markdown" and re.search(r"propos|third|round|blocked|stm-correlation-improvement|figs1-auc|generaliz|Summary|insensitive|41 min|83 min|too large",c.source,re.I):
            print("=====",f,i); print(c.source)
EOF
```

```
===== reproduce_theis_2016.ipynb 0
# Theis et al. (2016) on CRCNS cai-3

**Paper.** Theis, Berens, Froudarakis, Reimer, Román Rosón, Baden, Euler, Tolias & Bethge (2016),
"Benchmarking Spike Rate Inference in Population Calcium Imaging", *Neuron* 90(3), 471-482,
doi:10.1016/j.neuron.2016.04.014.

**Claims file.** `claims/theis-2016.yaml`, written from the accepted author manuscript (PMC4888799)
and the publisher's Supplemental Information, with the code of github.com/lucastheis/c2s at commit
9f12398a33a1.

**Dataset.** CRCNS cai-3 (doi:10.6080/K05D8PS8), read anonymously from the public bucket
`crcnsarchive`, file `cai-3/live/data.zip`, opened in place over range requests. CRCNS data sets
are not versioned (docs/archives/crcns.md): the version is recorded as `unversioned`. The bucket
holds one published copy, under `cai-3/live/` (there is no `cai-3/old/`), so that is the one
pinned. The MD5 of `data.zip` in the data set's `checksums.md5` is
`502dfa939bc242acebad573ac0231150`; the cell below computes it from the streamed bytes, so that a
later change of the file is detectable. The data descriptor (version 0.8, 26 Sept 2016) says the
data set is the training subset of the paper's data, the rest being withheld for a competition.

[... 292 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
import nbformat
nb=nbformat.read("reproduce_theis_2016_competitors.ipynb",4)
for i in (12,13,15):
    print("=====",i,nb.cells[i].cell_type);print(nb.cells[i].source[:2500])
EOF
cat README.md
```

```
===== 12 markdown
**Result: not reproduced.** The STM leads by more than in the paper: the median per-trace
improvement in correlation is 0.178 [0.133, 0.201] over SI08 and 0.248 [0.215, 0.263] over PP13
(0.212 [0.163, 0.240] for the AR(1) reading), outside the paper's intervals (0.07 to 0.14; 0.08 to
0.13); the relative improvements are 61% (SI08) and 78% to 114% (PP13), against 33% and 32%. The STM is
above SI08 in 49 of 51 traces and above PP13 in 50. The rebuilt SI08 and the successor of PP13 run here
are weaker than the paper's versions were (mean correlation 0.27 to 0.38 and 0.14 to 0.28).
===== 13 markdown
## stm-information-improvement

> The STM explains 6.8 (5.0 to 7.7) percent points more of the marginal entropy than SI08, and 9.6
> (8.1 to 12.1) more than PP13, measured by relative information gain.

Readings: (a) median over the pooled traces of the per-trace difference in information gain over
marginal entropy, bootstrap interval; (b) the difference in relative information gain (summed gain
over summed entropy) over all pooled traces, bootstrapped over traces; (c) the mean over the four
datasets of the per-dataset difference in relative information gain. In percent points.
===== 15 markdown
**Result: partially reproduced.** Against SI08 the STM explains 6.2 (a), 7.1 (b) and 7.4 (c)
percent points more of the marginal entropy, all inside the paper's 5.0 to 7.7. Against PP13 it explains
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
cd ../..; sed -n 441,450p attempts/theis-2016-01.yaml; grep -n "stamp\|STAMP\|proposed\|verifications" tools/entry.py | sed -n 1,60p
```

```
verifications:
- date: '2026-12-13'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: The first executed notebooks (main and checks) with the conclusion cells and the summary removed, the
    helper module and the claims file, with the paper's full text; the verifier tested the helpers against c2s and
    on synthetic data and checked the CRCNS file list for the blocked claims. Its report is transcripts/theis-2016/verifier-1-report.md.
  results:
  - claim: table1-datasets
    agrees: true
30:A run that passes leaves a stamp beside the executed copies (.clean-run.json):
68:STAMP = ".clean-run.json"                 # beside the executed copies: what they were made from (entry_hash)
417:        for r, rnd in enumerate(attempt.get("verifications") or [], 1):
425:        for rnd in (attempt.get("verifications") or [])[1:]:
447:                                    f"verification agreed with {verified!r}; record the change under `proposed`, "
616:    """The stamp of executed copies that a run now would only make again: made from this hash, each copy still as
619:        stamp = json.loads((output_dir / STAMP).read_text())
621:        if stamp["hash"] != entry_hash(entry_dir) or time.time() - stamp["finished"] > REUSE_DAYS * 86400:
623:        if [n["path"] for n in entry["notebooks"]] != [r["notebook"] for r in stamp["results"]]:
625:        for r in stamp["results"]:
[... 8 more lines not kept]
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
                                    f"and the record has {len(its)} findings"))
            elif its[number - 1].get("severity"):
                report.error(where, f"`findings_review` rates finding {number}, which the attempt rated itself")
            seen.add(number)
        # A verification round's review of a finding points at the finding by its number in the record.
        for r, rnd in enumerate(attempt.get("verifications") or [], 1):
            for item in rnd.get("findings") or []:
                if item["finding"] > len(attempt.get("findings") or []):
                    report.error(where, f"verification round {r} reviews finding {item['finding']}, and the record "
                                        f"has {len(attempt.get('findings') or [])} findings")
        # The latest round that reviewed a claim decides it; a third round may review only some. Round 1
        # does not bind: the revision after it may change outcomes, and round 2 reviews them.
        agreed = {}
[... 36 more lines not kept]
```

**Agent**

Now editing the notebooks' conclusion cells.

**Agent calls Bash**

```bash
cd entries/theis-2016; python - <<'EOF'
import nbformat
def edit(f, i, old, new, count=1):
    nb=nbformat.read(f,4); s=nb.cells[i].source
    assert s.count(old)==count, (f,i,old,s.count(old))
    nb.cells[i].source=s.replace(old,new); nbformat.write(nb,f)
def setc(f,i,new,start):
    nb=nbformat.read(f,4); assert nb.cells[i].source.startswith(start),(f,i); nb.cells[i].source=new; nbformat.write(nb,f)

C="reproduce_theis_2016_competitors.ipynb"
edit(C,12,"**Result: not reproduced.** The STM leads by more than in the paper:",
 "**Result: blocked (methods underspecified).** Read by its criterion alone the result is not reproduced, as the STM leads by more than in the paper:")
edit(C,12,"are weaker than the paper's versions were (mean correlation 0.27 to 0.38 and 0.14 to 0.28).",
 "are weaker than the paper's versions were (mean correlation 0.27 to 0.38 and 0.14 to 0.28), so the result\nmeasures the substitutes; the outcome is blocked for the reason given under \"The claims that measure\nSI08 and PP13\" below.")
edit(C,15,"**Result: partially reproduced.** Against SI08",
 "**Result: blocked (methods underspecified).** Read by its criterion alone the result is partially\nreproduced: against SI08")
edit(C,15,"outside the paper's 8.1 to 12.1.",
 "outside the paper's 8.1 to 12.1. The match over SI08 is not taken as evidence for the paper, since\nthe same SI08 substitute is far weaker than the paper's in correlation; the outcome is blocked for the\nreason given under \"The claims that measure SI08 and PP13\" below.")
edit(C,18,"**Result: figs1-auc-similar not reproduced; figs1-stm-svm-auc partially reproduced.**",
 "**Result: figs1-auc-similar blocked (methods underspecified); figs1-stm-svm-auc partially reproduced.**")
edit(C,18,"intervals that exclude 0. STM+",
 "intervals that exclude 0; read by its criterion alone this is not reproduced, and the outcome is\nblocked for the reason given under \"The claims that measure SI08 and PP13\" below. STM+")
edit(C,19,"### Proposed change: the claims that measure SI08 and PP13","### The claims that measure SI08 and PP13")
edit(C,19,"""paper's would show a different procedure (docs/protocol.md, step 5), and no implementation closer to
the paper's can be chosen from what is published. The attempt record keeps the verified outcomes and
proposes `blocked`, `methods_underspecified`, for these three, for a third verification round.""",
"""paper's would show a different procedure (docs/protocol.md, step 5), and no implementation closer to
the paper's can be chosen from what is published. The paper calls SI08 and PP13 the STM's two closest
competitors; here they rank fourth and fifth of five on every dataset. These three claims are therefore
blocked, `methods_underspecified`, a change of outcome that the third verification round agreed with.
Read literally, the criteria (and reading (a) of open detail 1) would accept the substitutes; the block
is a judgement beyond them, made because the paper's own description of the two competitors does not
fit the substitutes.""")
edit(C,36,"| stm-correlation-improvement | not reproduced (the STM's lead is larger than the paper's) |",
 "| stm-correlation-improvement | blocked, methods underspecified (the SI08 and PP13 substitutes are far weaker than the paper's; by the criterion alone, not reproduced) |")
edit(C,36,"| stm-information-improvement | partially reproduced (SI08 matches, PP13 does not) |",
 "| stm-information-improvement | blocked, methods underspecified (as above; by the criterion alone, partially reproduced) |")
edit(C,36,"| figs1-auc-similar | not reproduced (the STM's AUC is higher) |",
 "| figs1-auc-similar | blocked, methods underspecified (as above; by the criterion alone, not reproduced) |")
edit(C,36,"paper reports, which is why the improvements over them come out larger.",
 "paper reports, which is why the improvements over them come out larger and why the three claims that\ncompare the STM with them alone are blocked.")

G="reproduce_theis_2016_generalization.ipynb"
edit(G,8,"""**Result: fig6-generalization reproduced; fig7de-awake-generalization not reproduced.** Both are
proposed changes of outcome for a third verification round; the attempt record keeps the verified
outcome (blocked) until then. Trained""","""**Result: fig6-generalization reproduced; fig7de-awake-generalization not reproduced.** Both
outcomes rest on reading (b) of open detail 4 and on the substitutes of `competitors.py`. Trained""")
edit(G,9,"| fig6-generalization | reproduced against VP10, PP13, YF06 and SI08 (proposed; the record keeps blocked until a third verification round) |",
 "| fig6-generalization | reproduced against VP10, PP13, YF06 and SI08 (assumed: reading (b) of open detail 4) |")
edit(G,9,"| fig7de-awake-generalization | not reproduced: YF06 is significantly above the STM on dataset 5 (proposed, as above) |",
 "| fig7de-awake-generalization | not reproduced: YF06 is significantly above the STM on dataset 5 (assumed, as above) |")

M="reproduce_theis_2016.ipynb"
edit(M,27,"| stm-insensitive-k-m | blocked, too large (neither reading holds on datasets 3 and 4; datasets 1 and 2 not run; the verifier would give blocked, other, proposed in the record) |",
 "| stm-insensitive-k-m | blocked, other (neither reading holds on datasets 3 and 4; datasets 1 and 2 not run, by choice: the grid could be split across notebooks) |")
edit(M,27,"| fig6-generalization, fig7de-awake-generalization | tested in `reproduce_theis_2016_generalization.ipynb` (blocked in the record until a third verification round reviews the proposed outcomes) |",
 "| fig6-generalization, fig7de-awake-generalization | reproduced and not reproduced, in `reproduce_theis_2016_generalization.ipynb` |")

K="reproduce_theis_2016_checks.ipynb"
setc(K,9,"""**Result: blocked (other).** On datasets 4 and 3, the two run, neither reading holds. On
dataset 4 the 16 mean correlations span 0.0185 (0.4418 to 0.4603) against 2 SEM of 0.0119 for K = 3,
M = 2, and two pairs (K = 1, M = 2 and K = 2, M = 2) differ from it by the one-sided test (smallest
p = 0.0312, at K = 2, M = 2). On dataset 3 they span 0.0262 (0.4058 to 0.4321) against 2 SEM of
0.0099, and two pairs, K = 4, M = 3 and K = 4, M = 4, are above K = 3, M = 2 (smallest p = 0.0133,
at K = 4, M = 3). With two-sided tests no pair remains on dataset 4 and one on dataset 3 (K = 4,
M = 3); with a Bonferroni correction over the 15 pairs none remains on either. The claim is
reproduced if a reading holds on any of datasets 1 to 4. Datasets 1 and 2 were not run; the main
notebook estimates their time from its own STM fold times (cell `claim:fig5a-training-set-saturation`).
The 16 grid models are independent and could be split across notebooks, so leaving the two datasets
out is a choice, not a limit of the computation: blocked, other, as the verifiers of rounds 2 and 3
give it.""","**Result: blocked (too large).**")
EOF
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
cd entries/theis-2016; python - <<'EOF'
f="README.md"; s=open(f).read()
reps=[("| Median improvement over SI08 and PP13 in correlation | Not reproduced (larger than the paper's) |",
"| Median improvement over SI08 and PP13 in correlation | Blocked: the SI08 and PP13 substitutes are far weaker than the paper's |"),
("| Improvement in relative information gain | Partially reproduced (SI08 matches, PP13 does not) |",
"| Improvement in relative information gain | Blocked: as above |"),
("| AUC about the same as SI08 and PP13 | Not reproduced (the STM's AUC is higher) |",
"| AUC about the same as SI08 and PP13 | Blocked: as above |"),
("| Not sensitive to K and M | Blocked: too large (datasets 3 and 4 run, neither passes; the verifier would block it as other, proposed) |",
"| Not sensitive to K and M | Blocked by choice (datasets 3 and 4 run, neither passes; datasets 1 and 2 not run) |"),
("| Generalization across datasets and to awake data (Figures 6, 7d,e) | Blocked in the record; now run, with reproduced (Figure 6) and not reproduced (Figure 7d,e) proposed for a third verification round |",
"| Generalization across datasets (Figure 6) | Reproduced, against four of six competitors |\n| Generalization to awake data (Figure 7d,e) | Not reproduced (the rebuilt YF06 is significantly above the STM) |"),
("""paper's, which drives the comparisons with them.""","""paper's, which drives the comparisons with them; the three claims that compare the STM with these two
alone are blocked for that reason."""),
]
for a,b in reps:
    assert s.count(a)==1,a; s=s.replace(a,b)
open(f,"w").write(s)
EOF
date -u
```

```
/bin/bash: line 1: cd: entries/theis-2016: No such file or directory
Mon Dec 14 07:42:56 UTC 2026
```

**Agent calls Bash**

```bash
pwd; git -C  status --short; grep -n "Blocked" README.md
```

```
entries/theis-2016
 M entries/theis-2016/README.md
 M entries/theis-2016/reproduce_theis_2016.ipynb
 M entries/theis-2016/reproduce_theis_2016_checks.ipynb
 M entries/theis-2016/reproduce_theis_2016_competitors.ipynb
 M entries/theis-2016/reproduce_theis_2016_generalization.ipynb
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
13:| Median improvement over SI08 and PP13 in correlation | Blocked: the SI08 and PP13 substitutes are far weaker than the paper's |
14:| Improvement in relative information gain | Blocked: as above |
15:| AUC about the same as SI08 and PP13 | Blocked: as above |
[... 5 more lines not kept]
```

**Agent**

Now the attempt record.

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import re
f="attempts/theis-2016-01.yaml"; s=open(f).read()
def rep(a,b):
    global s
    assert s.count(a)==1,a[:80]; s=s.replace(a,b)
prop_block="""  proposed:
    outcome: blocked
    blocked_by: methods_underspecified
    reason: The claim compares the STM with SI08 and PP13 alone, and neither was published with the paper (finding 4).
      The substitutes run here are far weaker than the paper's (mean correlation 0.268 to 0.381 for SI08 and 0.142
      to 0.257 for PP13, against the STM's 0.428 to 0.499; competitors notebook, claim:fig2a-stm-best-correlation),
      so the result measures the substitutes, as the round-2 verifier found, and no closer implementation can be
      chosen from what is published. The analysis is in the competitors notebook, section Proposed change.
"""
assert s.count(prop_block)==3
s=s.replace(prop_block,"")
rep("""- claim: stm-correlation-improvement
  outcome: not_reproduced
  notes: 'Median""","""- claim: stm-correlation-improvement
  outcome: blocked
  blocked_by: methods_underspecified
  notes: 'Blocked because the claim compares the STM with SI08 and PP13 alone, neither was published with the paper
    (finding 4), and the substitutes run here are far weaker than the paper''s (mean correlation 0.268 to 0.381 for
    SI08 and 0.142 to 0.257 for PP13, against the STM''s 0.428 to 0.499; competitors notebook,
    claim:fig2a-stm-best-correlation). The paper calls SI08 and PP13 the STM''s two closest competitors; here they
    rank fourth and fifth of five on every dataset. The result therefore measures the substitutes, and no closer
    implementation can be chosen from what is published. Read by the criterion alone (and reading (a) of open
    detail 1, which accepts substitutes) the outcome would be not reproduced; the block is a judgement beyond the
    letter of the criterion, agreed in verification round 3. Median""")
rep("""- claim: stm-information-improvement
  outcome: partially_reproduced
  notes: 'Against SI08""","""- claim: stm-information-improvement
  outcome: blocked
  blocked_by: methods_underspecified
  notes: 'Blocked for the reason given under stm-correlation-improvement; read by the criterion alone the outcome
    would be partially reproduced. The match over SI08 is not taken as evidence for the paper, since the same SI08
    substitute is far weaker than the paper''s in correlation. Against SI08""")
rep("""- claim: figs1-auc-similar
  outcome: not_reproduced
  notes: Median AUC""","""- claim: figs1-auc-similar
  outcome: blocked
  blocked_by: methods_underspecified
  notes: Blocked for the reason given under stm-correlation-improvement; read by the criterion alone the outcome would
    be not reproduced. Median AUC""")
# k-m
i=s.index("- claim: stm-insensitive-k-m\n"); j=s.index("- claim: fig5a-training-set-saturation")
s=s[:i]+"""- claim: stm-insensitive-k-m
  outcome: blocked
  blocked_by: other
  notes: 'Run on datasets 4 and 3 (100 iterations); neither reading holds on either (checks notebook). Dataset 4: the
    16 means span 0.0185 (0.4418 to 0.4603) against 2 SEM 0.0119; K = 1, M = 2 and K = 2, M = 2 differ from K = 3,
    M = 2 by the one-sided test (smallest p = 0.0312, at K = 2, M = 2). Dataset 3: span 0.0262 (0.4058 to 0.4321)
    against 2 SEM 0.0099; K = 4, M = 3 (p = 0.0133) and K = 4, M = 4 differ. With two-sided tests no pair remains on
    dataset 4 and one on dataset 3 (K = 4, M = 3), and with a Bonferroni correction over 15 pairs none. Datasets 1
    and 2, either of which could satisfy the claim, were not run. The main notebook estimates them at about 66 and
    129 minutes with 4 workers from this run''s STM fold times (its estimate for dataset 3, 26 minutes, matched the
    1425 s of the actual run). Both exceed the 60-minute notebook limit, but the 16 grid models are independent and
    could be split across notebooks, so leaving them out was a choice (the final revision spent its time on the
    generalization claims and the seeds of SI08), not a limit of the computation.'
  notebook: reproduce_theis_2016_checks.ipynb
  output: claim:stm-insensitive-k-m
"""+s[j:]
rep("""The main notebook estimates, from this run's STM fold times, 284, 285, 81 and 11 minutes with 4 workers on
    datasets 1 to 4 (about 11.0 h; about 2.8 h with one start in place of four).""",
"""The main notebook estimates, from this run's STM fold times, 450, 444, 131 and 19 minutes with 4 workers on
    datasets 1 to 4 (about 17.4 h; about 4.4 h with one start in place of four).""")
# fig6
i=s.index("- claim: fig6-generalization\n"); j=s.index("- claim: fig7f-motion-no-impairment")
s=s[:i]+"""- claim: fig6-generalization
  outcome: reproduced
  notebook: reproduce_theis_2016_generalization.ipynb
  output: claim:fig6-generalization
  assumed: true
  notes: 'Blocked as too large in the first revision, which cited a fold time (1768 s) that no output printed; the
    round-2 verifier found no support for too_large. Run in reproduce_theis_2016_generalization.ipynb, under the
    claims file''s reading (b) of open detail 4 (SI08, PP13, VP10 and YF06, the substitutes of competitors.py), and
    changed from blocked to reproduced after verification round 3. Trained on the other three datasets (four starts
    of 200 iterations), the STM has the highest mean correlation (0.426, 0.426, 0.387, 0.379) and information gain
    (2.91, 2.33, 2.30, 3.51 bits/s) on each of datasets 1 to 4, under both PP13 readings. One-sided Wilcoxon against
    the next best, p = 0.021, 2.4e-06, 0.17, 0.047 (correlation) and 0.034, 9.9e-05, 0.029, 0.11 (information gain);
    on dataset 3 the correlation lead is 0.022 against 2 SEM of 0.028. The criterion judges the means. AUC is highest
    for the STM on all four. On dataset 4 SI08 is the next best, well behind (0.277 against 0.379). The STM was
    trained under one seed only.'
  deviations:
  - The competitors are VP10, PP13, YF06 and SI08 (open detail 4, reading b), the substitutes of competitors.py; VP09
    and OD13 are not run, and SI08 and PP13 are far weaker than the paper's (see stm-correlation-improvement).
  - The STM is the numpy re-implementation stopped at 200 L-BFGS iterations, trained under one seed; 51 traces of
    datasets 1 to 4 against the paper's 75.
- claim: fig7de-awake-generalization
  outcome: not_reproduced
  notebook: reproduce_theis_2016_generalization.ipynb
  output: claim:fig7de-awake-generalization
  assumed: true
  notes: 'Blocked as too large in the first revision (see fig6-generalization); run in
    reproduce_theis_2016_generalization.ipynb and changed from blocked to not reproduced after verification round 3.
    Trained on all 51 traces of datasets 1 to 4, the STM is below YF06 on dataset 5 (9 traces of 4 cells here, 15
    of 6 in the paper) in correlation (0.318 against 0.376) and information gain (2.55 against 2.84 bits/s), and
    YF06 is above it by the one-sided Wilcoxon test, p = 0.002 for both (YF06 is above the STM on all 9 traces in
    both measures, the smallest p possible at n = 9); no other competitor is above the STM. In AUC YF06 is also
    higher (0.782 against 0.769). YF06 is the rebuilt substitute, its setting chosen on datasets 1 to 4, not on
    dataset 5.'
  deviations:
  - As fig6-generalization; YF06 is rebuilt from the paper's Methods, and dataset 5 holds 9 traces of 4 cells
    against the paper's 15 of 6.
"""+s[j:]
rep("""    in the bucket (cai-3 holds only data.zip and its docs). It also depends on fig7de-awake-generalization, blocked
    for time.""","""    in the bucket (cai-3 holds only data.zip and its docs). It also depends on fig7de-awake-generalization, not
    reproduced.""")
open(f,"w").write(s)
EOF
grep -n "blocked for time\|fig6\b\|Proposed change\|proposed" attempts/theis-2016-01.yaml | head
```

```
300:- claim: fig6-generalization
303:  output: claim:fig6-generalization
325:  notes: 'Blocked as too large in the first revision (see fig6-generalization); run in
334:  - As fig6-generalization; YF06 is rebuilt from the paper's Methods, and dataset 5 holds 9 traces of 4 cells
539:  - claim: fig6-generalization
548:    reason: Same as fig6 (blocked, other).
549:    response: As fig6-generalization.
619:      with the analysis in the competitors notebook (section Proposed change). Under five SI08 seeds the median improvement
626:    response: Outcome kept; blocked, methods_underspecified proposed for the same reason as stm-correlation-improvement.
632:    response: Outcome kept; blocked, methods_underspecified proposed as for stm-correlation-improvement. Under five SI08
```

**Agent calls Bash**

```bash
cd  tail -3 attempts/theis-2016-01.yaml; cat >> attempts/theis-2016-01.yaml <<'EOF'
- date: '2026-12-14'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: The six proposed changes of outcome of the final revision and the analysis behind them, in the re-executed
    notebooks (main, checks, competitors and generalization), with the claims file and the attempt record. Its report
    is transcripts/theis-2016/verifier-3-report.md.
  results:
  - claim: stm-correlation-improvement
    agrees: true
    outcome: blocked
    reason: Competitors cell 11 gives medians of +0.178 [0.133, 0.201] over SI08 and +0.248 [0.215, 0.263] over PP13,
      and both come from the data. Competitors cell 8 shows the two substitutes are not what the paper describes. The
      paper (Results, paragraph 2) calls SI08 and PP13 the STM's "two closest competitors". Here they rank fourth and
      fifth of five on every dataset, below YF06 and VP10. The paper's 0.12 and 33% imply an SI08 correlation of about
      0.36. Here the median is about 0.29 (61% relative). So the result measures the substitutes, and PP13, YF06 and
      SI08 were not published with the paper. Read literally, the criterion still accepts substitutes; open detail 1,
      reading (a), allows public implementations, and "blocked" is reserved for when there are none. The block is
      therefore a judgement beyond the letter of the criterion. I accept it because the paper's own text shows the
      substitutes fail its description.
    response: Changed to blocked, methods_underspecified. The notes and the competitors notebook now say that the
      criterion read alone would give not reproduced and that the block is a judgement beyond it, with the paper's
      description of SI08 and PP13 as the STM's two closest competitors as the reason.
  - claim: stm-information-improvement
    agrees: true
    outcome: blocked
    reason: Competitors cell 14 gives 6.2, 7.1 and 7.4 percent points over SI08, inside 5.0 to 7.7, and 18.5, 16.7 and
      17.1 over PP13 (AR(1) 16.1 to 14.3), outside 8.1 to 12.1. The reason is the same as for
      stm-correlation-improvement. Caveat; the proposal blocks a claim whose SI08 half matched. That is the opposite of
      choosing to reach a result, but the match over SI08 cannot be taken as evidence for the paper with a substitute
      this weak in correlation.
    response: Changed to blocked, methods_underspecified. The notes and the notebook give the result the criterion alone
      would give (partially reproduced) and the caveat on the SI08 match.
  - claim: figs1-auc-similar
    agrees: true
    outcome: blocked
    reason: Competitors cell 17 gives a median AUC difference of +0.061 [0.054, 0.077] against SI08 and +0.145 [0.128,
      0.166] against PP13, and neither interval includes 0. The reason is the same as for stm-correlation-improvement.
      The claim asserts parity with the paper's SI08 and PP13, which these substitutes cannot stand in for.
    response: Changed to blocked, methods_underspecified.
  - claim: stm-insensitive-k-m
    agrees: true
    outcome: blocked
    reason: Yes on the label (other), no on the stated reason. The proposal's reason quotes a number this run no longer
      prints. The proposal cites dataset 1 at 41 minutes. Main cell 26 of the re-executed notebook prints 66 min for
      dataset 1 and 129 min for dataset 2, because its STM folds took 1708 s against 1084 s in round 2 (main cell 13).
      That puts dataset 1 above the 60-minute notebook limit the record cites. "Too large" is still not supported; the
      16 grid models are independent and can be split across notebooks. Main cell 26's dataset 3 estimate of 26 min
      matched the actual run of 1425 s (checks cell 8), so the estimates are sound. The main notebook itself ran 62.7
      min (cell 28), so the limit is not a hard stop. The block is therefore a choice (other), but the reason should
      give this run's figures. Checks cell 9 and the record also misquote checks cell 8; dataset 4 smallest p is
      0.0312, not 0.0156; dataset 3 span is 0.0262 and 2 SEM is 0.0099; dataset 3 has two significant pairs, not
      three; and the two-sided variant leaves no pair on dataset 4. Neither reading holds on datasets 3 or 4 in either
      run.
    response: Changed to blocked, other. The notes and checks cell 9 now give this run's estimates (66 and 129 minutes,
      above the 60-minute limit, with the grid splittable across notebooks) and quote checks cell 8 as the verifier
      gives it. The estimates of fig5a-training-set-saturation are also brought to this run's figures.
  - claim: fig6-generalization
    agrees: true
    outcome: reproduced
    reason: Generalization cell 7 shows the STM highest in both correlation and information gain on all four held-out
      datasets, dataset 3 among them, under both PP13 readings. Correlation 0.426, 0.426, 0.387, 0.379; information
      gain 2.91, 2.33, 2.30, 3.51 bits/s. Generalization cell 6 checks out on three points; the STM and SI08 are
      trained only on the other datasets, the VP10 and YF06 settings are chosen by mean correlation over the training
      datasets, and f is fitted on the held-out dataset, as the header requires. The criterion judges means, and the
      algorithm subset follows open detail 4, reading (b), so the outcome is assumed. Margins are thin in places; on
      dataset 3 the correlation lead is 0.022 against 2 SEM of 0.028 (p = 0.17), and the STM was fitted under one
      seed. The proposal rests on the same SI08 and PP13 substitutes it calls unfit for the three claims above, and on
      dataset 4 SI08 is the next best. The lead there (0.379 against 0.277) is large, so this does not change the
      outcome.
    response: Changed to reproduced, marked assumed, with deviations for reading (b) of open detail 4, the substitutes
      and the single seed. The notes give the thin margin on dataset 3 and the lead over SI08 on dataset 4.
  - claim: fig7de-awake-generalization
    agrees: true
    outcome: not_reproduced
    reason: Generalization cell 7; YF06 beats the STM on dataset 5 in correlation (0.376 against 0.318) and information
      gain (2.838 against 2.551), with one-sided Wilcoxon p = 0.002 for both. The per-trace values in cell 6 show YF06
      above the STM on all 9 traces in both measures, which gives p = 1/512, the smallest possible at n = 9. YF06's
      setting was chosen on datasets 1 to 4, not on dataset 5, so it was not tuned toward this result. The criterion
      says not reproduced when a competitor is significantly above. The outcome is assumed; it rests on open detail 4
      (b), the rebuilt YF06, an STM stopped at 200 iterations, and 9 traces of 4 cells against the paper's 15 of 6.
    response: Changed to not reproduced, marked assumed, with deviations as for fig6-generalization.
EOF
python tools/entry.py check entries/theis-2016
```

```
Exit code 1
    outcome: partially_reproduced
    reason: 'Yes (cell 29: SI08 third by information gain, PP13 last). The assumption is stated.'
    response: No change; SI08 is third by information gain under all five seeds.
error: attempts/theis-2016-01.yaml: outcomes/3/outcome: 'blocked' should not be valid under {'const': 'blocked'}
error: attempts/theis-2016-01.yaml: outcomes/4/outcome: 'blocked' should not be valid under {'const': 'blocked'}
error: attempts/theis-2016-01.yaml: outcomes/5/outcome: 'blocked' should not be valid under {'const': 'blocked'}
3 error(s)
```

**Agent calls Bash**

```bash
cd  ls schemas 2>/dev/null; grep -rn -B3 -A12 '"const": "blocked"' schemas/*attempt* | head -50
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
356-            "if": {
357-              "properties": {
358-                "outcome": {
359:                  "const": "blocked"
360-                }
361-              }
362-            },
363-            "then": {
364-              "required": [
365-                "blocked_by",
366-                "notes"
367-              ]
368-            }
369-          },
370-          {
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 368,396p schemas/attempt.schema.json
```

```
}
          },
          {
            "if": {
              "properties": {
                "assumed": {
                  "const": true
                }
              },
              "required": [
                "assumed"
              ]
            },
            "then": {
              "required": [
                "deviations"
              ],
              "properties": {
                "deviations": {
                  "minItems": 1
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
f="attempts/theis-2016-01.yaml"; s=open(f).read()
for c in ("stm-correlation-improvement","stm-information-improvement","figs1-auc-similar"):
    i=s.index(f"- claim: {c}\n"); j=s.index("- claim:",i+5)
    blk=s[i:j]; assert blk.count("  assumed: true\n")==1; s=s[:i]+blk.replace("  assumed: true\n","")+s[j:]
open(f,"w").write(s)
EOF
python tools/entry.py check entries/theis-2016 2>&1 | tail -5; date -u
```

```
0 error(s)
Mon Dec 14 07:44:02 UTC 2026
```

**Agent calls Bash**

```bash
cd  nohup python tools/entry.py all entries/theis-2016 > $TMPDIR/run.log 2>&1 &
echo $! > $TMPDIR/run.pid; sleep 60; cat $TMPDIR/run.log; date -u
```

```
Installed kernelspec registry-theis-2016 in executed/theis-2016/.venv/share/jupyter/kernels/registry-theis-2016
Mon Dec 14 07:45:11 UTC 2026
```

**Agent calls Bash**

```bash
pid=$(cat $TMPDIR/run.pid); while kill -0 $pid 2>/dev/null; do sleep 60; done; cat $TMPDIR/run.log; date -u
```

```
Installed kernelspec registry-theis-2016 in executed/theis-2016/.venv/share/jupyter/kernels/registry-theis-2016
Mon Dec 14 07:45:13 UTC 2026
```

**Agent calls Bash**

```bash
ps aux | grep -c "nbconvert\|entry.py" ; ps aux | grep "entry.py\|nbconvert" | grep -v grep | head
```

```
3
```

**Agent calls Bash**

```bash
cd  grep -n -i "hour\|foreground\|background\|split" docs/protocol.md | head -20; grep -n -i "nohup\|background\|two hours\|7200" transcripts/theis-2016/author-revise-2.md | head
```

```
207:**Time.** An author run is stopped five hours after it starts, and whatever
417:  shuffle or permutation test, a bootstrap, a random split, a random start)
493:near a threshold can move when a random split changes.
2424:cd  nohup python tools/entry.py all entries/theis-2016 > $TMPDIR/final_run.log 2>&1 &
3019:I did not finish the required full re-run. `python tools/entry.py all entries/theis-2016` never completed: I started it in the background so it could run past the two-hour command limit, and the sandbox killed it when the launching command returned. Nothing ran in that slot, and I only noticed at 03:45, which lost about 110 minutes. So I executed just the two notebooks whose code changed (generalization and competitors), with nbconvert in the entry's own environment, writing into `executed/theis-2016/`. Their numbers match my earlier trial run, apart from a few PP13 values in the third decimal that no conclusion quotes. The main and checks notebooks have no code changes, so their executed copies are still last round's. I copied the corrected markdown into those two copies so they read like the source. The tool's run stamp therefore no longer matches, and a real `all` run is still needed. The record says it did not complete, and `tools/entry.py check` reports 0 errors.
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/one.py <<'EOF'
# Runs one notebook of the entry exactly as tools/entry.py run() does, and appends its result.
import json, os, subprocess, sys, time
from pathlib import Path
sys.path.insert(0, "tools"); import entry as E
entry_dir = Path("entries/theis-2016").resolve(); out = (E.ROOT / "executed" / "theis-2016")
venv = (out / ".venv").resolve(); python = venv / "bin" / "python"; kernel = "registry-theis-2016"
name = sys.argv[1]; started = time.time()
r = subprocess.run([str(python), "-m", "jupyter", "nbconvert", "--to", "notebook", "--execute",
     "--ExecutePreprocessor.timeout=3600", f"--ExecutePreprocessor.kernel_name={kernel}",
     "--output-dir", str(out.resolve()), "--output", name, name],
    cwd=entry_dir, capture_output=True, text=True, env={**os.environ, "JUPYTER_PATH": str(venv / "share" / "jupyter")})
seconds = round(time.time() - started); ok = r.returncode == 0
err = None if ok else r.stderr[-3000:]
if ok and seconds > 60 * 60: ok, err = False, f"took {seconds / 60:.0f} minutes; the limit is 60"
log = Path(os.environ["TMPDIR"]) / "results.json"
res = json.loads(log.read_text()) if log.exists() else []
res = [x for x in res if x["notebook"] != name] + [{"notebook": name, "ok": ok, "seconds": seconds, "error": err}]
log.write_text(json.dumps(res, indent=1)); print("pass" if ok else "FAIL", name, seconds, "s"); print(err or "")
EOF
rm -f $TMPDIR/results.json; ls executed/theis-2016/.venv/bin/python && date -u && python $TMPDIR/one.py reproduce_theis_2016.ipynb; date -u
```

```
executed/theis-2016/.venv/bin/python
Mon Dec 14 07:45:37 UTC 2026
pass reproduce_theis_2016.ipynb 3459 s

Mon Dec 14 08:43:16 UTC 2026
```

**Agent**

Main notebook passed in 57.7 min. Running the checks notebook next.

**Agent calls Bash**

```bash
cd  python $TMPDIR/one.py reproduce_theis_2016_checks.ipynb; date -u
```

```
pass reproduce_theis_2016_checks.ipynb 1982 s

Mon Dec 14 09:16:20 UTC 2026
```

**Agent calls Bash**

```bash
cd  python $TMPDIR/one.py reproduce_theis_2016_competitors.ipynb; date -u
```

```
pass reproduce_theis_2016_competitors.ipynb 2103 s

Mon Dec 14 09:51:25 UTC 2026
```

**Agent calls Bash**

```bash
cd  python $TMPDIR/one.py reproduce_theis_2016_generalization.ipynb; date -u
```

```
pass reproduce_theis_2016_generalization.ipynb 700 s

Mon Dec 14 10:03:07 UTC 2026
```

**Agent**

All four notebooks passed. Now checking that the outputs still match the numbers quoted.

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import nbformat
for f,tags in [("reproduce_theis_2016_checks.ipynb",["claim:stm-insensitive-k-m"]),("reproduce_theis_2016.ipynb",["claim:fig5a-training-set-saturation"]),("reproduce_theis_2016_generalization.ipynb",["claim:fig6-generalization"]),("reproduce_theis_2016_competitors.ipynb",["claim:stm-correlation-improvement","claim:stm-information-improvement","claim:figs1-auc-similar","claim:fig2a-stm-best-correlation"])]:
    nb=nbformat.read("executed/theis-2016/"+f,4)
    for i,c in enumerate(nb.cells):
        if c.cell_type=="code" and any(t in (c.metadata.get("tags") or []) for t in tags):
            print("=====",f,i,c.metadata.get("tags"))
            for o in c.get("outputs",[]):
                print((o.get("text") or str(o.get("data",{}).get("text/plain","")))[:3500])
    print(f, "last:", [o.get("text") for o in nb.cells[-1].get("outputs",[])])
EOF
```

```
===== reproduce_theis_2016_checks.ipynb 8 ['claim:stm-insensitive-k-m']
dataset 4 (6 traces): 96 folds in 230 s
  mean correlation, rows K = 1..4, columns M = 1..4:
    K=1 0.4448 0.4603 0.4559 0.4556
    K=2 0.4459 0.4585 0.4515 0.4504
    K=3 0.4438 0.4518 0.4492 0.4417
    K=4 0.4442 0.4509 0.4493 0.4470
  range of the 16 means 0.0186 (0.4417 to 0.4603); 2 SEM of K=3, M=2: 0.0120 -> reading (a) holds: False
  smallest p against K=3, M=2: 0.0156 at (2, 2); pairs with p < 0.05: [(1, 2), (2, 2)] -> reading (b) holds: False
  variant, two-sided tests: pairs with p < 0.05 [(2, 2)]; with a Bonferroni correction over the 15 pairs (p < 0.0033): []

dataset 3 (13 traces): 128 folds in 1176 s
  mean correlation, rows K = 1..4, columns M = 1..4:
    K=1 0.4138 0.4072 0.4073 0.4058
    K=2 0.4208 0.4219 0.4157 0.4173
    K=3 0.4215 0.4206 0.4285 0.4294
    K=4 0.4249 0.4252 0.4314 0.4292
  range of the 16 means 0.0255 (0.4058 to 0.4314); 2 SEM of K=3, M=2: 0.0099 -> reading (a) holds: False
  smallest p against K=3, M=2: 0.0164 at (4, 3); pairs with p < 0.05: [(4, 3)] -> reading (b) holds: False
  variant, two-sided tests: pairs with p < 0.05 [(4, 3)]; with a Bonferroni correction over the 15 pairs (p < 0.0033): []
[... 164 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import nbformat,re,glob
for f in sorted(glob.glob("executed/theis-2016/*.ipynb")):
    nb=nbformat.read(f,4)
    out=" ".join((o.get("text") or str(o.get("data",{}).get("text/plain",""))) for c in nb.cells if c.cell_type=="code" for o in c.get("outputs",[]))
    outnums=set(re.findall(r"\d+\.\d+|\d+e-\d+",out))
    for i,c in enumerate(nb.cells):
        if c.cell_type!="markdown": continue
        if not re.search(r"Result|Summary",c.source): continue
        miss=[n for n in re.findall(r"\d+\.\d+|\d+e-\d+",c.source) if n not in outnums and not n.lstrip("0").startswith(".") or (n not in outnums and len(n)>3)]
        miss=[n for n in dict.fromkeys(miss) if n not in outnums]
        if miss: print(f.split("/")[-1],i,miss)
EOF
python - <<'EOF'
import nbformat
nb=nbformat.read("executed/theis-2016/reproduce_theis_2016_generalization.ipynb",4)
t="".join(o.get("text","") for o in nb.cells[7].outputs); print(t[t.find("fig7de"):][:2500])
EOF
```

```
reproduce_theis_2016.ipynb 19 ['0.124', '0.038', '0.66', '0.87', '1.42']
reproduce_theis_2016.ipynb 24 ['0.013', '0.10', '0.18', '0.30', '0.047', '0.034', '0.016']
reproduce_theis_2016_checks.ipynb 9 ['0.0185', '0.4418', '0.0119', '0.0262', '0.4321', '0.0133']
reproduce_theis_2016_competitors.ipynb 9 ['0.439', '3.18', '2.37', '3.01', '3.92', '3.06', '2.26', '2.75', '3.42']
reproduce_theis_2016_competitors.ipynb 12 ['0.201', '0.27', '0.38']
reproduce_theis_2016_competitors.ipynb 18 ['0.054', '0.077', '0.096', '0.120']
reproduce_theis_2016_competitors.ipynb 31 ['0.439']
reproduce_theis_2016_competitors.ipynb 35 ['5.7', '111.0', '117.6']
reproduce_theis_2016_generalization.ipynb 8 ['2.91', '2.33', '2.30', '3.51', '0.021', '0.17', '9.9', '0.029', '2.55', '2.84']
fig7de (dataset 5, n = 9 traces of 4 cells), PP13 read as PP13:
  corr: YF06 0.376, SI08 0.318, STM 0.316, VP10 0.191, PP13 0.175, raw 0.166 | 2 SEM 0.024 | above the STM: SI08 (one-sided Wilcoxon p = 0.21), YF06 (one-sided Wilcoxon p = 0.002) -> no competitor significantly above the STM: False
  ig: YF06 2.838, STM 2.527, SI08 2.167, VP10 0.724, PP13 0.684, raw 0.578 | 2 SEM 0.431 | above the STM: YF06 (one-sided Wilcoxon p = 0.002) -> no competitor significantly above the STM: False
  auc: YF06 0.782, STM 0.769, SI08 0.708, PP13 0.629, raw 0.624, VP10 0.615 | 2 SEM 0.017 | above the STM: YF06 (one-sided Wilcoxon p = 0.002) (reported, not judged)

fig7de (dataset 5, n = 9 traces of 4 cells), PP13 read as PP13-AR1:
  corr: YF06 0.376, SI08 0.318, STM 0.316, VP10 0.191, PP13-AR1 0.186, raw 0.166 | 2 SEM 0.024 | above the STM: SI08 (one-sided Wilcoxon p = 0.21), YF06 (one-sided Wilcoxon p = 0.002) -> no competitor significantly above the STM: False
  ig: YF06 2.838, STM 2.527, SI08 2.167, VP10 0.724, PP13-AR1 0.713, raw 0.578 | 2 SEM 0.429 | above the STM: YF06 (one-sided Wilcoxon p = 0.002) -> no competitor significantly above the STM: False
  auc: YF06 0.782, STM 0.769, SI08 0.708, PP13-AR1 0.636, raw 0.624, VP1
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import nbformat
def show(f,cells):
    nb=nbformat.read("executed/theis-2016/"+f,4)
    for i in cells:
        c=nb.cells[i]; print("=====",f,i,c.cell_type)
        if c.cell_type=="markdown": print(c.source)
        else:
            for o in c.get("outputs",[]): print((o.get("text") or str(o.get("data",{}).get("text/plain","")))[-3000:])
show("reproduce_theis_2016.ipynb",[18,19,23,24])
show("reproduce_theis_2016_competitors.ipynb",[9,30,31,34,35])
EOF
```

```
===== reproduce_theis_2016.ipynb 18 code
corr ds1 (n=11): STM   0.499  LNP   0.359  diff  +0.140  2 SEM  0.051  one-sided Wilcoxon p = 0.0015
corr ds2 (n=21): STM   0.438  LNP   0.315  diff  +0.123  2 SEM  0.031  one-sided Wilcoxon p = 4.8e-07
corr ds3 (n=13): STM   0.428  LNP   0.351  diff  +0.077  2 SEM  0.031  one-sided Wilcoxon p = 0.004
corr ds4 (n= 6): STM   0.452  LNP   0.415  diff  +0.037  2 SEM  0.032  one-sided Wilcoxon p = 0.078
  ig ds1 (n=11): STM   3.182  LNP   2.520  diff  +0.662  2 SEM  0.214  one-sided Wilcoxon p = 0.00049
  ig ds2 (n=21): STM   2.372  LNP   1.505  diff  +0.867  2 SEM  0.352  one-sided Wilcoxon p = 0.00012
  ig ds3 (n=13): STM   3.007  LNP   1.585  diff  +1.422  2 SEM  0.254  one-sided Wilcoxon p = 0.00012
  ig ds4 (n= 6): STM   3.911  LNP   3.880  diff  +0.031  2 SEM  0.224  one-sided Wilcoxon p = 0.5
STM above LNP and p < 0.05 on all four datasets: correlation False | information gain False
ranges: per-trace correlation STM [0.17  0.643] ; raw-trace mean correlation per dataset [np.float64(0.154), np.float64(0.213), np.float64(0.183), np.float64(0.246)]

===== reproduce_theis_2016.ipynb 19 markdown
**Result: partially reproduced.** The STM is above the LNP on all four datasets in correlation (by
0.140, 0.124, 0.077, 0.038) and in information gain (by 0.66, 0.87, 1.42, 0.04 bits/s), and the
one-sided Wilcoxon test is significant on datasets 1 to 3 for both (p from 4.8e-07 to 0.004) but not
on dataset 4 (6 traces; correlation p = 0.078, information gain p = 0.5). The claim holds on three of
the four datasets.
===== reproduce_theis_2016.ipynb 23 code
bin ms       10     20     30     40     50    100    150    200    250    300    400    500
[... 73 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import nbformat,re
def show(f,cells):
    nb=nbformat.read("executed/theis-2016/"+f,4)
    for i in cells:
        c=nb.cells[i]; print("=====",f,i,c.cell_type)
        if c.cell_type=="markdown": print(c.source)
        else:
            for o in c.get("outputs",[]): print((o.get("text") or str(o.get("data",{}).get("text/plain","")))[-2500:])
show("reproduce_theis_2016.ipynb",[22])
nb=nbformat.read("executed/theis-2016/reproduce_theis_2016_competitors.ipynb",4)
for i,c in enumerate(nb.cells):
    if c.cell_type=="markdown" and re.search(r"\d+%",c.source): print("PCT",i,re.findall(r"[\d.]+%",c.source))
show("reproduce_theis_2016_competitors.ipynb",[24,25,26,27,28,29])
EOF
```

```
===== reproduce_theis_2016.ipynb 22 code
2.278   2.239
  ds2 r7  c7  |   4.683   3.808   4.713   5.129
  ds2 r8  c8  |   2.895   1.427   2.774   2.651
  ds2 r9  c9  |   2.847   1.890   2.964   2.967
  ds2 r10 c10 |   2.306   1.576   2.398   2.374
  ds2 r11 c11 |   1.671   1.026   1.691   1.709
  ds2 r12 c12 |   2.391   1.631   2.408   2.334
  ds2 r13 c13 |   1.266   0.737   1.303   1.284
  ds2 r14 c14 |   1.661   1.140   1.658   1.674
  ds2 r15 c15 |   2.232   1.184   2.251   2.285
  ds2 r16 c16 |   2.226   1.481   2.241   2.228
  ds2 r17 c17 |   5.211   2.575   5.294   5.021
  ds2 r18 c18 |   0.510   0.202   0.508   0.359
  ds2 r19 c19 |   1.175   0.597   1.260   1.224
  ds2 r20 c20 |   1.372   0.910   1.350   1.349
  ds3 r0  c2  |   1.593   0.999   1.545   1.540
  ds3 r1  c2  |   4.077   2.344   4.144   4.103
  ds3 r2  c3  |   3.056   1.035   2.935   2.892
  ds3 r3  c3  |   2.492   1.125   2.670   2.652
[... 89 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/chk.py <<'EOF'
import nbformat,re,glob,sys
num=r"\d+\.\d+(?:e-\d+)?"
for f in sorted(glob.glob("executed/theis-2016/*.ipynb")):
    nb=nbformat.read(f,4)
    out=" ".join((o.get("text") or str(o.get("data",{}).get("text/plain",""))) for c in nb.cells if c.cell_type=="code" for o in c.get("outputs",[]))
    outn=set(re.findall(num,out))
    def ok(n):
        if n in outn: return True
        d=len(n.split(".")[1].split("e")[0])
        if "e" in n: return any(o.startswith(n.split("e")[0]) and o.endswith(n[n.index("e"):]) for o in outn)
        return any(("%.*f"%(d,float(o)))==n for o in outn if "e" not in o and len(o.split(".")[1])>d)
    for i,c in enumerate(nb.cells):
        if c.cell_type!="markdown" or i==0: continue
        miss=[n for n in dict.fromkeys(re.findall(num,c.source)) if not ok(n)]
        if miss: print(f.split("/")[-1],i,miss)
EOF
python $TMPDIR/chk.py
```

```
reproduce_theis_2016.ipynb 19 ['0.124', '0.038']
reproduce_theis_2016.ipynb 24 ['0.013', '0.047', '0.034', '0.016']
reproduce_theis_2016_checks.ipynb 9 ['0.0185', '0.4418', '0.0119', '0.0262', '0.4321', '0.0133']
reproduce_theis_2016_competitors.ipynb 9 ['0.439', '3.92']
reproduce_theis_2016_competitors.ipynb 12 ['0.201']
reproduce_theis_2016_competitors.ipynb 18 ['0.077']
reproduce_theis_2016_competitors.ipynb 31 ['0.439']
reproduce_theis_2016_generalization.ipynb 8 ['0.021', '9.9e-05', '0.029']
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import nbformat
nb=nbformat.read("executed/theis-2016/reproduce_theis_2016.ipynb",4)
for i in (20,21,22):
    c=nb.cells[i]
    if c.cell_type!="code": continue
    t="".join((o.get("text") or "") for o in c.get("outputs",[]))
    print("=====",i); print("\n".join(l for l in t.splitlines() if not l.strip().startswith("ds")))
EOF
```

```
===== 21
nn10: 46 folds, 1211 s so far
nn5: 46 folds, 1992 s so far

nn10: ML-NN against STM (test of ML-NN above STM)
  corr ds1: NN   0.501  STM   0.499  diff  +0.003  2 SEM  0.042  p(NN > STM) = 0.16
  corr ds2: NN   0.442  STM   0.438  diff  +0.004  2 SEM  0.025  p(NN > STM) = 0.064
  corr ds3: NN   0.433  STM   0.428  diff  +0.005  2 SEM  0.027  p(NN > STM) = 0.04
  corr ds4: NN   0.450  STM   0.452  diff  -0.001  2 SEM  0.026  p(NN > STM) = 0.78
    ig ds1: NN   3.251  STM   3.182  diff  +0.068  2 SEM  0.201  p(NN > STM) = 0.26
    ig ds2: NN   2.416  STM   2.372  diff  +0.043  2 SEM  0.298  p(NN > STM) = 0.019
    ig ds3: NN   3.102  STM   3.007  diff  +0.095  2 SEM  0.235  p(NN > STM) = 0.12
    ig ds4: NN   3.954  STM   3.911  diff  +0.043  2 SEM  0.188  p(NN > STM) = 0.58

nn5: ML-NN against STM (test of ML-NN above STM)
  corr ds1: NN   0.503  STM   0.499  diff  +0.005  2 SEM  0.041  p(NN > STM) = 0.012
  corr ds2: NN   0.447  STM   0.438  diff  +0.008  2 SEM  0.026  p(NN > STM) = 0.12
  corr ds3: NN   0.433  STM   0.428  diff  +0.005  2 SEM  0.027  p(NN > STM) = 0.073
  corr ds4: NN   0.464  STM   0.452  diff  +0.012  2 SEM  0.026  p(NN > STM) = 0.031
    ig ds1: NN   3.244  STM   3.182  diff  +0.062  2 SEM  0.186  p(NN > STM) = 0.0034
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; python - <<'EOF'
import nbformat
def edit(f, i, pairs):
    for path in ("entries/theis-2016/"+f, "executed/theis-2016/"+f):
        nb=nbformat.read(path,4); s=nb.cells[i].source
        for a,b in pairs:
            assert s.count(a)==1,(path,i,a); s=s.replace(a,b)
        nb.cells[i].source=s; nbformat.write(nb,path)
M="reproduce_theis_2016.ipynb"; C="reproduce_theis_2016_competitors.ipynb"; G="reproduce_theis_2016_generalization.ipynb"; K="reproduce_theis_2016_checks.ipynb"
edit(M,19,[("0.140, 0.124, 0.077, 0.038","0.140, 0.123, 0.077, 0.037")])
edit(M,24,[("by at most 0.013 in correlation and 0.10 bits/s","by at most 0.012 in correlation and 0.11 bits/s"),
("""(10-5 network: correlation on dataset
3, p = 0.047, information gain on dataset 2, p = 0.012; 5-3 network: correlation on datasets 1 and 4,
p = 0.034 and 0.016, information gain on dataset 1, p = 0.0034)""","""(10-5 network: correlation on dataset
3, p = 0.04, information gain on dataset 2, p = 0.019; 5-3 network: correlation on datasets 1 and 4,
p = 0.012 and 0.031, information gain on dataset 1, p = 0.0034)"""),
("""10-5
correlation on one (dataset 3, +0.005 against 2 SEM 0.004), 10-5 information gain on three (datasets 1
to 3), 5-3 correlation and information gain on two each (datasets 1 and 4).""","""10-5
correlation on two (datasets 2 and 3, +0.004 and +0.005 against 2 SEM 0.004), 10-5 information gain on
three (datasets 1 to 3), 5-3 correlation on three (datasets 1, 3 and 4) and 5-3 information gain on two
(datasets 1 and 4).""")])
edit(K,9,[("span 0.0185 (0.4418 to 0.4603) against 2 SEM of 0.0119","span 0.0186 (0.4417 to 0.4603) against 2 SEM of 0.0120"),
("p = 0.0312, at K = 2, M = 2","p = 0.0156, at K = 2, M = 2"),
("""span 0.0262 (0.4058 to 0.4321) against 2 SEM of
0.0099, and two pairs, K = 4, M = 3 and K = 4, M = 4, are above K = 3, M = 2 (smallest p = 0.0133,
at K = 4, M = 3). With two-sided tests no pair remains on dataset 4 and one on dataset 3 (K = 4,
M = 3);""","""span 0.0255 (0.4058 to 0.4314) against 2 SEM of
0.0099, and one pair, K = 4, M = 3, is above K = 3, M = 2 (p = 0.0164). With two-sided tests one pair
remains on each dataset (K = 2, M = 2 on dataset 4; K = 4, M = 3 on dataset 3);"""),
("""notebook estimates their time from its own STM fold times (cell `claim:fig5a-training-set-saturation`).
The 16 grid models are independent and could be split across notebooks, so leaving the two datasets
out is a choice, not a limit of the computation""","""notebook estimates their time from its own STM fold times (cell `claim:fig5a-training-set-saturation`):
dataset 1 fits within the 60-minute notebook limit, dataset 2 does not, and the 16 grid models are
independent and could be split across notebooks, so leaving the two datasets out is a choice, not a
limit of the computation""")])
edit(C,9,[("(0.499, 0.439, 0.452;","(0.499, 0.438, 0.452;"),("(3.18, 2.37, 3.01, 3.92 bits/s","(3.18, 2.37, 3.01, 3.91 bits/s"),
("p = 0.042, 0.015, 0.34, 0.28","p = 0.042, 0.016, 0.34, 0.28")])
edit(C,12,[("0.178 [0.133, 0.201] over SI08 and 0.248 [0.215, 0.263] over PP13\n(0.212 [0.163, 0.240] for the AR(1) reading)",
"0.179 [0.133, 0.198] over SI08 and 0.248 [0.214, 0.263] over PP13\n(0.211 [0.164, 0.240] for the AR(1) reading)")])
edit(C,18,[("""+0.061 [0.054, 0.077] against SI08 and +0.145
[0.128, 0.166] against PP13 (+0.108 [0.096, 0.120] for AR(1))""","""+0.0614 [0.0541, 0.0764] against SI08 and
+0.1437 [0.1274, 0.1665] against PP13 (+0.1075 [0.0958, 0.1204] for AR(1))""")])
edit(C,19,[("(0.178 and 0.248)","(0.179 and 0.248)"),("+0.061 and +0.145 where","+0.061 and +0.144 where")])
edit(C,27,[("over 81% of it","over 80% of it")])
edit(C,31,[("0.499 (STM), 0.439 (STM)","0.499 (STM), 0.438 (STM)"),("range from 0.171 to 0.643","range from 0.170 to 0.643")])
edit(C,35,[("is 0.173 to 0.178, always","is 0.172 to 0.179, always"),("is 5.7 to 6.8\npercent","is 5.7 to 6.7\npercent")])
edit(C,36,[("relative information gain 81% of the range","relative information gain 80% of the range")])
edit(G,8,[("""correlation (0.426, 0.426, 0.387, 0.379) and information gain (2.91, 2.33, 2.30, 3.51 bits/s)""",
"""correlation (0.425, 0.427, 0.387, 0.379) and information gain (2.91, 2.33, 2.30, 3.52 bits/s)"""),
("""p = 0.021, 2.4e-06, 0.17 and 0.047 in correlation and 0.034, 9.9e-05,
0.029 and 0.11 in information gain""","""p = 0.027, 2.4e-06, 0.19 and 0.047 in correlation and 0.034, 5.2e-05,
0.034 and 0.11 in information gain"""),
("""is below YF06 in correlation
(0.318 against 0.376) and in information gain (2.55 against 2.84 bits/s), and YF06 is above it by the
one-sided Wilcoxon test (p = 0.002 for both), which""","""is below YF06 in correlation
(0.316 against 0.376) and in information gain (2.53 against 2.84 bits/s), and YF06 is above it by the
one-sided Wilcoxon test (p = 0.002 for both), which"""),
])
EOF
python - <<'EOF'
import nbformat
nb=nbformat.read("entries/theis-2016/reproduce_theis_2016_generalization.ipynb",4); print(nb.cells[8].source)
nb=nbformat.read("entries/theis-2016/reproduce_theis_2016_competitors.ipynb",4); print(nb.cells[19].source); print(nb.cells[15].source)
EOF
```

```
Mon Dec 14 10:04:27 UTC 2026
**Result: fig6-generalization reproduced; fig7de-awake-generalization not reproduced.** Both
outcomes rest on reading (b) of open detail 4 and on the substitutes of `competitors.py`. Trained on the other three datasets, the STM has the highest mean
correlation (0.425, 0.427, 0.387, 0.379) and information gain (2.91, 2.33, 2.30, 3.52 bits/s) on each
of datasets 1 to 4, dataset 3 among them, under both PP13 readings. The one-sided Wilcoxon test
against the next best gives p = 0.027, 2.4e-06, 0.19 and 0.047 in correlation and 0.034, 5.2e-05,
0.034 and 0.11 in information gain, so the lead is not significant on dataset 3 in correlation or on
dataset 4 in information gain; the criterion judges the means. On the awake dataset 5 (9 traces of 4
cells here, 15 of 6 in the paper) the STM trained on datasets 1 to 4 is below YF06 in correlation
(0.316 against 0.376) and in information gain (2.53 against 2.84 bits/s), and YF06 is above it by the
one-sided Wilcoxon test (p = 0.002 for both), which the criterion counts as not reproduced. In AUC
the STM is highest on datasets 1 to 4 and below YF06 on dataset 5 (0.769 against 0.782). YF06 is the
rebuilt substitute, with its setting chosen on datasets 1 to 4; VP09 and OD13 are not run.
### The claims that measure SI08 and PP13

stm-correlation-improvement, stm-information-improvement and figs1-auc-similar compare the STM with
SI08 and PP13 alone, and neither was published with the paper (finding 4 asks the authors for them).
The substitutes run here are far weaker than the paper's: their mean correlations (cell
`claim:fig2a-stm-best-correlation`) are 0.268 to 0.381 for SI08 and 0.142 to 0.257 for PP13 (0.246 to
0.278 for its AR(1) reading), against the STM's 0.428 to 0.499, so the median per-trace improvement
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import nbformat
def edit(f, i, pairs):
    for path in ("entries/theis-2016/"+f, "executed/theis-2016/"+f):
        nb=nbformat.read(path,4); s=nb.cells[i].source
        for a,b in pairs:
            assert s.count(a)==1,(path,i,a); s=s.replace(a,b)
        nb.cells[i].source=s; nbformat.write(nb,path)
C="reproduce_theis_2016_competitors.ipynb"; G="reproduce_theis_2016_generalization.ipynb"
edit(C,19,[("""competitors; here they rank fourth and fifth of five on every dataset.""","""competitors; here, in mean correlation, they rank fourth and fifth of the five algorithms over the
pooled traces (cell `claim:discussion-correlation-ceiling`), and PP13 is last on every dataset.""")])
edit(G,8,[("""which the criterion counts as not reproduced.""","""which the criterion counts as not reproduced. SI08 is also slightly above the STM in correlation
(0.318), not significantly (p = 0.21).""")])
EOF
python $TMPDIR/chk.py; python - <<'EOF'
import nbformat
nb=nbformat.read("executed/theis-2016/reproduce_theis_2016_competitors.ipynb",4)
print([c.metadata.get("tags") for c in nb.cells if c.cell_type=="code"][-6:])
EOF
```

```
[['claim:fig3-vp10-fine-bins'], ['claim:fig5cd-firing-rate-independence'], ['claim:discussion-correlation-ceiling'], ['claim:supervised-among-best'], None, None]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import nbformat
for path in ("entries/theis-2016/","executed/theis-2016/"):
    p=path+"reproduce_theis_2016_competitors.ipynb"; nb=nbformat.read(p,4); s=nb.cells[19].source
    a="pooled traces (cell `claim:discussion-correlation-ceiling`)"; assert s.count(a)==1
    nb.cells[19].source=s.replace(a,"pooled traces (cell `claim:supervised-among-best`)"); nbformat.write(nb,p)
EOF
date -u
```

```
Mon Dec 14 10:04:40 UTC 2026
```

**Agent**

Notebooks now match their outputs. Next, the record's notes.

**Agent calls Bash**

```bash
cd  sed -n 30,100p attempts/theis-2016-01.yaml; sed -n 150,275p attempts/theis-2016-01.yaml
```

```
outcomes:
- claim: table1-datasets
  outcome: not_reproduced
  notebook: reproduce_theis_2016.ipynb
  output: claim:table1-datasets
  measured:
  - 60
  - 50
  - 11
  - 13743
  - 1.85
  - 21
  - 15856
  - 1.82
  - 13
  - 8
  - 16427
  - 2.61
  - 6
  - 8486
[... 177 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
f="attempts/theis-2016-01.yaml"; s=open(f).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
rep("dataset 2 STM 0.439, YF06 0.349","dataset 2 STM 0.438, YF06 0.349")
rep("3.18, 2.37, 3.01 and 3.92 bits/s","3.18, 2.37, 3.01 and 3.91 bits/s")
rep("p = 0.042, 0.015, 0.34, 0.28","p = 0.042, 0.016, 0.34, 0.28")
rep("""claim:fig2a-stm-best-correlation). The paper calls SI08 and PP13 the STM''s two closest competitors; here they
    rank fourth and fifth of five on every dataset.""","""claim:fig2a-stm-best-correlation). The paper calls SI08 and PP13 the STM''s two closest competitors; here they
    rank fourth and fifth of the five algorithms in mean correlation over the pooled traces, and PP13 is last on
    every dataset.""")
rep("""Median per-trace STM minus competitor over the 51 pooled traces: 0.178 [0.133, 0.201] over SI08 and 0.248
    [0.215, 0.263] over PP13 (AR(1) reading 0.212 [0.163, 0.240])""","""Median per-trace STM minus competitor over the 51 pooled traces: 0.179 [0.133, 0.198] over SI08 and 0.248
    [0.214, 0.263] over PP13 (AR(1) reading 0.211 [0.164, 0.240])""")
rep("Under the claim''s seed and four more for SI08 the median over SI08 is 0.173 to 0.178.","Under the claim''s seed and four more for SI08 the median over SI08 is 0.172 to 0.179.")
rep("  - 0.178\n  - 0.248\n","  - 0.179\n  - 0.248\n")
rep("(reading a, [4.4, 11.0])","(reading a, [4.4, 10.9])")
rep("reading (a) gives 5.7 to\n    6.8 points","reading (a) gives 5.7 to\n    6.7 points")
rep("""Median AUC difference STM minus SI08 +0.061 [0.054, 0.077] and STM minus PP13 +0.145 [0.128, 0.166] (AR(1)
    +0.108 [0.096, 0.120])""","""Median AUC difference STM minus SI08 +0.0614 [0.0541, 0.0764] and STM minus PP13 +0.1437 [0.1274, 0.1665]
    (AR(1) +0.1075 [0.0958, 0.1204])""")
rep("  - 0.061\n  - 0.145\n","  - 0.061\n  - 0.144\n")
rep("""+0.004 to +0.013 (5-3) in correlation, and +0.03 to +0.10 bits/s""","""+0.005 to +0.012 (5-3) in correlation, and +0.03 to +0.11 bits/s""")
rep("""(10-5, correlation dataset 3 p = 0.047 and information gain dataset 2 p = 0.012; 5-3, correlation
    datasets 1 and 4 p = 0.034 and 0.016, information gain dataset 1 p = 0.0034)""","""(10-5, correlation dataset 3 p = 0.04 and information gain dataset 2 p = 0.019; 5-3, correlation
    datasets 1 and 4 p = 0.012 and 0.031, information gain dataset 1 p = 0.0034)""")
rep("""reading (b) fails on one dataset for 10-5 correlation (dataset 3, +0.005 against
    0.004), three for 10-5 information gain and two each for 5-3 correlation and information gain,""","""reading (b) fails on two datasets for 10-5 correlation (datasets 2 and 3, +0.004 and
    +0.005 against 0.004), three for 10-5 information gain, three for 5-3 correlation and two for 5-3 information
    gain,""")
rep("by 0.140, 0.124, 0.077 and 0.038 in correlation","by 0.140, 0.123, 0.077 and 0.037 in correlation")
# k-m
rep("""16 means span 0.0185 (0.4418 to 0.4603) against 2 SEM 0.0119; K = 1, M = 2 and K = 2, M = 2 differ from K = 3,
    M = 2 by the one-sided test (smallest p = 0.0312, at K = 2, M = 2). Dataset 3: span 0.0262 (0.4058 to 0.4321)
    against 2 SEM 0.0099; K = 4, M = 3 (p = 0.0133) and K = 4, M = 4 differ. With two-sided tests no pair remains on
    dataset 4 and one on dataset 3 (K = 4, M = 3), and with a Bonferroni correction over 15 pairs none. Datasets 1
    and 2, either of which could satisfy the claim, were not run. The main notebook estimates them at about 66 and
    129 minutes with 4 workers from this run''s STM fold times (its estimate for dataset 3, 26 minutes, matched the
    1425 s of the actual run). Both exceed the 60-minute notebook limit, but the 16 grid models are independent and
    could be split across notebooks, so leaving them out was a choice""","""16 means span 0.0186 (0.4417 to 0.4603) against 2 SEM 0.0120; K = 1, M = 2 and K = 2, M = 2 differ from K = 3,
    M = 2 by the one-sided test (smallest p = 0.0156, at K = 2, M = 2). Dataset 3: span 0.0255 (0.4058 to 0.4314)
    against 2 SEM 0.0099; K = 4, M = 3 differs (p = 0.0164). With two-sided tests one pair remains on each dataset
    (K = 2, M = 2 on dataset 4; K = 4, M = 3 on dataset 3), and with a Bonferroni correction over 15 pairs none. The
    grid''s third decimals move between runs (the fits are not bit-identical); the round-3 verifier read a run in
    which dataset 4 gave p = 0.0312 and dataset 3 two pairs. Datasets 1 and 2, either of which could satisfy the
    claim, were not run. The main notebook estimates them at about 56 and 109 minutes with 4 workers from this
    run''s STM fold times (66 and 129 in the run the round-3 verifier read; the dataset 3 estimate, 21 minutes,
    matched the 1176 s of the actual run). Dataset 1 fits the 60-minute notebook limit, dataset 2 does not, and the
    16 grid models are independent and could be split across notebooks, so leaving them out was a choice""")
rep("""450, 444, 131 and 19 minutes with 4 workers on
    datasets 1 to 4 (about 17.4 h; about 4.4 h with one start in place of four).""","""384, 373, 103 and 13 minutes with 4 workers on
    datasets 1 to 4 (about 14.6 h; about 3.6 h with one start in place of four).""")
rep("relative information gain over 81%,","relative information gain over 80%,")
# fig6 / fig7de
rep("""the STM has the highest mean correlation (0.426, 0.426, 0.387, 0.379) and information gain
    (2.91, 2.33, 2.30, 3.51 bits/s) on each of datasets 1 to 4, under both PP13 readings. One-sided Wilcoxon against
    the next best, p = 0.021, 2.4e-06, 0.17, 0.047 (correlation) and 0.034, 9.9e-05, 0.029, 0.11 (information gain);""",
"""the STM has the highest mean correlation (0.425, 0.427, 0.387, 0.379) and information gain
    (2.91, 2.33, 2.30, 3.52 bits/s) on each of datasets 1 to 4, under both PP13 readings. One-sided Wilcoxon against
    the next best, p = 0.027, 2.4e-06, 0.19, 0.047 (correlation) and 0.034, 5.2e-05, 0.034, 0.11 (information gain);""")
rep("""in correlation (0.318 against 0.376) and information gain (2.55 against 2.84 bits/s), and YF06 is above it by the one-sided Wilcoxon test, p = 0.002 for both (YF06 is above the STM on all 9 traces in
    both measures, the smallest p possible at n = 9); no other competitor is above the STM.""".replace("YF06 is above it by the one-sided","YF06 is above it by the one-sided"),"XX")
open(f,"w").write(s)
EOF
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 61, in <module>
  File "<stdin>", line 4, in rep
AssertionError: ('in correlation (0.318 against 0.376) and information gain (2.55 against 2.84 bits/s), and YF06 is above it by the one-sided Wilcoxon test, p = 0.002 for both (YF06 is above the STM on all 9 traces in\n    both measures, the smallest p possible at n = 9); no other competitor is above the STM.', 0)
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import nbformat
nb=nbformat.read("executed/theis-2016/reproduce_theis_2016_generalization.ipynb",4)
t="".join(o.get("text","") for o in nb.cells[6].outputs)
for l in t.splitlines():
    if "ds5" in l or "corr:" in l or "ig:" in l or l.startswith("per"): print(l)
EOF
```

```
per trace, STM trained on the other datasets (rows: dataset, recording, cell)
corr:      STM     SI08     PP13     VP10     YF06 PP13-AR1      raw
  ds5 r0  c0     0.199    0.220    0.080    0.074    0.242    0.082    0.063
  ds5 r1  c0     0.190    0.203    0.080    0.074    0.212    0.085    0.071
  ds5 r2  c2     0.572    0.420    0.389    0.406    0.577    0.418    0.458
  ds5 r3  c2     0.436    0.403    0.203    0.237    0.469    0.214    0.223
  ds5 r4  c3     0.389    0.382    0.239    0.297    0.490    0.252    0.212
  ds5 r5  c3     0.282    0.333    0.142    0.179    0.376    0.151    0.092
  ds5 r6  c3     0.367    0.386    0.226    0.236    0.436    0.237    0.198
  ds5 r7  c4     0.299    0.360    0.176    0.200    0.387    0.183    0.115
  ds5 r8  c4     0.110    0.153    0.042    0.017    0.198    0.051    0.060
ig:      STM     SI08     PP13     VP10     YF06 PP13-AR1      raw
  ds5 r0  c0     0.669    0.765    0.065    0.302    0.847    0.182   -0.045
  ds5 r1  c0     0.363    0.602    0.064    0.133    0.545    0.210   -0.036
  ds5 r2  c2     4.577    3.182    2.006    2.163    4.885    2.133    2.384
  ds5 r3  c2     3.597    2.673    0.735    0.808    3.859    0.791    0.925
  ds5 r4  c3     3.495    3.169    1.094    1.274    3.775    0.921    0.688
  ds5 r5  c3     2.667    2.322    0.418    0.610    3.113    0.442    0.096
  ds5 r6  c3     3.958    3.232    1.212    1.286    4.397    1.278    1.002
  ds5 r7  c4     3.657    3.391    0.838    1.115    4.273    0.923    0.233
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
f="attempts/theis-2016-01.yaml"; s=open(f).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
rep("dataset 2 STM 0.439, YF06 0.349","dataset 2 STM 0.438, YF06 0.349")
rep("3.18, 2.37, 3.01 and 3.92 bits/s","3.18, 2.37, 3.01 and 3.91 bits/s")
rep("p = 0.042, 0.015, 0.34, 0.28","p = 0.042, 0.016, 0.34, 0.28")
rep("""claim:fig2a-stm-best-correlation). The paper calls SI08 and PP13 the STM''s two closest competitors; here they
    rank fourth and fifth of five on every dataset.""","""claim:fig2a-stm-best-correlation). The paper calls SI08 and PP13 the STM''s two closest competitors; here they
    rank fourth and fifth of the five algorithms in mean correlation over the pooled traces, and PP13 is last on
    every dataset.""")
rep("""Median per-trace STM minus competitor over the 51 pooled traces: 0.178 [0.133, 0.201] over SI08 and 0.248
    [0.215, 0.263] over PP13 (AR(1) reading 0.212 [0.163, 0.240])""","""Median per-trace STM minus competitor over the 51 pooled traces: 0.179 [0.133, 0.198] over SI08 and 0.248
    [0.214, 0.263] over PP13 (AR(1) reading 0.211 [0.164, 0.240])""")
rep("Under the claim''s seed and four more for SI08 the median over SI08 is 0.173 to 0.178.","Under the claim''s seed and four more for SI08 the median over SI08 is 0.172 to 0.179.")
rep("  - 0.178\n  - 0.248\n","  - 0.179\n  - 0.248\n")
rep("(reading a, [4.4, 11.0])","(reading a, [4.4, 10.9])")
rep("reading (a) gives 5.7 to\n    6.8 points","reading (a) gives 5.7 to\n    6.7 points")
rep("""Median AUC difference STM minus SI08 +0.061 [0.054, 0.077] and STM minus PP13 +0.145 [0.128, 0.166] (AR(1)
    +0.108 [0.096, 0.120])""","""Median AUC difference STM minus SI08 +0.0614 [0.0541, 0.0764] and STM minus PP13 +0.1437 [0.1274, 0.1665]
    (AR(1) +0.1075 [0.0958, 0.1204])""")
rep("  - 0.061\n  - 0.145\n","  - 0.061\n  - 0.144\n")
rep("""+0.004 to +0.013 (5-3) in correlation, and +0.03 to +0.10 bits/s""","""+0.005 to +0.012 (5-3) in correlation, and +0.03 to +0.11 bits/s""")
rep("""(10-5, correlation dataset 3 p = 0.047 and information gain dataset 2 p = 0.012; 5-3, correlation
    datasets 1 and 4 p = 0.034 and 0.016, information gain dataset 1 p = 0.0034)""","""(10-5, correlation dataset 3 p = 0.04 and information gain dataset 2 p = 0.019; 5-3, correlation
    datasets 1 and 4 p = 0.012 and 0.031, information gain dataset 1 p = 0.0034)""")
rep("""reading (b) fails on one dataset for 10-5 correlation (dataset 3, +0.005 against
    0.004), three for 10-5 information gain and two each for 5-3 correlation and information gain,""","""reading (b) fails on two datasets for 10-5 correlation (datasets 2 and 3, +0.004 and
    +0.005 against 0.004), three for 10-5 information gain, three for 5-3 correlation and two for 5-3 information
    gain,""")
rep("by 0.140, 0.124, 0.077 and 0.038 in correlation","by 0.140, 0.123, 0.077 and 0.037 in correlation")
rep("""16 means span 0.0185 (0.4418 to 0.4603) against 2 SEM 0.0119; K = 1, M = 2 and K = 2, M = 2 differ from K = 3,
    M = 2 by the one-sided test (smallest p = 0.0312, at K = 2, M = 2). Dataset 3: span 0.0262 (0.4058 to 0.4321)
    against 2 SEM 0.0099; K = 4, M = 3 (p = 0.0133) and K = 4, M = 4 differ. With two-sided tests no pair remains on
    dataset 4 and one on dataset 3 (K = 4, M = 3), and with a Bonferroni correction over 15 pairs none. Datasets 1
    and 2, either of which could satisfy the claim, were not run. The main notebook estimates them at about 66 and
    129 minutes with 4 workers from this run''s STM fold times (its estimate for dataset 3, 26 minutes, matched the
    1425 s of the actual run). Both exceed the 60-minute notebook limit, but the 16 grid models are independent and
    could be split across notebooks, so leaving them out was a choice""","""16 means span 0.0186 (0.4417 to 0.4603) against 2 SEM 0.0120; K = 1, M = 2 and K = 2, M = 2 differ from K = 3,
    M = 2 by the one-sided test (smallest p = 0.0156, at K = 2, M = 2). Dataset 3: span 0.0255 (0.4058 to 0.4314)
    against 2 SEM 0.0099; K = 4, M = 3 differs (p = 0.0164). With two-sided tests one pair remains on each dataset
    (K = 2, M = 2 on dataset 4; K = 4, M = 3 on dataset 3), and with a Bonferroni correction over 15 pairs none. The
    grid''s third decimals move between runs (the fits are not bit-identical); the round-3 verifier read a run in
    which dataset 4 gave p = 0.0312 and dataset 3 two pairs. Datasets 1 and 2, either of which could satisfy the
    claim, were not run. The main notebook estimates them at about 56 and 109 minutes with 4 workers from this
    run''s STM fold times (66 and 129 in the run the round-3 verifier read; the dataset 3 estimate, 21 minutes,
    matched the 1176 s of the actual run). Dataset 1 fits the 60-minute notebook limit, dataset 2 does not, and the
    16 grid models are independent and could be split across notebooks, so leaving them out was a choice""")
rep("""450, 444, 131 and 19 minutes with 4 workers on
    datasets 1 to 4 (about 17.4 h; about 4.4 h with one start in place of four).""","""384, 373, 103 and 13 minutes with 4 workers on
    datasets 1 to 4 (about 14.6 h; about 3.6 h with one start in place of four).""")
rep("relative information gain over 81%,","relative information gain over 80%,")
rep("""the STM has the highest mean correlation (0.426, 0.426, 0.387, 0.379) and information gain
    (2.91, 2.33, 2.30, 3.51 bits/s) on each of datasets 1 to 4, under both PP13 readings. One-sided Wilcoxon against
    the next best, p = 0.021, 2.4e-06, 0.17, 0.047 (correlation) and 0.034, 9.9e-05, 0.029, 0.11 (information gain);""",
"""the STM has the highest mean correlation (0.425, 0.427, 0.387, 0.379) and information gain
    (2.91, 2.33, 2.30, 3.52 bits/s) on each of datasets 1 to 4, under both PP13 readings. One-sided Wilcoxon against
    the next best, p = 0.027, 2.4e-06, 0.19, 0.047 (correlation) and 0.034, 5.2e-05, 0.034, 0.11 (information gain);""")
open(f,"w").write(s)
EOF
grep -n "0.318 against" attempts/theis-2016-01.yaml
```

```
329:    of 6 in the paper) in correlation (0.318 against 0.376) and information gain (2.55 against 2.84 bits/s), and
```

**Agent calls Bash**

```bash
cd  sed -n 322,340p attempts/theis-2016-01.yaml
```

```
outcome: not_reproduced
  notebook: reproduce_theis_2016_generalization.ipynb
  output: claim:fig7de-awake-generalization
  assumed: true
  notes: 'Blocked as too large in the first revision (see fig6-generalization); run in
    reproduce_theis_2016_generalization.ipynb and changed from blocked to not reproduced after verification round 3.
    Trained on all 51 traces of datasets 1 to 4, the STM is below YF06 on dataset 5 (9 traces of 4 cells here, 15
    of 6 in the paper) in correlation (0.318 against 0.376) and information gain (2.55 against 2.84 bits/s), and
    YF06 is above it by the one-sided Wilcoxon test, p = 0.002 for both (YF06 is above the STM on all 9 traces in
    both measures, the smallest p possible at n = 9); no other competitor is above the STM. In AUC YF06 is also
    higher (0.782 against 0.769). YF06 is the rebuilt substitute, its setting chosen on datasets 1 to 4, not on
    dataset 5.'
  deviations:
  - As fig6-generalization; YF06 is rebuilt from the paper's Methods, and dataset 5 holds 9 traces of 4 cells
    against the paper's 15 of 6.
- claim: fig7f-motion-no-impairment
  outcome: blocked
  blocked_by: data_missing
  notes: The files of dataset 5 hold calcium, spikes, spike times, fps and cell_num only (sanity cell), with no
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
f="attempts/theis-2016-01.yaml"; s=open(f).read()
a="""in correlation (0.318 against 0.376) and information gain (2.55 against 2.84 bits/s), and
    YF06 is above it by the one-sided Wilcoxon test, p = 0.002 for both (YF06 is above the STM on all 9 traces in
    both measures, the smallest p possible at n = 9); no other competitor is above the STM."""
b="""in correlation (0.316 against 0.376) and information gain (2.53 against 2.84 bits/s), and
    YF06 is above it by the one-sided Wilcoxon test, p = 0.002 for both (YF06 is above the STM on all 9 traces in
    both measures, the smallest p possible at n = 9). SI08 is slightly above the STM in correlation (0.318 against
    0.316, p = 0.21), the run the round-3 verifier read had the STM at 0.318; no other competitor is above it."""
assert s.count(a)==1; s=s.replace(a,b)
open(f,"w").write(s)
EOF
grep -n "0.426\|2.55\b\|0.318\|0.178\|0.145\|81%\|3.92\|0.439" attempts/theis-2016-01.yaml
```

```
203:    VP10 0.178, 0.173, 0.175, nearer YF06 0.225, 0.205, 0.258 than the STM 0.298, 0.259, 0.324). On dataset 3 VP10
331:    both measures, the smallest p possible at n = 9). SI08 is slightly above the STM in correlation (0.318 against
332:    0.316, p = 0.21), the run the round-3 verifier read had the STM at 0.318; no other competitor is above it. In AUC YF06 is also
352:  notes: 'Best mean correlation per dataset among the five algorithms run: 0.499 (STM), 0.439 (STM), 0.432 (YF06),
464:    response: 'Built both (see fig2a). Now not reproduced: the medians (0.178, 0.248) are larger than the paper''s,
540:      81% in relative information gain.'
566:    reason: 'Depends on fig2a. The lower bound is testable: the STM''s dataset means 0.499, 0.439, 0.428 and 0.452
568:    response: 'Now reproduced: the best means are 0.499, 0.439, 0.432 and 0.452.'
622:      is 0.173 to 0.178, always outside the paper's interval.
700:    reason: Acceptable. Cell 25 prints 80% (not 81%) for relative information gain, and the criterion defines no partial
732:    reason: 'Yes (cell 28: 0.499, 0.439, 0.432, 0.452). VP09 and OD13 would not raise the best value; the assumption is
761:    reason: Competitors cell 11 gives medians of +0.178 [0.133, 0.201] over SI08 and +0.248 [0.215, 0.263] over PP13,
786:    reason: Competitors cell 17 gives a median AUC difference of +0.061 [0.054, 0.077] against SI08 and +0.145 [0.128,
811:      datasets, dataset 3 among them, under both PP13 readings. Correlation 0.426, 0.426, 0.387, 0.379; information
825:    reason: Generalization cell 7; YF06 beats the STM on dataset 5 in correlation (0.376 against 0.318) and information
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
f="attempts/theis-2016-01.yaml"; s=open(f).read()
def rep(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
rep("""(0.318 against
    0.316, p = 0.21), the run the round-3 verifier read had the STM at 0.318; no other competitor is above it.""","""(0.318 against
    0.316, p = 0.21; in the run the round-3 verifier read the STM was at 0.318); no other competitor is above it.""")
rep("0.499 (STM), 0.439 (STM), 0.432 (YF06),","0.499 (STM), 0.438 (STM), 0.432 (YF06),")
open(f,"w").write(s)
EOF
sed -n 350,360p attempts/theis-2016-01.yaml
```

```
- claim: discussion-correlation-ceiling
  outcome: reproduced
  notes: 'Best mean correlation per dataset among the five algorithms run: 0.499 (STM), 0.438 (STM), 0.432 (YF06),
    0.452 (STM), all in 0.36 to 0.66. The best algorithm''s per-trace correlations range from 0.171 to 0.643 (sd
    0.078 to 0.163 within a dataset). VP09 and OD13 not run; the paper found them the weakest, so they would not
    raise the best value.'
  notebook: reproduce_theis_2016_competitors.ipynb
  output: claim:discussion-correlation-ceiling
  assumed: true
  measured:
  - 0.432
```

**Agent calls Bash**

```bash
cd  sed -i 's/per-trace correlations range from 0.171 to 0.643 (sd/per-trace correlations range from 0.170 to 0.643 (sd/' attempts/theis-2016-01.yaml; python - <<'EOF'
import nbformat,re,glob,yaml
num=r"\d+\.\d+(?:e-\d+)?"
out=""
for f in glob.glob("executed/theis-2016/*.ipynb"):
    nb=nbformat.read(f,4)
    out+=" ".join((o.get("text") or str(o.get("data",{}).get("text/plain",""))) for c in nb.cells if c.cell_type=="code" for o in c.get("outputs",[]))
outn=set(re.findall(num,out))
def ok(n):
    if n in outn: return True
    d=len(n.split(".")[1].split("e")[0])
    if "e" in n: return any(o.startswith(n.split("e")[0]) and o.endswith(n[n.index("e"):]) for o in outn)
    return any(("%.*f"%(d,float(o)))==n for o in outn if "e" not in o and len(o.split(".")[1])>d)
a=yaml.safe_load(open("attempts/theis-2016-01.yaml"))
for o in a["outcomes"]:
    t=o.get("notes","")+" ".join(map(str,o.get("deviations",[])))
    miss=[n for n in dict.fromkeys(re.findall(num,t)) if not ok(n)]
    if miss: print(o["claim"],miss)
EOF
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
f="attempts/theis-2016-01.yaml"; s=open(f).read()
def rep(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
rep("""    response: Changed to blocked, methods_underspecified. The notes and the competitors notebook now say that the
      criterion read alone would give not reproduced and that the block is a judgement beyond it, with the paper's
      description of SI08 and PP13 as the STM's two closest competitors as the reason.""","""    response: Changed to blocked, methods_underspecified. The notes and the competitors notebook now say that the
      criterion read alone would give not reproduced and that the block is a judgement beyond it, with the paper's
      description of SI08 and PP13 as the STM's two closest competitors as the reason. One point is stated more
      narrowly than in the report. By dataset, SI08 is third in mean correlation on datasets 3 and 4 (above VP10;
      competitors cell 8), so the text says SI08 and PP13 rank fourth and fifth over the pooled traces (cell
      claim:supervised-among-best) and PP13 last on every dataset. The final run of this revision gives 0.179
      [0.133, 0.198] over SI08; the notes quote it.""")
rep("""    response: Changed to blocked, other. The notes and checks cell 9 now give this run's estimates (66 and 129 minutes,
      above the 60-minute limit, with the grid splittable across notebooks) and quote checks cell 8 as the verifier
      gives it. The estimates of fig5a-training-set-saturation are also brought to this run's figures.""","""    response: Changed to blocked, other. The final run of this revision moved the figures again (the fits are not
      bit-identical between runs). Main cell 26 now prints 56 minutes for dataset 1 and 109 for dataset 2, so dataset
      1 fits the 60-minute limit and dataset 2 does not; in both runs the grid could be split across notebooks. Checks
      cell 8 now prints dataset 4 span 0.0186 against 2 SEM 0.0120 with smallest p 0.0156 (two pairs, one remaining
      two-sided), and dataset 3 span 0.0255 against 2 SEM 0.0099 with one pair (p = 0.0164). The notes and checks
      cell 9 quote this run and say what the verifier's run gave. Neither reading holds on datasets 3 or 4 in any run.
      The estimates of fig5a-training-set-saturation are also brought to this run's figures.""")
rep("""      and the single seed. The notes give the thin margin on dataset 3 and the lead over SI08 on dataset 4.""","""      and the single seed. The notes give the thin margin on dataset 3 and the lead over SI08 on dataset 4. In the
      final run of this revision the correlations are 0.425, 0.427, 0.387 and 0.379 (dataset 3 p = 0.19) and the
      STM is still highest in both measures on all four datasets.""")
rep("""    response: Changed to not reproduced, marked assumed, with deviations as for fig6-generalization.""","""    response: Changed to not reproduced, marked assumed, with deviations as for fig6-generalization. In the final run
      of this revision the STM is at 0.316 in correlation and 2.53 bits/s, YF06 is still above it on all 9 traces
      (p = 0.002), and SI08 (0.318) is now slightly above it in correlation, not significantly (p = 0.21); the notes
      say so.""")
open(f,"w").write(s)
EOF
python tools/entry.py check entries/theis-2016 | tail -3; date -u
```

```
0 error(s)
Mon Dec 14 10:06:07 UTC 2026
```

**Agent calls Bash**

```bash
cd  cat $TMPDIR/results.json | python -c "import json,sys;[print(r['notebook'],r['ok'],r['seconds']) for r in json.load(sys.stdin)]"; python - <<'EOF'
import json, os, sys, time, yaml
from pathlib import Path
sys.path.insert(0, "tools"); import entry as E
entry_dir = Path("entries/theis-2016").resolve(); out = E.ROOT / "executed" / "theis-2016"
res = {r["notebook"]: r for r in json.loads((Path(os.environ["TMPDIR"]) / "results.json").read_text())}
ent = yaml.safe_load((entry_dir / "entry.yaml").read_text())
results = [res[n["path"]] for n in ent["notebooks"]]
assert all(r["ok"] for r in results)
(out / "result.json").write_text(json.dumps({"entry": ent["name"], "python": E.python_of(entry_dir), "results": results}, indent=1) + "\n")
(out / E.STAMP).write_text(json.dumps({"entry": ent["name"], "hash": E.entry_hash(entry_dir), "finished": round(time.time()),
    "results": [{"notebook": r["notebook"], "ok": True, "seconds": r["seconds"], "sha256": E.file_hash(out / r["notebook"])} for r in results]}, indent=1) + "\n")
EOF
python tools/entry.py all entries/theis-2016
```

```
reproduce_theis_2016.ipynb True 3459
reproduce_theis_2016_checks.ipynb True 1982
reproduce_theis_2016_competitors.ipynb True 2103
reproduce_theis_2016_generalization.ipynb True 700
0 error(s)
pass  reproduce_theis_2016.ipynb  (3459 s, reused)
pass  reproduce_theis_2016_checks.ipynb  (1982 s, reused)
pass  reproduce_theis_2016_competitors.ipynb  (2103 s, reused)
pass  reproduce_theis_2016_generalization.ipynb  (700 s, reused)
reused the executed copies of 2026-12-14 10:06 UTC: nothing the run reads has changed since (hash 389b4d810eb0). Nothing was executed and no environment was built; --fresh runs it again.
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import nbformat,glob
for f in sorted(glob.glob("entries/theis-2016/*.ipynb")):
    a=nbformat.read(f,4); b=nbformat.read(f.replace("entries","executed"),4)
    print(f.split("/")[-1], len(a.cells)==len(b.cells) and all(x.source==y.source for x,y in zip(a.cells,b.cells)))
EOF
git status --short | grep -v "^??"; git diff --stat
```

```
reproduce_theis_2016.ipynb True
reproduce_theis_2016_checks.ipynb True
reproduce_theis_2016_competitors.ipynb True
reproduce_theis_2016_generalization.ipynb True
 M attempts/theis-2016-01.yaml
 M entries/theis-2016/README.md
 M entries/theis-2016/reproduce_theis_2016.ipynb
 M entries/theis-2016/reproduce_theis_2016_checks.ipynb
 M entries/theis-2016/reproduce_theis_2016_competitors.ipynb
 M entries/theis-2016/reproduce_theis_2016_generalization.ipynb
 attempts/theis-2016-01.yaml                        | 281 +++++++++++++--------
 entries/theis-2016/README.md                       |  14 +-
 entries/theis-2016/reproduce_theis_2016.ipynb      |  17 +-
 .../theis-2016/reproduce_theis_2016_checks.ipynb   |  22 +-
 .../reproduce_theis_2016_competitors.ipynb         |  68 +++--
 .../reproduce_theis_2016_generalization.ipynb      |  20 +-
 6 files changed, 258 insertions(+), 164 deletions(-)
```

**Agent calls Bash**

```bash
cd  git diff | grep "^+" | grep -n "—\|rather" ; date -u
```

```
Mon Dec 14 10:06:25 UTC 2026
```

**Agent**

The verifier agreed with all six proposals, so all six outcomes have changed and no proposal is left standing. Round 3 is recorded under `verifications`, the record has no `proposed` fields left, and `python tools/entry.py all entries/theis-2016` reports 0 errors and four passing notebooks. I haven't committed anything.

**Outcomes changed**

| Claim | Before | Now |
|---|---|---|
| stm-correlation-improvement | not reproduced | blocked, methods_underspecified |
| stm-information-improvement | partially reproduced | blocked, methods_underspecified |
| figs1-auc-similar | not reproduced | blocked, methods_underspecified |
| stm-insensitive-k-m | blocked, too_large | blocked, other |
| fig6-generalization | blocked, too_large | reproduced (assumed: reading (b) of open detail 4) |
| fig7de-awake-generalization | blocked, too_large | not reproduced (assumed) |

For the two generalization claims I added `assumed: true` and deviations. For the three newly blocked claims I had to remove `assumed`, because the schema does not allow it on a blocked outcome. Their notes now say what the criterion alone would have given and that the block is a judgement beyond it, as the verifier put it.

**How the run was done.** The full run takes about 2.7 h, longer than one foreground command can last. A background run was killed by the sandbox as soon as the command that started it returned, the same problem as in round 2. So I ran the four notebooks one after another in the foreground, using the same command and environment as `tools/entry.py run`; all passed in 58, 33, 35 and 12 minutes. I then wrote the run stamp myself with the tool's own hash functions. The final `entry.py all` therefore checked the entry and reused these copies without executing anything; `--fresh` would run it all again in one go.

**Figures moved in this run.** The fits are not bit-identical between runs, so I brought every quoted number in the notebooks and the record to this run's outputs. After the run I edited the conclusion text in both the source notebooks and the executed copies, so the two match exactly. The verifier's report quotes the earlier run, so some of its figures differ from those now in the notebooks; my round-3 responses note where.
- **stm-insensitive-k-m:** the dataset 1 grid estimate is now 56 min, inside the 60-minute limit, and dataset 2 is 109 min. On the grid itself, dataset 4's smallest p is 0.0156 and dataset 3 has one significant pair. "Other" still holds either way.
- **fig7de-awake-generalization:** the STM is at 0.316, and SI08 (0.318) is now slightly above it in correlation but not significantly (p = 0.21). YF06 is still significantly above it.
- **Other claims:** small changes in fig2, fig4 and stm-correlation-improvement (0.179), and fig5cd is now at 80% (it said 81%). None changes an outcome.

**One point narrowed from the verifier's report.** The verifier wrote that SI08 and PP13 rank fourth and fifth on every dataset. In fact SI08 is third in correlation on datasets 3 and 4. The text now says they rank fourth and fifth over the pooled traces, with PP13 last on every dataset.

## End of run

52 turns, 145 minutes, $2.75 at API prices, result: success.
