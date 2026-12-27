# adams-2017 · author-revise-1 · run 47027147390

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/adams-2017/verifier-1-report.md; ls entries/adams-2017 entries/adams-2017/*; ls questions | head
```

**Agent calls Bash**

```bash
wc -l docs/protocol.md; grep -n "^#" docs/protocol.md
```

```
819 docs/protocol.md
1:# Protocol for an attempt
43:## Reader
45:### 1. Get the paper
59:### 2. Read the paper's code
69:### 3. Write the claims file
165:### 4. Data from outside the paper's own recordings
173:### 5. Check
186:### 6. Answer questions
199:## Author
215:### 1. Establish what can be tested
374:### 2. Check the data against its description
398:### 3. Write the entry
483:### 4. Lock, check and run
503:### 5. Record the attempt
639:### 6. Hand over for verification
677:## Repeat attempts
743:## Local and remote datasets
766:## Verifier
770:### Round 1: without the author's conclusions
[... 2 more lines not kept]
```

```
Thu Dec  3 03:25:59 UTC 2026
**Verifier report, round 1: Adams (2017) on PhysioNet tappy 1.0.0**

The claims file has 15 claims and the notebook tests all 15. My outcomes: 3 reproduced (2 of them only by the letter of a weak criterion, see B1), 11 not reproduced, 1 blocked.

### A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| table3-all-participants | reproduced | Cell 16: 217 participants, 162 PD, 55 non-PD; Mild 64, Medium 70, Severe 24. All are within tolerance (Mild 64 against 68 ± 6.8). |
| table3-analysis-subset | reproduced | Cell 18: 53 / 20 / 33, 26 M / 27 F, tremors 10, sidedness 7/8/5. This holds under O6 a and O6 b (after `clean`), with the stated assumption that an empty Impact field counts as Mild. Without that assumption "sided None" is 4 against 5 ± 0.5, which fails. |
| table7-fig6-group-a | not_reproduced | Cell 23: 0 of 192 combinations are within tolerance, for each of the 5 claim seeds and seeds 0–9 (cell 24). Best accuracy is 83–89% and best AUC 0.90–0.92, never with all four values ≥ 90. The honest out-of-sample scheme (O1 a) gives accuracy 50.9% and AUC 0.44. |
| fig7-group-a-probabilities | reproduced (criterion met, but the match is not evidence) | Cell 27: 4 of 384 readings have p < 0.01 and F = 91.67, all grouped by predicted class. df2 there is 33.4 against the paper's 12.224. Grouping by true status gives F ≤ 29 under schemes b and c (b fits pre-processing on all 53, c also scores the training rows) and F = 0.73, p = 0.40 under O1 a. The predicted-class grouping is circular (see B1), and at seed +3000 no reading matches. |
| latency-better-than-hold | not_reproduced | Cell 29: Latency is more accurate in only 30 of 96 readings (12–30 across the seeds), against Hold in 58. No reading reproduces table7, so the criterion needs every reading, and it fails. |
| ensemble-better-than-single-models | not_reproduced | Cell 31: the condition holds in 4 of 192 readings, all in the O1 c scheme. Mean ensemble accuracy is 62.3, against 62.5
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 199,215p docs/protocol.md; sed -n 215,375p docs/protocol.md | grep -n "1.6" ; sed -n 483,676p docs/protocol.md
```

````
## Author

The workflow puts the paper under `paper/`, as for the reader. Read it to
understand the claims, their data and their figures. The claims file still
decides what is tested: do not change a claim's statement, expected values or
criterion. A method detail the claims file lacks is taken from the paper
(step 6).

**Time.** An author run is stopped five hours after it starts, and whatever
is not recorded by then is lost. The prompt says when the run started and the
time by which to finish. Check the clock (`date -u`) between steps. When that
time comes, stop analysing and finish: record each claim not yet tested as
blocked, `too_large` where the computation is what stopped it, saying how far
it got, then write the attempt record and run the entry's checks. A record
with some claims blocked for time is worth more than a run that is cut off.

### 1. Establish what can be tested
### 4. Lock, check and run

```bash
[... 190 more lines not kept]
````

**Agent calls Bash**

```bash
ls attempts | grep adams; cat attempts/adams-2017-01.yaml; cat questions/adams-2017.yaml 2>/dev/null; ls executed/adams-2017/ 2>/dev/null
```

```
adams-2017-01.yaml
schema_version: 3
id: adams-2017-01
datasets:
- archive: physionet
  id: tappy
  version: 1.0.0
  doi: 10.13026/c2k08d
  relation: primary
paper: doi:10.1371/journal.pone.0188226
date: 2026-12-03
entry: adams-2017
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-5
    protocol: pilot-20
[... 315 more lines not kept]
```

**Agent calls Bash**

```bash
ls papers/claims/ 2>/dev/null | grep adams; find . -path ./node_modules -prune -o -name "*adams-2017*" -print | grep -v "^./executed" ; python -c "
import json;nb=json.load(open('entries/adams-2017/reproduce_adams_2017.ipynb'))
for i,c in enumerate(nb['cells']):
  s=''.join(c['source']); print(i,c['cell_type'],c.get('metadata',{}).get('tags'),len(s),s[:90].replace('\n',' | '))
"; wc -l entries/adams-2017/tappy.py
```

```
./attempts/adams-2017-01.yaml
./entries/adams-2017
./papers/datasets/adams-2017.yaml
./.git/logs/refs/heads/attempt/adams-2017
./.git/logs/refs/remotes/origin/attempt/adams-2017
./.git/refs/heads/attempt/adams-2017
./.git/refs/remotes/origin/attempt/adams-2017
./transcripts/adams-2017
./claims/adams-2017.yaml
0 markdown None 2923 # Reproducing Adams (2017) on PhysioNet tappy |  | Paper. Adams WR (2017). High-accuracy detec
1 code None 1069 import os | os.environ.setdefault("OMP_NUM_THREADS", "1") | os.environ.setdefault("OPENBLAS_NU
2 markdown None 13 ## Data check
3 code ['sanity'] 842 print("Columns of the keystroke table:", list(keys.columns)) | print("Columns of the user ta
4 markdown None 854 The project page lists the columns as they are found (user key, date, timestamp, hand, hol
5 code ['finding-unlinked-users'] 575 counts_parsed = keys.groupby("user", observed=True).size() | with_data = set(counts_parsed.i
6 markdown None 254 227 user files and 266 users with keystroke files: 217 users have both, the 217 of the pap
7 code ['finding-blank-impact'] 568 u = users.copy() | u["n_keys"] = counts_parsed.reindex(u.index) | uw = u[u.n_keys.notna()] | pri
8 markdown None 287 Four PD users have an empty Impact field, and three users without PD have Impact 'Mild'. T
9 code ['finding-repeated-rows'] 901 dupkey = ["user", "date", "ts", "hand", "hold", "dir", "lat", "flight"] | dup = keys.duplica
10 markdown None 305 1.9% of the rows repeat an earlier row of the same user in every field, timestamp included
[... 59 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/adams-2017.yaml; grep -o '"Notebook run time[^"]*"' -r executed/adams-2017/reproduce_adams_2017.ipynb | head; python - <<'E'
import json;nb=json.load(open('executed/adams-2017/reproduce_adams_2017.ipynb'))
for o in nb['cells'][-1].get('outputs',[]): print(o.get('text'))
E
```

```
# Claims for Adams (2017), PLoS ONE 12(11), e0188226, on PhysioNet tappy (Tappy Keystroke Data).
# Written by an agent (model claude-opus-5-5, Claude Code, runner GitHub Actions), 2026-12-03,
# protocol pilot-20 (docs/protocol.md, Reader).
#
# Text read: the version of record as served by Europe PMC (PMC5708704, open access JATS,
# flattened to paper/10.1371-journal.pone.0188226.txt), with Introduction, Materials and
# methods, Results and discussion, Conclusion, Tables 1 to 9 and the figure legends. The paper
# has no supplement. No PDF was available. The two display equations (Eq 1, the n-tuple
# sequence, and Eq 2, the weighted combination of probabilities) were lost in extraction; the
# sentences around Eq 2 say it is a weighted mean of the Hold and Latency probabilities with
# Wt = 1.2 on Latency, and its exact form is named as open below. Figs 1 to 9 are images; Fig 3
# (the keyboard area captured) is described in the text only.
#
# Code: the paper links no code. Features were extracted by a custom VB.NET application with the
# Math.NET Numerics library, and the classification used Python and scikit-learn with default
# parameters (Materials and methods, Data analysis and Data reliability and cross-validation);
# neither program is published.
#
# Data the paper used.
# - Group A, the Tappy cohort (the dataset). 217 participants who installed the Tappy keylogger on
[... 423 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/adams-2017/tappy.py; cat entries/adams-2017/entry.yaml
```

```
"""Loading, features and the ensemble classifier for the Tappy keystroke data (PhysioNet tappy 1.0.0).

Adams WR (2017), PLoS ONE 12(11): e0188226, doi:10.1371/journal.pone.0188226. Group B is the
neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd 1.0.0), the paper's ref 44.

Files are read whole into memory from https://physionet.org/files/<slug>/<version>/<path> and
checked against the SHA-256 in the version's SHA256SUMS.txt; nothing is written to disk.

Where the parameters come from (claims file = claims/adams-2017.yaml, whose header names the open
details O1 to O9):

- Columns of the keystroke files: the project page (UserKey, Date, Timestamp, Hand, Hold time,
  Direction, Latency time, Flight time). The files are tab separated, not comma separated as the
  page says. Lines that do not parse (wrong user key, hand or direction, or a non-numeric time)
  are dropped and counted.
- Analysis subset: Materials and methods, Data analysis, the three filters (at least 2000
  keystrokes; PD only of 'Mild' impact; no levodopa). A PD participant whose Impact field is
  empty is counted as Mild under `blank_impact_mild=True`: an assumption, from Table 3, whose
  'All Participants' Mild count of 68 is reached only by counting the four PD participants with an
  empty Impact as Mild (64 + 4).
[... 457 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/adams-2017; python -c "
import json;nb=json.load(open('reproduce_adams_2017.ipynb'))
for i,c in enumerate(nb['cells']):
  print('=====',i,c['cell_type'],c.get('metadata',{}).get('tags')); print(''.join(c['source']))
" > $TMPDIR/nb.txt; wc -l $TMPDIR/nb.txt
```

```
960 /tmp/claude-1001/nb.txt
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt"
}
```

```
1	===== 0 markdown None
2	# Reproducing Adams (2017) on PhysioNet tappy
3	
4	Paper. Adams WR (2017). High-accuracy detection of early Parkinson's Disease using multiple
5	characteristics of finger movement while typing. *PLoS ONE* 12(11): e0188226.
6	[doi:10.1371/journal.pone.0188226](https://doi.org/10.1371/journal.pone.0188226). The claims file
7	(`claims/adams-2017.yaml`) was written from the version of record in Europe PMC (PMC5708704); the
8	paper has no supplement and links no code.
9	
10	Dataset. [PhysioNet tappy 1.0.0](https://physionet.org/content/tappy/1.0.0/)
11	(doi:10.13026/c2k08d), Tappy Keystroke Data. It is the only published version, and the one the
12	paper's data statement points to; it is pinned for that reason. Files read whole and checked
13	against `SHA256SUMS.txt` of the version:
14	
15	| File | SHA-256 |
16	|---|---|
17	| Archived-Data.zip | d5fb550625211deed5a712705316bb4c79593d752f8403d9dc25e58c8230e580 |
18	| Archived-users.zip | a15f5eeac9004aaba0aa3c31b81d791256b6012bc8ae64f6fc556cd607df77fd |
19	
20	Outside input. Group B, the neuroQWERTY MIT-CSXPD dataset that the paper names as its
[... 757 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 778
}
```

```
778	    FA = FEATS[(pause, absd, clean)]
779	    FBt = FB[(o7, pause, absd, clean)].loc[sub.index]
780	    r = tappy.train_all_predict(FA[tappy.HOLD_FEATURES].to_numpy(), FA[tappy.LAT_FEATURES].to_numpy(), y,
781	                                FBt[tappy.HOLD_FEATURES].to_numpy(), FBt[tappy.LAT_FEATURES].to_numpy(), seed, old, o9)
782	    return cfg, r, sub.pd.to_numpy()
783	
784	
785	def b_rows(seed):
786	    res = Parallel(n_jobs=4)(delayed(run_b)(c, seed) for c in BCONF)
787	    rows = []
788	    for cfg, r, yb in res:
789	        for eq2 in "ab":
790	            p = tappy.combine(np.nanmean(r["H"], axis=0), np.nanmean(r["L"], axis=0), tappy.WT, eq2)
791	            m = tappy.metrics(yb, p)
792	            old, pause, absd, clean, o7, o9, lev = cfg
793	            rows.append({"O2": eq2, "O3": "b" if old else "a", "O4": "a" if pause else "b", "O5": "b" if absd else "a",
794	                         "clean": clean, "O7": o7, "O9": o9, "levodopa": lev, "n": len(yb), **m, "p": p, "yb": yb})
795	    return pd.DataFrame(rows)
796	
797	
[... 164 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && curl -sS -o nq_readme.ipynb https://physionet.org/files/nqmitcsxpd/1.0.0/readme.ipynb && python -c "
import json;nb=json.load(open('nq_readme.ipynb'))
for c in nb['cells']:
  s=''.join(c['source'])
  if c['cell_type']=='markdown': print(s[:3000]); print('---')
" | head -80; curl -sS https://physionet.org/files/nqmitcsxpd/1.0.0/SHA256SUMS.txt | grep -v data_
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && head -c 600 nq_readme.ipynb; echo; sha256sum nq_readme.ipynb; ls -la nq_readme.ipynb
```

```
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  nq_readme.ipynb
-rw-r--r-- 1 runner runner 0 Dec  3 03:26 nq_readme.ipynb
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && curl -sSL -w "%{http_code}\n" -o nq_readme.ipynb https://physionet.org/files/nqmitcsxpd/1.0.0/readme.ipynb; sha256sum nq_readme.ipynb; python -c "
import json;nb=json.load(open('nq_readme.ipynb'))
for c in nb['cells']:
  s=''.join(c['source'])
  if c['cell_type']=='markdown': print(s[:3000]); print('---')
" | head -100
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
ls paper/; grep -n -i "levodopa\|de-novo\|de novo\|LDopa" paper/*.txt | head -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 497,560p paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
import json;nb=json.load(open('executed/adams-2017/reproduce_adams_2017.ipynb'))
for i in [1,22,23,26,30,36,39,45,51,52,55,56,59]:
    c=nb['cells'][i]
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain')
        if t: print('==',i); print(''.join(t)[:3500])
E
```

```
== 1
tappy tappy/1.0.0: 227 user files; 622 keystroke files, 9316858 lines, 9316024 parsed, 834 dropped; 30 s; peak memory 2.5 GB

== 22
pause dropped=True  absdiff=False clean=True : missing values 0; hold_R_mean range 56.6 to 156.1; hold_R_sd max 64
pause dropped=True  absdiff=False clean=False: missing values 0; hold_R_mean range -5141.9 to 157.9; hold_R_sd max 676383
pause dropped=True  absdiff=True  clean=True : missing values 0; hold_R_mean range 56.6 to 156.1; hold_R_sd max 64
pause dropped=True  absdiff=True  clean=False: missing values 0; hold_R_mean range -5141.9 to 157.9; hold_R_sd max 676383
pause dropped=False absdiff=False clean=True : missing values 0; hold_R_mean range 56.6 to 156.1; hold_R_sd max 64
pause dropped=False absdiff=False clean=False: missing values 0; hold_R_mean range -5141.9 to 157.9; hold_R_sd max 676383
pause dropped=False absdiff=True  clean=True : missing values 0; hold_R_mean range 56.6 to 156.1; hold_R_sd max 64
pause dropped=False absdiff=True  clean=False: missing values 0; hold_R_mean range -5141.9 to 157.9; hold_R_sd max 676383

Features (O4 a, O5 a, clean), by group, mean (SD):
                           PD           non-PD
hold_L_mean    123.19 (35.22)    110.87 (26.3)
hold_L_sd       45.79 (20.58)    41.22 (27.17)
hold_L_skew       0.57 (1.18)       1.3 (2.68)
hold_L_kurt     21.03 (69.33)   37.64 (127.68)
hold_R_mean    110.56 (24.89)   105.32 (23.71)
[... 281 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "import sklearn;print(sklearn.__version__)" 2>&1; ls -d executed/adams-2017/* ; grep -n "venv\|def cmd_\|def run" tools/entry.py | head -30
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import sklearn;print(sklearn.__version__)
    ^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'sklearn'
executed/adams-2017/reproduce_adams_2017.ipynb
executed/adams-2017/result.json
606:        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
630:def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
642:    venv = (output_dir / ".venv").resolve()
643:    python = venv / "bin" / "python"
647:    for cmd in (["uv", "venv", "--quiet", "--clear", "--python", python_of(entry_dir), str(venv)],
650:                [str(python), "-m", "ipykernel", "install", "--prefix", str(venv), "--name", kernel]):
664:            env={**os.environ, "JUPYTER_PATH": str(venv / "share" / "jupyter")})
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q --python 3.13 dev && uv pip install -q --python dev/bin/python -r entries/adams-2017/requirements.lock.txt 2>&1 | tail -3; dev/bin/python -c "
import sklearn,numpy as np;print(sklearn.__version__)
from sklearn.discriminant_analysis import QuadraticDiscriminantAnalysis as Q
rng=np.random.default_rng(0);X=rng.random((34,18));y=np.r_[np.ones(12),np.zeros(22)]
try:
  print(Q().fit(X,y).predict_proba(X)[:3])
except Exception as e: print(type(e).__name__, e)
"
```

```
1.9.1
LinAlgError The covariance matrix of class 1.0 is not full rank. When using `solver='svd'` the number of samples in each class should be more than the number of features, but class 1.0 has 12 samples and 18 features. Try using `solver='eigen'` and setting the parameter `shrinkage` for regularization.
Shell cwd was reset to
```

**Agent calls Bash**

```bash
curl -sSL https://raw.githubusercontent.com/scikit-learn/scikit-learn/0.19.2/sklearn/discriminant_analysis.py | grep -n "collinear\|S \*\* (-0.5)\|scalings_\]\|def _decision_function" | head; curl -sSL https://raw.githubusercontent.com/scikit-learn/scikit-learn/0.19.2/sklearn/svm/base.py | grep -n "probability" | head -5
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
grep -n "tag" tools/entry.py | head -40; sed -n 398,482p docs/protocol.md
```

```
21:- each notebook has a cell tagged `sanity` that prints what was loaded;
236:        if not any("sanity" in c.metadata.get("tags", []) for c in nb.cells if c.cell_type == "code"):
237:            report.error(rel / name, "no code cell tagged `sanity` (the data check; see docs/protocol.md)")
384:            # The code that shows a finding: a tagged cell of one of the entry's notebooks, as for an outcome. From
386:            shown, tag = f.get("notebook"), f.get("output")
387:            if bool(shown) != bool(tag):
392:                report.error(where, f"finding {n}: it is {f['severity']}; name the notebook and the tagged cell whose "
398:                elif shown in present and tag:
400:                    if not any(tag in c.metadata.get("tags", []) for c in cells):
401:                        report.error(where, f"finding {n}: no cell tagged {tag!r} in {shown}")
464:            tag = outcome.get("output")
465:            if notebook in present and tag:
467:                if not any(tag in c.metadata.get("tags", []) for c in nb.cells):
468:                    report.error(path.relative_to(ROOT), f"no cell tagged {tag!r} in {notebook}")
543:def tagged_outputs(notebook: Path) -> dict[str, str]:
544:    """The text each claim-tagged cell of an executed notebook printed, by tag."""
549:        for tag in cell.get("metadata", {}).get("tags", []):
550:            if tag.startswith("claim:"):
554:                out[tag] = "".join(t if isinstance(t, str) else "".join(t) for t in text)
578:        a, b = tagged_outputs(old), tagged_outputs(new)
[... 87 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/adams-2017 && cat > $TMPDIR/noise_test.py <<'E'
import time, zlib, numpy as np, pandas as pd, warnings
warnings.filterwarnings("ignore")
from joblib import Parallel, delayed
import tappy
y = np.r_[np.ones(20, int), np.zeros(33, int)]
S7 = zlib.crc32(b"adams-2017/table7-fig6-group-a")
O1_OF = {"a": ["a", "e-a"], "b": ["b", "e-b"], "c": ["c", "d"]}
rngN = np.random.default_rng(zlib.crc32(b"adams-2017/fig7-group-a-probabilities"))
ND = 20
NOISE = [rngN.standard_normal((len(y), len(tappy.FEATURES))) for _ in range(ND)]
nh = len(tappy.HOLD_FEATURES)
def noise_one(i, sch):
    X = NOISE[i]
    return i, sch, tappy.evaluate(X[:, :nh], X[:, nh:], y, sch, S7, False)
t=time.time()
res = Parallel(n_jobs=4)(delayed(noise_one)(i, s) for i in range(ND) for s in "abc")
print(time.time()-t)
rows = []
for i, sch, ev in res:
    for o1 in O1_OF[sch]:
        r = tappy.readout(ev, y, o1, "a")
        mask = ev["test"] if o1 == "d" else np.ones(len(y), bool)
        pp, yy = r["p"][mask], y[mask]
        g = (pp >= 0.5).astype(int)
        fp = tappy.welch_anova(pp[g == 1], pp[g == 0]) if min(g.sum(), (1 - g).sum()) >= 2 else (np.nan,) * 3
        ft = tappy.welch_anova(pp[yy == 1], pp[yy == 0])
        rows.append({"draw": i, "O1": o1, "acc": r["acc"], "auc": r["auc"], "F predicted": fp[0], "p predicted": fp[2],
                     "F true": ft[0], "p true": ft[2]})
NB = pd.DataFrame(rows)
print(NB.groupby("O1").agg(acc_median=("acc", "median"), acc_max=("acc", "max"), auc_median=("auc", "median"),
      auc_max=("auc", "max"), F_pred_median=("F predicted", "median"), p_pred_below_001=("p predicted", lambda s: int((s < 0.01).sum())),
      F_true_median=("F true", "median"), p_true_below_001=("p true", lambda s: int((s < 0.01).sum())), draws=("draw", "size")).round(3).to_string())
E
$TMPDIR/dev/bin/python $TMPDIR/noise_test.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/noise_test.py", line 4, in <module>
    import tappy
ModuleNotFoundError: No module named 'tappy'
```

**Agent calls Bash**

```bash
cd entries/adams-2017 && PYTHONPATH=. OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONWARNINGS=ignore $TMPDIR/dev/bin/python $TMPDIR/noise_test.py
```

```
42.30521368980408
     acc_median  acc_max  auc_median  auc_max  F_pred_median  p_pred_below_001  F_true_median  p_true_below_001  draws
O1                                                                                                                    
a        53.774   71.698       0.513    0.762        131.697                20          0.294                 3     20
b        77.358   94.340       0.823    0.939        140.519                20         20.230                19     20
c        81.132   88.679       0.839    0.935        235.849                20         28.217                20     20
d        52.632   68.421       0.528    0.744         49.459                20          0.451                 0     20
e-a      53.500   72.333       0.531    0.767        131.697                20          0.294                 3     20
e-b      77.167   94.000       0.835    0.954        140.519                20         20.230                19     20
```

**Agent calls Bash**

```bash
cd entries/adams-2017 && cat > $TMPDIR/noiseb.py <<'E'
import time, zlib, numpy as np, pandas as pd, warnings
warnings.filterwarnings("ignore")
from joblib import Parallel, delayed
import tappy
y = np.r_[np.ones(20, int), np.zeros(33, int)]
yb = np.r_[np.ones(21, int), np.zeros(40, int)]
S8 = zlib.crc32(b"adams-2017/table8-fig8-group-b")
rng = np.random.default_rng(zlib.crc32(b"adams-2017/fig9-group-b-probabilities"))
ND = 20; nh = len(tappy.HOLD_FEATURES); nf = len(tappy.FEATURES)
DR = [(rng.standard_normal((len(y), nf)), rng.standard_normal((len(yb), nf))) for _ in range(ND)]
def one(i):
    XA, XB = DR[i]
    return tappy.train_all_predict(XA[:, :nh], XA[:, nh:], y, XB[:, :nh], XB[:, nh:], S8, False, "a")
t=time.time()
res = Parallel(n_jobs=4)(delayed(one)(i) for i in range(ND))
print(time.time()-t)
rows=[]
for i, r in enumerate(res):
    p = tappy.combine(np.nanmean(r["H"], axis=0), np.nanmean(r["L"], axis=0))
    g = (p >= 0.5).astype(int)
    fp = tappy.welch_anova(p[g == 1], p[g == 0]) if min(g.sum(), (1 - g).sum()) >= 2 else (np.nan,) * 3
    ft = tappy.welch_anova(p[yb == 1], p[yb == 0])
    rows.append({"draw": i, "predicted PD": int(g.sum()), "F predicted": fp[0], "p predicted": fp[2], "F true": ft[0], "p true": ft[2], **{k: tappy.metrics(yb, p)[k] for k in ("acc", "auc")}})
NB = pd.DataFrame(rows)
print(NB.round(3).to_string(index=False))
E
PYTHONPATH=. OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONWARNINGS=ignore $TMPDIR/dev/bin/python $TMPDIR/noiseb.py
```

```
Exit code 2
/bin/bash: line 1: cd: entries/adams-2017: No such file or directory
/tmp/claude-1001/dev/bin/python: can't open file '/tmp/claude-1001/noiseb.py': [Errno 2] No such file or directory
```

**Agent calls Bash**

```bash
cat > $TMPDIR/noiseb.py <<'E'
import time, zlib, numpy as np, pandas as pd, warnings
warnings.filterwarnings("ignore")
from joblib import Parallel, delayed
import tappy
y = np.r_[np.ones(20, int), np.zeros(33, int)]
yb = np.r_[np.ones(21, int), np.zeros(40, int)]
S8 = zlib.crc32(b"adams-2017/table8-fig8-group-b")
rng = np.random.default_rng(zlib.crc32(b"adams-2017/fig9-group-b-probabilities"))
ND = 20; nh = len(tappy.HOLD_FEATURES); nf = len(tappy.FEATURES)
DR = [(rng.standard_normal((len(y), nf)), rng.standard_normal((len(yb), nf))) for _ in range(ND)]
def one(i):
    XA, XB = DR[i]
    return tappy.train_all_predict(XA[:, :nh], XA[:, nh:], y, XB[:, :nh], XB[:, nh:], S8, False, "a")
t=time.time()
res = Parallel(n_jobs=4)(delayed(one)(i) for i in range(ND))
print(time.time()-t)
rows=[]
for i, r in enumerate(res):
    p = tappy.combine(np.nanmean(r["H"], axis=0), np.nanmean(r["L"], axis=0))
    g = (p >= 0.5).astype(int)
    fp = tappy.welch_anova(p[g == 1], p[g == 0]) if min(g.sum(), (1 - g).sum()) >= 2 else (np.nan,) * 3
    ft = tappy.welch_anova(p[yb == 1], p[yb == 0])
    rows.append({"draw": i, "predicted PD": int(g.sum()), "F predicted": fp[0], "p predicted": fp[2], "F true": ft[0], "p true": ft[2], **{k: tappy.metrics(yb, p)[k] for k in ("acc", "auc")}})
NB = pd.DataFrame(rows)
print(NB.round(3).to_string(index=False))
E
PYTHONPATH=. OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONWARNINGS=ignore $TMPDIR/dev/bin/python $TMPDIR/noiseb.py
```

```
3.507840156555176
 draw  predicted PD  F predicted  p predicted  F true  p true    acc   auc
    0            22      134.230          0.0   1.266   0.266 49.180 0.410
    1            18       99.735          0.0   1.480   0.232 59.016 0.583
    2            12      176.974          0.0   0.259   0.614 65.574 0.525
    3            19      283.548          0.0   0.017   0.897 54.098 0.517
    4            24      237.916          0.0   0.403   0.530 55.738 0.546
    5             8      199.207          0.0   1.981   0.165 59.016 0.389
    6            15      229.899          0.0   1.565   0.218 54.098 0.393
    7            11      139.793          0.0   0.215   0.645 60.656 0.548
    8            28      316.216          0.0   0.059   0.810 52.459 0.474
    9            30      151.871          0.0   0.010   0.921 52.459 0.526
   10            22      153.762          0.0   0.198   0.659 52.459 0.452
   11            20      140.854          0.0   0.280   0.599 55.738 0.501
   12            14      140.581          0.0   0.066   0.799 55.738 0.490
   13            17      148.758          0.0   1.141   0.292 50.820 0.414
   14            19      111.853          0.0   0.863   0.358 57.377 0.582
   15            13      125.784          0.0   1.879   0.178 54.098 0.407
   16            14      155.194          0.0   0.889   0.351 52.459 0.427
   17            16      149.473          0.0   0.046   0.831 59.016 0.514
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/gb.py <<'E'
import json, numpy as np, pandas as pd, re
import tappy
gtB, rawB = tappy.load_group_b()
SB = tappy.group_b_subjects(gtB, rawB)
conv = {p: tappy.group_b_keystrokes(b) for p, b in rawB.items()}
allk = pd.concat(conv.values(), ignore_index=True)
print("Group B typing files:", len(conv), "; keys in the files:", sum(c.attrs["n_all"] for c in conv.values()),
      "; kept as L/R/S:", len(allk))
raw_keys = pd.concat([pd.read_csv(__import__("io").BytesIO(b), header=None, names=["key", "hold", "release", "press"]) for b in rawB.values()]).key.astype(str)
hand_share = allk.hand.value_counts()
print("Share of all keys mapped to L, R, S:", (hand_share / len(raw_keys)).round(3).to_dict(), "; dropped:", round(1 - len(allk) / len(raw_keys), 3))
print("Most frequent dropped keys:", raw_keys[~raw_keys.str.lower().isin(tappy.LEFT_KEYS | tappy.RIGHT_KEYS) & (raw_keys != "space")].value_counts().head(12).to_dict())
q = [0, 0.001, 0.01, 0.5, 0.99, 0.999, 1]
print("hold (ms) quantiles 0, 0.1, 1, 50, 99, 99.9, 100%:", allk.hold.quantile(q).round(1).tolist())
lat = allk.lat[allk["dir"].isin(["LL", "LR", "RL", "RR"])]
print("latency LL/LR/RL/RR (ms) quantiles:", lat.quantile(q).round(1).tolist(), "; above 800 ms:", round(float((lat > 800).mean()), 3), "; <= 0:", int((lat <= 0).sum()))
print("Hold outside [0, 5000) ms:", int(((allk.hold < 0) | (allk.hold >= 5000)).sum()))
print("\nKept keys per subject (letters and space), first recording and pooled:")
print(SB[["set", "pd", "updrs", "n_files", "keys_all_first", "keys_kept_first", "keys_kept_pooled"]].describe().round(1).loc[["min", "25%", "50%", "75%", "max"]].to_string())
sums = tappy.nq_sums()
rd = json.loads(tappy.fetch(tappy.NQ, "readme.ipynb", sums["readme.ipynb"]))
text = "\n".join("".join(c["source"]) for c in rd["cells"] if c["cell_type"] == "markdown")
for line in text.splitlines():
    if re.search(r"de-novo|dopa|medicat|drug|treat|naive|naïve", line, re.I):
        print("readme.ipynb:", line.strip())
print("Words about medication in the readme (dopa, medicat, drug, treat):", len(re.findall(r"dopa|medicat|drug|treat", text, re.I)))
E
cd entries/adams-2017 && PYTHONPATH=. $TMPDIR/dev/bin/python $TMPDIR/gb.py
```

```
Exit code 1
/bin/bash: line 29: cd: entries/adams-2017: No such file or directory
```

**Agent calls Bash**

```bash
PYTHONPATH=. $TMPDIR/dev/bin/python $TMPDIR/gb.py
```

```
Group B typing files: 116 ; keys in the files: 177513 ; kept as L/R/S: 162306
Share of all keys mapped to L, R, S: {'L': 0.431, 'R': 0.318, 'S': 0.165} ; dropped: 0.086
Most frequent dropped keys: {'BackSpace': 4064, 'Shift_L': 1526, 'Return': 1384, 'period': 1345, 'comma': 994, '[65105]': 923, 'Shift_R': 889, 'mouse_left': 769, 'ntilde': 479, 'Caps_Lock': 374, 'Right': 313, 'exclamdown': 291}
hold (ms) quantiles 0, 0.1, 1, 50, 99, 99.9, 100%: [-113.7, 30.2, 45.3, 105.1, 345.6, 1446029656560.8, 1463172912907.7]
latency LL/LR/RL/RR (ms) quantiles: [0.0, 0.0, 12.9, 266.0, 4762.5, 26208.0, 1463172280556.9] ; above 800 ms: 0.103 ; <= 0: 632
Hold outside [0, 5000) ms: 921

Kept keys per subject (letters and space), first recording and pooled:
      pd  updrs  n_files  keys_all_first  keys_kept_first  keys_kept_pooled
min  0.0    0.0      1.0           306.0            296.0             296.0
25%  0.0    1.5      1.0          1177.0           1007.0            1192.0
50%  0.0    6.0      1.0          1372.0           1236.0            1648.0
75%  1.0   19.0      2.0          1890.0           1654.0            2301.0
max  1.0   39.5      2.0          3652.0           3164.0            6104.0
readme.ipynb: The Early Parkinson's Disease dataset is referred as MIT-CS1PD; the De-Novo Parkinson's Disease dataset is  referred as MIT-CS2PD. It also shows how to load timepress data from the datasets.
Words about medication in the readme (dopa, medicat, drug, treat): 0
```

**Agent calls Bash**

```bash
cat > $TMPDIR/gb2.py <<'E'
import numpy as np, pandas as pd, tappy
gtB, rawB = tappy.load_group_b()
n_sub=0
for p,b in rawB.items():
    k = tappy.group_b_keystrokes(b)
    c = k[(k.hold>=0)&(k.hold<5000)]
    bad = (k.lat.abs()>1e6).sum(); badc=(c.lat.abs()>1e6).sum()
    if bad or (k.hold>=5000).sum(): print(p, len(k), "hold>=5s", int((k.hold>=5000).sum()), "lat>1e6", int(bad), "after clean", int(badc), "max lat clean", c.lat.max())
E
PYTHONPATH=. $TMPDIR/dev/bin/python $TMPDIR/gb2.py | head -40
```

```
MIT-CS1PD/data_MIT-CS1PD/1402930351.011_001_014.csv 2367 hold>=5s 21 lat>1e6 1 after clean 1 max lat clean 1402930353161.4001
MIT-CS1PD/data_MIT-CS1PD/1403706430.011_003_014.csv 2380 hold>=5s 10 lat>1e6 1 after clean 1 max lat clean 1403706430483.0999
MIT-CS1PD/data_MIT-CS1PD/1402932300.060_001_014.csv 881 hold>=5s 4 lat>1e6 1 after clean 1 max lat clean 1402932302357.4
MIT-CS1PD/data_MIT-CS1PD/1403708258.060_003_014.csv 939 hold>=5s 1 lat>1e6 1 after clean 1 max lat clean 1403708261491.3
MIT-CS1PD/data_MIT-CS1PD/1401114972.068_001_014.csv 992 hold>=5s 1 lat>1e6 1 after clean 1 max lat clean 1401114973779.5
MIT-CS1PD/data_MIT-CS1PD/1401980765.068_003_014.csv 1113 hold>=5s 8 lat>1e6 1 after clean 1 max lat clean 1401980765451.5
MIT-CS1PD/data_MIT-CS1PD/1411655869.071_003_014.csv 1460 hold>=5s 1 lat>1e6 1 after clean 1 max lat clean 1411655872370.2
MIT-CS1PD/data_MIT-CS1PD/1403795516.072_001_014.csv 1095 hold>=5s 3 lat>1e6 1 after clean 1 max lat clean 1403795517286.4001
MIT-CS1PD/data_MIT-CS1PD/1404832986.072_003_014.csv 1069 hold>=5s 1 lat>1e6 1 after clean 1 max lat clean 1404832986325.4001
MIT-CS1PD/data_MIT-CS1PD/1403792224.074_001_014.csv 2137 hold>=5s 24 lat>1e6 1 after clean 1 max lat clean 1403792224371.5
MIT-CS1PD/data_MIT-CS1PD/1404747197.074_003_014.csv 2315 hold>=5s 17 lat>1e6 1 after clean 1 max lat clean 1404747196874.5
MIT-CS1PD/data_MIT-CS1PD/1407421738.075_001_014.csv 2304 hold>=5s 27 lat>1e6 1 after clean 1 max lat clean 1407421739705.4
MIT-CS1PD/data_MIT-CS1PD/1409756763.075_003_014.csv 2200 hold>=5s 60 lat>1e6 1 after clean 1 max lat clean 1409756765883.3
MIT-CS1PD/data_MIT-CS1PD/1407423449.076_001_014.csv 2910 hold>=5s 30 lat>1e6 1 after clean 1 max lat clean 1407423450175.5999
MIT-CS1PD/data_MIT-CS1PD/1409754834.076_003_014.csv 3194 hold>=5s 37 lat>1e6 1 after clean 1 max lat clean 1409754835891.8
MIT-CS1PD/data_MIT-CS1PD/1410450204.078_001_014.csv 1155 hold>=5s 5 lat>1e6 1 after clean 1 max lat clean 1410450203723.6
MIT-CS1PD/data_MIT-CS1PD/141
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/gb3.py <<'E'
import io, pandas as pd, tappy
gtB, rawB = tappy.load_group_b()
p = "MIT-CS1PD/data_MIT-CS1PD/1402930351.011_001_014.csv"
d = pd.read_csv(io.BytesIO(rawB[p]), header=None, names=["key", "hold", "release", "press"])
print(d.head(3).to_string()); print(d.sort_values("press").head(3).to_string())
print(d[d.hold > 5].head(5).to_string())
n=0
for q,b in rawB.items():
    d = pd.read_csv(io.BytesIO(b), header=None, names=["key", "hold", "release", "press"])
    n += int((d.press < 1e8).sum())
print("rows with press < 1e8 s over all files:", n)
src = tappy.fetch(tappy.NQ, "nqDataLoader.py", tappy.nq_sums()["nqDataLoader.py"]).decode()
print(src[:4000])
E
PYTHONPATH=. $TMPDIR/dev/bin/python $TMPDIR/gb3.py
```

```
key          hold  release         press
0  Shift_L  9.024000e-01   2.1479  1.245600e+00
1        h  1.402930e+09   2.1573 -1.402930e+09
2        a  1.713000e-01   2.6281  2.456800e+00
     key          hold   release         press
704    s  1.402931e+09  201.6270 -1.402930e+09
1790   c  1.402931e+09  517.2497 -1.402930e+09
1701   a  1.402931e+09  492.6457 -1.402930e+09
    key          hold   release         press
1     h  1.402930e+09    2.1573 -1.402930e+09
394   l  1.402930e+09  115.4625 -1.402930e+09
408   s  1.402930e+09  120.0431 -1.402930e+09
704   s  1.402931e+09  201.6270 -1.402930e+09
740   o  1.402931e+09  211.5003 -1.402930e+09
rows with press < 1e8 s over all files: 177513
# -*- coding: utf-8 -*-

# set modules  dir
import numpy as np
import sys, os, re, datetime
[... 95 more lines not kept]
```

**Agent calls Bash**

```bash
date -u
```

```
Thu Dec  3 03:30:37 UTC 2026
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/adams-2017/tappy.py",
 "old_string": "    Keys other than letters and space are dropped; rows follow press time.\n    \"\"\"\n    d = pd.read_csv(io.BytesIO(data), header=None, names=[\"key\", \"hold\", \"release\", \"press\"])\n    d[\"key\"] = d.key.astype(str)",
 "new_string": "    Rows whose press or release time is not positive are dropped first, as the dataset's loader\n    (nqDataLoader.py, sanityCheck) drops them: their press time is near minus 1.4e9 s, so their hold\n    time and the next key's latency would be about 1.4e12 ms. Keys other than letters and space are\n    then dropped; rows follow press time.\n    \"\"\"\n    d = pd.read_csv(io.BytesIO(data), header=None, names=[\"key\", \"hold\", \"release\", \"press\"])\n    n_file = len(d)\n    d = d[(d.press > 0) & (d.release > 0)]\n    n_bad_time = n_file - len(d)\n    d[\"key\"] = d.key.astype(str)"
}
```

```
The file entries/adams-2017/tappy.py has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/adams-2017/tappy.py",
 "old_string": "    d[\"hand\"] = hand\n    n_all = len(d)\n    d = d[d.hand != \"\"]",
 "new_string": "    d[\"hand\"] = hand\n    d = d[d.hand != \"\"]"
}
```

```
The file entries/adams-2017/tappy.py has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/adams-2017/tappy.py",
 "old_string": "    out.attrs[\"n_all\"] = n_all\n    return out",
 "new_string": "    out.attrs[\"n_all\"] = n_file\n    out.attrs[\"n_bad_time\"] = n_bad_time\n    return out"
}
```

```
The file entries/adams-2017/tappy.py has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/adams-2017/tappy.py",
 "old_string": "  other keys dropped. Latency is the press-to-press time between consecutive kept keys.",
 "new_string": "  other keys dropped. Latency is the press-to-press time between consecutive kept keys. Rows with a\n  press or release time that is not positive (one or more in every file, press near -1.4e9 s) are\n  dropped before this, as the dataset's loader nqDataLoader.py (sanityCheck) drops them."
}
```

```
The file entries/adams-2017/tappy.py has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
PYTHONPATH=. $TMPDIR/dev/bin/python $TMPDIR/gb.py 2>&1 | head -12
```

```
Group B typing files: 116 ; keys in the files: 177513 ; kept as L/R/S: 161603
Share of all keys mapped to L, R, S: {'L': 0.427, 'R': 0.318, 'S': 0.165} ; dropped: 0.09
Most frequent dropped keys: {'BackSpace': 4064, 'Shift_L': 1526, 'Return': 1384, 'period': 1345, 'comma': 994, '[65105]': 923, 'Shift_R': 889, 'mouse_left': 769, 'ntilde': 479, 'Caps_Lock': 374, 'Right': 313, 'exclamdown': 291}
hold (ms) quantiles 0, 0.1, 1, 50, 99, 99.9, 100%: [-113.7, 30.2, 45.3, 104.9, 305.7, 10815.3, 707881.4]
latency LL/LR/RL/RR (ms) quantiles: [2.1, 4.3, 61.1, 267.3, 4579.1, 16490.3, 115650.2] ; above 800 ms: 0.103 ; <= 0: 0
Hold outside [0, 5000) ms: 218

Kept keys per subject (letters and space), first recording and pooled:
      pd  updrs  n_files  keys_all_first  keys_kept_first  keys_kept_pooled
min  0.0    0.0      1.0           306.0            295.0             295.0
25%  0.0    1.5      1.0          1177.0           1007.0            1192.0
50%  0.0    6.0      1.0          1372.0           1236.0            1629.0
```

**Agent calls Bash**

```bash
python - <<'E'
import json;nb=json.load(open('reproduce_adams_2017.ipynb'))
c=nb['cells'][22]; print(json.dumps({k:v for k,v in c.items() if k!='source'}))
print(nb['metadata']); print(nb['nbformat'], nb['nbformat_minor'])
E
```

```
{"cell_type": "code", "execution_count": null, "id": "8f382c2a", "metadata": {"tags": ["sanity"]}, "outputs": []}
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}}
4 5
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit.py <<'PYEOF'
import json, uuid
P = 'reproduce_adams_2017.ipynb'
nb = json.load(open(P))
C = nb['cells']

def src(i):
    return ''.join(C[i]['source'])

def setsrc(i, s):
    C[i]['source'] = s.splitlines(keepends=True)

def sub(i, old, new):
    s = src(i)
    assert s.count(old) == 1, (i, old[:60], s.count(old))
    setsrc(i, s.replace(old, new))

def code(s, tags=None):
    c = {"cell_type": "code", "execution_count": None, "id": uuid.uuid4().hex[:8], "metadata": {}, "outputs": [], "source": []}
    if tags:
        c["metadata"]["tags"] = tags
    c["source"] = s.splitlines(keepends=True)
    return c

def md(s):
    return {"cell_type": "markdown", "id": uuid.uuid4().hex[:8], "metadata": {}, "source": s.splitlines(keepends=True)}

inserts = {}  # index -> list of cells inserted after that index

# ---------------- header
sub(0, "| group-b-subset | elsewhere (nqmitcsxpd) | yes |", "| group-b-subset | elsewhere (nqmitcsxpd) | blocked (metadata_insufficient); the counts that can be formed are shown |")

# ---------------- cell 23: fold-level failures
sub(23, '''def failed_fits(grid):
    return int(sum(np.isnan(ev["H"]).all(axis=1).sum() + np.isnan(ev["L"]).all(axis=1).sum() for ev in grid.values()))
''', '''def failed_fits(grid):
    return int(sum(np.isnan(ev["H"]).all(axis=1).sum() + np.isnan(ev["L"]).all(axis=1).sum() for ev in grid.values()))


def fold_failures(grids):
    """Model fits failing in at least one fold, and per-participant probabilities missing, over grids."""
    any_fold = missing = 0
    for g in grids.values():
        for ev in g.values():
            for G in (ev["H"], ev["L"]):
                any_fold += int(np.isnan(G).any(axis=1).sum()); missing += int(np.isnan(G).sum())
    return any_fold, missing
''')
sub(23, '''      f"models that failed in every fold: {sum(failed_fits(g) for g in GRIDS.values())}")''',
'''      f"models that failed in every fold: {sum(failed_fits(g) for g in GRIDS.values())}; "
      f"in at least one fold: {fold_failures(GRIDS)[0]}; probabilities missing: {fold_failures(GRIDS)[1]} "
      f"of {len(CONFIGS) * len(OFFSETS) * 2 * 8 * len(y)}")''')

# ---------------- noise baseline after cell 27 (table7 section)
inserts[27] = [md('''### The evaluation schemes on random features

The same schemes, readouts and Welch test applied to features drawn at random (standard normal,
27 columns, the 53 participants' labels), 20 draws, O3 a, O2 a, folds and split from the claim
seed. Any accuracy above chance here comes from the scheme, not from the data. The noise generator
is the claim's second one (seed plus 1).'''),
code('''rngN = np.random.default_rng(S7 + 1)
N_NOISE = 20
NOISE = [rngN.standard_normal((len(y), len(tappy.FEATURES))) for _ in range(N_NOISE)]
NH = len(tappy.HOLD_FEATURES)


def noise_one(i, sch):
    X = NOISE[i]
    return i, sch, tappy.evaluate(X[:, :NH], X[:, NH:], y, sch, S7, False)


rows = []
for i, sch, ev in Parallel(n_jobs=4)(delayed(noise_one)(i, s) for i in range(N_NOISE) for s in "abc"):
    for o1 in O1_OF[sch]:
        r = tappy.readout(ev, y, o1, "a")
        mask = ev["test"] if o1 == "d" else np.ones(len(y), bool)
        pp, yy = r["p"][mask], y[mask]
        g = (pp >= 0.5).astype(int)
        fp = tappy.welch_anova(pp[g == 1], pp[g == 0]) if min(g.sum(), (1 - g).sum()) >= 2 else (np.nan,) * 3
        ft = tappy.welch_anova(pp[yy == 1], pp[yy == 0])
        rows.append({"draw": i, "O1": o1, "sens": r["sens"], "spec": r["spec"], "acc": r["acc"], "auc": r["auc"],
                     "F predicted": fp[0], "p predicted": fp[2], "F true": ft[0], "p true": ft[2]})
NZ = pd.DataFrame(rows)
NZ["within"] = within7(NZ)
print(f"Random features, {N_NOISE} draws, by O1 reading:")
print(NZ.groupby("O1").agg(acc_median=("acc", "median"), acc_max=("acc", "max"), auc_median=("auc", "median"),
                           auc_max=("auc", "max"), table7_within=("within", "sum"),
                           F_predicted_median=("F predicted", "median"),
                           predicted_p_below_001=("p predicted", lambda s: int((s < 0.01).sum())),
                           F_true_max=("F true", "max"),
                           true_p_below_001=("p true", lambda s: int((s < 0.01).sum()))).round(3).to_string())
print("\\nSame readings on the real features (claim seed), median and max accuracy and AUC:")
print(R7.groupby("O1").agg(acc_median=("acc", "median"), acc_max=("acc", "max"), auc_median=("auc", "median"),
                           auc_max=("auc", "max")).round(3).to_string())''', ["claim:table7-fig6-group-a"])]

# ---------------- table7 result
sub(28, '''Under O1 to O5 a with `clean`: sensitivity 25%, specificity 66.7%,
accuracy 50.9%, AUC 0.44.''', '''Under O1 to O5 a with `clean`: sensitivity 25%, specificity 66.7%,
accuracy 50.9%, AUC 0.44.

The schemes in which test participants enter the fitting are biased upward. On random features
O1 b, e-b and c give accuracies of about 77% to 81% (median of 20 draws) and AUCs of about 0.82
to 0.84, as high as their results on the real features, and some random draws even meet all four
tolerances of this claim under O1 b or e-b. Only O1 a, e-a and d keep training and test apart; on
the real features they give about chance (median accuracy near 50%), as random features do.
None of the readings of the real features is within tolerance, so the outcome does not depend on
which scheme is trusted.''')

# ---------------- fig7 cell: group sizes
sub(30, '''                    F, df2, pv = tappy.welch_anova(pp[g == 1], pp[g == 0])
                    rows.append({"cfg": cfg, "O1": o1, "O2": eq2, "grouping": grouping, "F": F, "df2": df2, "p": pv})''',
'''                    F, df2, pv = tappy.welch_anova(pp[g == 1], pp[g == 0])
                    rows.append({"cfg": cfg, "O1": o1, "O2": eq2, "grouping": grouping, "F": F, "df2": df2, "p": pv,
                                 "n group PD": int(g.sum()), "n group non-PD": int((1 - g).sum())})''')
sub(30, '''print(W7[W7.match][["cfg", "O1", "O2", "grouping", "F", "df2", "p"]].round(4).to_string(index=False))''',
'''print(W7[W7.match][["cfg", "O1", "O2", "grouping", "n group PD", "n group non-PD", "F", "df2", "p"]].round(4).to_string(index=False))''')
sub(30, '''print(pd.DataFrame(seedW).to_string(index=False))''', '''print(pd.DataFrame(seedW).to_string(index=False))
print("\\nRandom features (table7 section), grouped by predicted class: p < 0.01 in",
      int((NZ["p predicted"] < 0.01).sum()), "of", int(NZ["p predicted"].notna().sum()), "readings; F median",
      round(float(NZ["F predicted"].median()), 1), ", range", round(float(NZ["F predicted"].min()), 1), "to",
      round(float(NZ["F predicted"].max()), 1))''')

sub(31, '''(p = 0.40): in cross-validation the probabilities of PD and non-PD participants do not differ.''',
'''(p = 0.40): in cross-validation the probabilities of PD and non-PD participants do not differ.

The match does not support the paper. Grouping by predicted class cuts P_PD at 0.5 and then compares
P_PD on the two sides, so a large F follows by construction: on random features (table7 section)
every reading grouped this way gives p < 0.01, with F of the same size as the paper's. The matching
readings also have a denominator df far from the paper's 12.224, and their number swings from 0 to
20 over the seeds. Grouped by true status, the grouping that is not circular, F is significant only
under O1 b, e-b and c, the schemes that random features show to be biased upward. The outcome
follows the criterion as written, which counts the predicted-class grouping; the question of that
reading is put to a reader (questions/adams-2017.yaml).''')

# ---------------- ensemble
sub(36, '''for off in OFFSETS:
    e = ensemble_rows(GRIDS[off])''', '''print("\\nReadings where the condition holds:")
print(EN[EN.holds].assign(O3=lambda d: ["b" if c[1] else "a" for c in d.cfg], O4=lambda d: ["a" if c[2] else "b" for c in d.cfg],
                          O5=lambda d: ["b" if c[3] else "a" for c in d.cfg], clean=lambda d: [c[4] for c in d.cfg])
      [["O1", "O2", "O3", "O4", "O5", "clean", "ensemble", "best single", "mean single"]].round(1).to_string(index=False))
for off in OFFSETS:
    e = ensemble_rows(GRIDS[off])''')
sub(37, '''QDA alone 66.3%. The single models differ, from 56.3% (decision tree) to 66.3%.''',
'''QDA alone 66.3%. The single models differ, from 56.3% (decision tree) to 66.3%. The criterion
does not say whether one reading suffices; if it did, the 4 readings where the condition holds
would count, but all are under O1 c, which scores the participants it was trained on (biased
upward, table7 section). Since the mean ensemble is below the mean single model, the outcome is
not reproduced.''')

# ---------------- lda
sub(39, '''for off in OFFSETS:
    l = lda_rows(off)''', '''print("With LDA, over the same grids: model fits failing in every fold", sum(failed_fits(g) for g in GRIDS.values()),
      "; in at least one fold", fold_failures(GRIDS)[0], "; probabilities missing", fold_failures(GRIDS)[1])
for off in OFFSETS:
    l = lda_rows(off)''')
sub(40, '''the
ensemble then averages the seven other models.''', '''the
ensemble then averages the seven other models, so the arm without LDA is in effect a seven-model
ensemble. With LDA no model failed in any fold.''')

# ---------------- individual features
sub(45, '''print("Majority-class accuracy (all non-PD):", round(100 * (y == 0).mean(), 1))''',
'''print("Majority-class accuracy (all non-PD):", round(100 * (y == 0).mean(), 1))
print("Features whose logistic-regression accuracy equals the majority class:",
      int(np.isclose(SF[0]["acc logistic"], 100 * (y == 0).mean()).sum()), "of", len(SF[0]))''')
sub(46, '''No feature alone gives reliable detection, but neither does the ensemble.''',
'''No feature alone gives reliable detection, but neither does the ensemble. As the ensemble is
below the majority class, the comparison the criterion asks for cannot tell features apart:
logistic regression on one feature mostly predicts the majority class (23 of 27 features at
exactly 62.3%).''')

# ---------------- under 400 words: variant in time order, letter keys
sub(48, '''W400 = pd.DataFrame(rows)''', '''W400 = pd.DataFrame(rows)
# Variant: rows in time order (date and timestamp) and only letter keys (hand L or R) counted.
kk = keys_clean[keys_clean.user.isin(ids)].copy()
kk["_t"] = kk.date.astype(str) + " " + kk.ts.astype(str)
in_order = kk.groupby("user", observed=True)["_t"].apply(lambda s: pd.Index(s).is_monotonic_increasing)
print("Participants whose rows are in time order in file order:", int(in_order.sum()), "of", len(in_order))
kk = kk.sort_values(["user", "_t"], kind="stable")
kk = kk[kk.hand.isin(["L", "R"])]
rows = []
for n in (2000, 500):
    Fn = tappy.feature_table(kk, ids, True, False, first_n=n)
    for off in OFFSETS:
        ev = tappy.evaluate(Fn[tappy.HOLD_FEATURES].to_numpy(), Fn[tappy.LAT_FEATURES].to_numpy(), y, "a", S15 + off, False)
        r = tappy.readout(ev, y, "a", "a")
        rows.append({"N": n, "seed": S15 + off, "missing features": int(Fn.isna().sum().sum()),
                     **{m: r[m] for m in ("sens", "spec", "acc", "auc")}})
W400t = pd.DataFrame(rows)
print("File order, all keys counted:")''')
sub(48, '''print(W400.round(3).to_string(index=False))''', '''print(W400.round(3).to_string(index=False))
print("\\nTime order, letter keys only counted:")
print(W400t.round(3).to_string(index=False))''')

# ---------------- group B
sub(50, '''levodopa filter cannot be read from them; its readme calls MIT-CS2PD the "De-Novo Parkinson's
Disease dataset", so its PD subjects took no medication. Readings of the filter: (i) none applied;
(ii) the PD subjects of MIT-CS1PD excluded.''', '''levodopa filter cannot be read from them, and the claim is blocked (metadata_insufficient). The
paper's Table 6 says only that "Those participants on LDopa had not taken it for 18 hours prior to
the test", so some were on levodopa. The dataset's readme.ipynb calls MIT-CS2PD the "De-Novo
Parkinson's Disease dataset" (quoted below) and says nothing of medication in MIT-CS1PD. To run the
Group B claims at all, two readings of the filter are used: (i) none applied; (ii) the PD subjects
of MIT-CS1PD excluded. Reading (ii) is this attempt's assumption, not the paper's: it takes
"De-Novo" to mean untreated and assumes that every MIT-CS1PD PD subject took levodopa.''')
inserts[51] = [code('''# Group B conversion (O8): keys mapped, hold and latency ranges, kept keys per subject.
import io
convB = {p: tappy.group_b_keystrokes(b) for p, b in rawB.items()}
allB = pd.concat(convB.values(), ignore_index=True)
keysB = pd.concat([pd.read_csv(io.BytesIO(b), header=None, names=["key", "hold", "release", "press"]) for b in rawB.values()]).key.astype(str)
print("Keys in the 116 files:", len(keysB), "; rows dropped for a press or release time <= 0:",
      sum(c.attrs["n_bad_time"] for c in convB.values()), "in", sum(c.attrs["n_bad_time"] > 0 for c in convB.values()), "files")
print("Share of all keys mapped to L, R, S:", (allB.hand.value_counts() / len(keysB)).round(3).to_dict(),
      "; dropped:", round(1 - len(allB) / len(keysB), 3))
dropped = keysB[~keysB.str.lower().isin(tappy.LEFT_KEYS | tappy.RIGHT_KEYS) & (keysB != "space")]
print("Most frequent dropped keys:", dropped.value_counts().head(12).to_dict())
qs = [0, 0.001, 0.01, 0.5, 0.99, 0.999, 1]
print("Group B hold (ms) quantiles 0, 0.1, 1, 50, 99, 99.9, 100%:", allB.hold.quantile(qs).round(1).tolist(),
      "; outside [0, 5000):", int(((allB.hold < 0) | (allB.hold >= 5000)).sum()))
latB = allB.lat[allB["dir"].isin(["LL", "LR", "RL", "RR"])]
print("Group B latency LL/LR/RL/RR (ms) quantiles:", latB.quantile(qs).round(1).tolist(),
      "; share above 800 ms:", round(float((latB > 800).mean()), 3))
kA = keys_clean[keys_clean.user.isin(ids)]
print("Group A (53, clean) hold quantiles:", kA.hold.quantile(qs).round(1).tolist())
print("Group A (53, clean) latency LL/LR/RL/RR quantiles:", kA.lat[kA["dir"].isin(["LL", "LR", "RL", "RR"])].quantile(qs).round(1).tolist())
print("\\nKept keys (letters and space) per subject:")
print(SB.groupby(["set", "pd"])[["keys_all_first", "keys_kept_first", "keys_kept_pooled"]].describe()
      .loc[:, (slice(None), ["min", "50%", "max"])].round(0).to_string())''', ["sanity"])]
inserts[52] = []  # placeholder to keep order
sub(52, '''rows, BSUB = [], {}''', '''readme = json.loads(tappy.fetch(tappy.NQ, "readme.ipynb", tappy.nq_sums()["readme.ipynb"]))
readme_text = "\\n".join("".join(c["source"]) for c in readme["cells"] if c["cell_type"] == "markdown")
for line in readme_text.splitlines():
    if re.search(r"de-novo|dopa|medicat|drug|treat", line, re.I):
        print("readme.ipynb:", line.strip())
print("Mentions of dopa, medicat, drug or treat in the readme:", len(re.findall(r"dopa|medicat|drug|treat", readme_text, re.I)))
print("Ground-truth columns:", list(gtB.columns), "\\n")
rows, BSUB = [], {}''')
setsrc(53, '''**Result: blocked (metadata_insufficient).** The levodopa filter cannot be formed: nqmitcsxpd
1.0.0 holds no medication records (its ground-truth columns are printed above and its readme does
not mention medication), while the paper's Table 6 implies that some subjects took levodopa. The
parts that can be formed are shown. With UPDRS-III below 20 and at least 500 keys and no levodopa
filter, every reading gives 61 subjects, 21 PD and 40 controls; the controls are within 38 +/- 3.8.
Under this attempt's assumed reading (ii), excluding the PD subjects of MIT-CS1PD, the counts are
54, 14 and 40, with 14 just outside 12 +/- 1.2; the de-novo set alone holds 14 PD subjects with
UPDRS-III below 20, all with at least 500 keys. The Group B claims below run on these 61 or 54
subjects, not the paper's 50.''')

# table8
sub(57, '''The
Group B subset itself differs from the paper's (group-b-subset).''', '''The
Group B subset itself differs from the paper's (group-b-subset, blocked): 61 or 54 subjects, not
50. O4 b keeps Group B latencies above 800 ms (10% of them, printed in the data check of Group B)
that Group A's training data never hold, as no Group A latency exceeds 800 ms, so O4 a is the
consistent reading; both are shown.''')

# fig9
sub(59, '''            F, df2, pv = tappy.welch_anova(r.p[g == 1], r.p[g == 0])
            rows.append({"grouping": grouping, "F": F, "df2": df2, "pval": pv})''',
'''            F, df2, pv = tappy.welch_anova(r.p[g == 1], r.p[g == 0])
            rows.append({"grouping": grouping, "F": F, "df2": df2, "pval": pv, "n group PD": int(g.sum()),
                         "n group non-PD": int((1 - g).sum())})''')
inserts[59] = [code('''# Random features through the same Group B pipeline: Group A and Group B features drawn at random
# (standard normal), the labels of the 53 and of the 61 subjects (no levodopa filter), O3 a, O9 a.
rngB = np.random.default_rng(seed_of("fig9-group-b-probabilities"))
yb61 = BSUB[("none", "a", "a")].pd.to_numpy()
DRB = [(rngB.standard_normal((len(y), len(tappy.FEATURES))), rngB.standard_normal((len(yb61), len(tappy.FEATURES))))
       for _ in range(N_NOISE)]


def noise_b(i):
    XA, XB = DRB[i]
    return tappy.train_all_predict(XA[:, :NH], XA[:, NH:], y, XB[:, :NH], XB[:, NH:], S8, False, "a")


rows = []
for r in Parallel(n_jobs=4)(delayed(noise_b)(i) for i in range(N_NOISE)):
    p = tappy.combine(np.nanmean(r["H"], axis=0), np.nanmean(r["L"], axis=0))
    g = (p >= 0.5).astype(int)
    fp = tappy.welch_anova(p[g == 1], p[g == 0]) if min(g.sum(), (1 - g).sum()) >= 2 else (np.nan,) * 3
    ft = tappy.welch_anova(p[yb61 == 1], p[yb61 == 0])
    rows.append({"predicted PD": int(g.sum()), "F predicted": fp[0], "p predicted": fp[2], "F true": ft[0], "p true": ft[2],
                 "acc": tappy.metrics(yb61, p)["acc"], "auc": tappy.metrics(yb61, p)["auc"]})
NZB = pd.DataFrame(rows)
print(f"Random features, {N_NOISE} draws: grouped by predicted class p < 0.01 in", int((NZB["p predicted"] < 0.01).sum()),
      "; F median", round(float(NZB["F predicted"].median()), 1), ", range", round(float(NZB["F predicted"].min()), 1), "to",
      round(float(NZB["F predicted"].max()), 1), "; grouped by true status p < 0.01 in", int((NZB["p true"] < 0.01).sum()),
      ", F at most", round(float(NZB["F true"].max()), 2), "; accuracy median", round(float(NZB.acc.median()), 1),
      "; AUC median", round(float(NZB.auc.median()), 3))''', ["claim:fig9-group-b-probabilities"])]
sub(60, '''The match rests on grouping by the predicted class, which is cut from the same probabilities.''',
'''The match rests on grouping by the predicted class, which is cut from the same probabilities: on
random features the same pipeline gives p < 0.01 in every draw grouped this way, with F above the
paper's 57.80, and never grouped by true status. Some matching readings have a denominator df
near 4 or 5, where one predicted group holds only a few subjects, and all use 54 or 61 subjects,
not the paper's 50. The match is therefore not evidence for the paper. The outcome follows the
criterion as written; the question of the predicted-class reading is put to a reader
(questions/adams-2017.yaml).''')

# abstract
sub(66, '''The two groups hold 114 subjects with 41 PD here (53 and 61; the paper
103 and 32).''', '''The two groups hold 114 subjects with 41 PD here (53 and 61; the paper
103 and 32), since the Group B subset could not be formed as the paper describes (group-b-subset,
blocked).''')

# summary
s = src(67)
s = s.replace("| fig7-group-a-probabilities | reproduced (seed sensitive; grouping by predicted class) |",
              "| fig7-group-a-probabilities | reproduced (seed sensitive; only grouped by predicted class, which gives a large F by construction) |")
s = s.replace("| group-b-subset | not reproduced |", "| group-b-subset | blocked (metadata_insufficient: no medication records) |")
s = s.replace("| fig9-group-b-probabilities | reproduced (grouping by predicted class) |",
              "| fig9-group-b-probabilities | reproduced (only grouped by predicted class, which gives a large F by construction) |")
s = s.replace('''The
claims that rest on a reading reproducing table7-fig6-group-a were judged under every reading, as
their criteria say when none does.''', '''Reading (ii) of
the levodopa filter, the PD subjects of MIT-CS1PD excluded, is this attempt's assumption. The
claims that rest on a reading reproducing table7-fig6-group-a were judged under every reading, as
their criteria say when none does.

Two outcomes are reproduced only by the letter of their criteria. Fig 7 and Fig 9 match only when
P_PD is grouped by the predicted class, which is cut from P_PD at 0.5; random features give a
significant F of the same size this way. Grouped by true status, Group A differs only under the
schemes in which test participants enter the fitting, and Group B never. Those schemes (O1 b, e-b
and c) reach accuracies near 80% and AUCs above 0.8 on random features, so their results on the
real data are biased upward; the schemes that keep training and test apart give about chance.''')
assert "blocked (metadata_insufficient: no medication" in s and "Two outcomes" in s
setsrc(67, s)

# imports for re/json in cell 1
sub(1, "import resource\n", "import json\nimport re\nimport resource\n")

# apply inserts from the bottom up
for i in sorted(inserts, reverse=True):
    for cell in reversed(inserts[i]):
        C.insert(i + 1, cell)
json.dump(nb, open(P, "w"), indent=1, ensure_ascii=False)
open(P, "a").write("\n")
print("ok", len(C))
PYEOF
cp reproduce_adams_2017.ipynb $TMPDIR/nb_backup.ipynb; head -c 300 reproduce_adams_2017.ipynb; tail -c 50 reproduce_adams_2017.ipynb | od -c | tail -3
```

```
{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "4ff4b9c8",
   "metadata": {},
   "source": [
    "# Reproducing Adams (2017) on PhysioNet tappy\n",
    "\n",
    "Paper. Adams WR (2017). High-accuracy detection of early Parkinson's Disease using multiple\n",
    "characteristics of finger mo0000040   o   r   m   a   t   _   m   i   n   o   r   "   :       5  \n
0000060   }  \n
0000062
```

**Agent calls Bash**

```bash
python $TMPDIR/edit.py && git diff --stat
```

```
ok 73
 entries/adams-2017/reproduce_adams_2017.ipynb | 292 +++++++++++++++++++++++---
 entries/adams-2017/tappy.py                   |  16 +-
 2 files changed, 279 insertions(+), 29 deletions(-)
```

**Agent calls Bash**

```bash
cd  && date -u && time python tools/entry.py all entries/adams-2017 2>&1 | tail -30
```

```
Thu Dec  3 03:32:41 UTC 2026
Installed kernelspec registry-adams-2017 in executed/adams-2017/.venv/share/jupyter/kernels/registry-adams-2017
0 error(s)
pass  reproduce_adams_2017.ipynb  (820 s)

real	13m47.796s
user	37m44.860s
sys	0m8.646s
```

**Agent calls Bash**

```bash
python - <<'E' > $TMPDIR/out.txt
import json;nb=json.load(open('executed/adams-2017/reproduce_adams_2017.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    print('=====',i,c['metadata'].get('tags'))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain') or o.get('traceback')
        if t: print(''.join(t))
E
wc -l $TMPDIR/out.txt; grep -n "Error\|Traceback" $TMPDIR/out.txt | head
```

```
591 /tmp/claude-1001/out.txt
```

**Agent calls Bash**

```bash
grep -n "=====" $TMPDIR/out.txt | sed -n 1,60p
```

```
1:===== 1 None
4:===== 3 ['sanity']
33:===== 5 ['finding-unlinked-users']
38:===== 7 ['finding-blank-impact']
56:===== 9 ['finding-repeated-rows']
69:===== 11 ['finding-timing-columns']
78:===== 14 ['sanity']
81:===== 16 ['claim:table3-all-participants']
98:===== 19 ['claim:table3-analysis-subset']
112:===== 22 ['sanity']
152:===== 23 None
155:===== 25 ['claim:table7-fig6-group-a']
205:===== 26 ['claim:table7-fig6-group-a']
218:===== 27 ['claim:table7-fig6-group-a']
222:===== 29 ['claim:table7-fig6-group-a']
243:===== 32 ['claim:fig7-group-a-probabilities']
280:===== 35 ['claim:latency-better-than-hold']
306:===== 38 ['claim:ensemble-better-than-single-models']
349:===== 41 ['claim:lda-improves-accuracy']
375:===== 44 ['claim:weight-1-2-optimal']
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 152,250p $TMPDIR/out.txt
```

```
===== 23 None
48 configurations x 5 seeds in 116 s; models that failed in every fold: 0; in at least one fold: 0; probabilities missing: 0 of 203520

===== 25 ['claim:table7-fig6-group-a']
Combinations: 192 ; with all four within tolerance: 0

Best 15 by accuracy, claim seed:
 O1 O2 O3 O4 O5  clean  sens   spec    acc   auc
  c  a  a  a  b   True  70.0 90.909 83.019 0.898
  c  a  a  b  b   True  70.0 90.909 83.019 0.898
e-b  b  a  a  b  False  75.0 86.667 81.333 0.888
e-b  b  a  b  b  False  75.0 86.667 81.333 0.888
e-b  b  b  a  b  False  75.0 86.667 81.333 0.888
e-b  b  b  b  b  False  75.0 86.667 81.333 0.888
  c  a  b  a  b  False  65.0 90.909 81.132 0.900
  c  a  b  b  b  False  65.0 90.909 81.132 0.900
  c  a  b  a  b   True  70.0 87.879 81.132 0.898
  c  a  b  b  b   True  70.0 87.879 81.132 0.898
  c  a  a  a  b  False  65.0 90.909 81.132 0.895
  c  a  a  b  b  False  65.0 90.909 81.132 0.895
[... 79 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 250,520p $TMPDIR/out.txt
```

```
a true status  a   0.7330 43.6603 0.3966
  b   predicted  a 301.0352 49.7943 0.0000
  b true status  b  29.2293 49.4264 0.0000
  c   predicted  a 224.7777 31.7468 0.0000
  c true status  b  38.8042 30.8558 0.0000
  d   predicted  b  43.8943 15.5738 0.0000
  d true status  b   3.9294 16.8199 0.0640
e-a   predicted  a 150.6541 36.6890 0.0000
e-a true status  a   0.7330 43.6603 0.3966
e-b   predicted  a 301.0352 49.7943 0.0000
e-b true status  b  29.2293 49.4264 0.0000

Readings with F within tolerance and p < 0.01:
                          cfg  O1 O2  grouping  n group PD  n group non-PD       F     df2   p
 (a, True, True, True, False)   a  a predicted          15              38 91.6736 33.4334 0.0
 (a, True, True, True, False) e-a  a predicted          15              38 91.6736 33.4334 0.0
(a, True, False, True, False)   a  a predicted          15              38 91.6736 33.4334 0.0
(a, True, False, True, False) e-a  a predicted          15              38 91.6736 33.4334 0.0

Reading O1-O5 a, clean: [{'grouping': 'true status', 'F': 0.733, 'df2': 43.6603, 'p': 0.3966}, {'grouping': 'predicted', 'F': 108.2667, 'df2': 34.6659, 'p': 0.0}]
[... 251 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 520,591p $TMPDIR/out.txt
```

```
Combinations: 256 ; all four within tolerance: 0
O2 O3 O4 O5  clean O7 O9          levodopa  n  TP  FN  TN  FP   sens  spec    acc   auc
 a  b  a  b   True  b  b CS1PD PD excluded 54   1  13  40   0  7.143 100.0 75.926 0.518
 a  a  a  b   True  b  b CS1PD PD excluded 54   1  13  40   0  7.143 100.0 75.926 0.514
 b  b  a  b   True  b  b CS1PD PD excluded 54   2  12  38   2 14.286  95.0 74.074 0.518
 b  a  a  b   True  b  b CS1PD PD excluded 54   2  12  38   2 14.286  95.0 74.074 0.514
 b  b  a  b  False  a  b CS1PD PD excluded 54   1  13  39   1  7.143  97.5 74.074 0.457
 b  a  a  b  False  a  b CS1PD PD excluded 54   1  13  39   1  7.143  97.5 74.074 0.436
 a  b  a  b   True  a  b CS1PD PD excluded 54   0  14  39   1  0.000  97.5 72.222 0.525
 b  b  a  b   True  a  b CS1PD PD excluded 54   2  12  37   3 14.286  92.5 72.222 0.525
 a  a  a  b   True  a  b CS1PD PD excluded 54   0  14  39   1  0.000  97.5 72.222 0.520
 b  a  a  b   True  a  b CS1PD PD excluded 54   2  12  37   3 14.286  92.5 72.222 0.520
 a  b  a  b  False  a  b CS1PD PD excluded 54   0  14  39   1  0.000  97.5 72.222 0.457
 b  b  a  b  False  b  b CS1PD PD excluded 54   1  13  38   2  7.143  95.0 72.222 0.455

Range: sens 0.0 to 76.2 ; spec 30.0 to 100.0 ; acc 44.3 to 75.9 ; AUC 0.364 to 0.635

Reading O2-O9 a, clean, no levodopa filter: {'n': 61, 'TP': 7, 'FN': 14, 'TN': 27, 'FP': 13, 'sens': 33.333333333333336, 'spec': 67.5, 'acc': 55.73770491803279, 'auc': 0.5416666666666666}
Share predicted PD over all combinations, median: 0.279
seed 3648727982: max acc 75.9, max AUC 0.635, combos within 0
[... 51 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json;nb=json.load(open('entries/adams-2017/reproduce_adams_2017.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    if c['cell_type']=='markdown' and s.startswith('**Result'):
        print('=====',i); print(s)
E
```

```
===== 17
**Result: reproduced.** The 217 users with keystrokes hold 162 with PD and 55 without, of the PD
70 Medium and 24 Severe, as Table 3 gives, and 64 Mild (68 with the four empty Impact fields
counted as Mild), within the tolerance either way. Gender (116 and 101), PD tremors (97) and
sidedness (49, 60, 53) match Table 3 too. The 227 user files give 169 PD and 58 without.
===== 20
**Result: reproduced, resting on an assumption.** With the empty Impact field of one PD participant
(3MZWDTW7CC) counted as Mild, every count matches Table 3 exactly when keystrokes are counted as all
parsed rows (O6 a) or as the rows left after `clean` (O6 b): 53 participants, 20 PD, 33 controls,
26 male and 27 female, 10 PD with tremors, sidedness 7, 8 and 5. Counting letter keys only gives
51 (31 controls, 24 male), also within tolerance. Counting only an explicit 'Mild' gives 52 (19 PD), with 4 PD of no
sidedness, outside the tolerance of 0.5 on that count. The assumption follows Table 3's own count
of 68 Mild participants among the 217, which needs the four empty fields counted as Mild. The rest
of the notebook uses the 53.
===== 30
**Result: not reproduced.** None of the 192 combinations is within tolerance under any of the five
seeds, nor under seeds 0 to 9. The best under the claim seed is O1 c (fitted on 65%, scored on all
53, training participants included) with O5 b and `clean`: sensitivity 70%, specificity 90.9%,
accuracy 83.0%, AUC 0.90. Sensitivity is at most 75% in any combination under the claim seed.
Readings that keep training and test apart give much less: O1 a at most 58.5% accuracy (AUC
[... 116 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit2.py <<'PYEOF'
import json
P = 'entries/adams-2017/reproduce_adams_2017.ipynb'
nb = json.load(open(P)); C = nb['cells']
def src(i): return ''.join(C[i]['source'])
def setsrc(i, s): C[i]['source'] = s.splitlines(keepends=True)
def sub(i, old, new):
    s = src(i); assert s.count(old) == 1, (i, old[:70]); setsrc(i, s.replace(old, new))

sub(30, '''O1 b, e-b and c give accuracies of about 77% to 81% (median of 20 draws) and AUCs of about 0.82
to 0.84, as high as their results on the real features, and some random draws even meet all four
tolerances of this claim under O1 b or e-b. Only O1 a, e-a and d keep training and test apart; on
the real features they give about chance (median accuracy near 50%), as random features do.''',
'''O1 b, e-b and c give median accuracies of 78% to 81% over 20 draws (at most 92.5%) and median
AUCs of 0.86 to 0.87, as high as their results on the real features (medians 74.5% to 77.4%, AUC
0.84 to 0.87), and one random draw meets all four tolerances of this claim under O1 b and e-b.
Only O1 a, e-a and d keep training and test apart; on the real features they give about chance or
less (median accuracy 42% to 54%, AUC 0.44 to 0.49), as random features do (52% to 53%, AUC 0.50
to 0.52).''')
sub(33, '''on random features (table7 section)
every reading grouped this way gives p < 0.01, with F of the same size as the paper's.''',
'''on random features (table7 section)
118 of 120 readings grouped this way give p < 0.01, with a median F of 131, above the paper's 86.71.''')
sub(33, '''F is significant only
under O1 b, e-b and c, the schemes that random features show to be biased upward.''',
'''F is significant only
under O1 b, e-b and c, the schemes that random features show to be biased upward: on random
features those schemes give p < 0.01 grouped by true status in 19 or 20 of 20 draws, with F up to
89.6.''')
sub(48, "(23 of 27 features at\nexactly 62.3%)", "(24 of 27 features at\nexactly 62.3%)")
sub(51, '''With all keystrokes the same settings give 50.9% (claim seed of table7-fig6-group-a).''',
'''With all keystrokes the same settings give 50.9% (claim seed of table7-fig6-group-a). File order
is not time order (the rows of 52 of the 53 participants are not in time order), and the N above
counts space keys; taking the first N letter keys in time order gives accuracy 56.6% to 67.9%
(N = 2000) and 54.7% to 62.3% (N = 500) over the five seeds, sensitivity at most 55%, also far
below 90%.''')
sub(60, '''accuracy ranges from 37.7% to 75.9% and AUC from 0.357 to 0.688 (at most 77.8% and 0.693 over the
five seeds). The highest accuracies come from calling nearly every subject non-PD (1 to 3 of 14 PD
detected).''', '''accuracy ranges from 44.3% to 75.9% and AUC from 0.364 to 0.635 (at most 77.8% and 0.661 over the
five seeds). The highest accuracies come from calling nearly every subject non-PD (0 to 2 of 14 PD
detected).''')
setsrc(64, '''**Result: reproduced.** Grouped by predicted class (reading b), 9 of 256 readings give p < 0.01
with F within 57.80 +/- 5.78 under the claim seed, and 4 to 9 under each of the five seeds; all of
them on rows as recorded. Grouped by true status (reading a, as the Fig 9 legend labels the
groups), no reading reaches p < 0.01: F is at most 6.38 (smallest p 0.014), and 0.28 (p = 0.60)
under the default readings. The match rests on grouping by the predicted class, which is cut from
the same probabilities: on random features the same pipeline gives p < 0.01 in all 20 draws
grouped this way, with F from 68 to 349, and in none grouped by true status. The matching readings
have denominator df from 12.5 to 44.3 and predicted groups of 10 to 24 subjects, and all use 54 or
61 subjects, not the paper's 50. The match is therefore not evidence for the paper. The outcome
follows the criterion as written; the question of the predicted-class reading is put to a reader
(questions/adams-2017.yaml).''')
sub(70, '''sensitivity (76.8%) and AUC (0.79) stay
below the tolerances; only specificity (95.5%) would be within.''', '''sensitivity (75.6%) and AUC (0.77) stay
below the tolerances; only specificity (95.5%) would be within.''')
json.dump(nb, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n")
PYEOF
python $TMPDIR/edit2.py && echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cat entries/adams-2017/README.md; ls questions/ | grep adams; sed -n 1,60p questions/README.md; ls questions | head -3; cat questions/$(ls questions | grep -v README | head -1) | head -40
```

```
# Adams (2017) from PhysioNet tappy

Tests the findings of [Adams (2017)](https://doi.org/10.1371/journal.pone.0188226) on
[PhysioNet tappy 1.0.0](https://physionet.org/content/tappy/1.0.0/), the Tappy keystroke logs of
the paper's Group A, with the paper's independent test set, the neuroQWERTY MIT-CSXPD dataset
([PhysioNet nqmitcsxpd 1.0.0](https://physionet.org/content/nqmitcsxpd/1.0.0/)), as an outside
input.

| Claim | Outcome |
|---|---|
| Complete cohort of Table 3 (217 participants, 162 PD) | Reproduced |
| Analysis subset of Table 3 (53 participants, 20 PD) | Reproduced, resting on an assumption |
| 100% sensitivity, specificity and accuracy on Group A (Table 7, Fig 6) | Not reproduced |
| Welch ANOVA of Group A probabilities (Fig 7) | Reproduced, seed sensitive |
| Latency features more accurate than Hold features | Not reproduced |
| Ensemble better than single models | Not reproduced |
| LDA improves accuracy | Not reproduced |
| Weight 1.2 optimal | Not reproduced |
| Individual features unreliable | Not reproduced |
| Group B subset (50 subjects, 12 PD) | Not reproduced |
[... 83 more lines not kept]
```

**Agent calls Bash**

```bash
grep -l "physionet" questions/*.yaml | head -3; grep -h "^dataset" questions/*.yaml | sort | uniq -c | sort -rn | head; grep -n "question" tools/entry.py | head
```

```
1 dataset: zenodo:3924718
      1 dataset: crcns:pvc-9
      1 dataset: crcns:pvc-12
      1 dataset: crcns:pag-1
      1 dataset: crcns:ofc-3
      1 dataset: crcns:hc-27
      1 dataset: crcns:hc-20
      1 dataset: crcns:hc-12
      1 dataset: crcns:fcx-3
      1 dataset: crcns:fcx-2
```

**Agent calls Bash**

```bash
cat papers/datasets/adams-2017.yaml; grep -rn "questions" tools/*.py | head
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1371/journal.pone.0188226
title: High-accuracy detection of early Parkinson's Disease using multiple characteristics of finger movement
  while typing
datasets:
- archive: physionet
  id: tappy
  relation: primary
tools/agent_run.py:203:               "questions": paper_records.questions_file(key).relative_to(ROOT).as_posix(),
tools/build_site.py:271:    """A kind of record (claims, questions) with the datasets each is about: a paper's own file,
tools/build_site.py:564:    (papers/manifest.yaml), each claims file's last check, and each attempt's open questions."""
tools/build_site.py:567:    checks, questions, items, paper_checks, paper_questions = {}, {}, {}, {}, {}
tools/build_site.py:569:    paper_key = lambda path: path.stem if path.parent.name in ("claims", "questions") else path.parent.name
tools/build_site.py:581:    for path, keys in record_files("questions"):
tools/build_site.py:583:        q = q.get("questions", []) if isinstance(q, dict) else q
tools/build_site.py:586:            questions[key] = n_open
tools/build_site.py:588:        paper_questions[paper_key(path)] = paper_questions.get(paper_key(path), 0) + n_open
tools/build_site.py:589:    return {"papers": {key_of_dir(str(k)): v for k, v in papers.items()}, "checks": checks, "questions": questions,
```

**Agent calls Bash**

```bash
head -8 questions/bech-2026.yaml questions/bellvila-2026.yaml
```

```
==> questions/bech-2026.yaml <==
dandiset: "001847"
paper: doi:10.7554/elife.109717
questions:
- claim: fig2d-auditory-a1-frontal
  asked: 2026-11-04
  question: The opening comment's null (i) for the opto map shuffles the block labels of whole blocks
    and recomputes ΔP(Lick) against the control trials. Under that null the laser trials keep their
    outcomes and only their context labels move, so an effect of the laser that is shared by both

==> questions/bellvila-2026.yaml <==
dandiset: "001678"
paper: doi:10.1162/imag.a.1066
questions:
- claim: efield-20min-median
  asked: 2026-11-03
  question: >-
    Does the claims file read Methods 2.8 right in listing reading (i), each neighbour pair, for the
    "maximal electric fields in both directions"? The phrase reads most literally as reading (ii),
```

**Agent**

Now the questions file.

**Agent calls Write**

```json
{
 "file_path": "questions/adams-2017.yaml",
 "content": "# Questions from attempt adams-2017-01 (author revision after verifier round 1, 2026-12-03) about\n# the claims file claims/adams-2017.yaml. Each is asked under docs/protocol.md, \"Hand over for\n# verification\", on a point the verifier reported. The attempt applied the criteria as written.\ndataset: physionet:tappy\npaper: doi:10.1371/journal.pone.0188226\nquestions:\n- claim: fig9-group-b-probabilities\n  asked: 2026-12-03\n  question: The criterion lets the Welch ANOVA group the Group B subjects by (a) true status or (b)\n    predicted class, and counts a match under either. The Results sentence speaks of \"the\n    classification probabilities\" and the Fig 9 legend labels the groups PD and non-PD, which reads\n    as true status; Group A's text groups by predicted class, but there every participant was\n    classified correctly, so the two coincide. Should reading (b) be dropped for Group B, where\n    predicted and true classes differ?\n  passage: Results and discussion, Group B Participants, paragraph 2, \"A one-way ANOVA showed a\n    significant difference between the classification probabilities at the p < 0.01 level [Welch's\n    F(1, 18.465) = 57.80, p < 0.001]\"; Fig 9 legend.\n  why: Grouping by predicted class cuts P_PD at 0.5 and then compares P_PD on the two sides, so it\n    gives a large F by construction. In the notebook random features give p < 0.01 in all 20 draws\n    grouped this way, with F from 68 to 349. The claim is reproduced only under reading (b), 9 of\n    256 readings; under reading (a) no reading reaches p < 0.01, which would make it not reproduced.\n- claim: fig7-group-a-probabilities\n  asked: 2026-12-03\n  question: The criterion counts a match when P_PD is grouped by predicted class, as the Results\n    text does. Where the classification is not perfect, that test is significant by construction.\n    Should the criterion require the true-status grouping, which the Fig 7 legend uses and which\n    coincides with the predicted one only when every participant is classified correctly, or count\n    the predicted-class grouping only under a reading that reproduces table7-fig6-group-a?\n  passage: Results and discussion, Group A Participants, paragraph 2, \"There was a significant\n    difference between them at the p < 0.01 level [Welch's F(1, 12.224) = 86.71, p < 0.001]\"; Fig 7\n    legend.\n  why: The claim is reproduced only grouped by predicted class (4 of 384 readings under the claim\n    seed, 0 to 20 over the five seeds); random features give p < 0.01 in 118 of 120 such readings.\n    Grouped by true status it is significant only under the schemes that let test participants into\n    the fitting, which random features also pass, and under O1 a F is at most 0.73. Requiring the\n    true-status grouping under an unbiased scheme would make it not reproduced.\n"
}
```

```
File created successfully at: questions/adams-2017.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
grep -l "verifications:" attempts/*.yaml | head -3; grep -n "verifications\|proposed" docs/*.md | grep -v protocol.md | head -20
```

```
attempts/allen-2026-01.yaml
attempts/alonso-2020-01.yaml
attempts/amjad-2025-01.yaml
docs/badges.md:295:| `api/attempts/<id>.json` | One attempt in full, as its page shows it: each claim's outcome with its notes, the findings about each dataset, the verifications and the transcripts. |
docs/design.md:201:claims/<dandiset>/<doi-slug>.yaml the claims proposed for one target
docs/design.md:266:Each has a proposed default, used until decided otherwise.
docs/outside-runs.md:27:5. **verifier-3, author-revise-3**: a third round, when the second revision proposed changes of outcome.
docs/pilot-notes.md:65:  with; the final revision records a proposed change in the notes instead.
docs/pilot-notes.md:115:- **A third round settles proposed changes.** A change of outcome found
docs/pilot-notes.md:116:  after the last round goes under a new `proposed` field. When there is one,
docs/pipeline.md:19:| 6 | Verification | yes | agents (verifier rounds, revisions), `papers` environment | the record's verifications |
docs/pipeline.md:178:and its verifications, the merge, a deprecation. The runner's queue holds only
docs/queue.md:5:The record stays where it is: claims, attempts, entries and verifications are files in this repository, and each run is a GitHub Actions job ([pipeline.md](https://github.com/encorescience/encore-protocol/blob/main/docs/pipeline.md)). The queue is how runs are asked for, ordered and reported on.
```

**Agent calls Bash**

```bash
ls schemas 2>/dev/null; grep -rn "verifications" schemas/ 2>/dev/null | head; awk '/^verifications:/,0' attempts/allen-2026-01.yaml | head -60
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
schemas/attempt.schema.json:400:    "verifications": {
verifications:
- date: '2026-11-25'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: The first executed notebook with the conclusion cells and the summary removed, the helper module
    and the claims file, with the paper's full text. The verifier checked the Dryad file list for the blocked
    claims and tested the statistics helpers (dunnett_t3, welch_anova) against independent checks. It had no
    attempt record and took the claims from the claims file. Its report is transcripts/allen-2026/verifier-1-report.md.
  results:
  - claim: fig1b-metabolic-rate
    agrees: true
    outcome: reproduced
    reason: Means 16.88, 18.93 and 23.88, and +41.5%, are all within tolerance. ANOVA p = 0.0375; Tukey control
      vs chronic p = 0.030, the acute-OA pairs 0.64 and 0.17. The deposit has 26 squid, while the paper's ANOVA
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json;s=json.load(open('schemas/attempt.schema.json'))
print(json.dumps(s['properties']['verifications'],indent=1)[:4000])
print(json.dumps(s['properties']['outcomes']['items']['properties'].get('blocked_by'),indent=1)[:800])
E
grep -n "transcripts/adams" -r transcripts/adams-2017/ 2>/dev/null | head -2; ls transcripts/adams-2017
```

```
{
 "type": "array",
 "items": {
  "type": "object",
  "additionalProperties": false,
  "required": [
   "date",
   "kind",
   "by",
   "results"
  ],
  "properties": {
   "date": {
    "type": "string",
    "format": "date"
   },
   "kind": {
    "enum": [
     "agent",
     "person",
[... 110 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml
a=yaml.safe_load(open('attempts/adams-2017-01.yaml'))
print([ (o['claim'], o['outcome']) for o in a['outcomes']])
E
grep -n "proposed\|blocked_by" schemas/attempt.schema.json | head
```

```
[('table3-all-participants', 'reproduced'), ('table3-analysis-subset', 'reproduced'), ('table7-fig6-group-a', 'not_reproduced'), ('fig7-group-a-probabilities', 'reproduced'), ('latency-better-than-hold', 'not_reproduced'), ('ensemble-better-than-single-models', 'not_reproduced'), ('lda-improves-accuracy', 'not_reproduced'), ('weight-1-2-optimal', 'not_reproduced'), ('individual-features-unreliable', 'not_reproduced'), ('group-b-subset', 'not_reproduced'), ('table8-fig8-group-b', 'not_reproduced'), ('fig9-group-b-probabilities', 'reproduced'), ('table9-better-than-clinicians', 'not_reproduced'), ('under-400-words-sufficient', 'not_reproduced'), ('abstract-two-groups-combined', 'not_reproduced')]
261:          "blocked_by": {
317:          "proposed": {
334:              "blocked_by": {
365:                "blocked_by",
```

**Agent**

Now editing the record, claim by claim.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/adams-2017-01.yaml",
 "old_string": "    accuracy 50.9%, AUC 0.44. O4 changes nothing, as no latency in the files exceeds 800 ms.\n  deviations:\n  - The 2017 scikit-learn defaults (O3 b) are set by hand on scikit-learn 1.9.1 (liblinear logistic\n    regression, 10 trees, gamma 'auto'), as 0.18 or 0.19 cannot be installed on Python 3.13.",
 "new_string": "    accuracy 50.9%, AUC 0.44. O4 changes nothing, as no latency in the files exceeds 800 ms. On 20\n    draws of random features the same schemes give median accuracies of 78% to 81% (at most 92.5%)\n    and median AUCs of 0.86 to 0.87 under O1 b, e-b and c, and one draw meets all four tolerances\n    under O1 b and e-b; under O1 a, e-a and d they give 52% to 53% (AUC 0.50 to 0.52). The schemes\n    in which test participants enter the fitting are therefore biased upward, and on the real data\n    the schemes that keep training and test apart give about chance (median accuracy 42% to 54%).\n    No model fit failed in any fold with LDA.\n  deviations:\n  - The 2017 scikit-learn defaults (O3 b) are set by hand on scikit-learn 1.9.1 (liblinear logistic\n    regression, 10 trees, gamma 'auto'), as 0.18 or 0.19 cannot be installed on Python 3.13. Two\n    known gaps remain. In 0.19.2 QDA warned \"Variables are collinear\" and went on, giving NaN or\n    degenerate probabilities where a class covariance is singular (sklearn/discriminant_analysis.py,\n    _decision_function, S ** (-0.5)); 1.9.1 raises, and the failed fit is left out of the mean. This\n    matters only without LDA (lda-improves-accuracy), as with LDA's single component no fit failed.\n    SVC and NuSVC with probability=True use libsvm's internal Platt scaling in both versions. No run\n    under 0.19 was made."
}
```

```
The file attempts/adams-2017-01.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/adams-2017-01.yaml",
 "old_string": "    true status F is at most 38.8 (O1 c), and under O1 a at most 0.73 (p = 0.40). The claim's\n    statement says the probabilities differ between predicted groups, which holds; that they\n    separate PD from non-PD participants does not hold in cross-validation.",
 "new_string": "    true status F is at most 38.8 (O1 c), and under O1 a at most 0.73 (p = 0.40). The matching\n    readings have predicted groups of 15 and 38. The match is not evidence for the paper. Grouping by\n    predicted class cuts P_PD at 0.5 and compares P_PD on the two sides, so a large F follows by\n    construction; on 20 draws of random features 118 of 120 readings grouped this way give p < 0.01\n    (median F 131). Grouped by true status the real data differ only under O1 b, e-b and c, where\n    random features also give p < 0.01 in 19 or 20 of 20 draws (F up to 89.6). The claim's statement\n    says the probabilities differ between predicted groups, which holds by construction; that they\n    separate PD from non-PD participants does not hold in cross-validation. The outcome follows the\n    criterion as written; whether the predicted-class grouping should count is asked of a reader\n    (questions/adams-2017.yaml)."
}
```

```
The file attempts/adams-2017-01.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/adams-2017-01.yaml",
 "old_string": "    accuracy, which the statement also says; the paper's test for that difference is not named and\n    was not run.",
 "new_string": "    accuracy, which the statement also says; the paper's test for that difference is not named and\n    was not run. The 4 readings where the condition holds are all under O1 c (O2 a, O3 a, rows as\n    recorded with O5 a, ensemble 79.2% against a mean single model of 75.7%, or cleaned rows with O5\n    b, 83.0% against 81.6%), the scheme that scores the participants it was trained on and that\n    random features show to be biased upward. If one reading were enough these would count; the\n    criterion does not say, and the mean ensemble is below the mean single model."
}
```

```
The file attempts/adams-2017-01.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/adams-2017-01.yaml",
 "old_string": "    failed in every fold in 436 of 480 group fits and in at least one fold in 476; the ensemble then\n    averages the other seven models.",
 "new_string": "    failed in every fold in 436 of 480 group fits and in at least one fold in 476; the ensemble then\n    averages the other seven models, so the arm without LDA is in effect a seven-model ensemble. With\n    LDA no model failed in any fold."
}
```

```
The file attempts/adams-2017-01.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/adams-2017-01.yaml",
 "old_string": "    regression). No single feature detects PD reliably, as the statement says, but the full ensemble\n    does not either.",
 "new_string": "    regression). No single feature detects PD reliably, as the statement says, but the full ensemble\n    does not either. As the ensemble is below the majority class, the comparison cannot tell features\n    apart; logistic regression on one feature gives exactly the majority-class accuracy for 24 of 27\n    features."
}
```

```
The file attempts/adams-2017-01.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/adams-2017-01.yaml",
 "old_string": "    (N = 500). None reaches 90%. With all keystrokes the same settings give 50.9%.\n  deviations:\n  - Assumption. The first N keystroke rows are taken from the cleaned rows in file order (all keys,\n    space included); the criterion names O1 to O5 a, and the cleaning is chosen as for\n    individual-features-unreliable.",
 "new_string": "    (N = 500). None reaches 90%. With all keystrokes the same settings give 50.9%. File order is not\n    time order (the rows of 52 of the 53 participants are not in time order); taking the first N\n    letter keys in time order gives accuracy 56.6% to 67.9% (N = 2000) and 54.7% to 62.3% (N = 500)\n    over the five seeds, sensitivity at most 55%.\n  deviations:\n  - Assumption. The first N keystroke rows are taken from the cleaned rows in file order (all keys,\n    space included); the criterion names O1 to O5 a, and the cleaning is chosen as for\n    individual-features-unreliable. File order is not time order and N counts space keys, so the\n    first N letter keys in time order are run as a variant; the outcome is the same."
}
```

```
The file attempts/adams-2017-01.yaml has been updated successfully.
```

**Agent**

Now the Group B outcomes.

**Agent calls Bash**

```bash
grep -n "claim: group-b-subset" -A 60 attempts/adams-2017-01.yaml | grep -n "claim: table9"
```

```
52:251-- claim: table9-better-than-clinicians
```

**Agent calls Read**

```json
{
 "file_path": "attempts/adams-2017-01.yaml",
 "offset": 198,
 "limit": 55
}
```

```
198	    names for under-400-words-sufficient, with cleaned rows because the raw hold times include
199	    values near minus one day.
200	- claim: group-b-subset
201	  outcome: not_reproduced
202	  notebook: reproduce_adams_2017.ipynb
203	  output: claim:group-b-subset
204	  measured: [61, 21, 40]
205	  notes: nqmitcsxpd 1.0.0 holds 85 subjects (MIT-CS1PD 18 PD and 13 controls, two recordings each;
206	    MIT-CS2PD 24 PD and 30 controls, one recording). It holds no medication records. With UPDRS-III
207	    below 20 and at least 500 keystrokes, every reading of O6 and O7 gives 61 subjects, 21 PD and 40
208	    controls (measured, no levodopa filter). Excluding the PD subjects of MIT-CS1PD, whose readme
209	    calls MIT-CS2PD the de-novo set, gives 54, 14 PD and 40 controls. The de-novo set alone holds 14
210	    PD subjects with UPDRS-III below 20, all with at least 667 kept keys, so no levodopa filter
211	    that keeps untreated subjects reaches 12 +/- 1.2. The controls (40) are within 38 +/- 3.8.
212	    Question for the paper's author, how levodopa status was known for Group B and which 12 PD
213	    subjects were kept.
214	  deviations:
215	  - The levodopa filter cannot be read from the dataset, which has no medication records; it is run
216	    as not applied and as the PD subjects of MIT-CS1PD excluded.
217	- claim: table8-fig8-group-b
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
p='attempts/adams-2017-01.yaml'
L=open(p).read().split('\n')
start=L.index('- claim: group-b-subset'); end=L.index('- claim: table9-better-than-clinicians')
new='''- claim: group-b-subset
  outcome: blocked
  blocked_by: metadata_insufficient
  notebook: reproduce_adams_2017.ipynb
  output: claim:group-b-subset
  notes: The levodopa filter cannot be formed. nqmitcsxpd 1.0.0 holds 85 subjects (MIT-CS1PD 18 PD
    and 13 controls, two recordings each; MIT-CS2PD 24 PD and 30 controls, one recording) and no
    medication records; its ground-truth columns are pID, gt, updrs108, afTap, sTap, nqScore,
    typingSpeed and the file names, and its readme.ipynb names MIT-CS2PD the "De-Novo Parkinson's
    Disease dataset" and does not mention medication. The paper's Table 6 says "Those participants
    on LDopa had not taken it for 18 hours prior to the test", so some subjects took levodopa. The
    parts that can be formed are shown. With UPDRS-III below 20 and at least 500 keystrokes, and no
    levodopa filter, every reading of O6 and O7 gives 61 subjects, 21 PD and 40 controls; the
    controls are within 38 +/- 3.8. Under the attempt's assumed reading that excludes the PD
    subjects of MIT-CS1PD the counts are 54, 14 PD and 40 controls, with 14 just outside 12 +/- 1.2.
    The de-novo set alone holds 14 PD subjects with UPDRS-III below 20, all with at least 667 kept
    keys. Question for the paper's author, how levodopa status was known for Group B and which 12 PD
    subjects were kept.
  deviations:
  - The levodopa filter cannot be read from the dataset, which has no medication records. To run
    the Group B claims it is run as not applied and as the PD subjects of MIT-CS1PD excluded. The
    second reading is this attempt's assumption, not the paper's. It takes "De-Novo" in the readme
    to mean untreated and assumes that every MIT-CS1PD PD subject took levodopa.
- claim: table8-fig8-group-b
  outcome: not_reproduced
  notebook: reproduce_adams_2017.ipynb
  output: claim:table8-fig8-group-b
  measured: [7.1, 100.0, 75.9, 0.518]
  notes: None of the 256 combinations (O2, O3, O4, O5, O7, O9, cleaning, two levodopa readings) is
    within tolerance under any of the five seeds. Accuracy ranges from 44.3% to 75.9% and AUC from
    0.364 to 0.635 (at most 77.8% and 0.661 over the five seeds), sensitivity at most 76.2%. The
    measured values are the best combination by accuracy (O2 a, O3 b, O4 a, O5 b, cleaned rows, O7 b,
    O9 b, MIT-CS1PD PD excluded, 1 of 14 PD and 40 of 40 controls); the highest accuracies come from
    calling nearly every subject non-PD. Under O2 to O9 a with cleaned rows and no levodopa filter, 7
    of 21 PD and 27 of 40 controls are correct, sensitivity 33.3%, specificity 67.5%, accuracy 55.7%,
    AUC 0.54. The test set differs from the paper's (group-b-subset, blocked); since no reading
    reaches an AUC above 0.67, a different choice of the 12 PD subjects is unlikely to bring it to
    0.97. O4 b keeps Group B latencies above 800 ms (10.3% of them) that the Group A training data
    never hold, so O4 a is the consistent reading; both are run.
  deviations:
  - The Group B subset is not the paper's (61 or 54 subjects, 21 or 14 PD, against 50 and 12).
  - Group B keys are mapped by the touch-typing split of the letter keys (O8); other keys, including
    the Spanish ntilde, are dropped (9% of keys).
  - Rows whose press or release time is not positive (819 rows in 78 of the 116 files, press time
    near -1.4e9 s) are dropped before latencies are computed, as the dataset's loader nqDataLoader.py
    (sanityCheck) drops them. The first round kept them, which gave one latency of about 1.4e12 ms
    in most files under O4 b.
- claim: fig9-group-b-probabilities
  outcome: reproduced
  notebook: reproduce_adams_2017.ipynb
  output: claim:fig9-group-b-probabilities
  measured: 55.91
  seed_sensitive: false
  notes: Grouped by predicted class (reading b), 9 of 256 readings give p < 0.01 with F within 57.80
    +/- 5.78 under the claim seed of table8-fig8-group-b, and 4 to 9 under each of the five seeds;
    all of them on rows as recorded. The measured F is the first listed (O2 a, O3 a, O4 a, O5 a, O7
    a, O9 b, no levodopa filter, predicted groups of 13 and 48, denominator df 14.1, against the
    paper's 18.465). Grouped by true status (reading a, as the Fig 9 legend labels the groups), no
    reading reaches p < 0.01; F is at most 6.38 (smallest p 0.014), and 0.28 (p = 0.60) under the
    default readings. The match is not evidence for the paper. Grouping by predicted class cuts P_PD
    at 0.5 and compares P_PD on the two sides, so a large F follows by construction; on 20 draws of
    random features through the same pipeline it gives p < 0.01 in all 20, with F from 68 to 349,
    and grouping by true status in none. The matches also use 54 or 61 subjects, not 50. The outcome
    follows the criterion as written; whether the predicted-class grouping should count for Group B
    is asked of a reader (questions/adams-2017.yaml).
  deviations:
  - Uses the outputs and seeds of the table8-fig8-group-b run, on a Group B subset that differs from
    the paper's.'''.split('\n')
L[start:end]=new
open(p,'w').write('\n'.join(L))
E
grep -n "Bound\|76.8\|0.79" attempts/adams-2017-01.yaml
```

```
304:    best value of each measure over all readings of each group gives sensitivity 76.8% and AUC 0.79,
```

**Agent calls Bash**

```bash
sed -n 296,330p attempts/adams-2017-01.yaml
```

```
- claim: abstract-two-groups-combined
  outcome: not_reproduced
  notebook: reproduce_adams_2017.ipynb
  output: claim:abstract-two-groups-combined
  measured: [29.2, 67.1, 0.489]
  notes: The two groups hold 114 subjects with 41 PD here (53 and 61), against the paper's 103 and
    32. Under the default readings the mean of the two groups (reading a, measured) gives sensitivity
    29.2%, specificity 67.1%, AUC 0.49, and pooling (reading b) 29.3%, 67.1% and 0.49. Averaging the
    best value of each measure over all readings of each group gives sensitivity 76.8% and AUC 0.79,
    below tolerance, and specificity 95.5%, within it.
  deviations:
  - No reading reproduces table7-fig6-group-a or table8-fig8-group-b; the default readings are used,
    with the best values over all readings as a bound.
findings:
- kind: other
  about: data
  severity: major
  statement: 1.9% of the keystroke rows (178,486 of 9,316,024, in 93 users) repeat an earlier row of
    the same user in every field, the timestamp included to the millisecond. In user 0EA27ICBLF 80%
    of rows are repeats, and among the 53 participants of the analysis subset one user (VCFUOTMSKT)
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
p='attempts/adams-2017-01.yaml'
s=open(p).read()
old='''  notes: The two groups hold 114 subjects with 41 PD here (53 and 61), against the paper's 103 and
    32. Under the default readings the mean of the two groups (reading a, measured) gives sensitivity
    29.2%, specificity 67.1%, AUC 0.49, and pooling (reading b) 29.3%, 67.1% and 0.49. Averaging the
    best value of each measure over all readings of each group gives sensitivity 76.8% and AUC 0.79,
    below tolerance, and specificity 95.5%, within it.'''
new='''  notes: The two groups hold 114 subjects with 41 PD here (53 and 61), against the paper's 103 and
    32, as the Group B subset could not be formed as the paper describes (group-b-subset, blocked).
    Under the default readings the mean of the two groups (reading a, measured) gives sensitivity
    29.2%, specificity 67.1%, AUC 0.49, and pooling (reading b) 29.3%, 67.1% and 0.49. Averaging the
    best value of each measure over all readings of each group gives sensitivity 75.6% and AUC 0.77,
    below tolerance, and specificity 95.5%, within it.'''
assert s.count(old)==1; s=s.replace(old,new); open(p,'w').write(s)
E
tail -30 attempts/adams-2017-01.yaml
```

```
severity: minor
  statement: The project page calls the keystroke files comma separated; they are tab separated. It
    lists Hand as L or R and Direction as LL, LR, RL, RR and S for a space key; the files also hold
    Hand S and Direction SS. 834 of 9,316,858 lines do not parse, most of them two rows written into
    one line.
- kind: other
  about: data
  severity: minor
  statement: The keystroke dates run from 7 June 2016 to 5 March 2017; the paper gives the collection
    period as July 2016 to March 2017.
- kind: methods_unavailable
  statement: Question for the paper's author. How was the Group A performance of Table 7 computed
    (on the 35% test set, on all 53 after a 65:35 split, or out of fold in 10-fold cross-validation),
    and were imputation, scaling and LDA fitted before the data were split? What is the exact form of
    Eq 2, and which scikit-learn version was used? Under every reading run here the best Group A
    accuracy is 83% (AUC 0.90), reached only when test participants enter the fitting, and
    cross-validation with pre-processing inside the folds gives about chance.
- kind: methods_unavailable
  statement: Question for the paper's author. Were the keystroke rows cleaned before the features
    were computed (hold times of zero, negative or several seconds; rows repeated in every field)?
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
p='attempts/adams-2017-01.yaml'
s=open(p).read().rstrip('\n')
old='''    accuracy is 83% (AUC 0.90), reached only when test participants enter the fitting, and
    cross-validation with pre-processing inside the folds gives about chance.'''
new='''    accuracy is 83% (AUC 0.90), reached only when test participants enter the fitting, and
    cross-validation with pre-processing inside the folds gives about chance. The schemes that let
    test participants into the fitting give median accuracies of 78% to 81% on random features.'''
assert s.count(old)==1; s=s.replace(old,new)
s+='''
- kind: other
  about: paper
  statement: The Welch ANOVAs of Figs 7 and 9 compare P_PD between groups that, in the Group A
    text, are the predicted classes, cut from P_PD itself at 0.5. Such a test gives a large F
    whatever the features; on random features the notebook's pipeline gives p < 0.01 in 118 of 120
    Group A readings and in all 20 Group B draws grouped this way. It says nothing about PD unless
    every participant is classified correctly, and in Group B, where the paper's classification is
    not perfect (11 of 12 PD, 36 of 38 controls), the Fig 9 legend labels the groups PD and non-PD,
    so which grouping the F of 57.80 used is not clear.
verifications:
- date: '2026-12-03'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: Round 1. The first executed notebook with the conclusion cells and the summary removed, the
    helper module tappy.py and the claims file, with the paper's full text. The verifier re-ran parts of
    the analysis (evaluate and welch_anova on pure-noise features, a hand-written Welch ANOVA, synthetic
    separable data) and checked the nqmitcsxpd file list. It had no attempt record. Its report is
    transcripts/adams-2017/verifier-1-report.md.
  results:
  - claim: table3-all-participants
    agrees: true
    outcome: reproduced
    reason: Cell 16 gives 217 participants, 162 PD, 55 non-PD; Mild 64, Medium 70, Severe 24. All are
      within tolerance (Mild 64 against 68 +/- 6.8).
    response: No change.
  - claim: table3-analysis-subset
    agrees: true
    outcome: reproduced
    reason: Cell 18 gives 53 / 20 / 33, 26 M / 27 F, tremors 10, sidedness 7/8/5. This holds under O6 a
      and O6 b (after clean), with the stated assumption that an empty Impact field counts as Mild.
      Without that assumption "sided None" is 4 against 5 +/- 0.5, which fails. (Problem 10) The
      assumption is stated and fits Table 3 (68 = 64 + 4); the extra clean reading is stated, run both
      ways, and reasonable, since without it hold_R_mean reaches -5142 ms.
    response: No change; the record already marks the outcome as assumed.
  - claim: table7-fig6-group-a
    agrees: true
    outcome: not_reproduced
    reason: 0 of 192 combinations are within tolerance, for each of the 5 claim seeds and seeds 0 to 9.
      Best accuracy is 83 to 89% and best AUC 0.90 to 0.92, never with all four values >= 90. The honest
      out-of-sample scheme (O1 a) gives accuracy 50.9% and AUC 0.44. (Problem 2) Schemes b, c and e-b
      are biased upward; on noise features they gave 74 to 87% accuracy and AUC 0.81 to 0.93, the size
      of the notebook's best Group A results, and the notebook never says this. (C) A run under a real
      0.19 environment, or a note on the gaps (SVC Platt scaling, QDA warning rather than failing), and
      the per-fold failure count for the LDA grids, were not available.
    response: Added a section that runs the same schemes on 20 draws of random features. Under O1 b, e-b
      and c they give median accuracies of 78% to 81% and AUCs of 0.86 to 0.87, and one draw meets all
      four tolerances; the result text and notes now say these schemes are biased upward. The grid now
      prints fold-level failures (none with LDA). The O3 b deviation now names the known gaps (QDA in
      0.19.2 warned and gave NaN or degenerate probabilities, which matters only without LDA; Platt
      scaling is the same) and says no 0.19 run was made. Outcome unchanged.
  - claim: fig7-group-a-probabilities
    agrees: true
    outcome: reproduced
    reason: Reproduced, but the match is not evidence. 4 of 384 readings have p < 0.01 and F = 91.67,
      all grouped by predicted class, with df2 33.4 against the paper's 12.224. (Problem 1) Grouping by
      predicted class is circular; on pure-noise features it gave F = 83 to 127 with p near 0, while
      grouping by true status gave p of 0.28 to 0.83. The count swings from 0 to 20 across seeds, and
      the notebook does not point this out. Under the true-status grouping fig7 is significant only
      under the biased schemes. (C) The size of each predicted group is not printed and there is no
      noise baseline.
    response: The notebook now prints the predicted group sizes of the matching readings (15 and 38) and
      a noise baseline (118 of 120 readings grouped by predicted class give p < 0.01 on random features,
      median F 131; grouped by true status the biased schemes also give p < 0.01 on noise). The result
      text, notes and summary say the match is not evidence for the paper. The outcome is kept as the
      criterion gives it, as the verifier also does, and the question whether the predicted-class
      grouping should count is put to a reader in questions/adams-2017.yaml. A finding about the paper
      (number 11) records the circular test.
  - claim: latency-better-than-hold
    agrees: true
    outcome: not_reproduced
    reason: Latency is more accurate in only 30 of 96 readings (12 to 30 across the seeds), against Hold
      in 58. No reading reproduces table7, so the criterion needs every reading, and it fails.
    response: No change.
  - claim: ensemble-better-than-single-models
    agrees: true
    outcome: not_reproduced
    reason: The condition holds in 4 of 192 readings, all in the O1 c scheme. Mean ensemble accuracy is
      62.3, against 62.5 for the mean single model and 68.9 for the best single model. (Problem 5) The
      criterion does not say whether one reading is enough; if it were, the 4 readings in scheme c, which
      scores its own training rows, would technically count. (C) The 4 readings are not listed.
    response: The notebook now lists the 4 readings (all O1 c, O2 a, O3 a), and the result text and
      notes say that if one reading sufficed they would count but come from a scheme biased upward.
      Outcome unchanged.
  - claim: lda-improves-accuracy
    agrees: true
    outcome: not_reproduced
    reason: Accuracy with LDA is higher in 68 of 192 readings and lower in 118, the same pattern for all
      5 seeds. (Problem 6) Without LDA, QDA fails in 436 of 480 model groups, so the no-LDA arm is
      effectively a 7-model ensemble, and the notebook does not say so when it makes the comparison.
    response: The result text and notes now say the arm without LDA is in effect a seven-model ensemble,
      and the cell prints that with LDA no fit failed in any fold. Outcome unchanged.
  - claim: weight-1-2-optimal
    agrees: true
    outcome: not_reproduced
    reason: Wt = 1.2 is optimal in 16 of 192 readings (range a) and 34 of 192 (range b). Mean accuracy
      peaks at Wt 0.5 to 0.8.
    response: No change.
  - claim: individual-features-unreliable
    agrees: true
    outcome: not_reproduced
    reason: The full ensemble scores 43.4%, below the 62.3% majority class, so every feature reaches it
      under reading (b) and most do under (a); the best single feature is hold_R_kurt at 73.6%. (Problem
      4) Because the baseline is below chance the comparison cannot discriminate; logistic regression on
      single features mostly predicts the majority class.
    response: The cell now counts the features whose logistic accuracy equals the majority class (24 of
      27), and the result text and notes say the comparison cannot tell features apart. Outcome
      unchanged.
  - claim: group-b-subset
    agrees: false
    outcome: blocked
    reason: 'Blocked: metadata_insufficient. The archive holds no medication field and the project page
      lists none, while Table 6 implies some subjects took levodopa. The testable parts give controls 40
      (within 38 +/- 3.8) and mild PD with >= 500 keys 21; under the "CS1PD PD excluded" reading 54 /
      14 / 40, 14 just outside 12 +/- 1.2. (Problem 3) That reading rests on an unquoted line in the
      readme ("De-Novo") and assumes every CS1PD PD subject took levodopa, an assumption the notebook
      does not mark. The claim should be recorded as blocked, not as not reproduced.'
    response: Changed to blocked (metadata_insufficient), as the verifier says; the dataset has no
      medication records, so the filter the criterion names cannot be formed. The notebook now quotes
      the readme line from readme.ipynb (checked against SHA256SUMS.txt), shows that the readme does not
      mention medication, and marks reading (ii) as this attempt's assumption in the text, notes and
      deviations.
  - claim: table8-fig8-group-b
    agrees: true
    outcome: not_reproduced
    reason: 0 of 256 combinations are within tolerance; under every combination AUC is <= 0.69 and
      sensitivity <= 78.6%, and no plausible levodopa filter could close that gap. (Problem 8) O4 b keeps
      Group B pauses over 800 ms that the Group A training data never contain; O4 a is the consistent
      reading, and both are shown. (C) There is no output of Group B hold and latency quantiles, the
      share of keys mapped to L/R/S, or the kept-key counts per subject.
    response: Added a Group B data check printing hold and latency quantiles beside Group A's, the share
      of keys mapped to L, R and S, the most frequent dropped keys and kept keys per subject. It showed
      that one row or more per file has a negative press time (near -1.4e9 s), which gave a latency of
      about 1.4e12 ms in most files under O4 b; such rows are now dropped before latencies are
      computed, as the dataset's loader does. Group B results changed (accuracy 44.3% to 75.9%, AUC at
      most 0.635 under the claim seed); no combination is within tolerance. The result text and notes
      state the O4 point. Outcome unchanged.
  - claim: fig9-group-b-probabilities
    agrees: true
    outcome: reproduced
    reason: Reproduced, but the match is not evidence. 14 of 512 readings match, all grouped by predicted
      class, some with df2 of 3.9 to 5.2. Grouping by true status never reaches p < 0.01 (minimum p =
      0.022, F <= 5.8). The matches use n = 54 or 61, not 50. (Problem 1) The predicted-class grouping is
      circular, and under the only grouping that is not circular fig9 has no reading with p < 0.01.
    response: After the Group B conversion fix 9 readings match under the claim seed (4 to 9 over the
      seeds), with df2 12.5 to 44.3; none grouped by true status (F at most 6.38). The notebook now
      prints the predicted group sizes and a noise baseline (all 20 random draws give p < 0.01 grouped
      by predicted class, none by true status), and the text and notes say the match is not evidence
      for the paper and uses 54 or 61 subjects. Outcome kept as the criterion gives it, as the verifier
      also does; the reading is put to a reader in questions/adams-2017.yaml.
  - claim: table9-better-than-clinicians
    agrees: true
    outcome: not_reproduced
    reason: Group B passes in 0 of 256 readings, so no choice of reading satisfies "both groups"; Group A
      passes in 10 of 192. (Problem 7) The criteria name the readings that reproduce table7 and table8,
      and none do, so the notebook falls back to its O1 to O9 a defaults; the all-reading counts make the
      outcome robust.
    response: No change.
  - claim: under-400-words-sufficient
    agrees: true
    outcome: not_reproduced
    reason: With N = 2000 keystrokes sensitivity is 35 to 45% and accuracy 58 to 64%; with N = 500 they
      are 30 to 50% and 55 to 62%. The threshold is >= 90. (Problem 9) "First N" means file order, and
      timestamps are not monotonic within files; the N also counts space-key rows.
    response: Added a variant with the first N letter keys in time order (accuracy 56.6% to 67.9% for N =
      2000, 54.7% to 62.3% for N = 500); the notebook prints that the rows of 52 of 53 participants are
      not in time order. The deviation now names this. Outcome unchanged.
  - claim: abstract-two-groups-combined
    agrees: true
    outcome: not_reproduced
    reason: The mean of the two groups gives 29 / 67 / 0.49 and pooling gives 29 / 67 / 0.49. Even the
      mean of each group's best values (77 / 95 / 0.79) misses sensitivity and AUC. (Problem 3) The run
      on 61 subjects inflates the pooled count to 114/41 against 103/32.
    response: The text and notes now say the 114 and 41 come from the Group B subset that could not be
      formed as the paper describes. After the Group B fix the bound is 75.6 / 95.5 / 0.77. Outcome
      unchanged.
'''
open(p,'w').write(s)
E
python -c "import yaml;yaml.safe_load(open('attempts/adams-2017-01.yaml'))" && python tools/entry.py check entries/adams-2017 2>&1 | tail -5
```

```
0 error(s)
```

**Agent calls Bash**

```bash
ls tools/; grep -n "def main\|argparse\|add_parser" tools/entry.py | head -20
```

```
__pycache__
agent_run.py
archive_transcripts.sh
archives
author_notes.py
authors.py
backfill_summaries.py
blind.sh
build_reuse_targets.py
build_site.py
build_targets.py
changed_entries.py
claims_check.py
colab.py
contributors.py
conversion_issue.py
datasets.py
entry.py
flagged.py
get_papers.sh
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,46p tools/entry.py; grep -n "attempts/" tools/entry.py | head
```

```
"""Lock, check and run one entry. This is the whole local workflow for a deposit.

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
tied to the data:

- every notebook in the directory is listed in entry.yaml, and exists;
- notebooks are committed without outputs;
- the lock file is present and newer requirements are not left unlocked;
- each notebook, or a helper it imports, names the dataset the entry uses (its identifier and version);
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
p='entries/adams-2017/README.md'
s=open(p).read()
reps=[("| Welch ANOVA of Group A probabilities (Fig 7) | Reproduced, seed sensitive |","| Welch ANOVA of Group A probabilities (Fig 7) | Reproduced by the letter of the criterion, seed sensitive (see below) |"),
("| Group B subset (50 subjects, 12 PD) | Not reproduced |","| Group B subset (50 subjects, 12 PD) | Blocked: the dataset has no medication records |"),
("| Welch ANOVA of Group B probabilities (Fig 9) | Reproduced |","| Welch ANOVA of Group B probabilities (Fig 9) | Reproduced by the letter of the criterion (see below) |"),
("""reaches 83% accuracy and an AUC of 0.90, and only in readings that let the test participants
into the fitting; cross-validation with the pre-processing inside the folds gives about chance.
The two Welch ANOVAs match only when participants are grouped by their predicted class, which is
cut from the same probabilities.""","""reaches 83% accuracy and an AUC of 0.90, and only in readings that let the test participants
into the fitting; on random features those readings reach about 80%, so they are biased upward.
Cross-validation with the pre-processing inside the folds gives about chance. The two Welch
ANOVAs match only when participants are grouped by their predicted class, which is cut from the
same probabilities; random features pass that test too, so the two matches are not evidence for
the paper. The Group B subset cannot be formed as the paper describes, as nqmitcsxpd holds no
medication records; the Group B claims run on 61 or 54 subjects instead of 50."""),
("repeated rows; latency against the timestamps and flight time; recordings shared between users\n(none).","repeated rows; latency against the timestamps and flight time; recordings shared between users\n(none); for Group B, the key mapping, hold and latency ranges and kept keys per subject."),
("It takes about 17 minutes on 4 CPUs","It takes about 14 minutes on 4 CPUs")]
for a,b in reps:
    assert s.count(a)==1,a[:50]; s=s.replace(a,b)
open(p,'w').write(s)
p='entries/adams-2017/entry.yaml'; s=open(p).read(); s=s.replace("runtime_minutes: 17","runtime_minutes: 14"); open(p,'w').write(s)
E
grep -n "17 min\|17\b" entries/adams-2017/reproduce_adams_2017.ipynb | head
```

```
8:    "# Reproducing Adams (2017) on PhysioNet tappy\n",
10:    "Paper. Adams WR (2017). High-accuracy detection of early Parkinson's Disease using multiple\n",
13:    "(`claims/adams-2017.yaml`) was written from the version of record in Europe PMC (PMC5708704); the\n",
37:    "Seeds: each claim's generator seed is `zlib.crc32(b\"adams-2017/<claim id>\")`; results that depend\n",
92:    "PAPER = \"adams-2017\"\n",
155:    "7 June 2016 to 5 March 2017, each in the month of its file; the paper gives July 2016 to March 2017."
184:    "227 user files and 266 users with keystroke files: 217 users have both, the 217 of the paper's\n",
203:    "print(\"PD users by Impact (217 users with keystrokes):\")\n",
217:    "paper's Table 3 counts 68 Mild PD participants among the 217; the files give 64, and 68 only when\n",
218:    "the four empty fields are counted as Mild. The UPDRS field is \"Don't know\" for 211 of 217 users."
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/adams-2017-01.yaml",
 "old_string": "    116 typing files, each checked against the version's SHA256SUMS.txt. Its loader nqDataLoader.py\n    is the source of the hold-time range [0, 5) s used by the `clean` reading.",
 "new_string": "    116 typing files, each checked against the version's SHA256SUMS.txt. Its loader nqDataLoader.py\n    (sanityCheck) is the source of the hold-time range [0, 5) s used by the `clean` reading and of\n    dropping Group B rows whose press or release time is not positive. Its readme.ipynb, also checked,\n    is quoted for the names of its two sets."
}
```

```
The file attempts/adams-2017-01.yaml has been updated successfully. (note: the file had been modified on disk since you last read it — the edit applied cleanly, but the file contains other changes not in your context. Read it before edits that depend on surrounding content.)
```

**Agent calls Bash**

```bash
date -u; python tools/entry.py all entries/adams-2017 2>&1 | tail -4
```

```
Thu Dec  3 03:50:03 UTC 2026
Installed kernelspec registry-adams-2017 in executed/adams-2017/.venv/share/jupyter/kernels/registry-adams-2017
0 error(s)
pass  reproduce_adams_2017.ipynb  (817 s)
```

**Agent calls Bash**

```bash
python - <<'E' > $TMPDIR/out2.txt
import json;nb=json.load(open('executed/adams-2017/reproduce_adams_2017.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    print('=====',i,c['metadata'].get('tags'))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain') or o.get('traceback')
        if t: print(''.join(t))
E
diff <(grep -v " in [0-9]* s\|run time\|read in" $TMPDIR/out.txt) <(grep -v " in [0-9]* s\|run time\|read in" $TMPDIR/out2.txt) && echo identical; git status --short
```

```
2c2
< tappy tappy/1.0.0: 227 user files; 622 keystroke files, 9316858 lines, 9316024 parsed, 834 dropped; 22 s; peak memory 2.5 GB
---
> tappy tappy/1.0.0: 227 user files; 622 keystroke files, 9316858 lines, 9316024 parsed, 834 dropped; 21 s; peak memory 2.5 GB
79c79,80
< Users sharing their first 50 timestamps with another user: 0
---
> Users sharing their first 50 timestamps with another user:
>  0
543c544,545
< Readings: 512 ; p < 0.01: 242 ; matching: 9
---
> Readings:
>  512 ; p < 0.01: 242 ; matching: 9
560d561
< 
567d567
< 
 M attempts/adams-2017-01.yaml
 M entries/adams-2017/README.md
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "rather\|—" attempts/adams-2017-01.yaml questions/adams-2017.yaml entries/adams-2017/README.md entries/adams-2017/tappy.py; grep -c "rather\|—" entries/adams-2017/reproduce_adams_2017.ipynb; python - <<'E'
import yaml,re
def walk(x,path=''):
    if isinstance(x,dict):
        for k,v in x.items(): walk(v,path+'/'+str(k))
    elif isinstance(x,list):
        for i,v in enumerate(x): walk(v,path+f'[{i}]')
E
grep -nE "^\s+[a-z_]+: [^'\"|>].*: " attempts/adams-2017-01.yaml questions/adams-2017.yaml | head
```

```
attempts/adams-2017-01.yaml:426:      0.19 environment, or a note on the gaps (SVC Platt scaling, QDA warning rather than failing), and
0
```

**Agent calls Bash**

```bash
sed -i 's/QDA warning rather than failing), and/QDA warning instead of failing), and/' attempts/adams-2017-01.yaml; grep -nE ": " attempts/adams-2017-01.yaml questions/adams-2017.yaml | grep -vE "^[^:]+:[0-9]+:\s*(- )?[a-z_]+: " | head; grep -nE "^\s*(- )?[a-z_]+: [^'\"].*: " attempts/adams-2017-01.yaml questions/adams-2017.yaml | head
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
python tools/entry.py check entries/adams-2017 2>&1 | tail -2; date -u
```

```
0 error(s)
Thu Dec  3 04:04:11 UTC 2026
```

**Agent**

I've worked through all ten points and the "could not check" list in the round-1 report. The entry was re-run with `python tools/entry.py all entries/adams-2017`: 0 check errors, and the notebook passes in about 14 minutes. The final run gave the same numbers as the run that the text and record were written from. Nothing is committed.

**Outcome changes**
- **group-b-subset:** changed from not reproduced to blocked (`metadata_insufficient`), as the verifier said. The Group B dataset (nqmitcsxpd) has no medication records, so the levodopa filter can't be formed. The notebook now quotes the line in the dataset's readme that calls one of its two sets "De-Novo", and shows the readme never mentions medication. Excluding that other set's PD subjects is now labelled as my assumption, not the paper's.
- All other outcomes are unchanged, and the verifier agreed with each of them.

**Fixed while adding outputs the verifier asked for**
- **Group B conversion bug.** The new check of the converted Group B data showed that 819 rows in 78 files have a negative press time (about −1.4e9 s). With pauses over 800 ms kept, that gave a latency of about 1.4e12 ms in most files. These rows are now dropped before latencies are computed, as the dataset's own loader does.
- **Effect on Group B results.** Table 8 now ranges from 44.3% to 75.9% accuracy, with AUC at most 0.635, and still no combination is within tolerance. Fig 9 now has 9 matching readings (4 to 9 over the five seeds), still all from grouping by predicted class.

**Added**
- **Random-feature baseline.** The same pipeline run on 20 draws of random features shows that schemes b, e-b and c are biased upward: median accuracy 78% to 81%, AUC 0.86 to 0.87. One random draw even meets all four Table 7 tolerances. The text now says this.
- **Figs 7 and 9 matches.** Random features give p < 0.01 grouped by predicted class in 118 of 120 Group A readings and in all 20 Group B draws. The notebook and record now say the two "reproduced" matches are not evidence for the paper, and print the size of each predicted group.
- **Other outputs the verifier asked for:**
  - Group B hold and latency quantiles next to Group A's.
  - The share of keys mapped to left, right and space, and kept keys per subject.
  - Per-fold model failures (none with LDA).
  - The 4 readings where the ensemble condition holds (all scheme c).
  - The count of 24 of 27 features at exactly the majority-class accuracy.
  - A version of the under-400-words test that takes the first N letter keys in time order. The outcome is unchanged.
- **Notes on smaller points:** the no-LDA comparison is in effect seven models against eight, since QDA fails without LDA. The O4 point for Group B is now stated. The 2017 scikit-learn defaults I set by hand still differ from 0.19 in one place, QDA's behaviour, which matters only without LDA.
- **Record:**
  - The round-1 verification is recorded for all 15 claims, with the verifier's reasons and my responses.
  - New finding 11 (about the paper) says the Welch tests that group by predicted class are significant by construction. Existing findings keep their order and numbers.
  - The inputs entry now cites the dataset's loader and readme.
- **Reader questions:** new file `questions/adams-2017.yaml` asks a reader whether the Fig 7 and Fig 9 criteria should count the predicted-class grouping.

**Not done**
- No run under scikit-learn 0.19. It can't be installed on Python 3.13, so the remaining difference is recorded as a deviation.
- I didn't add a finding about the negative press times in nqmitcsxpd. That dataset is an outside input to this attempt, not its dataset, and its own loader already removes those rows.
- Untracked files (`.bashrc`, `.idea`, `scripts` and others) are in the working tree. I didn't create them and left them alone; they shouldn't go into the commit.

## End of run

76 turns, 38 minutes, $4.38 at API prices, result: success.
