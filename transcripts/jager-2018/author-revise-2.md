# jager-2018 · author-revise-2 · run 47071607229

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/jager-2018/verifier-2-report.md; ls entries/jager-2018 transcripts/jager-2018 questions 2>/dev/null
```

```
Thu Dec  3 09:18:26 UTC 2026
**Verifier report, round 2: Jager et al. (2018), attempt jager-2018-01**

**1. Outcomes**

The claims file has 26 claims, and the attempt record gives 26 outcomes: 11 reproduced, 5 partially reproduced and 10 not reproduced. I agree with all 26.

- **The 18 outcomes that do not rest on a sample-entropy assumption.** Each matches the claims-file criterion applied to the printed outputs:
  - Main notebook: tpehgt-composition (cell 19), labor-split-counts (22), fig5-6 (26), fig7 (30), harmonics (33), the three Table 1 claims (36, 39, 43), fig13-dummy-above (46), fig13-s1 (49), term-above-preterm (52, seed sensitive), fig13-term-labor-drop (55), both fig15 claims (58, 61), table2 (67), table3 (70) and table6 (78).
  - tpehgdb notebook: tpehgdb-se-most-selected (12) and tpehgdb-outperforms (19).
- **The outcomes marked `assumed: true`.** Each states its assumption in `deviations`: r = 0.15 in stored digital units and, where it applies, undefined SE set to the largest finite value.
  - **fig16-se-b1-toco, not reproduced (cell 64).** In round 1 I disagreed. I now agree under the adopted reading, because (i) fails under every treatment of undefined values. The criterion says "both readings of O1" but does not say which one decides. Under r = 0.15 SD this claim would be partially reproduced, and the notes say so.
  - **table4, not reproduced (cell 75).** In round 1 I disagreed. I now agree at the claim's seed: S2 SE_B3 is selected 8 times against 7 for S2 SE_B2. It is fragile, because the other four seeds give partially reproduced under the same reading. It is flagged seed sensitive.
  - **table5ab, reproduced (cell 82).** Seed sensitive, and correctly flagged. **table5cd, reproduced (cell 85).** Both match my round-1 recount.
  - **table7, reproduced (cell 88).**
  - **tpehgdb-pa-top-ranked, reproduced (cell 9).** The largest-finite fill was adopted after round 1. It is still reasonable, because leaving out the 21 records and using r = 0.15 SD g
[... 279 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "" docs/protocol.md | sed -n '1,400p'
```

```
1:# Protocol for an attempt
2:
3:Version: `pilot-20`. Record this version in the attempt's provenance.
4:
5:This is what agents, or people, do to attempt a target and deposit the
6:result. A target is a dataset in a public archive and a paper it names. How
7:each archive's datasets are named, versioned and read is in
8:[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
9:([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
10:
11:An attempt has three roles, each a separate run with a separate context:
12:
13:- The **reader** reads the paper and writes the claims file: every finding,
14:  and how each is to be tested, taken from the paper. A second reader checks
15:  it against the paper. Readers never see the dataset's data.
16:- The **author** tests the claims on the dataset. It reads the paper to
17:  understand the claims, but the claims file binds it: it cannot change a
18:  claim's statement, expected values or criterion. A method detail the file
19:  lacks it takes from the paper, citing the passage, and it asks a reader
20:  only when it believes the file misreads the paper.
[... 380 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '400,800p' docs/protocol.md
```

```
An entry is a directory `entries/<paper>/` holding
`entry.yaml`, `requirements.in`, one or more notebooks, and usually a helper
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
[... 381 more lines not kept]
```

**Agent calls Bash**

```bash
ls attempts | grep jager; wc -l attempts/jager-2018-01.yaml entries/jager-2018/*; cat entries/jager-2018/README.md; cat entries/jager-2018/entry.yaml; ls executed/jager-2018 2>/dev/null; cat questions/jager-2018.yaml 2>/dev/null
```

```
Exit code 1
jager-2018-01.yaml
   775 attempts/jager-2018-01.yaml
    67 entries/jager-2018/README.md
    28 entries/jager-2018/entry.yaml
  1998 entries/jager-2018/reproduce_jager_2018.ipynb
   529 entries/jager-2018/reproduce_jager_2018_tpehgdb.ipynb
    12 entries/jager-2018/requirements.in
  2245 entries/jager-2018/requirements.lock.txt
   589 entries/jager-2018/tpehgt.py
  6243 total
# Jager, Libenšek & Geršak (2018) on PhysioNet tpehgt

Tests the findings of [Jager et al. (2018)](https://doi.org/10.1371/journal.pone.0202125) on
[PhysioNet tpehgt 1.0.0](https://physionet.org/content/tpehgt/1.0.0/), the Term-Preterm EHG
DataSet with Tocogram: 13 preterm and 13 term uterine records of pregnant women and 5 records of
non-pregnant women, each with three EHG signals and a tocogram, and 253 annotated contraction and
dummy intervals. The paper's four findings on the Term-Preterm EHG Database
([PhysioNet tpehgdb 1.0.1](https://physionet.org/content/tpehgdb/1.0.1/)) are tested in a second
notebook.
[... 89 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/jager-2018-01.yaml
```

```
<persisted-output>
Output too large (46.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/42846a17-3962-4bd9-a087-e101d8324b56/tool-results/b0ekzly5g.txt

Preview (first 2KB):
schema_version: 3
id: jager-2018-01
datasets:
- archive: physionet
  id: tpehgt
  version: 1.0.0
  doi: 10.13026/c2166r
  relation: primary
paper: doi:10.1371/journal.pone.0202125
date: '2026-12-03'
entry: jager-2018
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 51 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/42846a17-3962-4bd9-a087-e101d8324b56/tool-results/b0ekzly5g.txt",
 "offset": 50
}
```

```
50	    weeks 33.69 (SD 1.97) and 38.08 (SD 1.04), as printed. Mean lengths of preterm and term contraction and dummy intervals
51	    are 81.9, 88.1, 83.0 and 88.5 s. The 53 non-pregnant dummy intervals have a mean length of 102.2 s (SD 36.7), outside
52	    92 +- 9.2 s; their positions are copied from term records (findings 1 and 2).
53	- claim: labor-split-counts
54	  outcome: reproduced
55	  notebook: reproduce_jager_2018.ipynb
56	  output: claim:labor-split-counts
57	  measured:
58	  - 35
59	  - 12
60	  - 41
61	  - 12
62	  notes: With labor as delivery at most three weeks after recording, the intervals of each type split into 35, 12, 41 and
63	    12. With less than three weeks, the term groups are 46 and 7 (tpehgt_t002, recorded in week 34, delivered in week 37,
64	    moves to nonlabor).
65	  deviations:
66	  - The paper's "boundary of three weeks" (Results, Characterization, paragraphs 1 and 2) is read as delivery at most three
67	    weeks after recording, the reading of O4 that gives the paper's counts; the other reading is shown.
68	- claim: fig5-6-example-spectrograms
69	  outcome: reproduced
[... 707 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/jager-2018; grep -n "most at the band edge\|largest departures\|follows from the stored gain\|disappears\|100% with one TOCO\|follows from\|band edge" reproduce_jager_2018.ipynb README.md reproduce_jager_2018_tpehgdb.ipynb | cut -c1-400
```

```
reproduce_jager_2018.ipynb:325:    "0.08 to 5 Hz (four poles per band edge, reading O2 a) better than with order 2, away from the\n",
reproduce_jager_2018.ipynb:542:    "Table 7. The 16 times smaller tolerance of the non-pregnant records follows from how they were\n",
reproduce_jager_2018.ipynb:779:    "# maximum at the band edge, the tail of B0, is not taken for a component.\n",
reproduce_jager_2018.ipynb:806:    "**Result: not reproduced.** Over 123 interval and signal values (41 term nonlabor contraction intervals in S2, S3 and TOCO), the B1 peak lies from 1.014 to 1.439 Hz between the 10th and 90th percentiles and from 1.000 to 1.871 Hz overall, median 1.302 Hz. Neither range lies within 1.08 to 1.65 Hz: 24 values lie below 1.08 Hz, most at the band edge of 1.0 Hz, and
reproduce_jager_2018.ipynb:921:    "**Result: not reproduced.** 4 of the 16 medians lie within 10% of Table 1 with the main reading, 5 with a filter of order 2, 3 with zero padding and 4 with the depositors' filtered channel; in no reading is the order of the four groups as printed in all four signals. The largest departures are S3 term labor (0.032 against 0.065) and S2 term labor (0.022 against 
reproduce_jager_2018.ipynb:1367:    "**Result: not reproduced, under the digital-units reading adopted for the sample entropy (an assumption).** With r = 0.15 digital units, (ii) and (iii) hold: the non-pregnant TOCO median (1.230) is above the pregnant TOCO medians (0.286 to 0.314), and in every pregnant group TOCO is below S1, S2 and S3 (0.512 to 0.795). (i) fails: the sample entropy is undefine
reproduce_jager_2018.ipynb:1959:    "non-pregnant from pregnant records by sample entropy (Fig 16, Tables 6 and 7) thus follows from the\n",
README.md:46:outcomes marked "assumption" rest on the first reading. Under it the separation follows from
README.md:48:tolerance in mV for every record it disappears. This is a question for the paper's authors.
```

**Agent calls Bash**

```bash
cd entries/jager-2018; sed -n 530,550p reproduce_jager_2018.ipynb; sed -n 770,810p reproduce_jager_2018.ipynb; sed -n 921p reproduce_jager_2018.ipynb; sed -n 1940,1975p reproduce_jager_2018.ipynb
```

```
"id": "b6b93d16",
   "metadata": {},
   "source": [
    "Three readings of the tolerance r = 0.15 (O1) are computed. With r = 0.15 in the physical\n",
    "units (mV) every template matches every other, since the band-limited signals are far smaller\n",
    "than 0.15 mV, and the sample entropy is 0 for every interval (`SEabs_*` above); that reading\n",
    "carries no information and is shown only for Fig 16. With r = 0.15 in the units the values are\n",
    "stored in (`SEdig_*`), the tolerance is 0.15/819 mV in the records of pregnant women and\n",
    "0.15/13107 mV in those of non-pregnant women, 16 times smaller. The claims that use sample\n",
    "entropy are run under O1 a (0.15 times the standard deviation, `SE_*`) and under the\n",
    "digital-units reading, and their outcomes rest on the digital-units reading as an assumption: it\n",
    "is the paper's literal statement, and with it the paper's Table 6 subsets give the accuracies of\n",
    "Table 7. The 16 times smaller tolerance of the non-pregnant records follows from how they were\n",
    "stored, not from the signals: relative to the B1 segments' SD (Fig 16 section) it is about 0.007\n",
    "SD for them and about 0.09 SD for the pregnant records. So the claims with non-pregnant intervals\n",
    "(Fig 16, Tables 6 and 7) are also run with one tolerance in mV for every record, 0.15/819 mV\n",
    "(`SEmv_*`), which equals the digital-units reading for the pregnant records.\n",
    "\n",
    "Under the digital-units reading the sample entropy is undefined (no pair of templates of length\n",
    "m + 1 matches) in many non-pregnant EHG intervals and in no pregnant interval. The paper does not\n",
[... 79 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
nb=json.load(open('executed/jager-2018/reproduce_jager_2018.ipynb'))
for i in [30,36]:
    c=nb['cells'][i]
    print('=== cell',i,c['metadata'].get('tags'))
    for o in c.get('outputs',[]):
        print(''.join(o.get('text','')) if 'text' in o else ''.join(o.get('data',{}).get('text/plain','')))
EOF
```

```
=== cell 30 ['claim:fig7-b1-peak-frequency']
123 interval-signal values (10 records)
(a) 10th to 90th percentile: 1.014 to 1.439 Hz; (b) minimum to maximum: 1.000 to 1.871 Hz
median 1.302 Hz
        count   mean    std    min    10%    50%    90%    max
signal                                                        
S2       41.0  1.269  0.211  1.000  1.006  1.302  1.489  1.871
S3       41.0  1.272  0.141  1.000  1.035  1.287  1.427  1.523
TOCO     41.0  1.278  0.144  1.006  1.037  1.322  1.406  1.507
record
tpehgt_t004    1.406
tpehgt_t005    1.124
tpehgt_t006    1.172
tpehgt_t007    1.019
tpehgt_t008    1.276
tpehgt_t009    1.101
tpehgt_t010    1.274
tpehgt_t011    1.388
tpehgt_t012    1.328
tpehgt_t013    1.278
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
nb=json.load(open('executed/jager-2018/reproduce_jager_2018_tpehgdb.ipynb'))
for i,c in enumerate(nb['cells']):
    if i in (13,14,15,16,17,18):
        print('=== cell',i,c['cell_type'],c['metadata'].get('tags'))
        print(''.join(c['source']))
        for o in c.get('outputs',[]):
            print('--out--'); print(''.join(o.get('text','')) if 'text' in o else ''.join(o.get('data',{}).get('text/plain','')))
EOF
```

```
=== cell 13 markdown None
**Result: not reproduced, under the digital-units reading (an assumption).** With undefined values set to the largest finite value, the first selected feature for early records is a PA feature (S3 PA in B3) under four of the five seeds, and the criterion fails for both tasks together under every seed; for all records the eight top-ranked features hold 4 to 7 sample entropies, but the first is S1 PA in B1 under four seeds. With r = 0.15 SD both tasks hold only under the seed plus 3000, and with undefined values set to ln(K(K-1)/2) also only under the seed plus 3000. The selection keeps 22 features for early records and 32 or 33 for all records, against the printed 22 and 32, within tolerance; sample entropies and median frequencies are selected about equally often (8 and 8 of 22; 12 and 11 or 12 of 32 or 33).
=== cell 14 markdown None
## tpehgdb-table10-classification

> On the TPEHG DB the method classifies preterm and term early records with CA and AUC of 100%
> (5- and 10-fold), and all records with CA 95.75% and AUC 99.17% (5-fold) and CA 96.33% and AUC
> 99.44% (10-fold).
=== cell 15 code ['claim:tpehgdb-table10-classification']
PAPER_SUBSET = {"early": None, "all": [c for c in task("all")[2] if c != "S3 PA_B2"]}
exp10 = {("early", 5): (100, 100), ("early", 10): (100, 100), ("all", 5): (95.75, 99.17), ("all", 10): (96.33, 99.44)}
rows = []
for se_reading in READ:
    for off in OFFSETS:
        rng = np.random.default_rng(seed_of("tpehgdb-table10-classification", off))
        for name in ("early", "all"):
            X, y, cols = task(name, se_reading)
            Xb, yb = T.adasyn(X, y, seed_of("tpehgdb-se-most-selected", off))
            for reading, subset in [("(a) paper's features", PAPER_SUBSET[name] or cols),
                                    ("(b) selection rerun", SEL[(se_reading, off, name)]["selected"])]:
[... 165 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/jager-2018; grep -n "^def \|cache\|lru" tpehgt.py | head -60; sed -n "$(grep -n '^def adasyn' tpehgt.py | cut -d: -f1),+35p" tpehgt.py
```

```
99:def retry(fn, *args, tries: int = 6, wait: float = 10.0):
111:def _read_bytes(path: str) -> bytes:
118:def checksums() -> dict[str, str]:
130:def record_names() -> list[str]:
134:def verify(paths: list[str], sums: dict[str, str]) -> pd.DataFrame:
143:def _comments(header) -> dict[str, str]:
152:def load_record(name: str) -> dict:
181:def bandpass(x: np.ndarray, band: tuple[float, float], order: int = FILTER_ORDER) -> np.ndarray:
186:def sample_entropy(x: np.ndarray, m: int = SE_M, r: float = SE_R, r_mode: str = "std") -> float:
203:@numba.njit(cache=False)
204:def _pair_counts(emb, tol):
226:def sample_entropy_sorted(x: np.ndarray, m: int = SE_M, r: float = SE_R, r_mode: str = "std") -> float:
238:def spectrum(x: np.ndarray, nfft: str = "n") -> tuple[np.ndarray, np.ndarray]:
253:def band_measures(f: np.ndarray, P: np.ndarray, band: tuple[float, float]) -> dict:
261:def filtered_record(rec: dict, order: int = FILTER_ORDER) -> dict[str, dict[str, np.ndarray]]:
277:def interval_features(rec: dict, order: int = FILTER_ORDER, nfft: str = "n",
307:def record_table(records: list[dict], labor_rule: str = "<3") -> pd.DataFrame:
321:def wide(feat: pd.DataFrame, signals: list[str], cols: list[str] = FEATURES) -> pd.DataFrame:
334:def bhattacharyya(x1: np.ndarray, x2: np.ndarray) -> float:
340:def smote(X: np.ndarray, y: np.ndarray, seed: int, k: int = 5) -> tuple[np.ndarray, np.ndarray]:
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/jager-2018; time python - <<'EOF'
import numpy as np, tpehgt as T
rng=np.random.default_rng(0)
X=rng.normal(size=(162,22))*np.r_[np.full(8,0.01),np.ones(14)]; y=np.r_[np.ones(19,int),np.zeros(143,int)]
Xb, yb = T.adasyn(X, y, 1)
R = X[y == 1]; P = Xb[yb == 1]
basis = np.linalg.svd((R - R.mean(0)).T, full_matrices=False)[0][:, :len(R) - 1]
def off(Z):
    res = Z - R.mean(0)
    return np.linalg.norm(res - res @ basis @ basis.T, axis=1) / np.linalg.norm(res, axis=1)
ev = np.linalg.eigvalsh(np.cov(P, rowvar=False))
print(len(R), len(P)-len(R), np.linalg.matrix_rank(P - P.mean(0)), ev.min()/ev.max(), off(P).max(), np.median(off(X[y==0])), off(X[y==0]).min())
print(np.allclose(Xb[:len(X)],X))
EOF
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'numpy'

real	0m0.026s
user	0m0.021s
sys	0m0.005s
```

**Agent calls Bash**

```bash
cd  ls -a; ls .venv* executed/jager-2018 2>/dev/null | head; grep -n "venv\|def run" tools/entry.py | head -20
```

```
.
..
.bash_profile
.bashrc
.claude
.env
.env.development
.env.development.local
.env.local
.env.production
.env.production.local
.env.test
.env.test.local
.git
.gitconfig
.github
.gitignore
.gitmodules
.idea
.mcp.json
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q --python 3.13 jv && uv pip install -q --python jv/bin/python -r entries/jager-2018/requirements.lock.txt 2>&1 | tail -3; ls jv/bin/python
```

```
jv/bin/python
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/jager-2018; $TMPDIR/jv/bin/python - <<'EOF'
import numpy as np, tpehgt as T
rng=np.random.default_rng(0)
X=rng.normal(size=(162,22))*np.r_[np.full(8,0.01),np.ones(14)]; y=np.r_[np.ones(19,int),np.zeros(143,int)]
Xb, yb = T.adasyn(X, y, 1)
R = X[y == 1]; P = Xb[yb == 1]
basis = np.linalg.svd((R - R.mean(0)).T, full_matrices=False)[0][:, :len(R) - 1]
def off(Z):
    res = Z - R.mean(0)
    return np.linalg.norm(res - res @ basis @ basis.T, axis=1) / np.linalg.norm(res, axis=1)
ev = np.linalg.eigvalsh(np.cov(P, rowvar=False))
print(len(R), len(P)-len(R), np.linalg.matrix_rank(P - P.mean(0)), ev.min()/ev.max(), off(P).max(), np.median(off(X[y==0])), off(X[y==0]).min())
print(np.allclose(Xb[:len(X)],X))
EOF
```

```
19 127 18 -1.1058400460679379e-16 1.3225222541525406e-15 0.010111093136817477 0.002834721676378271
True
```

**Agent calls Bash**

```bash
cd entries/jager-2018; $TMPDIR/jv/bin/python - <<'EOF'
import json
p='reproduce_jager_2018.ipynb'; nb=json.load(open(p))
c=nb['cells'][30]; s=''.join(c['source']); assert 'highest local maximum strictly inside B1' in s
s += '''
low_edge = edge & (tn.peakf_B1 < 1.6)
print(f"edge maxima at the lower edge (1.0 Hz): {int(low_edge.sum())}, at the upper edge (2.2 Hz): {int((edge & ~low_edge).sum())}; "
      f"of the {int((pk < 1.08).sum())} values below 1.08 Hz, {int((edge & (tn.peakf_B1 < 1.08)).sum())} are edge maxima and "
      f"{int((~edge & (tn.peakf_B1 < 1.08)).sum())} local maxima inside B1")'''
c['source']=s.splitlines(True)
c=nb['cells'][36]; s=''.join(c['source']); print(s[-1500:])
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
EOF
git diff --stat
```

```
{
    "contraction": [[0.045, 0.015, 0.026, 0.015], [0.054, 0.024, 0.050, 0.025],
                    [0.076, 0.038, 0.062, 0.123], [0.060, 0.039, 0.065, 0.013]],
    "dummy": [[0.144, 0.024, 0.065, 0.015], [0.148, 0.029, 0.058, 0.016],
              [0.251, 0.096, 0.132, 0.084], [0.328, 0.055, 0.167, 0.019]]}
GROUPS = ["preterm nonlabor", "preterm labor", "term nonlabor", "term labor"]


def medians(F, ty):
    return F[F.type == ty].groupby(["group", "signal"]).PA_B1.median().unstack().loc[GROUPS, T.SIGNALS]


def table1(ty):
    exp = pd.DataFrame(EXPECTED_T1[ty], index=GROUPS, columns=T.SIGNALS)
    out = {}
    for name, F in [("main (order 4, FFT of the interval)", feat)] + list(variants.items()):
        m = medians(F, ty)
        ok = (m - exp).abs() <= 0.1 * exp + 1e-12
        order_ok = all((m[s].rank().values == exp[s].rank().values).all() for s in T.SIGNALS)
        out[name] = (m, ok, order_ok)
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/jager-2018; $TMPDIR/jv/bin/python - <<'EOF'
import json
p='reproduce_jager_2018.ipynb'; nb=json.load(open(p))
c=nb['cells'][36]; s=''.join(c['source'])
old='''for g in GROUPS] for s in T.SIGNALS}, index=GROUPS).to_string())
'''
assert s.count(old)==1
s=s.replace(old, old+'''    rel = ((m - exp) / exp).stack().sort_values(key=abs, ascending=False)
    print("largest relative departures:", ", ".join(f"{g} {s} {v:+.0%}" for (g, s), v in rel.head(4).items()))
    dev = (m - exp).stack().sort_values(key=abs, ascending=False)
    print("largest absolute departures:", ", ".join(f"{g} {s} {v:+.3f}" for (g, s), v in dev.head(4).items()))
''')
c['source']=s.splitlines(True)
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
p='reproduce_jager_2018_tpehgdb.ipynb'; nb=json.load(open(p))
c=nb['cells'][16]; s=''.join(c['source']); assert 'Why it fails' in s
s+='''

# The claim's setting (ADASYN on the whole set before cross-validation), early records: every
# preterm record, real or synthetic, lies in the affine span of the 19 real preterm records.
X, y, cols = task("early")
X = X[:, [cols.index(c) for c in (PAPER_SUBSET["early"] or cols)]]
Xb, yb = T.adasyn(X, y, seed_of("tpehgdb-se-most-selected", 0))
R, P = X[y == 1], Xb[yb == 1]
basis = np.linalg.svd((R - R.mean(0)).T, full_matrices=False)[0][:, :len(R) - 1]
def off_span(Z):
    res = Z - R.mean(0)
    return np.linalg.norm(res - res @ basis @ basis.T, axis=1) / np.linalg.norm(res, axis=1)
ev = np.linalg.eigvalsh(np.cov(P, rowvar=False))
print(f"\\nearly records, ADASYN on the whole set: {len(R)} real and {len(P) - len(R)} synthetic preterm records, "
      f"{X.shape[1]} features; rank of the centred preterm class {np.linalg.matrix_rank(P - P.mean(0))}; "
      f"preterm cov. eigenvalue ratio min/max {ev.min() / ev.max():.3g}")
print(f"fraction of each record off the span of the real preterm records: preterm (real and synthetic) at most "
      f"{off_span(P).max():.2g}; term median {np.median(off_span(X[y == 0])):.3g}, minimum {off_span(X[y == 0]).min():.3g}")'''
c['source']=s.splitlines(True)
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
EOF
git diff --stat; git diff reproduce_jager_2018_tpehgdb.ipynb | head -40
```

```
entries/jager-2018/reproduce_jager_2018.ipynb         | 10 +++++++++-
 entries/jager-2018/reproduce_jager_2018_tpehgdb.ipynb | 19 ++++++++++++++++++-
 2 files changed, 27 insertions(+), 2 deletions(-)
diff --git a/entries/jager-2018/reproduce_jager_2018_tpehgdb.ipynb b/entries/jager-2018/reproduce_jager_2018_tpehgdb.ipynb
index e32fed5..96f104e 100644
--- a/entries/jager-2018/reproduce_jager_2018_tpehgdb.ipynb
+++ b/entries/jager-2018/reproduce_jager_2018_tpehgdb.ipynb
@@ -419,7 +419,24 @@
     "                  \"test preterm posterior, median\": np.median(post[y[te] == 1]),\n",
     "                  \"test term posterior, median\": np.median(post[y[te] == 0])})\n",
     "    print(f\"\\n{name} records:\")\n",
-    "    print(pd.DataFrame(d).to_string(index=False, float_format=lambda v: f\"{v:.3g}\"))"
+    "    print(pd.DataFrame(d).to_string(index=False, float_format=lambda v: f\"{v:.3g}\"))\n",
+    "\n",
+    "# The claim's setting (ADASYN on the whole set before cross-validation), early records: every\n",
+    "# preterm record, real or synthetic, lies in the affine span of the 19 real preterm records.\n",
+    "X, y, cols = task(\"early\")\n",
+    "X = X[:, [cols.index(c) for c in (PAPER_SUBSET[\"early\"] or cols)]]\n",
+    "Xb, yb = T.adasyn(X, y, seed_of(\"tpehgdb-se-most-selected\", 0))\n",
+    "R, P = X[y == 1], Xb[yb == 1]\n",
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/jager-2018; $TMPDIR/jv/bin/python -c "
import json
nb=json.load(open('reproduce_jager_2018_tpehgdb.ipynb'))
for i,c in enumerate(nb['cells'][17:],17):
    if c['cell_type']=='code': print(i, ''.join(c['source'])[:1500])
"
```

```
19 for se_reading in READ:
    z = t10[(t10["SE reading"] == se_reading) & (t10.offset == 0)
            & (t10.features == "(a) paper's features")].set_index(["records", "folds"])
    print(f"{se_reading}: all records, 10-fold: CA {z.loc[('all', 10), 'CA']:.2f} (> 96.25?), "
          f"AUC {z.loc[('all', 10), 'AUC']:.2f} (> 99?); early records: CA {z.loc[('early', 10), 'CA']:.2f} "
          f"(10-fold), {z.loc[('early', 5), 'CA']:.2f} (5-fold) (> 97?)")
out = []
for (se_reading, off, reading), g in t10.groupby(["SE reading", "offset", "features"]):
    z = g.set_index(["records", "folds"])
    out.append({"SE reading": se_reading, "offset": off, "features": reading,
                "all, 10-fold CA": round(z.loc[("all", 10), "CA"], 2),
                "holds": bool(z.loc[("all", 10), "CA"] > 96.25 and z.loc[("all", 10), "AUC"] > 99
                              and z.loc[("early", 10), "CA"] > 97)})
print(pd.DataFrame(out).to_string(index=False))
22 print(f"notebook ran in {(time.time() - started) / 60:.1f} min")
```

**Agent**

Edits are in. Starting the full re-run now (about 50 minutes expected).

**Agent calls Bash**

```bash
date -u; cd  && python tools/entry.py all entries/jager-2018 2>&1 | tail -30; date -u
```

```
Thu Dec  3 09:20:18 UTC 2026
Installed kernelspec registry-jager-2018 in executed/jager-2018/.venv/share/jupyter/kernels/registry-jager-2018
0 error(s)
pass  reproduce_jager_2018.ipynb  (1924 s)
pass  reproduce_jager_2018_tpehgdb.ipynb  (1838 s)
Thu Dec  3 10:23:15 UTC 2026
```

**Agent**

Both notebooks ran without errors (32 and 31 minutes). Reading the new outputs.

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
for f,cells in [('reproduce_jager_2018.ipynb',[30,36,39,92]),('reproduce_jager_2018_tpehgdb.ipynb',[16,22])]:
    nb=json.load(open('executed/jager-2018/'+f))
    for i in cells:
        c=nb['cells'][i]
        print('===',f,i)
        for o in c.get('outputs',[]):
            t=''.join(o.get('text','')) if 'text' in o else ''.join(o.get('data',{}).get('text/plain',''))
            print(t[-2500:] if i in (16,) else t)
EOF
```

```
=== reproduce_jager_2018.ipynb 30
123 interval-signal values (10 records)
(a) 10th to 90th percentile: 1.014 to 1.439 Hz; (b) minimum to maximum: 1.000 to 1.871 Hz
median 1.302 Hz
        count   mean    std    min    10%    50%    90%    max
signal                                                        
S2       41.0  1.269  0.211  1.000  1.006  1.302  1.489  1.871
S3       41.0  1.272  0.141  1.000  1.035  1.287  1.427  1.523
TOCO     41.0  1.278  0.144  1.006  1.037  1.322  1.406  1.507
record
tpehgt_t004    1.406
tpehgt_t005    1.124
tpehgt_t006    1.172
tpehgt_t007    1.019
tpehgt_t008    1.276
tpehgt_t009    1.101
tpehgt_t010    1.274
tpehgt_t011    1.388
tpehgt_t012    1.328
tpehgt_t013    1.278
[... 70 more lines not kept]
```

**Agent calls Bash**

```bash
cd  git status --short; python - <<'EOF'
import json
nb=json.load(open('executed/jager-2018/reproduce_jager_2018.ipynb'))
txt={i:''.join(''.join(o.get('text','')) for o in c.get('outputs',[])) for i,c in enumerate(nb['cells'])}
for i,keys in [(19,['102.2']),(64,['1.230','0.260']),(75,[]),(78,[]),(88,['99.06','54.59','86.26','95.28','99.81','98.96'])]:
    print(i, nb['cells'][i]['metadata'].get('tags'), [(k, k in txt[i]) for k in keys])
nb2=json.load(open('executed/jager-2018/reproduce_jager_2018_tpehgdb.ipynb'))
t=''.join(''.join(o.get('text','')) for o in nb2['cells'][15].get('outputs',[]))
print('94.16' in t, '99.96' in t)
EOF
```

```
M entries/jager-2018/reproduce_jager_2018.ipynb
 M entries/jager-2018/reproduce_jager_2018_tpehgdb.ipynb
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
19 ['claim:tpehgt-composition'] [('102.2', True)]
64 ['claim:fig16-se-b1-toco'] [('1.230', True), ('0.260', True)]
75 ['claim:table4-s2-se-b2-most-selected'] []
78 ['claim:table6-nonpregnant-one-toco-feature'] []
88 ['claim:table7-nonpregnant-classification'] [('99.06', True), ('54.59', True), ('86.26', True), ('95.28', True), ('99.81', True), ('98.96', True)]
True True
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
nb=json.load(open('executed/jager-2018/reproduce_jager_2018.ipynb'))
for i in [88]:
    print(''.join(''.join(o.get('text','')) for o in nb['cells'][i].get('outputs',[]))[:6000])
EOF
```

```
reading task        type signals       features from  features     Se     Sp     CA  AUC_pooled  AUC_fold  CA_sd
                                 O1 a, r = 0.15 SD np-p contraction   S2+S3  (a) paper's subset         6  92.39  93.33  92.86       97.96     98.25   0.80
                                 O1 a, r = 0.15 SD np-p contraction   S2+S3 (b) selection rerun        11  96.92 100.00  98.46       99.92     99.90   0.45
                                 O1 a, r = 0.15 SD np-p       dummy   S2+S3  (a) paper's subset         3  92.26  87.92  90.09       93.39     93.83   1.00
                                 O1 a, r = 0.15 SD np-p       dummy   S2+S3 (b) selection rerun        12  97.23  96.23  96.73       99.59     99.64   1.05
                                 O1 a, r = 0.15 SD np-p contraction S2+TOCO  (a) paper's subset         1  64.03  23.02  43.52       39.23     40.39   3.26
                                 O1 a, r = 0.15 SD np-p contraction S2+TOCO (b) selection rerun         9  98.11  93.77  95.94       98.01     98.35   0.88
                                 O1 a, r = 0.15 SD np-p       dummy S2+TOCO  (a) paper's subset         1  76.86  50.44  63.65       62.97     65.81   1.11
                                 O1 a, r = 0.15 SD np-p       dummy S2+TOCO (b) selection rerun        12  98.81  94.84  96.82       98.99     99.08   0.96
                                 O1 a, r = 0.15 SD np-t contraction   S2+S3  (a) paper's subset         5  81.26  93.96  87.61       93.95     94.23   0.83
                                 O1 a, r = 0.15 SD np-t contraction   S2+S3 (b) selection rerun        13  95.79  97.17  96.48       99.05     99.18   1.11
                                 O1 a, r = 0.15 SD np-t       dummy   S2+S3  (a) paper's subset         2  79.25  92.83  86.04       92.31     93.25   0.89
                                 O1 a, r = 0.15 SD np-t       dummy   S2+S3 (b) selection rerun        13  97.17  96.35  96.76       99.38     99.55   0.68
               
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
nb=json.load(open('entries/jager-2018/reproduce_jager_2018.ipynb'))
for i in [17,65,79,89]:
    print('===',i); print(''.join(nb['cells'][i]['source']))
EOF
```

```
=== 17
Three readings of the tolerance r = 0.15 (O1) are computed. With r = 0.15 in the physical
units (mV) every template matches every other, since the band-limited signals are far smaller
than 0.15 mV, and the sample entropy is 0 for every interval (`SEabs_*` above); that reading
carries no information and is shown only for Fig 16. With r = 0.15 in the units the values are
stored in (`SEdig_*`), the tolerance is 0.15/819 mV in the records of pregnant women and
0.15/13107 mV in those of non-pregnant women, 16 times smaller. The claims that use sample
entropy are run under O1 a (0.15 times the standard deviation, `SE_*`) and under the
digital-units reading, and their outcomes rest on the digital-units reading as an assumption: it
is the paper's literal statement, and with it the paper's Table 6 subsets give the accuracies of
Table 7. The 16 times smaller tolerance of the non-pregnant records follows from how they were
stored, not from the signals: relative to the B1 segments' SD (Fig 16 section) it is about 0.007
SD for them and about 0.09 SD for the pregnant records. So the claims with non-pregnant intervals
(Fig 16, Tables 6 and 7) are also run with one tolerance in mV for every record, 0.15/819 mV
(`SEmv_*`), which equals the digital-units reading for the pregnant records.

Under the digital-units reading the sample entropy is undefined (no pair of templates of length
m + 1 matches) in many non-pregnant EHG intervals and in no pregnant interval. The paper does not
say how such values were treated. The main treatment sets each to the largest finite value of its
feature for the same signal, an assumption: it keeps every interval, as the paper's counts imply,
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/jager-2018; $TMPDIR/jv/bin/python - <<'EOF'
import json
p='reproduce_jager_2018.ipynb'; nb=json.load(open(p))
def rep(i, old, new):
    s=''.join(nb['cells'][i]['source']); assert s.count(old)==1, (i, old); nb['cells'][i]['source']=s.replace(old,new).splitlines(True)
rep(31, "24 values lie below 1.08 Hz, most at the band edge of 1.0 Hz, and 2 above 1.65 Hz.",
        "24 values lie below 1.08 Hz and 2 above 1.65 Hz; of the 24, 13 are maxima at the lower band edge of 1.0 Hz and 11 local maxima inside B1.")
rep(31, "In 13 of the 123 values the maximum within B1 is at the band edge, not a local maximum inside the band.",
        "In 13 of the 123 values the maximum within B1 is at the band edge, all 13 at the lower edge, not a local maximum inside the band.")
rep(37, "The largest departures are S3 term labor (0.032 against 0.065) and S2 term labor (0.022 against 0.039).",
        "The largest relative departures are S3 term labor (0.032 against 0.065, 50% below), TOCO preterm nonlabor (0.022 against 0.015, 44% above) and S2 term labor (0.022 against 0.039, 43% below); the largest absolute departures are S3 term labor, S1 term nonlabor and TOCO term nonlabor.")
rep(89, "The near-perfect separation therefore depends on the 16-fold smaller tolerance in mV that the digital-units reading gives the non-pregnant records.",
        "The near-perfect separation by the Table 6 subsets therefore depends on the 16-fold smaller tolerance in mV that the digital-units reading gives the non-pregnant records; with one tolerance in mV, a selection rerun still separates the groups with CA of 95.28% or more.")
rep(91, """lowest of all groups, and the Table 6 subsets give CA 54.59% to 86.26%. The separation of
non-pregnant from pregnant records by sample entropy (Fig 16, Tables 6 and 7) thus follows from the
stored gain.""", """lowest of all groups, and the Table 6 subsets give CA 54.59% to 86.26%, while a selection rerun
still gives 95.28% to 99.81% (3 or 4 of 8 tasks at least 98%). The separation of non-pregnant from
pregnant records by sample entropy (Fig 16, Tables 6 and 7) is thus much reduced when the stored
gain is taken out, and the single TOCO sample entropies of Table 6 no longer give it.""")
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
EOF
git diff --stat
```

```
entries/jager-2018/reproduce_jager_2018.ipynb      | 23 +++++++++++++++-------
 .../jager-2018/reproduce_jager_2018_tpehgdb.ipynb  | 19 +++++++++++++++++-
 2 files changed, 34 insertions(+), 8 deletions(-)
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
nb=json.load(open('executed/jager-2018/reproduce_jager_2018.ipynb'))
t=''.join(''.join(o.get('text','')) for o in nb['cells'][88].get('outputs',[]))
print('\n'.join(l for l in t.splitlines() if 'mV' in l or 'one tol' in l)[:5000])
EOF
```

```
O1 b, r = 0.15/819 mV for every record np-p contraction   S2+S3  (a) paper's subset         6  86.48  84.21  85.35       92.09     92.44   1.46
            O1 b, r = 0.15/819 mV for every record np-p contraction   S2+S3 (b) selection rerun        12  97.74  97.55  97.64       96.84     97.03   0.68
            O1 b, r = 0.15/819 mV for every record np-p       dummy   S2+S3  (a) paper's subset         3  81.70  85.35  83.52       86.42     87.30   0.90
            O1 b, r = 0.15/819 mV for every record np-p       dummy   S2+S3 (b) selection rerun        15  96.60  95.09  95.85       98.55     98.75   1.11
            O1 b, r = 0.15/819 mV for every record np-p contraction S2+TOCO  (a) paper's subset         1  81.13  90.57  85.85       91.37     92.01   0.00
            O1 b, r = 0.15/819 mV for every record np-p contraction S2+TOCO (b) selection rerun        16  98.30  99.81  99.06       99.98     99.99   0.49
            O1 b, r = 0.15/819 mV for every record np-p       dummy S2+TOCO  (a) paper's subset         1  71.07  88.55  79.81       80.04     80.77   0.75
            O1 b, r = 0.15/819 mV for every record np-p       dummy S2+TOCO (b) selection rerun        16  97.80  92.77  95.28       98.25     98.27   0.84
            O1 b, r = 0.15/819 mV for every record np-t contraction   S2+S3  (a) paper's subset         5  89.75  82.77  86.26       92.60     93.06   1.68
            O1 b, r = 0.15/819 mV for every record np-t contraction   S2+S3 (b) selection rerun        17  95.79  98.24  97.01       99.60     99.63   0.85
            O1 b, r = 0.15/819 mV for every record np-t       dummy   S2+S3  (a) paper's subset         2  35.35  73.84  54.59       56.17     58.59   1.90
            O1 b, r = 0.15/819 mV for every record np-t       dummy   S2+S3 (b) selection rerun        16  97.92  98.74  98.33       99.87     99.90   0.68
            O1 b, r = 0.15/819 mV for every record np-t contraction S2+TOCO  (a) paper's subset         1  22.08  88.55  55.31       45.50  
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/jager-2018; $TMPDIR/jv/bin/python - <<'EOF'
import json
p='reproduce_jager_2018.ipynb'; nb=json.load(open(p))
s=''.join(nb['cells'][91]['source']); old="gain is taken out, and the single TOCO sample entropies of Table 6 no longer give it."
assert s.count(old)==1
nb['cells'][91]['source']=s.replace(old,"gain is taken out: the single TOCO sample entropies of Table 6 then give CA 55.31% to 85.85%, in\nplace of 98.96% to 100%.").splitlines(True)
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
EOF
cd entries/jager-2018 && git diff reproduce_jager_2018.ipynb | grep '^[+-]' | cut -c1-250
```

```
Exit code 1
/bin/bash: line 9: cd: entries/jager-2018: No such file or directory
```

**Agent calls Bash**

```bash
git diff entries/jager-2018/reproduce_jager_2018.ipynb | grep '^[+-]' | cut -c1-300
```

```
--- a/entries/jager-2018/reproduce_jager_2018.ipynb
+++ b/entries/jager-2018/reproduce_jager_2018.ipynb
-    "print(\"values below 1.08 Hz:\", int((pi < 1.08).sum()), \"above 1.65 Hz:\", int((pi > 1.65).sum()))"
+    "print(\"values below 1.08 Hz:\", int((pi < 1.08).sum()), \"above 1.65 Hz:\", int((pi > 1.65).sum()))\n",
+    "low_edge = edge & (tn.peakf_B1 < 1.6)\n",
+    "print(f\"edge maxima at the lower edge (1.0 Hz): {int(low_edge.sum())}, at the upper edge (2.2 Hz): {int((edge & ~low_edge).sum())}; \"\n",
+    "      f\"of the {int((pk < 1.08).sum())} values below 1.08 Hz, {int((edge & (tn.peakf_B1 < 1.08)).sum())} are edge maxima and \"\n",
+    "      f\"{int((~edge & (tn.peakf_B1 < 1.08)).sum())} local maxima inside B1\")"
-    "**Result: not reproduced.** Over 123 interval and signal values (41 term nonlabor contraction intervals in S2, S3 and TOCO), the B1 peak lies from 1.014 to 1.439 Hz between the 10th and 90th percentiles and from 1.000 to 1.871 Hz overall, median 1.302 Hz. Neither range lies within 1.08 to 1.65
+    "**Result: not reproduced.** Over 123 interval and signal values (41 term nonlabor contraction intervals in S2, S3 and TOCO), the B1 peak lies from 1.014 to 1.439 Hz between the 10th and 90th percentiles and from 1.000 to 1.871 Hz overall, median 1.302 Hz. Neither range lies within 1.08 to 1.65
+    "    rel = ((m - exp) / exp).stack().sort_values(key=abs, ascending=False)\n",
+    "    print(\"largest relative departures:\", \", \".join(f\"{g} {s} {v:+.0%}\" for (g, s), v in rel.head(4).items()))\n",
+    "    dev = (m - exp).stack().sort_values(key=abs, ascending=False)\n",
+    "    print(\"largest absolute departures:\", \", \".join(f\"{g} {s} {v:+.3f}\" for (g, s), v in dev.head(4).items()))\n",
-    "**Result: not reproduced.** 4 of the 16 medians lie within 10% of Table 1 with the main reading, 5 with a filter of order 2, 3 with zero padding and 4 with the depositors' filtered channel; in no reading is the order of the four groups 
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/jager-2018; $TMPDIR/jv/bin/python - <<'EOF'
import json
p='reproduce_jager_2018_tpehgdb.ipynb'; nb=json.load(open(p))
for i,c in enumerate(nb['cells']):
    if c['cell_type']=='markdown' and i>17: print('===',i); print(''.join(c['source']))
s=''.join(nb['cells'][17]['source']); old="depends on synthetic records built from the records they are tested on."
assert s.count(old)==1
nb['cells'][17]['source']=s.replace(old, old+" In the setting of the claim the preterm class of the early task is itself degenerate: its 19 real and 121 synthetic records span 18 of the 22 dimensions (ratio of the smallest to the largest eigenvalue of the preterm covariance about -6e-19), every preterm record lies in the affine span of the 19 real ones (off it by at most 2e-15 of its norm), and the term records lie off it (median 4%, minimum 0.5%). The CA and AUC of about 100% for early records thus likely reflect this degeneracy of QDA on a rank-deficient class, not a separation of preterm from term records.").splitlines(True)
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
EOF
```

```
=== 18
## tpehgdb-outperforms

> On all TPEHG DB records the proposed method gives a classification performance comparable to
> and slightly higher than other published methods, and 100% accuracy on early records.
=== 20
**Result: not reproduced, under the digital-units reading (an assumption).** For all records with 10 folds, CA is 94.16% and AUC 99.09% under the claim's seed, below Acharya et al.'s 96.25% in CA and above Ahmed et al.'s 99% in AUC; over the five seeds, both feature readings and the three sample entropy readings CA is never above 96.25% (at most 96.09%). The early records give CA 100.00% (10-fold), above 97%.
=== 21
## Summary

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning
and the differences from the paper's method.

| Claim | Outcome |
|---|---|
| tpehgdb-pa-top-ranked | reproduced (assumption) |
| tpehgdb-se-most-selected | not reproduced (assumption) |
| tpehgdb-table10-classification | reproduced (assumption) |
| tpehgdb-outperforms | not reproduced (assumption) |

[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/jager-2018; $TMPDIR/jv/bin/python - <<'EOF'
import json
p='reproduce_jager_2018_tpehgdb.ipynb'; nb=json.load(open(p))
def rep(i, old, new):
    s=''.join(nb['cells'][i]['source']); assert s.count(old)==1, (i, old); nb['cells'][i]['source']=s.replace(old,new).splitlines(True)
rep(13, "**Result: not reproduced, under the digital-units reading (an assumption).**", "**Result: not reproduced, under every sample entropy reading at the claim's seed.**")
rep(17, "**Result: reproduced, under the digital-units reading (an assumption).**", "**Result: reproduced, under every sample entropy reading.**")
rep(20, "**Result: not reproduced, under the digital-units reading (an assumption).**", "**Result: not reproduced, under every sample entropy reading.**")
rep(21, "| tpehgdb-se-most-selected | not reproduced (assumption) |", "| tpehgdb-se-most-selected | not reproduced |")
rep(21, "| tpehgdb-table10-classification | reproduced (assumption) |", "| tpehgdb-table10-classification | reproduced |")
rep(21, "| tpehgdb-outperforms | not reproduced (assumption) |", "| tpehgdb-outperforms | not reproduced |")
rep(21, """recognised, so these accuracies depend on synthetic records built from the records they are
tested on. The outcomes are marked as resting on the digital-units reading and on the treatment
of undefined values; every claim is also shown under r = 0.15 SD, and only tpehgdb-pa-top-ranked
depends on the treatment.""", """recognised, so these accuracies depend on synthetic records built from the records they are
tested on. In the early task the preterm class, real and synthetic, lies in the 18-dimensional
span of its 19 real records in 22 features, so the result near 100% likely reflects a degenerate
QDA, not separable classes. Every claim is shown under r = 0.15 SD, under the digital-units
reading and under both treatments of undefined values; only tpehgdb-pa-top-ranked depends on
them, and only its outcome is marked as resting on an assumption.""")
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
EOF
grep -n "assumption" README.md reproduce_jager_2018.ipynb | grep -i "tpehg" | cut -c1-200
```

```
README.md:35:| TPEHG DB: PA features rank highest | Reproduced (assumption) |
README.md:36:| TPEHG DB: sample entropies most selected | Not reproduced (assumption) |
README.md:37:| TPEHG DB: classification of Table 10 | Reproduced (assumption) |
README.md:38:| TPEHG DB: better than other published methods | Not reproduced (assumption) |
reproduce_jager_2018.ipynb:1940:    "| tpehgdb-pa-top-ranked | elsewhere | reproduced (assumption), second notebook |\n",
reproduce_jager_2018.ipynb:1941:    "| tpehgdb-se-most-selected | elsewhere | not reproduced (assumption), second notebook |\n",
reproduce_jager_2018.ipynb:1942:    "| tpehgdb-table10-classification | elsewhere | reproduced (assumption), second notebook |\n",
reproduce_jager_2018.ipynb:1943:    "| tpehgdb-outperforms | elsewhere | not reproduced (assumption), second notebook |\n",
```

**Agent calls Bash**

```bash
cd entries/jager-2018; sed -i 's/| tpehgdb-se-most-selected | elsewhere | not reproduced (assumption), second notebook |/| tpehgdb-se-most-selected | elsewhere | not reproduced, second notebook |/; s/| tpehgdb-table10-classification | elsewhere | reproduced (assumption), second notebook |/| tpehgdb-table10-classification | elsewhere | reproduced, second notebook |/; s/| tpehgdb-outperforms | elsewhere | not reproduced (assumption), second notebook |/| tpehgdb-outperforms | elsewhere | not reproduced, second notebook |/' reproduce_jager_2018.ipynb
sed -i 's/^| TPEHG DB: sample entropies most selected | Not reproduced (assumption) |/| TPEHG DB: sample entropies most selected | Not reproduced |/; s/^| TPEHG DB: classification of Table 10 | Reproduced (assumption) |/| TPEHG DB: classification of Table 10 | Reproduced |/; s/^| TPEHG DB: better than other published methods | Not reproduced (assumption) |/| TPEHG DB: better than other published methods | Not reproduced |/' README.md
grep -n "assumption" reproduce_jager_2018_tpehgdb.ipynb | cut -c1-220; grep -n "tpehgdb-se-most\|tpehgdb-table10\|tpehgdb-outperf" reproduce_jager_2018*.ipynb | cut -c1-200
```

```
21:    "same for every record), the reading the outcomes rest on as an assumption, as in the main\n",
24:    "second assumption, and the rankings are shown under three treatments.\n",
110:    "# Main treatment (an assumption): an undefined value is set to the largest finite value of its\n",
137:    "feature over the other records, an assumption: it keeps every record and ranks an undefined\n",
257:    "**Result: reproduced, under the digital-units reading with undefined values set to the largest finite value (an assumption).** Ranked by the Bhattacharyya criterion on the ADASYN-balanced sets, the top-ranked fe
508:    "| tpehgdb-pa-top-ranked | reproduced (assumption) |\n",
525:    "them, and only its outcome is marked as resting on an assumption."
reproduce_jager_2018.ipynb:65:    "| tpehgdb-pa-top-ranked, tpehgdb-se-most-selected, tpehgdb-table10-classification, tpehgdb-outperforms | in `reproduce_jager_2018_tpehgdb.ipynb` |\n",
reproduce_jager_2018.ipynb:1941:    "| tpehgdb-se-most-selected | elsewhere | not reproduced, second notebook |\n",
reproduce_jager_2018.ipynb:1942:    "| tpehgdb-table10-classification | elsewhere | reproduced, second notebook |\n",
reproduce_jager_2018.ipynb:1943:    "| tpehgdb-outperforms | elsewhere | not reproduced, second notebook |\n",
reproduce_jager_2018_tpehgdb.ipynb:29:    "| tpehgdb-se-most-selected | yes |\n",
reproduce_jager_2018_tpehgdb.ipynb:30:    "| tpehgdb-table10-classification | yes |\n",
reproduce_jager_2018_tpehgdb.ipynb:31:    "| tpehgdb-outperforms | yes |"
reproduce_jager_2018_tpehgdb.ipynb:265:    "## tpehgdb-se-most-selected\n",
reproduce_jager_2018_tpehgdb.ipynb:277:     "claim:tpehgdb-se-most-selected"
reproduce_jager_2018_tpehgdb.ipynb:288:    "            Xb, yb = T.adasyn(X, y, seed_of(\"tpehgdb-se-most-selected\", off))\n",
reproduce_jager_2018_tpehgdb.ipynb:289:    "            jobs.append((Xb, yb, cols, seed_of(\"tpehgdb-se-most-selected\", off) + 1))\n",
reproduce_jager_2018_tpehgdb.ipynb:324:    "## tp
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/jager-2018; sed -n 14,26p reproduce_jager_2018_tpehgdb.ipynb; sed -n 40,50p README.md
```

```
"version and is pinned. Each record's header and signal file are checked against the version's\n",
    "SHA256SUMS.txt (its SHA-256 is printed below). The main notebook, `reproduce_jager_2018.ipynb`,\n",
    "holds the claims on PhysioNet tpehgt and the reasons for each choice of method.\n",
    "\n",
    "The features are those of the main notebook (M4, M7, M9 of the claims file), computed on the\n",
    "entire signals S1, S2 and S3 of each record. The sample entropy is computed under both readings\n",
    "of the tolerance (O1): r = 0.15 in the units the values are stored in (0.15/13107 mV here, the\n",
    "same for every record), the reading the outcomes rest on as an assumption, as in the main\n",
    "notebook; and r = 0.15 times the standard deviation of the signal (O1 a). Under the first\n",
    "reading the sample entropy is undefined for some records; how those values are treated is a\n",
    "second assumption, and the rankings are shown under three treatments.\n",
    "\n",
    "| Claim | Tested here |\n",
A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The paper gives the sample entropy tolerance as r = 0.15 without saying what it is relative to.
Taken in the units the values are stored in, it reproduces the paper's separation of
non-pregnant from pregnant records; taken as 0.15 times the standard deviation, it does not. The
outcomes marked "assumption" rest on the first reading. Under it the separation follows from
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/jager-2018; $TMPDIR/jv/bin/python - <<'EOF'
import json,re
p='reproduce_jager_2018_tpehgdb.ipynb'; nb=json.load(open(p))
for c in nb['cells']:
    s=''.join(c['source']); old="same for every record), the reading the outcomes rest on as an assumption, as in the main\n"
    if old in s: c['source']=s.replace(old,"same for every record), the reading adopted as an assumption, as in the main\n").splitlines(True)
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
r=open('README.md').read()
old="""outcomes marked "assumption" rest on the first reading. Under it the separation follows from
the 16-fold difference in stored gain between the non-pregnant and the pregnant records: with one
tolerance in mV for every record it disappears. This is a question for the paper's authors."""
assert old in r
r=r.replace(old,"""outcomes marked "assumption" rest on the first reading. Under it much of the separation comes
from the 16-fold difference in stored gain between the non-pregnant and the pregnant records: with
one tolerance in mV for every record the paper's Table 6 subsets give CA 54.59% to 86.26% in place
of 98.90% to 100%, though a selection rerun still reaches 95.28% to 99.81%. This is a question for
the paper's authors.""")
old2="""- `reproduce_jager_2018.ipynb`: the claims on tpehgt. It takes about 31 minutes,"""
assert old2 in r
r=r.replace(old2,"- `reproduce_jager_2018.ipynb`: the claims on tpehgt. It takes about 32 minutes,")
r=r.replace("- `reproduce_jager_2018_tpehgdb.ipynb`: the claims on the TPEHG DB, about 30 minutes,","- `reproduce_jager_2018_tpehgdb.ipynb`: the claims on the TPEHG DB, about 31 minutes,")
open('README.md','w').write(r)
e=open('entry.yaml').read()
e=e.replace("  runtime_minutes: 31\n- path: reproduce_jager_2018_tpehgdb.ipynb","  runtime_minutes: 32\n- path: reproduce_jager_2018_tpehgdb.ipynb").replace("  runtime_minutes: 30\nhelpers","  runtime_minutes: 31\nhelpers")
open('entry.yaml','w').write(e)
EOF
git diff README.md entry.yaml | grep '^[+-]'
```

```
--- a/entries/jager-2018/README.md
+++ b/entries/jager-2018/README.md
-| TPEHG DB: sample entropies most selected | Not reproduced (assumption) |
-| TPEHG DB: classification of Table 10 | Reproduced (assumption) |
-| TPEHG DB: better than other published methods | Not reproduced (assumption) |
+| TPEHG DB: sample entropies most selected | Not reproduced |
+| TPEHG DB: classification of Table 10 | Reproduced |
+| TPEHG DB: better than other published methods | Not reproduced |
-outcomes marked "assumption" rest on the first reading. Under it the separation follows from
-the 16-fold difference in stored gain between the non-pregnant and the pregnant records: with one
-tolerance in mV for every record it disappears. This is a question for the paper's authors.
+outcomes marked "assumption" rest on the first reading. Under it much of the separation comes
+from the 16-fold difference in stored gain between the non-pregnant and the pregnant records: with
+one tolerance in mV for every record the paper's Table 6 subsets give CA 54.59% to 86.26% in place
+of 98.90% to 100%, though a selection rerun still reaches 95.28% to 99.81%. This is a question for
+the paper's authors.
-- `reproduce_jager_2018.ipynb`: the claims on tpehgt. It takes about 31 minutes, most of it the
+- `reproduce_jager_2018.ipynb`: the claims on tpehgt. It takes about 32 minutes, most of it the
-- `reproduce_jager_2018_tpehgdb.ipynb`: the claims on the TPEHG DB, about 30 minutes, most of it
+- `reproduce_jager_2018_tpehgdb.ipynb`: the claims on the TPEHG DB, about 31 minutes, most of it
[... 6 more lines not kept]
```

**Agent**

Notebooks and README are done. Now the attempt record: notes, findings 3 and 4, the `assumed` flags, and the round-2 verification block. Checking the schema first.

**Agent calls Bash**

```bash
cd  ls schemas; grep -rn "verifications" -A80 schemas/attempt* | grep -n "findings\|agrees\|severity\|response\|reason\|proposed" | head -30
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
34:433-                "agrees"
40:439-                "agrees": {
43:442-                "reason": {
44:443-                  "description": "The verifier's reason, in its own words.",
47:446-                "response": {
48:447-                  "description": "What the author changed or replied, kept apart from the verifier's reason.",
67:466-          "findings": {
75:474-                "agrees"
79:478-                  "description": "The finding's number in this record's `findings`, from 1.",
```

**Agent calls Bash**

```bash
cd  sed -n 395,510p schemas/attempt.schema.json
```

```
}
          }
        ]
      }
    },
    "verifications": {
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
[... 96 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'EOF'
p='attempts/jager-2018-01.yaml'; r=open(p).read()
def rep(old,new,count=1):
    global r
    assert r.count(old)==count,(old,r.count(old)); r=r.replace(old,new)
rep("""Hz; 24 values lie below 1.08 Hz, most at the 1.0 Hz band edge, and 2 above 1.65 Hz. The upper end of (a) is within 1.5
    +- 0.15 Hz. In 13 of the 123 values the maximum within B1 is at the band edge, not a local maximum inside the band;""",
"""Hz; 24 values lie below 1.08 Hz (13 of them maxima at the lower band edge of 1.0 Hz, 11 local maxima inside B1) and 2
    above 1.65 Hz. The upper end of (a) is within 1.5 +- 0.15 Hz. In 13 of the 123 values, all at the lower edge, the maximum
    within B1 is at the band edge, not a local maximum inside the band;""")
rep("""    The near-perfect separation depends on the 16-fold smaller tolerance in mV that the digital-units reading gives the non-pregnant
    records, which follows from their stored gain.'""",
"""    The near-perfect separation by the Table 6 subsets depends on the 16-fold smaller tolerance in mV that the digital-units
    reading gives the non-pregnant records, which follows from their stored gain; with one tolerance in mV the separation
    is much reduced, not removed, since the rerun still reaches CA 95.28% or more.'""")
rep("""    50%. The result before cross-validation depends on synthetic records built from the test records.'""",
"""    50%. The result before cross-validation depends on synthetic records built from the test records. In that setting the
    early preterm class is itself degenerate: its 19 real and 121 synthetic records span 18 of the 22 dimensions, every one
    lies in the affine span of the 19 real records (off it by at most 2e-15 of its norm) and the term records lie off it (median
    4%, minimum 0.5%), so the CA and AUC of about 100% likely reflect a degenerate QDA, not separable classes. The outcome
    holds under every sample entropy reading and does not rest on the assumption.'""")
rep("""    of Table 7 (99.06% where it prints 99.06%, 100% with one TOCO sample entropy), but""",
"""    of Table 7 (99.06% where it prints 99.06%, and with one TOCO sample entropy 100% in three of four tasks and 98.96% in
    the fourth), but""")
rep("""    0%): the 17 or 18 real early preterm records of a training fold give a singular covariance in 22 features, and held-out
    preterm records lie off their span. Question for the authors:""",
"""    0%): the 17 or 18 real early preterm records of a training fold give a singular covariance in 22 features, and held-out
    preterm records lie off their span. With ADASYN on the whole set the early preterm class, real and synthetic, lies in
    the 18-dimensional span of its 19 real records, and term records lie off it, so the accuracy of about 100% likely reflects
    this degeneracy, not separable classes. Question for the authors:""")
# remove assumed: true from three tpehgdb outcomes
for claim, nxt in [("tpehgdb-se-most-selected","  - 22\n  - 32\n  assumed: true\n"),
                   ("tpehgdb-table10-classification","  - 99.09\n  assumed: true\n"),
                   ("tpehgdb-outperforms","  - 100.0\n  assumed: true\n")]:
    i=r.index("- claim: "+claim+"\n"); j=r.index(nxt,i); assert j-i<400
    r=r[:j]+nxt.replace("  assumed: true\n","")+r[j+len(nxt):]
open(p,'w').write(r)
EOF
grep -n "assumed: true" attempts/jager-2018-01.yaml
```

```
230:  assumed: true
298:  assumed: true
350:  assumed: true
380:  assumed: true
418:  assumed: true
451:  assumed: true
```

**Agent calls Bash**

```bash
cd  python3 - <<'EOF'
p='attempts/jager-2018-01.yaml'; r=open(p).read()
old="""  - Sample entropy under both readings of O1, r = 0.15 in stored units (0.15/13107 mV for every record) and r = 0.15 SD; the
    outcome rests on the first, as in the main notebook, an assumption. Round 1 ran only the first.
"""
new="""  - Sample entropy under both readings of O1, r = 0.15 in stored units (0.15/13107 mV for every record) and r = 0.15 SD; the
    first is adopted as in the main notebook, but the outcome is the same under both readings and both treatments of undefined
    values at the claim's seed, so it does not rest on the assumption. Round 1 ran only the first.
"""
assert r.count(old)==3
i=r.index("- claim: tpehgdb-se-most-selected\n")
r=r[:i]+r[i:].replace(old,new)
open(p,'w').write(r)
EOF
grep -c "does not rest on the assumption" attempts/jager-2018-01.yaml
```

```
3
```

**Agent calls Bash**

```bash
cd  python3 - <<'EOF'
import yaml
p='attempts/jager-2018-01.yaml'
nonse = {
 "tpehgt-composition": (19, "partially_reproduced", " The non-pregnant interval length (102 s against 92 s) still cannot be checked.", "No change; the difference stays recorded as finding 2, which the verifier rated minor, as recorded."),
 "labor-split-counts": (22, "reproduced", "", None),
 "fig5-6-example-spectrograms": (26, "reproduced", "", None),
 "fig7-b1-peak-frequency": (30, "not_reproduced", " Of the sentence \"24 values lie below 1.08 Hz, most at the band edge of 1.0 Hz\" (cell 31 and the notes): cell 30 counts 13 edge maxima in all, without saying which edge; fewer than 13 of the 24 can be at 1.0 Hz unless every edge maximum is at the lower edge, and the count below 1.08 Hz falls by only 9 in the inner-maximum variant.",
   "Added the output asked for: cell 30 now prints that all 13 edge maxima are at the lower edge (1.0 Hz), 0 at the upper edge, and that of the 24 values below 1.08 Hz, 13 are edge maxima and 11 local maxima inside B1. Cell 31 and the notes now say this in place of \"most at the band edge\". Outcome unchanged."),
 "harmonics-b2-b3": (33, "reproduced", "", None),
 "table1-contraction-pa-b1": (36, "not_reproduced", " Of the sentence \"The largest departures are S3 term labor ... and S2 term labor\" (cell 37): S2 term labor is third, whether departures are measured relative to the printed value (TOCO preterm nonlabor is 47% off against 44%) or in absolute terms (S1 and TOCO term nonlabor are larger).",
   "Cell 36 now prints the four largest relative and absolute departures (relative, from the unrounded medians: S3 term labor -50%, TOCO preterm nonlabor +44%, S2 term labor -43%; absolute: S3 term labor, S1 term nonlabor, TOCO term nonlabor, S2 term labor). Cell 37 now names S2 term labor third in relative terms and lists the largest absolute departures. Outcome unchanged."),
 "table1-dummy-pa-b1": (39, "not_reproduced", "", None),
 "table1-ratio-toco-s2": (43, "not_reproduced", "", None),
 "fig13-dummy-above-contraction": (46, "partially_reproduced", "", None),
 "fig13-s1-strongest-dummy": (49, "reproduced", "", None),
 "term-above-preterm-pa-b1": (52, "partially_reproduced", " Seed sensitive.", None),
 "fig13-term-labor-drop": (55, "reproduced", "", None),
 "fig15-nonpregnant-like-preterm": (58, "reproduced", "", None),
 "fig15-dummy-more-separable": (61, "partially_reproduced", "", None),
 "table2-pa-top-ranked": (67, "reproduced", "", None),
 "table3-pa-b1-classification": (70, "not_reproduced", "", None),
 "table6-nonpregnant-one-toco-feature": (78, "not_reproduced", "", None),
}
r=yaml.safe_load(open(p))
outc={o['claim']:o['outcome'] for o in r['outcomes']}
res=[]
assume = {
 "fig16-se-b1-toco": ("Cell 64. In round 1 I disagreed. I now agree under the adopted reading, because (i) fails under every treatment of undefined values. The criterion says \"both readings of O1\" but does not say which one decides. Under r = 0.15 SD this claim would be partially reproduced, and the notes say so. The assumption (r = 0.15 in stored digital units, undefined SE set to the largest finite value) is stated in deviations and reasonable: it is the only reading under which the paper's own single-TOCO-SE subsets give Table 7. Remaining point: the outcome rests on a reading that the attempt itself shows to be an artefact of the stored gain; this is stated.",
   "No change of outcome. The remaining point is stated in the notes, the deviations and finding 3; no outcome is proposed for change."),
 "table4-s2-se-b2-most-selected": ("Cell 75. In round 1 I disagreed. I now agree at the claim's seed: S2 SE_B3 is selected 8 times against 7 for S2 SE_B2. It is fragile, because the other four seeds give partially reproduced under the same reading. It is flagged seed sensitive. Remaining point: table4 is decided by the claim's seed against the other four seeds.",
   "No change. The outcome follows the claim's seed, as the protocol requires, and stays marked seed sensitive with the other seeds' results in the notes."),
 "table5ab-preterm-term-classification": ("Cell 82. Seed sensitive, and correctly flagged. Matches my round-1 recount. Remaining point: table5ab is decided by the claim's seed against the other four seeds.",
   "No change. The outcome follows the claim's seed and stays marked seed sensitive, with the other seeds in the notes."),
 "table5cd-labor-nonlabor-classification": ("Cell 85. Matches my round-1 recount.", "No change."),
 "table7-nonpregnant-classification": ("Cell 88. The digital-units assumption is stated, and it is the only reading under which the paper's own single-TOCO-SE subsets give Table 7; the exact 99.06% match is weak evidence for it, as the record notes (105 of 106 intervals). Of the README sentence \"with one tolerance in mV for every record it disappears\": cell 88 shows the Table 6 subsets drop to 54.59-86.26%, but the rerun selection still gives 95.28-99.81%, with 3 or 4 of 8 at or above 98%, and in cell 78 with the mV tolerance a single TOCO SE reaches a CV MCE of about 0.12; the separation shrinks, it does not disappear. Of cell 91, \"thus follows from the stored gain\": cells 78 and 88 support \"is much reduced\", not \"follows from\". Of finding 3, \"100% with one TOCO sample entropy\": in cell 88, np-t contraction S2+TOCO with the Table 6 subset gives 98.96%; the 100% holds in 3 of 4 tasks. Remaining point: table7 \"reproduced\" reproduces the artefact of the stored gain; this is stated.",
   "No change of outcome. Rewrote the README sentence (the Table 6 subsets give 54.59% to 86.26% with one tolerance in mV, while a rerun still reaches 95.28% to 99.81%), the cell 91 summary (\"much reduced when the stored gain is taken out\", with the single TOCO subsets at 55.31% to 85.85%), the last sentence of cell 89 and of the notes, and finding 3 (100% in three of four tasks, 98.96% in the fourth)."),
 "tpehgdb-pa-top-ranked": ("tpehgdb cell 9. The largest-finite fill was adopted after round 1. It is still reasonable, because leaving out the 21 records and using r = 0.15 SD give the same result.", "No change."),
 "tpehgdb-se-most-selected": ("tpehgdb cell 12. It fails under every reading at the claim's seed, so it carries assumed: true without depending on it; the README labels it \"(assumption)\" for the same reason. The outcome is unaffected.",
   "Removed assumed: true and the \"(assumption)\" labels in the README and both notebooks' summaries and result cells; the deviation now says that the outcome is the same under every reading."),
 "tpehgdb-table10-classification": ("tpehgdb cell 15. It holds under every reading, so it carries assumed: true without depending on it; the outcome is unaffected. Remaining point: in the early TPEHG DB task, all preterm records, real and ADASYN, lie in the span of 19 real records, which is rank-deficient in 22 features. The about 100% likely reflects that degeneracy, not separability. Finding 4 covers this only in part.",
   "Removed assumed: true and the labels, as for tpehgdb-se-most-selected. Added the output: tpehgdb cell 16 now prints, for ADASYN on the whole set, that the 19 real and 121 synthetic early preterm records have rank 18 in 22 features, all lie in the affine span of the real ones (off it by at most 1.8e-15 of their norm), and term records lie off it (median 4%, minimum 0.5%). Cell 17, the summary, the notes and finding 4 now say that the about 100% likely reflects this degeneracy. The outcome stays reproduced, since the criterion is met on the printed values."),
 "tpehgdb-outperforms": ("tpehgdb cell 19. It fails under every reading at the claim's seed, so it carries assumed: true without depending on it. The outcome is unaffected.",
   "Removed assumed: true and the labels, as for tpehgdb-se-most-selected."),
}
for o in r['outcomes']:
    c=o['claim']
    if c in nonse:
        cell, out, extra, resp = nonse[c]
        nb = "tpehgdb notebook" if c.startswith("tpehgdb") else "Main notebook"
        reason = f"{nb}, cell {cell}: matches the claims-file criterion applied to the printed outputs.{extra}"
        resp = resp or "No change."
        assert out==outc[c], c
    else:
        reason, resp = assume[c]
    res.append({"claim":c,"agrees":True,"outcome":outc[c],"reason":reason,"response":resp})
print(len(res))
import json
open('/tmp/claude/res.json','w') if False else None
yaml_txt = yaml.safe_dump([{"date":"2026-12-03","kind":"agent","by":"Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebooks)",
  "reviewed":"The full executed notebooks of round 1's revision with their conclusions and summaries, the helper module, the claims file, the attempt record and the README, with the paper's full text. Its report is transcripts/jager-2018/verifier-2-report.md. No finding was rated critical, so none was up for review; it judged the minor ratings of findings 1 and 2 right.",
  "results":res}], sort_keys=False, width=120, allow_unicode=True)
txt=open(p).read().rstrip('\n')+'\n'
ind='\n'.join(l for l in yaml_txt.splitlines())
open(p,'w').write(txt+ind+'\n')
EOF
tail -5 attempts/jager-2018-01.yaml; python3 -c "import yaml;d=yaml.safe_load(open('attempts/jager-2018-01.yaml'));print(len(d['verifications']), [len(v['results']) for v in d['verifications']])"
```

```
Traceback (most recent call last):
  File "<stdin>", line 52, in <module>
AssertionError: fig15-nonpregnant-like-preterm
  - claim: tpehgdb-outperforms
    agrees: true
    outcome: not_reproduced
    reason: 'tpehgdb notebook, cell 16: 10-fold CA for all records is 94.60, not above 96.25, at every seed.'
    response: No change; under the revised treatment CA is 94.16 under the claim's seed and at most 96.09 over seeds and readings.
1 [26]
```

**Agent calls Bash**

```bash
cd  history 2>/dev/null | tail -1 >/dev/null; echo ok
```

```
ok
```

**Agent**

Fixing a wrong outcome label in my round-2 script (fig15-nonpregnant-like-preterm is partially reproduced) and appending the block.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/v2.py <<'EOF'
import yaml
p='attempts/jager-2018-01.yaml'
nonse = {
 "tpehgt-composition": (19, " The non-pregnant interval length (102 s against 92 s) still cannot be checked.", "No change; the difference stays recorded as finding 2, which the verifier rated minor."),
 "labor-split-counts": (22, "", None),
 "fig5-6-example-spectrograms": (26, "", None),
 "fig7-b1-peak-frequency": (30, " Of the sentence \"24 values lie below 1.08 Hz, most at the band edge of 1.0 Hz\" (cell 31 and the notes): cell 30 counts 13 edge maxima in all, without saying which edge; fewer than 13 of the 24 can be at 1.0 Hz unless every edge maximum is at the lower edge, and the count below 1.08 Hz falls by only 9 in the inner-maximum variant.",
   "Added the output asked for: cell 30 now prints that all 13 edge maxima are at the lower edge (1.0 Hz), none at the upper edge, and that of the 24 values below 1.08 Hz, 13 are edge maxima and 11 local maxima inside B1. Cell 31 and the notes now say this in place of \"most at the band edge\". Outcome unchanged."),
 "harmonics-b2-b3": (33, "", None),
 "table1-contraction-pa-b1": (36, " Of the sentence \"The largest departures are S3 term labor ... and S2 term labor\" (cell 37): S2 term labor is third, whether departures are measured relative to the printed value (TOCO preterm nonlabor is 47% off against 44%) or in absolute terms (S1 and TOCO term nonlabor are larger).",
   "Cell 36 now prints the four largest relative and absolute departures (relative, from the unrounded medians: S3 term labor -50%, TOCO preterm nonlabor +44%, S2 term labor -43%; absolute: S3 term labor, S1 term nonlabor, TOCO term nonlabor, S2 term labor). Cell 37 now names S2 term labor third in relative terms and lists the largest absolute departures. Outcome unchanged."),
 "table1-dummy-pa-b1": (39, "", None),
 "table1-ratio-toco-s2": (43, "", None),
 "fig13-dummy-above-contraction": (46, "", None),
 "fig13-s1-strongest-dummy": (49, "", None),
 "term-above-preterm-pa-b1": (52, " Seed sensitive.", None),
 "fig13-term-labor-drop": (55, "", None),
 "fig15-nonpregnant-like-preterm": (58, "", None),
 "fig15-dummy-more-separable": (61, "", None),
 "table2-pa-top-ranked": (67, "", None),
 "table3-pa-b1-classification": (70, "", None),
 "table6-nonpregnant-one-toco-feature": (78, "", None),
}
assume = {
 "fig16-se-b1-toco": ("Cell 64. In round 1 I disagreed. I now agree under the adopted reading, because (i) fails under every treatment of undefined values. The criterion says \"both readings of O1\" but does not say which one decides. Under r = 0.15 SD this claim would be partially reproduced, and the notes say so. The assumption (r = 0.15 in stored digital units, undefined SE set to the largest finite value) is stated in deviations and reasonable: it is the only reading under which the paper's own single-TOCO-SE subsets give Table 7. Remaining point: the outcome rests on a reading that the attempt itself shows to be an artefact of the stored gain; this is stated.",
   "No change of outcome. The remaining point is stated in the notes, the deviations and finding 3; no change of outcome is proposed."),
 "table4-s2-se-b2-most-selected": ("Cell 75. In round 1 I disagreed. I now agree at the claim's seed: S2 SE_B3 is selected 8 times against 7 for S2 SE_B2. It is fragile, because the other four seeds give partially reproduced under the same reading. It is flagged seed sensitive. Remaining point: table4 is decided by the claim's seed against the other four seeds.",
   "No change. The outcome follows the claim's seed, as the protocol requires, and stays marked seed sensitive with the other seeds' results in the notes."),
 "table5ab-preterm-term-classification": ("Cell 82. Seed sensitive, and correctly flagged. Matches my round-1 recount. Remaining point: table5ab is decided by the claim's seed against the other four seeds.",
   "No change. The outcome follows the claim's seed and stays marked seed sensitive, with the other seeds in the notes."),
 "table5cd-labor-nonlabor-classification": ("Cell 85. Matches my round-1 recount.", "No change."),
 "table7-nonpregnant-classification": ("Cell 88. The digital-units assumption is stated, and it is the only reading under which the paper's own single-TOCO-SE subsets give Table 7; the exact 99.06% match is weak evidence for it, as the record notes (105 of 106 intervals). Of the README sentence \"with one tolerance in mV for every record it disappears\": cell 88 shows the Table 6 subsets drop to 54.59-86.26%, but the rerun selection still gives 95.28-99.81%, with 3 or 4 of 8 at or above 98%, and in cell 78 with the mV tolerance a single TOCO SE reaches a CV MCE of about 0.12; the separation shrinks, it does not disappear. Of cell 91, \"thus follows from the stored gain\": cells 78 and 88 support \"is much reduced\", not \"follows from\". Of finding 3, \"100% with one TOCO sample entropy\": in cell 88, np-t contraction S2+TOCO with the Table 6 subset gives 98.96%; the 100% holds in 3 of 4 tasks. Remaining point: table7 \"reproduced\" reproduces the artefact of the stored gain; this is stated.",
   "No change of outcome. Rewrote the README sentence (with one tolerance in mV the Table 6 subsets give 54.59% to 86.26%, while a rerun still reaches 95.28% to 99.81%), the cell 91 summary (\"much reduced when the stored gain is taken out\", the single TOCO subsets then giving 55.31% to 85.85%), the last sentence of cell 89 and of the notes, and finding 3 (100% in three of four tasks, 98.96% in the fourth)."),
 "tpehgdb-pa-top-ranked": ("tpehgdb cell 9. The largest-finite fill was adopted after round 1. It is still reasonable, because leaving out the 21 records and using r = 0.15 SD give the same result.", "No change."),
 "tpehgdb-se-most-selected": ("tpehgdb cell 12. It fails under every reading at the claim's seed, so it carries assumed: true without depending on it; the README labels it \"(assumption)\" for the same reason. The outcome is unaffected.",
   "Removed assumed: true and the \"(assumption)\" labels in the README and in both notebooks' summaries and result cells; the deviation now says that the outcome is the same under every reading."),
 "tpehgdb-table10-classification": ("tpehgdb cell 15. It holds under every reading, so it carries assumed: true without depending on it; the outcome is unaffected. Remaining point: in the early TPEHG DB task, all preterm records, real and ADASYN, lie in the span of 19 real records, which is rank-deficient in 22 features. The about 100% likely reflects that degeneracy, not separability. Finding 4 covers this only in part.",
   "Removed assumed: true and the labels, as for tpehgdb-se-most-selected. Added the output: tpehgdb cell 16 now prints, for ADASYN on the whole set, that the 19 real and 121 synthetic early preterm records have rank 18 in 22 features and all lie in the affine span of the real ones (off it by at most 1.8e-15 of their norm), while term records lie off it (median 4%, minimum 0.5%). Cell 17, the summary, the notes and finding 4 now say that the about 100% likely reflects this degeneracy. The outcome stays reproduced, since the criterion is met on the printed values."),
 "tpehgdb-outperforms": ("tpehgdb cell 19. It fails under every reading at the claim's seed, so it carries assumed: true without depending on it. The outcome is unaffected.",
   "Removed assumed: true and the labels, as for tpehgdb-se-most-selected."),
}
r=yaml.safe_load(open(p))
assert len(r['verifications'])==1
res=[]
for o in r['outcomes']:
    c=o['claim']
    if c in nonse:
        cell, extra, resp = nonse[c]
        nb = "tpehgdb notebook" if c.startswith("tpehgdb") else "Main notebook"
        reason = f"{nb}, cell {cell}: matches the claims-file criterion applied to the printed outputs.{extra}"
        resp = resp or "No change."
    else:
        reason, resp = assume[c]
    res.append({"claim":c,"agrees":True,"outcome":o['outcome'],"reason":reason,"response":resp})
assert len(res)==26 and set(nonse)|set(assume)=={o['claim'] for o in r['outcomes']}
block=[{"date":"2026-12-03","kind":"agent","by":"Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebooks)",
  "reviewed":"The full executed notebooks of the round-1 revision, with their conclusions and summaries, the helper module, the claims file, the attempt record and the README, with the paper's full text. Its report is transcripts/jager-2018/verifier-2-report.md. The record rates no finding critical, so none was up for review; of findings 1 and 2 it said that minor is right.",
  "results":res}]
txt=open(p).read().rstrip('\n')+'\n'
open(p,'w').write(txt+yaml.safe_dump(block, sort_keys=False, width=120, allow_unicode=True))
d=yaml.safe_load(open(p)); print(len(d['verifications']), [len(v['results']) for v in d['verifications']])
EOF
python3 $TMPDIR/v2.py
```

```
2 [26, 26]
```

**Agent calls Bash**

```bash
cd  date -u; python tools/entry.py check entries/jager-2018 2>&1 | tail -15; grep -n "—\|rather" attempts/jager-2018-01.yaml entries/jager-2018/README.md | head; ls tools
```

```
Thu Dec  3 10:26:26 UTC 2026
0 error(s)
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
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "attempts/\|def check\|verifications\|proposed" tools/entry.py | head -20
```

```
179:def check(entry_dir: Path) -> Report:
414:        for r, rnd in enumerate(attempt.get("verifications") or [], 1):
422:        for rnd in (attempt.get("verifications") or [])[1:]:
444:                                    f"verification agreed with {verified!r}; record the change under `proposed`, "
```

**Agent**

Checks pass with 0 errors, including the attempt record. Re-running the entry so the executed copies carry the corrected text (about an hour).

**Agent calls Bash**

```bash
python tools/entry.py all entries/jager-2018 2>&1 | tail -5; date -u
```

```
Installed kernelspec registry-jager-2018 in executed/jager-2018/.venv/share/jupyter/kernels/registry-jager-2018
0 error(s)
pass  reproduce_jager_2018.ipynb  (1944 s)
pass  reproduce_jager_2018_tpehgdb.ipynb  (1798 s)
Thu Dec  3 11:29:16 UTC 2026
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json
for f,cells in [('reproduce_jager_2018.ipynb',[30,36,92]),('reproduce_jager_2018_tpehgdb.ipynb',[16,22])]:
    nb=json.load(open('executed/jager-2018/'+f))
    for i in cells:
        t=''.join(''.join(o.get('text','')) for o in nb['cells'][i].get('outputs',[]))
        print(f,i,'\n'.join(t.splitlines()[-3:]))
EOF
git status --short | grep -v '^??'
```

```
reproduce_jager_2018.ipynb 30 (b) within 1.08 to 1.65 Hz: False
values below 1.08 Hz: 15 above 1.65 Hz: 3
edge maxima at the lower edge (1.0 Hz): 13, at the upper edge (2.2 Hz): 0; of the 24 values below 1.08 Hz, 13 are edge maxima and 11 local maxima inside B1
reproduce_jager_2018.ipynb 36 largest absolute departures: term labor S3 -0.033, term nonlabor S1 -0.025, term nonlabor TOCO -0.020, term labor S2 -0.017

intervals per group: {'preterm labor': 12, 'preterm nonlabor': 35, 'term labor': 12, 'term nonlabor': 41}
reproduce_jager_2018.ipynb 92 notebook ran in 32.2 min
reproduce_jager_2018_tpehgdb.ipynb 16 
early records, ADASYN on the whole set: 19 real and 121 synthetic preterm records, 22 features; rank of the centred preterm class 18; preterm cov. eigenvalue ratio min/max -5.58e-19
fraction of each record off the span of the real preterm records: preterm (real and synthetic) at most 1.8e-15; term median 0.04, minimum 0.00536
reproduce_jager_2018_tpehgdb.ipynb 22 notebook ran in 29.9 min
 M attempts/jager-2018-01.yaml
 M entries/jager-2018/README.md
 M entries/jager-2018/entry.yaml
 M entries/jager-2018/reproduce_jager_2018.ipynb
 M entries/jager-2018/reproduce_jager_2018_tpehgdb.ipynb
```

**Agent**

I've finished round 2. No outcome changed and none is proposed for change. The verifier agreed with all 26 outcomes, so the counts stay at 11 reproduced, 5 partially reproduced and 10 not reproduced. I re-ran the entry with `python tools/entry.py all entries/jager-2018`: both notebooks pass (32.2 and 29.9 min), the checks report 0 errors, and the new numbers match the text.

**Sentences the verifier said the outputs did not support, now corrected:**
- **README, mV tolerance.** I removed "disappears". It now says that with one tolerance in mV the paper's Table 6 subsets drop to 54.59–86.26%, but a rerun selection still reaches 95.28–99.81%.
- **Main notebook summary (cell 91).** "Follows from the stored gain" now reads "much reduced when the stored gain is taken out". It adds that the single TOCO subsets then give 55.31–85.85%. I made the same correction in cell 89 and in the table7 notes.
- **Fig 7 (cell 31 and notes).** Cell 30 now prints which band edge the maxima sit at. All 13 are at the lower edge (1.0 Hz). Of the 24 values below 1.08 Hz, 13 are those edge maxima and 11 are peaks inside the band. The text now says exactly this.
- **Table 1 (cell 37).** Cell 36 now prints the largest relative and absolute departures. S2 term labor is third (−43%), after S3 term labor (−50%) and TOCO preterm nonlabor (+44%). The text names all three.
- **Finding 3.** It now says 100% in three of four tasks and 98.96% in the fourth.
- **Runtimes.** I updated them in the README and `entry.yaml`.

**Other remaining points:**
- **TPEHG DB Table 10.** The verifier suspected that the ~100% for early records comes from a degenerate class, not real separation. The new output in tpehgdb cell 16 confirms it. The 19 real and 121 synthetic preterm records have rank 18 in 22 features, and all of them lie on the span of the 19 real ones. The term records lie off that span. Cell 17, the summary, the notes and finding 4 now say the ~100% likely reflects this. The outcome stays reproduced, because the claim's criterion is met on the printed values.
- **`assumed` flags.** Three TPEHG DB outcomes (most selected features, Table 10, comparison with other methods) come out the same under every reading. I removed `assumed: true` from them, along with the "(assumption)" labels in the README and both notebooks. Only the TPEHG DB ranking claim still rests on the assumption.
- **Stored-gain artefact behind table7, fig16 and table6.** This was already stated, and I made no change.
- **Seed dependence of table4 and table5ab.** The outcomes follow the claim's own seed, as the protocol requires, and both stay flagged seed sensitive.

**Recorded:** the round-2 entry under `verifications` gives all 26 claims, each with the verifier's reason and my response. The record rates no finding critical, so the round has no `findings` list. The verifier said `minor` is right for findings 1 and 2, and I noted that.

**Not done:**
- The non-pregnant interval length (102 s in the files against 92 s in the paper) still cannot be checked against the paper's source. It stays as finding 2.
- I added no question to `questions/jager-2018.yaml`, because the verifier reported no place where the claims file misreads the paper.

Nothing is committed, as instructed.

## End of run

44 turns, 131 minutes, $3.98 at API prices, result: success.
