# novak-2019 · author-revise-1 · run 46485724356

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/novak-2019/verifier-1-report.md; ls entries/novak-2019 entries/novak-2019/*; wc -l docs/protocol.md
```

```
Mon Nov 30 18:42:27 UTC 2026
**A. Outcomes**

| Claim | Outcome | Reason |
|---|---|---|
| participant-flow | reproduced | Cell 19: 9 randomized to INI, 6 to placebo and 14 analysed, all exact. The 16 dataset rows match the 16 who consented; the 21 contacted cannot be tested. |
| medications | blocked (data_missing) | The archive (SHA256SUMS.txt) holds only PD-Table1/2, the data dictionary, LICENSE and 15 reference PDFs. No column in either table records medication. |
| table1-demographics | not_reproduced | Cell 21: 13 of 14 values are within tolerance. Placebo disease duration is 5.17 against 4.6 (tolerance 0.46; SD 2.0 against 1.7). The claims file removed partial-reproduction rules. Levodopa equivalent dose is not in the dataset. |
| table1-groups-similar | reproduced | Cell 23: the smallest p across every KS and chi-squared reading is 0.278. Sex (0.334) and race (likelihood-ratio 0.278) match the printed p. The KS p values (0.46–0.66) do not match the printed 0.59/0.67/0.72. Levodopa equivalent dose cannot be tested. |
| baseline-outcomes-similar | not_reproduced | Cell 29: all eight means are within tolerance. FAS fails on both readings the criterion allows: M1 p = 0.021, and baseline alone with age p = 0.041 (0.037 without age, Welch 0.026). Only M2 gives p ≥ 0.05 for all four, and M2 tests change, not baseline. |
| fas-total-ini-better-than-placebo | reproduced | Cell 31: under the adopted M1, p = 0.0214 (printed 0.02). The four means are within tolerance, INI rises by 2.25 and placebo falls by 2.0. Under M2, p = 0.27, which would make it partial (see B1). |
| fas-percent-change | reproduced | Cell 33, reading (a): INI 5.81% (5.6 ± 0.56) and placebo −6.09%, within tolerance of both −6.5 and −6.4. |
| fas-letters | reproduced | Cells 25/35: under M1, S p = 0.025, F 0.090, A 0.083, and all 12 means are within tolerance. In the data the placebo F and A means fall, against the paper's sentence; the criterion does not judge that. |
| fas-within-group-unchanged | 
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md | head -80
```

```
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
795:### Round 2: with the author's conclusions
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 199,240p docs/protocol.md; sed -n 483,680p docs/protocol.md; sed -n 766,819p docs/protocol.md
```

```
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

Do this before any analysis.

[... 275 more lines not kept]
```

**Agent calls Bash**

```bash
ls attempts | grep novak; cat attempts/novak-2019-01.yaml; ls questions | grep novak; ls executed/novak-2019 2>/dev/null
```

```
novak-2019-01.yaml
schema_version: 3
id: novak-2019-01
datasets:
- archive: physionet
  id: inipdmsa
  version: '1.0'
  doi: 10.13026/bn1x-my19
  relation: primary
paper: doi:10.1371/journal.pone.0214364
date: 2026-11-30
entry: novak-2019
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-5
    protocol: pilot-20
[... 387 more lines not kept]
```

**Agent calls Bash**

```bash
ls claims/ | grep novak; grep -n "table1-demographics" -A40 claims/novak-2019.yaml | head -70; cat questions/novak-2019.yaml 2>/dev/null | head -30
```

```
novak-2019.yaml
100:- id: table1-demographics
101-  statement: Table 1 gives the analysed groups' demographics; INI (n = 8) and placebo (n = 6)
102-    were aged 63.3 and 62.2 years, 6/2 and 3/3 men/women, 7/1 and 6/0 white/African American,
103-    with BMI 23.9 and 28.8, disease duration 6.8 and 4.6 years, and levodopa equivalent dose
104-    733.8 and 778.2.
105-  source: Table 1
106-  quote: The INI group included eight subjects (two women) and placebo group included six
107-    subjects (three women)
108-  expected:
109-  - quantity: INI age, mean
110-    value: 63.3
111-    tolerance: 6.33
112-    unit: years
113-  - quantity: placebo age, mean
114-    value: 62.2
115-    tolerance: 6.22
116-    unit: years
117-  - quantity: INI men
118-    value: 6
[... 51 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 140,192p claims/novak-2019.yaml; grep -n -i "partial" claims/novak-2019.yaml docs/protocol.md | head -30
```

```
tolerance: 0
  - quantity: INI BMI, mean
    value: 23.9
    tolerance: 2.39
  - quantity: placebo BMI, mean
    value: 28.8
    tolerance: 2.88
  - quantity: INI disease duration, mean
    value: 6.8
    tolerance: 0.68
    unit: years
  - quantity: placebo disease duration, mean
    value: 4.6
    tolerance: 0.46
    unit: years
  - quantity: INI levodopa equivalent dose, mean
    value: 733.8
    tolerance: 73.38
    unit: as printed, mcg
  - quantity: placebo levodopa equivalent dose, mean
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/novak-2019; python -c "
import json;nb=json.load(open('reproduce_novak_2019.ipynb'))
for i,c in enumerate(nb['cells']):
  print('=====',i,c['cell_type'],c['metadata'].get('tags'));print(''.join(c['source'])[:1500])
"; wc -l inipd.py; cat README.md entry.yaml
```

```
<persisted-output>
Output too large (49.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b086545c-35c3-4d25-84ed-b0abe9cca400/tool-results/bo18invpv.txt

Preview (first 2KB):
===== 0 markdown None
# Reproducing Novak, Pimentel Maldonado and Novak (2019) from PhysioNet inipdmsa 1.0

**Paper.** Novak P, Pimentel Maldonado DA, Novak V (2019). Safety and preliminary efficacy of
intranasal insulin for cognitive impairment in Parkinson disease and multiple system atrophy: A
double-blinded placebo-controlled pilot study. *PLoS ONE* 14(4): e0214364.
[doi:10.1371/journal.pone.0214364](https://doi.org/10.1371/journal.pone.0214364). The claims file
(`claims/novak-2019.yaml`) was written from the version of record, open access (PMC6483338), with
Table 1 and Table 2; the supplement holds the CONSORT checklist and the study protocol, no results.
The paper links no analysis code (JMP 13).

**Dataset.** [PhysioNet inipdmsa](https://physionet.org/content/inipdmsa/1.0/), version 1.0,
[doi:10.13026/bn1x-my19](https://doi.org/10.13026/bn1x-my19), open access. Version 1.0 is pinned
because it is the only published version, and the one the paper's data statement points to
(`alpha.physionet.org/content/inipdmsa/1/`). The files are read whole from
`https://physionet.org/files/inipdmsa/1.0/` into memory and checked against the version's
[... 29 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b086545c-35c3-4d25-84ed-b0abe9cca400/tool-results/bo18invpv.txt"
}
```

```
1	===== 0 markdown None
2	# Reproducing Novak, Pimentel Maldonado and Novak (2019) from PhysioNet inipdmsa 1.0
3	
4	**Paper.** Novak P, Pimentel Maldonado DA, Novak V (2019). Safety and preliminary efficacy of
5	intranasal insulin for cognitive impairment in Parkinson disease and multiple system atrophy: A
6	double-blinded placebo-controlled pilot study. *PLoS ONE* 14(4): e0214364.
7	[doi:10.1371/journal.pone.0214364](https://doi.org/10.1371/journal.pone.0214364). The claims file
8	(`claims/novak-2019.yaml`) was written from the version of record, open access (PMC6483338), with
9	Table 1 and Table 2; the supplement holds the CONSORT checklist and the study protocol, no results.
10	The paper links no analysis code (JMP 13).
11	
12	**Dataset.** [PhysioNet inipdmsa](https://physionet.org/content/inipdmsa/1.0/), version 1.0,
13	[doi:10.13026/bn1x-my19](https://doi.org/10.13026/bn1x-my19), open access. Version 1.0 is pinned
14	because it is the only published version, and the one the paper's data statement points to
15	(`alpha.physionet.org/content/inipdmsa/1/`). The files are read whole from
16	`https://physionet.org/files/inipdmsa/1.0/` into memory and checked against the version's
17	`SHA256SUMS.txt`:
18	
19	| File | SHA-256 |
20	|---|---|
[... 756 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 100,209p inipd.py
```

```
"UPDRS I": ("updrs1_base", "updrs1_tre1"),
    "UPDRS II": ("updrs2_base", "updrs2_tre1"),
    "UPDRS III": ("updrs3_base", "updrs3_tre1"),
    "bradykinesia": ("brady_base", "brady_tre1"),
    "glucose (mg/dl)": ("pre1_glucose", "post_glucose"),
}


def read_bytes(path: str) -> tuple[bytes, str]:
    """Read one file of the pinned version whole, and check its SHA-256 against SHA256SUMS.txt."""
    with fsspec.open(BASE_URL + path, "rb", block_size=2**20) as f:
        data = f.read()
    digest = hashlib.sha256(data).hexdigest()
    if digest != SHA256[path]:
        raise ValueError(f"{path}: SHA-256 {digest} differs from SHA256SUMS.txt {SHA256[path]}")
    return data, digest


def load() -> dict:
    """The three tables, raw, plus one analysis frame `subjects` with one row per subject."""
[... 90 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls -a; ls .venv* envs 2>/dev/null | head; python -c "import pandas, statsmodels, scipy, fsspec; print(scipy.__version__)"; python tools/entry.py --help | head -20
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
[... 64 more lines not kept]
```

**Agent**

I'll set up a scratch environment from the entry's lock file to explore the verifier's requested outputs.

**Agent calls Bash**

```bash
cd $TMPDIR && (uv --version; uv venv -q -p 3.13 nv && uv pip install -q -p nv/bin/python -r entries/novak-2019/requirements.lock.txt) 2>&1 | tail -3; ls nv/bin | head
```

```
uv 0.13.10 (x86_64-unknown-linux-gnu)
activate
activate.bat
activate.csh
activate.fish
activate.nu
activate.ps1
activate.xsh
activate_this.py
deactivate.bat
f2py
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/novak-2019 && cat > $TMPDIR/explore.py <<'EOF'
import numpy as np, pandas as pd
from scipy import stats
import statsmodels.formula.api as smf
from statsmodels.multivariate.manova import MANOVA
import inipd
data = inipd.load(); an = inipd.analysed(data["subjects"])
ini, pla = an[an.arm=="INI"], an[an.arm=="placebo"]
print(pla[["study_no","updrs1_base","updrs1_tre1","updrs2_base","updrs2_tre1","updrs3_base","updrs3_tre1","brady_base","brady_tre1"]])
paper = {"average stride (in)": 0.19, "walk duration (s)": 0.20, "gait speed (m/s)": 0.12, "number of steps": 0.52,
                 "MoCA": 0.15, "HY": 0.91, "BDI": 0.20, "F words": 0.09, "A words": 0.08, "S words": 0.02, "FAS total": 0.02,
                 "UPDRS I": 0.18, "UPDRS II": 0.89, "UPDRS III": 0.84, "bradykinesia": 0.76, "glucose (mg/dl)": 0.80}
for m,(b,p) in inipd.MEASURES.items():
    d = an[["group","age",b,p]].dropna().rename(columns={b:"yb",p:"yp"})
    mv = MANOVA.from_formula("yb + yp ~ group + age", data=d).mv_test()
    w = mv.results["group"]["stat"].loc["Wilks' lambda","Pr > F"]
    mv2 = MANOVA.from_formula("yb + yp ~ group", data=d).mv_test()
    w2 = mv2.results["group"]["stat"].loc["Wilks' lambda","Pr > F"]
    print(f"{m:22s} Wilks group+age {w:.3f}  no age {w2:.3f}  paper {paper[m]}")
for v,pp in (("age",.59),("bmi",.67),("disease_duration",.72)):
    x,y=ini[v].dropna().values,pla[v].dropna().values
    D=stats.ks_2samp(x,y).statistic; n1,n2=len(x),len(y)
    print(v, "D",round(D,3), "kstwobign", round(stats.kstwobign.sf(np.sqrt(n1*n2/(n1+n2))*D),3), "paper",pp)
print(an[["study_no","arm","disease_duration"]].assign(t2=an.study_no.map(data["table2"].set_index("study_no").Disease_Dur)))
EOF
$TMPDIR/nv/bin/python $TMPDIR/explore.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/explore.py", line 5, in <module>
    import inipd
ModuleNotFoundError: No module named 'inipd'
```

**Agent calls Bash**

```bash
cd entries/novak-2019 && PYTHONPATH=. $TMPDIR/nv/bin/python $TMPDIR/explore.py
```

```
study_no  updrs1_base  ...  brady_base  brady_tre1
1          2         15.0  ...        13.5        11.0
3          4         15.0  ...         7.0         7.0
5          6         15.0  ...        17.0        23.0
6          7          8.0  ...         7.0         2.0
9         10         11.0  ...        13.0        17.0
12        13          6.0  ...        29.0        17.0

[6 rows x 9 columns]
average stride (in)    Wilks group+age 0.415  no age 0.523  paper 0.19
walk duration (s)      Wilks group+age 0.378  no age 0.455  paper 0.2
gait speed (m/s)       Wilks group+age 0.290  no age 0.390  paper 0.12
number of steps        Wilks group+age 0.469  no age 0.575  paper 0.52
MoCA                   Wilks group+age 0.208  no age 0.195  paper 0.15
HY                     Wilks group+age 0.297  no age 0.256  paper 0.91
BDI                    Wilks group+age 0.144  no age 0.128  paper 0.2
F words                Wilks group+age 0.211  no age 0.185  paper 0.09
A words                Wilks group+age 0.183  no age 0.171  paper 0.08
S words                Wilks group+age 0.092  no age 0.095  paper 0.02
FAS total              Wilks group+age 0.079  no age 0.070  paper 0.02
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/e2.py <<'EOF'
import pandas as pd; from scipy import stats
import inipd
pd.set_option("display.width",200)
data = inipd.load(); an = inipd.analysed(data["subjects"])
pla = an[an.arm=="placebo"]
print(pla[["study_no","updrs1_base","updrs1_tre1","updrs2_base","updrs2_tre1","updrs3_base","updrs3_tre1","brady_base","brady_tre1"]].to_string())
for k in ("updrs1","updrs2","updrs3","brady"):
    b,p=pla[f"{k}_base"],pla[k+("_tre1")]
    print(k, "ttest",round(stats.ttest_rel(p,b).pvalue,3),"wilcoxon",round(stats.wilcoxon(p,b).pvalue,3), "welch-indep", round(stats.ttest_ind(p,b).pvalue,3))
EOF
PYTHONPATH=. $TMPDIR/nv/bin/python $TMPDIR/e2.py
```

```
study_no  updrs1_base  updrs1_tre1  updrs2_base  updrs2_tre1  updrs3_base  updrs3_tre1  brady_base  brady_tre1
1          2         15.0          9.0         14.0         11.0         32.0         24.0        13.5        11.0
3          4         15.0         15.0         13.0         13.0         26.0         23.0         7.0         7.0
5          6         15.0         16.0         28.0         28.0         41.0         52.0        17.0        23.0
6          7          8.0         14.0          3.0          3.0         14.0          7.0         7.0         2.0
9         10         11.0         10.0         19.0         16.0         25.0         41.0        13.0        17.0
12        13          6.0          8.0         15.0         13.0         52.0         36.0        29.0        17.0
updrs1 ttest 0.844 wilcoxon 0.875 welch-indep 0.879
updrs2 ttest 0.082 wilcoxon 0.25 welch-indep 0.783
updrs3 ttest 0.824 wilcoxon 0.906 welch-indep 0.893
brady ttest 0.578 wilcoxon 0.812 welch-indep 0.736
```

**Agent calls Bash**

```bash
grep -n "id: gait-unchanged" -A45 ../../claims/novak-2019.yaml | grep -n -i -A12 criterion; grep -n "id: vitals-unchanged" -A40 ../../claims/novak-2019.yaml | grep -i -A8 criterion
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
awk '/^- id: gait-unchanged/,/^- id: vitals/' ../../claims/novak-2019.yaml | tail -15
```

```
unit: m/s
  - quantity: gait speed baseline, placebo mean
    value: 1.2
    tolerance: 0.12
    unit: m/s
  criterion: A claim of absence, judged on the paper's tests at p < 0.05, the paired t-test
    within each group for the three measures (six tests) and the between-group test of Table 2
    (readings M1 to M3, opening comment). Reproduced when no test gives p < 0.05. Stride length
    is the four meter distance over the number of steps (Methods, Gait test). The paper does
    not say how gait speed is computed; readings (a) a speed recorded in the dataset; (b) four
    meters over each subject's walk duration, averaged. Table 2's speeds (1.4 m/s at 3.8 s)
    do not equal 4 m over the mean duration, so the readings may differ; the number of steps
    (Table 2) is shown as a variant. The paper gives no normal
    limits for gait, so that part is not judged.
- id: vitals-unchanged
```

**Agent calls Bash**

```bash
cat > $TMPDIR/e3.py <<'EOF'
import pandas as pd, numpy as np
import inipd
data = inipd.load(); an = inipd.analysed(data["subjects"])
FOUR = 4/0.0254
an = an.assign(s4b=FOUR/an.pre2_walk_steps, s4p=FOUR/an.post_walk_steps)
ini, pla = an[an.arm=="INI"], an[an.arm=="placebo"]
print(ini.s4b.mean(), pla.s4b.mean(), ini.s4p.mean(), pla.s4p.mean())
print(ini.pre2_stride_in.mean(), pla.pre2_stride_in.mean())
print({k:round(v["p"],3) for k,v in inipd.between_group_readings(an,"s4b","s4p").items()})
print(inipd.paired_t(ini,"s4b","s4p")["p"], inipd.paired_t(pla,"s4b","s4p")["p"])
print(an[["pre2_walk_steps","post_walk_steps","pre2_stride_in","post_stride_in"]].isna().sum())
EOF
PYTHONPATH=. $TMPDIR/nv/bin/python $TMPDIR/e3.py
```

```
23.88763904511936 22.809648793900763 23.364266966629174 20.882806315877183
22.0 21.0
{'M1': 0.374, 'M2': 0.411, 'M3': 0.217, 'B': 0.641}
0.6846629570240717 0.17952595662484783
pre2_walk_steps    0
post_walk_steps    0
pre2_stride_in     0
post_stride_in     0
dtype: int64
```

**Agent calls Bash**

```bash
python3 -c "
import json;nb=json.load(open('reproduce_novak_2019.ipynb'))
for i in (0,22,28,80,89):
  print('=====',i);print(''.join(nb['cells'][i]['source']))
"
```

```
===== 0
# Reproducing Novak, Pimentel Maldonado and Novak (2019) from PhysioNet inipdmsa 1.0

**Paper.** Novak P, Pimentel Maldonado DA, Novak V (2019). Safety and preliminary efficacy of
intranasal insulin for cognitive impairment in Parkinson disease and multiple system atrophy: A
double-blinded placebo-controlled pilot study. *PLoS ONE* 14(4): e0214364.
[doi:10.1371/journal.pone.0214364](https://doi.org/10.1371/journal.pone.0214364). The claims file
(`claims/novak-2019.yaml`) was written from the version of record, open access (PMC6483338), with
Table 1 and Table 2; the supplement holds the CONSORT checklist and the study protocol, no results.
The paper links no analysis code (JMP 13).

**Dataset.** [PhysioNet inipdmsa](https://physionet.org/content/inipdmsa/1.0/), version 1.0,
[doi:10.13026/bn1x-my19](https://doi.org/10.13026/bn1x-my19), open access. Version 1.0 is pinned
because it is the only published version, and the one the paper's data statement points to
(`alpha.physionet.org/content/inipdmsa/1/`). The files are read whole from
`https://physionet.org/files/inipdmsa/1.0/` into memory and checked against the version's
`SHA256SUMS.txt`:

| File | SHA-256 |
|---|---|
[... 162 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,30p inipd.py; grep -n "^import\|^from" inipd.py
```

```
"""Loading and tests for PhysioNet inipdmsa version 1.0, the data of Novak, Pimentel Maldonado and
Novak (2019), PLoS ONE 14(4) e0214364, doi:10.1371/journal.pone.0214364.

The project holds two tables, one row per subject: PD-Table1.csv (group, demographics, vital signs,
glucose, the four meter walk, MoCA, BDI, Hoehn and Yahr, verbal fluency) and PD-Table2.csv (UPDRS
parts I to III and the bradykinesia score, baseline and post-treatment), with Data_Dictionary.csv.
They are read whole from https://physionet.org/files/inipdmsa/1.0/ into memory and each is checked
against the SHA-256 of the version's SHA256SUMS.txt. Nothing is written to disk.

PD-Table1.csv repeats column names (SBP, DBP and HR twice), and its columns fall in three blocks,
which the dictionary does not describe. `TABLE1_COLUMNS` names them by position:

- `pre1_*`, columns 15 to 22: SBP, DBP, HR, the walk, MoCA and glucose, after the first
  "Pre-Post" column (all "Pre").
- `pre2_*`, columns 23 to 38: SBP, DBP, HR, BMI, the walk with gait speed, Hoehn and Yahr (`HnH`),
  PGI-I, BDI, MoCA and the F, A, S words and FAS total.
- `post_*`, columns 40 to 52, after the second "Pre-Post" column (all "Post"): glucose, MoCA, the
  walk with gait speed, Hoehn and Yahr, PGI-I, BDI and verbal fluency. There are no post-treatment
  SBP, DBP, HR or weight.

[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 30,48p inipd.py
```

```
- Between-group test. The paper: "compared between the placebo and insulin groups at baseline and
  at the end of treatment using repeated measures MANOVA adjusted for age" (Methods, Statistical
  analysis). Which effect gives Table 2's single p is open; the claims file names three readings
  (M1 to M3, its opening comment), computed in `between_group_readings`. With two time points each
  is an exact F test of an ordinary least squares model with age as covariate: M1 the group effect
  on the subject's mean of baseline and post-treatment (the between-subjects test of a
  repeated-measures MANOVA), M2 the group effect on the change (the group by time test), M3 the
  group effect on the post-treatment value. Age is age at enrolment (claims file).
- Within-group test: paired t-test, two-sided (Methods, Statistical analysis; Table 2 footnote).
- Baseline demographics: Kolmogorov-Smirnov and chi-squared tests (Table 1 legend), variables
  assigned as the claims file reads them; exact and asymptotic Kolmogorov-Smirnov p, and Pearson
  and likelihood-ratio chi-squared with and without continuity correction, are all computed.
- Cohen's d: the three standard deviations named in the claims file (fas-effect-size).
- Alpha 0.05 (Methods, Statistical analysis).

No random draws are made.
"""
```

**Agent**

Now editing the helper: a Kolmogorov limit reading for KS (which gives the printed Table 1 p values) and a Wilks' test reading, as the verifier asked.

**Agent calls Bash**

```bash
python3 - <<'EOF'
p='inipd.py'; s=open(p).read()
s=s.replace("""  assigned as the claims file reads them; exact and asymptotic Kolmogorov-Smirnov p, and Pearson
  and likelihood-ratio chi-squared with and without continuity correction, are all computed.""",
"""  assigned as the claims file reads them; exact and asymptotic Kolmogorov-Smirnov p, and Pearson
  and likelihood-ratio chi-squared with and without continuity correction, are all computed. The
  asymptotic p is given two ways: scipy's (`method="asymp"`, a finite-n distribution at the
  rounded effective n, which can return 0 for very small samples) and the Kolmogorov limiting
  distribution of sqrt(n1 n2 / (n1 + n2)) D.""")
s=s.replace("""  group effect on the post-treatment value. Age is age at enrolment (claims file).""",
"""  group effect on the post-treatment value. Age is age at enrolment (claims file). As a check on
  these readings, `wilks_group` gives the multivariate test (Wilks' lambda) of the group effect on
  the pair (baseline, post-treatment) with age as covariate.""")
s=s.replace('''from scipy import stats
''','''from scipy import stats
from statsmodels.multivariate.manova import MANOVA
''')
s=s.replace('''def cohens_d(''','''def wilks_group(df: pd.DataFrame, base: str, post: str, covariate: bool = True) -> dict:
    """Wilks' lambda test of the group effect on (baseline, post-treatment), age as covariate."""
    d = df[["group", "age", base, post]].dropna().rename(columns={base: "y_base", post: "y_post"})
    formula = "y_base + y_post ~ group + age" if covariate else "y_base + y_post ~ group"
    stat = MANOVA.from_formula(formula, data=d).mv_test().results["group"]["stat"]
    return {"lambda": float(stat.loc["Wilks' lambda", "Value"]), "p": float(stat.loc["Wilks' lambda", "Pr > F"]), "n": len(d)}


def cohens_d(''')
s=s.replace('''    """Two-sample Kolmogorov-Smirnov p, exact and asymptotic."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    x, y = x[~np.isnan(x)], y[~np.isnan(y)]
    return {"exact": stats.ks_2samp(x, y, method="exact").pvalue,
            "asymptotic": stats.ks_2samp(x, y, method="asymp").pvalue}''','''    """Two-sample Kolmogorov-Smirnov p: exact, scipy's asymptotic, and the Kolmogorov limit."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    x, y = x[~np.isnan(x)], y[~np.isnan(y)]
    d = stats.ks_2samp(x, y).statistic
    en = len(x) * len(y) / (len(x) + len(y))
    return {"exact": stats.ks_2samp(x, y, method="exact").pvalue,
            "asymptotic": stats.ks_2samp(x, y, method="asymp").pvalue,
            "kolmogorov_limit": float(stats.kstwobign.sf(np.sqrt(en) * d))}''')
open(p,'w').write(s)
EOF
grep -n "kolmogorov_limit\|def wilks" inipd.py
```

```
190:def wilks_group(df: pd.DataFrame, base: str, post: str, covariate: bool = True) -> dict:
216:            "kolmogorov_limit": float(stats.kstwobign.sf(np.sqrt(en) * d))}
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit1.py <<'EOF'
import json
P='reproduce_novak_2019.ipynb'
nb=json.load(open(P)); C=nb['cells']
def src(i): return ''.join(C[i]['source'])
def put(i,s): C[i]['source']=s.splitlines(keepends=True)
def code(s,tags): return {"cell_type":"code","execution_count":None,"metadata":{"tags":tags},"outputs":[],"source":s.splitlines(keepends=True)}
def md(s): return {"cell_type":"markdown","metadata":{},"source":s.splitlines(keepends=True)}

assert src(22).startswith("def n_where")
put(22, src(22).replace('print("Placebo disease durations:", sorted(pla.disease_duration.tolist()))\n',
 'print("Placebo disease durations:", sorted(pla.disease_duration.tolist()))\n'
 'dur = pd.DataFrame({"study_no": an.study_no, "arm": an.arm, "PD-Table1 disease duration": an.disease_duration,\n'
 '                    "PD-Table2 Disease_Dur": an.study_no.map(data["table2"].set_index("study_no").Disease_Dur)})\n'
 'print("Disease duration of each analysed subject in both tables:")\n'
 'print(dur.sort_values(["arm", "study_no"]).to_string(index=False))\n'))

assert src(35).startswith("r = readings")
put(35, src(35) + '''# The readings side by side: M1 tests the mean of both visits, so it carries the baseline difference;
# M2 tests the change; B is baseline alone.
side = table2.loc[["FAS total", "S words", "F words", "A words"], ["INI base", "INI post", "pla base", "pla post"]].copy()
side["INI change"] = side["INI post"] - side["INI base"]
side["pla change"] = side["pla post"] - side["pla base"]
side = side.join(table2[["baseline p", "M1 p", "M2 p", "M3 p", "paper between p"]])
print("\\nFAS total and letters, every reading side by side:")
print(side.round(3).to_string())
''')

assert src(65).startswith("r = inipd.paired_t(pla, \"updrs3_base\"")
put(65, src(65).replace('print("Per subject (baseline, post):", list(zip(pla.updrs3_base, pla.updrs3_tre1)))\n','') + '''u_cols = ["updrs1_base", "updrs1_tre1", "updrs2_base", "updrs2_tre1", "updrs3_base", "updrs3_tre1", "brady_base", "brady_tre1"]
print("Placebo UPDRS I, II, III and bradykinesia per subject (PD-Table2.csv):")
print(pla[["study_no"] + u_cols].to_string(index=False))
alt_p = []
for k, paper_p in (("updrs1", 1.0), ("updrs2", 0.18), ("updrs3", 0.27), ("brady", 0.82)):
    b, p = pla[f"{k}_base"], pla[f"{k}_tre1"]
    alt_p.append({"score": k, "paired t p": stats.ttest_rel(p, b).pvalue, "Wilcoxon signed-rank p": stats.wilcoxon(p, b).pvalue,
                  "unpaired t p": stats.ttest_ind(p, b).pvalue, "paper p": paper_p})
print("\\nPlacebo within-group tests of each score:")
print(pd.DataFrame(alt_p).round(3).to_string(index=False))
''')

assert src(80).startswith("g3 = ")
put(80, '''g3 = ["average stride (in)", "walk duration (s)", "gait speed (m/s)"]
# Stride as the criterion defines it: the four meter distance (157.5 in) over the number of steps.
FOUR_M_IN = 4 / 0.0254
an_s = an.assign(s4_base=FOUR_M_IN / an.pre2_walk_steps, s4_post=FOUR_M_IN / an.post_walk_steps)
ini_s, pla_s = an_s[an_s.arm == "INI"], an_s[an_s.arm == "placebo"]
show_means([("average stride baseline, INI mean (4 m / steps)", ini_s.s4_base.mean(), 22, 2.2),
            ("average stride baseline, placebo mean (4 m / steps)", pla_s.s4_base.mean(), 21.0, 2.1),
            ("average stride baseline, INI mean (dataset column)", table2.loc[g3[0], "INI base"], 22, 2.2),
            ("average stride baseline, placebo mean (dataset column)", table2.loc[g3[0], "pla base"], 21.0, 2.1),
            ("walk duration baseline, INI mean", table2.loc[g3[1], "INI base"], 3.8, 0.38),
            ("walk duration baseline, placebo mean", table2.loc[g3[1], "pla base"], 4.4, 0.44),
            ("gait speed baseline, INI mean (reading a)", table2.loc[g3[2], "INI base"], 1.4, 0.14),
            ("gait speed baseline, placebo mean (reading a)", table2.loc[g3[2], "pla base"], 1.2, 0.12),
            ("gait speed baseline, INI mean (reading b, 4 m)", (4 / ini.pre2_walk_duration).mean(), 1.4, 0.14),
            ("gait speed baseline, placebo mean (reading b, 4 m)", (4 / pla.pre2_walk_duration).mean(), 1.2, 0.12)])
rs4 = inipd.between_group_readings(an_s, "s4_base", "s4_post")
stride4 = {"M1 p": rs4["M1"]["p"], "M2 p": rs4["M2"]["p"], "M3 p": rs4["M3"]["p"],
           "paired p INI": inipd.paired_t(ini_s, "s4_base", "s4_post")["p"], "paired p pla": inipd.paired_t(pla_s, "s4_base", "s4_post")["p"]}
print("\\nStride, 4 m / steps (the criterion's definition):", {k: round(v, 3) for k, v in stride4.items()})
print("Tests on the dataset's columns (stride column, walk duration, gait speed reading a, number of steps):")
print(table2.loc[g3 + ["number of steps"], ["M1 p", "M2 p", "M3 p", "paired p INI", "paired p pla", "n INI", "n pla"]].round(3).to_string())
an4 = an.assign(b4=4 / an.pre2_walk_duration, p4=4 / an.post_walk_duration)
r4 = inipd.between_group_readings(an4, "b4", "p4")
print("Gait speed, reading b (4 m / duration): between", {k: round(v["p"], 3) for k, v in r4.items() if k != "B"},
      "paired INI", round(inipd.paired_t(an4[an4.arm == "INI"], "b4", "p4")["p"], 3),
      "paired placebo", round(inipd.paired_t(an4[an4.arm == "placebo"], "b4", "p4")["p"], 3))
print("Smallest p over the six paired tests and the M1 to M3 tests, both stride and both gait speed readings:",
      round(min(table2.loc[g3, ["M1 p", "M2 p", "M3 p", "paired p INI", "paired p pla"]].min().min(),
                min(v["p"] for k, v in r4.items() if k != "B"), min(stride4.values())), 3))
print("Post-treatment gait speed means: INI", round(table2.loc[g3[2], "INI post"], 2), "placebo", round(table2.loc[g3[2], "pla post"], 2),
      "(paper Table 2: INI 1.1, placebo 1.3); post walk duration INI", round(table2.loc[g3[1], "INI post"], 2),
      "placebo", round(table2.loc[g3[1], "pla post"], 2), "(paper 4.0, 4.6)")
print("Missing post-treatment walk:", an.loc[an.post_walk_duration.isna(), ["study_no", "arm"]].to_dict("records"))
''')

assert src(29).startswith("M1 gives the printed")
C.insert(30, code('''# A check on M1 to M3: the multivariate test (Wilks' lambda) of the group effect on the pair
# (baseline, post-treatment), age as covariate, as a repeated-measures MANOVA program reports it.
wil = pd.DataFrame({m: inipd.wilks_group(an, *inipd.MEASURES[m]) for m in inipd.MEASURES}).T
wil["M1 p"] = table2["M1 p"]
wil["paper between p"] = table2["paper between p"]
print(wil[["n", "lambda", "p", "M1 p", "paper between p"]].astype(float).round(3).to_string())
print("Wilks' p within 0.01 of the printed p:", int(((wil.p - wil["paper between p"]).abs() <= 0.01).sum()), "of 16")
''', ["between-group-wilks"]))
json.dump(nb, open(P,'w'), indent=1, ensure_ascii=False); open(P,'a').write("\n")
EOF
python3 $TMPDIR/edit1.py && git diff --stat
```

```
entries/novak-2019/inipd.py                   | 25 +++++++++--
 entries/novak-2019/reproduce_novak_2019.ipynb | 65 +++++++++++++++++++++++----
 2 files changed, 78 insertions(+), 12 deletions(-)
```

**Agent calls Bash**

```bash
cd  && date -u && time python tools/entry.py all entries/novak-2019 2>&1 | tail -15
```

```
Mon Nov 30 18:44:47 UTC 2026
print("\nPlacebo within-group tests of each score:")
print(pd.DataFrame(alt_p).round(3).to_string(index=False))

------------------


  [36mCell[39m[36m [39m[32mIn[27][39m[32m, line 4[39m
[31m    [39m[31mprint("Per subject (baseline, post):", list(zip(pla.updrs3_base, pla.updrs3_tre1)))u_cols = ["updrs1_base", "updrs1_tre1", "updrs2_base", "updrs2_tre1", "updrs3_base", "updrs3_tre1", "brady_base", "brady_tre1"][39m
                                                                                       ^
[31mSyntaxError[39m[31m:[39m invalid syntax



0 error(s)
FAIL  reproduce_novak_2019.ipynb  (12 s)

real	0m24.162s
user	0m17.692s
sys	0m4.588s
```

**Agent calls Bash**

```bash
cd entries/novak-2019 && python3 - <<'EOF'
import json
P='reproduce_novak_2019.ipynb'
nb=json.load(open(P))
for c in nb['cells']:
    s=''.join(c['source'])
    if 'list(zip(pla.updrs3_base, pla.updrs3_tre1)))u_cols' in s:
        s=s.replace('print("Per subject (baseline, post):", list(zip(pla.updrs3_base, pla.updrs3_tre1)))u_cols','u_cols')
        c['source']=s.splitlines(keepends=True)
    if s.startswith("r = readings") and 'Without age as covariate' in s and '# The readings side' in s:
        assert ')\n# The readings side' in s, "newline issue"
json.dump(nb, open(P,'w'), indent=1, ensure_ascii=False); open(P,'a').write("\n")
EOF
cd ../.. && python tools/entry.py all entries/novak-2019 2>&1 | tail -5
```

```
Traceback (most recent call last):
  File "<stdin>", line 10, in <module>
AssertionError: newline issue



0 error(s)
FAIL  reproduce_novak_2019.ipynb  (11 s)
```

**Agent calls Bash**

```bash
cd entries/novak-2019 && python3 - <<'EOF'
import json
P='reproduce_novak_2019.ipynb'
nb=json.load(open(P))
for c in nb['cells']:
    s=''.join(c['source'])
    s=s.replace('list(zip(pla.updrs3_base, pla.updrs3_tre1)))u_cols','list(zip(pla.updrs3_base, pla.updrs3_tre1)))\nu_cols')
    s=s.replace('print("Per subject (baseline, post):", list(zip(pla.updrs3_base, pla.updrs3_tre1)))\nu_cols','u_cols')
    s=s.replace('.items()})# The readings side','.items()})\n# The readings side')
    c['source']=s.splitlines(keepends=True)
json.dump(nb, open(P,'w'), indent=1, ensure_ascii=False); open(P,'a').write("\n")
EOF
grep -c "u_cols = \|# The readings side" reproduce_novak_2019.ipynb; cd ../.. && python tools/entry.py all entries/novak-2019 2>&1 | tail -5
```

```
2
/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/nbformat/validator.py:434: MissingIDFieldWarning: Cell is missing an id field, this will become a hard error in future nbformat versions. You may want to use `normalize()` on your notebooks before validations (available since nbformat 5.1.4). Previous versions of nbformat are fixing this issue transparently, and will stop doing so in the future.
  _validate(nbdict, ref, version, version_minor, relax_add_props)
Installed kernelspec registry-novak-2019 in executed/novak-2019/.venv/share/jupyter/kernels/registry-novak-2019
0 error(s)
pass  reproduce_novak_2019.ipynb  (11 s)
```

**Agent calls Bash**

```bash
cd entries/novak-2019 && python3 -c "
import json;nb=json.load(open('reproduce_novak_2019.ipynb'));print(nb['nbformat'],nb['nbformat_minor'],[ 'id' in c for c in nb['cells']].count(False), nb['cells'][1].get('id'))"
```

```
4 5 1 3b3c464a
```

**Agent**

Notebook now runs. Reading the new outputs to write the conclusions against them.

**Agent calls Bash**

```bash
python3 - <<'EOF'
import json
nb=json.load(open('executed/novak-2019/reproduce_novak_2019.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    tags=c['metadata'].get('tags',[])
    if any(t in str(tags) for t in ['table1-demographics','table1-groups','between-group-wilks','fas-total','updrs3-placebo','gait-unchanged']) :
        print('=====',i,tags)
        for o in c['outputs']:
            print(o.get('text', o.get('data',{}).get('text/plain','')) if isinstance(o.get('text'),str) else ''.join(o.get('text',[])))
EOF
```

```
===== 22 ['claim:table1-demographics']
                      quantity  measured  paper  tolerance verdict
                 INI age, mean    63.250   63.3       6.33  within
             placebo age, mean    62.167   62.2       6.22  within
                       INI men     6.000    6.0       0.00  within
                     INI women     2.000    2.0       0.00  within
                   placebo men     3.000    3.0       0.00  within
                 placebo women     3.000    3.0       0.00  within
                     INI white     7.000    7.0       0.00  within
          INI African American     1.000    1.0       0.00  within
                 placebo white     6.000    6.0       0.00  within
      placebo African American     0.000    0.0       0.00  within
                 INI BMI, mean    23.943   23.9       2.39  within
             placebo BMI, mean    28.770   28.8       2.88  within
    INI disease duration, mean     6.750    6.8       0.68  within
placebo disease duration, mean     5.167    4.6       0.46 OUTSIDE

SDs beside the paper's (not judged): age 6.2 9.6 (6.2, 9.6); BMI 4.1 6.5 (4.1, 6.5); disease duration 5.1 2.0 (5.1, 1.7)
BMI values present: INI 7 of 8, placebo 6 of 6
Variant, BMI recomputed from weight and height: INI 25.21 placebo 28.75
[... 151 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit2.py <<'EOF'
import json, uuid
P='reproduce_novak_2019.ipynb'
nb=json.load(open(P)); C=nb['cells']
def find(prefix):
    hits=[i for i,c in enumerate(C) if ''.join(c['source']).startswith(prefix)]
    assert len(hits)==1,(prefix,hits); return hits[0]
def put(i,s): C[i]['source']=s.rstrip("\n").splitlines(keepends=True)
def rep(prefix, old, new):
    i=find(prefix); s=''.join(C[i]['source']); assert old in s,(prefix,old); put(i,s.replace(old,new))

i=find("# A check on M1 to M3"); C[i]['id']=uuid.uuid4().hex[:8]
s=''.join(C[i]['source'])
C.insert(i+1, {"cell_type":"markdown","id":uuid.uuid4().hex[:8],"metadata":{},"source":[]})
put(i+1, """The multivariate test of the group effect on both visits (Wilks' lambda, age as covariate) gives
the printed p within 0.01 for none of the 16 measures (FAS total 0.079, HY 0.297, MoCA 0.208,
average stride 0.415), so it is not the test behind Table 2 either, and M1 stays the adopted
reading. No reading computed here gives the printed HY (0.91), MoCA (0.15) or stride (0.19) p.""")

rep("g3 = ", '"paired p INI": inipd.paired_t(ini_s, "s4_base", "s4_post")["p"], "paired p pla": inipd.paired_t(pla_s, "s4_base", "s4_post")["p"]}',
    '"paired p INI": float(inipd.paired_t(ini_s, "s4_base", "s4_post")["p"]),\n           "paired p pla": float(inipd.paired_t(pla_s, "s4_base", "s4_post")["p"])}')

i=find("**Result: partially reproduced.** 13 of the 14")
put(i, """**Result: not reproduced.** 13 of the 14 values the dataset holds match: ages, sex and race
counts, BMI and the INI disease duration. The placebo disease duration is 5.17 years (values 3, 3,
5, 5, 7, 8; SD 2.0) against the paper's 4.6 (SD 1.7), outside the tolerance of 0.46. The two tables
of the dataset give the same duration for every subject, so the difference is between the data and
the paper. The criterion calls the claim reproduced only when every value the dataset holds is
within tolerance, and the claims file removed the rules for a partial match, so one value outside
makes it not reproduced. BMI is missing for the MSA subject, so the INI BMI mean is over 7. The
levodopa equivalent dose is not in the dataset and is untestable.""")

i=find("**Result: reproduced.** No test gives p < 0.05 under any reading (smallest p 0.278)")
put(i, """**Result: reproduced.** No test gives p < 0.05 under any reading (smallest p 0.278). The
Kolmogorov-Smirnov p from the Kolmogorov limiting distribution of sqrt(n1 n2 / (n1 + n2)) D gives
the printed p for all three variables (age 0.591, BMI 0.665, disease duration 0.721 against 0.59,
0.67, 0.72); the exact p and scipy's asymptotic p are lower (0.46 to 0.66). The uncorrected Pearson
chi-squared gives the paper's sex p (0.334 against 0.33) and the likelihood-ratio chi-squared its
race p (0.278 against 0.27). The levodopa equivalent dose is not in the dataset and was not
tested.""")

i=find("**Result: reproduced, under the M1 reading.** The four means match")
put(i, """**Result: reproduced, under the M1 reading.** The four means match (INI 38.75 to 41.0, placebo
32.83 to 30.83): the INI mean rises, the placebo mean falls, and the INI post-treatment mean is
higher. M1 gives p = 0.021 (paper 0.02), and M3 p = 0.036, both below 0.05. The INI change is
+2.25 words and the placebo change -2.0.

The table above sets the readings side by side. M1 tests the groups' mean over both visits, so it
carries the baseline difference: baseline FAS alone already differs (p = 0.041). The group by time
interaction (M2), which tests whether the change differs between groups, gives p = 0.27 for FAS
total and 0.78 for S words. Under M1 the claim reproduces the printed statistic; it does not by
itself show that the groups changed differently. Under M2 the claim would be partially reproduced
(direction and means hold, p >= 0.05).""")

i=find("**Result: reproduced, under the M1 reading.** The twelve means")
s=''.join(C[i]['source'])
put(i, s.rstrip("\n") + """ As for FAS total (table in the cell for
fas-total-ini-better-than-placebo), baseline S words already differ (p = 0.046), so the M1 p for S
words carries the baseline difference; under M2, S words give p = 0.78 and the claim would not be
reproduced.""")

i=find("**Result: reproduced.** Placebo UPDRS III goes from 31.7")
put(i, """**Result: reproduced.** Placebo UPDRS III goes from 31.7 to 30.5 (mean change -1.2), paired
t-test p = 0.824, so no significant change. The paper prints p = 0.27 for the same means. The
per-subject listing shows the six placebo subjects' scores; neither the paired t-test, the Wilcoxon
signed-rank test nor an unpaired t-test gives the printed placebo p for UPDRS I (1.0), II (0.18),
III (0.27) or bradykinesia (0.82).""")

i=find("**Result: reproduced.** No test gives p < 0.05: the six paired t-tests")
put(i, """**Result: reproduced.** No test gives p < 0.05: the six paired t-tests and the between-group tests
under M1 to M3 for stride, walk duration and gait speed (smallest 0.105). Stride is taken as the
criterion defines it, 4 m (157.5 in) over the number of steps: paired p INI 0.685 and placebo
0.180, M1 0.374, M2 0.411, M3 0.217, and baseline means 23.89 and 22.81 in, within tolerance. The
dataset's stride column (about 144 in over the steps) gives 0.673, 0.177 and M1 0.372, with
baseline means 22.0 and 21.0. With the first block as baseline (cell above) the paired p values for
walk duration and stride are 0.175 to 0.914 and M1 0.193 and 0.344. The walk duration and gait
speed baseline means are within tolerance with the dataset's gait speed (reading a: INI 1.39,
placebo 1.16 m/s); with 4 m over the duration (reading b) they are 1.11 and 0.93, outside, and the
tests are the same. One INI subject has no post-treatment walk duration or speed. The
post-treatment gait speeds of the data are INI 1.29 and placebo 1.11 m/s, where Table 2 prints 1.1
and 1.3; the data's values fit the post-treatment durations, which Table 2 prints as 4.0 and 4.6
s. The normal limits are not judged.""")

i=find("## vitals-unchanged (blocked) and glucose")
put(i, """## vitals-unchanged (blocked; the glucose part tested)

> Fasting glucose, heart rate, and systolic and diastolic blood pressure did not change
> significantly from baseline to post-treatment in either group.

Blocked: the dataset has no post-treatment heart rate or blood pressure (cell
`finding-baseline-blocks`), so six of the eight tests the criterion names cannot be run. Glucose,
the one measure held at both visits, is tested: its two paired t-tests are below.""")

rep("# Reproducing Novak", "| vitals-unchanged | blocked, data_missing (no post-treatment heart rate or blood pressure); glucose shown |",
    "| vitals-unchanged | blocked, data_missing (no post-treatment heart rate or blood pressure); the glucose part, 2 of the 8 tests, tested |")

i=find("## Summary")
s=''.join(C[i]['source'])
s=s.replace("| table1-demographics | partially reproduced (placebo disease duration 5.17 against 4.6 years) |",
            "| table1-demographics | not reproduced (placebo disease duration 5.17 against 4.6 years; 13 of 14 values match) |")
s=s.replace("| fas-total-ini-better-than-placebo | reproduced, resting on the M1 reading |",
            "| fas-total-ini-better-than-placebo | reproduced, resting on the M1 reading (M2, the group by time test, p 0.27) |")
s=s.replace("| fas-letters | reproduced, resting on the M1 reading |",
            "| fas-letters | reproduced, resting on the M1 reading (M2 S words p 0.78) |")
s=s.replace("| vitals-unchanged | blocked, data_missing |", "| vitals-unchanged | blocked, data_missing (the glucose part holds) |")
old="""M2 and M3 are shown. The baseline"""
assert old in s
s=s.replace(old, """M2 and M3 are shown, and a multivariate (Wilks) test of both visits matches no printed p. Under M1
the FAS result carries the baseline difference in FAS; the group by time test (M2) gives p = 0.27.
The baseline""")
old="""Gait speed is the
dataset's column (5 m over the duration)."""
assert old in s
s=s.replace(old, """Gait speed is the
dataset's column (5 m over the duration); stride is 4 m over the number of steps, as the claims
file defines it, with the dataset's stride column as a variant. The Kolmogorov-Smirnov p of the
Kolmogorov limiting distribution gives Table 1's printed p.""")
put(i, s)
json.dump(nb, open(P,'w'), indent=1, ensure_ascii=False); open(P,'a').write("\n")
EOF
python3 $TMPDIR/edit2.py && echo ok
```

```
ok
```

**Agent calls Bash**

```bash
python3 - <<'EOF'
p='README.md'; s=open(p).read()
a="| Table 1 demographics | Partially reproduced (placebo disease duration 5.17 against 4.6 years) |"
assert a in s
s=s.replace(a,"| Table 1 demographics | Not reproduced (placebo disease duration 5.17 against 4.6 years; 13 of 14 values match) |")
a="| FAS total better after INI than placebo (p = 0.02) | Reproduced, assuming the group effect over both visits |"
assert a in s
s=s.replace(a,"| FAS total better after INI than placebo (p = 0.02) | Reproduced, assuming the group effect over both visits (the group by time test gives p = 0.27) |")
a="| Vital signs unchanged | Blocked: data missing (no post-treatment heart rate or blood pressure) |"
assert a in s
s=s.replace(a,"| Vital signs unchanged | Blocked: data missing (no post-treatment heart rate or blood pressure); the glucose part holds |")
a="  the Table 1 tests). Other"
assert a in s
s=s.replace("  the paper's tests (paired t-tests, the readings of the age-adjusted between-group test, Cohen's d,\n  the Table 1 tests).",
            "  the paper's tests (paired t-tests, the readings of the age-adjusted between-group test and a\n  Wilks' test of both visits, Cohen's d, the Table 1 tests).")
open(p,'w').write(s)
EOF
git diff README.md | head -40
```

```
diff --git a/entries/novak-2019/README.md b/entries/novak-2019/README.md
index ca9a871..b8e7084 100644
--- a/entries/novak-2019/README.md
+++ b/entries/novak-2019/README.md
@@ -9,10 +9,10 @@ tables of the trial's 14 analysed participants.
 |---|---|
 | Participant flow (9 INI, 6 placebo randomized, 14 analysed) | Reproduced |
 | Medications of the participants | Blocked: data missing |
-| Table 1 demographics | Partially reproduced (placebo disease duration 5.17 against 4.6 years) |
+| Table 1 demographics | Not reproduced (placebo disease duration 5.17 against 4.6 years; 13 of 14 values match) |
 | Groups similar in demographics | Reproduced |
 | Groups similar at baseline in MoCA, HY, BDI and FAS | Not reproduced (baseline FAS differs, p 0.021 to 0.041) |
-| FAS total better after INI than placebo (p = 0.02) | Reproduced, assuming the group effect over both visits |
+| FAS total better after INI than placebo (p = 0.02) | Reproduced, assuming the group effect over both visits (the group by time test gives p = 0.27) |
 | FAS change of +5.6% and -6.5% | Reproduced |
 | S words differ between groups, F and A words do not | Reproduced, with the same assumption |
 | FAS unchanged within each group | Reproduced |
@@ -28,7 +28,7 @@ tables of the trial's 14 analysed participants.
 | UPDRS I, II and bradykinesia not different between groups | Reproduced |
 | MoCA and BDI not different between groups | Reproduced |
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -l "^verifications:" attempts/*.yaml | head -3; f=$(grep -l "^verifications:" attempts/*.yaml | head -1); sed -n '/^verifications:/,$p' $f | head -50; grep -n "verifications" -A60 schemas/attempt*.json | grep -n '"' | head -60
```

```
attempts/allen-2026-01.yaml
attempts/alonso-2020-01.yaml
attempts/amjad-2025-01.yaml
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
      has df 26 (29 squid), so F differs (3.80 vs 4.47).
    response: No change.
  - claim: fig1c-ammonia-excretion
[... 80 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json;s=json.load(open('schemas/attempt.schema.json')) if __import__('os').path.exists('schemas/attempt.schema.json') else None
" ; ls schemas; python3 - <<'EOF'
import json,glob
f=[x for x in glob.glob('schemas/*') if 'attempt' in x][0]
s=json.load(open(f))
v=s['properties']['verifications']['items']['properties']
print(list(v))
print(json.dumps(v['results']['items']['properties'].keys().__repr__()))
for k in v:
    if k not in('results',): print(k, json.dumps(v[k])[:300])
EOF
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
['date', 'kind', 'by', 'results', 'reviewed', 'findings']
"dict_keys(['claim', 'agrees', 'reason', 'response', 'outcome'])"
date {"type": "string", "format": "date"}
kind {"enum": ["agent", "person", "paper_author"]}
by {"type": "string"}
reviewed {"description": "What was reviewed, e.g. a commit, when the attempt changed afterwards.", "type": "string"}
findings {"description": "From protocol pilot-18, in round 2: what the verifier said of each finding the record rates `critical` (docs/protocol.md, the attempt record).", "type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["finding", "agrees"], "properties": {"finding": {
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'EOF'
p='attempts/novak-2019-01.yaml'; s=open(p).read()
def R(a,b):
    global s
    assert s.count(a)==1,a[:60]; s=s.replace(a,b)
R("""- claim: table1-demographics
  outcome: partially_reproduced""","""- claim: table1-demographics
  outcome: not_reproduced""")
R("""    0.46. The levodopa equivalent dose is not in the dataset and is untestable. measured is left out,""",
"""    0.46. PD-Table1.csv and PD-Table2.csv give the same duration for every analysed subject (cell
    claim:table1-demographics), so the difference is between the data and the paper. The levodopa
    equivalent dose is not in the dataset and is untestable. measured is left out,""")
R("""  - The criterion gives no rule for a partial match. The outcome is partially_reproduced because
    13 of 14 testable values match and one does not (docs/protocol.md, "holds only in part").""",
"""  - The criterion calls the claim reproduced only when every value the dataset holds is within
    tolerance, and the claims file removed its rules for a partial match, so one value outside
    tolerance makes the claim not reproduced (changed from partially_reproduced after round 1).""")
R("""  notes: No test gives p < 0.05 under any reading; the smallest p is 0.278. Kolmogorov-Smirnov exact
    and asymptotic p for age 0.460 and 0.549 (paper 0.59), BMI 0.528 and 0.581 (0.67), disease
    duration 0.637 and 0.664 (0.72).""",
"""  notes: No test gives p < 0.05 under any reading; the smallest p is 0.278. Kolmogorov-Smirnov p,
    exact, scipy's asymptotic and the Kolmogorov limiting distribution of sqrt(n1 n2 / (n1 + n2)) D,
    for age 0.460, 0.549 and 0.591 (paper 0.59), BMI 0.528, 0.581 and 0.665 (0.67), disease duration
    0.637, 0.664 and 0.721 (0.72); the limiting distribution gives all three printed p.""")
R("""    0.036; M2 p = 0.270, under which the claim would be partially reproduced. Without age as
    covariate M1 p = 0.019.""",
"""    0.036; M2 p = 0.270, under which the claim would be partially reproduced. Without age as
    covariate M1 p = 0.019. M1 tests the mean of both visits, and baseline FAS alone already differs
    (p = 0.041), so under M1 the claim reproduces the printed statistic and does not by itself show
    that the groups changed differently; the group by time test (M2) is the one that would. The
    readings are set side by side in cell claim:fas-total-ini-better-than-placebo.""")
R("""    sentence's "increase in both" groups does not hold for F and A.""",
"""    sentence's "increase in both" groups does not hold for F and A. Baseline S words already differ
    (p = 0.046), so the M1 p for S words carries the baseline difference; under M2 (S 0.783) the
    claim would not be reproduced.""")
R("""  notes: No reading gives p < 0.05; M1 0.673, M2 0.114, M3 0.215. None gives the printed 0.91.""",
"""  notes: No reading gives p < 0.05; M1 0.673, M2 0.114, M3 0.215. None gives the printed 0.91, nor
    does the multivariate test (Wilks' lambda) of the group effect on both visits with age as
    covariate, p = 0.297 (cell between-group-wilks).""")
R("""    0.824. The paper prints p = 0.27 for the same means.""",
"""    0.824. The paper prints p = 0.27 for the same means. The six subjects' scores are listed in the
    cell; the Wilcoxon signed-rank test (0.906) and an unpaired t-test (0.893) do not give 0.27
    either.""")
R("""  measured:
  - 22.0
  - 21.0
  - 3.756""","""  measured:
  - 23.89
  - 22.81
  - 3.756""")
R("""  notes: No test gives p < 0.05. Paired t-tests of stride, walk duration and gait speed, INI 0.673,
    0.572, 0.613 and placebo 0.177, 0.158, 0.209; between-group tests M1 to M3, smallest 0.105.""",
"""  notes: No test gives p < 0.05. Stride as the criterion defines it, 4 m (157.5 in) over the number
    of steps, gives paired p INI 0.685 and placebo 0.180 and M1 to M3 0.374, 0.411 and 0.217, with
    baseline means 23.89 and 22.81 in, within tolerance; the dataset's stride column gives 0.673 and
    0.177, M1 0.372, and means 22.0 and 21.0. Paired t-tests of walk duration and gait speed, INI
    0.572, 0.613 and placebo 0.158, 0.209; between-group tests M1 to M3, smallest 0.105.""")
R("""  - Gait speed is the dataset's column, which is 5 m over the walk duration (cell
    finding-walk-distance), not the 4 m the paper describes.""",
"""  - Gait speed is the dataset's column, which is 5 m over the walk duration (cell
    finding-walk-distance), not the 4 m the paper describes.
  - Stride is 4 m over the number of steps, as the criterion defines it (Methods, Gait test). The
    dataset's stride column, about 144 in over the steps, is shown as a variant.""")
R("""    against 0.27) and bradykinesia (0.578 against 0.82), while 12 of 16 placebo and 14 of 16 INI
    paired p values agree within 0.01.""",
"""    against 0.27) and bradykinesia (0.578 against 0.82), while 12 of 16 placebo and 14 of 16 INI
    paired p values agree within 0.01. The Wilcoxon signed-rank test and an unpaired t-test do not
    give the printed values either (cell claim:updrs3-placebo-unchanged).""")
R("""    FAS total p = 0.27. The printed p for HY (0.91), MoCA (0.15) and average stride (0.19) match
    none of the readings (0.673, 0.205 and 0.372 under M1).""",
"""    FAS total p = 0.27. The printed p for HY (0.91), MoCA (0.15) and average stride (0.19) match
    none of the readings (0.673, 0.205 and 0.372 under M1), nor the multivariate test of the group
    effect on both visits (Wilks' lambda, 0.297, 0.208 and 0.415), which matches no printed p.""")
open(p,'w').write(s)
EOF
python3 $TMPDIR/rec.py && echo ok
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/rec.py", line 39, in <module>
    R("""    0.824. The paper prints p = 0.27 for the same means.""",
    ~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    """    0.824. The paper prints p = 0.27 for the same means. The six subjects' scores are listed in the
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        cell; the Wilcoxon signed-rank test (0.906) and an unpaired t-test (0.893) do not give 0.27
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        either.""")
        ^^^^^^^^^^^
  File "/tmp/claude-1001/rec.py", line 4, in R
    assert s.count(a)==1,a[:60]; s=s.replace(a,b)
           ^^^^^^^^^^^^^
AssertionError:     0.824. The paper prints p = 0.27 for the same means.
```

**Agent calls Bash**

```bash
python3 - <<'EOF'
import os
p=os.environ['TMPDIR']+'/rec.py'; s=open(p).read()
s=s.replace('''R("""    0.824. The paper prints p = 0.27 for the same means.""",
"""    0.824. The paper prints p = 0.27 for the same means. The six''','''R("""    paper prints p = 0.27 for the same means.""",
"""    paper prints p = 0.27 for the same means. The six''')
open(p,'w').write(s)
EOF
python3 $TMPDIR/rec.py && echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cat >> attempts/novak-2019-01.yaml <<'EOF'
verifications:
- date: '2026-11-30'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: The first executed notebook with the conclusion cells and the summary removed, the helper
    module and the claims file, with the paper's full text. The verifier checked the PhysioNet file list
    (SHA256SUMS.txt) for the blocked claims and tested the helpers (between_group_readings M1 and M2,
    cohens_d, chi2_readings, ks_readings) on synthetic inputs. It had no attempt record and took the
    claims from the claims file. Its report is transcripts/novak-2019/verifier-1-report.md.
  results:
  - claim: participant-flow
    agrees: true
    outcome: reproduced
    reason: 9 randomized to INI, 6 to placebo and 14 analysed, all exact. The 16 dataset rows match the
      16 who consented; the 21 contacted cannot be tested.
    response: No change.
  - claim: medications
    agrees: true
    outcome: blocked
    reason: The archive (SHA256SUMS.txt) holds only PD-Table1/2, the data dictionary, LICENSE and 15
      reference PDFs. No column in either table records medication.
    response: No change.
  - claim: table1-demographics
    agrees: false
    outcome: not_reproduced
    reason: 13 of 14 values are within tolerance. Placebo disease duration is 5.17 against 4.6 (tolerance
      0.46; SD 2.0 against 1.7). The claims file removed partial-reproduction rules. Levodopa equivalent
      dose is not in the dataset. (Problem 2) The values [3, 3, 5, 5, 7, 8] differ from what the paper's
      mean and SD imply; this is a difference between the data and the paper, not a code error, but it
      decides table1-demographics.
    response: Outcome changed from partially_reproduced to not_reproduced. The criterion calls the claim
      reproduced only when every value the dataset holds is within tolerance, and the claims file
      removed the partial-match rules, so one value outside makes it not reproduced. The cell now lists
      each analysed subject's disease duration from PD-Table1.csv and PD-Table2.csv, which agree; the
      difference stays recorded as a finding about the data (finding 6).
  - claim: table1-groups-similar
    agrees: true
    outcome: reproduced
    reason: The smallest p across every KS and chi-squared reading is 0.278. Sex (0.334) and race
      (likelihood-ratio 0.278) match the printed p. The KS p values (0.46 to 0.66) do not match the printed
      0.59/0.67/0.72. Levodopa equivalent dose cannot be tested. (Problem 5) Neither exact nor asymptotic
      KS reproduces the printed p. On synthetic n = 3 versus 3 inputs, method="asymp" returns 0.0 while
      exact returns 0.10. This is harmless at the study's sample sizes.
    response: ks_readings now also gives the p of the Kolmogorov limiting distribution of
      sqrt(n1 n2 / (n1 + n2)) D, which gives the three printed p (0.591, 0.665, 0.721). Its docstring and
      the module header say that scipy's asymptotic p uses a finite-n distribution at the rounded
      effective n and can return 0 for very small samples. Outcome unchanged.
  - claim: baseline-outcomes-similar
    agrees: true
    outcome: not_reproduced
    reason: All eight means are within tolerance. FAS fails on both readings the criterion allows, M1
      p = 0.021, and baseline alone with age p = 0.041 (0.037 without age, Welch 0.026). Only M2 gives
      p >= 0.05 for all four, and M2 tests change, not baseline.
    response: No change.
  - claim: fas-total-ini-better-than-placebo
    agrees: true
    outcome: reproduced
    reason: Under the adopted M1, p = 0.0214 (printed 0.02). The four means are within tolerance, INI rises
      by 2.25 and placebo falls by 2.0. Under M2, p = 0.27, which would make it partial. (Problem 1) M1 is
      the best-supported reading, but it tests the groups' average over both visits; the groups already
      differ at baseline (p = 0.041), while M2 gives p = 0.27. The verdict therefore reproduces the printed
      statistic and not a treatment effect, and the notebook never sets the two numbers side by side.
    response: The claim's cell now prints, for FAS total and the three letters, the group changes and the
      baseline, M1, M2 and M3 p side by side, and the result text, notes and summary say that under M1 the
      claim reproduces the printed statistic, which carries the baseline difference, and that the group
      by time test gives p = 0.27. A Wilks' test of both visits (cell between-group-wilks) matches no
      printed p, so M1 stays the adopted reading. Outcome unchanged, with assumed true.
  - claim: fas-percent-change
    agrees: true
    outcome: reproduced
    reason: Reading (a), INI 5.81% (5.6 +- 0.56) and placebo -6.09%, within tolerance of both -6.5 and
      -6.4.
    response: No change.
  - claim: fas-letters
    agrees: true
    outcome: reproduced
    reason: Under M1, S p = 0.025, F 0.090, A 0.083, and all 12 means are within tolerance. In the data the
      placebo F and A means fall, against the paper's sentence; the criterion does not judge that. (Problem
      1) Under M2, fas-letters would be not_reproduced.
    response: The side-by-side table (cell claim:fas-total-ini-better-than-placebo) includes the letters;
      the result text and notes now say that baseline S words already differ (p = 0.046) and that M2 gives
      S p = 0.783. Outcome unchanged, with assumed true.
  - claim: fas-within-group-unchanged
    agrees: true
    outcome: reproduced
    reason: Paired p = 0.370 (INI) and 0.491 (placebo), identical to the printed values.
    response: No change.
  - claim: fas-effect-size
    agrees: true
    outcome: reproduced
    reason: d = 1.306 (pooled SD) and 1.325 (mean of SDs), both within 1.33 +- 0.133.
    response: No change.
  - claim: fas-within-normal-range
    agrees: true
    outcome: reproduced
    reason: All four group means lie in 24.8 to 52.2 (reading a); 27 of 28 subject scores do (reading b).
    response: No change.
  - claim: hy-decreased-ini
    agrees: true
    outcome: reproduced
    reason: 2.625 to 2.000, paired p = 0.0383.
    response: No change.
  - claim: hy-placebo-unchanged
    agrees: true
    outcome: reproduced
    reason: Means equal, p = 1.000.
    response: No change.
  - claim: hy-between-groups-no-difference
    agrees: true
    outcome: reproduced
    reason: M1 0.673, M2 0.114, M3 0.215, all >= 0.05. No reading reproduces the printed 0.91. (Not
      checked) Which JMP model gives HY 0.91; a JMP-style RM-MANOVA (Wilks' test on both visits with age)
      for HY would have let it check this.
    response: Added cell between-group-wilks, the Wilks' lambda test of the group effect on (baseline,
      post-treatment) with age as covariate for all 16 measures. HY gives p = 0.297, not 0.91, and the test
      matches no printed p within 0.01. Outcome unchanged.
  - claim: updrs3-decreased-ini
    agrees: true
    outcome: reproduced
    reason: 31.5 to 25.625, p = 0.022.
    response: No change.
  - claim: updrs3-placebo-unchanged
    agrees: true
    outcome: reproduced
    reason: Means within tolerance, p = 0.824 >= 0.05. The printed p is 0.27. (Problem 3) The placebo
      paired-t p values for UPDRS I/II/III (0.844, 0.082, 0.824) differ from the printed 1.0, 0.18 and
      0.27, although the means match; every claim of absence still holds. (Not checked) An output listing
      per-subject placebo UPDRS I/II/III would have let it check this.
    response: The cell now lists the six placebo subjects' UPDRS I, II, III and bradykinesia scores at both
      visits, with the paired t-test, the Wilcoxon signed-rank test and an unpaired t-test for each; none
      gives the printed placebo p. Finding 9 says so. Outcome unchanged.
  - claim: updrs1-trend-ini
    agrees: true
    outcome: reproduced
    reason: 9.625 to 8.125, p = 0.072 (printed 0.07).
    response: No change.
  - claim: bradykinesia-trend-ini
    agrees: true
    outcome: reproduced
    reason: 13.125 to 10.25 from the recorded score (reading a), p = 0.087 (printed 0.08).
    response: No change.
  - claim: updrs-between-groups-no-difference
    agrees: true
    outcome: reproduced
    reason: M1 gives 0.183, 0.890 and 0.755, matching the printed values; every reading is >= 0.05.
    response: No change.
  - claim: moca-bdi-no-difference
    agrees: true
    outcome: reproduced
    reason: M1 MoCA 0.205 and BDI 0.200, all readings >= 0.05, and the four post-treatment means are within
      tolerance. (Problem 3) MoCA M1 (0.205 against 0.15) differs from the printed p. (Not checked) Whether
      pre1_* is the screening visit; a dated visit field, if any exists, would settle it, and it only
      matters for MoCA and the walk.
    response: The dataset has no date or visit field; the full column lists of both tables are printed in
      the first data-check cell, so the reading of pre1_* stays an assumption, recorded in finding 2. The
      Wilks' test gives MoCA p = 0.208 (cell between-group-wilks). Outcome unchanged.
  - claim: gait-unchanged
    agrees: true
    outcome: reproduced
    reason: The smallest p over the six paired tests and M1 to M3 is 0.105, and the baseline means are within
      tolerance under gait-speed reading (a). Within normal limits is not judged, as the criterion says.
      (Problem 4) The claims criterion defines stride as 4 m over the number of steps; the notebook uses the
      dataset column instead (144 in over steps), and this variant was not run. (Problem 7) The paper's
      post-treatment gait speeds (INI 1.1, placebo 1.3) look swapped relative to the data (1.29, 1.11).
    response: Stride is now 4 m over the number of steps, as the criterion defines it, with the dataset's
      column as a variant. It gives paired p 0.685 and 0.180 and M1 to M3 0.374, 0.411 and 0.217, with
      baseline means 23.89 and 22.81 in, within tolerance; measured now holds these means. The smallest p
      stays 0.105. The swapped speeds were already recorded (finding 10). Outcome unchanged.
  - claim: vitals-unchanged
    agrees: true
    outcome: blocked
    reason: The archive has no post-treatment SBP, DBP or HR (checked against the file list and the column
      list). Glucose, 2 of the 8 tests, can be tested and holds, p = 0.055 (INI) and 0.446 (placebo), with
      the means within tolerance. (Problem 6) The header marks vitals-unchanged as blocked, but its glucose
      half was tested and holds; the status could have said partial testing.
    response: The header table, the claim's heading and text, the summary and the README now say that the
      glucose part, 2 of the 8 tests, was tested and holds. Outcome unchanged.
  - claim: msa-case-stable
    agrees: true
    outcome: reproduced
    reason: 16 of 16 values match exactly for the INI subject with MSA. The dataset codes this subject as a
      man, while the paper says female.
    response: No change.
  - claim: safety-no-hypoglycemia
    agrees: true
    outcome: blocked
    reason: The archive holds no adverse event records, only the label "Excluded Adverse event". The glucose
      listing (minimum 63 mg/dL) is shown, and the criterion sets no threshold for it.
    response: No change.
EOF
grep -n ": " attempts/novak-2019-01.yaml | awk -F': ' 'NF>2' | grep -v "^\s*[0-9]*:\s*- \|reason\|response\|notes\|statement" | head
```

```
5:  id: inipdmsa
6:  version: '1.0'
7:  doi: 10.13026/bn1x-my19
8:  relation: primary
13:  kind: agent
15:    name: CatalystNeuro
17:    harness: Claude Code
18:    model: claude-opus-5-5
19:    protocol: pilot-20
21:    platform: GitHub Actions
```

**Agent calls Bash**

```bash
$TMPDIR/nv/bin/python -c "import yaml" 2>/dev/null || uv pip install -q -p $TMPDIR/nv/bin/python pyyaml; $TMPDIR/nv/bin/python - <<'EOF'
import yaml
d=yaml.safe_load(open('attempts/novak-2019-01.yaml'))
import re
def walk(x,path=''):
    if isinstance(x,dict):
        for k,v in x.items(): walk(v,path+'.'+k)
    elif isinstance(x,list):
        for i,v in enumerate(x): walk(v,path+f'[{i}]')
    elif isinstance(x,str):
        if ': ' in x or '—' in x or 'rather' in x: print(path, x[:80])
walk(d)
print(len(d['verifications'][0]['results']), [o['outcome'] for o in d['outcomes']].count('not_reproduced'))
EOF
grep -n "—\|rather" entries/novak-2019/*.ipynb entries/novak-2019/README.md entries/novak-2019/inipd.py | head
```

```
24 2
```

**Agent calls Bash**

```bash
date -u; python tools/entry.py all entries/novak-2019 2>&1 | grep -v Warning | tail -8
```

```
Mon Nov 30 18:47:59 UTC 2026
Installed kernelspec registry-novak-2019 in executed/novak-2019/.venv/share/jupyter/kernels/registry-novak-2019
0 error(s)
pass  reproduce_novak_2019.ipynb  (11 s)
```

**Agent calls Bash**

```bash
python tools/entry.py check entries/novak-2019 2>&1 | tail -8; python3 - <<'EOF'
import json
nb=json.load(open('executed/novak-2019/reproduce_novak_2019.ipynb'))
for c in nb['cells']:
    if c['cell_type']=='code' and 'claim:gait-unchanged' in c['metadata'].get('tags',[]) and 'g3 =' in ''.join(c['source']):
        for o in c['outputs']: print(''.join(o.get('text','')))[-1500:] if False else None
        print(''.join(''.join(o.get('text','')) for o in c['outputs'])[1200:1700])
EOF
```

```
0 error(s)
ion, gait speed reading a, number of steps):
                      M1 p   M2 p   M3 p  paired p INI  paired p pla  n INI  n pla
measure                                                                           
average stride (in)  0.372  0.398  0.218         0.673         0.177      8      6
walk duration (s)    0.174  0.793  0.240         0.572         0.158      7      6
gait speed (m/s)     0.105  0.948  0.129         0.613         0.209      7      6
number of steps      0.505  0.282  0.305
```

**Agent calls Bash**

```bash
python3 -c "
import json;nb=json.load(open('entries/novak-2019/reproduce_novak_2019.ipynb'));print(sum(len(c.get('outputs',[])) for c in nb['cells']), all('id' in c for c in nb['cells']))"; git status --short
```

```
0 True
 M attempts/novak-2019-01.yaml
 M entries/novak-2019/README.md
 M entries/novak-2019/inipd.py
 M entries/novak-2019/reproduce_novak_2019.ipynb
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
```

**Agent**

I've revised the attempt in reply to verifier round 1, and `python tools/entry.py all entries/novak-2019` passes: check has 0 errors and the notebook runs. Nothing is committed.

**Outcome changes**
- **table1-demographics** went from `partially_reproduced` to `not_reproduced`, as the verifier said it should. The criterion counts the claim as reproduced only when every value the dataset holds is within tolerance, and the claims file had removed its rules for a partial match. One value fails: the placebo disease duration is 5.17 years against the paper's 4.6. The README, the notebook summary and the record now say this.
- All other outcomes are unchanged, and the verifier agreed with each of them.

**Added or corrected, by report point**
- **B1 (FAS readings):** the fas-total cell now sets the readings side by side for FAS total and for the S, F and A words: each group's change, then the p values for baseline alone, M1, M2 and M3. The text, notes and summary now say that M1 tests the mean of both visits, so it carries the baseline difference (FAS p = 0.041, S words p = 0.046). The group by time test (M2) gives p = 0.27 for FAS total and 0.78 for S words. Both claims stay `reproduced`, marked as resting on the M1 assumption.
- **B2 and the unchecked disease durations:** the cell now lists each subject's disease duration from both tables. They agree, so the difference is between the data and the paper. It stays recorded as finding 6.
- **B3 and the requested outputs:**
  - The placebo UPDRS I, II, III and bradykinesia scores are now listed per subject, with the paired t-test, the Wilcoxon signed-rank test and an unpaired t-test. None of them gives the paper's printed placebo p values.
  - A new cell (`between-group-wilks`) runs the Wilks' lambda MANOVA the verifier asked for, on both visits with age as covariate. It gives HY p = 0.297, not the printed 0.91, and matches none of the 16 printed p values within 0.01. M1 therefore stays the adopted reading. Findings 9 and 11 now say this.
- **B4 (stride):** stride is now 4 m over the number of steps, as the criterion defines it, with the dataset's own stride column kept as a variant. The baseline means become 23.89 and 22.81 in, both within tolerance, and the stride values recorded for gait-unchanged were updated. The tests give p ≥ 0.18, and the smallest p over all the gait tests is still 0.105.
- **B5 (Kolmogorov-Smirnov):** I added a third reading of the p value, based on the Kolmogorov limiting distribution. It reproduces the paper's Table 1 values exactly (0.591, 0.665, 0.721 against 0.59, 0.67, 0.72). The helper's docstring now notes that scipy's asymptotic method can return 0 for very small samples.
- **B6 (vitals):** the notebook header, the claim heading, the summary and the README now say that the glucose part (2 of the 8 tests) was tested and holds.
- **Round 1 record:** it is now under `verifications` in `attempts/novak-2019-01.yaml`, with each verifier reason in its own words and my response.

**Not done**
- No questions were added to `questions/novak-2019.yaml`, because the verifier found no place where the claims file misreads the paper.
- The verifier asked whether the first pre-treatment block is the screening visit. The dataset has no date or visit field, so this stays an assumption, recorded in finding 2.
- I could not find which JMP model produces the printed HY 0.91, MoCA 0.15 and stride 0.19. Every reading I tried, now including Wilks', is shown in the notebook.

## End of run

39 turns, 6 minutes, $2.05 at API prices, result: success.
