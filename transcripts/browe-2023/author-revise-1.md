# browe-2023 · author-revise-1 · run 50785650780

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/browe-2023/verifier-1-report.md; ls entries/browe-2023 questions; wc -l docs/protocol.md
```

```
Mon Dec 21 11:05:42 UTC 2026
**Verifier report, round 1: Browe et al. 2023 (doi:10.7554/elife.81978), Dryad 44j0zpchc v219238**

The claims file has 40 claims and the notebook has a section for each. My outcomes: 31 reproduced, 7 partially reproduced, 2 blocked.

### A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| fig1a-ho2-in-chat-neurons | blocked (data_missing) | Only immunohistochemistry images could test this. Dryad's file list (I queried it) has 45 xlsx files and README.docx, and no images. |
| fig1b-subnetwork-chrmp | reproduced | The deposited per-slice percentages (Figure 5A '<50%' rows) give 19.43 ± 3.37 against the paper's 19.43. Reading (a), by area, gives 17.57, also within tolerance (cell 21). |
| fig1c-irs-prebotc-chrmp | reproduced | 0.279 → 0.406, paired t p = 0.0206, both means within tolerance (cell 23). The deposited baseline SEM is 0.039, so the paper's "0.39" is a misprint, as the claims file assumed. |
| fig1c-irs-xii-chrmp-unchanged | reproduced | p = 0.701, the same as the paper (cell 25). |
| table1-chrmp-frequency-amplitude | partially_reproduced | XIIn frequency p = 0.0436 (paper 0.044). The other three are p ≥ 0.14. All means are within tolerance. This is the partial pattern the criterion names (cell 27). |
| fig1d-io-ratio-chrmp | reproduced | 1.073 → 0.596, p = 8e-7, both within tolerance. Means are over at most 25 deposited cycles, a deviation the claims file allows (cell 29). |
| fig1e-transmission-chrmp | reproduced | 94.13 → 75.10, p = 6e-7, exact means (cell 31). |
| fig1f-failures-across-burst-areas-chrmp | reproduced | Readings (a) and (b) of "many" both hold: 57.4% of untransmitted bursts against 9.2% of transmitted are at or below 0.5. "A range" holds: failures fall in 15 of 15 bins above 0.5 (cell 33). |
| table1-ho2-null-frequency-amplitude | partially_reproduced | Frequency holds (Student p = 0.0006 for both regions). XIIn amplitude gives Student p = 0.04984 and Welch p = 0.020, both below 0.05, so the amplitude c
[... 356 more lines not kept]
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
sed -n 199,215p docs/protocol.md; sed -n 483,819p docs/protocol.md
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
[... 334 more lines not kept]
````

**Agent calls Bash**

```bash
ls attempts | grep browe; cat attempts/browe-2023-01.yaml | head -150; wc -l attempts/browe-2023-01.yaml entries/browe-2023/browe.py; ls executed/browe-2023 2>/dev/null
```

```
browe-2023-01.yaml
schema_version: 3
id: browe-2023-01
datasets:
- archive: dryad
  id: 44j0zpchc
  version: "219238"
  doi: 10.5061/dryad.44j0zpchc
  relation: primary
paper: doi:10.7554/elife.81978
date: 2026-12-21
entry: browe-2023
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-5
    protocol: pilot-20
[... 136 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 150,630p attempts/browe-2023-01.yaml
```

```
- 0.3859
  notes: >-
    HO-2 null 0.3859 +/- 0.071 (n = 11) against wild-type 0.2234 +/- 0.038 (n = 18), Student p = 0.0357 (paper
    0.014), Welch p = 0.0614. The test and direction hold, but both means are outside tolerance, the wild-type mean
    by 0.0996 (paper 0.323 +/- 0.02) and the HO-2 null mean by 0.033 (paper 0.419 +/- 0.03). The deposited HO-2
    null values match the paper's Table 2 IrS row (0.39 +/- 0.07).
- claim: fig2c-irs-xii-ho2-null
  outcome: reproduced
  notebook: reproduce_browe_2023.ipynb
  output: claim:fig2c-irs-xii-ho2-null
  measured:
  - 0.2696
  - 0.5237
  notes: >-
    Wild-type 0.2696 and HO-2 null 0.5237, Student p = 0.0178 (paper 0.018); Welch's variant p = 0.0643.
- claim: fig2d-io-ratio-ho2-null
  outcome: partially_reproduced
  notebook: reproduce_browe_2023.ipynb
  output: claim:fig2d-io-ratio-ho2-null
  measured:
[... 461 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/browe-2023; cat entry.yaml README.md; python -c "
import json;nb=json.load(open('reproduce_browe_2023.ipynb'))
for i,c in enumerate(nb['cells']):
    print('=====',i,c['cell_type'],c.get('metadata',{}).get('tags'));print(''.join(c['source'])[:300])
"
```

```
<persisted-output>
Output too large (41.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ac556f05-b57b-4650-937b-dabe091c9e9b/tool-results/buoq3ygby.txt

Preview (first 2KB):
schema_version: 1
name: browe-2023
type: reproduction
title: Gasotransmitter modulation of hypoglossal motoneuron activity (Browe et al. 2023)
description: Tests the findings of Browe, Peng, Nanduri, Prabhakar and Garcia (2023) on Dryad dataset
  44j0zpchc, which holds the per-slice and per-neuron values behind the paper's figures and tables. It recomputes
  the paper's tests of how heme oxygenase inhibition, HO-2 deletion, H2S and CO donors, CSE deletion or
  inhibition, apamin and tolbutamide change preBotC and hypoglossal activity in rhythmic brainstem slices, and
  checks the deposited values for repeats and mislabelled groups.
license: Apache-2.0
python: "3.13"
notebooks:
- path: reproduce_browe_2023.ipynb
  title: Reproducing Browe et al. (2023) from Dryad dataset 44j0zpchc
  runtime_minutes: 1
helpers:
[... 25 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ac556f05-b57b-4650-937b-dabe091c9e9b/tool-results/buoq3ygby.txt"
}
```

```
1	schema_version: 1
2	name: browe-2023
3	type: reproduction
4	title: Gasotransmitter modulation of hypoglossal motoneuron activity (Browe et al. 2023)
5	description: Tests the findings of Browe, Peng, Nanduri, Prabhakar and Garcia (2023) on Dryad dataset
6	  44j0zpchc, which holds the per-slice and per-neuron values behind the paper's figures and tables. It recomputes
7	  the paper's tests of how heme oxygenase inhibition, HO-2 deletion, H2S and CO donors, CSE deletion or
8	  inhibition, apamin and tolbutamide change preBotC and hypoglossal activity in rhythmic brainstem slices, and
9	  checks the deposited values for repeats and mislabelled groups.
10	license: Apache-2.0
11	python: "3.13"
12	notebooks:
13	- path: reproduce_browe_2023.ipynb
14	  title: Reproducing Browe et al. (2023) from Dryad dataset 44j0zpchc
15	  runtime_minutes: 1
16	helpers:
17	- browe.py
18	related:
19	- id: dryad:44j0zpchc/219238
20	  relation: uses_data
[... 731 more lines not kept]
```

**Agent calls Bash**

```bash
ls /tmp/dryad/44j0zpchc/219238/ 2>&1 | head; cat browe.py | head -120; grep -n "table1-ho2-null" -A30 ../../claims/browe-2023.yaml 2>/dev/null | head -50; ls ../../claims | grep browe
```

```
Figure_1C-_IrSamp_XIIn.xlsx
Figure_1C-_IrSamp_preBotC.xlsx
Figure_1D__IO_Ratio_ChrMP.xlsx
Figure_1D__IO_Ratio_Control.xlsx
Figure_1E_Transmission_Baseline_ChrMP.xlsx
Figure_1F-DistributionPreBotCBurstAreaChrMP.xlsx
Figure_2B_preBotC_IrSamp.xlsx
Figure_2C_XIIn_IrSamp.xlsx
Figure_2D_IO_Ratio_HO2ko.xlsx
Figure_2D_IO_Ratio_WT.xlsx
"""Loading and tests for Browe et al. (2023), eLife 12, e81978, on Dryad DRYAD:44j0zpchc, version 219238.

The dataset is a set of Excel workbooks, one per figure panel, holding the per-slice or per-neuron values the
paper plotted (and, for the I/O ratio, the cycle-to-cycle values of up to 25 cycles per slice). Dryad needs a
token to download, so the workflow stages the files of the pinned version under
/tmp/dryad/44j0zpchc/219238/ (docs/archives/dryad.md); they are read there, in place, into memory, and each
file's SHA-256 is checked against Dryad's public file list before it is used.

Where each parameter comes from:
- Per-slice mean I/O ratio: the mean over the cycles of the 120 s window (Methods, Statistical analyses, "Mean
[... 142 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 300,345p ../../claims/browe-2023.yaml; cat ../../questions/browe-2023.yaml 2>/dev/null | head -30
```

```
- quantity: preBotC frequency, wild-type
    value: 0.235
    tolerance: 0.022
    unit: Hz
  - quantity: preBotC frequency, HO-2 null
    value: 0.42
    tolerance: 0.049
    unit: Hz
  - quantity: preBotC burst amplitude, wild-type
    value: 0.059
    tolerance: 0.007
    unit: mV
  - quantity: preBotC burst amplitude, HO-2 null
    value: 0.051
    tolerance: 0.01
    unit: mV
  - quantity: XIIn frequency, wild-type
    value: 0.256
    tolerance: 0.018
    unit: Hz
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/dryad/44j0zpchc/219238/ && ls | grep -i table; python - <<'EOF'
import openpyxl
for f in ["Table1.xlsx"] if False else [x for x in __import__('os').listdir('.') if x.lower().startswith('table1')]:
    wb=openpyxl.load_workbook(f,data_only=False)
    for ws in wb.worksheets:
        print("==",f,ws.title,ws.max_row,ws.max_column)
        for row in ws.iter_rows():
            for c in row:
                if isinstance(c.value,str) and (c.value.startswith('=') or 'P' in c.value[:3]):
                    print(c.coordinate,repr(c.value)[:120])
EOF
```

```
Exit code 1
Table1.networkpreBotCXIInproperties.xlsx
Table2.ChrMPvsHO2.xlsx
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'openpyxl'
```

**Agent calls Bash**

```bash
cd  ls -a | head -40; ls .venv* envs 2>/dev/null | head; grep -n "venv\|environment" tools/entry.py | head -20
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
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
ls -a executed/browe-2023/; P=executed/browe-2023/.venv/bin/python; [ -x $P ] || { uv venv -q --python 3.13 $TMPDIR/bv && uv pip install -q --python $TMPDIR/bv/bin/python -r entries/browe-2023/requirements.lock.txt && echo built; }
```

```
.
..
.clean-run.json
.venv
reproduce_browe_2023.ipynb
result.json
```

**Agent calls Bash**

```bash
cd /tmp/dryad/44j0zpchc/219238/ && executed/browe-2023/.venv/bin/python - <<'EOF'
import openpyxl
f="Table1.networkpreBotCXIInproperties.xlsx"
wb=openpyxl.load_workbook(f,data_only=False); wv=openpyxl.load_workbook(f,data_only=True)
for ws in wb.worksheets:
    print("==",ws.title,ws.max_row,ws.max_column)
    for row in ws.iter_rows():
        for c in row:
            if isinstance(c.value,str) and (c.value.startswith('=') or 'p-val' in c.value.lower() or 'p val' in c.value.lower()):
                print(c.coordinate,repr(c.value)[:150], '->', wv[ws.title][c.coordinate].value)
EOF
```

```
== Cummulative preBotC 35 8
== Cummulative XIIn 55 22
C52 '=AVERAGE(C7:C50)' -> 0.23906329811453939
D52 '=AVERAGE(D7:D50)' -> 0.22054515755444684
H52 '=AVERAGE(H7:H50)' -> 0.2555238852001289
I52 '=AVERAGE(I7:I50)' -> 0.4322376247071253
N52 '=AVERAGE(N7:N50)' -> 0.046545037450184436
O52 '=AVERAGE(O7:O50)' -> 0.04577346054331209
T52 '=AVERAGE(T7:T50)' -> 0.03849884092596497
U52 '=AVERAGE(U7:U50)' -> 0.02123394815642314
C53 '=STDEV(C7:C50)/SQRT(COUNT(C7:C50))' -> 0.014713220772787264
D53 '=STDEV(D7:D50)/SQRT(COUNT(D7:D50))' -> 0.014781193340480007
H53 '=STDEV(H7:H50)/SQRT(COUNT(H7:H50))' -> 0.01812728464304097
I53 '=STDEV(I7:I50)/SQRT(COUNT(I7:I50))' -> 0.050946262912039214
N53 '=STDEV(N7:N50)/SQRT(COUNT(N7:N50))' -> 0.008330840657860116
O53 '=STDEV(O7:O50)/SQRT(COUNT(O7:O50))' -> 0.009190183173970945
T53 '=STDEV(T7:T50)/SQRT(COUNT(T7:T50))' -> 0.006285340079976002
U53 '=STDEV(U7:U50)/SQRT(COUNT(U7:U50))' -> 0.0029285994426451406
A54 'P-Value' -> P-Value
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd /tmp/dryad/44j0zpchc/219238/ && executed/browe-2023/.venv/bin/python - <<'EOF'
import openpyxl, numpy as np
from scipy import stats
f="Table1.networkpreBotCXIInproperties.xlsx"
wb=openpyxl.load_workbook(f,data_only=False)
ws=wb["Cummulative XIIn"]
for r in list(range(1,8))+list(range(48,56)):
    print(r,[ws.cell(r,c).value for c in range(1,23)])
T=[ws.cell(r,20).value for r in range(7,51)]; U=[ws.cell(r,21).value for r in range(7,51)]
T=np.array([v for v in T if isinstance(v,(int,float))]); U=np.array([v for v in U if isinstance(v,(int,float))])
print(len(T),len(U))
print("student",stats.ttest_ind(T,U).pvalue,"welch",stats.ttest_ind(T,U,equal_var=False).pvalue)
print("mw",stats.mannwhitneyu(T,U).pvalue)
for d in [2,3,4]:
    print(d,stats.ttest_ind(T.round(d),U.round(d)).pvalue)
print("one-tailed /2? ", stats.ttest_ind(T,U).pvalue/2)
# paired on first 11?
print("paired first 11", stats.ttest_rel(T[:11],U).pvalue)
# all p-values in row 54
EOF
```

```
1 [None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None]
2 [None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None]
3 [None, None, 'Cummulative', None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None]
4 [None, None, 'FINST', None, None, None, None, 'FINST', None, None, None, None, None, 'AMP', None, None, None, None, None, 'AMP', None, None]
5 [None, None, 'Baseline', 'ChrMP', None, None, None, 'WT', 'HO-2', None, None, None, None, 'Baseline', 'ChrMP', None, None, None, None, 'WT', 'HO-2', None]
6 [None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None]
7 [None, 'fig 1', 0.244057575665545, 0.23279666122315174, None, None, 'fig 2', 0.22235015779733652, 0.23777521621550748, None, None, None, 'fig 1', 0.04056472138542196, 0.033511837861970456, None, None, None, 'fig 2', 0.020140993460599214, 0.037051988912005965, None]
48 [None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None]
49 [None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None]
50 [None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None]
51 [None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None]
52 ['Average', None, '=AVERAGE(C7:C50)', '=AVERAGE(D7:D50)', None, None, None, '=AVERAGE(H7:H50)', '=AVERAGE(I7:I50)', None, None, None, None, '=AVERAGE(N7:N50)', '=AVERAGE(O7:O50)', None, None, None, None, '=AVERAGE(T7:T50)', '=AVERAGE(U7:U50)', None]
53 ['SE', None, '=STDEV(C7:C50)/SQRT(COUNT(C7:C50))', '=STDEV(D7:D50)/SQRT(COUNT(D7:D5
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/dryad/44j0zpchc/219238/ && executed/browe-2023/.venv/bin/python - <<'EOF'
import openpyxl, numpy as np
from scipy import stats
ws=openpyxl.load_workbook("Table1.networkpreBotCXIInproperties.xlsx",data_only=True)["Cummulative XIIn"]
g=lambda c:np.array([v for v in (ws.cell(r,c).value for r in range(7,51)) if isinstance(v,(int,float))])
T,U=g(20),g(21)
print(np.sort(T).round(5)); print(np.sort(U).round(5))
for m in ["exact","asymptotic"]:
    for cc in [True,False]:
        print(m,cc,stats.mannwhitneyu(T,U,method=m,use_continuity=cc).pvalue)
from math import log10,floor
sig=lambda x,n: round(x,-int(floor(log10(abs(x))))+n-1)
for n in [2,3,4]:
    print("sig",n,stats.ttest_ind([sig(x,n) for x in T],[sig(x,n) for x in U]).pvalue)
# mV vs uV? log-transformed?
print("log", stats.ttest_ind(np.log(T),np.log(U)).pvalue)
# leave-one-out Student to see sensitivity
lo=[stats.ttest_ind(np.delete(T,i),U).pvalue for i in range(len(T))]+[stats.ttest_ind(T,np.delete(U,i)).pvalue for i in range(len(U))]
print("LOO range",min(lo),max(lo))
EOF
```

```
[0.0153  0.01665 0.01682 0.01684 0.01893 0.01983 0.02014 0.02547 0.02743
 0.03146 0.03422 0.0353  0.0407  0.05868 0.06482 0.06584 0.06926 0.11529]
[0.00924 0.01179 0.01463 0.01801 0.01821 0.01827 0.0183  0.02108 0.02722
 0.03705 0.03978]
exact True 0.04939201885465596
exact False 0.04939201885465596
asymptotic True 0.05056187540177508
asymptotic False 0.047967873742731204
sig 2 0.0529062819479501
sig 3 0.049966282357915934
sig 4 0.04985746420766471
log 0.02629545638215767
LOO range 0.03697046376063636 0.07864919416637899
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/show.py <<'EOF'
import json,sys
nb=json.load(open(sys.argv[1]))
for i in map(int,sys.argv[2:]):
    c=nb['cells'][i]; print('=====',i,c['cell_type'],c.get('metadata',{}).get('tags')); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        print('--- out'); print(''.join(o.get('text',''))[:4000] or str(o.get('data',{}).get('text/plain',''))[:4000] if isinstance(o.get('data',{}).get('text/plain',''),str) else ''.join(o.get('data',{}).get('text/plain',''))[:4000])
EOF
python3 $TMPDIR/show.py executed/browe-2023/reproduce_browe_2023.ipynb 4 19 32 33 34
```

```
===== 4 code ['sanity']
import openpyxl
readme_files = []
import docx  # python-docx
doc = docx.Document(__import__("io").BytesIO(browe._bytes("README.docx")))
text = [p.text for p in doc.paragraphs]
toc = text.index("Table of Contents")
for t in text[toc + 1:]:
    if t.startswith("* ") and t.endswith(".xlsx"):
        readme_files.append(t[2:].strip())
    elif t.strip() == "Setup":
        break
deposited = [p for p in files.path if p.endswith(".xlsx")]
norm = lambda s: s.replace(" ", "_")
print(f"README table of contents lists {len(readme_files)} workbooks; the deposit holds {len(deposited)}.")
print("Listed in the README, not deposited:", [f for f in readme_files if norm(f) not in map(norm, deposited)])
print("Deposited, not in the README list:", [f for f in deposited if norm(f) not in map(norm, readme_files)])

summary = []
for f in deposited:
[... 85 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/browe-2023 && ../../executed/browe-2023/.venv/bin/python - <<'EOF'
import browe, numpy as np, pandas as pd
pd.set_option("display.width",200); pd.set_option("display.max_rows",100)
wb=browe.workbook("Table2.ChrMPvsHO2.xlsx"); print(wb.sheetnames)
r=browe.sheet_rows("Table2.ChrMPvsHO2.xlsx","ChrMP.3"); print(r[0][:40]); print(len(r))
c0=browe.io_cycles("Figure_1D__IO_Ratio_Control.xlsx"); c1=browe.io_cycles("Figure_1D__IO_Ratio_ChrMP.xlsx")
e=browe.paired_values("Figure_1E_Transmission_Baseline_ChrMP.xlsx"); print(e.columns.tolist())
nz=lambda c:(c.fillna(np.nan)>0).sum()/c.notna().sum()*100
df=pd.DataFrame({"base hdr":c0.columns,"chr hdr":c1.columns,"base nz%":nz(c0).values.round(1),"chr nz%":nz(c1).values.round(1),"1E base":e.iloc[:,0].values,"1E chr":e.iloc[:,1].values})
print(df)
print(np.corrcoef(df["chr nz%"],df["1E chr"])[0,1],np.corrcoef(df["base nz%"],df["1E base"])[0,1])
EOF
```

```
['ChrMP459.1', 'ChrMP.2', 'ChrMP.3', 'ChrMP.4', 'ChrMP.5', 'HO-2.1`', 'HO-2.2', 'HO-2.3', 'HO-2.4', 'HO-2.5']
['Cycle Number', 'Slice 1', 'Slice 2', 'Slice 3', 'Slice 4', 'Slice 6', 'Slice 7', 'Slice 8', 'Slice 9', 'Slice 10', 'Slice 11', 'WT1', 'WT2', 'WT3', 'WT4', '210524A', '20n04000', '210525A', '20d15000A', '220224A', 'Slice 1 ', 'Slice 2', 'Slice 3', 'Slice 5', '0603B', '06321A', '220408A', '220408B', '220409A', '220516A', '220516B', '220613A', '220613B', '220616C']
26
['Control', 'ChrMP']
     base hdr     chr hdr  base nz%  chr nz%    1E base     1E chr
0     Slice 1     Slice 1     100.0     92.0  100.00000  100.00000
1     Slice 2     Slice 2     100.0     92.0   96.00000   70.00000
2     Slice 3     Slice 3     100.0     82.6   76.59574   80.48781
3     Slice 4     Slice 4      95.2    100.0  100.00000  100.00000
4     Slice 5     Slice 5     100.0    100.0  100.00000  100.00000
5     Slice 6     Slice 6      80.0     40.0  100.00000  100.00000
6     Slice 7     Slice 7      56.0     60.0   96.22000   50.00000
7     Slice 8     Slice 8     100.0    100.0   94.64000   83.70000
8     Slice 9     Slice 9     100.0     84.0  100.00000   82.60000
9    Slice 10    Slice 10     100.0     96.0  100.00000   93.10300
10   slice 11    Slice 11      88.0     68.0   81.39500   68.55000
11        WT1         WT1     100.0     75.0  100.00000   89.20000
12        WT2         WT2     100.0     87.5  100.00000   76.00000
13        WT3         WT3     100.0     60.9  100.00000   60.86000
14        WT4         WT4      96.0     44.0   95.80000   41.30000
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd ../.. && python3 $TMPDIR/show.py executed/browe-2023/reproduce_browe_2023.ipynb 12 15 20 21 38 39 40 41 42 43 56 57 58
```

```
===== 12 code ['finding-figure-3c-baseline-io-missing']
# The README lists a file for the baseline I/O ratio of Figure 3C that is not deposited, and names the file
# holding the Figure 3C ChrMP459 I/O ratios "preBotC - premotor".
print([f for f in readme_files if "3C" in f])
print([f for f in deposited if "3C" in f])
print("Mean of the Figure 3C ChrMP459 I/O file:", round(browe.io_means("Figure_3C-_preBotC_-_premotor_IO_Ratio_ChrMP.xlsx").mean(), 3),
      "| Figure 3B ChrMP459 (preBotC to premotor) I/O file:", round(browe.io_means("Figure_3B-_preBotC_-_premotor_IO_Ratio_ChrMP.xlsx").mean(), 3))
--- out
['Figure_3C-_preBotC_-_premotor_IO_Ratio_ChrMP.xlsx', 'Figure_3C-_preBotC_-_XIIn_IO_Ratio_Baseline.xlsx', 'Figure_3C-_premotor_-_XIIn_Transmission.xlsx']
['Figure_3C-_preBotC_-_premotor_IO_Ratio_ChrMP.xlsx', 'Figure_3C-_premotor_-_XIIn_Transmission.xlsx']
Mean of the Figure 3C ChrMP459 I/O file: 0.471 | Figure 3B ChrMP459 (preBotC to premotor) I/O file: 1.274

===== 15 code ['finding-ho2-subset-not-traceable']
# The 7 HO-2 null slices of Figures 7F and 8C are said to be a subset replotted from Figure 2; only one or two of
# their values are among the 11 HO-2 null values of Figure 2E. No file marks which HO-2 null slices of
# Figure 2D form the subset of Figures 7E and 8B.
s7 = browe.table("Figure_7F-_Transmission_HO2-CSE.xlsx").iloc[:, 0].dropna() * 100
s8 = browe.table("Figure_8C-LPAG_Transmission.xlsx").iloc[:, 0].dropna()
print("Figure 7F HO-2 null (x100):", s7.round(2).tolist())
print("Figure 8C HO-2 null:       ", s8.round(2).tolist())
[... 225 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "id: fig2f" -A40 claims/browe-2023.yaml | grep -n "criterion" -A12; grep -n "id: fig1b" -A45 claims/browe-2023.yaml | grep -A10 criterion
```

```
10:442-  criterion: As in fig1f-failures-across-burst-areas-chrmp, except that each burst area is
11-443-    normalized to the mean integrated burst area of its own recording (Figure 2F legend), pooled
12-444-    over the HO-2 null slices, with the same open readings of "many" and "a range". Reproduced
13-445-    when "a range" holds and "many" holds under one reading.
14-446-- id: fig3b-premotor-transmission-unchanged
15-447-  statement: ChrMP459 changes neither the I/O ratio (1.116 against 1.162, p = 0.816) nor the
16-448-    transmission (100.0% against 86.35%, p = 0.312) from the preBotC to the premotor field (n =
17-449-    5).
18-450-  source: Results, HO inhibition does not affect intermediate premotor neuron activity, paragraph
19-451-    1; Figure 3B
20-452-  quote: >-
21-453-    while neither the cycle-to-cycle I/O ratio nor transmission from the preBötC to the premotor
22-454-    field was affected by ChrMP459 ( Figure 3B : left; I/O ratio: Baseline: 1.116±0.09 vs ChrMP
86-  criterion: The paper reports no baseline percentage and no test of emergence; the claim rests on
87-    the ChrMP459 percentage. The measure that defines a subnetwork burst is open. The Results
88-    say integrated burst amplitude; the Figure 1 legend says integrated burst area; the Figure 5B
89-    legend says area and prints "≥%50", read as a typo for at most 50%. Readings (a) area and (b)
90-    amplitude, each at or below 50% of the slice's baseline mean. Reproduced when the mean over
91-    slices is within tolerance under one reading, or when the deposit gives the per-slice
92-    percentages directly and their mean is. If baseline percentages are deposited, they and a
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/browe-2023 && sed -n 120,279p browe.py
```

```
def burst_area_bins(name: str) -> dict[str, pd.DataFrame]:
    """The burst-area histograms of Figures 1F and 2F: counts per slice (columns) and normalized-area bin (rows),
    for untransmitted and transmitted bursts. The README gives rows 2 to 21 as untransmitted, 23 to 42 as
    transmitted."""
    rows = sheet_rows(name)
    header = rows[0]
    ncol = len([h for h in header if h is not None])
    split = next(i for i, r in enumerate(rows) if isinstance(r[0], str) and r[0].lower().startswith("transmitted"))
    slices = [str(h) for h in header[1:ncol]]

    def block(rs):
        idx = [str(r[0]) for r in rs]
        return pd.DataFrame([[_num(v) for v in r[1:ncol]] for r in rs], index=idx, columns=slices)

    return {"untransmitted": block(rows[1:split]), "transmitted": block(rows[split + 1:])}


def subnetwork_counts(name: str) -> pd.DataFrame:
    """Figure 5A's file: for each group (ChrMP459 and disinhibited ChrMP459, untransmitted and transmitted), the
    per-slice counts in the rows labelled '<50%' and '>50%'. Returns one row per slice and group."""
[... 138 more lines not kept]
```

**Agent**

Now a scratch exploration of the burst-area layouts, the bin-edge question, the I/O gaps and the README descriptions.

**Agent calls Bash**

```bash
../../executed/browe-2023/.venv/bin/python - <<'EOF'
import browe, numpy as np, pandas as pd, docx, io
pd.set_option("display.width",250); pd.set_option("display.max_columns",12)
for f in ["Figure_1F-DistributionPreBotCBurstAreaChrMP.xlsx","Figure_2F-DistributionPreBotCBurstArea.xlsx","Figure_5A-PercentTransmission_of_SubnetworkChrMP.xlsx"]:
    rows=browe.sheet_rows(f); print("==",f,len(rows))
    for r in rows[:4]: print(r[:8])
    print("col0:",[r[0] for r in rows])
# 5A vs 1F lower-edge
bins=browe.burst_area_bins("Figure_1F-DistributionPreBotCBurstAreaChrMP.xlsx")
s5=browe.subnetwork_counts("Figure_5A-PercentTransmission_of_SubnetworkChrMP.xlsx")
U=s5[s5.group.str.startswith("Untransmitted-ChrMP")&~s5.group.str.contains("DI")]
print(s5.group.unique())
u=bins["untransmitted"]
for low in [["0.1","0.2","0.3","0.4","0.5"],["0.1","0.2","0.3","0.4"]]:
    print(len(low), (U.lt50.values==u.loc[low].sum().values).sum(), "of", len(U))
print(list(U.slice)[:10], list(u.columns)[:10])
print("5A lt50+gt50 vs hist total", ((U.lt50+U.gt50).values==u.sum().values).sum())
EOF
```

```
== Figure_1F-DistributionPreBotCBurstAreaChrMP.xlsx 42
['Untransmitted_ChrMP', 20708001, '20o22002', '201215A', 20617001, 20729003, 'A190514', 'A190516']
[0.1, 9, 0, 0, 0, 33, 0, 0]
[0.2, 13, 0, 0, 0, 22, 0, 2]
[0.3, 2, 0, 0, 1, 18, 0, 3]
col0: ['Untransmitted_ChrMP', 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8, 1.9, '>1.9', 'Transmitted_ChrMP', 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8, 1.9, '>1.9']
== Figure_2F-DistributionPreBotCBurstArea.xlsx 42
['Untransmitted_HO-2', 20921000, 20123001, 'C200123', 'A201023', 2072203, 20722002, 20708000]
[0.1, 33, 3, 4, 5, 0, 0, 5]
[0.2, 22, 0, 1, 5, 0, 1, 12]
[0.3, 18, 3, 0, 3, 0, 0, 3]
col0: ['Untransmitted_HO-2', 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8, 1.9, '>1.9', 'Transmitted_HO-2', 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8, 1.9, '>1.9']
== Figure_5A-PercentTransmission_of_SubnetworkChrMP.xlsx 23
['Untransmitted-ChrMP', 20708001, '20o22002', '201215A.ChrMP', 20617001, 20729003, 'A190514', 'A190516']
[0.1, 9, 0, 0, 0, 33, 0, 0]
[0.2, 13, 0, 0, 0, 22, 0, 2]
[0.3, 2, 0, 0, 1, 18, 0, 3]
col0: ['Untransmitted-ChrMP', 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8, 1.9, '>1.9', '<50%', '>50%']
<StringArray>
['Untransmitted-ChrMP', 'Untransmitted-ChrMPDI', 'Transmitted-ChrMP', 'Transmitted-ChrMPDI']
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/dryad/44j0zpchc/219238/ && executed/browe-2023/.venv/bin/python - <<'EOF'
import openpyxl
for f in ["Figure_5A-PercentTransmission_of_SubnetworkChrMP.xlsx","Figure_1F-DistributionPreBotCBurstAreaChrMP.xlsx","Figure_2F-DistributionPreBotCBurstArea.xlsx","Figure_8_-Supplement_1-SubnetworkHO2dysregCSE.xlsx","Table2.ChrMPvsHO2.xlsx"]:
    wb=openpyxl.load_workbook(f,data_only=False)
    n=0
    for ws in wb.worksheets:
        for row in ws.iter_rows():
            for c in row:
                if isinstance(c.value,str) and c.value.startswith('='):
                    n+=1
                    if n<=6: print(f,ws.title,c.coordinate,c.value)
    print(f,"formulas:",n)
wb=openpyxl.load_workbook("Figure_5A-PercentTransmission_of_SubnetworkChrMP.xlsx",data_only=False); ws=wb.worksheets[0]
for r in [1,2,21,22,23]: print(r,[ws.cell(r,c).value for c in range(1,9)])
EOF
```

```
Figure_5A-PercentTransmission_of_SubnetworkChrMP.xlsx formulas: 0
Figure_1F-DistributionPreBotCBurstAreaChrMP.xlsx formulas: 0
Figure_2F-DistributionPreBotCBurstArea.xlsx formulas: 0
Figure_8_-Supplement_1-SubnetworkHO2dysregCSE.xlsx formulas: 0
Table2.ChrMPvsHO2.xlsx formulas: 0
1 ['Untransmitted-ChrMP', 20708001, '20o22002', '201215A.ChrMP', 20617001, 20729003, 'A190514', 'A190516']
2 [0.1, 9, 0, 0, 0, 33, 0, 0]
21 ['>1.9', 1, 0, 0, 0, 0, 0, 0]
22 ['<50%', 20, 0, 1, 1, 52, 0, 9]
23 ['>50%', 25, 2, 5, 5, 4, 0, 7]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
../../executed/browe-2023/.venv/bin/python - <<'EOF'
import browe, docx, io, numpy as np, pandas as pd
doc = docx.Document(io.BytesIO(browe._bytes("README.docx")))
text=[p.text for p in doc.paragraphs]
for i,t in enumerate(text):
    if any(k in t for k in ["3C","7F","8C","7E","8B","Figure 3","Figure 7","Figure 8"]): print(i,repr(t[:400]))
print(len(doc.tables))
EOF
```

```
Exit code 127
/bin/bash: line 1: ../../executed/browe-2023/.venv/bin/python: No such file or directory
```

**Agent calls Bash**

```bash
cd entries/browe-2023 && ../../executed/browe-2023/.venv/bin/python - <<'EOF'
import browe, docx, io, numpy as np, pandas as pd
doc = docx.Document(io.BytesIO(browe._bytes("README.docx")))
text=[p.text for p in doc.paragraphs]
for i,t in enumerate(text):
    if any(k in t for k in ["3C","7F","8C","7E","8B","Figure 3","Figure 7","Figure 8"]): print(i,repr(t[:400]))
print(len(doc.tables))
EOF
```

```
136 '* Figure_3C-_preBotC_-_premotor_IO_Ratio_ChrMP.xlsx'
137 '* Figure_3C-_preBotC_-_XIIn_IO_Ratio_Baseline.xlsx'
138 '* Figure_3C-_premotor_-_XIIn_Transmission.xlsx'
151 '* Figure_7E_CSE_HO2ko_IO.xlsx'
152 '* Figure_7F-_Transmission_HO2-CSE.xlsx'
154 '* Figure_8B-LPAG_IO.xlsx'
155 '* Figure_8C-LPAG_Transmission.xlsx'
400 'Details for: Figure_3C-_preBotC_-_premotor_IO_Ratio_ChrMP.xlsx'
414 'Details for: Figure_3C-_preBotC_-_XIIn_IO_Ratio_Baseline.xlsx '
428 'Details for: Figure_3C-_premotor_-_XIIn_Transmission.xlsx'
626 'Details for: Figure_7E_CSE_HO2ko_IO.xlsx'
640 'Details for: Figure_7F-_Transmission_HO2-CSE.xlsx'
670 'Details for: Figure_8B-LPAG_IO.xlsx'
685 'Details for: Figure_8C-LPAG_Transmission.xlsx'
0
```

**Agent calls Bash**

```bash
../../executed/browe-2023/.venv/bin/python - <<'EOF'
import browe, docx, io
doc = docx.Document(io.BytesIO(browe._bytes("README.docx")))
text=[p.text for p in doc.paragraphs]
for s in [386,400,414,428,626,640,670,685]:
    print("\n".join(f"{i}: {t}" for i,t in enumerate(text[s:s+14],s) if t.strip())); print("-----")
EOF
```

```
386: Details for: Figure_3B-_preBotC-_premotor_Transmission.xlsx 
387: -------------------------------------------------------------
388: * Description: an excel file containing electrophysiological data of Transmission relationships for population recordings of simultaneous ipsilateral preBötC and preMotor rhythmic brainstem slices. Data is percentage of preBotC transmissions with corresponding XIIn transmissions per experimental condition.
390: * Format(s): .xlsx
392: * Size: 9 KB
394: * Dimensions: 6 rows x 3 columns
396: * Variables:
397:   * Pharmacological: Baseline = aCSF; Chromium Inhibitor = 10 minutes after 20uM ChrMP459 added
-----
400: Details for: Figure_3C-_preBotC_-_premotor_IO_Ratio_ChrMP.xlsx
401: -------------------------------------------------------------
402: * Description: an excel file containing electrophysiological data of Input Output relationships for population recordings of simultaneous ipsilateral preBötC and XIIn rhythmic brainstem slices. Data is presented as cycle-to-cycle values up to 25 cycles 
404: * Format(s): .xlsx
406: * Size: 10 KB
408: * Dimensions: 26 rows x 6 columns
410: * Variables:
411:   * Pharmacological: Chromium Inhibitor = 10 minutes after 20uM ChrMP459 added
-----
414: Details for: Figure_3C-_preBotC_-_XIIn_IO_Ratio_Baseline.xlsx 
415: -------------------------------------------------------------
[... 54 more lines not kept]
```

**Agent calls Bash**

```bash
cd ../..; grep -n "id: fig7e" -A40 claims/browe-2023.yaml | grep -A8 criterion; grep -ln "^verifications:" attempts/*.yaml | head -3; grep -n "verifications" -A3 docs/*.md | head -30
```

```
839-  criterion: Two-tailed unpaired t-test (Figure 7 legend) of per-slice I/O ratios, HO-2:CSE null
840-    (n = 6) against the subset of 7 HO-2 null slices of Figure 2 that the legend says was
841-    replotted; the paper does not say which 7. If the deposit marks the subset it is used;
842-    otherwise the test is also run against all 11 HO-2 null slices and the deviation recorded.
843-    Student's is the main reading, Welch's shown. Reproduced when p < 0.05 with HO-2:CSE null
844-    higher and its mean within tolerance.
845-- id: fig7f-double-null-transmission
846-  statement: HO-2:CSE double null slices have near absent transmission failures (91.57%
847-    transmission), more transmission than HO-2 null slices (p = 0.0007).
--
862-  criterion: As in fig7e-double-null-io-ratio, for per-slice transmission. Reproduced when p <
863-    0.05 with HO-2:CSE null higher and its mean within tolerance.
864-- id: fig8b-lpag-io-ratio
attempts/adams-2017-01.yaml
attempts/aimon-2019-01.yaml
attempts/alasfour-2024-01.yaml
docs/pipeline.md:19:| 6 | Verification | yes | agents (verifier rounds, revisions), `papers` environment | the record's verifications |
docs/pipeline.md-20-| 7 | Questions | yes | a reader, `papers` environment | answers in `questions/<folder>.yaml`, and amendments to the claims |
docs/pipeline.md-21-| 8 | Confirmation | no | CI | executed notebooks, passing checks |
docs/pipeline.md-22-| 9 | Record | no | agent (recorder) | pilot notes; merged |
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
ls schemas 2>/dev/null; grep -rn "verifications" --include=*.json --include=*.py -l . 2>/dev/null | grep -v node_modules | head; awk '/^verifications:/,0' attempts/aimon-2019-01.yaml | head -60
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
./tools/intake.py
./tools/entry.py
./tools/api_schemas/common.schema.json
./tools/build_site.py
./tests/test_intake.py
./tests/test_build_site.py
./schemas/attempt.schema.json
verifications:
- date: '2026-12-15'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: 'The first executed notebook with the conclusion cells and the summary removed, the helper module and
    the claims file, with the paper''s full text. The verifier checked the CRCNS bucket listing for the blocked
    claims, tested the helpers xcorr_peak_lag and r2_ols on synthetic inputs and re-parsed S1 Data. It had no attempt
    record. Its report is transcripts/aimon-2019/verifier-1-report.md. Other points of the report: the 0.01 s sample
[... 52 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json;s=json.load(open('schemas/attempt.schema.json'))
v=s['properties']['verifications'];print(json.dumps(v,indent=1)[:3500])"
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
[... 89 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/show.py executed/browe-2023/reproduce_browe_2023.ipynb 0 62 63 99 100 101 105 106 107 135 136 2>&1 | head -230
```

```
===== 0 markdown None
# Browe et al. (2023), "Gasotransmitter modulation of hypoglossal motoneuron activity", on Dryad

- **Paper:** Browe BM, Peng Y-J, Nanduri J, Prabhakar NR, Garcia AJ III (2023). eLife 12, e81978,
  [doi:10.7554/eLife.81978](https://doi.org/10.7554/eLife.81978).
- **Dataset:** "Numerical data from: Gasotransmitter modulation of hypoglossal motoneuron activity", Dryad
  [doi:10.5061/dryad.44j0zpchc](https://doi.org/10.5061/dryad.44j0zpchc) (DRYAD:44j0zpchc), version id
  **219238** (published 2023-02-07).
- **Why this version:** the paper cites the dataset's DOI, which resolves to the latest version, and Dryad's
  version list for this dataset holds a single published version, 219238; it is pinned. The digest of every
  file read is checked against Dryad's public file list as it is loaded and printed below.
- **Reading the files:** Dryad needs a token to download, so the workflow stages the pinned version's files
  under `/tmp/dryad/44j0zpchc/219238/`; they are read there, in place, into memory (`browe.py`).
- **Claims:** `claims/browe-2023.yaml`, written from the version of record (Europe PMC, PMC9977277), with its
  figure supplements; the paper links no code.

The deposit holds one or more Excel workbooks per figure panel, with the per-slice or per-neuron values the paper
plotted, and for the I/O ratio the cycle-to-cycle values of up to 25 cycles per slice. Each claim is tested on
those values, as the claims file says. There are no time series, so no clock check between data streams applies;
the checks are of counts, ranges and units, and of values shared between panels.
[... 200 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cat > $TMPDIR/edit.py <<'PYEOF'
import json
P="entries/browe-2023/reproduce_browe_2023.ipynb"
nb=json.load(open(P)); cells=nb["cells"]
def src(c): return "".join(c["source"])
def setsrc(c,s): c["source"]=s.splitlines(keepends=True)
def find(prefix):
    m=[i for i,c in enumerate(cells) if src(c).startswith(prefix) or (c.get("metadata",{}).get("tags") or [None])[0]==prefix]
    assert len(m)==1,(prefix,m); return m[0]
def code(s,tag):
    return {"cell_type":"code","execution_count":None,"metadata":{"tags":[tag]},"outputs":[],"source":s.splitlines(keepends=True)}
def md(s): return {"cell_type":"markdown","metadata":{},"source":s.splitlines(keepends=True)}
def replace(i,old,new):
    s=src(cells[i]); assert old in s,(i,old); setsrc(cells[i],s.replace(old,new))

# 1. layouts, I/O gaps and README descriptions, after the counts cell
i=find("Values shared between panels.")
new_md=md("""Raw layouts of the files whose parsing the analysis depends on: the first rows and the column-0 labels of the
burst-area and subnetwork files of Figures 1F, 2F and 5A, and Table 1's 'Cummulative XIIn' sheet as stored, with
formulas (cells typed as numbers print as numbers). Then, for every I/O file, the cells per slice that are empty,
"N/A", zero and non-zero, to show that gaps are cells with no cycle and failed cycles are zeros. Last, the
README's own description of the files whose content is inferred here (Figure 3C I/O, Figures 7E, 7F, 8B, 8C).""")
new_code=code('''for f in ["Figure_1F-DistributionPreBotCBurstAreaChrMP.xlsx", "Figure_2F-DistributionPreBotCBurstArea.xlsx",
          "Figure_5A-PercentTransmission_of_SubnetworkChrMP.xlsx"]:
    rows = browe.sheet_rows(f)
    print(f"{f}: {len(rows)} rows, {len(rows[0])} columns")
    for r in rows[:3]:
        print("   ", r[:8])
    print("    column 0:", [r[0] for r in rows])

ws = openpyxl.load_workbook(__import__("io").BytesIO(browe._bytes("Table1.networkpreBotCXIInproperties.xlsx")),
                            data_only=False)["Cummulative XIIn"]
print("\\nTable 1, 'Cummulative XIIn' as stored (rows 3 to 8 and 52 to 54, non-empty cells):")
for r in list(range(3, 9)) + [52, 53, 54]:
    print(f"  row {r}:", {c.coordinate: c.value for c in ws[r] if c.value is not None})

io_files = [f for f in deposited if "IO" in f and "NaHS" not in f and "Tolbutamide" not in f]
gaps = []
for f in io_files:
    rows = browe.sheet_rows(f)
    header = rows[0]
    for j in range(1, len(header)):
        if header[j] is None:
            continue
        cells_ = [r[j] if j < len(r) else None for r in rows[1:]]
        gaps.append({"file": f.replace(".xlsx", ""), "slice": str(header[j]),
                     "empty": sum(v is None for v in cells_),
                     "N/A or text": sum(isinstance(v, str) for v in cells_),
                     "zero": sum(isinstance(v, (int, float)) and v == 0 for v in cells_),
                     "non-zero": sum(isinstance(v, (int, float)) and v != 0 for v in cells_)})
gaps = pd.DataFrame(gaps)
print("\\nI/O cells per slice (25 cycle rows per file):")
print(gaps.to_string(index=False))
inner = 0
for f in io_files:
    cyc = browe.io_cycles(f)
    for c in cyc.columns:
        x = cyc[c].to_numpy(float)
        ok = np.flatnonzero(~np.isnan(x))
        inner += int(np.isnan(x[ok.min():ok.max() + 1]).sum()) if len(ok) else 0
print("Missing cells between the first and last value of a column, over all I/O files:", inner)

print("\\nREADME descriptions:")
for name in ["Figure_3C-_preBotC_-_premotor_IO_Ratio_ChrMP.xlsx", "Figure_3C-_preBotC_-_XIIn_IO_Ratio_Baseline.xlsx",
             "Figure_3B-_preBotC_-_premotor_IO_Ratio_ChrMP.xlsx", "Figure_7E_CSE_HO2ko_IO.xlsx",
             "Figure_7F-_Transmission_HO2-CSE.xlsx", "Figure_8B-LPAG_IO.xlsx", "Figure_8C-LPAG_Transmission.xlsx"]:
    k = next(k for k, t in enumerate(text) if t.strip() == f"Details for: {name}")
    block = [t.strip() for t in text[k + 2:k + 16] if t.strip() and not t.startswith("Details for")]
    print(f"  {name}:"); [print("     ", t[:300]) for t in block if not t.startswith(("* Format", "* Size"))]
''',"sanity")
cells[i:i]=[new_md,new_code]

# 2. fig1a blocked text
i=find("## fig1a-ho2-in-chat-neurons")
replace(i,"(the README lists 47 workbooks, no images)","(the README's table of contents lists 46 workbooks, 45 of them deposited, and no images)")

# 3. fig1b lower-edge reading and the '<50%' counts against the histogram
i=find("claim:fig1b-subnetwork-chrmp")
replace(i,'print("No baseline subnetwork percentages','''low4 = ["0.1", "0.2", "0.3", "0.4"]
pct_low4 = (u.loc[low4].sum() + t.loc[low4].sum()) / total * 100
show_means("Variant, bin label as lower edge (bins 0.1 to 0.4), per-slice %", pct_low4, 19.43, 3.37)
U5 = s5[s5.group == "Untransmitted-ChrMP"].reset_index(drop=True); T5 = s5[s5.group == "Transmitted-ChrMP"].reset_index(drop=True)
cmp_ = pd.DataFrame({"slice": U5.slice, "hist total": (u.sum() + t.sum()).values, "'<50%'+'>50%'": (U5.lt50 + U5.gt50 + T5.lt50 + T5.gt50).values,
                     "hist <= 0.4": (u.loc[low4].sum() + t.loc[low4].sum()).values, "hist <= 0.5": (u.loc[low].sum() + t.loc[low].sum()).values,
                     "'<50%'": (U5.lt50 + T5.lt50).values})
print("Per slice, histogram counts against the Figure 5A '<50%' and '>50%' rows (untransmitted plus transmitted):")
print(cmp_.to_string(index=False))
print("Slices whose '<50%' count equals the histogram count <= 0.5:", int((cmp_["'<50%'"] == cmp_["hist <= 0.5"]).sum()),
      "| <= 0.4:", int((cmp_["'<50%'"] == cmp_["hist <= 0.4"]).sum()),
      "| whose '<50%'+'>50%' equals the histogram total:", int((cmp_["'<50%'+'>50%'"] == cmp_["hist total"]).sum()), "of", len(cmp_))
print("No baseline subnetwork percentages''')

# 4. fig1f / fig2f lower-edge variant in failure_readings
i=find("claim:fig1f-failures-across-burst-areas-chrmp")
replace(i,'''    per_slice_u = u.loc[low].sum() / u.sum()''','''    low4 = low[:4]
    sh_u4, sh_t4 = U[low4].sum() / U.sum(), T[low4].sum() / T.sum()
    print(f"Variant, bin label as lower edge (bins 0.1 to 0.4 at or below 0.5): untransmitted {int(U[low4].sum())}/{int(U.sum())} = {sh_u4:.3f},"
          f" transmitted {sh_t4:.3f}; (a) {'holds' if sh_u4 > sh_t4 else 'does not hold'}, (b) {'holds' if sh_u4 >= 0.5 else 'does not hold'};"
          f" 'a range' (bins 0.5 and up) in {int((U[[k for k in U.index if k not in low4]] > 0).sum())} of {len(U) - 4} bins")
    per_slice_u = u.loc[low].sum() / u.sum()''')

# 5. fig1d pairing table and variant
i=find("claim:fig1d-io-ratio-chrmp")
replace(i,'keep = [i for i, c in enumerate(c0.columns) if c != "20d15000"]','''t2c3 = browe.io_cycles("Table2.ChrMPvsHO2.xlsx", "ChrMP.3")
e1 = two("Figure_1E_Transmission_Baseline_ChrMP.xlsx")
share = lambda c: ((c > 0).sum() / c.notna().sum() * 100).values
match = [next((h for h in t2c3.columns if same(t2c3[h].dropna(), c1[col].dropna())), "") for col in c1.columns]
pair = pd.DataFrame({"baseline header": c0.columns, "ChrMP459 header": c1.columns, "Table 2 ChrMP.3 column with the same values": match,
                     "baseline % cycles > 0": share(c0).round(1), "ChrMP459 % cycles > 0": share(c1).round(1),
                     "Figure 1E row: baseline %": e1[0].values, "ChrMP459 %": e1[1].values})
print("Slice order of Figure 1D next to Table 2's ChrMP.3 sheet and Figure 1E (which has no identifiers):")
print(pair.to_string())
odd = [i for i, (a_, b_) in enumerate(zip(c0.columns, c1.columns)) if a_.replace(" ", "").lower() != b_.replace(" ", "").lower()]
show_test(browe.paired_t(np.delete(a, odd), np.delete(b, odd)), f"variant without the {len(odd)} slices whose headers differ, n = {34 - len(odd)}")
keep = [i for i, c in enumerate(c0.columns) if c != "20d15000"]''')

# 6. table1-ho2: the P-value cell and other tests
i=find("claim:table1-ho2-null-frequency-amplitude")
replace(i,'print("XIIn sheet\'s own rows:"); print(x1s[["FINST-WT", "FINST-HO-2", "AMP-WT", "AMP-HO-2"]])','''print("XIIn sheet's own rows:"); print(x1s[["FINST-WT", "FINST-HO-2", "AMP-WT", "AMP-HO-2"]])
print("XIIn AMP P-Value cell U54 as stored:", repr(ws["U54"].value), "(a typed number; the Average and SE rows are formulas)")
w, h = x1["AMP-WT"].dropna(), x1["AMP-HO-2"].dropna()
from scipy import stats
print("Other tests of XIIn amplitude, to look for the 0.0502:")
for lab, p in [("Mann-Whitney, asymptotic with continuity correction", stats.mannwhitneyu(w, h).pvalue),
               ("Mann-Whitney, asymptotic without correction", stats.mannwhitneyu(w, h, use_continuity=False).pvalue),
               ("Mann-Whitney, exact", stats.mannwhitneyu(w, h, method="exact").pvalue),
               ("Student's on values rounded to 4 decimals", stats.ttest_ind(w.round(4), h.round(4)).pvalue),
               ("Student's on values rounded to 3 decimals", stats.ttest_ind(w.round(3), h.round(3)).pvalue),
               ("Student's on values rounded to 2 decimals", stats.ttest_ind(w.round(2), h.round(2)).pvalue)]:
    print(f"    {lab}: p = {p:.4f}")
loo = [stats.ttest_ind(w.drop(k), h).pvalue for k in w.index] + [stats.ttest_ind(w, h.drop(k)).pvalue for k in h.index]
print(f"Student's p leaving out one slice at a time: {min(loo):.4f} to {max(loo):.4f}")''')
json.dump(nb,open(P,"w"),indent=1,ensure_ascii=False); open(P,"a").write("\n")
PYEOF
python3 $TMPDIR/edit.py && echo ok
```

```
Mon Dec 21 11:08:22 UTC 2026
ok
```

**Agent calls Bash**

```bash
sed -i 's/^\(.*\)ws = openpyxl.load_workbook(__import__/\1t1_ws = openpyxl.load_workbook(__import__/; s/for c in ws\[r\] if/for c in t1_ws[r] if/; s/repr(ws\[\\"U54\\"\]/repr(t1_ws[\\"U54\\"]/' entries/browe-2023/reproduce_browe_2023.ipynb; grep -n 'ws\b' entries/browe-2023/reproduce_browe_2023.ipynb | grep -v "for ws in\|ws.title" | head; git diff --stat; grep -n "^def two\|def two\|def cols" -A4 entries/browe-2023/reproduce_browe_2023.ipynb | head
```

```
71:    "No claim uses random draws, so no seed is needed."
170:    "        vals = np.array([v for r in rows for v in r if isinstance(v, (int, float))], float)\n",
182:    "counted as the rows with both values present."
207:    "rows = []\n",
210:    "    rows.append({\"file\": f, \"pairs\": len(a), \"paper n\": n, \"range A\": (a.min(), a.max()), \"range B\": (b.min(), b.max())})\n",
211:    "print(pd.DataFrame(rows).to_string(index=False))\n",
252:    "Raw layouts of the files whose parsing the analysis depends on: the first rows and the column-0 labels of the\n",
271:    "    rows = browe.sheet_rows(f)\n",
272:    "    print(f\"{f}: {len(rows)} rows, {len(rows[0])} columns\")\n",
273:    "    for r in rows[:3]:\n",
 entries/browe-2023/reproduce_browe_2023.ipynb | 115 +++++++++++++++++++++++++-
 1 file changed, 113 insertions(+), 2 deletions(-)
116:    "def two(name, sheet=None):\n",
117-    "    d = browe.paired_values(name, sheet)\n",
118-    "    return d.iloc[:, 0], d.iloc[:, 1]\n",
119-    "\n",
120-    "\n",
121:    "def cols(name, sheet=None):\n",
122-    "    d = browe.table(name, sheet)\n",
123-    "    return [d[c].dropna() for c in d.columns]"
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n 't1_ws\|U54' entries/browe-2023/reproduce_browe_2023.ipynb
```

```
277:    "t1_ws = openpyxl.load_workbook(__import__(\"io\").BytesIO(browe._bytes(\"Table1.networkpreBotCXIInproperties.xlsx\")),\n",
281:    "    print(f\"  row {r}:\", {c.coordinate: c.value for c in t1_ws[r] if c.value is not None})\n",
1001:    "print(\"XIIn AMP P-Value cell U54 as stored:\", repr(t1_ws[\"U54\"].value), \"(a typed number; the Average and SE rows are formulas)\")\n",
```

**Agent calls Bash**

```bash
time python tools/entry.py all entries/browe-2023 2>&1 | tail -15
```

```
[36mFile [39m[32m~/work/encore-registry/encore-registry/executed/browe-2023/.venv/lib/python3.13/site-packages/numpy/_core/numeric.py:2443[39m, in [36misclose[39m[34m(a, b, rtol, atol, equal_nan)[39m
[32m   2439[39m         [38;5;28mprint[39m(err_msg)
[32m   2441[39m [38;5;28;01mwith[39;00m errstate(invalid=[33m'[39m[33mignore[39m[33m'[39m):
[32m-> [39m[32m2443[39m     result = (less_equal([38;5;28mabs[39m([30;43mx[39;49m[30;43m [39;49m[30;43m-[39;49m[30;43m [39;49m[30;43my[39;49m), atol + rtol * [38;5;28mabs[39m(y))
[32m   2444[39m               & isfinite(y)
[32m   2445[39m               | (x == y))
[32m   2446[39m     [38;5;28;01mif[39;00m equal_nan:
[32m   2447[39m         result |= isnan(x) & isnan(y)

[31mValueError[39m: operands could not be broadcast together with shapes (23,2) (23,) 


0 error(s)
FAIL  reproduce_browe_2023.ipynb  (10 s)

real	0m20.874s
user	0m12.951s
sys	0m3.235s
```

**Agent calls Bash**

```bash
python3 - <<'EOF'
P="entries/browe-2023/reproduce_browe_2023.ipynb"
s=open(P).read()
old='match = [next((h for h in t2c3.columns if same(t2c3[h].dropna(), c1[col].dropna())), \\"\\") for col in c1.columns]'
assert old in s
new='match = [next((str(t2c3.columns[k]) for k in range(t2c3.shape[1]) if same(t2c3.iloc[:, k].dropna(), c1[col].dropna())), \\"\\") for col in c1.columns]'
open(P,"w").write(s.replace(old,new))
EOF
python tools/entry.py all entries/browe-2023 2>&1 | tail -5
```

```
/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/nbformat/validator.py:434: MissingIDFieldWarning: Cell is missing an id field, this will become a hard error in future nbformat versions. You may want to use `normalize()` on your notebooks before validations (available since nbformat 5.1.4). Previous versions of nbformat are fixing this issue transparently, and will stop doing so in the future.
  _validate(nbdict, ref, version, version_minor, relax_add_props)
Installed kernelspec registry-browe-2023 in executed/browe-2023/.venv/share/jupyter/kernels/registry-browe-2023
0 error(s)
pass  reproduce_browe_2023.ipynb  (9 s)
```

**Agent calls Bash**

```bash
python3 - <<'EOF'
import json
nb=json.load(open("executed/browe-2023/reproduce_browe_2023.ipynb"))
print(nb.get("nbformat"),nb.get("nbformat_minor"), "id" in nb["cells"][0])
for i,c in enumerate(nb["cells"]):
    s="".join(c["source"])
    t=(c.get("metadata",{}).get("tags") or [""])[0]
    if c["cell_type"]=="code" and (s.startswith('for f in ["Figure_1F') or t in ("claim:fig1b-subnetwork-chrmp","claim:fig1d-io-ratio-chrmp","claim:table1-ho2-null-frequency-amplitude","claim:fig2f-failures-across-burst-areas-ho2-null","claim:fig1f-failures-across-burst-areas-chrmp")):
        print("=====",i,t)
        for o in c["outputs"]:
            print("".join(o.get("text","")) or "".join(o.get("data",{}).get("text/plain","")))
EOF
```

```
<persisted-output>
Output too large (37.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ac556f05-b57b-4650-937b-dabe091c9e9b/tool-results/bpit2m5b8.txt

Preview (first 2KB):
4 5 True
===== 8 sanity
Figure_1F-DistributionPreBotCBurstAreaChrMP.xlsx: 42 rows, 35 columns
    ['Untransmitted_ChrMP', 20708001, '20o22002', '201215A', 20617001, 20729003, 'A190514', 'A190516']
    [0.1, 9, 0, 0, 0, 33, 0, 0]
    [0.2, 13, 0, 0, 0, 22, 0, 2]
    column 0: ['Untransmitted_ChrMP', 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8, 1.9, '>1.9', 'Transmitted_ChrMP', 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8, 1.9, '>1.9']
Figure_2F-DistributionPreBotCBurstArea.xlsx: 42 rows, 13 columns
    ['Untransmitted_HO-2', 20921000, 20123001, 'C200123', 'A201023', 2072203, 20722002, 20708000]
    [0.1, 33, 3, 4, 5, 0, 0, 5]
    [0.2, 22, 0, 1, 5, 0, 1, 12]
    column 0: ['Untransmitted_HO-2', 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8, 1.9, '>1.9', 'Transmitted_HO-2', 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8, 1.9, '>1.9']
Figure_5A-PercentTransmission_of_SubnetworkChrMP.xlsx: 23 rows, 106 columns
    ['Untransmitted-ChrMP', 20708001, '20o22002', '201215A.ChrMP', 20617001, 20729003, 'A190514', 'A190516']
    [0.1, 9, 0, 0, 0, 33, 0, 0]
    [0.2, 13, 0, 0, 0, 22, 0, 2]
[... 9 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ac556f05-b57b-4650-937b-dabe091c9e9b/tool-results/bpit2m5b8.txt",
 "offset": 24
}
```

```
24	  row 7: {'B7': 'fig 1', 'C7': 0.244057575665545, 'D7': 0.23279666122315174, 'G7': 'fig 2', 'H7': 0.22235015779733652, 'I7': 0.23777521621550748, 'M7': 'fig 1', 'N7': 0.04056472138542196, 'O7': 0.033511837861970456, 'S7': 'fig 2', 'T7': 0.020140993460599214, 'U7': 0.037051988912005965}
25	  row 8: {'C8': 0.15324467686670165, 'D8': 0.1473997740281952, 'H8': 0.25842656826182286, 'I8': 0.2526086102136308, 'N8': 0.023620459771766397, 'O8': 0.018507160295388948, 'T8': 0.01983316885874733, 'U8': 0.011788139693847267}
26	  row 52: {'A52': 'Average', 'C52': '=AVERAGE(C7:C50)', 'D52': '=AVERAGE(D7:D50)', 'H52': '=AVERAGE(H7:H50)', 'I52': '=AVERAGE(I7:I50)', 'N52': '=AVERAGE(N7:N50)', 'O52': '=AVERAGE(O7:O50)', 'T52': '=AVERAGE(T7:T50)', 'U52': '=AVERAGE(U7:U50)'}
27	  row 53: {'A53': 'SE', 'C53': '=STDEV(C7:C50)/SQRT(COUNT(C7:C50))', 'D53': '=STDEV(D7:D50)/SQRT(COUNT(D7:D50))', 'H53': '=STDEV(H7:H50)/SQRT(COUNT(H7:H50))', 'I53': '=STDEV(I7:I50)/SQRT(COUNT(I7:I50))', 'N53': '=STDEV(N7:N50)/SQRT(COUNT(N7:N50))', 'O53': '=STDEV(O7:O50)/SQRT(COUNT(O7:O50))', 'T53': '=STDEV(T7:T50)/SQRT(COUNT(T7:T50))', 'U53': '=STDEV(U7:U50)/SQRT(COUNT(U7:U50))'}
28	  row 54: {'A54': 'P-Value', 'D54': 0.0436, 'I54': 0.0006, 'O54': 0.8043, 'U54': 0.0502}
29	
30	
31	I/O cells per slice (25 cycle rows per file):
32	                                           file      slice  empty  N/A or text  zero  non-zero
33	                      Figure_1D__IO_Ratio_ChrMP    Slice 1      0            0     2        23
34	                      Figure_1D__IO_Ratio_ChrMP    Slice 2      0            0     2        23
35	                      Figure_1D__IO_Ratio_ChrMP    Slice 3      0            2     4        19
36	                      Figure_1D__IO_Ratio_ChrMP    Slice 4      0            0     0        25
37	                      Figure_1D__IO_Ratio_ChrMP    Slice 5      0           11     0        14
38	                      Figure_1D__IO_Ratio_ChrMP    Slice 6      0            0    15        10
39	       
[... 372 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/show.py entries/browe-2023/reproduce_browe_2023.ipynb 24 36 42 45 61 64 65 66 101 102 103 108 109 | grep -v "^--- out"
```

```
===== 24 markdown None
**Result: reproduced.** Under reading (a), burst area at or below 0.5 of the baseline mean, subnetwork bursts are
17.57 +/- 2.85% of preBotC bursts in ChrMP459 (n = 34), within 19.43 +/- 3.37. The deposited per-slice
percentages of the Figure 5A file give 19.43 +/- 3.37% (n = 34), the paper's value. Reading (b), amplitude, could
not be computed: no amplitudes are deposited, and the file's '<50%' counts are not the area-histogram counts at or
below 0.5 (per-slice differences from -29.4 to 7.1 points), so the paper's classification is not the area
histogram. Table 2's own sheet holds 33 of the 34 slices (18.88%). No baseline percentages are deposited.
===== 36 markdown None
**Result: reproduced.** The per-slice mean I/O ratio over the deposited cycles falls from 1.073 to 0.5956 (n = 34,
paired t-test p = 8.2e-07), lower in 30 of 34 slices; both means are within tolerance. Without the slice deposited
twice (20d15000 = Slice 3), p = 1.5e-06 (n = 33). The means are over at most 25 cycles per slice, as deposited,
not the whole 120 s window.
===== 42 markdown None
**Result: reproduced.** Of 406 untransmitted bursts in ChrMP459 (34 slices), 57.4% have an area at or below 0.5,
against 9.2% of the 1267 transmitted bursts; the failure rate is 0.668 at or below 0.5 and 0.131 above. "Many"
holds under both readings (a) and (b), and untransmitted bursts are present in all 15 bins above 0.5, so "a range"
holds. One slice (20729003) contributes 21.9% of the untransmitted bursts.
===== 45 markdown None
**Result: partially reproduced.** HO-2 null slices are faster in preBotC (0.4199 against 0.2353 Hz; Student
p = 0.0006, Welch p = 0.0042) and XIIn (0.4322 against 0.2555 Hz; p = 0.0006 and 0.0064), and all eight means are
[... 59 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit2.py <<'PYEOF'
import json, uuid
P="entries/browe-2023/reproduce_browe_2023.ipynb"
nb=json.load(open(P)); cells=nb["cells"]
for c in cells:
    if "id" not in c: c["id"]=uuid.uuid4().hex[:8]
src=lambda c:"".join(c["source"])
def setsrc(c,s): c["source"]=s.splitlines(keepends=True)
def one(pred):
    m=[c for c in cells if pred(src(c))]; assert len(m)==1,len(m); return m[0]
def rep(pred,old,new):
    c=one(pred); s=src(c); assert old in s,old; setsrc(c,s.replace(old,new))
st=lambda p:(lambda s:s.startswith(p))

rep(st("**Result: reproduced.** Under reading (a), burst area"),
"Table 2's own sheet holds 33 of the 34 slices (18.88%). No baseline percentages are deposited.",
"""Table 2's own sheet holds 33 of the 34 slices (18.88%). No baseline percentages are deposited.

The bin labelled 0.5 is read as holding areas from 0.4 to 0.5 (there is no bin labelled 0). Read as the lower
edge of its bin, the bursts at or below 0.5 are those of bins 0.1 to 0.4, and the per-slice mean is 14.23 +/- 2.17%,
outside tolerance; the outcome then rests on the deposited percentages alone, which the criterion accepts. Neither
edge reading gives the deposited '<50%' counts: they equal the histogram count at or below 0.5 in 12 slices and at
or below 0.4 in 10 of 34, and in 15 slices the '<50%' and '>50%' counts do not even add up to the histogram's
total. What measure and which bursts the deposited classification uses cannot be told from the files.""")

rep(st("## fig1d-io-ratio-chrmp"),
"files list the 34 slices in the same order (their headers match but for spelling); the pairing is by column.",
"""files list the 34 slices in the same order; the pairing is by column. Four headers differ between the files
(2100524A and 210524A, 20d15000 and 20d15000A, Slice 1.2 and Slice 1 .1, 220613C and 220613B). The cell prints the
two header rows next to Table 2's ChrMP.3 sheet and Figure 1E, and runs the test without those four slices.""")

rep(st("**Result: reproduced.** The per-slice mean I/O ratio over the deposited cycles falls"),
"not the whole 120 s window.",
"""not the whole 120 s window.

Table 2's ChrMP.3 sheet holds the same ChrMP459 values as Figure 1D, column for column, under its own headers
(20d15000A's values under 'Slice 3', 220613B's under '220613B'), so it confirms the ChrMP459 column order but has no
baseline to confirm the pairing. Figure 1E has no identifiers, and its per-slice transmission is not the share of
non-zero deposited I/O cycles (25 cycles, not the 120 s window), so it cannot confirm the pairing either. Whether
the four slices with differing headers are paired correctly is therefore not established; without them the test
gives p = 8.1e-06 (n = 30), so the outcome does not depend on them.""")

rep(st("**Result: reproduced.** Of 406 untransmitted bursts in ChrMP459"),
"One slice (20729003) contributes 21.9% of the untransmitted bursts.",
"""One slice (20729003) contributes 21.9% of the untransmitted bursts. With each bin label read as the lower
edge of its bin (bins 0.1 to 0.4 at or below 0.5), 51.2% of untransmitted and 6.2% of transmitted bursts are at or
below 0.5, so both readings of "many" still hold.""")

c=one(st("**Result: reproduced.** Of 310 untransmitted bursts in HO-2 null slices"))
setsrc(c,src(c).rstrip("\n")+""" With each bin label read as the lower edge of its bin, 154 of 310
untransmitted bursts (49.7%) are at or below 0.5, against 8.4% of transmitted ones: reading (a) holds and reading
(b) falls just short, so "many" still holds under one reading, as the criterion requires.""")

rep(st("**Result: partially reproduced.** HO-2 null slices are faster in preBotC"),
"The frequency part holds and the amplitude part does not.",
"""The frequency part holds and the amplitude part does not.

The XIIn amplitude result sits on the threshold. The sheet's P-Value cell for it (U54) holds the typed number
0.0502, not a formula (only the Average and SE rows are formulas), so the sheet does not show which test gave it.
None of the tests tried here gives 0.0502 from the stored values: Student's on values rounded to 4 decimals gives
0.0501, the asymptotic Mann-Whitney test 0.0506 (exact 0.0494). Leaving out one slice at a time moves Student's p
from 0.037 to 0.079. The outcome follows the criterion's two readings, both below 0.05; a different test or a
small difference in the values could put the amplitude part on the other side.""")

rep(st("## fig3c-premotor-to-xii-reduced"),
"values).",
"""values; its mean is near the paper's ChrMP459 value, and it has 35 cycles with an I/O ratio of 0). The README's
description of this file is the template used for every preBotC to XIIn I/O file ("simultaneous ipsilateral
preBötC and XIIn"), while the Figure 3B file says "preBötC and preMotor" (data check), which fits the reading but
does not establish it. The file feeds only a check of the ChrMP459 mean.""")

for name in ["fig7e-double-null-io-ratio","fig8b-lpag-io-ratio"]:
    c=one(lambda s,n=name: False)  if False else None
for tag in ["claim:fig7e-double-null-io-ratio","claim:fig8b-lpag-io-ratio"]:
    c=[c for c in cells if (c.get("metadata",{}).get("tags") or [""])[0]==tag][0]
    s=src(c); old='[("all 11 HO-2 null", '; assert old in s
    s=s.replace(old,'[("all 11 HO-2 null (the criterion\'s fallback)", ').replace('("Slice 1-7 of Figure 2D", ','("variant, Slice 1-7 of Figure 2D", ')
    setsrc(c,s)

rep(st("## fig7e-double-null-io-ratio"),
"""The 7 HO-2 null slices replotted from Figure 2 are not marked. Readings: all 11 HO-2 null slices of Figure 2D, and
the 7 columns of Figure 2D headed 'Slice 1' to 'Slice 7' (the other 4, 'HO2-1' to 'HO2-4', are the HO-2 null slices
of the CORM-3 experiment, data check).""",
"""The 7 HO-2 null slices replotted from Figure 2 are not marked, so the test is run against all 11 HO-2 null slices
of Figure 2D, the fallback the criterion gives. As a variant, the 7 columns of Figure 2D headed 'Slice 1' to
'Slice 7' (the other 4, 'HO2-1' to 'HO2-4', are the HO-2 null slices of the CORM-3 experiment, data check). That
choice is this attempt's, and the transmission values argue against it: only 2 of the 7 HO-2 null values of
Figures 7F and 8C are among the 11 of Figure 2E (finding cell above).""")

rep(st("**Result: reproduced.** The HO-2:CSE null mean I/O ratio is 1.018"),
"""and larger than
in HO-2 null slices under both readings of the subset: all 11 (0.7497; Student p = 0.0060) and Slice 1-7 of
Figure 2D (0.7416; p = 0.0237). Welch's gives p = 0.0052 and 0.0212.""",
"""and larger than
in all 11 HO-2 null slices (0.7497; Student p = 0.0060, Welch p = 0.0052). The Slice 1-7 variant gives 0.7416 and
p = 0.0237 (Welch 0.0212). The deposited HO-2:CSE null SEM is 0.059, against 0.02 in the paper, which suggests the
25 deposited cycles per slice are not the paper's 120 s window; the criterion accepts the deposited cycles.""")

rep(st("**Result: partially reproduced.** L-PAG slices have a larger mean I/O ratio"),
"""under both
readings of the subset (Student p = 0.0032 against all 11, 0.0167 against Slice 1-7), but the L-PAG mean, 1.141
(n = 6), is outside 1.01 +/- 0.03; one slice averages 1.642.""",
"""(Student
p = 0.0032 against all 11, the criterion's fallback; 0.0167 against the Slice 1-7 variant), but the L-PAG mean,
1.141 (n = 6), is outside 1.01 +/- 0.03; one slice averages 1.642. The deposited SEM is 0.119 against the paper's
0.03, which suggests the 25 deposited cycles per slice differ from the paper's 120 s window and may explain the
mean.""")
json.dump(nb,open(P,"w"),indent=1,ensure_ascii=False); open(P,"a").write("\n")
PYEOF
python3 $TMPDIR/edit2.py && git diff --stat; grep -n "id: fig8b" -A35 claims/browe-2023.yaml | grep -A6 criterion
```

```
entries/browe-2023/reproduce_browe_2023.ipynb | 186 +++++++++++++++++++++++---
 1 file changed, 167 insertions(+), 19 deletions(-)
879-  criterion: Two-tailed unpaired t-test (Figure 8 legend) of per-slice I/O ratios, L-PAG slices
880-    against the 7 HO-2 null slices replotted from Figure 2, handled as in
881-    fig7e-double-null-io-ratio. The L-PAG n is 6 in the Results and Figure 8B and 5 in the Figure
882-    8A legend and Figure 8, figure supplement 1; the deposited count is reported. Reproduced when
883-    p < 0.05 with L-PAG higher and its mean within tolerance.
884-- id: fig8c-lpag-transmission
885-  statement: L-PAG-treated HO-2 null slices have greater transmission (95.92%) than untreated
```

**Agent calls Bash**

```bash
python tools/entry.py all entries/browe-2023 2>&1 | tail -3; date -u
```

```
Installed kernelspec registry-browe-2023 in executed/browe-2023/.venv/share/jupyter/kernels/registry-browe-2023
0 error(s)
pass  reproduce_browe_2023.ipynb  (10 s)
Mon Dec 21 11:10:31 UTC 2026
```

**Agent calls Bash**

```bash
python3 - <<'EOF'
import json
nb=json.load(open("executed/browe-2023/reproduce_browe_2023.ipynb"))
for c in nb["cells"]:
    t=(c.get("metadata",{}).get("tags") or [""])[0]
    if t in ("claim:fig7e-double-null-io-ratio","claim:fig8b-lpag-io-ratio","claim:fig3c-premotor-to-xii-reduced"):
        for o in c["outputs"]: print("".join(o.get("text","")))
EOF
```

```
I/O ChrMP459 (premotor to XIIn): mean 0.4713 +/- 0.0892 SEM (n = 5); paper 0.401 +/- 0.09: within tolerance (difference +0.07032)
I/O baseline: not deposited, so the I/O test cannot be run.
Transmission baseline: mean 89.57 +/- 4.34 SEM (n = 5); paper 89.57 +/- 4.34: within tolerance (difference -0.002)
Transmission ChrMP459: mean 57.62 +/- 13.7 SEM (n = 5); paper 57.62 +/- 13.69: within tolerance (difference -0.0028)
    transmission, two-tailed paired t-test: test = paired t, n = 5, t = 2.972, p = 0.04105, mean_diff = -31.95

HO-2:CSE null: mean 1.018 +/- 0.059 SEM (n = 6); paper 1.014 +/- 0.02: within tolerance (difference +0.004488)
HO-2 null, all 11 HO-2 null (the criterion's fallback): mean 0.7497 +/- 0.0528 SEM (n = 11)
       Student's: test = Student t, n = (11, 6), t = -3.198, p = 0.005986, mean_diff = 0.2688
       Welch's: test = Welch t, n = (11, 6), t = -3.394, p = 0.005167, mean_diff = 0.2688
HO-2 null, variant, Slice 1-7 of Figure 2D: mean 0.7416 +/- 0.0833 SEM (n = 7)
       Student's: test = Student t, n = (7, 6), t = -2.623, p = 0.02369, mean_diff = 0.2769
       Welch's: test = Welch t, n = (7, 6), t = -2.712, p = 0.02116, mean_diff = 0.2769

L-PAG: mean 1.141 +/- 0.119 SEM (n = 6); paper 1.01 +/- 0.03: OUTSIDE tolerance (difference +0.1314)
Per-slice L-PAG means: [1.014, 1.642, 1.249, 0.8, 0.975, 1.167]

HO-2 null, all 11 HO-2 null (the criterion's fallback): mean 0.7497 +/- 0.0528 SEM (n = 11)
       Student's: test = Student t, n = (11, 6), t = -3.498, p = 0.003238, mean_diff = 0.3917
       Welch's: test = Welch t, n = (11, 6), t = -3.013, p = 0.01947, mean_diff = 0.3917
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'EOF'
P="attempts/browe-2023-01.yaml"
s=open(P).read()
def rep(old,new):
    global s
    assert s.count(old)==1,old; s=s.replace(old,new)
rep("""    deposited, so the paired variant was not run.
  deviations:""","""    deposited, so the paired variant was not run. With each bin label read as the lower edge of its bin (bins 0.1
    to 0.4 at or below 0.5), reading (a) gives 14.23 +/- 2.17%, outside tolerance, and the outcome then rests on the
    deposited percentages alone, which the criterion accepts. Neither edge reading gives the '<50%' counts (equal in
    12 and 10 of 34 slices), and in 15 slices the '<50%' and '>50%' counts do not add up to the histogram total, so
    the measure and the bursts behind the deposited classification cannot be told from the files.
  deviations:""")
rep("""    pairing is by column. Slice 3 and 20d15000 are the same recording in both files; without 20d15000, p = 1.5e-06
    (n = 33).""","""    pairing is by column. Table 2's ChrMP.3 sheet holds the ChrMP459 values column for column in the same order,
    but no file holds identifiers that confirm the baseline pairing of the four slices with differing headers;
    without them p = 8.1e-06 (n = 30). Slice 3 and 20d15000 are the same recording in both files; without 20d15000,
    p = 1.5e-06 (n = 33).""")
rep("""    21.9% of untransmitted bursts; the per-slice median share at or below 0.5 is 0.50 over the 31 slices with
    failures.""","""    21.9% of untransmitted bursts; the per-slice median share at or below 0.5 is 0.50 over the 31 slices with
    failures. With each bin label read as the lower edge of its bin (bins 0.1 to 0.4), 51.2% of untransmitted and
    6.2% of transmitted bursts are at or below 0.5, and both readings still hold.""")
rep("""    amplitude part does not, so the claim is partially reproduced; the XIIn amplitude result sits on the threshold.""",
"""    amplitude part does not, so the claim is partially reproduced; the XIIn amplitude result sits on the threshold.
    The sheet's P-Value cell (U54) holds the typed number 0.0502, not a formula, so the sheet does not show which
    test gave it, and no test tried gives it from the stored values (Student's on values rounded to 4 decimals
    0.0501, asymptotic Mann-Whitney 0.0506, exact 0.0494). Leaving out one slice at a time moves Student's p from
    0.037 to 0.079.""")
rep("""    or below 0.5 (failure rate 0.623 and 0.136), so "many" holds under both readings; untransmitted bursts occur in
    14 of 15 bins above 0.5.""","""    or below 0.5 (failure rate 0.623 and 0.136), so "many" holds under both readings; untransmitted bursts occur in
    14 of 15 bins above 0.5. With each bin label read as the lower edge of its bin, 154 of 310 untransmitted bursts
    (49.7%) and 8.4% of transmitted ones are at or below 0.5, so reading (a) holds and (b) falls just short; the
    criterion needs one reading, and the outcome is the same.""")
rep("""    ratio in ChrMP459; its mean (0.471) is near the paper's 0.401, and Figure 3B has its own preBotC to premotor
    file with other values (mean 1.274).""","""    ratio in ChrMP459; its mean (0.471) is near the paper's 0.401, it has 35 failed cycles (I/O 0), and Figure 3B
    has its own preBotC to premotor file with other values (mean 1.274). The README describes it with the template
    used for every preBotC to XIIn I/O file, which fits the reading without establishing it; it feeds only a check
    of the ChrMP459 mean.""")
rep("""    HO-2:CSE null 1.018 (n = 6). The deposit does not mark the 7 HO-2 null slices; against all 11 HO-2 null slices
    of Figure 2D (0.7497) Student p = 0.0060, against the 7 columns headed Slice 1 to 7 (0.7416) p = 0.0237;
    Welch's 0.0052 and 0.0212. The outcome is the same under both readings. The paper's p = 0.003 is not matched
    exactly by either.
  deviations:
  - The 7 HO-2 null slices of the comparison are not identified; both readings were run (finding 6).""",
"""    HO-2:CSE null 1.018 (n = 6). The deposit does not mark the 7 HO-2 null slices; against all 11 HO-2 null slices
    of Figure 2D (0.7497), the criterion's fallback, Student p = 0.0060 (Welch 0.0052). A variant against the 7
    columns headed Slice 1 to 7 (0.7416) gives p = 0.0237 (Welch 0.0212); the transmission values argue against
    that subset, as only 2 of the 7 HO-2 null values of Figures 7F and 8C are among Figure 2E's. The paper's p =
    0.003 is not matched exactly by either. The deposited HO-2:CSE null SEM is 0.059 against the paper's 0.02,
    which suggests the 25 deposited cycles are not the paper's 120 s window.
  deviations:
  - The 7 HO-2 null slices of the comparison are not identified; the test is against all 11, as the criterion
    says, with the Slice 1 to 7 columns as a variant of this attempt's choosing (finding 6).""")
rep("""    L-PAG 1.141 +/- 0.119 (n = 6) is larger than HO-2 null under both readings of the subset (all 11, Student p =
    0.0032; Slice 1 to 7, p = 0.0167; Welch 0.0195 and 0.0217), but outside 1.01 +/- 0.03; per-slice means range
    from 0.800 to 1.642. The deposited n is 6.
  deviations:
  - The per-slice I/O mean is over the 25 deposited cycles, not the whole window; the 7 HO-2 null slices are not
    identified and both readings were run.""",
"""    L-PAG 1.141 +/- 0.119 (n = 6) is larger than HO-2 null (all 11, the criterion's fallback, Student p = 0.0032,
    Welch 0.0195; Slice 1 to 7 variant, p = 0.0167 and 0.0217), but outside 1.01 +/- 0.03; per-slice means range
    from 0.800 to 1.642. The deposited n is 6. The deposited SEM is 0.119 against the paper's 0.03, which suggests
    the 25 deposited cycles per slice are not the paper's 120 s window and may explain the mean.
  deviations:
  - The per-slice I/O mean is over the 25 deposited cycles, not the whole window; the 7 HO-2 null slices are not
    identified, so the test is against all 11 with the Slice 1 to 7 columns as a variant.""")
rep("""    field to the XIIn, but the deposit does not hold it (45 workbooks against the 46 the README lists, and the
    README's file count says 47).""","""    field to the XIIn, but the deposit does not hold it (45 workbooks against the 46 the README lists; the
    README's file count of 47 counts the README with the 46).""")
rep("""    The README contradicts the files or the paper in several places. It gives a file count of 47 (46 are
    deposited); says""","""    The README contradicts the files or the paper in several places. It gives a file count of 47, which includes
    the Figure 3C baseline I/O file that is not deposited (46 files are); says""")
open(P,"w").write(s)
EOF
date -u
```

```
Mon Dec 21 11:10:57 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ver.py <<'PYEOF'
import textwrap
R=[
("fig1a-ho2-in-chat-neurons","blocked","Only immunohistochemistry images could test this. Dryad's file list (I queried it) has 45 xlsx files and README.docx, and no images.","No change. The notebook's text for this claim now says the README's table of contents lists 46 workbooks, 45 of them deposited (problem 8)."),
("fig1b-subnetwork-chrmp","reproduced","The deposited per-slice percentages (Figure 5A '<50%' rows) give 19.43 +/- 3.37 against the paper's 19.43. Reading (a), by area, gives 17.57, also within tolerance. (Problem 5) Treating the bin label as the upper edge is reasonable, since there is no \"0\" bin. (Problem 6) Figure 5A's '<50%' counts do not match the area-bin counts, which differ per slice by -29 to +7 points. The notebook never establishes what measure the deposited classification uses.","The lower-edge reading of the bins is now run: reading (a) gives 14.23%, outside tolerance, so the outcome rests on the deposited percentages, which the criterion accepts. A per-slice table now sets the '<50%' and '>50%' counts against the histogram counts at or below 0.4 and 0.5 and the histogram total: neither edge reading gives the '<50%' counts, and in 15 slices the counts do not add up to the histogram total, so the classification's measure cannot be told from the files (the formulas were checked; these cells are typed numbers). The raw layouts of the Figure 1F, 2F and 5A files are printed in the data check. Outcome unchanged."),
("fig1c-irs-prebotc-chrmp","reproduced","0.279 to 0.406, paired t p = 0.0206, both means within tolerance. The deposited baseline SEM is 0.039, so the paper's \"0.39\" is a misprint, as the claims file assumed.","No change."),
("fig1c-irs-xii-chrmp-unchanged","reproduced","p = 0.701, the same as the paper.","No change."),
("table1-chrmp-frequency-amplitude","partially_reproduced","XIIn frequency p = 0.0436 (paper 0.044). The other three are p >= 0.14. All means are within tolerance. This is the partial pattern the criterion names.","No change."),
("fig1d-io-ratio-chrmp","reproduced","1.073 to 0.596, p = 8e-7, both within tolerance. Means are over at most 25 deposited cycles, a deviation the claims file allows. (Problem 2) Baseline and ChrMP459 I/O slices are paired by column position even where the headers differ. Nothing checks that these are the same slice. With p = 8e-7 the result does not change.","The cell now prints the baseline and ChrMP459 headers next to the Table 2 ChrMP.3 column holding the same values and the Figure 1E row. Table 2 confirms the ChrMP459 column order but has no baseline, and Figure 1E has no identifiers and its values are not the share of non-zero deposited cycles, so the pairing of the four slices with differing headers cannot be confirmed from the files. Without those four slices p = 8.1e-06 (n = 30). Outcome unchanged."),
("fig1e-transmission-chrmp","reproduced","94.13 to 75.10, p = 6e-7, exact means.","No change."),
("fig1f-failures-across-burst-areas-chrmp","reproduced","Readings (a) and (b) of \"many\" both hold: 57.4% of untransmitted bursts against 9.2% of transmitted are at or below 0.5. \"A range\" holds: failures fall in 15 of 15 bins above 0.5. (Problem 5) Under the lower-edge reading neither fig1f nor fig2f changes.","The lower-edge reading is now run: 51.2% of untransmitted and 6.2% of transmitted bursts are at or below 0.5, so both readings still hold. Outcome unchanged."),
("table1-ho2-null-frequency-amplitude","partially_reproduced","Frequency holds (Student p = 0.0006 for both regions). XIIn amplitude gives Student p = 0.04984 and Welch p = 0.020, both below 0.05, so the amplitude claim of absence fails under the criterion. (Problem 1) The sheet's own P-Value row prints 0.0502, which neither test reproduces, and the notebook does not look into why. The verdict depends on a difference in the fourth decimal place.","The workbook is now read with formulas: the P-Value cell U54 holds the typed number 0.0502, not a formula, while the Average and SE rows are formulas, so the sheet does not show which test gave it. The cell now runs other tests on the stored values (asymptotic Mann-Whitney 0.0506 and 0.0480 with and without continuity correction, exact 0.0494, Student's on values rounded to 4, 3 and 2 decimals 0.0501, 0.0498 and 0.0419) and Student's test leaving out one slice at a time (0.037 to 0.079). None gives 0.0502. The outcome follows the criterion's two readings, both below 0.05, and the notes and conclusion now say that the amplitude part sits on the threshold. Outcome unchanged."),
("fig2b-irs-prebotc-ho2-null","partially_reproduced","Student p = 0.036 with HO-2 null higher, but both means are outside tolerance: wild-type 0.223 against 0.323, HO-2 null 0.386 against 0.419.","No change."),
("fig2c-irs-xii-ho2-null","reproduced","Student p = 0.0178, both means within tolerance.","No change."),
("fig2d-io-ratio-ho2-null","partially_reproduced","p = 1e-6 in the stated direction, but the wild-type mean is 1.087 against 1.023 +/- 0.03.","No change. The I/O gap counts now printed in the data check show that the wild-type slices of Figure 2D have almost no zero cycles, and that missing cells are at the ends of the columns."),
("fig2e-transmission-ho2-null","reproduced","98.21 against 64.11, p = 1e-7, exact means.","No change."),
("fig2f-failures-across-burst-areas-ho2-null","reproduced","Reading (a) 0.571 against 0.112, reading (b) 0.571, failures in 14 of 15 bins above 0.5. (Problem 5) Under the lower-edge reading, reading (b) for fig2f falls to 154/310 = 0.497, but reading (a) still holds.","The lower-edge reading is now run in the notebook: 154 of 310 (0.497) against 0.084 of transmitted bursts, so (a) holds and (b) falls just short; the criterion needs one reading. Outcome unchanged."),
("fig3b-premotor-transmission-unchanged","reproduced","I/O p = 0.373 (paper 0.816) and transmission p = 0.312, both >= 0.05. Means are within tolerance.","No change."),
("fig3c-premotor-to-xii-reduced","partially_reproduced","The transmission part holds: p = 0.041, exact means. The I/O part is blocked (data_missing): the README lists a baseline I/O file that is not on Dryad, which I confirmed from the API file list. (Problem 4) The file named \"preBotC - premotor IO Ratio ChrMP\" is assumed to hold premotor-to-XIIn values. The reasoning is plausible (35 zero cycles, values differ from the Figure 3B file) but unverified, and it only feeds a mean check.","The README's descriptions of the Figure 3C and 3B I/O files are now printed. The Figure 3C file is described with the template used for every preBotC to XIIn I/O file and the Figure 3B file as preBotC and premotor, which fits the reading without establishing it; the notebook and the deviation now say so. Outcome unchanged."),
("fig4a-drive-current-chrmp","reproduced","p = 0.0037, exact means.","No change."),
("fig4b-action-potentials-chrmp","reproduced","p = 3e-5, exact means.","No change."),
("fig4c-rheobase-inspiratory-chrmp","reproduced","p = 0.0071, exact means. It still holds without the 3 duplicated rows (p = 0.017).","No change."),
("fig4s1-rheobase-noninspiratory-chrmp","reproduced","p = 0.0117, exact means.","No change."),
("fig5b-subnetwork-disinhibition","reproduced","Student p = 0.0197, means 19.43 and 6.72.","No change."),
("fig5c-irs-disinhibition","reproduced","Student p = 0.0193, means within tolerance.","No change."),
("fig6a-cse-in-chat-neurons","blocked","No images in the archive (API file list).","No change."),
("fig6b-h2s-xii-ho2-null","reproduced","Dunnett p = 2e-7 for HO-2 null XIIn and 0.88 for inferior olive, exact means.","No change."),
("fig6d-nahs-transmission","reproduced","All four means within tolerance and falling with dose. The deposit has n = 9 at 100 uM.","No change."),
("fig6e-nahs-io-ratio","reproduced","All means within tolerance and every NaHS mean below control. The ANOVA (p = 0.071) is reported only; the paper gives no p.","No change."),
("fig7b-corm3-io-ratio","reproduced","0.651 to 1.056, p = 0.0092, both within tolerance.","No change."),
("fig7c-corm3-transmission","reproduced","p = 0.031 (paper 0.020), exact means.","No change."),
("fig7e-double-null-io-ratio","reproduced","HO-2:CSE null mean 1.018 is within tolerance. Against all 11 HO-2 null slices p = 0.006; against the \"Slice 1-7\" variant p = 0.024. (Problem 3) The \"Slice 1-7 of Figure 2D\" subset is the notebook's own pick. Cell 15 argues against it. The fallback the criterion prescribes (all 11) was also run. (Problem 7) The deposited SEM is 0.059 against 0.02 in the paper. This suggests the 25 deposited cycles are not the paper's 120 s window. The notebook does not discuss it.","The test against all 11 HO-2 null slices is now labelled the criterion's fallback and leads the conclusion; the Slice 1 to 7 columns are labelled a variant of this attempt's choosing, with the evidence against them stated. The conclusion and notes now give the deposited SEM against the paper's. Outcome unchanged."),
("fig7f-double-null-transmission","reproduced","p = 0.00073 (paper 0.0007), mean 91.57.","No change."),
("fig8b-lpag-io-ratio","partially_reproduced","p < 0.05 under both subset readings, but the L-PAG mean is 1.141 against 1.01 +/- 0.03. (Problem 7) The deposited SEM is 0.119 for L-PAG I/O against 0.03 in the paper.","As for fig7e-double-null-io-ratio: all 11 is now the main comparison and Slice 1 to 7 a variant, and the conclusion and notes give the deposited SEM against the paper's, as a likely reason for the mean outside tolerance. Outcome unchanged."),
("fig8c-lpag-transmission","reproduced","p = 5.9e-5, mean 95.92.","No change."),
("fig8e-lpag-drive-current","reproduced","Mann-Whitney p = 0.00067 matches 0.0007, and Student p = 0.046. Exact means.","No change."),
("fig8s1-prebotc-not-rescued","partially_reproduced","Subnetwork part holds: Dunnett p = 0.25 and 0.40, with both treated groups lower. The IrS AMP part is blocked (data_missing): the archive's only Figure 8 supplement file holds subnetwork data alone.","No change."),
("fig9a-apamin-drive-current","reproduced","Exact Wilcoxon p = 0.03125 matches the paper (paired t p = 0.135). Exact means.","No change."),
("fig9b-apamin-action-potentials","reproduced","Wilcoxon p = 0.0156 and paired t p = 0.013, means within tolerance.","No change."),
("fig9c-apamin-rheobase","reproduced","Wilcoxon p = 0.0156 matches (paired t p = 0.11), exact means.","No change."),
("fig9s1c-tolbutamide-network","reproduced","Transmission p = 0.76 and I/O p = 0.0032 (paper 0.83 and 0.037). All means within tolerance.","No change."),
("fig9s1def-tolbutamide-neurons","reproduced","Wilcoxon p = 0.375, 0.125 and 0.219, identical to the paper, with exact means.","No change."),
("table2-chrmp-and-ho2-null-alike","reproduced","Frequency Student p = 0.0002 with HO-2 null faster. The six absences have Student p from 0.097 to 0.84. HO-2 null subnetwork (16.70) and IrS under reading (a) (0.386) are within tolerance.","No change."),
]
def fold(key,text,ind):
    w=textwrap.wrap(text,110-ind-2,break_long_words=False,break_on_hyphens=False)
    return f"{' '*ind}{key}: >-\n"+"".join(f"{' '*(ind+2)}{l}\n" for l in w)
out="verifications:\n- date: '2026-12-21'\n  kind: agent\n  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)\n"
out+=fold("reviewed","The first executed notebook with the conclusion cells and the summary removed, the helper module and the claims file, with the paper's full text. The verifier queried Dryad's file list for the blocked claims and parts, and tested the helpers io_means, burst_area_bins, sub_sheet, duplicate_columns and wilcoxon_exact on small hand-built inputs. It had no attempt record. Its report is transcripts/browe-2023/verifier-1-report.md. Other points of the report: the notebook said the README lists 47 workbooks, where its table of contents lists 46 and the file count of 47 includes the README (problem 8; the notebook and findings 3 and 10 are corrected); the data-integrity variants were found correct (problem 9). The outputs it asked for are added in a new data-check cell (raw layouts of the Figure 1F, 2F and 5A files and of Table 1's 'Cummulative XIIn' sheet with formulas; per-slice counts of empty, N/A, zero and non-zero cells in every I/O file, which show missing cells only at the ends of columns, 2 in all; the README descriptions of the Figure 3C, 7E, 7F, 8B and 8C files) and in the claim cells named in the results.",2)
out+="  results:\n"
for c,o,r,resp in R:
    out+=f"  - claim: {c}\n    agrees: true\n    outcome: {o}\n"+fold("reason",r,4)+fold("response",resp,4)
open("attempts/browe-2023-01.yaml","a").write(out)
PYEOF
grep -n "^verifications" attempts/browe-2023-01.yaml; python3 $TMPDIR/ver.py; tail -5 attempts/browe-2023-01.yaml; python3 -c "import yaml;d=yaml.safe_load(open('attempts/browe-2023-01.yaml'));print(len(d['verifications'][0]['results']), len(d['outcomes']))"
```

```
reason: >-
      Frequency Student p = 0.0002 with HO-2 null faster. The six absences have Student p from 0.097 to 0.84.
      HO-2 null subnetwork (16.70) and IrS under reading (a) (0.386) are within tolerance.
    response: >-
      No change.
40 40
```

**Agent calls Bash**

```bash
python3 - <<'EOF'
P="attempts/browe-2023-01.yaml"; s=open(P).read()
import re
n=s.count("(the formulas were checked;")
print(n)
EOF
grep -n "formulas were" -A2 attempts/browe-2023-01.yaml
```

```
1
691:      total, so the classification's measure cannot be told from the files (the formulas were checked; these
692-      cells are typed numbers). The raw layouts of the Figure 1F, 2F and 5A files are printed in the data
693-      check. Outcome unchanged.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/browe-2023-01.yaml",
 "old_string": "      total, so the classification's measure cannot be told from the files (the formulas were checked; these\n      cells are typed numbers). The raw layouts",
 "new_string": "      total, so the classification's measure cannot be told from the files. The raw layouts"
}
```

```
The file attempts/browe-2023-01.yaml has been updated successfully. (note: the file had been modified on disk since you last read it — the edit applied cleanly, but the file contains other changes not in your context. Read it before edits that depend on surrounding content.)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/browe-2023/README.md",
 "old_string": "1C; Figure 9 neurons against Figure 4); repeated rows and I/O columns.",
 "new_string": "1C; Figure 9 neurons against Figure 4); repeated rows and I/O columns; the raw layouts of the burst-area and\nTable 1 sheets, with formulas; and the empty, \"N/A\" and zero cells of every I/O file."
}
```

```
The file entries/browe-2023/README.md has been updated successfully.
```

**Agent calls Bash**

```bash
git diff | grep "^+" | grep -n "—\|rather\|: [a-z]" | grep -v "^\S*+\s*-\? *[a-z_]*: " | head; git diff | grep "^+" | grep -c "—"; python tools/entry.py all entries/browe-2023 2>&1 | tail -3; python tools/entry.py check entries/browe-2023 2>&1 | tail -3; date -u
```

```
49:+    transcripts/browe-2023/verifier-1-report.md. Other points of the report: the notebook said the README
77:+      The lower-edge reading of the bins is now run: reading (a) gives 14.23%, outside tolerance, so the
132:+      at or below 0.5. "A range" holds: failures fall in 15 of 15 bins above 0.5. (Problem 5) Under the
146:+      The workbook is now read with formulas: the P-Value cell U54 holds the typed number 0.0502, not a
157:+      Student p = 0.036 with HO-2 null higher, but both means are outside tolerance: wild-type 0.223 against
204:+      The transmission part holds: p = 0.041, exact means. The I/O part is blocked (data_missing): the README
327:+      As for fig7e-double-null-io-ratio: all 11 is now the main comparison and Slice 1 to 7 a variant, and the
349:+      blocked (data_missing): the archive's only Figure 8 supplement file holds subnetwork data alone.
403:+    "Raw layouts of the files whose parsing the analysis depends on: the first rows and the column-0 labels of the\n",
413:+   "execution_count": null,
0
Installed kernelspec registry-browe-2023 in executed/browe-2023/.venv/share/jupyter/kernels/registry-browe-2023
0 error(s)
pass  reproduce_browe_2023.ipynb  (10 s)
0 error(s)
Mon Dec 21 11:12:16 UTC 2026
```

**Agent calls Bash**

```bash
git status --short; git diff | grep "^+" | grep -ci "rather"
```

```
M attempts/browe-2023-01.yaml
 M entries/browe-2023/README.md
 M entries/browe-2023/reproduce_browe_2023.ipynb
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
0
```

**Agent**

No outcomes changed. The verifier agreed with all 40, and after re-running the entry they stand at 31 reproduced, 7 partially reproduced and 2 blocked. `python tools/entry.py all entries/browe-2023` and `check` both pass, and every printed number is the same as before.

**Added or corrected, by verifier point:**
1. **The 0.0502 in Table 1:** I read the workbook with its formulas. The P-Value cell (U54) is a number someone typed in, not a formula, so the sheet doesn't show which test produced it. I tried other tests on the stored values:
   - Mann-Whitney: 0.0506 (approximate) and 0.0494 (exact).
   - Student's t-test on values rounded to 4, 3 and 2 decimals: 0.0501, 0.0498 and 0.0419.
   - Student's t-test leaving out one slice at a time: 0.037 to 0.079.

   None gives 0.0502. The outcome stays partially reproduced because both of the criterion's tests are below 0.05, and the notes now say the result sits on the threshold.
2. **Slice pairing in Figure 1D:** the notebook now prints a table of the baseline headers, the ChrMP459 headers, the matching Table 2 ChrMP.3 column and the Figure 1E row. Table 2 confirms the ChrMP459 column order. No file can confirm the baseline pairing of the four slices whose headers differ. Without them, p = 8.1e-06 (n = 30).
3. **Figures 7E and 8B:** the test against all 11 HO-2 null slices is now labelled as the criterion's fallback. The "Slice 1–7" subset is labelled as this attempt's own variant, with the evidence against it.
4. **Figure 3C file:** the notebook now prints the README's descriptions of that file and the Figure 3B ones. They fit the reading but don't establish it, and the deviation says so.
5. **Bin edges:** the other reading of the bins (label as the lower edge) is now run.
   - Figure 1F: both readings of "many" still hold (51.2%).
   - Figure 2F: reading (b) falls just short at 154/310, and reading (a) still holds, which is enough under the criterion.
   - Figure 1B: the area reading drops to 14.23%, outside tolerance. The outcome rests on the deposited percentages, which the criterion accepts.
6. **The '<50%' classification:** a per-slice table compares the '<50%' counts with the histogram counts. Neither bin-edge reading reproduces them. In 15 of 34 slices the '<50%' and '>50%' counts don't even add up to the histogram total, so what the deposited classification measures can't be told from the files.
7. **SEMs:** the conclusions and notes for Figures 7E and 8B now give the deposited SEMs (0.059 and 0.119) against the paper's (0.02 and 0.03).
8. **File count:** the README's 47 includes the README itself. I fixed the wording in the fig1a text and in findings 3 and 10.
9. **Outputs the verifier asked for:** a new data-check cell prints:
   - the raw layouts of the Figure 1F, 2F and 5A files;
   - Table 1's 'Cummulative XIIn' sheet with its formulas;
   - per-slice counts of empty, "N/A", zero and non-zero cells in every I/O file (only 2 missing cells fall inside a column; the rest are at the ends);
   - the README descriptions of the Figure 3C, 7E, 7F, 8B and 8C files.

The round is recorded under `verifications` in `attempts/browe-2023-01.yaml`, with the verifier's reasons and my responses for all 40 claims. I also added one sentence to the entry's `README.md` listing the new checks.

**Not done, and why:**
- The verifier found no place where the claims file misreads the paper, so `questions/browe-2023.yaml` is unchanged.
- No finding is newly rated `critical` and none was added, so the finding numbers still point at the same findings.
- Nothing is committed, as instructed.

## End of run

48 turns, 7 minutes, $2.98 at API prices, result: success.
