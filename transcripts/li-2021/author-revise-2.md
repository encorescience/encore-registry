# li-2021 · author-revise-2 · run 50714555917

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/li-2021/verifier-2-report.md; ls entries/li-2021 transcripts/li-2021 questions/ | head -50
```

```
Mon Dec 21 02:41:12 UTC 2026
# Verifier report, round 2: Li et al. 2021 (eLife 10:e67638), Dryad 8931zcrq7 v124618

The claims file has 47 claims. The attempt record gives 37 reproduced, 2 partially reproduced, 1 not reproduced and 7 blocked (data_missing). Cell 151 agrees.

## 1. Outcomes and assumptions

I agree with all 47 stated outcomes. Each one matches the printed outputs of its claim cell (cells 20 to 145) and the criterion in the claims file.

Four outcomes carry `assumed: true`. Each assumption is stated, and each is reasonable:
- **fig2e and fig3h.** Both rest on the pooled-covariance Tukey test. That form gives the printed post hoc p values 0.033/0.975 (cell 65) and 0.046/0.307 (cell 82). The unpooled alternatives (0.162 and 0.183) are stated.
- **figs5-2.** Calling this outcome partial is the author's own rule, and the record says so as a deviation. On substance I reach the same outcome (cell 129).
- **fig6eh.** This outcome is judged under reading A1. A1 reproduces 52 of 60 printed F values and A2 reproduces 2 (cell 134). The A2 result (p = 0.0443) is stated.

No other outcome needs the flag:
- figs5-1 (T1), fig1h (G1) and the photometry claims (W3) pass under the criterion's "under one reading".
- fig6fg is now judged under both A1 and A2 (cell 142).
- The other Tukey-based outcomes hold under the unpooled variant too (cells 29, 35, 62, 68, 79, 85, 88).

## 2. Conclusions, Summary, README and notes against the outputs
[... 107 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "" docs/protocol.md | sed -n '1,400p' | grep -n -i -E "step 6|hand over|verification|round 2|proposed|findings|severity" | head -60; wc -l docs/protocol.md
```

```
78:78:     number when the full text is available. Cover the paper's main findings,
160:160:     its own findings, from its analysis of those data. Its findings on
181:181:paper's main findings each have a claim. The checker corrects what it can
190:190:not say what the paper says (author, step 1.6, and "Hand over for
191:191:verification"). A method detail the claims file lacks is not asked: the author
205:205:(step 6).
234:234:   version too, and record which versions have it (step 5, `findings`): a
255:255:     claims are the registry's checks, not findings of the paper, so the
304:304:     (step 6; see also chance levels, under "Record the attempt").
354:354:     claims file (reader, step 6), and a later run, `author-answers`,
819 docs/protocol.md
```

**Agent calls Bash**

```bash
sed -n 360,819p docs/protocol.md
```

```
and the next attempt's author reads it with the paper.

- A method detail a note gives is used like one taken from the paper. The
  deviation, or the notebook, cites the note's issue in place of a passage.
- Code a note links may be read like the paper's own code.
- Data a note points to outside the paper's datasets are inputs, listed under
  `inputs`.
- A note does not change a claim's statement, expected values or criterion.
- A note that says what an outcome should be is not evidence. The claim is
  tested all the same.
- The record lists every note the attempt used under
  `provenance: author_notes`, so that a reader can see that the authors'
  input went into it.

### 2. Check the data against its description

Descriptive metadata is often wrong. For every quantity the analysis uses,
check the description against the values: units and ranges, sampling rates,
counts of subjects, sessions, trials and cells, the size of an arena, which
conditions exist. Show that every data stream shares the clock of the trial
[... 440 more lines not kept]
```

**Agent calls Bash**

```bash
wc -l attempts/li-2021-01.yaml entries/li-2021/*; grep -n -E "^[a-z_]+:|^  - id:|^- round|round:" attempts/li-2021-01.yaml | head -100
```

```
1089 attempts/li-2021-01.yaml
    48 entries/li-2021/README.md
    22 entries/li-2021/entry.yaml
   468 entries/li-2021/li2021.py
  2578 entries/li-2021/reproduce_li_2021.ipynb
     5 entries/li-2021/requirements.in
   216 entries/li-2021/requirements.lock.txt
  4426 total
1:schema_version: 3
2:id: li-2021-01
3:datasets:
9:paper: doi:10.7554/elife.67638
10:date: '2026-12-21'
11:entry: li-2021
12:provenance:
23:outcomes:
634:findings:
752:verifications:
```

**Agent calls Bash**

```bash
sed -n 634,1089p attempts/li-2021-01.yaml
```

```
findings:
- kind: other
  about: data
  severity: critical
  notebook: reproduce_li_2021.ipynb
  output: finding-fig2h-female-groups-shared
  statement: In Figure 2H (centre time) and the distance block of Figure 2 supplement 1F, the female mCherry
    and female eNpHR3.0 columns, which the paper describes as 8 different animals each, share 6 of 8 OFF
    and 4 of 8 ON centre-time values and 5 of 8 OFF and 5 of 8 ON distances, row for row; several of the
    others differ by whole amounts (1, 10, 1000, 2000, 3000). A comparison of the two female groups in
    these panels compares partly identical numbers.
- kind: other
  about: data
  severity: critical
  notebook: reproduce_li_2021.ipynb
  output: finding-fig2-s2-male-24h-is-female-control
  statement: In Figure 2 supplement 2, the allogrooming times of the 7 male eNpHR3.0 voles tested 24 h
    after light inhibition are, in order, the light-on allogrooming times of female mCherry voles 1 to
    7 in Figure 2D (5.382, 6.887, 5.495, 6.282, 6.434, 4.736, 5.593). The file labels them as the males'
    own values.
[... 436 more lines not kept]
```

**Agent**

Round 2 asks for text corrections, a fig2g caveat, a severity change on finding 12, and the review of the critical findings. No outcome changes. I'll look at the notebook cells involved.

**Agent calls Bash**

```bash
ls -la executed/li-2021/ 2>/dev/null; python - <<'EOF'
import json
nb=json.load(open('entries/li-2021/reproduce_li_2021.ipynb'))
for i,c in enumerate(nb['cells']):
    tags=c.get('metadata',{}).get('tags',[])
    src=''.join(c['source'])
    print(i,c['cell_type'],tags,src[:80].replace('\n',' | '))
EOF
```

```
total 392
drwxr-xr-x 3 runner runner   4096 Dec 21 02:18 .
drwxr-xr-x 3 runner runner   4096 Dec 21 02:41 ..
-rw-r--r-- 1 runner runner    307 Dec 21 02:18 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 21 02:18 .venv
-rw-r--r-- 1 runner runner 376882 Dec 21 02:18 reproduce_li_2021.ipynb
-rw-r--r-- 1 runner runner    161 Dec 21 02:18 result.json
0 markdown [] # Reproducing Li et al. (2021) from Dryad dataset 8931zcrq7 |  | **Paper.** Li L-F, 
1 code [] import time | import warnings |  | import numpy as np | import pandas as pd |  | import li20
2 markdown [] ## Data check |  | Every file, its SHA-256 compared with the digest in Dryad's publi
3 code ['sanity'] listed = L.listed_digests()   # Dryad's public file list for this version; a fai
4 code ['sanity'] rows = [] | def add(fig, label, vals, measure): |     vals = np.asarray(vals, float)
5 markdown [] Checks of the description against the values: |  | - **Counts.** The animals per gro
6 code ['sanity'] # Repeats that are the same animals shown twice (expected). | c2g = L.offon_sets(B
7 markdown [] The repeats above are expected: the same animals in a main figure and its supple
8 code ['finding-fig2h-female-groups-shared'] # Figure 2H (and its copy in Figure 2 supplement 1F): the female mCherry and fem
9 code ['finding-fig2-s2-male-24h-is-female-control'] # Figure 2 supplement 2: male eNpHR3.0 values 24 h after the light-on test, agai
10 code ['finding-open-field-values-recur'] from scipy import stats |  | # Open-field values recurring in different animals, gro
11 code ['finding-fig3-values-shared'] # Figure 3: values with six or more significant digits that two different animal
12 code ['finding-photometry-derived-values'] # Photometry: values in one block that are another block's values plus a whole n
[... 139 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
import json
nb=json.load(open('entries/li-2021/reproduce_li_2021.ipynb'))
ex=json.load(open('executed/li-2021/reproduce_li_2021.ipynb'))
def out(c):
    s=''
    for o in c.get('outputs',[]):
        if 'text' in o: s+=''.join(o['text'])
        elif 'data' in o and 'text/plain' in o['data']: s+=''.join(o['data']['text/plain'])
    return s
for i in [11,13,47,48,72,79,80,134,137,147,148,150]:
    print('=====',i); print(''.join(nb['cells'][i]['source']))
    if nb['cells'][i]['cell_type']=='code': print('--- out'); print(out(ex['cells'][i])[:6000])
EOF
```

```
<persisted-output>
Output too large (37.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cd258b28-deac-4998-9d5e-1f25836b28b4/tool-results/bo22mggo3.txt

Preview (first 2KB):
===== 11
# Figure 3: values with six or more significant digits that two different animals share.
long = pd.concat([L.chemo(B3[s]).assign(sheet=s) for s in B3] + [L.chemo(B3s2[s]).assign(sheet=s) for s in B3s2])
long["digits"] = long.value.map(lambda v: len(f"{abs(v):.10g}".replace(".", "").lstrip("0")))
dup = long[long.duplicated(["sheet", "value"], keep=False) & (long.digits >= 4)].sort_values(["sheet", "value"])
print(dup[["sheet", "treatment", "name", "value", "digits"]].to_string(index=False))
--- out
                        sheet treatment        name       value  digits
                    Figure 3G    Saline  Female_Gq2    6.704100       5
                    Figure 3G       CNO   Male_DIO3    6.704100       5
                    Figure 3G    Saline Female_DIO6    7.389000       4
                    Figure 3G    Saline Female_DIO7    7.389000       4
                    Figure 3I       CNO Female_DIO7    7.582780      10
                    Figure 3I       CNO   Male_DIO5    7.582780      10
                    Figure 3I    Saline  Female_GI6   11.417336       9
                    Figure 3I    Saline   Male_DIO3   11.417336       9
[... 15 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cd258b28-deac-4998-9d5e-1f25836b28b4/tool-results/bo22mggo3.txt",
 "offset": 20
}
```

```
20	Figure 3_figure supplement_2C    Saline   Male_DIO7 1674.030000       6
21	Figure 3_figure supplement_2C    Saline  Female_GI7 1858.720000       6
22	Figure 3_figure supplement_2C    Saline   Male_DIO5 1858.720000       6
23	Figure 3_figure supplement_2C       CNO Female_DIO6 3120.830000       6
24	Figure 3_figure supplement_2C       CNO   Male_DIO3 3120.830000       6
25	
26	===== 13
27	# The panels the integrity findings are about: each sheet as read (empty rows and columns dropped), then the values
28	# the loaders take from it, per group with the animal labels, so that the parsing can be checked against the sheet.
29	def raw(book, sheet):
30	    df = book[sheet].dropna(how="all").dropna(axis=1, how="all")
31	    print(f"--- {sheet}: sheet as read")
32	    print(df.to_string(na_rep=""))
33	
34	for book, sheet, block in [(B1, "Figure 1K", 0), (B1, "Figure 1L", 0), (B2, "Figure 2H", 0), (B1s4, "Figure_1_Supplemental_4E", 0),
35	                           (B1s4, "Figure_1_Supplemental_4F", 0), (B2s1, "Figure 2_Supple_2E", 1), (B2s1, "Figure 2_Supple_2F", 1)]:
36	    raw(book, sheet)
37	    print(f"--- {sheet}: parsed (block {block})")
38	    for b in L.offon_sets(book[sheet])[block]:
39	        print(pd.DataFrame({"animal": b["animals"], "off": b["off"], "on": b["on"]}).set_index("animal").T.to_string(), f"   <- {b['title']}")
[... 400 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
import json
nb=json.load(open('entries/li-2021/reproduce_li_2021.ipynb'))
ex=json.load(open('executed/li-2021/reproduce_li_2021.ipynb'))
def out(c):
    s=''
    for o in c.get('outputs',[]):
        if 'text' in o: s+=''.join(o['text'])
    return s
for i in [6,10]:
    print('=====',i); print(''.join(nb['cells'][i]['source'])); print('--- out'); print(out(ex['cells'][i]))
print(''.join(nb['cells'][71]['source'])); print(out(ex['cells'][71]))
EOF
cat entries/li-2021/README.md
```

```
===== 6
# Repeats that are the same animals shown twice (expected).
c2g = L.offon_sets(B2["Figure 2G"])[0]; c2e = L.offon_sets(B2s1["Figure 2_Supple_2E"])[0]
print("Figure 2G centre time equals the first block of Figure 2 supplement 1E:",
      all(np.allclose(a["off"], b["off"]) and np.allclose(a["on"], b["on"]) for a, b in zip(c2g, c2e)))
c2h = L.offon_sets(B2["Figure 2H"])[0]; c2f = L.offon_sets(B2s1["Figure 2_Supple_2F"])[0]
print("Figure 2H centre time equals the first block of Figure 2 supplement 1F:",
      all(np.allclose(a["off"], b["off"], equal_nan=True) and np.allclose(a["on"], b["on"], equal_nan=True) for a, b in zip(c2h, c2f)))
print("Figure 1 supplement 4 workbook holds a copy of the supplement 5 sheet:",
      L.day_after(B1s4["Figure_1_Supplemental_5"]).equals(L.day_after(B1s5["Figure_1_Supplemental_5"])))
print("Figure 5 supplement 1 workbook holds a copy of the supplement 2 sheet:",
      all(B5s1["Figure 5 figure supplement 2"].fillna(0).equals(B5s2["Figure 5 figure supplement 2"].fillna(0)) for _ in [0]))
h = L.groups(B1["Figure 1H"]); s5 = L.day_after(B1s5["Figure_1_Supplemental_5"])
for sex in ["Male", "Female"]:
    on = s5[(s5.sex == sex) & (s5.day == "on")].sort_values("animal").allogrooming_time.values
    print(f"Figure 1 S5 {sex} light-on allogrooming equals Figure 1H {sex} eNpHR3.0 to 0.01:",
          np.allclose(on, h[f"{sex}_eNPHR3.0"], atol=0.006))
d2 = L.groups(B2["Figure 2D"]); s22 = L.day_after(B2s2["Figure 2_figure supplement_2"])
for sex, col in [("Male", "Male_ENPHR3.0"), ("Female", "Female_eNPHR3.0")]:
    on = s22[(s22.sex == sex) & (s22.day == "on")].sort_values("animal")
[... 168 more lines not kept]
```

**Agent calls Bash**

```bash
ls /tmp/dryad/8931zcrq7/124618/ 2>&1 | head; cat executed/li-2021/.clean-run.json; cat executed/li-2021/result.json; ls executed/li-2021/.venv/bin | head
```

```
Figure_1_figure_supplement_4_source_data_1.xls
Figure_1_figure_supplement_5_source_data_1.xls
Figure_1_source_data_1.xls
Figure_2_figure_supplement_1_source_data_1.xls
Figure_2_figure_supplement_2_source_data_1.xlsx
Figure_2_source_data_1.xls
Figure_3_figure_supplement_2_source_data_1.xls
Figure_3_source_data_1.xls
Figure_4_figure_supplement_2_source_data_1.xls
Figure_4_source_data_1.xls
{
 "entry": "li-2021",
 "hash": "bc4f49613486035aeba0e2a6a1b84b7c04774c0dc181dde9d96be4c098058a9e",
 "finished": 1797819528,
 "results": [
  {
   "notebook": "reproduce_li_2021.ipynb",
   "ok": true,
   "seconds": 10,
   "sha256": "ca7aff9a3c713f2bd7e2b54cf4209a2e69625156c9e5f92d845c3e0314d35703"
[... 25 more lines not kept]
```

**Agent**

The full notebook runs in 10 seconds, so I can prototype directly. Testing a within-panel shared-value rule for the open-field panels:

**Agent calls Bash**

```bash
cd entries/li-2021 && ../../executed/li-2021/.venv/bin/python - <<'EOF' 2>&1 | grep -v Warning
import json
nb=json.load(open('reproduce_li_2021.ipynb'))
src="\n".join(''.join(nb['cells'][i]['source']) for i in [1,3,4,6,8,9,10,11,12] if nb['cells'][i]['cell_type']=='code')
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(src)
from scipy import stats
of["panel"] = of.where.str.split().str[0]
for kind in ["distance","centre"]:
    vals = pd.concat([of[of.kind == kind].off, of[of.kind == kind].on]).dropna()
    n=len(vals); lo,hi=vals.min(),vals.max()
    grid = np.linspace(lo - (hi - lo) * 0.2, hi + (hi - lo) * 0.2, 20001)
    q = 0.01*np.trapezoid(stats.gaussian_kde(vals.values)(grid) ** 2, grid)
    for p_, g in of[of.kind==kind].groupby("panel"):
        long_ = pd.concat([g[["where","off"]].rename(columns={"off":"v"}), g[["where","on"]].rename(columns={"on":"v"})]).dropna()
        m=len(long_)
        obs = sum(len(set(w))>1 and len(w)*(len(w)-1)//2 for v,w in long_.groupby("v")["where"])
        # pairs of cells that are in different animals with equal value
        cnt=0
        for v,w in long_.groupby("v")["where"]:
            w=list(w)
            cnt+=sum(1 for i in range(len(w)) for j in range(i+1,len(w)) if w[i]!=w[j])
        exp_=m*(m-1)/2*q
        print(kind,p_,m,cnt,round(exp_,2), stats.poisson.sf(cnt-1,exp_))
EOF
```

```
Traceback (most recent call last):
  File "<stdin>", line 7, in <module>
AttributeError: 'function' object has no attribute 'str'
```

**Agent calls Bash**

```bash
../../executed/li-2021/.venv/bin/python - <<'EOF' 2>&1 | grep -v Warning
import json
nb=json.load(open('reproduce_li_2021.ipynb'))
src="\n".join(''.join(nb['cells'][i]['source']) for i in [1,3,4,6,8,9,10,11,12] if nb['cells'][i]['cell_type']=='code')
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(src)
from scipy import stats
of["panel"] = of["where"].str.split().str[0]
for kind in ["distance","centre"]:
    vals = pd.concat([of[of.kind == kind].off, of[of.kind == kind].on]).dropna()
    n=len(vals); lo,hi=vals.min(),vals.max()
    grid = np.linspace(lo - (hi - lo) * 0.2, hi + (hi - lo) * 0.2, 20001)
    q = 0.01*np.trapezoid(stats.gaussian_kde(vals.values)(grid) ** 2, grid)
    for p_, g in of[of.kind==kind].groupby("panel"):
        long_ = pd.concat([g[["where","off"]].rename(columns={"off":"v"}), g[["where","on"]].rename(columns={"on":"v"})]).dropna()
        m=len(long_)
        cnt=0
        for v,w in long_.groupby("v")["where"]:
            w=list(w)
            cnt+=sum(1 for i in range(len(w)) for j in range(i+1,len(w)) if w[i]!=w[j])
        exp_=m*(m-1)/2*q
        print(kind,p_,m,cnt,round(exp_,2), stats.poisson.sf(cnt-1,exp_))
EOF
```

```
distance S1-4E 64 10 0.01 9.133223494528426e-29
distance S1-4F 62 2 0.01 2.2186001590673418e-05
distance S2-1E 64 6 0.01 1.7944710556626284e-16
distance S2-1F 60 10 0.01 2.4876790259016998e-29
centre 1K 64 7 0.91 4.61922549889743e-05
centre 1L 62 7 0.85 3.0982421973219485e-05
centre 2G 64 5 0.91 0.00244647125838418
centre 2H 60 10 0.8 1.4024548764909132e-08
```

**Agent calls Bash**

```bash
ls ../../paper/li-2021* ../../paper 2>/dev/null | head; grep -rn -o ".\{300\}0\.977.\{300\}" ../../paper/ | head -5
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -o "( G ) Quantification.\{700\}" ../../paper/10.7554-elife.67638.txt | sed -n 3p; grep -n -i "0.977\|0.991\|7.548\|7.550\|Dio (p" ../../attempts/li-2021-01.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd ../.. && sed -n 76,92p attempts/li-2021-01.yaml; sed -n 150,170p attempts/li-2021-01.yaml; sed -n 305,325p attempts/li-2021-01.yaml
```

```
notes: Interaction F(1, 14) = 22.959 (males) and 33.771 (females); eNpHR3.0 ratios fall from 0.289 to
    0.024 and 0.201 to 0.010 (Tukey p = 2.6e-05 and 1.6e-05); mCherry unchanged (Tukey p = 0.981 and 0.879,
    the printed values).
  deviations:
  - The paper says only that post hoc comparisons used Tukey (Methods, Data analysis). After a mixed ANOVA
    the Tukey tests use the multivariate standard error (the within-animal covariance pooled over groups,
    Tukey adjustment over all cells), assumed to be JASP's default; it gives the printed post hoc p values
    wherever they were compared (Figure 1J mCherry 0.981 and 0.879, Figure 1L eNpHR3.0 0.785, Figure 2E
    0.033 and 0.975, Figure 3G 0.002, 1, 0.991, 0.996, 0.977, Figure 3H 0.046 and 0.307). The unpooled
    variant is printed beside it.
- claim: fig1k-chr2-dr-no-open-field-change
  outcome: reproduced
  notebook: reproduce_li_2021.ipynb
  output: claim:fig1k-chr2-dr-no-open-field-change
  notes: Males light p = 0.384, interaction F(1, 14) = 2.266, p = 0.155; females light p = 0.568, interaction
    F = 2.192, p = 0.161, as printed. Four centre-time (OFF, ON) pairs of this panel and Figure 1L are
    each held by two animals (cell finding-open-field-values-recur). So this outcome shows that the deposit
  notebook: reproduce_li_2021.ipynb
  output: claim:figs1-5-dr-inhibition-not-lasting
  measured:
[... 39 more lines not kept]
```

**Agent**

Female Dio is printed as 0.977 and measured as 0.971, so the "as printed" wording and the Tukey deviation text both need correcting. Now I'll apply the record text fixes.

**Agent calls Bash**

```bash
python - <<'EOF'
p='attempts/li-2021-01.yaml'
s=open(p).read()
reps=[
("""    wherever they were compared (Figure 1J mCherry 0.981 and 0.879, Figure 1L eNpHR3.0 0.785, Figure 2E
    0.033 and 0.975, Figure 3G 0.002, 1, 0.991, 0.996, 0.977, Figure 3H 0.046 and 0.307). The unpooled
    variant is printed beside it.""",
"""    wherever they were compared (Figure 1J mCherry 0.981 and 0.879, Figure 1L eNpHR3.0 0.785, Figure 2E
    0.033 and 0.975, Figure 3G 0.002, 1, 0.991 and 0.996, Figure 3H 0.046 and 0.307), except the Figure
    3G female Dio test, which gives 0.971 where the legend prints 0.977. The unpooled variant is printed
    beside it.""", None),
("""    (Tukey p = 0.00186 and 6.8e-04, printed 0.002 and < 0.001); Gq p = 1 and 0.996, Dio p = 0.991 and
    0.971, as printed.""",
"""    (Tukey p = 0.00186 and 6.8e-04, printed 0.002 and < 0.001); Gq p = 1 and 0.996 and male Dio p = 0.991,
    as printed, and female Dio p = 0.971 against the printed 0.977.""",1),
("""female chasing time and frequency give t(7) = -7.550 and -8.072,
    the printed t values, which the legend prints with 14 df.""",
"""female chasing time and frequency give t(7) = -7.550 and -8.072,
    against the printed -7.548 and -8.072, which the legend prints with 14 df.""",1),
("which reproduces every printed post hoc p it was compared with;","which gives every printed post hoc p it was compared with to within 0.01;",1),
]
for a,b,n in reps:
    c=s.count(a); print(c)
    assert c>0 and (n is None or c==n)
    s=s.replace(a,b)
open(p,'w').write(s)
EOF
grep -n "8.072" paper/10.7554-elife.67638.txt | grep -o ".\{100\}8\.072.\{20\}"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -B2 -A3 "Was the JASP" attempts/li-2021-01.yaml
```

```
735-    assumed the multivariate (pooled covariance) form, which reproduces every printed post hoc p it was
736-    compared with; with an unpooled paired error the Figure 2E female ChR2 test gives p = 0.162 and the
737:    Figure 3H male Gi test p = 0.183 instead of 0.033 and 0.046. Was the JASP default (no pooled error
738-    term) used?
739-- kind: other
740-  about: data
```

**Agent calls Bash**

```bash
python - <<'EOF'
p='attempts/li-2021-01.yaml'
s=open(p).read()
reps=[
("""    wherever they were compared (Figure 1J mCherry 0.981 and 0.879, Figure 1L eNpHR3.0 0.785, Figure 2E
    0.033 and 0.975, Figure 3G 0.002, 1, 0.991, 0.996, 0.977, Figure 3H 0.046 and 0.307). The unpooled
    variant is printed beside it.""",
"""    wherever they were compared (Figure 1J mCherry 0.981 and 0.879, Figure 1L eNpHR3.0 0.785, Figure 2E
    0.033 and 0.975, Figure 3G 0.002, 1, 0.991 and 0.996, Figure 3H 0.046 and 0.307), except the Figure
    3G female Dio test, which gives 0.971 where the legend prints 0.977. The unpooled variant is printed
    beside it."""),
("""    (Tukey p = 0.00186 and 6.8e-04, printed 0.002 and < 0.001); Gq p = 1 and 0.996, Dio p = 0.991 and
    0.971, as printed.""",
"""    (Tukey p = 0.00186 and 6.8e-04, printed 0.002 and < 0.001); Gq p = 1 and 0.996 and male Dio p = 0.991,
    as printed, and female Dio p = 0.971 against the printed 0.977."""),
("""female chasing time and frequency give t(7) = -7.550 and -8.072,
    the printed t values, which the legend prints with 14 df.""",
"""female chasing time and frequency give t(7) = -7.550 and -8.072,
    against the printed -7.548 and -8.072, which the legend prints with 14 df."""),
("""form, which reproduces every printed post hoc p it was
    compared with;""","""form, which gives every printed post hoc p it was
    compared with to within 0.01;"""),
]
for a,b in reps:
    print(s.count(a)); assert s.count(a)
    s=s.replace(a,b)
open(p,'w').write(s)
EOF
```

```
10
1
1
1
```

**Agent calls Bash**

```bash
grep -n -A12 "claim: fig2g-chr2" attempts/li-2021-01.yaml | head -16; grep -n -A22 "^- claim: fig6cd" attempts/li-2021-01.yaml; grep -n "Three interaction\|6C and 6D\|15 of\|five values" attempts/li-2021-01.yaml
```

```
272:- claim: fig2g-chr2-acc-terminals-no-open-field-change
273-  outcome: reproduced
274-  notebook: reproduce_li_2021.ipynb
275-  output: claim:fig2g-chr2-acc-terminals-no-open-field-change
276-  notes: Light p = 0.374 and 0.826; interaction F(1, 14) = 0.501, p = 0.491 and 0.177, p = 0.681, as printed.
277-  deviations:
278-  - Tested on the per-animal values of the dataset.
279-- claim: figs2-2-acc-inhibition-not-lasting
280-  outcome: reproduced
281-  notebook: reproduce_li_2021.ipynb
282-  output: claim:figs2-2-acc-inhibition-not-lasting
283-  measured:
284-  - -10.4
--
910:  - claim: fig2g-chr2-acc-terminals-no-open-field-change
911-    agrees: true
577:- claim: fig6cd-dpat-rescues-consolation-sociability
578-  outcome: partially_reproduced
579-  notebook: reproduce_li_2021.ipynb
580-  output: claim:fig6cd-dpat-rescues-consolation-sociability
[... 20 more lines not kept]
```

**Agent**

Now the notebook edits: the fig2g flag rule in `integrity-by-claim`, and the text fixes in cells 48, 72, 80, 137 and 150.

**Agent calls Bash**

```bash
grep -n "15 of\|0.977\|7.550\|Three interaction\|five values\|6C and 6D\|another group" entries/li-2021/reproduce_li_2021.ipynb entries/li-2021/README.md entries/li-2021/li2021.py | cut -c1-250
```

```
entries/li-2021/reproduce_li_2021.ipynb:999:    "**Result: reproduced.** All eight one-tailed paired tests show higher values 24 h later, every p below 3e-04, and the six expected t values match (for example allogrooming time t(7) = -11.702 and -7.42
entries/li-2021/reproduce_li_2021.ipynb:1373:    "**Result: reproduced.** All eight one-tailed tests are significant (every p below 1e-04) and the five expected t values match (for example female allogrooming time t(7) = -10.400 against -10.404). The
entries/li-2021/reproduce_li_2021.ipynb:2252:    "**Result: partially reproduced.** Under the between-subjects reading (A1, the printed df) the post hoc pattern holds for both measures in both sexes: Veh + CNO is below Veh + Saline (Tukey p = 0.0116,
entries/li-2021/reproduce_li_2021.ipynb:2533:    "- In Figure 3, five values (four with 5 or more significant digits) are each held by two\n",
entries/li-2021/reproduce_li_2021.ipynb:2535:    "- In Figure 6, the male values of 6C and 6D and the female distances of Figure 6 supplement 2B do not give the printed\n",
entries/li-2021/reproduce_li_2021.ipynb:2542:    "15 of the 40 tested claims use a panel with such values (cell `integrity-by-claim`). For these an outcome of\n",
entries/li-2021/README.md:26:another group's values, open-field distances and centre times recur across animals and
entries/li-2021/README.md:29:notebook (tags `finding-...`). 15 of the 40 tested claims use such a panel (cell
entries/li-2021/README.md:31:that independent measurements support the claim. In Figure 6 the male values of 6C and 6D and the
```

**Agent calls Bash**

```bash
sed -n 1373p entries/li-2021/reproduce_li_2021.ipynb; grep -n -A8 "claim: figs2-2-acc" attempts/li-2021-01.yaml | sed -n 9,20p
```

```
"**Result: reproduced.** All eight one-tailed tests are significant (every p below 1e-04) and the five expected t values match (for example female allogrooming time t(7) = -10.400 against -10.404). The male tests use the 7 males the dataset holds and give t(6), as printed. The male values 24 h later for allogrooming time are the female mCherry light-on values of Figure 2D (cell `finding-fig2-s2-male-24h-is-female-control`), so the male allogrooming-time test compares the male light-on values with another group's data. So for that test this outcome shows that the deposit gives the printed statistics, not that independent measurements support the claim (cell `integrity-by-claim`).\n"
287-  - -7.344
--
915:  - claim: figs2-2-acc-inhibition-not-lasting
916-    agrees: true
917-    outcome: reproduced
918-    reason: All 8 significant; 5 expected t within tolerance. The male 24 h data are compromised (problem
919-      1).
920-    response: Added the cell integrity-by-claim, which names for each tested claim the panels it uses
921-      that hold anomalous values, and a sentence in the notebook result and the record notes saying that
922-      the outcome shows the deposit gives the printed statistics, not that independent measurements support
923-      the claim. Outcome unchanged.
```

**Agent**

Those are fine. Now editing the notebook cells:

**Agent calls Bash**

```bash
python - <<'EOF'
import json
p='entries/li-2021/reproduce_li_2021.ipynb'
nb=json.load(open(p))
C=nb['cells']
def src(i): return ''.join(C[i]['source'])
def setsrc(i,t):
    lines=t.split('\n'); C[i]['source']=[l+'\n' for l in lines[:-1]]+[lines[-1]] if lines[-1] else [l+'\n' for l in lines[:-1]]
def rep(i,a,b):
    t=src(i); assert t.count(a)==1,(i,a); setsrc(i,t.replace(a,b))
rep(48,"The female chasing tests give t(7) = -7.550 and -8.072, the printed t values with 7 df where the legend prints 14.",
    "The female chasing tests give t(7) = -7.550 and -8.072 against the printed -7.548 and -8.072, which the legend prints with 14 df.")
rep(72,"the printed values.","the printed values. Five centre-time values of this panel are each held by two different animals of the panel, where its 2,016 pairs of values give about 0.9 by chance (cell `integrity-by-claim`; the panel is the first block of Figure 2 supplement 1E, listed in cell `parsing-listing`), so this outcome shows that the deposit gives the printed statistics, not that independent measurements support the claim.")
rep(80,"Gq (p = 1 and 0.996) and Dio (p = 0.991 and 0.971) do not change, the printed values.",
    "Gq (p = 1 and 0.996) and Dio (p = 0.991 and 0.971) do not change, the printed values apart from female Dio, printed as 0.977.")
rep(137,"Three interaction F values match (4.789, 4.319, 5.437 against 4.680, 4.320, 5.437);",
    "Two interaction F values are the printed ones (4.319 and 5.437 against 4.320 and 5.437) and a third is within tolerance but not equal to the printed value (4.789 against 4.680);")
rep(148,"""        anom.setdefault(p_, f"(OFF, ON) {kind} pairs shared with another animal (finding-open-field-values-recur)")
""","""        anom.setdefault(p_, f"(OFF, ON) {kind} pairs shared with another animal (finding-open-field-values-recur)")
# Single open-field values held by two different animals within one panel, against the count expected by chance under
# the values' own density (Scott bandwidth, as in finding-open-field-values-recur). A panel is named when the Poisson
# probability of so many is below 0.01.
print("open-field values held by two different animals within one panel:")
of["panel"] = of["where"].str.split().str[0]
for kind in ["distance", "centre"]:
    vals = pd.concat([of[of.kind == kind].off, of[of.kind == kind].on]).dropna()
    grid = np.linspace(vals.min() - (vals.max() - vals.min()) * 0.2, vals.max() + (vals.max() - vals.min()) * 0.2, 20001)
    q = 0.01 * np.trapezoid(stats.gaussian_kde(vals.values)(grid) ** 2, grid)   # chance that two values coincide
    for p_, g in of[of.kind == kind].groupby("panel"):
        cells = pd.concat([g[["where", "off"]].rename(columns={"off": "v"}), g[["where", "on"]].rename(columns={"on": "v"})]).dropna()
        shared = [(v, sorted(set(w))) for v, w in cells.groupby("v")["where"] if len(set(w)) > 1]
        n_obs = sum(sum(1 for i, a in enumerate(w) for b in list(w)[i + 1:] if a != b) for _, w in cells.groupby("v")["where"])
        n_exp = len(cells) * (len(cells) - 1) / 2 * q
        pp = stats.poisson.sf(n_obs - 1, n_exp)
        print(f"  {kind:8s} {p_:6s} {len(cells)} values; {n_obs} pairs of different animals share a value, {n_exp:.2f} expected, "
              f"P = {pp:.1e}" + (f"; e.g. {shared[0][0]} in {shared[0][1]}" if shared else ""))
        if pp < 0.01:
            anom.setdefault(p_, f"{n_obs} single {kind} values shared by two animals of the panel, {n_exp:.2f} expected (finding-open-field-values-recur)")
""")
t=src(150)
for a,b in [
("""- In Figure 3, five values (four with 5 or more significant digits) are each held by two
  different animals.""",
"""- In Figure 3, eight values are each held by two different animals: three in 3I (with 6 to 10
  significant digits), two in 3G (with 4 and 5) and three in Figure 3 supplement 2C (with 6)."""),
("""- In Figure 6, the male values of 6C and 6D and the female distances of Figure 6 supplement 2B do not give the printed
  F values (the 6D male values give none of them), while the between-subjects ANOVA reproduces the other 52 of the 60
  printed F values exactly.""",
"""- In Figure 6, the between-subjects ANOVA reproduces 52 of the 60 printed F values exactly. The 8 others are the male
  treatment 1 and interaction F of 6C (8.398 and 4.789 against 8.230 and 4.680, about 2 percent off), all three male F
  of 6D, and all three female distance F of Figure 6 supplement 2B."""),
("15 of the 40 tested claims","16 of the 40 tested claims"),
("""post hoc p it was compared with.""","""post hoc p it was compared with to within 0.01 (female Dio in Figure 3G gives 0.971 where
0.977 is printed)."""),
]:
    assert t.count(a)==1,a; t=t.replace(a,b)
setsrc(150,t)
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
EOF
git diff --stat; sed -n 1,12p entries/li-2021/reproduce_li_2021.ipynb | head -3; git diff entries/li-2021/reproduce_li_2021.ipynb | head -30
```

```
attempts/li-2021-01.yaml                | 60 +++++++++++++++++++--------------
 entries/li-2021/reproduce_li_2021.ipynb | 42 +++++++++++++++++------
 2 files changed, 66 insertions(+), 36 deletions(-)
{
 "cells": [
  {
diff --git a/entries/li-2021/reproduce_li_2021.ipynb b/entries/li-2021/reproduce_li_2021.ipynb
index eb431984..f11342de 100644
--- a/entries/li-2021/reproduce_li_2021.ipynb
+++ b/entries/li-2021/reproduce_li_2021.ipynb
@@ -996,7 +996,7 @@
    "id": "14de50a8",
    "metadata": {},
    "source": [
-    "**Result: reproduced.** All eight one-tailed paired tests show higher values 24 h later, every p below 3e-04, and the six expected t values match (for example allogrooming time t(7) = -11.702 and -7.423 against the printed -11.707 and -7.427). The female chasing tests give t(7) = -7.550 and -8.072, the printed t values with 7 df where the legend prints 14."
+    "**Result: reproduced.** All eight one-tailed paired tests show higher values 24 h later, every p below 3e-04, and the six expected t values match (for example allogrooming time t(7) = -11.702 and -7.423 against the printed -11.707 and -7.427). The female chasing tests give t(7) = -7.550 and -8.072 against the printed -7.548 and -8.072, which the legend prints with 14 df."
    ]
   },
   {
@@ -1321,7 +1321,7 @@
[... 16 more lines not kept]
```

**Agent**

Now the README:

**Agent calls Bash**

```bash
python - <<'EOF'
p='entries/li-2021/README.md'
s=open(p).read()
for a,b in [
("""the male 24 h values of Figure 2 supplement 2 are
another group's values,""","""the male 24 h allogrooming times of Figure 2
supplement 2 are another group's values,"""),
("15 of the 40 tested claims","16 of the 40 tested claims"),
("""In Figure 6 the male values of 6C and 6D and the
female distances of Figure 6 supplement 2B do not give the printed F values, while the other 52 of
the 60 printed F values come out exactly.""","""In Figure 6, 52 of the 60 printed F values come out
exactly. The other 8 are two of the three male F values of 6C (about 2 percent off), the three
male F values of 6D and the three female distance F values of Figure 6 supplement 2B."""),
]:
    assert s.count(a)==1,a; s=s.replace(a,b)
open(p,'w').write(s)
EOF
```

```
(Bash completed with no output)
```

**Agent**

Running the entry:

**Agent calls Bash**

```bash
date -u; python tools/entry.py all entries/li-2021 2>&1 | tail -15
```

```
Mon Dec 21 02:43:04 UTC 2026
Installed kernelspec registry-li-2021 in executed/li-2021/.venv/share/jupyter/kernels/registry-li-2021
0 error(s)
pass  reproduce_li_2021.ipynb  (8 s)
```

**Agent calls Bash**

```bash
python - <<'EOF'
import json
ex=json.load(open('executed/li-2021/reproduce_li_2021.ipynb'))
c=ex['cells'][148]
s=''.join(''.join(o.get('text','')) for o in c['outputs'])
print(s[:3000]); print(s[-800:])
for i in [136,145,151]:
    print('==',i, ''.join(''.join(o.get('text','')) for o in ex['cells'][i]['outputs'])[-1200:])
EOF
```

```
open-field values held by two different animals within one panel:
  distance S1-4E  64 values; 10 pairs of different animals share a value, 0.01 expected, P = 9.1e-29; e.g. 1844.73 in ['S1-4E Female_Dio 7#', 'S1-4E Male_ChR2 6#']
  distance S1-4F  62 values; 2 pairs of different animals share a value, 0.01 expected, P = 2.2e-05; e.g. 1754.93 in ['S1-4F Female_eNPHR3.0 1#', 'S1-4F Male_eNPHR3.0 2#']
  distance S2-1E  64 values; 6 pairs of different animals share a value, 0.01 expected, P = 1.8e-16; e.g. 2118.94 in ['S2-1E Female_ChR2 4#', 'S2-1E Male_Dio 6#']
  distance S2-1F  60 values; 10 pairs of different animals share a value, 0.01 expected, P = 2.5e-29; e.g. 1189.05 in ['S2-1F Female_Dio 6#', 'S2-1F Female_eNPHR3.0 6#']
  centre   1K     64 values; 7 pairs of different animals share a value, 0.91 expected, P = 4.6e-05; e.g. 11.93 in ['1K Female_ChR2 7#', '1K Male_ChR2 2#']
  centre   1L     62 values; 7 pairs of different animals share a value, 0.85 expected, P = 3.1e-05; e.g. 6.74 in ['1L Female_Dio 1#', '1L Female_eNPHR3.0 2#']
  centre   2G     64 values; 5 pairs of different animals share a value, 0.91 expected, P = 2.4e-03; e.g. 9.07 in ['2G Female_ChR2 4#', '2G Male_Dio 7#']
  centre   2H     60 values; 10 pairs of different animals share a value, 0.80 expected, P = 1.4e-08; e.g. 6.74 in ['2H Female_Dio 2#', '2H Female_eNPHR3.0 2#']
panels holding values that cannot be independent measurements: ['1K', '1L', '2G', '2H', '3G', '3I', '4 approaching (female)', '4 selfgrooming (female)', '4 sniffing (female)', '5 approaching (female)', '5 selfgrooming (female)', 'S1-4E', 'S1-4F', 'S2-1E', 'S2-1F', 'S2-2', 'S3-2C']

fig1g-chr2-dr-no-allogrooming-change                 reproduced             no anomalous panel found
fig1h-enphr-dr-allogrooming-reduced                  reproduced             no anomalous panel found
fig1i-chr2-dr-no-sociability-change                  reproduced             no anomalous panel found
fig1j-enphr-dr-sociability-reduced              
[... 60 more lines not kept]
```

**Agent calls Bash**

```bash
grep -l "round: 2\|verifier-2" attempts/*.yaml | head -3; f=$(grep -l "    findings:" attempts/*.yaml | head -1); echo $f; grep -n -B3 -A14 "^  findings:" $f | head -50; grep -n -A20 "verifications" schema/*.json 2>/dev/null | head -5; ls tools schema 2>/dev/null | head -30
```

```
attempts/adams-2017-01.yaml
attempts/aimon-2019-01.yaml
attempts/allen-2026-01.yaml
attempts/escalona-vargas-2015-01.yaml
tools:
__pycache__
agent_run.py
api_schemas
archive_transcripts.sh
archives
author_notes.py
authors.py
backfill_summaries.py
blind.sh
build_dryad_targets.py
build_ebrains_targets.py
build_figshare_targets.py
build_openneuro_targets.py
build_osf_targets.py
build_physionet_targets.py
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -A30 "^  findings:" attempts/escalona-vargas-2015-01.yaml | head -40; grep -n -E "^- date|^  [a-z_]+:" attempts/escalona-vargas-2015-01.yaml | sed -n '/verifications/,$p' | head; grep -rn "\"findings\"" tools/*.py | grep -i verif | head
```

```
tools/build_site.py:193:        said = [x for v in record.get("verifications") or [] for x in v.get("findings") or [] if x["finding"] == n]
```

**Agent calls Bash**

```bash
grep -ln "^    findings:\|^  findings:" attempts/*.yaml | head; grep -n -B2 -A12 "    - finding: 1" attempts/*.yaml | head -30; grep -n -A30 "verification" tools/entry.py | grep -n "finding\|severity\|agrees" | head -20
```

```
attempts/allen-2026-01.yaml
attempts/amjad-2025-01.yaml
attempts/amjad-2025-02.yaml
attempts/andrews-2024-01.yaml
attempts/arbabi-2023-02.yaml
attempts/armstrong-2026-01.yaml
attempts/asari-2009-02.yaml
attempts/ashworth-2025-01.yaml
attempts/athalye-2023-01.yaml
attempts/azcorra-2023-01.yaml
attempts/escalona-vargas-2015-01.yaml-678-          rule of ref 27 is still unchecked against its source.
attempts/escalona-vargas-2015-01.yaml-679-    findings:
attempts/escalona-vargas-2015-01.yaml:680:      - finding: 1
attempts/escalona-vargas-2015-01.yaml-681-        agrees: false
attempts/escalona-vargas-2015-01.yaml-682-        severity: minor
attempts/escalona-vargas-2015-01.yaml-683-        reason: No finding is rated critical. Outside the request, on finding 1 (artefact channels, rated major),
attempts/escalona-vargas-2015-01.yaml-684-          the problem is evident from the values (cell 18, SD up to 15,910 times the median channel SD) and easy
attempts/escalona-vargas-2015-01.yaml-685-          to work around. Keeping the channels changes no outcome (cell 67). By the stated definitions it would
attempts/escalona-vargas-2015-01.yaml-686-          be minor.
attempts/escalona-vargas-2015-01.yaml-687-        response: Changed to minor, as the verifier gives. The protocol's minor covers a problem that is evident from
[... 7 more lines not kept]
```

**Agent**

Now the record edits: finding statements, finding 12's severity, fig2g and fig6cd notes.

**Agent calls Bash**

```bash
python - <<'EOF'
p='attempts/li-2021-01.yaml'
s=open(p).read()
reps=[
("""  notes: Light p = 0.374 and 0.826; interaction F(1, 14) = 0.501, p = 0.491 and 0.177, p = 0.681, as printed.
""","""  notes: Light p = 0.374 and 0.826; interaction F(1, 14) = 0.501, p = 0.491 and 0.177, p = 0.681, as printed.
    In this panel 5 centre-time values are each held by two different animals (for example 9.07 by female
    ChR2 animal 4 and male mCherry animal 7), where the panel's 64 values give 0.91 such pairs by chance
    (Poisson P = 0.0024; cell integrity-by-claim, with the panel listed as the first block of Figure 2
    supplement 1E in cell parsing-listing). So this outcome shows that the deposit gives the printed statistics,
    not that independent measurements support the claim.
"""),
("""8.123, 5.437 against 4.680, 4.320, 12.622, 5.437; the male sociability F is outside tolerance,""",
"""8.123, 5.437 against 4.680, 4.320, 12.622, 5.437; 4.789 is within tolerance but not the printed value,
    the male sociability F is outside tolerance,"""),
("""row for row; several of the
    others differ by whole amounts (1, 10, 1000, 2000, 3000).""",
"""row for row; several of the
    others differ by round amounts (among them 1, -10, 1000, 2000 and 3000)."""),
("""    female Dio CNO animal 7 holds that of male Dio CNO animal 5 (7.58278); in 3G female Gq saline animal
    2 holds the value of male Dio CNO animal 3 (6.7041), and female Dio saline animals 6 and 7 share 7.389.""",
"""    female Dio CNO animal 7 holds that of male Dio CNO animal 5 (7.58278); in Figure 3 supplement 2C (distance)
    male Dio animals 7, 5 and 3 hold the values of female Gi saline animals 8 and 7 and female Dio CNO
    animal 6 (1674.03, 1858.72 and 3120.83). In 3G female Gq saline animal 2 holds the value of male Dio
    CNO animal 3 (6.7041), and female Dio saline animals 6 and 7 share 7.389; with 5 and 4 significant
    digits these two are weaker evidence on their own."""),
("""  output: finding-fig6-printed-mismatch
  statement:""","""  output: finding-fig6-printed-mismatch
  statement:"""),
]
for a,b in reps:
    assert s.count(a)==1,a; s=s.replace(a,b)
a="""- kind: other
  about: data
  severity: minor
  notebook: reproduce_li_2021.ipynb
  output: finding-fig6-printed-mismatch"""
assert s.count(a)==1; s=s.replace(a,a.replace("minor","major"))
a="""  statement: In Figure 3, values are held by two different animals. In 3I"""
assert s.count(a)==1
open(p,'w').write(s)
EOF
grep -n -B3 "statement: In Figure 3, values" attempts/li-2021-01.yaml
```

```
697-  severity: critical
698-  notebook: reproduce_li_2021.ipynb
699-  output: finding-fig3-values-shared
700:  statement: In Figure 3, values are held by two different animals. In 3I (centre time) male Dio saline
```

**Agent calls Bash**

```bash
python - <<'EOF'
p='attempts/li-2021-01.yaml'
s=open(p).read()
a="""in Figure 3 supplement 2C (distance)
    male Dio animals 7, 5 and 3 hold the values of female Gi saline animals 8 and 7 and female Dio CNO
    animal 6 (1674.03, 1858.72 and 3120.83)."""
b="""in Figure 3 supplement 2C (distance)
    male Dio saline animals 7 and 5 hold the values of female Gi saline animals 8 and 7 (1674.03 and 1858.72),
    and male Dio CNO animal 3 that of female Dio CNO animal 6 (3120.83)."""
assert s.count(a)==1; s=s.replace(a,b)
a="""Two Figure 3G values are each held by two animals (cell finding-fig3-values-shared)."""
b="""Two Figure 3G values are each held by two animals (cell finding-fig3-values-shared), with 5 and 4
    significant digits, weaker evidence than the Figure 3I values."""
assert s.count(a)==1; s=s.replace(a,b)
open(p,'w').write(s)
import json
p='entries/li-2021/reproduce_li_2021.ipynb'
nb=json.load(open(p)); c=nb['cells'][80]
t=''.join(c['source'])
a="Two Figure 3G values are each held by two animals (cell `finding-fig3-values-shared`),"
assert t.count(a)==1
t=t.replace(a,"Two Figure 3G values are each held by two animals (cell `finding-fig3-values-shared`; with 5 and 4 significant digits, weaker evidence than the Figure 3I values),")
c['source']=[l for l in t.splitlines(True)]
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
EOF
git diff entries/li-2021/reproduce_li_2021.ipynb | grep "^[-+]" | grep -v "^[-+]    \"" | head
```

```
--- a/entries/li-2021/reproduce_li_2021.ipynb
+++ b/entries/li-2021/reproduce_li_2021.ipynb
```

**Agent**

Now the round-2 verification block. First, which claims the verifier's "W3" remark covers:

**Agent calls Bash**

```bash
grep -n "W3" entries/li-2021/li2021.py entries/li-2021/reproduce_li_2021.ipynb attempts/li-2021-01.yaml | cut -c1-200 | head; grep -n "^- claim:" attempts/li-2021-01.yaml | wc -l; sed -n 752,762p attempts/li-2021-01.yaml
```

```
entries/li-2021/reproduce_li_2021.ipynb:210:    "  averaged over bouts (the claims file's reading W3). The \"before\" values lie within 0.554 of\n",
entries/li-2021/reproduce_li_2021.ipynb:1578:    "over bouts (reading W3), so the window readings W1 and W2 and the baseline readings B1 and B2 do\n",
attempts/li-2021-01.yaml:413:  - The dataset holds per-animal means before and after the event (reading W3), so the window and baseline
attempts/li-2021-01.yaml:427:  - The dataset holds per-animal means before and after the event (reading W3), so the window and baseline
attempts/li-2021-01.yaml:439:  - The dataset holds per-animal means before and after the event (reading W3), so the window and baseline
attempts/li-2021-01.yaml:451:  - The dataset holds per-animal means before and after the event (reading W3), so the window and baseline
attempts/li-2021-01.yaml:460:  - The dataset holds per-animal means before and after the event (reading W3), so the window and baseline
attempts/li-2021-01.yaml:476:  - The dataset holds per-animal means before and after the event (reading W3), so the window and baseline
attempts/li-2021-01.yaml:489:  - The dataset holds per-animal means before and after the event (reading W3), so the window and baseline
attempts/li-2021-01.yaml:503:  - The dataset holds per-animal means before and after the event (reading W3), so the window and baseline
47
- kind: methods_unavailable
  statement: Question for the authors. The paper says post hoc comparisons used Tukey (Methods, Data analysis)
    but not how the error term is formed after a two-way repeated measures ANOVA in JASP. This attempt
    assumed the multivariate (pooled covariance) form, which gives every printed post hoc p it was
    compared with to within 0.01; with an unpooled paired error the Figure 2E female ChR2 test gives p = 0.162 and the
    Figure 3H male Gi test p = 0.183 instead of 0.033 and 0.046. Was the JASP default (no pooled error
    term) used?
- kind: other
  about: data
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
import yaml
r=yaml.safe_load(open('attempts/li-2021-01.yaml'))
for o in r['outcomes']:
    w3=any('W3' in d for d in o.get('deviations') or [])
    print(o['claim'], o['outcome'], o.get('assumed',''), 'W3' if w3 else '')
EOF
```

```
figs1-1-ctb-dr-acc-projection blocked  
figs1-2-opsin-expression-specificity blocked  
fig1ef-light-responses blocked  
fig1g-chr2-dr-no-allogrooming-change reproduced  
fig1h-enphr-dr-allogrooming-reduced reproduced  
fig1i-chr2-dr-no-sociability-change reproduced  
fig1j-enphr-dr-sociability-reduced reproduced  
fig1k-chr2-dr-no-open-field-change reproduced  
fig1l-enphr-dr-open-field-inconclusive reproduced  
figs1-4-chr2-dr-control-behaviours reproduced  
figs1-4b-enphr-dr-chasing-reduced reproduced  
figs1-4d-enphr-dr-selfgrooming-unchanged reproduced  
figs1-5-dr-inhibition-not-lasting reproduced  
fig2c-chr2-acc-terminals-no-allogrooming-change reproduced  
figs2-1a-chr2-acc-terminals-chasing-selfgrooming not_reproduced  
fig2d-enphr-acc-terminals-allogrooming-reduced reproduced  
figs2-1b-enphr-acc-terminals-chasing-reduced reproduced  
figs2-1d-enphr-acc-terminals-control-behaviours reproduced  
fig2e-chr2-acc-terminals-female-sociability reproduced True 
fig2f-enphr-acc-terminals-sociability-reduced reproduced  
[... 27 more lines not kept]
```

**Agent**

I'll write the round-2 block now, generated from the record so every claim is covered.

**Agent calls Bash**

```bash
python - <<'EOF'
import yaml
p='attempts/li-2021-01.yaml'
r=yaml.safe_load(open(p))
D="The outcome matches the printed outputs of its claim cell and the criterion in the claims file."
NC="No change."
W3=("Passes under the criterion's \"under one reading\", so the outcome needs no assumption flag. The photometry "
    "windows and baseline remain uncheckable.")
spec={
"fig1h-enphr-dr-allogrooming-reduced":(D+" G1 passes under the criterion's \"under one reading\", so the outcome needs no assumption flag.",NC),
"figs1-5-dr-inhibition-not-lasting":(D+" Cell 48 and the figs1-5 notes call -7.550 the printed t; the legend prints -7.548. This is trivial.",
  "Corrected in the notebook result and the record notes: -7.550 is now given against the printed -7.548. Outcome unchanged."),
"fig2e-chr2-acc-terminals-female-sociability":("Rests on the pooled-covariance Tukey test. That form gives the printed post hoc p values 0.033/0.975 (cell 65). The unpooled alternative (0.162) is stated. The assumption is stated and reasonable.",NC),
"fig3h-gi-cno-sociability-reduced":("Rests on the pooled-covariance Tukey test. That form gives the printed post hoc p values 0.046/0.307 (cell 82). The unpooled alternative (0.183) is stated. The assumption is stated and reasonable.",NC),
"fig2g-chr2-acc-terminals-no-open-field-change":(D+" The rule in cell 148 flags open-field panels only for repeated (OFF, ON) pairs, so Figure 2G is not flagged. 2G equals the first block of Figure 2 supplement 1E, and that block holds 5 single values shared between different animals within the panel (27.76, 19.5, 13.83, 9.07, 10.31), where cell 10's chance rate gives roughly 1 for 2G's 2,016 pairs. Several 2G values also recur in 1K and 2H. fig2g should carry the same caveat as fig1k, and the count of flagged claims should be 16.",
  "The cell integrity-by-claim now also counts, in each open-field panel, the pairs of different animals that share a single value, against the count expected under the values' own density (as in finding-open-field-values-recur), and names a panel when the Poisson probability is below 0.01. It names 2G (5 pairs against 0.91 expected, P = 0.0024) and no panel that was not already named, so 16 of 40 tested claims are flagged. The fig2g result, the record notes, the Summary and the README say so. Outcome unchanged."),
"figs2-2-acc-inhibition-not-lasting":(D+" The README sentence that the male 24 h values of Figure 2 supplement 2 are another group's values is shown in cell 9 only for allogrooming time; the frequency and chasing columns (cell 13) are not shown to be copies.",
  "The README now says the male 24 h allogrooming times. Outcome unchanged."),
"fig3g-gi-cno-allogrooming-reduced":(D+" Cell 80 and the record notes give Dio p = 0.991 and 0.971 as the printed values; the Figure 3G legend prints female Dio_Saline vs Dio_CNO p = 0.977. The Tukey deviation text also lists 0.977 among the printed p values that are reproduced. The outcome is unaffected.",
  "Corrected in the notebook result, the record notes, the Tukey deviation of every outcome that carries it, the Summary and the Tukey question: female Dio gives 0.971 against the printed 0.977, and the pooled form gives the printed post hoc p values to within 0.01. The 3G shared values are now described as weaker evidence (4 and 5 significant digits), as the verifier notes under finding 5. Outcome unchanged."),
"figs3-2-dreadd-control-behaviours":(D+" The Summary says five Figure 3 values are each held by two animals; cell 11 lists 8 shared values, three of them in Figure 3 supplement 2C (1674.03, 1858.72, 3120.83), on which the figs3-2 note relies.",
  "The Summary now gives the 8 values by panel, and finding 5 now includes the three supplement 2C values. Outcome unchanged."),
"figs5-1-acc-5ht-falls-before-end":("T1 passes under the criterion's \"under one reading\", so the outcome needs no assumption flag. The photometry windows and baseline remain uncheckable.",NC),
"figs5-2-metergoline-blocks-sensor":("Calling this outcome partial is the author's own rule, and the record says so as a deviation. On substance I reach the same outcome (cell 129). The assumption is stated and reasonable.",NC),
"fig6cd-dpat-rescues-consolation-sociability":(D+" Cell 137 says three interaction F values match (4.789, 4.319, 5.437 against 4.680, 4.320, 5.437); 4.789 is within tolerance but is not the printed value, and cell 134 marks it as not reproduced. The README and the Summary say the male values of 6C and 6D do not give the printed F values, but the 6C male treatment 2 F matches (4.9265 against 4.926) and the two 6C male mismatches are about 2% (8.398 against 8.230, 4.789 against 4.680). Finding 12 is rated minor, but it changes the fig6cd outcome; that fits major better.",
  "Cell 137 and the record notes now say that two interaction F values are the printed ones and 4.789 is within tolerance but not the printed 4.680. The README and the Summary now name the 8 printed F values that are not reproduced, with the 6C male ones about 2 percent off. Finding 12 is now rated major. Outcome unchanged."),
"fig6fg-mdl-no-rescue":(D+" fig6fg is now judged under both A1 and A2 (cell 142), so the outcome needs no assumption flag.",NC),
"fig6eh-pharmacology-control-behaviours":("Judged under reading A1. A1 reproduces 52 of 60 printed F values and A2 reproduces 2 (cell 134). The A2 result (p = 0.0443) is stated. The assumption is stated and reasonable.",NC),
}
res=[]
for o in r['outcomes']:
    c=o['claim']
    if c in spec: reason,resp=spec[c]
    else:
        reason = W3 if any('W3' in d for d in o.get('deviations') or []) else D
        if any('W3' in d for d in o.get('deviations') or []): reason = D+" "+W3
        resp=NC
    res.append({"claim":c,"agrees":True,"outcome":o['outcome'],"reason":reason,"response":resp})
F=[
 {"finding":1,"agrees":True,"reason":"Shown in cell 8: 6/8 OFF and 4/8 ON centre times, and 5/8 and 5/8 distances, are identical. The differences 1, -10, 1000, 2000 and 3000 appear. Other differences that the statement does not list (4, -300, and non-integer ones) also appear. Critical is right: one group's values are filed under another group's label, and nothing in the files shows it.",
  "response":"Kept critical. The statement now says the other values differ by round amounts, among them 1, -10, 1000, 2000 and 3000."},
 {"finding":2,"agrees":True,"reason":"Shown in cell 9: 7 of 7 are equal in order. Critical is right: another group's data are filed under these subjects.","response":"Kept critical."},
 {"finding":3,"agrees":True,"reason":"Shown in cell 10: 43 of 188 distinct distances repeat; 0.11 coinciding pairs are expected against 88 found; 73 centre-time pairs are found against 14 to 15 expected; 17 (OFF, ON) pairs are shared, 8 of them outside 2H and its supplement; the named examples check out. Critical is right.","response":"Kept critical."},
 {"finding":4,"agrees":True,"reason":"Shown in cell 12: female approaching after-onset values are the sniffing values plus 1, 0, 2 and 1; before-onset values for animals 1 and 2 are the sniffing ones divided by 10 and 100; three Figure 4 selfgrooming after-onset values equal Figure 5's, a fourth with its sign flipped; three before-onset values are also equal; Figure 5 approaching animals 5 and 6 differ from animals 1 and 2 by -1.0 and 0.4. Critical is right.","response":"Kept critical."},
 {"finding":5,"agrees":True,"reason":"Shown in cell 11 for 3I, where the shared values have 6 to 9 significant digits. Critical is right for 3I. The 3G part is weak evidence: 7.389 has 4 digits and sits in two adjacent animals of the same group, and 6.7041 has 5 digits. The statement leaves out the three supplement 2C values that cell 11 also shows.",
  "response":"Kept critical, on the 3I and supplement 2C values. The statement now includes the three supplement 2C values and says that the two 3G values, with 5 and 4 significant digits, are weaker evidence on their own."},
 {"finding":12,"agrees":False,"severity":"major","reason":"Finding 12 is rated minor, but it changes the fig6cd outcome. That fits major better.","response":"Changed to major, as the verifier gives."},
]
rnd={"date":"2026-12-21","kind":"agent","by":r['verifications'][0]['by'],
 "reviewed":"The full executed notebook with the conclusions and the summary, the helper module, the claims file, the attempt record and the paper's full text, after the revision that answered round 1. Its report is transcripts/li-2021/verifier-2-report.md. Points of the report that are not tied to one claim, and the replies: the Summary sentence that five Figure 3 values are shared is corrected to the eight that cell 11 lists, by panel; the README sentence on Figure 2 supplement 2 now names allogrooming time only; the README and Summary sentences on Figure 6 now name the 8 printed F values that are not reproduced; the photometry windows and baseline remain uncheckable, since the deposit holds only per-animal means. The verifier found that the record states its round-1 reasons in its own words.",
 "results":res,"findings":F}
txt=yaml.safe_dump([rnd],sort_keys=False,width=105,allow_unicode=True)
s=open(p).read().rstrip('\n')+'\n'+txt
open(p,'w').write(s)
yaml.safe_load(open(p))
EOF
tail -30 attempts/li-2021-01.yaml; grep -c "^- date" attempts/li-2021-01.yaml
```

```
under these subjects.'
    response: Kept critical.
  - finding: 3
    agrees: true
    reason: 'Shown in cell 10: 43 of 188 distinct distances repeat; 0.11 coinciding pairs are expected against
      88 found; 73 centre-time pairs are found against 14 to 15 expected; 17 (OFF, ON) pairs are shared, 8
      of them outside 2H and its supplement; the named examples check out. Critical is right.'
    response: Kept critical.
  - finding: 4
    agrees: true
    reason: 'Shown in cell 12: female approaching after-onset values are the sniffing values plus 1, 0, 2 and
      1; before-onset values for animals 1 and 2 are the sniffing ones divided by 10 and 100; three Figure
      4 selfgrooming after-onset values equal Figure 5''s, a fourth with its sign flipped; three before-onset
      values are also equal; Figure 5 approaching animals 5 and 6 differ from animals 1 and 2 by -1.0 and 0.4.
      Critical is right.'
    response: Kept critical.
  - finding: 5
    agrees: true
    reason: 'Shown in cell 11 for 3I, where the shared values have 6 to 9 significant digits. Critical is right
      for 3I. The 3G part is weak evidence: 7.389 has 4 digits and sits in two adjacent animals of the same
[... 11 more lines not kept]
```

**Agent**

Record written. Re-running the entry, since cell 80 changed after the last run:

**Agent calls Bash**

```bash
python tools/entry.py all entries/li-2021 2>&1 | tail -4; python tools/entry.py check entries/li-2021 2>&1 | tail -5; date -u
```

```
Installed kernelspec registry-li-2021 in executed/li-2021/.venv/share/jupyter/kernels/registry-li-2021
0 error(s)
pass  reproduce_li_2021.ipynb  (7 s)
0 error(s)
Mon Dec 21 02:45:10 UTC 2026
```

**Agent**

Both pass. A last check of my edits for em dashes, "rather", and plain scalars containing ": ":

**Agent calls Bash**

```bash
git diff | grep "^+" | grep -n "—\|rather" ; python - <<'EOF'
import yaml
r=yaml.safe_load(open('attempts/li-2021-01.yaml'))
print([f.get('severity') for f in r['findings']])
print(len(r['verifications'][1]['results']), all(x['agrees'] for x in r['verifications'][1]['results']))
EOF
git status --short
```

```
['critical', 'critical', 'critical', 'critical', 'critical', 'major', 'minor', 'minor', 'minor', None, None, 'major']
47 True
 M attempts/li-2021-01.yaml
 M entries/li-2021/README.md
 M entries/li-2021/reproduce_li_2021.ipynb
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

I've worked through the round-2 report. No outcome changed and nothing is proposed for round 3. The verifier agreed with all 47 outcomes and with the four assumptions behind fig2e, fig3h, figs5-2 and fig6eh. The tally is still 37 reproduced, 2 partially reproduced, 1 not reproduced and 7 blocked. `python tools/entry.py all entries/li-2021` passes (7 s) and `check` reports 0 errors.

**Added**
- **fig2g caveat.** The cell `integrity-by-claim` now also counts, in each open-field panel, how many pairs of different animals share a single value, against what chance gives under the values' own spread. It flags a panel when that many would happen by chance less than 1% of the time. Figure 2G is flagged with 5 shared values where 0.91 are expected (probability 0.0024). No other panel is newly flagged, so 16 of the 40 tested claims now rest on anomalous panels instead of 15. The fig2g result, its record notes, the Summary and the README now carry the same caveat as fig1k.

**Corrected**
- **Summary, Figure 3:** it now gives all 8 shared values by panel (3I, 3G and supplement 2C). Finding 5 now includes the three supplement 2C values and says the two 3G values (5 and 4 significant digits) are weaker evidence on their own. The fig3g result says the same.
- **README, Figure 2 supplement 2:** it now says only the male 24 h allogrooming times are another group's values, which is all cell 9 shows.
- **README and Summary, Figure 6:** they now name the 8 printed F values that are not reproduced. Two are male 6C values about 2% off; the 6C male treatment 2 F matches.
- **Cell 137 and the fig6cd notes:** 4.789 is now described as within tolerance but not equal to the printed 4.680.
- **fig3g:** female Dio gives p = 0.971 where the legend prints 0.977. I corrected this in cell 80, the fig3g notes, and the Tukey deviation (in every outcome that carries it). The Summary and the Tukey question now say the pooled form matches the printed post hoc p values to within 0.01.
- **figs1-5:** -7.550 is now given against the printed -7.548 (cell 48 and the notes).
- **Finding 1:** the statement now says the other values differ by round amounts, among them 1, -10, 1000, 2000 and 3000.
- **Finding 12:** severity changed from minor to major, as the verifier gave.

**Recorded**
- Round 2 is under `verifications`, with all 47 claims marked as agreed, the verifier's reasons in its own words, and my responses.
- Its `findings` list has findings 1 to 5, all agreed as critical and kept, and finding 12, which the verifier disagreed with and I changed to major.

**Not done**
- The photometry windows and baseline are still uncheckable, because the deposit holds only per-animal means. I recorded this as unchanged.
- The report raised no new place where the claims file misreads the paper, so I added nothing to `questions/li-2021.yaml`.
- Several untracked dotfiles and directories (`.bashrc`, `.idea`, `scripts` and others) are in the checkout. They are not mine and I left them alone.

## End of run

36 turns, 4 minutes, $1.88 at API prices, result: success.
