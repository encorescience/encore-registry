# rocha-2020 · author · run 46479834607

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls; ls entries claims attempts paper
```

```
<persisted-output>
Output too large (68.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/faf13ae8-8665-4114-ad12-2b8c50e41183/tool-results/bu305cowb.txt

Preview (first 2KB):
Mon Nov 30 18:09:16 UTC 2026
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
[... 19 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/faf13ae8-8665-4114-ad12-2b8c50e41183/tool-results/bu305cowb.txt"
}
```

```
1	Mon Nov 30 18:09:16 UTC 2026
2	# Protocol for an attempt
3	
4	Version: `pilot-20`. Record this version in the attempt's provenance.
5	
6	This is what agents, or people, do to attempt a target and deposit the
7	result. A target is a dataset in a public archive and a paper it names. How
8	each archive's datasets are named, versioned and read is in
9	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
10	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
11	
12	An attempt has three roles, each a separate run with a separate context:
13	
14	- The **reader** reads the paper and writes the claims file: every finding,
15	  and how each is to be tested, taken from the paper. A second reader checks
16	  it against the paper. Readers never see the dataset's data.
17	- The **author** tests the claims on the dataset. It reads the paper to
18	  understand the claims, but the claims file binds it: it cannot change a
19	  claim's statement, expected values or criterion. A method detail the file
20	  lacks it takes from the paper, citing the passage, and it asks a reader
[... 1006 more lines not kept]
```

**Agent calls Bash**

```bash
ls paper entries/fouke-2025; cat claims/rocha-2020.yaml; ls entries | grep -i rocha; ls attempts | grep rocha; cat papers/datasets/rocha-2020.yaml; ls questions | grep rocha
```

```
<persisted-output>
Output too large (42.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/faf13ae8-8665-4114-ad12-2b8c50e41183/tool-results/b0ztojwz3.txt

Preview (first 2KB):
entries/fouke-2025:
README.md
entry.yaml
omr.py
reproduce_fouke_2025.ipynb
requirements.in
requirements.lock.txt

paper:
10.1371-journal.pone.0232155.txt
# Claims for Rocha, Bernardi, Matos, Kretzer, Schöffel, Goldani & Magalhães (2020), PLoS ONE
# 15(5):e0232155, "Maternal visceral adipose tissue during the first half of pregnancy predicts
# gestational diabetes at the time of delivery - a cohort study", on PhysioNet project
# maternal-visceral-adipose (version 1.0.0, doi 10.13026/p729-7p53, the DOI the paper cites).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-11-30, protocol pilot-20 as stated in docs/protocol.md.
[... 20 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/faf13ae8-8665-4114-ad12-2b8c50e41183/tool-results/b0ztojwz3.txt"
}
```

```
1	entries/fouke-2025:
2	README.md
3	entry.yaml
4	omr.py
5	reproduce_fouke_2025.ipynb
6	requirements.in
7	requirements.lock.txt
8	
9	paper:
10	10.1371-journal.pone.0232155.txt
11	# Claims for Rocha, Bernardi, Matos, Kretzer, Schöffel, Goldani & Magalhães (2020), PLoS ONE
12	# 15(5):e0232155, "Maternal visceral adipose tissue during the first half of pregnancy predicts
13	# gestational diabetes at the time of delivery - a cohort study", on PhysioNet project
14	# maternal-visceral-adipose (version 1.0.0, doi 10.13026/p729-7p53, the DOI the paper cites).
15	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
16	# 2026-11-30, protocol pilot-20 as stated in docs/protocol.md.
17	#
18	# Text read. The version of record from Europe PMC (PMC7192370, open access JATS), in
19	# paper/10.1371-journal.pone.0232155.txt: abstract, Introduction, Methods, Results, Table 1,
20	# Table 2 with footnotes, Fig 1 legend, Discussion and Data Availability. The paper has no
[... 1028 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/*.txt; grep -n -A40 -i "^## PhysioNet\|^### PhysioNet" docs/archives.md | head -120; ls targets; grep -rl "maternal-visceral" targets | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 484,520p docs/archives.md; python -c "
import json;d=json.load(open('targets/physionet.json'));
t=[x for x in (d if isinstance(d,list) else d.get('targets',d.get('datasets',[]))) if 'maternal' in json.dumps(x)][0];print(json.dumps(t,indent=1)[:5000])"
```

```
that address redirects to the public bucket `physionet-open` on S3
  (`https://physionet-open.s3.amazonaws.com/<slug>/<version>/<path>`), and
  for the rest PhysioNet serves the file itself. Both answer range requests.
  Read tables whole (`pandas.read_csv(url)`), and open larger files with
  `fsspec.open(url, block_size=2**20)`, opening a zip in place with
  `zipfile`. Many projects are in WFDB format: a record is a header
  (`<name>.hea`), one or more signal files (`.dat`) and annotation files
  (`.atr`, `.qrs`, `.ecg` and others), and `RECORDS` lists the records. Read
  them with the `wfdb` package, always with the version in `pn_dir`:
  `wfdb.rdrecord("slp01a", pn_dir="slpdb/1.0.0")`,
  `wfdb.rdann("slp01a", "st", pn_dir="slpdb/1.0.0")`, and `sampfrom` and
  `sampto` for a part of a long record. Some signal files are EDF (`mne`,
  `pyedflib` on bytes read with `fsspec`). Do not download whole datasets to
  disk. The project's page describes the data (`description` in the target
  list is its abstract); a `README`, a data dictionary or a `legend` among
  the files often says more.
- **Checksums.** Each version publishes the SHA-256 of every file in
  `SHA256SUMS.txt` at the top of its files (one line a file:
  `<sha256> <path>`; the file does not list itself). The target list copies
  them, with each file's size, and records the SHA-256 of `SHA256SUMS.txt`
[... 80 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python -c "
import urllib.request,hashlib
for p in ['legend.txt','visceral_fat.csv']:
    b=urllib.request.urlopen('https://physionet.org/files/maternal-visceral-adipose/1.0.0/'+p).read()
    print(p,len(b),hashlib.sha256(b).hexdigest())
    print(b.decode('latin-1'))
" | head -200
```

```
legend.txt 917 32613b83134505a916573ff7e74cb3a4f66dd676d2ab19ab49873a2cdaac5b83
# Legend

Variables:

1. Number: Unique ID for the case.
2. Age (years): Age in years.
3. Ethnicity: Ethnicity (0 = white; 1 = not white).
4. Diabetes mellitus: Previous diabetes mellitus (0 = no; 1 = yes).
5. Mean diastolic BP: Mean diastolic blood pressure in mmHg.
6. Mean systolic BP: Mean systolic blood pressure in mmHg.
7. Central Armellini fat (mm): Maternal visceral adipose tissue measurement in mm.
8. Current Gestational age: Age (weeks of pregnancy, days of pregnancy).
9. Pregnancies (number): Number of pregnancies.
10. First fasting glucose (mg/dl): First measured fasting glucose.
11. BMI pregestational (kg/m): Pregestational body mass index.
12. Gestational age at birth: Age (weeks of pregnancy, days of pregnancy).
13. Type of delivery: 0 = vaginal birth; 1 = cesarian section.
14. Child birth weight (g): Birthweight in grams.
15. Gestational DM (current gestational diabetes): 0 = no; 1 = yes.
[... 137 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/fouke-2025; cat entry.yaml requirements.in README.md; head -c 1500 omr.py; python -c "
import json;nb=json.load(open('reproduce_fouke_2025.ipynb'));print(nb['metadata']);
for c in nb['cells'][:6]: print(c['cell_type'],c['metadata'],''.join(c['source'])[:1500]);print('----')
print(len(nb['cells']))
for c in nb['cells']: print(c['metadata'].get('tags'))
"
```

```
schema_version: 1
name: fouke-2025
type: reproduction
title: Optomotor swimming of zebrafish and Danionella cerebrum (Fouke et al. 2025)
description: Tests the freely swimming findings of Fouke, He, Loring and Naumann (2025) on dandiset
  001453, which holds the tracking data of 25 zebrafish and 12 Danionella cerebrum larvae during the
  optomotor protocol. It compares swimming speed, turning and angular acceleration between species
  and stimuli, the response to monocular stimuli, and how steady the swimming is. The imaging and
  head-fixed tail tracking of the paper's Figures 2 to 4 are not in the dandiset.
license: Apache-2.0
notebooks:
- path: reproduce_fouke_2025.ipynb
  title: Reproducing Fouke et al. (2025) from dandiset 001453
  runtime_minutes: 6
helpers:
- omr.py
related:
- id: dandi:001453/0.250518.1950
  relation: uses_data
- id: doi:10.1016/j.cub.2025.04.027
[... 226 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat attempts/fouke-2025-01.yaml | head -150; grep -c . attempts/fouke-2025-01.yaml; ls schemas; ls questions | head -3
```

```
schema_version: 3
id: fouke-2025-01
datasets:
- archive: dandi
  id: "001453"
  version: 0.250518.1950
  doi: 10.48324/dandi.001453/0.250518.1950
  relation: primary
paper: doi:10.1016/j.cub.2025.04.027
date: 2026-10-14
entry: fouke-2025
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code (GitHub Actions)
    model: claude-opus-5-5
    protocol: pilot-5
  runner:
[... 139 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 150,649p attempts/fouke-2025-01.yaml | grep -v "^    " | head -150; grep -n -B2 -A25 "^findings:" attempts/fouke-2025-01.yaml | head -60
```

```
outcome: not_reproduced
  notebook: reproduce_fouke_2025.ipynb
  output: claim:fig1h-zf-higher-angular-acceleration
  notes: With angular acceleration as the Methods define it, DC are higher than ZF for all nine
  deviations:
  - Follows the Methods' definition (degrees per second squared) on heading resampled to 30 Hz;
  - Heading is taken from the cumulative sum of `f0_vtheta`, as the code does; in DC files it does
- claim: figs1e-dc-respond-less-monocular
  outcome: reproduced
  notebook: reproduce_fouke_2025.ipynb
  output: claim:figs1e-dc-respond-less-monocular
  notes: Species effect F = 23.3, p = 2.5e-06. DC turn less toward the stimulus than ZF for
  deviations:
  - Codes 9 and 11 are assigned as the figure code has them; the stimulus software's conversion
- claim: fig1c-continuous-vs-bouts
  outcome: reproduced
  notebook: reproduce_fouke_2025.ipynb
  output: claim:fig1c-continuous-vs-bouts
  notes: The median-to-mean ratio of instantaneous speed is 0.306 in ZF (25 fish, 0.244 to 0.580)
  deviations:
[... 158 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;s=json.load(open('schemas/attempt.schema.json'));print(json.dumps(s,indent=0)[:9000])"; python tools/entry.py --help 2>&1 | head -30
```

```
{
"$schema": "https://json-schema.org/draft/2020-12/schema",
"title": "One attempt at reproducing the claims of a target",
"description": "Draft. To be revised after the pilot. An attempt is recorded whether or not it produced a working notebook.",
"type": "object",
"additionalProperties": false,
"required": [
"schema_version",
"id",
"datasets",
"paper",
"date",
"provenance",
"outcomes"
],
"properties": {
"schema_version": {
"const": 3
},
"id": {
[... 476 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;s=json.load(open('schemas/attempt.schema.json'));p=s['properties'];
print(json.dumps(p['findings'],indent=0)[:5000]); print(json.dumps(p.get('inputs'),indent=0)[:1500]); print([k for k in p])"; ls entries | grep -i physionet; grep -l "physionet" entries/*/entry.yaml | head -3
```

```
{
"description": "What the attempt found, whatever the outcomes: about the dataset itself (`about: data`, for its owner and the archive, shown on the dataset's page) or about the paper (`about: paper`, shown on the paper's page).",
"type": "array",
"items": {
"type": "object",
"additionalProperties": false,
"required": [
"kind",
"statement"
],
"properties": {
"kind": {
"enum": [
"metadata_error",
"data_missing",
"identifier_missing",
"metadata_insufficient",
"selection_undocumented",
"methods_unavailable",
"format_error",
[... 91 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR && python -c "
import pandas as pd, numpy as np
d=pd.read_csv('https://physionet.org/files/maternal-visceral-adipose/1.0.0/visceral_fat.csv')
print(d.shape); print(d.dtypes); print(d.isna().sum()); print(d.describe().T.to_string())
print(d['number'].is_unique, d.duplicated(subset=d.columns[1:]).sum())
b=d['bmi pregestational (kg/m)']; print(sorted(b.dropna())[:5], (b==30).sum(), ((b>=30)&(b<30.1)).sum(), b[(b>=29.9)&(b<=30.2)].tolist(), ((b>=24.9)&(b<=25.1)).sum(), b[(b>=24.9)&(b<=25.1)].tolist())
v=d['central armellini fat (mm)']; print((v==45).sum(),(v==47).sum(), v[(v>44)&(v<48)].tolist())
print(d['diabetes mellitus'].value_counts(), d['current gestational age'].tolist())
print(d['gestational dm'].value_counts(dropna=False))
"
```

```
Exit code 1
Mon Nov 30 18:09:48 UTC 2026
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    import pandas as pd, numpy as np
ModuleNotFoundError: No module named 'pandas'
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q dev && . dev/bin/activate && uv pip install -q pandas numpy scipy statsmodels scikit-learn matplotlib && python -c "import pandas;print(pandas.__version__)"; python --version
```

```
3.1.2
Python 3.13.18
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python -c "
import pandas as pd, numpy as np
d=pd.read_csv('https://physionet.org/files/maternal-visceral-adipose/1.0.0/visceral_fat.csv')
print(d.shape); print(d.dtypes); print(d.isna().sum()); print(d.describe().T.to_string())
print(d['number'].is_unique, d.duplicated(subset=d.columns[1:]).sum())
b=d['bmi pregestational (kg/m)']; print((b==30).sum(), b[(b>=29.9)&(b<=30.2)].tolist(), b[(b>=24.9)&(b<=25.1)].tolist())
v=d['central armellini fat (mm)']; print((v==45).sum(),(v==47).sum(), v[(v>44)&(v<48)].tolist())
print(d['diabetes mellitus'].value_counts(), d['current gestational age'].tolist())
print(d['gestational dm'].value_counts(dropna=False))
"
```

```
(133, 15)
number                             int64
age (years)                        int64
ethnicity                        float64
diabetes mellitus                  int64
mean diastolic bp (mmhg)         float64
mean systolic bp (mmhg)          float64
central armellini fat (mm)       float64
current gestational age              str
pregnancies (number)             float64
first fasting glucose (mg/dl)    float64
bmi pregestational (kg/m)        float64
gestational age at birth             str
type of delivery                   int64
child birth weight (g)             int64
gestational dm                     int64
dtype: object
number                            0
age (years)                       0
ethnicity                         1
[... 39 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python -c "
import pandas as pd, numpy as np
d=pd.read_csv('https://physionet.org/files/maternal-visceral-adipose/1.0.0/visceral_fat.csv')
d.columns=['id','age','eth','dm','dbp','sbp','vat','ga','preg','glu','bmi','gab','cs','bw','gdm']
g=pd.cut(d.bmi,[0,25,30,99],right=False,labels=['<25','25-30','>=30'])
d['g']=g; print(g.value_counts(dropna=False))
print(d[d.bmi.isna()])
print(d.groupby('g',observed=True).agg(age=('age','mean'),agesd=('age','std'),eth=('eth','mean'),preg=('preg','median'),glu=('glu','mean'),gdm=('gdm','mean'),cs=('cs','mean'),vat=('vat','mean'),bw=('bw','mean')).round(3))
print(d.groupby('gdm').vat.agg(['mean','std','count']))
ob=d.bmi>=30; print(d[d.gdm==1].assign(ob=ob).ob.mean(), d.groupby(ob).glu.mean(), d.groupby(ob).cs.mean())
wk=d.ga.str.split(',',expand=True).astype(int); d['gaw']=wk[0]+wk[1]/7; print(d.gaw.mean(), wk[1].max())
print(d[d.dm==1])
"
```

```
bmi
<25      53
>=30     43
25-30    36
NaN       1
Name: count, dtype: int64
     id  age  eth  dm   dbp    sbp  ...  bmi   gab  cs    bw  gdm    g
92  217   23  1.0   0  70.0  116.0  ...  NaN  38,5   0  3205    0  NaN

[1 rows x 16 columns]
          age  agesd    eth  preg     glu    gdm     cs     vat        bw
g                                                                        
<25    25.472  6.154  0.491   2.0  79.421  0.075  0.170  37.384  3179.792
25-30  24.778  6.787  0.472   1.0  80.393  0.111  0.222  43.417  3354.278
>=30   27.140  6.251  0.333   2.0  84.710  0.233  0.349  53.636  3273.674
          mean        std  count
gdm                             
0    42.487391  14.319594    115
1    55.369444  11.382199     18
0.5555555555555556 bmi
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python -c "
import pandas as pd, numpy as np, statsmodels.api as sm
from sklearn.metrics import roc_curve, roc_auc_score
d=pd.read_csv('https://physionet.org/files/maternal-visceral-adipose/1.0.0/visceral_fat.csv')
d.columns=['id','age','eth','dm','dbp','sbp','vat','ga','preg','glu','bmi','gab','cs','bw','gdm']
def lr(df,x,cov=[]):
    df=df.dropna(subset=[x]+cov)
    X=sm.add_constant(df[[x]+cov].astype(float)); m=sm.Logit(df.gdm,X).fit(disp=0)
    ci=np.exp(m.conf_int().loc[x]); return round(np.exp(m.params[x]),2), tuple(ci.round(2)), len(df)
def perf(df,x):
    tp=((df[x]==1)&(df.gdm==1)).sum(); fp=((df[x]==1)&(df.gdm==0)).sum(); fn=((df[x]==0)&(df.gdm==1)).sum(); tn=((df[x]==0)&(df.gdm==0)).sum()
    return dict(tp=tp,fp=fp,fn=fn,tn=tn,sens=100*tp/(tp+fn),spec=100*tn/(tn+fp),ppv=100*tp/(tp+fp),npv=100*tn/(tn+fn),acc=100*(tp+tn)/(tp+fp+fn+tn))
d['ob']=(d.bmi>=30).astype(float); d.loc[d.bmi.isna(),'ob']=np.nan
for t in [45,47]:
    d['v']=(d.vat>=t).astype(int)
    print(t,'total crude',lr(d,'v'),'adj bmi cont',lr(d,'v',['age','bmi']),'adj ob',lr(d,'v',['age','ob']),{k:round(v,1) for k,v in perf(d,'v').items()})
    for name,sub in [('nonob',d[d.ob==0]),('ob',d[d.ob==1])]:
        print(' ',name,lr(sub,'v'),lr(sub,'v',['age']),{k:round(v,1) for k,v in perf(sub,'v').items()})
print('bmi',lr(d,'ob'),lr(d,'ob',['age']),{k:round(v,1) for k,v in perf(d.dropna(subset=['ob']),'ob').items()})
fpr,tpr,th=roc_curve(d.gdm,d.vat); print('auc',roc_auc_score(d.gdm,d.vat))
j=tpr-fpr; print('youden',th[j.argmax()],j.max()); dist=np.hypot(fpr,1-tpr); print('closest',th[dist.argmin()])
s=np.sort(d.vat.unique()); 
for t in th[np.argsort(-j)[:6]]: print(t, j[list(th).index(t)])
"
```

```
45 total crude (np.float64(13.4), (2.94, 61.11), 133) adj bmi cont (np.float64(9.38), (1.98, 44.44), 132) adj ob (np.float64(9.8), (2.06, 46.61), 132) {'tp': np.int64(16), 'fp': np.int64(43), 'fn': np.int64(2), 'tn': np.int64(72), 'sens': np.float64(88.9), 'spec': np.float64(62.6), 'ppv': np.float64(27.1), 'npv': np.float64(97.3), 'acc': np.float64(66.2)}
  nonob (np.float64(16.63), (1.94, 142.56), 89) (np.float64(14.38), (1.65, 125.68), 89) {'tp': np.int64(7), 'fp': np.int64(24), 'fn': np.int64(1), 'tn': np.int64(57), 'sens': np.float64(87.5), 'spec': np.float64(70.4), 'ppv': np.float64(22.6), 'npv': np.float64(98.3), 'acc': np.float64(71.9)}
  ob (np.float64(6.63), (0.75, 58.56), 43) (np.float64(5.7), (0.62, 52.13), 43) {'tp': np.int64(9), 'fp': np.int64(19), 'fn': np.int64(1), 'tn': np.int64(14), 'sens': np.float64(90.0), 'spec': np.float64(42.4), 'ppv': np.float64(32.1), 'npv': np.float64(93.3), 'acc': np.float64(53.5)}
47 total crude (np.float64(6.82), (2.1, 22.12), 133) adj bmi cont (np.float64(4.39), (1.27, 15.1), 132) adj ob (np.float64(4.7), (1.35, 16.38), 132) {'tp': np.int64(14), 'fp': np.int64(39), 'fn': np.int64(4), 'tn': np.int64(76), 'sens': np.float64(77.8), 'spec': np.float64(66.1), 'ppv': np.float64(26.4), 'npv': np.float64(95.0), 'acc': np.float64(67.7)}
  nonob (np.float64(4.76), (1.05, 21.67), 89) (np.float64(3.89), (0.82, 18.53), 89) {'tp': np.int64(5), 'fp': np.int64(21), 'fn': np.int64(3), 'tn': np.int64(60), 'sens': np.float64(62.5), 'spec': np.float64(74.1), 'ppv': np.float64(19.2), 'npv': np.float64(95.2), 'acc': np.float64(73.0)}
  ob (np.float64(7.5), (0.85, 66.13), 43) (np.float64(6.52), (0.71, 59.46), 43) {'tp': np.int64(9), 'fp': np.int64(18), 'fn': np.int64(1), 'tn': np.int64(15), 'sens': np.float64(90.0), 'spec': np.float64(45.5), 'ppv': np.float64(33.3), 'npv': np.float64(93.8), 'acc': np.float64(55.8)}
bmi (np.float64(3.07), (1.11, 8.46), 132) (np.float64(2.74), (0.97, 7.72), 132) {'tp': np.int64(10), 'fp': np.int64(33), 'fn': np.
[... 10 more lines not kept]
```

**Agent**

Data read and verified (SHA-256 matches). The CSV holds 133 women, 18 with GDM, and a first pass reproduces most of Table 2 closely. Now writing the helper and notebook.

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python -c "
import pandas as pd, numpy as np
d=pd.read_csv('https://physionet.org/files/maternal-visceral-adipose/1.0.0/visceral_fat.csv')
d.columns=['id','age','eth','dm','dbp','sbp','vat','ga','preg','glu','bmi','gab','cs','bw','gdm']
print(d[(d.bmi>24.5)&(d.bmi<25.5)][['id','bmi','cs','age']]); print(d[(d.bmi>29.5)&(d.bmi<30.5)][['id','bmi','cs','age']])
print(d.loc[d.eth.isna()]); print(d.loc[d.preg.isna(),['id','bmi']])
from itertools import combinations
X=d.drop(columns='id'); 
eq=[(i,j,(X.iloc[i]==X.iloc[j]).sum()) for i,j in combinations(range(len(X)),2)]; print(sorted(eq,key=lambda t:-t[2])[:5])
print(d.gab.str.split(',',expand=True).astype(int).describe())
"; pip list 2>/dev/null | grep -i -E "nbformat|scikit-post|jupyter|nbclient"
```

```
id    bmi  cs  age
13   36  24.69   0   22
18   42  24.84   0   37
42  121  25.32   1   17
75  197  24.52   0   25
95  224  24.69   1   23
      id    bmi  cs  age
37   112  30.48   0   20
39   115  30.48   1   23
90   215  29.68   0   32
105  234  30.11   0   21
121  258  30.48   0   43
124  261  29.96   0   36
   id  age  eth  dm   dbp    sbp  ...  glu   bmi   gab  cs    bw  gdm
0   1   20  NaN   0  73.5  125.0  ...  NaN  33.2  41,0   1  3840    0

[1 rows x 15 columns]
      id    bmi
22    48  20.80
78   201  19.02
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "physionet\|ipykernel\|nbclient\|papermill" tools/entry.py | head -30; python -c "
import json;s=json.load(open('schemas/entry.schema.json'));print(json.dumps(s['properties']['related'],indent=0)[:1500])"
```

```
64:HARNESS = ["ipykernel", "nbconvert"]      # needed to execute, not part of the entry
650:                [str(python), "-m", "ipykernel", "install", "--prefix", str(venv), "--name", kernel]):
{
"type": "array",
"minItems": 1,
"items": {
"type": "object",
"additionalProperties": false,
"required": [
"id",
"relation"
],
"properties": {
"id": {
"description": "A dataset as <archive>:<id>[/<version>] (dandi:000003/0.220126.1855), doi:<doi>, or entry:<name>.",
"type": "string",
"pattern": "^(dandi:[0-9]{6}(/.+)?|doi:10\\.[0-9]{4,9}/.+|entry:[a-z0-9]+(-[a-z0-9]+)*|[a-z][a-z0-9-]*:[^\\s/]+(/\\S+)?)$"
},
"relation": {
"enum": [
[... 9 more lines not kept]
```

**Agent**

Now the helper module.

**Agent calls Write**

```json
{
 "file_path": "entries/rocha-2020/vat.py",
 "content": "\"\"\"Loading and measures for PhysioNet project maternal-visceral-adipose, version 1.0.0.\n\nRocha, Bernardi, Matos, Kretzer, Schoffel, Goldani & Magalhaes (2020), PLoS ONE 15(5):e0232155,\ndoi:10.1371/journal.pone.0232155. The paper's data statement cites doi:10.13026/p729-7p53, which\nis version 1.0.0 of the project, the only published version.\n\nThe project holds one table, visceral_fat.csv (one row per woman), described by legend.txt. Both\nare read whole from https://physionet.org/files/maternal-visceral-adipose/1.0.0/ into memory and\nchecked against the SHA-256 of the version's SHA256SUMS.txt. Nothing is written to disk.\n\nWhere the parameters come from (the claims file, claims/rocha-2020.yaml, names its method details\nM1 to M6 and its open details O1 to O7):\n\n- BMI groups: < 25.0, 25.0 to < 30.0 and >= 30 kg/m2 (Table 1 column heads; claims M2). Obese is\n  BMI >= 30 under reading (a) of O1 and BMI > 30.0 under reading (b); `obese(..., reading)`.\n- VAT positive: VAT >= threshold under reading (a) of O2, VAT > threshold under (b).\n- Odds ratios: binary logistic regression with a Wald 95% interval for Exp(B), as SPSS reports it\n  (Methods 2.3; claims M5, a standard choice). Covariates enter as given; maternal age in years.\n- Sensitivity, specificity, PPV, NPV and accuracy from the 2 by 2 table (Table 2 legend; M6).\n- ROC: cut-offs are midpoints between adjacent distinct VAT values (SPSS's ROC coordinates; O5),\n  positive when VAT >= cut-off. The optimum is the largest Youden index (O5 a) or the point\n  closest to (0, 1) (O5 b).\n- Dunn's test for pairwise comparisons after Kruskal-Wallis, with tie correction and Bonferroni\n  adjustment, as SPSS's pairwise comparisons (O4 reading a for past pregnancies).\n- Missing values: each analysis uses the women with the variables it needs (O6).\n- Gestational ages are stored as \"weeks,days\" (legend.txt, item 8); they are converted to weeks as\n  weeks + days / 7. Days run from 0 to 6 in the file, which supports this reading.\n\nNo step draws random numbers, so no seed is used.\n\"\"\"\n\nimport hashlib\nimport io\nimport urllib.request\n\nimport numpy as np\nimport pandas as pd\nimport statsmodels.api as sm\nfrom scipy import stats\n\nSLUG = \"maternal-visceral-adipose\"\nVERSION = \"1.0.0\"\nDOI = \"10.13026/p729-7p53\"\nBASE = f\"https://physionet.org/files/{SLUG}/{VERSION}/\"\n\n# From the version's SHA256SUMS.txt, as copied into targets/physionet.json.\nSHA256 = {\n    \"legend.txt\": \"32613b83134505a916573ff7e74cb3a4f66dd676d2ab19ab49873a2cdaac5b83\",\n    \"visceral_fat.csv\": \"2ffeff87063bb8bf4c46c7d1c16cf670d183e3873979cc38db3a9a8e958055c0\",\n}\n\n# Short names for the 15 columns of visceral_fat.csv, in file order (legend.txt items 1 to 15).\nCOLUMNS = {\n    \"number\": \"id\",\n    \"age (years)\": \"age\",\n    \"ethnicity\": \"nonwhite\",\n    \"diabetes mellitus\": \"previous_dm\",\n    \"mean diastolic bp (mmhg)\": \"dbp\",\n    \"mean systolic bp (mmhg)\": \"sbp\",\n    \"central armellini fat (mm)\": \"vat\",\n    \"current gestational age\": \"ga_inclusion_raw\",\n    \"pregnancies (number)\": \"pregnancies\",\n    \"first fasting glucose (mg/dl)\": \"glucose\",\n    \"bmi pregestational (kg/m)\": \"bmi\",\n    \"gestational age at birth\": \"ga_birth_raw\",\n    \"type of delivery\": \"csection\",\n    \"child birth weight (g)\": \"birth_weight\",\n    \"gestational dm\": \"gdm\",\n}\n\nGROUPS = [\"<25.0\", \"25.0-30.0\", \">=30\"]\n\n\ndef read_bytes(path):\n    \"\"\"Read one file of the pinned version whole and check its SHA-256.\"\"\"\n    with urllib.request.urlopen(BASE + path) as response:\n        data = response.read()\n    digest = hashlib.sha256(data).hexdigest()\n    if digest != SHA256[path]:\n        raise ValueError(f\"{path}: SHA-256 {digest} does not match {SHA256[path]}\")\n    return data\n\n\ndef weeks(text):\n    \"\"\"'15,4' (weeks, days) to 15 + 4/7 weeks.\"\"\"\n    w, d = str(text).split(\",\")\n    return int(w) + int(d) / 7\n\n\ndef load():\n    \"\"\"The table with short column names and gestational ages in weeks; the raw table too.\"\"\"\n    raw = pd.read_csv(io.BytesIO(read_bytes(\"visceral_fat.csv\")))\n    df = raw.rename(columns=COLUMNS)\n    df[\"ga_inclusion\"] = df.ga_inclusion_raw.map(weeks)\n    df[\"ga_birth\"] = df.ga_birth_raw.map(weeks)\n    df[\"ga_inclusion_days\"] = df.ga_inclusion_raw.str.split(\",\").str[1].astype(int)\n    df[\"ga_birth_days\"] = df.ga_birth_raw.str.split(\",\").str[1].astype(int)\n    return df, raw\n\n\ndef legend():\n    return read_bytes(\"legend.txt\").decode(\"utf-8\")\n\n\ndef bmi_group(bmi, reading=\"a\"):\n    \"\"\"Table 1 groups. A BMI of 25.0 is in the middle group (Table 1). Reading (a) of O1 puts\n    30.0 in the obese group, reading (b) in the middle group.\"\"\"\n    upper = (bmi >= 30) if reading == \"a\" else (bmi > 30)\n    group = np.where(bmi < 25, GROUPS[0], np.where(upper, GROUPS[2], GROUPS[1]))\n    group = pd.Series(group, index=bmi.index, dtype=object)\n    group[bmi.isna()] = np.nan\n    return pd.Categorical(group, categories=GROUPS, ordered=True)\n\n\ndef obese(bmi, reading=\"a\"):\n    \"\"\"1.0 obese, 0.0 not, NaN when BMI is missing (O1).\"\"\"\n    flag = (bmi >= 30) if reading == \"a\" else (bmi > 30)\n    return flag.astype(float).where(bmi.notna())\n\n\ndef vat_positive(vat, threshold, reading=\"a\"):\n    \"\"\"1 when VAT is at or above (O2 a) or above (O2 b) the threshold.\"\"\"\n    return ((vat >= threshold) if reading == \"a\" else (vat > threshold)).astype(int)\n\n\ndef logit_or(df, exposure, covariates=(), outcome=\"gdm\"):\n    \"\"\"Odds ratio of the exposure with its Wald 95% CI, from binary logistic regression.\n\n    Rows missing any variable of the model are dropped (O6). `covariates` are column names;\n    a categorical covariate is entered as dummies with the first level as reference.\"\"\"\n    cols = [exposure, *covariates, outcome]\n    data = df[cols].dropna()\n    X = data[[exposure]].astype(float)\n    for c in covariates:\n        if isinstance(data[c].dtype, pd.CategoricalDtype) or data[c].dtype == object:\n            X = X.join(pd.get_dummies(data[c].astype(str), prefix=c, drop_first=True, dtype=float))\n        else:\n            X[c] = data[c].astype(float)\n    X = sm.add_constant(X)\n    fit = sm.Logit(data[outcome].astype(float), X).fit(disp=0)\n    low, high = np.exp(fit.conf_int().loc[exposure])\n    return {\"OR\": float(np.exp(fit.params[exposure])), \"low\": float(low), \"high\": float(high),\n            \"p\": float(fit.pvalues[exposure]), \"n\": int(len(data)), \"converged\": bool(fit.mle_retvals[\"converged\"])}\n\n\ndef performance(positive, outcome):\n    \"\"\"2 by 2 counts and sensitivity, specificity, PPV, NPV and accuracy in percent (M6).\"\"\"\n    positive = np.asarray(positive).astype(bool)\n    outcome = np.asarray(outcome).astype(bool)\n    tp = int((positive & outcome).sum())\n    fp = int((positive & ~outcome).sum())\n    fn = int((~positive & outcome).sum())\n    tn = int((~positive & ~outcome).sum())\n    return {\"TP\": tp, \"FP\": fp, \"FN\": fn, \"TN\": tn,\n            \"sens\": 100 * tp / (tp + fn), \"spec\": 100 * tn / (tn + fp),\n            \"PPV\": 100 * tp / (tp + fp), \"NPV\": 100 * tn / (tn + fn),\n            \"acc\": 100 * (tp + tn) / len(positive)}\n\n\ndef roc_table(score, outcome):\n    \"\"\"Sensitivity and specificity at every midpoint cut-off (positive when score >= cut-off).\"\"\"\n    score = np.asarray(score, float)\n    outcome = np.asarray(outcome).astype(bool)\n    values = np.unique(score)\n    cuts = np.concatenate([[values[0] - 1], (values[:-1] + values[1:]) / 2, [values[-1] + 1]])\n    rows = []\n    for c in cuts:\n        pos = score >= c\n        sens = (pos & outcome).sum() / outcome.sum()\n        spec = (~pos & ~outcome).sum() / (~outcome).sum()\n        rows.append({\"cutoff\": c, \"sens\": sens, \"spec\": spec})\n    table = pd.DataFrame(rows)\n    table[\"youden\"] = table.sens + table.spec - 1\n    table[\"distance\"] = np.hypot(1 - table.spec, 1 - table.sens)\n    return table\n\n\ndef auc(score, outcome):\n    \"\"\"Area under the ROC curve (Mann-Whitney U over the product of the group sizes).\"\"\"\n    score = np.asarray(score, float)\n    outcome = np.asarray(outcome).astype(bool)\n    u = stats.mannwhitneyu(score[outcome], score[~outcome]).statistic\n    return float(u / (outcome.sum() * (~outcome).sum()))\n\n\ndef dunn(values, groups):\n    \"\"\"Dunn's test with tie correction, Bonferroni-adjusted two-sided p for each pair.\"\"\"\n    data = pd.DataFrame({\"v\": values, \"g\": groups}).dropna()\n    data[\"r\"] = stats.rankdata(data.v)\n    n = len(data)\n    _, counts = np.unique(data.v, return_counts=True)\n    tie = (counts ** 3 - counts).sum() / (12 * (n - 1))\n    levels = [g for g in GROUPS if g in set(data.g)]\n    mean_rank = data.groupby(\"g\", observed=True).r.mean()\n    size = data.groupby(\"g\", observed=True).r.size()\n    out = {}\n    pairs = [(a, b) for i, a in enumerate(levels) for b in levels[i + 1:]]\n    for a, b in pairs:\n        se = np.sqrt((n * (n + 1) / 12 - tie) * (1 / size[a] + 1 / size[b]))\n        z = (mean_rank[a] - mean_rank[b]) / se\n        out[(a, b)] = min(1.0, 2 * stats.norm.sf(abs(z)) * len(pairs))\n    return out\n\n\ndef pairwise(values, groups, test):\n    \"\"\"Bonferroni-adjusted pairwise p: Student's t ('t') or Mann-Whitney ('mw').\"\"\"\n    data = pd.DataFrame({\"v\": values, \"g\": groups}).dropna()\n    levels = [g for g in GROUPS if g in set(data.g)]\n    pairs = [(a, b) for i, a in enumerate(levels) for b in levels[i + 1:]]\n    out = {}\n    for a, b in pairs:\n        x, y = data.v[data.g == a], data.v[data.g == b]\n        p = stats.ttest_ind(x, y).pvalue if test == \"t\" else stats.mannwhitneyu(x, y).pvalue\n        out[(a, b)] = min(1.0, p * len(pairs))\n    return out\n\n\ndef tukey(values, groups):\n    \"\"\"Tukey HSD adjusted p for each pair.\"\"\"\n    data = pd.DataFrame({\"v\": values, \"g\": groups}).dropna()\n    levels = [g for g in GROUPS if g in set(data.g)]\n    res = stats.tukey_hsd(*[data.v[data.g == g].to_numpy() for g in levels])\n    return {(levels[i], levels[j]): float(res.pvalue[i, j])\n            for i in range(len(levels)) for j in range(i + 1, len(levels))}\n\n\ndef anova(values, groups):\n    data = pd.DataFrame({\"v\": values, \"g\": groups}).dropna()\n    return float(stats.f_oneway(*[data.v[data.g == g] for g in GROUPS if g in set(data.g)]).pvalue)\n\n\ndef kruskal(values, groups):\n    data = pd.DataFrame({\"v\": values, \"g\": groups}).dropna()\n    return float(stats.kruskal(*[data.v[data.g == g] for g in GROUPS if g in set(data.g)]).pvalue)\n\n\ndef chi2(binary, groups):\n    \"\"\"Pearson's chi-square without continuity correction, as SPSS's Pearson row.\"\"\"\n    data = pd.DataFrame({\"v\": binary, \"g\": groups}).dropna()\n    table = pd.crosstab(data.g, data.v)\n    res = stats.chi2_contingency(table, correction=False)\n    return float(res.pvalue), table\n\n\ndef percentile_spss(x, q):\n    \"\"\"SPSS's default (weighted average at (n + 1)p), numpy's 'weibull' method (O7).\"\"\"\n    return float(np.percentile(np.asarray(x, float), q, method=\"weibull\"))\n"
}
```

```
File created successfully at: entries/rocha-2020/vat.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
date -u; mkdir -p $TMPDIR/gen
```

```
Mon Nov 30 18:12:11 UTC 2026
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude/gen_placeholder.txt",
 "content": "x\n"
}
```

```
File created successfully at: /tmp/claude/gen_placeholder.txt (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
echo $TMPDIR
```

```
/tmp/claude-1001
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/gen/build.py",
 "content": "import nbformat as nbf\n\ncells = []\n\n\ndef md(text):\n    cells.append(nbf.v4.new_markdown_cell(text.strip(\"\\n\")))\n\n\ndef code(text, tag=None):\n    c = nbf.v4.new_code_cell(text.strip(\"\\n\"))\n    if tag:\n        c.metadata[\"tags\"] = [tag]\n    cells.append(c)\n\n\nmd(r\"\"\"\n# Reproducing Rocha et al. (2020) from PhysioNet maternal-visceral-adipose 1.0.0\n\n**Paper.** Rocha AS, Bernardi JR, Matos S, Kretzer DC, Schöffel AC, Goldani MZ, de Azevedo\nMagalhães JA (2020). Maternal visceral adipose tissue during the first half of pregnancy predicts\ngestational diabetes at the time of delivery, a cohort study. *PLoS ONE* 15(5): e0232155.\n[doi:10.1371/journal.pone.0232155](https://doi.org/10.1371/journal.pone.0232155). The claims file\n(`claims/rocha-2020.yaml`) was written from the version of record in Europe PMC (PMC7192370); the\npaper has no supplement and links no code (analyses in SPSS 23.0).\n\n**Dataset.** PhysioNet project\n[maternal-visceral-adipose](https://physionet.org/content/maternal-visceral-adipose/1.0.0/),\nversion 1.0.0, [doi:10.13026/p729-7p53](https://doi.org/10.13026/p729-7p53). This is the version\nthe paper's data statement cites and the only published version, so it is pinned. Files read whole\nfrom `https://physionet.org/files/maternal-visceral-adipose/1.0.0/`, each checked against the\nversion's SHA256SUMS.txt:\n\n| File | Size (bytes) | SHA-256 |\n|---|---|---|\n| visceral_fat.csv | 7945 | 2ffeff87063bb8bf4c46c7d1c16cf670d183e3873979cc38db3a9a8e958055c0 |\n| legend.txt | 917 | 32613b83134505a916573ff7e74cb3a4f66dd676d2ab19ab49873a2cdaac5b83 |\n\nLICENSE.txt, the third file, is not read.\n\n**What the dataset holds.** One row per woman: the 133 women of the final sample with their\ndelivery outcome, and every variable the claims use (age, ethnicity, number of pregnancies,\ngestational age at inclusion, fasting glucose, pre-gravid BMI, VAT, type of delivery, birth weight\nand GDM). The 21 women lost to follow-up are not in it. No outside data are used, and no step\ndraws random numbers, so no seed is needed.\n\n**Claims.** All 26 claims of the claims file are tested; none is blocked.\n\n| Claim | Tested |\n|---|---|\n| cohort-size, gdm-incidence, gdm-obese-share, table1-bmi-groups, sample-description | yes |\n| table1-groups-similar, table1-past-pregnancies, fasting-glucose-by-bmi, c-section-by-bmi | yes |\n| birth-weight-by-bmi, gdm-by-bmi, vat-by-bmi-group, vat-obese-nonobese, vat-gdm | yes |\n| roc-optimum-45, total-45-or, threshold-45-better-than-47, accuracy-45, table2-total-performance | yes |\n| nonobese-45-or, nonobese-47-or, table2-nonobese-performance, obese-not-significant | yes |\n| table2-obese-performance, bmi-or, vat-vs-bmi | yes |\n\nMethod details are referred to by the labels of the claims file (M1 to M6 fixed by the paper, O1 to\nO7 left open by it). The helper module `vat.py` says where each parameter comes from.\n\"\"\")\n\ncode(r\"\"\"\nimport time\nimport warnings\n\nimport numpy as np\nimport pandas as pd\nfrom scipy import stats\n\nimport vat\n\npd.set_option(\"display.width\", 200)\npd.set_option(\"display.max_columns\", 40)\nwarnings.filterwarnings(\"ignore\", category=RuntimeWarning)\n\nstarted = time.time()\ndf, raw = vat.load()\nprint(f\"read visceral_fat.csv of {vat.SLUG} {vat.VERSION} (doi {vat.DOI}); SHA-256 checked\")\nprint(vat.legend())\nprint(f\"loaded in {time.time() - started:.1f} s\")\n\n\ndef within(value, expected, tol):\n    return abs(value - expected) <= tol + 1e-9\n\n\ndef show(rows):\n    # rows: (quantity, measured, expected, tolerance)\n    out = pd.DataFrame(rows, columns=[\"quantity\", \"measured\", \"expected\", \"tolerance\"])\n    out[\"within\"] = [within(m, e, t) for m, e, t in zip(out.measured, out.expected, out.tolerance)]\n    out[\"measured\"] = out.measured.round(2)\n    print(out.to_string(index=False))\n    return bool(out.within.all())\n\"\"\")\n\nmd(\"\"\"\n## Data check\n\nEvery column of the table, its type, missing values and range, against legend.txt.\n\"\"\")\n\ncode(r\"\"\"\nprint(\"Columns in file order (raw name -> short name):\")\nfor k, v in vat.COLUMNS.items():\n    print(f\"  {k!r:40} -> {v}\")\nprint(\"\\nRows:\", len(df), \"; unique ids:\", df.id.nunique(), \"; id range\", df.id.min(), \"to\", df.id.max())\nsummary = raw.describe(include=\"all\").T[[\"count\", \"unique\", \"mean\", \"std\", \"min\", \"max\"]]\nsummary[\"missing\"] = raw.isna().sum()\nprint(summary.to_string())\n\"\"\", \"sanity\")\n\nmd(\"\"\"\nThe table has 133 rows, the paper's final sample (Methods 2.1), with unique ids from 1 to 287; the\nids have gaps, and the legend does not say how they were assigned. Ethnicity is in the file\n(0 white, 1 not white), though the project description does not list it. Missing values: ethnicity\n1, pregnancies 5, first fasting glucose 30, pre-gravid BMI 1. No other column has any.\n\"\"\")\n\ncode(r\"\"\"\nprint(\"Coded variables (legend.txt): value counts\")\nfor c in [\"nonwhite\", \"previous_dm\", \"csection\", \"gdm\"]:\n    print(f\"  {c}:\", df[c].value_counts(dropna=False).sort_index().to_dict())\nprint(\"\\nRanges and units of the continuous variables used:\")\nfor c, unit in [(\"age\", \"years\"), (\"vat\", \"mm\"), (\"bmi\", \"kg/m2\"), (\"glucose\", \"mg/dL\"),\n                (\"birth_weight\", \"g\"), (\"pregnancies\", \"count\"), (\"ga_inclusion\", \"weeks\"), (\"ga_birth\", \"weeks\")]:\n    x = df[c].dropna()\n    print(f\"  {c:13} {unit:7} n={len(x):3}  min {x.min():8.2f}  median {x.median():8.2f}  max {x.max():8.2f}\")\nprint(\"\\nGestational age strings are 'weeks,days': days digit ranges\",\n      df.ga_inclusion_days.min(), \"to\", df.ga_inclusion_days.max(), \"(inclusion) and\",\n      df.ga_birth_days.min(), \"to\", df.ga_birth_days.max(), \"(birth)\")\nprint(\"Women included after 20+0 weeks (inclusion criterion: <= 20 weeks):\",\n      df.loc[df.ga_inclusion > 20, [\"id\", \"ga_inclusion_raw\"]].to_dict(\"records\"))\nprint(\"Women with previous diabetes mellitus = 1 (exclusion criterion: preexisting DM):\",\n      df.loc[df.previous_dm == 1, [\"id\", \"gdm\"]].to_dict(\"records\"))\nprint(\"Mean VAT in cm:\", round(df.vat.mean() / 10, 2), \"(the Results give VAT means of 4.0 and 5.3 cm, so the file's mm fit)\")\nprint(\"BMI values in [29.9, 30.2]:\", sorted(df.bmi[(df.bmi >= 29.9) & (df.bmi <= 30.2)]),\n      \"; BMI exactly 30.0:\", int((df.bmi == 30).sum()), \"; in [30.0, 30.1):\", int(((df.bmi >= 30) & (df.bmi < 30.1)).sum()))\nprint(\"BMI exactly 25.0:\", int((df.bmi == 25).sum()))\nprint(\"VAT exactly 45 or 47 mm:\", int(df.vat.isin([45, 47]).sum()), \"; VAT values between 44 and 48:\", sorted(df.vat[(df.vat > 44) & (df.vat < 48)]))\n\"\"\", \"sanity\")\n\nmd(\"\"\"\nChecks of the description against the values:\n\n- Units and ranges are plausible for each stated unit: age 15 to 43 years, VAT 12.7 to 94.4 mm\n  (the paper's means of 4.0 and 5.3 cm fit mm), BMI 15.8 to 55.4 kg/m2, fasting glucose 60 to\n  114 mg/dL, birth weight 1105 to 4534 g. Gestational ages are 'weeks,days': the days digit is\n  always 0 to 6, so the comma is not a decimal comma.\n- Coded variables take only the values the legend gives.\n- Pregnancies range from 1, so the count includes the current pregnancy; the claims file uses it as\n  given.\n- One woman (id 81) has a gestational age at inclusion of 31+5 weeks, past the paper's inclusion\n  limit of 20 weeks (finding, below). One (id 258) is at 20+1.\n- One woman (id 253) is recorded with previous diabetes mellitus, an exclusion criterion of the\n  paper (Methods 2.1), and is counted with GDM (finding, below).\n- No BMI equals 30.0 or lies in [30.0, 30.1), no BMI equals 25.0, and no VAT equals 45 or 47 mm, so\n  the two readings of O1 and of O2 give the same groups; the claim sections run both all the same.\n- This is a table of one row per woman with no time series, so there is no clock to align.\n\"\"\")\n\ncode(r\"\"\"\nfrom itertools import combinations\ncols = [c for c in raw.columns if c != \"number\"]\nsame = [(raw.number[i], raw.number[j], int((raw.loc[i, cols] == raw.loc[j, cols]).sum()))\n        for i, j in combinations(range(len(raw)), 2)]\nbest = sorted(same, key=lambda t: -t[2])[:5]\nprint(f\"Most similar pairs of rows (ids, number of equal columns out of {len(cols)}):\", best)\nprint(\"Rows identical in every column but the id:\", sum(s == len(cols) for *_, s in same))\n\"\"\", \"sanity\")\n\nmd(\"\"\"\nNo woman appears twice: the most similar pair of rows agrees on 7 of 14 columns (mostly the coded\nones).\n\"\"\")\n\ncode(r\"\"\"\nprint(\"Pre-gravid BMI is missing for:\")\nprint(df.loc[df.bmi.isna(), [\"id\", \"age\", \"nonwhite\", \"vat\", \"pregnancies\", \"glucose\", \"csection\", \"birth_weight\", \"gdm\"]].to_string(index=False))\ng = vat.bmi_group(df.bmi)\nprint(\"\\nBMI groups (Table 1: 53, 36, 44):\", pd.Series(g).value_counts(dropna=False).to_dict())\n\"\"\", \"finding-bmi-missing\")\n\nmd(\"\"\"\nThe paper's three groups sum to 133, so it had a BMI for every woman. In the file one woman\n(id 217) has none, and the obese group holds 43 women where Table 1 has 44. The claim sections\nshow that with id 217 counted obese the obese rows of Table 2 come out exactly as printed; this is\nshown as a variant only, never to decide an outcome.\n\"\"\")\n\ncode(r\"\"\"\nprint(df.loc[df.ga_inclusion > 20, [\"id\", \"ga_inclusion_raw\", \"ga_birth_raw\", \"vat\", \"gdm\"]].to_string(index=False))\nprint(\"Paper, Methods 2.1: 'The inclusion criteria were pregnant individuals with a gestational age of <=20 weeks.'\")\n\"\"\", \"finding-ga-inclusion\")\n\ncode(r\"\"\"\nprint(df.loc[df.previous_dm == 1, [\"id\", \"previous_dm\", \"gdm\", \"glucose\", \"bmi\", \"vat\"]].to_string(index=False))\nprint(\"Paper, Methods 2.1: exclusion criteria include 'preexisting type 1 or 2 diabetes mellitus'.\")\n\"\"\", \"finding-previous-dm\")\n\n# ---------------- claims ----------------\n\ncode(r\"\"\"\nREAD_O1 = [\"a\", \"b\"]  # obese when BMI >= 30 (a) or > 30.0 (b)\nREAD_O2 = [\"a\", \"b\"]  # VAT positive when >= threshold (a) or > threshold (b)\nd = df.copy()\nfor r in READ_O1:\n    d[f\"group_{r}\"] = vat.bmi_group(d.bmi, r)\n    d[f\"obese_{r}\"] = vat.obese(d.bmi, r)\nprint(\"O1 readings give the same groups:\", bool((d.group_a.astype(str) == d.group_b.astype(str)).all()))\nfor t in (45, 47):\n    print(f\"O2 readings give the same VAT {t} mm split:\",\n          bool((vat.vat_positive(d.vat, t, \"a\") == vat.vat_positive(d.vat, t, \"b\")).all()))\n\"\"\")\n\nmd(\"\"\"\n## cohort-size\n\n> Of 154 women enrolled, 21 (13%) were lost to follow-up, leaving 133 women with a known delivery\n> outcome, on whom all analyses rest.\n\"\"\")\n\ncode(r\"\"\"\nn_outcome = int(df.gdm.notna().sum())\nprint(\"Women with a GDM outcome:\", n_outcome, \"; rows in the file:\", len(df))\nshow([(\"women in the final sample\", n_outcome, 133, 0)])\nprint(\"Rows without a delivery outcome (the 21 lost to follow-up):\", int(df.gdm.isna().sum()))\n\"\"\", \"claim:cohort-size\")\n\nmd(\"\"\"\n**Result: reproduced.** 133 women have a GDM outcome, the paper's final sample. The 21 women lost\nto follow-up are not in the dataset.\n\"\"\")\n\nmd(\"\"\"\n## gdm-incidence\n\n> Eighteen of the 133 women were diagnosed with gestational diabetes, an incidence of 13.5%.\n\"\"\")\n\ncode(r\"\"\"\nn_gdm = int(df.gdm.sum())\nshow([(\"women with GDM\", n_gdm, 18, 1.8), (\"GDM incidence (%)\", 100 * n_gdm / len(df), 13.5, 1.35)])\n\"\"\", \"claim:gdm-incidence\")\n\nmd(\"\"\"\n**Result: reproduced.** 18 of 133 women have GDM, 13.5%.\n\"\"\")\n\nmd(\"\"\"\n## gdm-obese-share\n\n> Of the women with gestational diabetes, 55.6% were obese before pregnancy.\n\"\"\")\n\ncode(r\"\"\"\nfor r in READ_O1:\n    sub = d[d.gdm == 1]\n    print(f\"O1 ({r}): obese {int(sub[f'obese_{r}'].sum())} of {int(sub[f'obese_{r}'].notna().sum())} GDM women with a BMI\")\n    show([(\"share of GDM cases with pre-gravid obesity (%)\", 100 * sub[f\"obese_{r}\"].mean(), 55.6, 5.56)])\nprint(\"GDM women with no BMI:\", int(d[(d.gdm == 1) & d.bmi.isna()].shape[0]))\n\"\"\", \"claim:gdm-obese-share\")\n\nmd(\"\"\"\n**Result: reproduced.** 10 of the 18 women with GDM are obese (55.6%) under both readings of O1.\n\"\"\")\n\nmd(\"\"\"\n## table1-bmi-groups\n\n> By pre-gravid BMI, 53 women were below 25.0, 36 between 25.0 and 30.0, and 44 at 30 or above.\n\"\"\")\n\ncode(r\"\"\"\nfor r in READ_O1:\n    counts = d[f\"group_{r}\"].value_counts()\n    print(f\"O1 ({r}):\")\n    show([(f\"women with BMI {g}\", int(counts[g]), e, t) for g, e, t in zip(vat.GROUPS, [53, 36, 44], [5.3, 3.6, 4.4])])\nprint(\"Without a BMI:\", int(d.bmi.isna().sum()), \"(id 217; with her counted obese the groups are 53, 36, 44)\")\n\"\"\", \"claim:table1-bmi-groups\")\n\nmd(\"\"\"\n**Result: reproduced.** The groups hold 53, 36 and 43 women under both readings of O1, all within\ntolerance; the obese group is one short of the paper's 44 because one woman has no BMI in the\nfile.\n\"\"\")\n\nmd(\"\"\"\n## sample-description\n\n> The women were on average 26 (SD 6.2) years old, mostly Caucasian, with a median of two past\n> pregnancies, and were enrolled at about the 15th week of pregnancy.\n\"\"\")\n\ncode(r\"\"\"\nok = show([\n    (\"mean maternal age (years)\", df.age.mean(), 26, 2.6),\n    (\"SD of maternal age (years)\", df.age.std(), 6.2, 0.62),\n    (\"median number of past pregnancies\", df.pregnancies.median(), 2, 0.2),\n    (\"mean gestational age at inclusion (weeks)\", df.ga_inclusion.mean(), 15, 1.5),\n])\neth = df.nonwhite.dropna()\nprint(f\"Non-Caucasian: {int(eth.sum())} of {len(eth)} with a recorded ethnicity ({100 * eth.mean():.1f}%); Table 1: 58 of 133\")\nprint(\"Pregnancies counted for\", int(df.pregnancies.notna().sum()), \"women\")\nprint(\"Variant: gestational age read as a decimal number ('15,4' as 15.4):\",\n      round(df.ga_inclusion_raw.str.replace(\",\", \".\").astype(float).mean(), 2))\nprint(\"Variant: without id 81 (31+5 weeks at inclusion):\", round(df.ga_inclusion[df.id != 81].mean(), 2))\n\"\"\", \"claim:sample-description\")\n\nmd(\"\"\"\n**Result: reproduced.** Mean age 25.8 years (SD 6.4), median 2 pregnancies, mean gestational age\nat inclusion 15.5 weeks, all within tolerance, and 58 of 132 women with a recorded ethnicity\n(43.9%) are non-Caucasian, so most are Caucasian.\n\"\"\")\n\nmd(\"\"\"\n## table1-groups-similar\n\n> Age, ethnicity and gestational age at inclusion did not differ between the three pre-gravid BMI\n> groups.\n\nA claim of absence: one-way ANOVA for age and gestational age (O4, an assumption in the claims\nfile; Kruskal-Wallis shown as a variant), Pearson's chi-square for the non-Caucasian share, at\np < 0.05.\n\"\"\")\n\ncode(r\"\"\"\nfor r in READ_O1:\n    g = d[f\"group_{r}\"]\n    print(f\"O1 ({r}):\")\n    age = d.groupby(g, observed=True).age.mean()\n    gav = d.groupby(g, observed=True).ga_inclusion.mean()\n    eth = d.groupby(g, observed=True).nonwhite.mean() * 100\n    show([(f\"mean age, {k}\", age[k], e, t) for k, e, t in zip(vat.GROUPS, [25.6, 27.7, 27.0], [2.56, 2.77, 2.7])]\n         + [(f\"non-Caucasian %, {k}\", eth[k], e, t) for k, e, t in zip(vat.GROUPS, [49.1, 47.2, 34.1], [4.91, 4.72, 3.41])]\n         + [(f\"mean GA at inclusion, {k}\", gav[k], e, t) for k, e, t in zip(vat.GROUPS, [15.8, 14.9, 15.4], [1.58, 1.49, 1.54])])\n    print(\"  SD of age by group:\", d.groupby(g, observed=True).age.std().round(2).to_dict(), \"(Table 1: 6.1, 6.9, 6.2)\")\n    p_eth, tab = vat.chi2(d.nonwhite, g)\n    print(\"  non-Caucasian counts by group:\", tab[1.0].to_dict(), \"of\", tab.sum(axis=1).to_dict())\n    print(f\"  age: ANOVA p = {vat.anova(d.age, g):.3f} (Table 1: 0.24); Kruskal-Wallis p = {vat.kruskal(d.age, g):.3f}\")\n    print(f\"  non-Caucasian: Pearson chi-square p = {p_eth:.3f} (Table 1: 0.341)\")\n    print(f\"  GA at inclusion: ANOVA p = {vat.anova(d.ga_inclusion, g):.3f} (Table 1: 0.603); Kruskal-Wallis p = {vat.kruskal(d.ga_inclusion, g):.3f}\")\n\"\"\", \"claim:table1-groups-similar\")\n\nmd(\"\"\"\n**Result: reproduced.** No test finds a difference between the groups: age ANOVA p = 0.214\n(Kruskal-Wallis 0.115), non-Caucasian share chi-square p = 0.313, gestational age ANOVA p = 0.678\n(Kruskal-Wallis 0.682). Seven of the nine group values are within tolerance; the middle group's\nmean age is 24.8 years against 27.7 in Table 1, and the obese group's non-Caucasian share is 33.3%\n(14 of 42) against 34.1%, inside its tolerance.\n\"\"\")\n\nmd(\"\"\"\n## table1-past-pregnancies\n\n> The median number of past pregnancies differed between BMI groups (2, 1 and 2 for BMI below 25.0,\n> 25.0 to 30.0 and 30 or above), with the middle group differing from the other two.\n\"\"\")\n\ncode(r\"\"\"\nfor r in READ_O1:\n    g = d[f\"group_{r}\"]\n    print(f\"O1 ({r}):\")\n    med = d.groupby(g, observed=True).pregnancies.median()\n    q = d.groupby(g, observed=True).pregnancies.quantile([0.25, 0.75]).unstack()\n    show([(f\"median past pregnancies, {k}\", med[k], e, t) for k, e, t in zip(vat.GROUPS, [2, 1, 2], [0.2, 0.1, 0.2])])\n    print(\"  quartiles:\", {k: tuple(q.loc[k]) for k in vat.GROUPS}, \"(Table 1: 1-2.25, 1-3, 2-4)\")\n    print(\"  women counted:\", d.groupby(g, observed=True).pregnancies.count().to_dict())\n    print(f\"  Kruskal-Wallis p = {vat.kruskal(d.pregnancies, g):.4f}\")\n    for name, res in [(\"Dunn, Bonferroni (O4 a)\", vat.dunn(d.pregnancies, g)),\n                      (\"Mann-Whitney, Bonferroni (O4 b)\", vat.pairwise(d.pregnancies, g, \"mw\"))]:\n        print(f\"  {name}:\", {f\"{a} vs {b}\": round(p, 4) for (a, b), p in res.items()})\n\"\"\", \"claim:table1-past-pregnancies\")\n\nmd(\"\"\"\n**Result: partially reproduced.** The medians are 2, 1 and 2, as in Table 1, but the\nKruskal-Wallis test gives p = 0.101, not below 0.05, and no pair differs after Bonferroni\ncorrection under either reading of O4 (smallest adjusted p 0.103, middle against obese, Dunn).\nThe criterion names no outcome for medians that hold with an overall test that does not; the\nmedians are the only part that holds, so the claim is partially reproduced.\n\"\"\")\n\nmd(\"\"\"\n## fasting-glucose-by-bmi\n\n> Fasting glucose at enrollment was higher in obese women (83.9 mg/dL) than in non-obese women\n> (79.6 mg/dL); across Table 1's three groups it rose from 79.2 to 80.7 to 84.7 mg/dL, the lowest\n> and highest groups differing.\n\"\"\")\n\ncode(r\"\"\"\nfor r in READ_O1:\n    g = d[f\"group_{r}\"]\n    ob = d[f\"obese_{r}\"]\n    print(f\"O1 ({r}):\")\n    two = d.groupby(ob).glucose.mean()\n    three = d.groupby(g, observed=True).glucose.mean()\n    show([(\"mean fasting glucose, non-obese\", two[0.0], 79.6, 7.96), (\"mean fasting glucose, obese\", two[1.0], 83.9, 8.39)]\n         + [(f\"mean fasting glucose, {k}\", three[k], e, t) for k, e, t in zip(vat.GROUPS, [79.2, 80.7, 84.7], [7.92, 8.07, 8.47])])\n    print(\"  women with a glucose by group:\", d.groupby(g, observed=True).glucose.count().to_dict(),\n          \"; non-obese/obese:\", d.groupby(ob).glucose.count().to_dict())\n    print(\"  SD by group:\", d.groupby(g, observed=True).glucose.std().round(1).to_dict(), \"(Table 1: 8.4, 8.4, 10.6)\")\n    x, y = d.glucose[ob == 0].dropna(), d.glucose[ob == 1].dropna()\n    print(f\"  (1) non-obese vs obese: Student's t p = {stats.ttest_ind(x, y).pvalue:.4f}; difference {y.mean() - x.mean():.2f} mg/dL\")\n    print(f\"  (2) three groups: ANOVA p = {vat.anova(d.glucose, g):.4f} (O4 a); Kruskal-Wallis p = {vat.kruskal(d.glucose, g):.4f} (O4 b)\")\n    print(\"      Tukey HSD (O4 a):\", {f\"{a} vs {b}\": round(p, 4) for (a, b), p in vat.tukey(d.glucose, g).items()})\n    print(\"      t-tests, Bonferroni (O4 b):\", {f\"{a} vs {b}\": round(p, 4) for (a, b), p in vat.pairwise(d.glucose, g, \"t\").items()})\n    print(\"      Dunn after Kruskal-Wallis (variant):\", {f\"{a} vs {b}\": round(p, 4) for (a, b), p in vat.dunn(d.glucose, g).items()})\n\"\"\", \"claim:fasting-glucose-by-bmi\")\n\nmd(\"\"\"\n**Result: reproduced.** The five means (79.8 and 84.7 mg/dL non-obese and obese; 79.4, 80.4 and\n84.7 across the groups) are within tolerance and the obese mean is higher. Student's t-test gives\np = 0.010, the ANOVA p = 0.030, and the lowest and highest groups differ by Tukey HSD\n(p = 0.035) and by Bonferroni t-tests (p = 0.034), the middle group differing from neither. With\nKruskal-Wallis in place of the ANOVA, p = 0.051.\n\"\"\")\n\nmd(\"\"\"\n## c-section-by-bmi\n\n> Caesarean delivery was more common in obese women (about one third; 36.4%) than in non-obese\n> women (18%), with Table 1 giving 15.1%, 22.2% and 36.4% across the three BMI groups.\n\"\"\")\n\ncode(r\"\"\"\nfor r in READ_O1:\n    g = d[f\"group_{r}\"]\n    ob = d[f\"obese_{r}\"]\n    print(f\"O1 ({r}):\")\n    three = d.groupby(g, observed=True).csection.agg([\"sum\", \"count\", \"mean\"])\n    two = d.groupby(ob).csection.agg([\"sum\", \"count\", \"mean\"])\n    print(three.to_string(), \"\\n\", two.to_string())\n    show([(\"C-section %, non-obese\", 100 * two.loc[0.0, \"mean\"], 18, 1.8)]\n         + [(f\"C-section %, {k}\", 100 * three.loc[k, \"mean\"], e, t) for k, e, t in zip(vat.GROUPS, [15.1, 22.2, 36.4], [1.51, 2.22, 3.64])])\n    p3, _ = vat.chi2(d.csection, g)\n    p2, _ = vat.chi2(d.csection, ob)\n    print(f\"  Pearson chi-square, three groups p = {p3:.4f}; non-obese vs obese p = {p2:.4f}\")\nprint(\"\\nVariant, id 217 (vaginal birth) counted obese: obese\", int(d.csection[d.obese_a == 1].sum()), \"of\",\n      int((d.obese_a == 1).sum()) + 1)\n\"\"\", \"claim:c-section-by-bmi\")\n\nmd(\"\"\"\n**Result: partially reproduced.** C-sections rise across the groups (17.0%, 22.2% and 34.9%;\nnon-obese 18.9%), but neither test is significant: chi-square across the three groups p = 0.104,\nnon-obese against obese p = 0.050 (0.0501). The lowest group has 9 C-sections of 53 where\nTable 1 has 8 (17.0% against 15.1%, outside the tolerance of 1.51 points); the other three\npercentages are within tolerance.\n\"\"\")\n\nmd(\"\"\"\n## birth-weight-by-bmi\n\n> Newborn weight did not differ between the BMI groups, at about 3.2 kg.\n\"\"\")\n\ncode(r\"\"\"\nfor r in READ_O1:\n    g = d[f\"group_{r}\"]\n    print(f\"O1 ({r}):\")\n    m = d.groupby(g, observed=True).birth_weight.agg([\"mean\", \"std\", \"count\"])\n    print(m.round(1).to_string())\n    show([(f\"mean newborn weight (g), {k}\", m.loc[k, \"mean\"], e, t) for k, e, t in zip(vat.GROUPS, [3178, 3354, 3273], [317.8, 335.4, 327.3])])\n    print(f\"  one-way ANOVA p = {vat.anova(d.birth_weight, g):.3f} (Table 1: 0.247); Kruskal-Wallis p = {vat.kruskal(d.birth_weight, g):.3f}\")\n    print(f\"  largest difference between group means: {m['mean'].max() - m['mean'].min():.0f} g\")\n\"\"\", \"claim:birth-weight-by-bmi\")\n\nmd(\"\"\"\n**Result: reproduced.** The one-way ANOVA gives p = 0.208 (Kruskal-Wallis 0.224); group means are\n3180, 3354 and 3274 g, all within tolerance, the largest gap 175 g.\n\"\"\")\n\nmd(\"\"\"\n## gdm-by-bmi\n\n> The incidence of gestational diabetes rose with pre-gravid BMI (7.5%, 11.2% and 22.7%), but the\n> difference between groups was not significant.\n\"\"\")\n\ncode(r\"\"\"\nfor r in READ_O1:\n    g = d[f\"group_{r}\"]\n    print(f\"O1 ({r}):\")\n    m = d.groupby(g, observed=True).gdm.agg([\"sum\", \"count\", \"mean\"])\n    print(m.to_string())\n    show([(f\"GDM %, {k}\", 100 * m.loc[k, \"mean\"], e, t) for k, e, t in zip(vat.GROUPS, [7.5, 11.2, 22.7], [0.75, 1.12, 2.27])])\n    p, _ = vat.chi2(d.gdm, g)\n    print(f\"  Pearson chi-square p = {p:.3f} (Table 1: 0.08)\")\ndv = d.copy(); dv.loc[dv.id == 217, \"bmi\"] = 31.0\np, _ = vat.chi2(dv.gdm, vat.bmi_group(dv.bmi))\nprint(f\"Variant, id 217 (no GDM) counted obese: obese 10 of 44 = {100 * 10 / 44:.1f}%, chi-square p = {p:.3f}\")\n\"\"\", \"claim:gdm-by-bmi\")\n\nmd(\"\"\"\n**Result: reproduced.** The chi-square test across the three groups gives p = 0.104, not\nsignificant; GDM is 7.5%, 11.1% and 23.3% (4 of 53, 4 of 36, 10 of 43), all within tolerance.\nWith id 217 counted obese the last is 22.7% and p = 0.086.\n\"\"\")\n\nmd(\"\"\"\n## vat-by-bmi-group\n\n> VAT depth rose across the three BMI groups (means 37.0, 44.0 and 53.1 mm), each group differing\n> from the others.\n\"\"\")\n\ncode(r\"\"\"\nfor r in READ_O1:\n    g = d[f\"group_{r}\"]\n    print(f\"O1 ({r}):\")\n    rows = []\n    for k, e, t in zip(vat.GROUPS, [37.0, 44.0, 53.1], [3.7, 4.4, 5.31]):\n        rows.append((f\"mean VAT, {k}\", d.vat[g == k].mean(), e, t))\n    pct = {\"<25.0\": [28.3, 36.7, 46.3], \"25.0-30.0\": [36.3, 42.9, 53.0], \">=30\": [40.3, 50.4, 62.9]}\n    for k in vat.GROUPS:\n        for q, e in zip([25, 50, 75], pct[k]):\n            rows.append((f\"VAT P{q} (SPSS), {k}\", vat.percentile_spss(d.vat[g == k], q), e, round(0.1 * e, 2)))\n    show(rows)\n    print(\"  SD:\", d.groupby(g, observed=True).vat.std().round(1).to_dict(), \"(Table 1: 12.5, 11.2, 14.8)\")\n    print(\"  Percentiles, linear interpolation (variant):\",\n          {k: [round(float(np.percentile(d.vat[g == k], q)), 1) for q in (25, 50, 75)] for k in vat.GROUPS})\n    print(f\"  ANOVA p = {vat.anova(d.vat, g):.2e} (O4 a); Kruskal-Wallis p = {vat.kruskal(d.vat, g):.2e} (O4 b)\")\n    print(\"  Tukey HSD (O4 a):\", {f\"{a} vs {b}\": f\"{p:.4f}\" for (a, b), p in vat.tukey(d.vat, g).items()})\n    print(\"  t-tests, Bonferroni (O4 b):\", {f\"{a} vs {b}\": f\"{p:.4f}\" for (a, b), p in vat.pairwise(d.vat, g, \"t\").items()})\n    print(\"  Dunn after Kruskal-Wallis (variant):\", {f\"{a} vs {b}\": f\"{p:.4f}\" for (a, b), p in vat.dunn(d.vat, g).items()})\n\"\"\", \"claim:vat-by-bmi-group\")\n\nmd(\"\"\"\n**Result: reproduced.** Means 37.4, 43.4 and 53.6 mm and all nine percentiles are within\ntolerance; the ANOVA gives p = 1.5e-07, and every pair differs at p < 0.05 by Tukey HSD (largest\np 0.036, lowest against middle) and by Bonferroni t-tests (largest p 0.044). By Dunn's test after\nKruskal-Wallis the lowest and middle groups do not differ (p = 0.067).\n\"\"\")\n\nmd(\"\"\"\n## vat-obese-nonobese\n\n> VAT was larger in obese women (mean 5.3 cm) than in non-obese women (4.0 cm), p < 0.001.\n\"\"\")\n\ncode(r\"\"\"\nfor r in READ_O1:\n    ob = d[f\"obese_{r}\"]\n    x, y = d.vat[ob == 0], d.vat[ob == 1]\n    print(f\"O1 ({r}): non-obese n = {len(x)}, obese n = {len(y)}\")\n    show([(\"mean VAT (mm), non-obese\", x.mean(), 40, 4), (\"mean VAT (mm), obese\", y.mean(), 53, 5.3)])\n    print(f\"  Student's t p = {stats.ttest_ind(x, y).pvalue:.2e}; Welch p = {stats.ttest_ind(x, y, equal_var=False).pvalue:.2e}; \"\n          f\"Mann-Whitney p = {stats.mannwhitneyu(x, y).pvalue:.2e}; difference {y.mean() - x.mean():.1f} mm\")\n\"\"\", \"claim:vat-obese-nonobese\")\n\nmd(\"\"\"\n**Result: reproduced.** Mean VAT is 40.0 mm in non-obese and 53.6 mm in obese women, Student's\nt-test p = 2.3e-06 (Welch and Mann-Whitney also below 0.001).\n\"\"\")\n\nmd(\"\"\"\n## vat-gdm\n\n> Women who developed gestational diabetes had larger VAT at inclusion (mean 55.4, SD 11.4 mm) than\n> those who did not (42.5, SD 11.4 mm), a significant difference.\n\"\"\")\n\ncode(r\"\"\"\nx, y = df.vat[df.gdm == 0], df.vat[df.gdm == 1]\nshow([(\"mean VAT, GDM\", y.mean(), 55.4, 5.54), (\"SD of VAT, GDM\", y.std(), 11.4, 1.14),\n      (\"mean VAT, no GDM\", x.mean(), 42.5, 4.25), (\"SD of VAT, no GDM\", x.std(), 11.4, 1.14)])\nprint(f\"n GDM {len(y)}, no GDM {len(x)}\")\nprint(f\"Student's t p = {stats.ttest_ind(x, y).pvalue:.2e}; Welch p = {stats.ttest_ind(x, y, equal_var=False).pvalue:.2e}; \"\n      f\"Mann-Whitney p = {stats.mannwhitneyu(x, y).pvalue:.2e}\")\nprint(\"SD of VAT, no GDM, without the 5 largest values:\", round(x.sort_values().iloc[:-5].std(), 2))\n\"\"\", \"claim:vat-gdm\")\n\nmd(\"\"\"\n**Result: partially reproduced.** VAT is 55.4 mm (SD 11.4) in the 18 women with GDM and 42.5 mm\nin the 115 without, Student's t-test p = 4.4e-04, as the paper says; but the SD in women without\nGDM is 14.3 mm, against 11.4 in the paper (tolerance 1.14). Three of the four values and the test\nhold.\n\"\"\")\n\nmd(\"\"\"\n## roc-optimum-45\n\n> On the ROC curve of VAT for GDM over the whole sample, the optimal cut-off was 45 mm.\n\"\"\")\n\ncode(r\"\"\"\nroc = vat.roc_table(df.vat, df.gdm)\nprint(f\"AUC = {vat.auc(df.vat, df.gdm):.3f} over {len(df)} women ({int(df.gdm.sum())} GDM)\")\nbest_y = roc.loc[roc.youden.idxmax()]\nbest_d = roc.loc[roc.distance.idxmin()]\nprint(\"Top cut-offs by Youden index:\")\nprint(roc.sort_values(\"youden\", ascending=False).head(5).round(3).to_string(index=False))\nshow([(\"optimal cut-off, Youden (O5 a)\", best_y.cutoff, 45, 4.5), (\"optimal cut-off, closest to (0,1) (O5 b)\", best_d.cutoff, 45, 4.5)])\nprint(f\"The optimum puts women with VAT >= {df.vat[df.vat >= best_y.cutoff].min()} mm positive: the same split as 45 mm.\")\nprint(f\"Youden at 47 mm: {roc.youden[(roc.cutoff - 47).abs().idxmin()]:.3f} (cut-off {roc.cutoff[(roc.cutoff - 47).abs().idxmin()]})\")\n\"\"\", \"claim:roc-optimum-45\")\n\nmd(\"\"\"\n**Result: reproduced.** Both readings of O5 give the same optimum, the cut-off 44.7 mm (midpoint of\n44.3 and 45.1 mm; Youden index 0.515, sensitivity 88.9%, specificity 62.6%), which splits the\nwomen exactly as 45 mm does. The AUC is 0.769.\n\"\"\")\n\nmd(\"\"\"\n## total-45-or\n\n> Over the whole sample, VAT dichotomised at 45 mm predicted GDM with a crude odds ratio of 13.4\n> (95% CI 2.9 to 61.1) and an odds ratio of 8.9 (1.9 to 42.2) adjusted for maternal age and\n> pre-gravid BMI, both significant.\n\"\"\")\n\ncode(r\"\"\"\ndef fmt(res):\n    return f\"OR {res['OR']:.2f} ({res['low']:.2f}-{res['high']:.2f}), n = {res['n']}, converged {res['converged']}\"\n\ntotal = {}\nfor t in (45, 47):\n    for r2 in READ_O2:\n        d[\"v\"] = vat.vat_positive(d.vat, t, r2)\n        crude = vat.logit_or(d, \"v\")\n        adj = {\"BMI continuous (O3 a)\": vat.logit_or(d, \"v\", [\"age\", \"bmi\"]),\n               \"obese yes/no (O3 b)\": vat.logit_or(d, \"v\", [\"age\", \"obese_a\"]),\n               \"three BMI groups (O3 c)\": vat.logit_or(d, \"v\", [\"age\", \"group_a\"])}\n        total[(t, r2)] = (crude, adj)\n        if t == 45:\n            print(f\"VAT {t} mm, O2 ({r2}); 2 by 2:\", {k: v for k, v in vat.performance(d.v, d.gdm).items() if k in (\"TP\", \"FP\", \"FN\", \"TN\")})\n            print(\"  crude:\", fmt(crude))\n            for k, v in adj.items():\n                print(f\"  adjusted, age and {k}:\", fmt(v))\ncrude, adj = total[(45, \"a\")]\nshow([(\"crude OR, VAT 45 mm\", crude[\"OR\"], 13.4, 10.5)] + [(f\"adjusted OR ({k})\", v[\"OR\"], 8.9, 7.0) for k, v in adj.items()])\nprint(\"Every CI excludes 1:\", all(r[\"low\"] > 1 for r in [crude, *adj.values()]))\ndv = d.copy(); dv.loc[dv.id == 217, \"bmi\"] = np.nan\nprint(\"Variant, adjusted model on all 133 with id 217 counted obese (O3 b):\",\n      fmt(vat.logit_or(d.assign(obese_a=d.obese_a.fillna(1.0)), \"v\" if False else \"v\", [\"age\", \"obese_a\"]) if False else\n          vat.logit_or(d.assign(obese_a=d.obese_a.fillna(1.0), v=vat.vat_positive(d.vat, 45)), \"v\", [\"age\", \"obese_a\"])))\n\"\"\", \"claim:total-45-or\")\n\nmd(\"\"\"\n**Result: reproduced.** The 2 by 2 counts are the paper's (16 of 59 VAT-positive and 2 of 74\nVAT-negative women with GDM). The crude OR is 13.40 (2.94 to 61.11), the paper's to the second\ndecimal; the adjusted OR is 9.38 (1.98 to 44.44) with BMI continuous, 9.80 (2.06 to 46.61) with\nobesity and 9.50 (1.94 to 46.57) with the three groups, each inside the paper's interval, and every\ninterval excludes 1. The adjusted models use the 132 women with a BMI.\n\"\"\")\n\nmd(\"\"\"\n## threshold-45-better-than-47\n\n> Over the whole sample the 45 mm threshold discriminated GDM risk better than the 47 mm threshold\n> from earlier studies, whose crude and adjusted odds ratios were 6.8 (2.1 to 22.1) and 3.8\n> (1.1 to 13.5).\n\"\"\")\n\ncode(r\"\"\"\ncrude47, adj47 = total[(47, \"a\")]\ncrude45, adj45 = total[(45, \"a\")]\nprint(\"47 mm crude:\", fmt(crude47))\nfor k, v in adj47.items():\n    print(f\"47 mm adjusted, age and {k}:\", fmt(v))\nshow([(\"crude OR, VAT 47 mm\", crude47[\"OR\"], 6.8, 4.7)] + [(f\"adjusted OR, 47 mm ({k})\", v[\"OR\"], 3.8, 2.7) for k, v in adj47.items()])\np45 = vat.performance(vat.vat_positive(df.vat, 45), df.gdm)\np47 = vat.performance(vat.vat_positive(df.vat, 47), df.gdm)\nprint(\"\\nReading (a): ORs larger at 45 mm. crude\", round(crude45[\"OR\"], 2), \">\", round(crude47[\"OR\"], 2), \":\", crude45[\"OR\"] > crude47[\"OR\"],\n      \"; adjusted\", {k: (round(adj45[k][\"OR\"], 2), round(adj47[k][\"OR\"], 2), adj45[k][\"OR\"] > adj47[k][\"OR\"]) for k in adj45})\nprint(\"Reading (b): sensitivity\", round(p45[\"sens\"], 1), \"vs\", round(p47[\"sens\"], 1), \"; NPV\", round(p45[\"NPV\"], 1), \"vs\", round(p47[\"NPV\"], 1),\n      \":\", p45[\"sens\"] > p47[\"sens\"] and p45[\"NPV\"] > p47[\"NPV\"])\nprint(\"Accuracy\", round(p45[\"acc\"], 1), \"vs\", round(p47[\"acc\"], 1))\n\"\"\", \"claim:threshold-45-better-than-47\")\n\nmd(\"\"\"\n**Result: reproduced.** At 47 mm the crude OR is 6.82 (2.10 to 22.12) and the adjusted OR 4.39 to\n4.70 under the three readings of O3, all inside the paper's intervals. 45 mm is better under both\nreadings: its crude and adjusted ORs are larger (13.40 against 6.82; 9.38 against 4.39 with BMI\ncontinuous), and its sensitivity (88.9 against 77.8%) and NPV (97.3 against 95.0%) are higher.\n\"\"\")\n\nmd(\"\"\"\n## accuracy-45\n\n> The 45 mm threshold predicted GDM with 66% accuracy in the whole sample and 72% in non-obese\n> women.\n\"\"\")\n\ncode(r\"\"\"\nfor r1 in READ_O1:\n    for r2 in READ_O2:\n        v = vat.vat_positive(d.vat, 45, r2)\n        non = d[f\"obese_{r1}\"] == 0\n        print(f\"O1 ({r1}), O2 ({r2}): non-obese n = {int(non.sum())}\")\n        show([(\"accuracy %, VAT 45 mm, total\", vat.performance(v, d.gdm)[\"acc\"], 66.2, 6.62),\n              (\"accuracy %, VAT 45 mm, non-obese\", vat.performance(v[non], d.gdm[non])[\"acc\"], 71.9, 7.19)])\n\"\"\", \"claim:accuracy-45\")\n\nmd(\"\"\"\n**Result: reproduced.** Accuracy at 45 mm is 66.2% over the 133 women and 71.9% over the 89\nnon-obese, under every reading.\n\"\"\")\n\nmd(\"\"\"\n## table2-total-performance\n\n> Over the whole sample, VAT at 45 mm had sensitivity 88.9%, specificity 62.6%, positive predictive\n> value 27.1% and negative predictive value 97.3%; at 47 mm, 77.8%, 66.1%, 26.9% and 94.0%, with\n> accuracy 67.7%.\n\"\"\")\n\ncode(r\"\"\"\nfor r2 in READ_O2:\n    p45 = vat.performance(vat.vat_positive(df.vat, 45, r2), df.gdm)\n    p47 = vat.performance(vat.vat_positive(df.vat, 47, r2), df.gdm)\n    print(f\"O2 ({r2}): 45 mm counts\", {k: p45[k] for k in (\"TP\", \"FP\", \"FN\", \"TN\")}, \"; 47 mm counts\", {k: p47[k] for k in (\"TP\", \"FP\", \"FN\", \"TN\")})\n    show([(\"sensitivity, 45\", p45[\"sens\"], 88.9, 8.89), (\"specificity, 45\", p45[\"spec\"], 62.6, 6.26),\n          (\"PPV, 45\", p45[\"PPV\"], 27.1, 2.71), (\"NPV, 45\", p45[\"NPV\"], 97.3, 9.73),\n          (\"sensitivity, 47\", p47[\"sens\"], 77.8, 7.78), (\"specificity, 47\", p47[\"spec\"], 66.1, 6.61),\n          (\"PPV, 47\", p47[\"PPV\"], 26.9, 2.69), (\"NPV, 47\", p47[\"NPV\"], 94.0, 9.4), (\"accuracy, 47\", p47[\"acc\"], 67.7, 6.77)])\n\"\"\", \"claim:table2-total-performance\")\n\nmd(\"\"\"\n**Result: reproduced.** All nine values are within tolerance. The 45 mm row is the paper's to the\ndecimal; at 47 mm (14 TP, 39 FP, 4 FN, 76 TN) PPV is 26.4% and NPV 95.0% where Table 2 prints 26.9\nand 94.0, the values the claims file derives from whole counts.\n\"\"\")\n\nmd(\"\"\"\n## nonobese-45-or\n\n> In women not obese before pregnancy, VAT at 45 mm predicted GDM with a crude odds ratio of 16.6\n> (95% CI 1.9 to 142.6) and an age-adjusted odds ratio of 14.4 (1.7 to 125.7).\n\"\"\")\n\ncode(r\"\"\"\nsub_or = {}\nfor t in (45, 47):\n    for r1 in READ_O1:\n        for r2 in READ_O2:\n            for label, flag in ((\"non-obese\", 0.0), (\"obese\", 1.0)):\n                sub = d[d[f\"obese_{r1}\"] == flag].assign(v=lambda x: vat.vat_positive(x.vat, t, r2))\n                sub_or[(t, r1, r2, label)] = (vat.logit_or(sub, \"v\"), vat.logit_or(sub, \"v\", [\"age\"]),\n                                              vat.performance(sub.v, sub.gdm))\nfor r1 in READ_O1:\n    for r2 in READ_O2:\n        c, a, p = sub_or[(45, r1, r2, \"non-obese\")]\n        print(f\"O1 ({r1}), O2 ({r2}): counts\", {k: p[k] for k in (\"TP\", \"FP\", \"FN\", \"TN\")})\n        print(\"  crude:\", fmt(c), \"\\n  age-adjusted:\", fmt(a))\nc, a, _ = sub_or[(45, \"a\", \"a\", \"non-obese\")]\nshow([(\"crude OR, VAT 45, non-obese\", c[\"OR\"], 16.6, 14.7), (\"age-adjusted OR, VAT 45, non-obese\", a[\"OR\"], 14.4, 12.7)])\nprint(\"Both CIs exclude 1:\", c[\"low\"] > 1 and a[\"low\"] > 1)\n\"\"\", \"claim:nonobese-45-or\")\n\nmd(\"\"\"\n**Result: reproduced.** Among the 89 non-obese women (7 of 31 VAT-positive and 1 of 58\nVAT-negative with GDM, the paper's counts) the crude OR is 16.63 (1.94 to 142.56) and the\nage-adjusted OR 14.38 (1.65 to 125.68), both the paper's values, both intervals excluding 1.\n\"\"\")\n\nmd(\"\"\"\n## nonobese-47-or\n\n> In non-obese women, VAT at 47 mm gave a significant crude odds ratio of 5.0 (95% CI 1.1 to 22.8),\n> but the age-adjusted odds ratio of 4.0 (0.8 to 19.4) was not significant.\n\"\"\")\n\ncode(r\"\"\"\nfor r1 in READ_O1:\n    for r2 in READ_O2:\n        c, a, p = sub_or[(47, r1, r2, \"non-obese\")]\n        print(f\"O1 ({r1}), O2 ({r2}): counts\", {k: p[k] for k in (\"TP\", \"FP\", \"FN\", \"TN\")})\n        print(\"  crude:\", fmt(c), \"\\n  age-adjusted:\", fmt(a))\nc, a, _ = sub_or[(47, \"a\", \"a\", \"non-obese\")]\nshow([(\"crude OR, VAT 47, non-obese\", c[\"OR\"], 5.0, 3.9), (\"age-adjusted OR, VAT 47, non-obese\", a[\"OR\"], 4.0, 3.2)])\nprint(\"Crude CI excludes 1:\", c[\"low\"] > 1, \"; adjusted CI includes 1:\", a[\"low\"] <= 1 <= a[\"high\"])\n\"\"\", \"claim:nonobese-47-or\")\n\nmd(\"\"\"\n**Result: reproduced.** The crude OR is 4.76 (1.05 to 21.67), significant, and the age-adjusted OR\n3.89 (0.82 to 18.53), not significant, both inside the paper's intervals.\n\"\"\")\n\nmd(\"\"\"\n## table2-nonobese-performance\n\n> In non-obese women, VAT at 45 mm had sensitivity 87.5%, specificity 70.4%, positive predictive\n> value 22.5% and negative predictive value 98.3%; at 47 mm, 62.5%, 75.0%, 20.0%, 95.2% and accuracy\n> 73.9%.\n\"\"\")\n\ncode(r\"\"\"\nfor r1 in READ_O1:\n    for r2 in READ_O2:\n        p45 = sub_or[(45, r1, r2, \"non-obese\")][2]\n        p47 = sub_or[(47, r1, r2, \"non-obese\")][2]\n        print(f\"O1 ({r1}), O2 ({r2}): 47 mm counts\", {k: p47[k] for k in (\"TP\", \"FP\", \"FN\", \"TN\")})\n        show([(\"sensitivity, 45\", p45[\"sens\"], 87.5, 8.75), (\"specificity, 45\", p45[\"spec\"], 70.4, 7.04),\n              (\"PPV, 45\", p45[\"PPV\"], 22.5, 2.25), (\"NPV, 45\", p45[\"NPV\"], 98.3, 9.83),\n              (\"sensitivity, 47\", p47[\"sens\"], 62.5, 6.25), (\"specificity, 47\", p47[\"spec\"], 75.0, 7.5),\n              (\"PPV, 47\", p47[\"PPV\"], 20.0, 2.0), (\"NPV, 47\", p47[\"NPV\"], 95.2, 9.52), (\"accuracy, 47\", p47[\"acc\"], 73.9, 7.39)])\n\"\"\", \"claim:table2-nonobese-performance\")\n\nmd(\"\"\"\n**Result: reproduced.** All nine values are within tolerance under every reading. At 47 mm the\ncounts are 5 TP, 21 FP, 3 FN and 60 TN: specificity 74.1%, PPV 19.2%, accuracy 73.0%, against 75.0,\n20.0 and 73.9 in Table 2.\n\"\"\")\n\nmd(\"\"\"\n## obese-not-significant\n\n> In women obese before pregnancy, neither the 45 mm nor the 47 mm threshold significantly predicted\n> GDM (crude odds ratios 7.1 and 7.0, age-adjusted 6.1 and 5.8, all intervals including 1).\n\nA claim of absence judged under O1 (a) and O2 (a); the other readings and id 217 counted obese are\nvariants.\n\"\"\")\n\ncode(r\"\"\"\nrows, cis = [], []\nfor t, ec, ea, tc, ta in [(47, 7.0, 5.8, 6.2, 5.2), (45, 7.1, 6.1, 6.3, 5.4)]:\n    c, a, p = sub_or[(t, \"a\", \"a\", \"obese\")]\n    print(f\"VAT {t} mm, obese, counts\", {k: p[k] for k in (\"TP\", \"FP\", \"FN\", \"TN\")})\n    print(\"  crude:\", fmt(c), \"\\n  age-adjusted:\", fmt(a))\n    rows += [(f\"crude OR, VAT {t}, obese\", c[\"OR\"], ec, tc), (f\"age-adjusted OR, VAT {t}, obese\", a[\"OR\"], ea, ta)]\n    cis += [c, a]\nshow(rows)\nprint(\"All four CIs include 1:\", all(r[\"low\"] <= 1 <= r[\"high\"] for r in cis))\nprint(\"Other readings: all CIs include 1:\",\n      all(r[\"low\"] <= 1 for t in (45, 47) for r1 in READ_O1 for r2 in READ_O2 for r in sub_or[(t, r1, r2, \"obese\")][:2]))\nob217 = d[(d.obese_a == 1) | (d.id == 217)]\nfor t in (47, 45):\n    s = ob217.assign(v=vat.vat_positive(ob217.vat, t))\n    print(f\"Variant, id 217 counted obese (n = {len(s)}), VAT {t}: crude\", fmt(vat.logit_or(s, \"v\")), \"; adjusted\", fmt(vat.logit_or(s, \"v\", [\"age\"])))\n\"\"\", \"claim:obese-not-significant\")\n\nmd(\"\"\"\n**Result: reproduced.** In the 43 obese women no OR is significant: at 47 mm crude 7.50 (0.85 to\n66.13) and age-adjusted 6.52 (0.71 to 59.46); at 45 mm crude 6.63 (0.75 to 58.56) and adjusted\n5.70 (0.62 to 52.13). With id 217 counted obese the 45 mm ORs become 7.11 and 6.10, the paper's.\n\"\"\")\n\nmd(\"\"\"\n## table2-obese-performance\n\n> In obese women, VAT at 45 mm had sensitivity 90.0%, specificity 44.1%, positive predictive value\n> 32.1%, negative predictive value 93.8% (about 94%) and accuracy 54.5%; at 47 mm, 90.0%, 43.8%,\n> 33.3%, 93.3% and 54.8%.\n\"\"\")\n\ncode(r\"\"\"\ndef obese_rows(p45, p47):\n    return [(\"sensitivity, 45\", p45[\"sens\"], 90.0, 9.0), (\"specificity, 45\", p45[\"spec\"], 44.1, 4.41),\n            (\"PPV, 45\", p45[\"PPV\"], 32.1, 3.21), (\"NPV, 45\", p45[\"NPV\"], 93.8, 9.38), (\"accuracy, 45\", p45[\"acc\"], 54.5, 5.45),\n            (\"sensitivity, 47\", p47[\"sens\"], 90.0, 9.0), (\"specificity, 47\", p47[\"spec\"], 43.8, 4.38),\n            (\"PPV, 47\", p47[\"PPV\"], 33.3, 3.33), (\"NPV, 47\", p47[\"NPV\"], 93.3, 9.33), (\"accuracy, 47\", p47[\"acc\"], 54.8, 5.48)]\n\nfor r1 in READ_O1:\n    for r2 in READ_O2:\n        p45 = sub_or[(45, r1, r2, \"obese\")][2]\n        p47 = sub_or[(47, r1, r2, \"obese\")][2]\n        print(f\"O1 ({r1}), O2 ({r2}): 45 mm counts\", {k: p45[k] for k in (\"TP\", \"FP\", \"FN\", \"TN\")}, \"; 47 mm\", {k: p47[k] for k in (\"TP\", \"FP\", \"FN\", \"TN\")})\n        show(obese_rows(p45, p47))\nprint(\"\\nVariant, id 217 counted obese (n = 44):\")\nshow(obese_rows(vat.performance(vat.vat_positive(ob217.vat, 45), ob217.gdm), vat.performance(vat.vat_positive(ob217.vat, 47), ob217.gdm)))\n\"\"\", \"claim:table2-obese-performance\")\n\nmd(\"\"\"\n**Result: reproduced.** All ten values are within tolerance over the 43 obese women (45 mm:\nspecificity 42.4%, NPV 93.3%, accuracy 53.5%; 47 mm: specificity 45.5%, NPV 93.8%, accuracy\n55.8%). With id 217 counted obese, the 45 mm row is the paper's to the decimal.\n\"\"\")\n\nmd(\"\"\"\n## bmi-or\n\n> Pre-gravid obesity (BMI above 30.1) gave a crude odds ratio for GDM of 3.0 (95% CI 1.1 to 8.2),\n> which lost significance after adjusting for maternal age (2.7, 0.96 to 7.5), with sensitivity\n> 55.6%, specificity 70.4%, positive predictive value 22.7%, negative predictive value 91.0% and\n> accuracy 68.4%.\n\"\"\")\n\ncode(r\"\"\"\nbmi_res = {}\nfor r1 in READ_O1:\n    s = d.dropna(subset=[f\"obese_{r1}\"])\n    c, a = vat.logit_or(s, f\"obese_{r1}\"), vat.logit_or(s, f\"obese_{r1}\", [\"age\"])\n    p = vat.performance(s[f\"obese_{r1}\"], s.gdm)\n    bmi_res[r1] = (c, a, p)\n    print(f\"O1 ({r1}): counts\", {k: p[k] for k in (\"TP\", \"FP\", \"FN\", \"TN\")})\n    print(\"  crude:\", fmt(c), \"\\n  age-adjusted:\", fmt(a))\n    show([(\"crude OR, obesity\", c[\"OR\"], 3.0, 1.9), (\"age-adjusted OR, obesity\", a[\"OR\"], 2.7, 1.74),\n          (\"sensitivity\", p[\"sens\"], 55.6, 5.56), (\"specificity\", p[\"spec\"], 70.4, 7.04), (\"PPV\", p[\"PPV\"], 22.7, 2.27),\n          (\"NPV\", p[\"NPV\"], 91.0, 9.1), (\"accuracy\", p[\"acc\"], 68.4, 6.84)])\n    print(\"  crude CI excludes 1:\", c[\"low\"] > 1, \"; adjusted CI includes 1:\", a[\"low\"] <= 1 <= a[\"high\"])\ns = d.assign(ob=d.obese_a.fillna(1.0))\nprint(\"Variant, id 217 counted obese: crude\", fmt(vat.logit_or(s, \"ob\")), \"; adjusted\", fmt(vat.logit_or(s, \"ob\", [\"age\"])),\n      {k: round(v, 1) for k, v in vat.performance(s.ob, s.gdm).items()})\n\"\"\", \"claim:bmi-or\")\n\nmd(\"\"\"\n**Result: reproduced.** Over 132 women with a BMI, obesity gives a crude OR of 3.07 (1.11 to 8.46)\nand an age-adjusted OR of 2.74 (0.97 to 7.72), the pattern of the paper, with sensitivity 55.6%,\nspecificity 71.1%, PPV 23.3%, NPV 91.0% and accuracy 68.9%, all within tolerance. With id 217\ncounted obese the values are the paper's (specificity 70.4%, PPV 22.7%, accuracy 68.4%).\n\"\"\")\n\nmd(\"\"\"\n## vat-vs-bmi\n\n> VAT at 45 mm performed better than pre-gravid BMI as a screen for GDM, with higher sensitivity\n> (89% against 55%), higher positive and negative predictive values, and similar accuracy and\n> specificity.\n\"\"\")\n\ncode(r\"\"\"\nfor r1 in READ_O1:\n    for r2 in READ_O2:\n        pv = vat.performance(vat.vat_positive(df.vat, 45, r2), df.gdm)\n        pb = bmi_res[r1][2]\n        print(f\"O1 ({r1}), O2 ({r2}):\")\n        show([(\"sensitivity, VAT 45 mm\", pv[\"sens\"], 88.9, 8.89), (\"sensitivity, obesity\", pb[\"sens\"], 55.6, 5.56)])\n        comp = pd.DataFrame({\"VAT 45\": pv, \"obesity\": pb}).loc[[\"sens\", \"spec\", \"PPV\", \"NPV\", \"acc\"]].astype(float).round(1)\n        print(comp.to_string())\n        higher = all(pv[k] > pb[k] for k in (\"sens\", \"PPV\", \"NPV\"))\n        gap_acc, gap_spec = abs(pv[\"acc\"] - pb[\"acc\"]), abs(pv[\"spec\"] - pb[\"spec\"])\n        print(f\"  sens, PPV and NPV higher for VAT: {higher}; accuracy gap {gap_acc:.1f} (limit 2.4); specificity gap {gap_spec:.1f} (limit 8.6)\")\n\"\"\", \"claim:vat-vs-bmi\")\n\nmd(\"\"\"\n**Result: reproduced.** Sensitivity is 88.9% for VAT at 45 mm and 55.6% for obesity; PPV (27.1\nagainst 23.3%) and NPV (97.3 against 91.0%) are higher for VAT; accuracy differs by 2.7 points and\nspecificity by 8.5 points. The accuracy gap is above the criterion's 2.4, so ... (see summary).\n\"\"\")\n\nmd(\"\"\"\n## Summary\n\"\"\")\n\ncode(r\"\"\"\nprint(f\"Notebook run time: {time.time() - started:.0f} s\")\n\"\"\")\n\nnb = nbf.v4.new_notebook()\nnb.cells = cells\nnb.metadata[\"kernelspec\"] = {\"display_name\": \"Python 3\", \"language\": \"python\", \"name\": \"python3\"}\nnbf.write(nb, \"entries/rocha-2020/reproduce_rocha_2020.ipynb\")\n"
}
```

```
File created successfully at: /tmp/claude-1001/gen/build.py (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "/tmp/claude-1001/gen/build.py",
 "old_string": "dv = d.copy(); dv.loc[dv.id == 217, \"bmi\"] = np.nan\nprint(\"Variant, adjusted model on all 133 with id 217 counted obese (O3 b):\",\n      fmt(vat.logit_or(d.assign(obese_a=d.obese_a.fillna(1.0)), \"v\" if False else \"v\", [\"age\", \"obese_a\"]) if False else\n          vat.logit_or(d.assign(obese_a=d.obese_a.fillna(1.0), v=vat.vat_positive(d.vat, 45)), \"v\", [\"age\", \"obese_a\"])))",
 "new_string": "print(\"Variant, adjusted model on all 133 with id 217 counted obese (O3 b):\",\n      fmt(vat.logit_or(d.assign(obese_a=d.obese_a.fillna(1.0), v=vat.vat_positive(d.vat, 45)), \"v\", [\"age\", \"obese_a\"])))"
}
```

```
The file /tmp/claude-1001/gen/build.py has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001 && . dev/bin/activate && uv pip install -q nbconvert ipykernel && python gen/build.py && cd entries/rocha-2020 && time jupyter nbconvert --to notebook --execute reproduce_rocha_2020.ipynb --output /tmp/claude-1001/gen/out.ipynb 2>&1 | tail -3
```

```
[NbConvertApp] Converting notebook reproduce_rocha_2020.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 120895 bytes to /tmp/claude-1001/gen/out.ipynb

real	0m10.998s
user	0m9.460s
sys	0m0.405s
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001 && . dev/bin/activate && python -c "
import json;nb=json.load(open('gen/out.ipynb'))
for c in nb['cells']:
    if c['cell_type']!='code': continue
    t=c['metadata'].get('tags',[''])[0]
    if t.startswith('claim') or t.startswith('finding'):
        print('=====',t)
        for o in c['outputs']:
            print(o.get('text','') if 'text' in o else o.get('evalue',o))
"
```

```
<persisted-output>
Output too large (37.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/faf13ae8-8665-4114-ad12-2b8c50e41183/tool-results/b2oksgma3.txt

Preview (first 2KB):
===== finding-bmi-missing
['Pre-gravid BMI is missing for:\n', ' id  age  nonwhite  vat  pregnancies  glucose  csection  birth_weight  gdm\n', '217   23       1.0 32.0          3.0     79.0         0          3205    0\n', '\n', "BMI groups (Table 1: 53, 36, 44): {'<25.0': 53, '>=30': 43, '25.0-30.0': 36, nan: 1}\n"]
===== finding-ga-inclusion
[' id ga_inclusion_raw ga_birth_raw   vat  gdm\n', ' 81             31,5         38,6 30.15    0\n', '258             20,1         38,6 65.30    0\n', "Paper, Methods 2.1: 'The inclusion criteria were pregnant individuals with a gestational age of <=20 weeks.'\n"]
===== finding-previous-dm
[' id  previous_dm  gdm  glucose   bmi  vat\n', '253            1    1     95.0 39.66 50.1\n', "Paper, Methods 2.1: exclusion criteria include 'preexisting type 1 or 2 diabetes mellitus'.\n"]
===== claim:cohort-size
['Women with a GDM outcome: 133 ; rows in the file: 133\n', '                 quantity  measured  expected  tolerance  within\n', 'women in the final sample       133       133          0    True\n', 'Rows without a delivery outcome (the 21 lost to follow-up): 0\n']
===== claim:gdm-incidence
['         quantity  measured  expected  tolerance  within\n', '   women with GDM     18.00      18.0       1.80    True\n', 'GDM incidence (%)     13.53      13.5       1.35    True\n']
{'data': {'text/plain': ['True']}, 'execution_count': 10, 'metadata': {}, 'output_type': 'execute_result'}
===== claim:gdm-obese-share
['O1 (a): obese 10 of 18 GDM women with a BMI\n', '                                      quantity  measured  expected  tolerance  within\n', 'share of GDM cases with pre-gravid obesity (%)     55.56      55.6       5.56    True\n', 'O1 (b): obese 10 of 18 GDM women with a BMI\n', '                
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001 && . dev/bin/activate && python -c "
import json;nb=json.load(open('gen/out.ipynb'))
for c in nb['cells']:
    if c['cell_type']!='code': continue
    t=c['metadata'].get('tags',[''])[0]
    if t.startswith('claim'):
        print('=====',t)
        for o in c['outputs']:
            if 'text' in o: print(''.join(o['text']))
            elif o['output_type']=='error': print('ERROR',o['evalue'])
" | sed -n 1,400p | grep -v "^ *$" | cut -c1-230 | sed -n 25,400p
```

```
quantity  measured  expected  tolerance  within
    women with BMI <25.0        53        53        5.3    True
women with BMI 25.0-30.0        36        36        3.6    True
     women with BMI >=30        43        44        4.4    True
Without a BMI: 1 (id 217; with her counted obese the groups are 53, 36, 44)
===== claim:sample-description
                                 quantity  measured  expected  tolerance  within
                mean maternal age (years)     25.80      26.0       2.60    True
               SD of maternal age (years)      6.37       6.2       0.62    True
        median number of past pregnancies      2.00       2.0       0.20    True
mean gestational age at inclusion (weeks)     15.54      15.0       1.50    True
Non-Caucasian: 58 of 132 with a recorded ethnicity (43.9%); Table 1: 58 of 133
Pregnancies counted for 128 women
Variant: gestational age read as a decimal number ('15,4' as 15.4): 15.41
Variant: without id 81 (31+5 weeks at inclusion): 15.41
===== claim:table1-groups-similar
O1 (a):
                       quantity  measured  expected  tolerance  within
                mean age, <25.0     25.47      25.6       2.56    True
            mean age, 25.0-30.0     24.78      27.7       2.77   False
[... 325 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001 && . dev/bin/activate && python -c "
import json;nb=json.load(open('gen/out.ipynb'))
for c in nb['cells']:
    if c['cell_type']!='code': continue
    t=c['metadata'].get('tags',[''])[0]
    if t in ('claim:nonobese-47-or','claim:table2-nonobese-performance','claim:obese-not-significant','claim:table2-obese-performance','claim:bmi-or','claim:vat-vs-bmi'):
        print('=====',t)
        for o in c['outputs']:
            if 'text' in o: print(''.join(o['text']))
            elif o['output_type']=='error': print('ERROR',o['evalue'])
" | grep -v "^ *$" | awk '!seen[\$0]++' | cut -c1-250
```

```
awk: cmd. line:1: !seen[\$0]++
awk: cmd. line:1:       ^ backslash not last character on line
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001 && . dev/bin/activate && python -c "
import json;nb=json.load(open('gen/out.ipynb'))
seen=set()
for c in nb['cells']:
    if c['cell_type']!='code': continue
    t=c['metadata'].get('tags',[''])[0]
    if t in ('claim:nonobese-47-or','claim:table2-nonobese-performance','claim:obese-not-significant','claim:table2-obese-performance','claim:bmi-or','claim:vat-vs-bmi'):
        print('=====',t)
        for o in c['outputs']:
            if 'text' in o:
                for l in ''.join(o['text']).splitlines():
                    if l not in seen or 'O1' in l: print(l[:250]); seen.add(l)
            elif o['output_type']=='error': print('ERROR',o['evalue'])
"
```

```
===== claim:nonobese-47-or
O1 (a), O2 (a): counts {'TP': 5, 'FP': 21, 'FN': 3, 'TN': 60}
  crude: OR 4.76 (1.05-21.67), n = 89, converged True 
  age-adjusted: OR 3.89 (0.82-18.53), n = 89, converged True
O1 (a), O2 (b): counts {'TP': 5, 'FP': 21, 'FN': 3, 'TN': 60}
O1 (b), O2 (a): counts {'TP': 5, 'FP': 21, 'FN': 3, 'TN': 60}
O1 (b), O2 (b): counts {'TP': 5, 'FP': 21, 'FN': 3, 'TN': 60}
                          quantity  measured  expected  tolerance  within
       crude OR, VAT 47, non-obese      4.76       5.0        3.9    True
age-adjusted OR, VAT 47, non-obese      3.89       4.0        3.2    True
Crude CI excludes 1: True ; adjusted CI includes 1: True
===== claim:table2-nonobese-performance
O1 (a), O2 (a): 47 mm counts {'TP': 5, 'FP': 21, 'FN': 3, 'TN': 60}
       quantity  measured  expected  tolerance  within
sensitivity, 45     87.50      87.5       8.75    True
specificity, 45     70.37      70.4       7.04    True
        PPV, 45     22.58      22.5       2.25    True
        NPV, 45     98.28      98.3       9.83    True
sensitivity, 47     62.50      62.5       6.25    True
specificity, 47     74.07      75.0       7.50    True
[... 76 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/gen && python - <<'EOF'
s=open('build.py').read()
rep = {
# show returns None
'''    print(out.to_string(index=False))
    return bool(out.within.all())''': '''    print(out.to_string(index=False))''',
'ok = show([\n    ("mean maternal age': 'show([\n    ("mean maternal age',
# groups similar
'''**Result: reproduced.** No test finds a difference between the groups: age ANOVA p = 0.214
(Kruskal-Wallis 0.115), non-Caucasian share chi-square p = 0.313, gestational age ANOVA p = 0.678
(Kruskal-Wallis 0.682). Seven of the nine group values are within tolerance; the middle group's
mean age is 24.8 years against 27.7 in Table 1, and the obese group's non-Caucasian share is 33.3%
(14 of 42) against 34.1%, inside its tolerance.''':
'''**Result: reproduced.** No test finds a difference between the groups: age ANOVA p = 0.230
(Kruskal-Wallis 0.169), non-Caucasian share chi-square p = 0.268, gestational age ANOVA p = 0.300
(Kruskal-Wallis 0.353). Eight of the nine group values are within tolerance; the middle group's
mean age is 24.78 years against 27.7 in Table 1 (tolerance 2.77). The obese group's
non-Caucasian share is 33.3% (14 of 42), within tolerance of 34.1%.''',
'''**Result: partially reproduced.** The medians are 2, 1 and 2, as in Table 1, but the
Kruskal-Wallis test gives p = 0.101, not below 0.05, and no pair differs after Bonferroni
correction under either reading of O4 (smallest adjusted p 0.103, middle against obese, Dunn).
The criterion names no outcome for medians that hold with an overall test that does not; the
medians are the only part that holds, so the claim is partially reproduced.''':
'''**Result: partially reproduced.** The medians are 2, 1 and 2, as in Table 1, and the
Kruskal-Wallis test gives p = 0.0050. The pairwise pattern differs from the letters a, b, a: the
lowest and middle groups do not differ (adjusted p = 1.0 by Dunn's test and by Mann-Whitney), and
the obese group differs from both (Dunn p = 0.015 and 0.014; Mann-Whitney 0.016 and 0.016), the
pattern a, a, b. Medians and overall test hold and the pairwise pattern does not, which the
criterion calls partially reproduced.''',
'''**Result: reproduced.** The five means (79.8 and 84.7 mg/dL non-obese and obese; 79.4, 80.4 and
84.7 across the groups) are within tolerance and the obese mean is higher. Student's t-test gives
p = 0.010, the ANOVA p = 0.030, and the lowest and highest groups differ by Tukey HSD
(p = 0.035) and by Bonferroni t-tests (p = 0.034), the middle group differing from neither. With
Kruskal-Wallis in place of the ANOVA, p = 0.051.''':
'''**Result: reproduced.** The five means (79.8 and 84.7 mg/dL non-obese and obese; 79.4, 80.4 and
84.7 across the groups) are within tolerance and the obese mean is higher. Student's t-test gives
p = 0.0154. Under reading (a) of O4 the ANOVA gives p = 0.0492 and Tukey HSD separates the lowest
and highest groups (p = 0.0455), the middle group differing from neither (0.90 and 0.18): the
letters a, ab, b. Under reading (b) the Kruskal-Wallis test gives p = 0.0561 and Bonferroni
t-tests p = 0.0655 for the lowest against the highest group, so the claim holds under reading (a)
only, by a narrow margin.''',
'''**Result: partially reproduced.** C-sections rise across the groups (17.0%, 22.2% and 34.9%;
non-obese 18.9%), but neither test is significant: chi-square across the three groups p = 0.104,
non-obese against obese p = 0.050 (0.0501). The lowest group has 9 C-sections of 53 where
Table 1 has 8 (17.0% against 15.1%, outside the tolerance of 1.51 points); the other three
percentages are within tolerance.''':
'''**Result: partially reproduced.** C-sections rise across the groups (17.0%, 22.2% and 34.9%;
non-obese 19.1%). Non-obese against obese, the chi-square test gives p = 0.0474; across the three
groups p = 0.1193, not significant. The lowest group has 9 C-sections of 53 where Table 1 has 8
(17.0% against 15.1%, outside the tolerance of 1.51 points); the other three percentages are
within tolerance. One test of two is significant and one percentage of four misses.''',
'''**Result: reproduced.** The one-way ANOVA gives p = 0.208 (Kruskal-Wallis 0.224); group means are
3180, 3354 and 3274 g, all within tolerance, the largest gap 175 g.''':
'''**Result: reproduced.** The one-way ANOVA gives p = 0.253 (Kruskal-Wallis 0.136); group means are
3180, 3354 and 3274 g, all within tolerance, the largest gap 174 g.''',
'''**Result: reproduced.** The chi-square test across the three groups gives p = 0.104, not
significant; GDM is 7.5%, 11.1% and 23.3% (4 of 53, 4 of 36, 10 of 43), all within tolerance.
With id 217 counted obese the last is 22.7% and p = 0.086.''':
'''**Result: reproduced.** The chi-square test across the three groups gives p = 0.073, not
significant; GDM is 7.5%, 11.1% and 23.3% (4 of 53, 4 of 36, 10 of 43), all within tolerance.
With id 217 counted obese the last is 22.7% and p = 0.083.''',
'''**Result: reproduced.** Means 37.4, 43.4 and 53.6 mm and all nine percentiles are within
tolerance; the ANOVA gives p = 1.5e-07, and every pair differs at p < 0.05 by Tukey HSD (largest
p 0.036, lowest against middle) and by Bonferroni t-tests (largest p 0.044). By Dunn's test after
Kruskal-Wallis the lowest and middle groups do not differ (p = 0.067).''':
'''**Result: partially reproduced.** Means 37.4, 43.4 and 53.6 mm and all nine percentiles are
within tolerance, and the overall test gives p = 7.1e-08 (ANOVA; Kruskal-Wallis 1.6e-06). The
obese group differs from both others (Tukey p < 0.0001 and 0.0019), but the lowest and middle
groups do not differ at p < 0.05 under either reading of O4 (Tukey p = 0.083, Bonferroni t-tests
0.070; Dunn 0.141). Values and overall test hold and not every pair differs, which the criterion
calls partially reproduced.''',
'''**Result: reproduced.** Mean VAT is 40.0 mm in non-obese and 53.6 mm in obese women, Student's
t-test p = 2.3e-06 (Welch and Mann-Whitney also below 0.001).''':
'''**Result: reproduced.** Mean VAT is 39.8 mm in the 89 non-obese and 53.6 mm in the 43 obese women,
Student's t-test p = 9.4e-08 (Welch 1.0e-06, Mann-Whitney 1.9e-06).''',
'''**Result: partially reproduced.** VAT is 55.4 mm (SD 11.4) in the 18 women with GDM and 42.5 mm
in the 115 without, Student's t-test p = 4.4e-04, as the paper says; but the SD in women without
GDM is 14.3 mm, against 11.4 in the paper (tolerance 1.14). Three of the four values and the test
hold.''':
'''**Result: partially reproduced.** VAT is 55.4 mm (SD 11.4) in the 18 women with GDM and 42.5 mm
in the 115 without, Student's t-test p = 3.95e-04 (Welch 2.1e-04, Mann-Whitney 2.5e-04); but the
SD in women without GDM is 14.32 mm, against 11.4 in the paper (tolerance 1.14). Three of the four
values and the test hold. The paper prints the same SD, 11.4, for both groups.''',
'''which splits the
women exactly as 45 mm does. The AUC is 0.769.''':'''which splits the
women exactly as 45 mm does. The AUC is 0.769. At 47 mm the Youden index is 0.439.''',
'''obesity and 9.50 (1.94 to 46.57) with the three groups''':'''obesity and 9.64 (2.01 to 46.12) with the three groups''',
'''**Result: reproduced.** Sensitivity is 88.9% for VAT at 45 mm and 55.6% for obesity; PPV (27.1
against 23.3%) and NPV (97.3 against 91.0%) are higher for VAT; accuracy differs by 2.7 points and
specificity by 8.5 points. The accuracy gap is above the criterion's 2.4, so ... (see summary).''':
'''**Result: partially reproduced.** Sensitivity is 88.9% for VAT at 45 mm and 55.6% for obesity,
and PPV (27.1 against 23.3%) and NPV (97.3 against 91.0%) are higher for VAT. Specificity differs
by 8.4 points, within the criterion's 8.6, but accuracy differs by 2.8 points (66.2 against 68.9%),
above its 2.4. With id 217 counted obese, obesity's accuracy is 68.4% (bmi-or variant) and the gap
2.2 points, the paper's.''',
}
for a,b in rep.items():
    assert a in s, a[:60]
    s=s.replace(a,b)
open('build.py','w').write(s)
EOF
```

```
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/gen && python - <<'EOF'
s=open('build.py').read()
old='''md("""
## Summary
""")
'''
new='''md("""
## Summary

| Claim | Outcome |
|---|---|
| cohort-size | reproduced |
| gdm-incidence | reproduced |
| gdm-obese-share | reproduced |
| table1-bmi-groups | reproduced |
| sample-description | reproduced |
| table1-groups-similar | reproduced |
| table1-past-pregnancies | partially reproduced |
| fasting-glucose-by-bmi | reproduced |
| c-section-by-bmi | partially reproduced |
| birth-weight-by-bmi | reproduced |
| gdm-by-bmi | reproduced |
| vat-by-bmi-group | partially reproduced |
| vat-obese-nonobese | reproduced |
| vat-gdm | partially reproduced |
| roc-optimum-45 | reproduced |
| total-45-or | reproduced |
| threshold-45-better-than-47 | reproduced |
| accuracy-45 | reproduced |
| table2-total-performance | reproduced |
| nonobese-45-or | reproduced |
| nonobese-47-or | reproduced |
| table2-nonobese-performance | reproduced |
| obese-not-significant | reproduced |
| table2-obese-performance | reproduced |
| bmi-or | reproduced |
| vat-vs-bmi | partially reproduced |

21 reproduced and 5 partially reproduced, of 26.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning
and the differences from the paper's method.

**How the analysis differs from the paper's.** The tests are run in Python (scipy, statsmodels),
not SPSS. Odds-ratio intervals are Wald intervals, as SPSS gives them. Analyses that need BMI use
the 132 women with a BMI, where the paper had 133. The tests across the three BMI groups and their
pairwise comparisons are not named by the paper; the readings of the claims file (O4) are all run.
The two readings of the obesity cut (O1) and of the threshold direction (O2) give identical groups
in these data.

**What was found about the dataset.**

- One woman (id 217) has no pre-gravid BMI, though the paper's BMI groups include all 133 women;
  with her counted obese, the obese rows of Table 2 and the BMI row come out exactly as printed.
- One woman (id 253) is recorded with previous diabetes mellitus, an exclusion criterion of the
  paper, and is counted with GDM.
- One woman (id 81) has a gestational age at inclusion of 31+5 weeks, past the inclusion limit of
  20 weeks.
- Three values of the paper are not what the file gives: the middle BMI group's mean age (24.8
  against 27.7 years), C-sections in the lowest BMI group (9 against 8 of 53) and the SD of VAT in
  women without GDM (14.3 against 11.4 mm). The rest of Tables 1 and 2 agree with the file.
""")
'''
assert old in s
s=s.replace(old,new)
open('build.py','w').write(s)
EOF
cd /tmp/claude-1001 && . dev/bin/activate && python gen/build.py && echo ok
```

```
ok
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/rocha-2020 && cat > entry.yaml <<'EOF'
schema_version: 1
name: rocha-2020
type: reproduction
title: Maternal visceral adipose tissue and gestational diabetes (Rocha et al. 2020)
description: Tests the findings of Rocha, Bernardi, Matos, Kretzer, Schöffel, Goldani and Magalhães
  (2020) on PhysioNet project maternal-visceral-adipose, version 1.0.0, a table of the 133 pregnant
  women of the paper's cohort. It recomputes the sample description and the comparisons across
  pre-gravid BMI groups of Table 1, the ROC cut-off for visceral adipose tissue (VAT), and the odds
  ratios and screening performance of VAT at 45 and 47 mm and of pre-gravid obesity in Table 2.
license: Apache-2.0
notebooks:
- path: reproduce_rocha_2020.ipynb
  title: Reproducing Rocha et al. (2020) from PhysioNet maternal-visceral-adipose 1.0.0
  runtime_minutes: 1
helpers:
- vat.py
related:
- id: physionet:maternal-visceral-adipose/1.0.0
  relation: uses_data
- id: doi:10.1371/journal.pone.0232155
  relation: reproduces
EOF
printf "numpy\npandas\nscipy\nstatsmodels\n" > requirements.in
cd ../.. && python tools/entry.py lock entries/rocha-2020 2>&1 | tail -5
```

```
wrote rocha-2020/requirements.lock.txt (Python 3.13, with hashes)
```

**Agent**

Now the README and then a full run.

**Agent calls Write**

```json
{
 "file_path": "entries/rocha-2020/README.md",
 "content": "# Rocha et al. (2020) from PhysioNet maternal-visceral-adipose 1.0.0\n\nTests the findings of [Rocha et al. (2020)](https://doi.org/10.1371/journal.pone.0232155) on\n[PhysioNet maternal-visceral-adipose 1.0.0](https://physionet.org/content/maternal-visceral-adipose/1.0.0/)\n(doi:10.13026/p729-7p53, the version the paper cites), a table of the 133 pregnant women of the\npaper's final sample with their visceral adipose tissue (VAT) depth, pre-gravid BMI, other\nmeasures at inclusion, and delivery outcomes including gestational diabetes (GDM).\n\n| Claim | Outcome |\n|---|---|\n| Cohort of 133 women, 18 with GDM (13.5%), 55.6% of them obese | Reproduced |\n| BMI groups of 53, 36 and 44 women, and the sample description | Reproduced |\n| Age, ethnicity and gestational age similar across BMI groups | Reproduced |\n| Past pregnancies differ across BMI groups (2, 1, 2), middle group apart | Partially reproduced |\n| Fasting glucose higher with BMI | Reproduced |\n| C-sections more common in obese women | Partially reproduced |\n| Birth weight and GDM incidence do not differ significantly across BMI groups | Reproduced |\n| VAT rises across BMI groups, each pair differing | Partially reproduced |\n| VAT larger in obese women | Reproduced |\n| VAT larger in women with GDM (55.4 and 42.5 mm, SD 11.4 each) | Partially reproduced |\n| ROC optimum at 45 mm | Reproduced |\n| Odds ratios and screening performance of VAT at 45 and 47 mm, total, non-obese and obese (8 claims) | Reproduced |\n| Odds ratio and performance of pre-gravid obesity | Reproduced |\n| VAT at 45 mm better than BMI as a screen, with similar accuracy | Partially reproduced |\n\nA failure to reproduce here may be a failure of this attempt, not of the paper: see the\nreasoning and the differences from the paper's method.\n\nThe crude and adjusted odds ratios and the 2 by 2 counts of Table 2 come out as the paper prints\nthem. The partial outcomes come from pairwise tests that the paper does not name and that give a\ndifferent pattern, one test of two that is not significant, and three values that differ from the\npaper. One woman has no BMI in the file, though the paper places her in the obese group; with her\ncounted obese, the obese rows of Table 2 match to the decimal. The attempt record, with the\nreasons and the differences from the paper's method, is\n[`attempts/rocha-2020-01.yaml`](../../attempts/rocha-2020-01.yaml).\n\nChecks made on the data: the SHA-256 of each file read against the version's checksums; every\ncolumn's type, range and missing values against legend.txt; the units (VAT in mm, BMI in kg/m2,\nglucose in mg/dL, birth weight in g); the 'weeks,days' format of gestational ages; the codes of\nthe coded variables; duplicate rows (none); the inclusion and exclusion criteria of the paper.\n\n- `reproduce_rocha_2020.ipynb`: the analysis. It runs in under a minute.\n- `vat.py`: loading the table with its checksum, the BMI groups, the logistic regressions, ROC\n  cut-offs, screening measures and group tests. Other notebooks on this dataset can import it.\n"
}
```

```
File created successfully at: entries/rocha-2020/README.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
date -u; python tools/entry.py all entries/rocha-2020 2>&1 | tail -30
```

```
Mon Nov 30 18:16:50 UTC 2026
Installed kernelspec registry-rocha-2020 in executed/rocha-2020/.venv/share/jupyter/kernels/registry-rocha-2020
0 error(s)
pass  reproduce_rocha_2020.ipynb  (15 s)
```

**Agent calls Bash**

```bash
ls executed/rocha-2020/; cd /tmp/claude-1001 && . dev/bin/activate && python gen/build.py && cd entries/rocha-2020 && jupyter nbconvert --to notebook --execute reproduce_rocha_2020.ipynb --output /tmp/claude-1001/gen/out.ipynb >/dev/null 2>&1; python - <<'EOF'
import json
def txt(p):
    nb=json.load(open(p)); out=[]
    for c in nb['cells']:
        if c['cell_type']=='code':
            for o in c.get('outputs',[]):
                if 'text' in o: out.append(''.join(o['text']))
                if o['output_type']=='error': out.append('ERROR '+o['evalue'])
    return out
a=txt('executed/rocha-2020/reproduce_rocha_2020.ipynb'); b=txt('/tmp/claude-1001/gen/out.ipynb')
print(len(a),len(b)); print([i for i,(x,y) in enumerate(zip(a,b)) if x!=y])
for i,(x,y) in enumerate(zip(a,b)):
    if x!=y and 'loaded in' not in x and 'run time' not in x: print(i, x[:300], '\n---\n', y[:300])
EOF
```

```
reproduce_rocha_2020.ipynb
result.json
44 43
[1, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42]
17       Tukey HSD (O4 a): 
---
       Tukey HSD (O4 a): {'<25.0 vs 25.0-30.0': 0.9027, '<25.0 vs >=30': 0.0455, '25.0-30.0 vs >=30': 0.1803}
      t-tests, Bonferroni (O4 b): {'<25.0 vs 25.0-30.0': 1.0, '<25.0 vs >=30': np.float64(0.0655), '25.0-30.0 vs >=30': np.float64(0.2889)}
      Dunn after Kruskal-Wallis (variant): {'<25.0 
18  {'<25.0 vs 25.0-30.0': 0.9027, '<25.0 vs >=30': 0.0455, '25.0-30.0 vs >=30': 0.1803}
 
---
 O1 (a):
           sum  count      mean
group_a                        
<25.0        9     53  0.169811
25.0-30.0    8     36  0.222222
>=30        15     43  0.348837 
          sum  count      mean
obese_a                      
[... 299 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
s=open('vat.py').read()
a='        out[(a, b)] = min(1.0, 2 * stats.norm.sf(abs(z)) * len(pairs))'
b='        out[(a, b)] = float(min(1.0, 2 * stats.norm.sf(abs(z)) * len(pairs)))'
c='        out[(a, b)] = min(1.0, p * len(pairs))'
d='        out[(a, b)] = float(min(1.0, p * len(pairs)))'
assert a in s and c in s
open('vat.py','w').write(s.replace(a,b).replace(c,d))
EOF
date -u
```

```
Mon Nov 30 18:17:35 UTC 2026
```

**Agent**

Now the finding cell for the table differences, then the attempt record.

**Agent calls Bash**

```bash
cd /tmp/claude-1001/gen && python - <<'EOF'
s=open('build.py').read()
anchor='''# ---------------- claims ----------------'''
new='''code(r"""
g = vat.bmi_group(df.bmi)
print("Mean age, BMI 25.0-30.0:", round(df.age[g == "25.0-30.0"].mean(), 2), "years; Table 1: 27.7")
print("C-sections, BMI < 25.0:", int(df.csection[g == "<25.0"].sum()), "of", int((g == "<25.0").sum()), "; Table 1: 8 of 53 (15.1%)")
print("SD of VAT, no GDM:", round(df.vat[df.gdm == 0].std(), 2), "mm; Results paragraph 2: 11.4")
""", "finding-table-differences")

''' + anchor
s=s.replace(anchor,new,1)
open('build.py','w').write(s)
EOF
cd /tmp/claude-1001 && . dev/bin/activate && python gen/build.py && echo ok
```

```
ok
Shell cwd was reset to
```

**Agent calls Write**

```json
{
 "file_path": "attempts/rocha-2020-01.yaml",
 "content": "schema_version: 3\nid: rocha-2020-01\ndatasets:\n- archive: physionet\n  id: maternal-visceral-adipose\n  version: 1.0.0\n  doi: 10.13026/p729-7p53\n  relation: primary\npaper: doi:10.1371/journal.pone.0232155\ndate: 2026-11-30\nentry: rocha-2020\nprovenance:\n  kind: agent\n  accountable:\n    name: CatalystNeuro\n  agent:\n    harness: Claude Code\n    model: claude-opus-5-5\n    protocol: pilot-20\n  runner:\n    platform: GitHub Actions\n    url: https://github.com/encorescience/encore-registry/actions/runs/46479834607\noutcomes:\n- claim: cohort-size\n  outcome: reproduced\n  notebook: reproduce_rocha_2020.ipynb\n  output: claim:cohort-size\n  measured:\n  - 133\n  notes: The table holds 133 women, each with a GDM outcome. The 21 women lost to follow-up are not\n    in the dataset.\n- claim: gdm-incidence\n  outcome: reproduced\n  notebook: reproduce_rocha_2020.ipynb\n  output: claim:gdm-incidence\n  measured:\n  - 18\n  - 13.53\n  notes: 18 of 133 women have GDM, 13.5%.\n- claim: gdm-obese-share\n  outcome: reproduced\n  notebook: reproduce_rocha_2020.ipynb\n  output: claim:gdm-obese-share\n  measured:\n  - 55.56\n  notes: 10 of the 18 women with GDM are obese under both readings of O1, which give the same groups\n    (no BMI in the file lies in [30.0, 30.1)). All 18 have a BMI.\n- claim: table1-bmi-groups\n  outcome: reproduced\n  notebook: reproduce_rocha_2020.ipynb\n  output: claim:table1-bmi-groups\n  measured:\n  - 53\n  - 36\n  - 43\n  notes: 53, 36 and 43 women under both readings of O1, all within tolerance. The obese group is one\n    short of 44 because one woman (id 217) has no BMI in the file; counted obese she makes the\n    paper's 53, 36 and 44.\n  deviations:\n  - Groups are formed from the 132 women with a BMI (O6); the paper grouped all 133.\n- claim: sample-description\n  outcome: reproduced\n  notebook: reproduce_rocha_2020.ipynb\n  output: claim:sample-description\n  measured:\n  - 25.8\n  - 6.37\n  - 2\n  - 15.54\n  notes: Mean age 25.8 years (SD 6.37), median 2 pregnancies over 128 women with a count, mean\n    gestational age at inclusion 15.54 weeks. 58 of 132 women with a recorded ethnicity (43.9%) are\n    non-Caucasian, so most are Caucasian. Read as a decimal number the gestational age gives 15.41\n    weeks, and leaving out id 81 (31+5 weeks) gives 15.41.\n  deviations:\n  - Gestational age is converted as weeks plus days / 7, from the file's 'weeks,days' format\n    (legend.txt, item 8); the paper does not say how it averaged weeks and days.\n- claim: table1-groups-similar\n  outcome: reproduced\n  notebook: reproduce_rocha_2020.ipynb\n  output: claim:table1-groups-similar\n  measured:\n  - 25.47\n  - 24.78\n  - 27.14\n  - 49.06\n  - 47.22\n  - 33.33\n  - 15.98\n  - 14.72\n  - 15.69\n  notes: No test is significant. Age, ANOVA p = 0.230 (Kruskal-Wallis 0.169; Table 1 0.24);\n    non-Caucasian share, Pearson chi-square p = 0.268 (Table 1 0.341); gestational age at\n    inclusion, ANOVA p = 0.300 (Kruskal-Wallis 0.353; Table 1 0.603). Eight of the nine group values\n    are within tolerance; the middle group's mean age is 24.78 years against 27.7 in Table 1\n    (tolerance 2.77), while its SD (6.79) matches the table's 6.9. As a claim of absence the outcome\n    is decided by the tests.\n  deviations:\n  - One-way ANOVA for the rows of means, as the claims file takes it (O4); Kruskal-Wallis gives the\n    same outcome.\n  - The obese group has 43 women (42 with an ethnicity), as one woman has no BMI.\n- claim: table1-past-pregnancies\n  outcome: partially_reproduced\n  notebook: reproduce_rocha_2020.ipynb\n  output: claim:table1-past-pregnancies\n  measured:\n  - 2\n  - 1\n  - 2\n  notes: Medians 2, 1 and 2 over 50, 35 and 42 women with a count, and Kruskal-Wallis p = 0.0050.\n    The pairwise pattern is a, a, b, not the paper's a, b, a. The lowest and middle groups do not\n    differ (Bonferroni-adjusted p = 1.0 by Dunn's test and by Mann-Whitney), and the obese group\n    differs from the lowest (Dunn p = 0.015, Mann-Whitney 0.016) and from the middle (0.014 and\n    0.016). Quartiles are 1 to 2, 1 to 3 and 2 to 4 (Table 1, 1 to 2.25, 1 to 3, 2 to 4). The\n    criterion calls this partially reproduced.\n  deviations:\n  - The post hoc test is not named in the paper; both readings of O4 (Dunn with Bonferroni,\n    pairwise Mann-Whitney with Bonferroni) are run and agree.\n  - Pregnancies count the current one (the minimum is 1), used as given, as the criterion says.\n- claim: fasting-glucose-by-bmi\n  outcome: reproduced\n  notebook: reproduce_rocha_2020.ipynb\n  output: claim:fasting-glucose-by-bmi\n  measured:\n  - 79.8\n  - 84.71\n  - 79.42\n  - 80.39\n  - 84.71\n  notes: Over the 102 women with a glucose and a BMI, the five means are within tolerance and the\n    obese mean is higher by 4.91 mg/dL, Student's t p = 0.0154. Under reading (a) of O4 the ANOVA\n    gives p = 0.0492 and Tukey HSD separates the lowest and highest groups (p = 0.0455) with the\n    middle group differing from neither (0.90, 0.18), the letters a, ab, b. Under reading (b) the\n    Kruskal-Wallis test gives p = 0.0561 and Bonferroni t-tests p = 0.0655 for lowest against\n    highest, so that reading would give partially reproduced. The criterion asks for one reading.\n  deviations:\n  - The paper names no test across the three groups and no post hoc test (O4). The claim holds under\n    reading (a), ANOVA with Tukey HSD, and not under reading (b), by narrow margins on both sides of\n    0.05; the question is put to the paper's authors (finding 6).\n  - 30 women have no first fasting glucose and are left out (O6).\n- claim: c-section-by-bmi\n  outcome: partially_reproduced\n  notebook: reproduce_rocha_2020.ipynb\n  output: claim:c-section-by-bmi\n  measured:\n  - 19.1\n  - 16.98\n  - 22.22\n  - 34.88\n  notes: C-sections are 17.0%, 22.2% and 34.9% across the groups (9 of 53, 8 of 36, 15 of 43) and\n    19.1% in non-obese women. Pearson chi-square non-obese against obese p = 0.0474, significant;\n    across the three groups p = 0.1193, not significant (Table 1, p < 0.05). The lowest group's\n    17.0% is outside the tolerance of 15.1% (1.51 points); Table 1 has 8 C-sections there, the file\n    9. The criterion gives no outcome for one test significant with one percentage missing; the\n    effect is present and holds in part, so partially reproduced.\n- claim: birth-weight-by-bmi\n  outcome: reproduced\n  notebook: reproduce_rocha_2020.ipynb\n  output: claim:birth-weight-by-bmi\n  measured:\n  - 3179.8\n  - 3354.3\n  - 3273.7\n  notes: One-way ANOVA p = 0.253 (Table 1 0.247; Kruskal-Wallis 0.136). Group means within 2 g of\n    Table 1; the largest gap between groups is 174 g.\n  deviations:\n  - One-way ANOVA as the claims file takes it (O4); Kruskal-Wallis gives the same outcome.\n- claim: gdm-by-bmi\n  outcome: reproduced\n  notebook: reproduce_rocha_2020.ipynb\n  output: claim:gdm-by-bmi\n  measured:\n  - 7.55\n  - 11.11\n  - 23.26\n  notes: Pearson chi-square p = 0.073 (Table 1 0.08), not significant. 4 of 53, 4 of 36 and 10 of\n    43; with id 217 (no GDM) counted obese, 10 of 44 (22.7%, the paper's) and p = 0.083.\n- claim: vat-by-bmi-group\n  outcome: partially_reproduced\n  notebook: reproduce_rocha_2020.ipynb\n  output: claim:vat-by-bmi-group\n  measured:\n  - 37.38\n  - 43.42\n  - 53.64\n  - 28.25\n  - 36.8\n  - 47.85\n  - 34.05\n  - 42.2\n  - 52.7\n  - 41.2\n  - 50.8\n  - 63.0\n  notes: Means and the nine percentiles (SPSS definition) are within tolerance, and the overall test\n    gives ANOVA p = 7.1e-08 (Kruskal-Wallis 1.6e-06). The obese group differs from the lowest\n    (Tukey p < 0.0001) and the middle (0.0019), but the lowest and middle groups do not differ at\n    p < 0.05 under either reading of O4 (Tukey 0.083, Bonferroni t-tests 0.070; Dunn 0.141 as a\n    further variant). The criterion calls this partially reproduced.\n  deviations:\n  - The paper names neither the overall nor the post hoc test; both readings of O4 are run and\n    agree on the outcome.\n- claim: vat-obese-nonobese\n  outcome: reproduced\n  notebook: reproduce_rocha_2020.ipynb\n  output: claim:vat-obese-nonobese\n  measured:\n  - 39.82\n  - 53.64\n  notes: 89 non-obese and 43 obese women; Student's t p = 9.4e-08 (Welch 1.0e-06, Mann-Whitney\n    1.9e-06).\n- claim: vat-gdm\n  outcome: partially_reproduced\n  notebook: reproduce_rocha_2020.ipynb\n  output: claim:vat-gdm\n  measured:\n  - 55.37\n  - 11.38\n  - 42.49\n  - 14.32\n  notes: Means 55.37 and 42.49 mm and the GDM group's SD 11.38 mm match; Student's t p = 3.95e-04\n    (Welch 2.1e-04, Mann-Whitney 2.5e-04). The SD in the 115 women without GDM is 14.32 mm, against\n    11.4 in the paper (tolerance 1.14). The paper prints 11.4 for both groups. The criterion names\n    no partial outcome; the difference and its significance hold and one of four values does not,\n    so partially reproduced.\n- claim: roc-optimum-45\n  outcome: reproduced\n  notebook: reproduce_rocha_2020.ipynb\n  output: claim:roc-optimum-45\n  measured: 44.7\n  notes: Both readings of O5 (largest Youden index, closest to (0, 1)) give the cut-off 44.7 mm, the\n    midpoint of 44.3 and 45.1 mm, with sensitivity 88.9% and specificity 62.6% (Youden 0.515); it\n    splits the women exactly as 45 mm does. The next best cut-off is 44.15 (Youden 0.506), and at\n    47 mm the index is 0.439. AUC 0.769.\n- claim: total-45-or\n  outcome: reproduced\n  notebook: reproduce_rocha_2020.ipynb\n  output: claim:total-45-or\n  measured:\n  - 13.4\n  - 9.38\n  notes: The 2 by 2 counts are the paper's (16 of 59 VAT-positive and 2 of 74 VAT-negative with GDM).\n    Crude OR 13.40 (2.94 to 61.11), as printed. Adjusted for age and BMI, 9.38 (1.98 to 44.44) with\n    BMI continuous (O3 a), 9.80 (2.06 to 46.61) with obesity (O3 b) and 9.64 (2.01 to 46.12) with the\n    three groups (O3 c); all inside the paper's interval and all excluding 1. Measured gives\n    reading (a). The readings of O2 give the same split.\n  deviations:\n  - The adjusted models use the 132 women with a BMI; the paper used 133. With id 217 counted obese,\n    reading (b) gives 9.99 (2.10 to 47.45) over 133.\n- claim: threshold-45-better-than-47\n  outcome: reproduced\n  notebook: reproduce_rocha_2020.ipynb\n  output: claim:threshold-45-better-than-47\n  measured:\n  - 6.82\n  - 4.39\n  notes: At 47 mm, crude OR 6.82 (2.10 to 22.12) and adjusted 4.39 (1.27 to 15.10), 4.70 and 4.61\n    under readings (a), (b) and (c) of O3, all inside the paper's intervals. 45 mm is better under\n    both readings of \"better\", with larger crude and adjusted ORs (13.40 against 6.82; 9.38 against\n    4.39) and higher sensitivity (88.9 against 77.8%) and NPV (97.3 against 95.0%). Accuracy is\n    higher at 47 mm (67.7 against 66.2%), as in the paper.\n- claim: accuracy-45\n  outcome: reproduced\n  notebook: reproduce_rocha_2020.ipynb\n  output: claim:accuracy-45\n  measured:\n  - 66.17\n  - 71.91\n  notes: 66.2% over 133 women and 71.9% over 89 non-obese women, under every reading of O1 and O2.\n- claim: table2-total-performance\n  outcome: reproduced\n  notebook: reproduce_rocha_2020.ipynb\n  output: claim:table2-total-performance\n  measured:\n  - 88.89\n  - 62.61\n  - 27.12\n  - 97.3\n  - 77.78\n  - 66.09\n  - 26.42\n  - 95.0\n  - 67.67\n  notes: All nine values within tolerance. The 45 mm row is the paper's to the decimal. At 47 mm\n    (14 TP, 39 FP, 4 FN, 76 TN) PPV is 26.4% and NPV 95.0%, the values the claims file derives from\n    whole counts, against 26.9 and 94.0 printed.\n- claim: nonobese-45-or\n  outcome: reproduced\n  notebook: reproduce_rocha_2020.ipynb\n  output: claim:nonobese-45-or\n  measured:\n  - 16.63\n  - 14.38\n  notes: 89 non-obese women, 7 of 31 VAT-positive and 1 of 58 VAT-negative with GDM (the paper's\n    counts). Crude OR 16.63 (1.94 to 142.56) and age-adjusted 14.38 (1.65 to 125.68), the paper's\n    values; both intervals exclude 1. Same under every reading of O1 and O2.\n- claim: nonobese-47-or\n  outcome: reproduced\n  notebook: reproduce_rocha_2020.ipynb\n  output: claim:nonobese-47-or\n  measured:\n  - 4.76\n  - 3.89\n  notes: Crude OR 4.76 (1.05 to 21.67), excluding 1; age-adjusted 3.89 (0.82 to 18.53), including 1.\n    Both inside the paper's intervals. Counts 5 TP, 21 FP, 3 FN, 60 TN.\n- claim: table2-nonobese-performance\n  outcome: reproduced\n  notebook: reproduce_rocha_2020.ipynb\n  output: claim:table2-nonobese-performance\n  measured:\n  - 87.5\n  - 70.37\n  - 22.58\n  - 98.28\n  - 62.5\n  - 74.07\n  - 19.23\n  - 95.24\n  - 73.03\n  notes: All nine values within tolerance. At 47 mm specificity is 74.1%, PPV 19.2% and accuracy\n    73.0% (60 of 81 true negatives), against 75.0, 20.0 and 73.9 printed.\n- claim: obese-not-significant\n  outcome: reproduced\n  notebook: reproduce_rocha_2020.ipynb\n  output: claim:obese-not-significant\n  measured:\n  - 7.5\n  - 6.52\n  - 6.63\n  - 5.7\n  notes: In the 43 obese women no interval excludes 1. 47 mm, crude 7.50 (0.85 to 66.13), age-adjusted\n    6.52 (0.71 to 59.46); 45 mm, crude 6.63 (0.75 to 58.56), age-adjusted 5.70 (0.62 to 52.13). The\n    other readings of O1 and O2 give the same. With id 217 counted obese (44 women) the 45 mm ORs are\n    7.11 (0.81 to 62.48) and 6.06 (0.66 to 55.33), the paper's, and the 47 mm ORs 8.00 and 6.90.\n  deviations:\n  - 43 obese women, where the paper has 44, as one woman has no BMI in the file.\n- claim: table2-obese-performance\n  outcome: reproduced\n  notebook: reproduce_rocha_2020.ipynb\n  output: claim:table2-obese-performance\n  measured:\n  - 90.0\n  - 42.42\n  - 32.14\n  - 93.33\n  - 53.49\n  - 90.0\n  - 45.45\n  - 33.33\n  - 93.75\n  - 55.81\n  notes: All ten values within tolerance over 43 obese women. With id 217 counted obese the 45 mm row\n    is the paper's to the decimal (44.1, 93.8, 54.5); the 47 mm row then gives specificity 47.1%,\n    NPV 94.1% and accuracy 56.8%, against 43.8, 93.3 and 54.8 printed.\n  deviations:\n  - 43 obese women, where the paper has 44.\n- claim: bmi-or\n  outcome: reproduced\n  notebook: reproduce_rocha_2020.ipynb\n  output: claim:bmi-or\n  measured:\n  - 3.07\n  - 2.74\n  - 55.56\n  - 71.05\n  - 23.26\n  - 91.01\n  - 68.94\n  notes: Over 132 women with a BMI, crude OR 3.07 (1.11 to 8.46), excluding 1, and age-adjusted 2.74\n    (0.97 to 7.72), including 1; the five percentages within tolerance. With id 217 counted obese,\n    2.98 (1.08 to 8.20) and 2.68 (0.95 to 7.53), and specificity 70.4%, PPV 22.7%, NPV 91.0% and\n    accuracy 68.4%, the paper's values.\n  deviations:\n  - 132 women, where the paper has 133.\n- claim: vat-vs-bmi\n  outcome: partially_reproduced\n  notebook: reproduce_rocha_2020.ipynb\n  output: claim:vat-vs-bmi\n  measured:\n  - 88.89\n  - 55.56\n  notes: Sensitivity 88.9% for VAT at 45 mm against 55.6% for obesity; PPV 27.1 against 23.3% and\n    NPV 97.3 against 91.0%, higher for VAT. Specificity differs by 8.4 points (62.6 against 71.1),\n    within the criterion's 8.6, but accuracy by 2.8 points (66.2 against 68.9), above its 2.4. With\n    id 217 counted obese the accuracy of obesity is 68.4% (bmi-or) and the gap 2.2 points. The\n    criterion names no partial outcome; four of its five conditions hold, so partially reproduced.\n  deviations:\n  - Obesity's performance is over the 132 women with a BMI, VAT's over 133.\nfindings:\n- kind: data_missing\n  statement: One woman (id 217) has no pre-gravid BMI in visceral_fat.csv, though the paper's BMI\n    groups cover all 133 women. The obese group holds 43 women where Table 1 has 44, and analyses\n    that use BMI run on 132. Counted obese, she makes the paper's group sizes and the paper's obese\n    rows of Table 2 and BMI row to the decimal, so the paper had her BMI and it is above 30.\n  severity: minor\n  notebook: reproduce_rocha_2020.ipynb\n  output: finding-bmi-missing\n- kind: other\n  about: data\n  statement: One woman (id 253) is recorded with previous diabetes mellitus (1 = yes), though\n    preexisting type 1 or 2 diabetes is an exclusion criterion of the study (Methods 2.1). She is\n    also counted with GDM. Either the code or her inclusion is wrong, and the file does not say\n    which.\n  severity: minor\n  notebook: reproduce_rocha_2020.ipynb\n  output: finding-previous-dm\n- kind: other\n  about: data\n  statement: One woman (id 81) has a gestational age at inclusion of 31+5 weeks, past the study's\n    inclusion limit of 20 weeks (Methods 2.1); it is likely an entry error. Another (id 258) is at\n    20+1.\n  severity: minor\n  notebook: reproduce_rocha_2020.ipynb\n  output: finding-ga-inclusion\n- kind: other\n  about: data\n  statement: Three values of the paper differ from the file where the rest of Tables 1 and 2 agree.\n    The middle BMI group's mean age is 24.8 years in the file and 27.7 in Table 1 (its SD matches);\n    the lowest BMI group has 9 C-sections of 53 in the file and 8 in Table 1; the SD of VAT in women\n    without GDM is 14.3 mm in the file and 11.4 in the Results, which print 11.4 for both groups.\n  severity: minor\n  notebook: reproduce_rocha_2020.ipynb\n  output: finding-table-differences\n- kind: paper_inconsistency\n  statement: Table 2's 47 mm rows do not fit whole counts of the paper's own groups (total PPV 26.9\n    and NPV 94.0 against 26.4 and 95.0 from 14 of 18 and 76 of 115; non-obese specificity 75.0% is not\n    a whole count of 81; obese accuracy 54.8% is not a whole count of 44), while every 45 mm row\n    does. The file gives the whole-count values at 47 mm in every group.\n- kind: methods_unavailable\n  statement: Question for the authors. Which test compared the three BMI groups in Table 1 for the\n    rows given as mean and SD (age, gestational age, fasting glucose, VAT, birth weight), and which\n    post hoc test gave the letters a, b, c? The Methods name Student's t, Mann-Whitney and Pearson's\n    chi-square for two groups, and Kruskal-Wallis only for past pregnancies. On these data the\n    fasting glucose difference across groups holds by one-way ANOVA with Tukey HSD (p = 0.049,\n    lowest against highest 0.046) and not by Kruskal-Wallis (p = 0.056) or Bonferroni t-tests\n    (0.066), and no tested post hoc test separates the lowest and middle VAT groups (p 0.070 to\n    0.141), where Table 1 gives them different letters. This attempt took the outcome under any\n    reading the claims file lists.\n"
}
```

```
File created successfully at: attempts/rocha-2020-01.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python tools/entry.py all entries/rocha-2020 2>&1 | tail -15; date -u
```

```
Installed kernelspec registry-rocha-2020 in executed/rocha-2020/.venv/share/jupyter/kernels/registry-rocha-2020
0 error(s)
pass  reproduce_rocha_2020.ipynb  (14 s)
Mon Nov 30 18:19:24 UTC 2026
```

**Agent**

Now confirm the executed copy's numbers against the conclusions.

**Agent calls Bash**

```bash
cd /tmp/claude-1001 && . dev/bin/activate && python - <<'EOF'
import json
nb=json.load(open('executed/rocha-2020/reproduce_rocha_2020.ipynb'))
errs=[o for c in nb['cells'] if c['cell_type']=='code' for o in c['outputs'] if o['output_type']=='error']
print('errors',len(errs))
keys=['Tukey HSD (O4 a)','Kruskal-Wallis p','chi-square','ANOVA p','Student','accuracy gap','finding','Mean age, BMI','C-sections','SD of VAT','Dunn','Mann-Whitney, Bonf','t-tests, Bonf','Variant','Notebook run']
seen=set()
for c in nb['cells']:
    if c['cell_type']!='code': continue
    t=''.join(''.join(o.get('text','')) for o in c['outputs'])
    for l in t.splitlines():
        if any(k in l for k in keys) and l not in seen:
            seen.add(l); print((c['metadata'].get('tags') or [''])[0][:28].ljust(28), l.strip()[:200])
EOF
```

```
errors 0
finding-table-differences    Mean age, BMI 25.0-30.0: 24.78 years; Table 1: 27.7
finding-table-differences    C-sections, BMI < 25.0: 9 of 53 ; Table 1: 8 of 53 (15.1%)
finding-table-differences    SD of VAT, no GDM: 14.32 mm; Results paragraph 2: 11.4
claim:sample-description     Variant: gestational age read as a decimal number ('15,4' as 15.4): 15.41
claim:sample-description     Variant: without id 81 (31+5 weeks at inclusion): 15.41
claim:table1-groups-similar  age: ANOVA p = 0.230 (Table 1: 0.24); Kruskal-Wallis p = 0.169
claim:table1-groups-similar  non-Caucasian: Pearson chi-square p = 0.268 (Table 1: 0.341)
claim:table1-groups-similar  GA at inclusion: ANOVA p = 0.300 (Table 1: 0.603); Kruskal-Wallis p = 0.353
claim:table1-past-pregnancie Kruskal-Wallis p = 0.0050
claim:table1-past-pregnancie Dunn, Bonferroni (O4 a): {'<25.0 vs 25.0-30.0': 1.0, '<25.0 vs >=30': 0.0151, '25.0-30.0 vs >=30': 0.014}
claim:table1-past-pregnancie Mann-Whitney, Bonferroni (O4 b): {'<25.0 vs 25.0-30.0': 1.0, '<25.0 vs >=30': 0.0163, '25.0-30.0 vs >=30': 0.0159}
claim:fasting-glucose-by-bmi (1) non-obese vs obese: Student's t p = 0.0154; difference 4.91 mg/dL
claim:fasting-glucose-by-bmi (2) three groups: ANOVA p = 0.0492 (O4 a); Kruskal-Wallis p = 0.0561 (O4 b)
claim:fasting-glucose-by-bmi Tukey HSD (O4 a): {'<25.0 vs 25.0-30.0': 0.9027, '<25.0 vs >=30': 0.0455, '25.0-30.0 vs >=30': 0.1803}
claim:fasting-glucose-by-bmi t-tests, Bonferroni (O4 b): {'<25.0 vs 25.0-30.0': 1.0, '<25.0 vs >=30': 0.0655, '25.0-30.0 vs >=30': 0.2889}
claim:fasting-glucose-by-bmi Dunn after Kruskal-Wallis (variant): {'<25.0 vs 25.0-30.0': 1.0, '<25.0 vs >=30': 0.0822, '25.0-30.0 vs >=30': 0.1488}
claim:c-section-by-bmi       Pearson chi-square, three groups p = 0.1193; non-obese vs obese p = 0.0474
claim:c-section-by-bmi       Variant, id 217 (vaginal birth) counted obese: obese 15 of 44
claim:birth-weight-by-bmi    one-way ANOVA p = 0.253 (Table 1: 0.247); Kruskal-Wallis p = 0.136
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/entry.py handover entries/rocha-2020 2>&1 | tail -10; ls executed/rocha-2020/handover; git status --short; date -u
```

```
wrote executed/rocha-2020/handover
reproduce_rocha_2020.ipynb
rocha-2020.yaml
vat.py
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
?? attempts/rocha-2020-01.yaml
?? entries/rocha-2020/
?? scripts
Mon Nov 30 18:19:48 UTC 2026
```

**Agent calls Bash**

```bash
ls -la entries/rocha-2020; python tools/entry.py check entries/rocha-2020 2>&1 | tail -3
```

```
total 148
drwxr-xr-x   4 runner runner  4096 Nov 30 18:16 .
drwxr-xr-x 373 runner runner 16384 Nov 30 18:12 ..
drwxr-xr-x   3 runner runner  4096 Nov 30 18:15 .claude
-rw-r--r--   1 runner runner  3032 Nov 30 18:16 README.md
drwxr-xr-x   2 runner runner  4096 Nov 30 18:19 __pycache__
-rw-r--r--   1 runner runner   981 Nov 30 18:16 entry.yaml
-rw-r--r--   1 runner runner 64382 Nov 30 18:17 reproduce_rocha_2020.ipynb
-rw-r--r--   1 runner runner    31 Nov 30 18:16 requirements.in
-rw-r--r--   1 runner runner 31240 Nov 30 18:16 requirements.lock.txt
-rw-r--r--   1 runner runner 10723 Nov 30 18:17 vat.py
0 error(s)
```

**Agent calls Bash**

```bash
find entries/rocha-2020/.claude | head; rm -rf entries/rocha-2020/__pycache__
```

```
entries/rocha-2020/.claude
entries/rocha-2020/.claude/.cc-writes
```

**Agent**

All 26 claims were tested on PhysioNet maternal-visceral-adipose 1.0.0: 21 reproduced, 5 partially reproduced, none not reproduced and none blocked. The entry passes `entry.py all` (0 errors, the notebook runs in 14 s) and the verifier's package is built in `executed/rocha-2020/handover/`. Nothing is committed.

## 1. Outcome per claim

| Claim | Outcome |
|---|---|
| cohort-size, gdm-incidence, gdm-obese-share, table1-bmi-groups, sample-description | reproduced |
| table1-groups-similar, birth-weight-by-bmi, gdm-by-bmi | reproduced (no test finds a difference, as the claims state) |
| table1-past-pregnancies | partially: medians are 2, 1, 2 and Kruskal-Wallis p = 0.005, but the pairwise pattern is a, a, b where the paper has a, b, a |
| fasting-glucose-by-bmi | reproduced only under ANOVA with Tukey (p = 0.049, lowest vs highest 0.046); under Kruskal-Wallis it fails (p = 0.056) |
| c-section-by-bmi | partially: the two-group test is significant (p = 0.047), the three-group test is not (p = 0.119); 9 C-sections where Table 1 has 8 in the BMI < 25 group |
| vat-by-bmi-group | partially: the values match, but the lowest and middle groups do not differ (p 0.07 to 0.14) |
| vat-obese-nonobese, roc-optimum-45 (44.7 mm, AUC 0.769) | reproduced |
| vat-gdm | partially: the means and the test match, but the SD of VAT without GDM is 14.3 mm where the paper has 11.4 |
| total-45-or, threshold-45-better-than-47, accuracy-45, table2-total-performance | reproduced; the crude OR is 13.40 (2.94 to 61.11), as printed |
| nonobese-45-or, nonobese-47-or, table2-nonobese-performance | reproduced; the ORs are 16.63 and 14.38, as printed |
| obese-not-significant, table2-obese-performance, bmi-or | reproduced |
| vat-vs-bmi | partially: the accuracy gap is 2.8 points, over the criterion's limit of 2.4 |

## 2. Dataset, assumptions and questions

The dataset is one CSV of 133 women with every variable the claims need, plus a legend file. Ethnicity is in the CSV even though the project description does not list it. Both files match their SHA-256 checksums. The two readings of the obesity cut-off and of the threshold direction give identical groups, because no BMI lies in [30.0, 30.1) and no VAT value is exactly 45 or 47 mm. No step uses random numbers.

Findings about the data, all rated minor:
- **Missing BMI:** woman 217 has no BMI, but the paper counted her as obese. With her counted obese, the obese rows of Table 2 and the BMI row match the paper to the decimal.
- **Previous diabetes:** woman 253 is recorded with previous diabetes, which the paper lists as an exclusion criterion. She is also counted with GDM.
- **Late inclusion:** woman 81 is recorded at 31+5 weeks at inclusion, past the 20-week limit.
- **Three values differ from the paper:** the middle BMI group's mean age (24.8 against 27.7 years), the C-section count in the lowest BMI group (9 against 8), and the SD of VAT without GDM (14.3 against 11.4 mm).

Findings about the paper:
- **Paper inconsistency:** the 47 mm rows of Table 2 do not fit whole counts of the paper's own groups. The data give the whole-count values.
- **Question for the authors:** which test compared the three BMI groups for the mean rows, and which post hoc test produced the letters. The fasting-glucose outcome depends on the answer.

No outcome is marked `assumed`. No questions were asked of a reader.

## 3. Where the protocol was unclear

1. Several criteria (vat-gdm, c-section-by-bmi, vat-vs-bmi) say when a claim is reproduced but not what to call a result where one value misses. I used the protocol's definition of partially reproduced ("holds only in part") and said so in each claim's notes.
2. When the claims file lists readings and says "reproduced under one reading", step 1.6's rule for readings that disagree (adopt the best-supported one as an assumption) seems to overlap with it. For fasting glucose I followed the claims-file rule, did not mark it assumed, and still asked the authors the question as a `methods_unavailable` finding.
3. The rule on showing that data streams share a clock does not apply to a table with one row per woman. I said so in the data check.
4. I used a value missing from the dataset (woman 217's group) only as a variant that shows the cause of a gap. The protocol does not say whether that is allowed; no outcome rests on it.
5. A notebook from an earlier pilot attempt still uses an older schema, so I took the record format from `schemas/attempt.schema.json`.

## 4. Runtime and failures

The work ran from 18:02 to about 18:20 UTC, and the notebook takes 8 to 15 s. Nothing failed. There are untracked dotfiles in the repository root (`.bashrc` and others) and `entries/rocha-2020/.claude/.cc-writes`; I did not create them and left them alone.

Files are in `entries/rocha-2020/`:
- `reproduce_rocha_2020.ipynb`
- `vat.py`
- `entry.yaml`
- `README.md`
- `requirements.in`
- `requirements.lock.txt`

The attempt record is `attempts/rocha-2020-01.yaml`.

## End of run

45 turns, 11 minutes, $3.88 at API prices, result: success.
