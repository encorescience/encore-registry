# mes-2020 · author · run 51893303442

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7b22c659-60ed-4842-a700-8049a6d40810/tool-results/b5xfnefe6.txt

Preview (first 2KB):
Sat Dec 26 04:10:27 UTC 2026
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

**Agent calls Bash**

```bash
cat README.md docs/design.md docs/archives/figshare.md; ls . paper entries claims attempts tools docs
```

```
<persisted-output>
Output too large (58KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7b22c659-60ed-4842-a700-8049a6d40810/tool-results/b1g59jq08.txt

Preview (first 2KB):
# Encore Science: the registry

Encore Science checks datasets against the papers they came from. This repository holds its public record, the Encore registry, served at <https://encorescience.org>. The protocol the checks follow, and the `encore` command that runs the same check on your own data, are in [encore-protocol](https://github.com/encorescience/encore-protocol). It is developed by [CatalystNeuro](https://www.catalystneuro.com).

Agents, and people, try to reproduce the key findings of papers from the open
data in public archives, starting with the [DANDI Archive](https://dandiarchive.org), and register the result
here: the notebooks when it works, and the reason when it does not.

- **For the archive:** evidence of whether each dandiset is complete and
  accurate enough to support the findings of its paper.
- **For analysts:** working notebooks to build new analyses on.

Status: pilot. All eight pilot targets have been attempted and checked by an
independent agent.

**Site:** <https://encorescience.org/>, with the registry's dashboard at <https://encorescience.org/registry/> and what Encore offers a journal at <https://encorescience.org/journals/>.
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/mes-2020.yaml
```

```
<persisted-output>
Output too large (91.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7b22c659-60ed-4842-a700-8049a6d40810/tool-results/bpxg0ysr3.txt

Preview (first 2KB):
# Claims for Mes, Palstra, Henkel, Mayer & Vindas (2020), "Swimming exercise enhances brain
# plasticity in fish", R. Soc. Open Sci., doi:10.1098/rsos.191640; data in FIGSHARE:11447811.
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub
# Actions"), 2026-12-26, protocol as stated in docs/protocol.md (pilot-20).
#
# Text read: the version of record as served by Europe PMC (PMC7029906, open access JATS,
# flattened), main text with Methods, and electronic supplement 1 (Tables S1 to S6). No PDF or
# figure image was available, so nothing here was read from a figure, only from legends.
# Supplement 2 ("Data file used for statistical analysis") is the dataset itself. The text file
# holds a dump of it after supplement 1; it was not read, and only its two sheet names
# ("Morphometric data", "Gene expression data") were seen, in a listing of headings.
# The paper links no analysis code.
#
# The data the paper used:
# - Juvenile Atlantic salmon, two 800 l tanks of 110 fish each, one per treatment (exercise in a
[... 13 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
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
[... 800 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/mes-2020.yaml",
 "allow_large": true
}
```

```
1	# Claims for Mes, Palstra, Henkel, Mayer & Vindas (2020), "Swimming exercise enhances brain
2	# plasticity in fish", R. Soc. Open Sci., doi:10.1098/rsos.191640; data in FIGSHARE:11447811.
3	#
4	# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub
5	# Actions"), 2026-12-26, protocol as stated in docs/protocol.md (pilot-20).
6	#
7	# Text read: the version of record as served by Europe PMC (PMC7029906, open access JATS,
8	# flattened), main text with Methods, and electronic supplement 1 (Tables S1 to S6). No PDF or
9	# figure image was available, so nothing here was read from a figure, only from legends.
10	# Supplement 2 ("Data file used for statistical analysis") is the dataset itself. The text file
11	# holds a dump of it after supplement 1; it was not read, and only its two sheet names
12	# ("Morphometric data", "Gene expression data") were seen, in a listing of headings.
13	# The paper links no analysis code.
14	#
15	# The data the paper used:
16	# - Juvenile Atlantic salmon, two 800 l tanks of 110 fish each, one per treatment (exercise in a
17	#   water flow, control below 5 cm/s), eight weeks. At the start 123 +/- 5 mm fork length and
18	#   20.8 +/- 3.6 g (mean +/- s.d.). One tank per treatment, so tank and treatment are confounded,
19	#   as the Discussion says.
20	# - Growth: body mass at the start (t(221), so 223 fish, though two tanks of 110 make 220), and
[... 1201 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/figshare.md; ls . paper entries claims attempts tools docs; ls entries/fouke-2025; wc paper/*
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 25,80p docs/archives/figshare.md; ls . paper entries | head -80; ls -la entries/fouke-2025 tools claims attempts questions papers papers/datasets | head -150; wc paper/*; cat papers/datasets/mes-2020.yaml; ls papers/author-notes
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -s https://api.figshare.com/v2/articles/11447811/versions; echo; curl -s https://api.figshare.com/v2/articles/11447811/versions/2; echo; curl -s https://api.figshare.com/v2/articles/11447811/versions/1
```

**Agent calls Bash**

```bash
cat entries/fouke-2025/*.yaml entries/fouke-2025/requirements.in; head -c 14000 attempts/fouke-2025-01.yaml; ls entries/fouke-2025; head -c 5000 entries/fouke-2025/README.md
```

Result: the fetched text is not kept.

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
[... 283 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; grep -n -i "supplement\|Table S\|Morphometric data\|Gene expression data" *.txt | cut -c1-200 | head -60
```

```
57:The four target genes, as well as three reference genes ( elongation factor 1αa ( ef1αa ), ribosomal protein s20 ( s20 ) and hypoxanthine phosphoribosyltransferase 1 (hprt1 )) were selected for qPC
77:Body mass at the start of the experiment was compared using a Student's t -test. Two-way analysis of variance (ANOVA) was used to compare body mass and SGR, with treatment (training versus control)
119:An MDS plot of all samples ( figure 4 ) shows a clear clustering of each experimental group, indicating robust gene expression changes correlated with the treatments. We therefore analysed differe
449:To summarize which biological processes are over- or under-expressed in the swimmer group, we performed a GO category overrepresentation test on the sets of significantly differentially expressed 
1071:## Supplementary Material
1073:Supplementary figures and Tables
1075:## Supplementary figures and Tables
1081:## Supplementary Material
1097:All relevant data are within the paper or published as electronic supplementary material.
1115:## Supplementary Materials
1117:Supplementary figures and Tables
1119:## Supplementary figures and Tables
1131:All relevant data are within the paper or published as electronic supplementary material.
1133:##### Supplement: rsos191640supp1.docx (Supplementary figures and Tables; from PubMed Central's open-data files of PMC7029906 (pmc-oa-opendata))
1139:Supplementary information
1141:Table S1. Primer sequences for target genes.
1175:Table S2. qPCR validation.
1225:Table S3. Upregulated (false discovery rate (FDR) < 0.01) genes in Atlantic salmon juveniles subjected to 8 weeks of exercise, compared to unexercised controls, expressed as fold change (FC) diff
4923:Table S4. Downregulated (false discovery rate (FDR) < 0.01) genes in Atlantic salmon juveniles subjected to 8 weeks of exercise, compared to unexercised controls, expressed as fold change (FC) di
8325:Table S5. Gene Ontology (GO) categories with a significant (p < 0.05) overrepresenta
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/look.py <<'E'
import fsspec,io,hashlib,openpyxl
b=fsspec.open("https://ndownloader.figshare.com/files/20710341",block_size=2**20).open().read()
print(len(b),hashlib.md5(b).hexdigest())
wb=openpyxl.load_workbook(io.BytesIO(b))
for ws in wb:
    print("##",ws.title,ws.dimensions,ws.sheet_state)
    for r in ws.iter_rows():
        v=[c.value for c in r]
        if any(x is not None for x in v): print(r[0].row,v)
    for r in ws.iter_rows():
        for c in r:
            if c.comment: print(c.coordinate,c.comment.text)
E
uv run --no-project --with fsspec --with aiohttp --with requests --with openpyxl python -I $TMPDIR/look.py > $TMPDIR/look.txt 2>$TMPDIR/err; tail -3 $TMPDIR/err; wc $TMPDIR/look.txt; head -45 $TMPDIR/look.txt; grep -n -A60 "##" $TMPDIR/look.txt | tail -60
```

**Agent calls Bash**

```bash
tail -90 attempts/fouke-2025-01.yaml; ls schemas questions | head -30; python - <<'E'
import json
d=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
print(d['metadata'])
for c in d['cells'][:5]: print(c['cell_type'],c['metadata'],''.join(c['source'])[:2500],'\n---')
E
```

```
Downloading aiohttp (1.8MiB)
 Downloaded aiohttp
Installed 16 packages in 11ms
  269  4824 40333 /tmp/claude-1001/look.txt
38178 d45bbf31ed891b23d28bdd31a181a23a
## Morphometric data A1:O225 visible
1 ['Treatment', 'Weight', 'Timepoint ', None, 'Fish', 'PIT', 'Treatment', 'sex', 'Time ', 'Length start', 'Weight start', 'Length end', 'Weight end', 'SGR', None]
2 ['Exercised', 22.1, 0, None, 208, 'D277C8', 'Control', 'F', '3 weeks', 111, 16.8, 116, 20.2, '=(LN(M2)-LN(K2))/(100/21)', 1]
3 ['Exercised', 17.2, 0, None, 36, 'D183D8', 'Control', 'F', '3 weeks', 115, 17.3, 118, 19, '=(LN(M3)-LN(K3))/(100/21)', 2]
4 ['Exercised', 19, 0, None, 128, 'A0AD9E', 'Control', 'M', '3 weeks', 118, 18.8, 120, 20.4, '=(LN(M4)-LN(K4))/(100/21)', 3]
5 ['Exercised', 17.8, 0, None, 35, 'D29856', 'Control', 'M', '3 weeks', 120, 18.7, 123, 21.8, '=(LN(M5)-LN(K5))/(100/21)', 4]
6 ['Exercised', 20.5, 0, None, 267, 'A0A5F5', 'Control', 'F', '3 weeks', 121, 20, 125, 21.6, '=(LN(M6)-LN(K6))/(100/21)', 5]
7 ['Exercised', 24.5, 0, None, 209, 'D26DCE', 'Control', 'M', '3 weeks', 124, 21.6, 126, 21.8, '=(LN(M7)-LN(K7))/(100/21)', 6]
8 ['Exercised', 20.1, 0, None, 145, 'D21B6F', 'Control', 'F', '3 weeks', 127, 23.3, 131, 25.3, '=(LN(M8)-LN(K8))/(100/21)', 7]
9 ['Exercised', 20.4, 0, None, 283, 'DIDB02', 'Control', 'M', '3 weeks', 128, 23.3, 133, 26.5, '=(LN(M9)-LN(K9))/(100/21)', 8]
10 ['Exercised', 23.2, 0, None, 52, 'D19E69', 'Control', 'F', '3 weeks', 134, 25.4, 139, 27.8, '=(LN(M10)-LN(K10))/(100/21)', 9]
11 ['Exercised', 24.3, 0, None, 207, 'A0A3F1', 'Control', 'F', '3 weeks', 135, 28.8, 139, 32.3, '=(LN(M11)-LN(K11))/(100/21)', 10]
12 ['Exercised', 17.4, 0, None, 129, 'D1960D', 'Control', None, '3 weeks', 113, 14.9, 116, 15.6, '=(LN(M12)-LN(K12))/(100/21)', 11]
13 ['Exercised', 19.3, 0, None, 212, 'A0A7DE', 'Control', None, '3 weeks', 115, 16.8, 121, 20.4, '=(LN(M13)-LN(K13))/(100/21)', 12]
14 ['Exercised', 19.8, 0, None, 53, 'D275BF', 'Control', None, '3 weeks', 121, 21.2, 129, 25, '=(LN(M14)-L
[... 89 more lines not kept]
```

```
Exit code 1
tail: cannot open 'attempts/fouke-2025-01.yaml' for reading: No such file or directory
ls: cannot access 'schemas': No such file or directory
ls: cannot access 'questions': No such file or directory
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
FileNotFoundError: [Errno 2] No such file or directory: 'entries/fouke-2025/reproduce_fouke_2025.ipynb'
```

**Agent calls Bash**

```bash
cd  sed -n 46,230p $TMPDIR/look.txt
```

```
44 ['Exercised', 22, 0, None, 317, 'D1BE68', 'Exercised', None, '3 weeks', 118, 19, 127, 23.4, '=(LN(M44)-LN(K44))/(100/21)', 15]
45 ['Exercised', 14.5, 0, None, 24, 'D1F263', 'Exercised', None, '3 weeks', 120, 18.9, 128, 22.5, '=(LN(M45)-LN(K45))/(100/21)', 16]
46 ['Exercised', 23.1, 0, None, 300, 'D2468B', 'Exercised', None, '3 weeks', 123, 21.8, 130, 25.9, '=(LN(M46)-LN(K46))/(100/21)', 17]
47 ['Exercised', 21.7, 0, None, 314, 'D18439', 'Exercised', None, '3 weeks', 123, 19.5, 130, 21.5, '=(LN(M47)-LN(K47))/(100/21)', 18]
48 ['Exercised', 25.2, 0, None, 307, 'A0B041', 'Exercised', None, '3 weeks', 121, 19.4, 131, 26.6, '=(LN(M48)-LN(K48))/(100/21)', 19]
49 ['Exercised', 16.8, 0, None, 100, 'D19C52', 'Exercised', None, '3 weeks', 128, 23.8, 133, 27.1, '=(LN(M49)-LN(K49))/(100/21)', 20]
50 ['Exercised', 16.9, 0, None, 179, 'A09898', 'Exercised', None, '3 weeks', 128, 24, 135, 27.9, '=(LN(M50)-LN(K50))/(100/21)', 21]
51 ['Exercised', 20.9, 0, None, 14, 'D210E5', 'Exercised', None, '3 weeks', 129, 26.4, 137, 29, '=(LN(M51)-LN(K51))/(100/21)', 22]
52 ['Exercised', 17.8, 0, None, 313, 'D1C59C', 'Exercised', None, '3 weeks', 131, 26.3, 139, 30.8, '=(LN(M52)-LN(K52))/(100/21)', 23]
53 ['Exercised', 21, 0, None, 197, 'D1C069', 'Exercised', None, '3 weeks', 134, 28.3, 142, 32.6, '=(LN(M53)-LN(K53))/(100/21)', 24]
54 ['Exercised', 21.1, 0, None, 312, 'D1E709', 'Exercised', None, '3 weeks', 137, 29.5, 143, 31.1, '=(LN(M54)-LN(K54))/(100/21)', 25]
55 ['Exercised', 32.1, 0, None, 198, 'A0B858', 'Exercised', 'F', '3 weeks', 123, 19.5, 124, 20.6, '=(LN(M55)-LN(K55))/(100/21)', 26]
56 ['Exercised', 17.8, 0, None, 115, 'D26116', 'Exercised', 'F', '3 weeks', 121, 21.1, 126, 24.3, '=(LN(M56)-LN(K56))/(100/21)', 27]
57 ['Exercised', 17.4, 0, None, 9, '9EAA61', 'Exercised', 'F', '3 weeks', 126, 23.2, 129, 24.6, '=(LN(M57)-LN(K57))/(100/21)', 28]
58 ['Exercised', 24, 0, None, 32, 'A0AD20', 'Control', 'F', '8 weeks', 118, 17, 131, 24.9, '=(LN(M58)-LN(K58))/(100/21)', 1]
59 ['Exercised',
[... 169 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 15,115p paper/*.txt; sed -n 1071,1131p paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  tail -90 attempts/fouke-2025-01.yaml; ls schemas questions | head -30; python - <<'E'
import json
d=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
print(d['metadata'])
for c in d['cells'][:5]: print(c['cell_type'],c['metadata'],''.join(c['source'])[:2500],'\n---')
E
python tools/entry.py --help | head -40
```

```
11 than to code 9 (DC 10 of 12 fish, p = 0.0093), and both turn with the motion for medial and
      binocular stimuli, so the protocol file's assignment (11 = lateral right) is the more likely
      one. Under it DC are not below ZF on lateral stimuli and the claim would be partially
      reproduced. The reproduced label rests on the assignment the data argue against, and on a 0.95
      deg/s difference (p = 0.96).
    response: Outcome kept, as the verifier agrees and the claims file fixes the assignment. The notes
      already say the lateral part is fragile and would be partially reproduced under the protocol
      file's assignment; the verifier's reading that the data favour that assignment is recorded
      here.
  - claim: fig1c-continuous-vs-bouts
    agrees: true
    outcome: reproduced
    reason: Agree.
    response: No change needed.
  - claim: fig1cef-representative-values
    agrees: true
    outcome: blocked
    reason: Agree. The record keeps `metadata_insufficient` in place of the suggested
      `methods_underspecified`, because the code names the fish by folder and the dandiset has no
      mapping from folders to subjects; the verifier accepts that.
[... 232 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/an.py <<'E'
import fsspec,io,openpyxl,numpy as np,pandas as pd,itertools
from scipy import stats
import statsmodels.api as sm
from statsmodels.formula.api import ols
b=fsspec.open("https://ndownloader.figshare.com/files/20710341",block_size=2**20).open().read()
wv=openpyxl.load_workbook(io.BytesIO(b),data_only=True); wf=openpyxl.load_workbook(io.BytesIO(b))
ws=wv["Morphometric data"]; f=wf["Morphometric data"]
R=[[c.value for c in r] for r in ws.iter_rows(min_row=2)]
F=[[c.value for c in r] for r in f.iter_rows(min_row=2)]
s=pd.DataFrame([(r[0].strip(),r[1],isinstance(q[1],str)) for r,q in zip(R,F)],columns=["tr","w","form"])
print(s[s.form]); 
for nm,d in [("all",s),("fish",s[~s.form])]:
    e,c=d.w[d.tr=="Exercised"],d.w[d.tr=="Control"]; print(nm,len(e),len(c),e.mean(),c.mean(),stats.ttest_ind(e,c))
m=pd.DataFrame([r[4:14] for r in R if r[4] is not None],columns="fish pit tr sex time L0 W0 L1 W1 SGR".split())
print(m.groupby(["tr","time"]).agg(n=("fish","size"),W0=("W0","mean"),W1=("W1","mean"),SGR=("SGR","mean")))
print("dup fish",m.fish[m.fish.duplicated()].tolist(),"pit",m.pit[m.pit.duplicated()].tolist(), "SGR formula check",abs(m.SGR-np.log(m.W1/m.W0)*.21).max())
fs=set(q[13][q[13].index(')/('):] for q in F if q[13]); print(fs)
days=m.time.map({"3 weeks":21,"8 weeks":56}); m["sgrT"]=100*np.log(m.W1/m.W0)/days
for t in ["Exercised","Control"]:
    from collections import Counter
    a=Counter(s.w[(s.tr==t)&~s.form]); bb=Counter(m.W0[m.tr==t]); print(t,"start list not in per-fish",list((a-bb).elements()),"rev",list((bb-a).elements()))
def an(d,y,inter,typ):
    d=d.rename(columns={y:"y"}); mod=ols("y~C(tr,Sum)"+("*" if inter else "+")+"C(time,Sum)",d).fit(); t=sm.stats.anova_lm(mod,typ=typ)
    return int(mod.df_resid),{k.replace("C(","").replace(", Sum)",""):(round(t.F[k],3),round(t["PR(>F)"][k],4)) for k in t.index if k not in("Residual","Intercept")}
def out(d,y,within,rep):
    d=d.copy()
    gs=[g.index for _,g in d.groupby(["tr","time"])] if within else [d.index]
    drop=[]
    for ix in gs:
        ix=list(ix)
        while True:
            v=d.loc[ix,y]; x=(v-v.mean())**2/v.var()
            if x.max()>stats.chi2.ppf(.95,1): j=x.idxmax(); drop.append(j); ix.remove(j)
            else: break
            if not rep: break
    return d.drop(drop)
def rd(d,y): return {"a":d,"b":out(d,y,1,0),"c":out(d,y,1,1),"d":out(d,y,0,0),"e":out(d,y,0,1)}
def tuk(d,y):
    g={k:v[y] for k,v in d.groupby(["tr","time"])}; r=stats.tukey_hsd(*g.values()); k=list(g); return {(k[i][0][0]+k[i][1][0],k[j][0][0]+k[j][1][0]):round(r.pvalue[i,j],4) for i,j in itertools.combinations(range(4),2)}
for y in ["W1","SGR","sgrT"]:
    for k,d in rd(m,y).items(): print(y,k,an(d,y,1,3),an(d,y,1,2)[1],tuk(d,y))
g=pd.DataFrame([[c.value for c in r] for r in wv["Gene expression data"].iter_rows(min_row=2)],columns=["assay","id","time","tr","sex","L","W"]+[x+"_"+r for r in("Dl","Dm","Vv") for x in("syt","bdnf","pcna","neurod")])
pd.set_option("display.width",250)
print(g.groupby(["time","tr"]).agg(["count"]).iloc[:,5:].T)
P={"syt_Dl":26,"syt_Dm":31,"syt_Vv":28,"bdnf_Dl":32,"bdnf_Dm":32,"bdnf_Vv":32,"pcna_Dl":25,"pcna_Dm":23,"pcna_Vv":(26,23),"neurod_Dl":31,"neurod_Dm":31,"neurod_Vv":(28,32)}
for y in P:
    d=g[["time","tr",y]].dropna().astype({y:float}); d[y]/=d[y][(d.tr=="Control")&(d.time=="3 weeks")].mean()
    print("==",y,P[y])
    for k,q in rd(d,y).items():
        r=an(q,y,y=="syt_Dl",3); print(k,len(q),r, "II",an(q,y,True,2) if y=="syt_Dl" else "", q.groupby(["tr","time"])[y].mean().round(3).tolist(), tuk(q,y) if y=="syt_Dl" else "")
mm=m.assign(time=m.time)
for _,r in g.iterrows():
    h=mm[(mm.W1==r.W)&(mm.L1==r.L)&(mm.time==r.time)]
    print(r.id,r.tr,r.sex,"->",[(a,b,c) for a,b,c in zip(h.fish,h.tr,h.sex)])
E
uv run --no-project --with fsspec --with aiohttp --with requests --with openpyxl --with pandas --with scipy --with statsmodels python -I $TMPDIR/an.py 2>&1 | grep -v -i download
```

**Agent calls WebSearch**

```json
{
 "query": "Atlantic salmon telencephalon RNA-seq swimming exercise GEO OR SRA OR PRJNA \"Swimming exercise enhances brain plasticity in fish\" accession"
}
```

**Agent calls Bash**

```bash
sed -n 115,125p paper/*.txt; for q in "Salmo+salar+AND+telencephalon+AND+exercise" "Salmo+salar+AND+swimming+AND+telencephalon" "Salmo+salar+AND+telencephalon"; do for db in gds sra bioproject; do echo "$q $db"; curl -s "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=$db&term=$q&retmode=json&retmax=30" | head -c 700; echo; done; done
```

```
Installed 29 packages in 56ms
            tr          w  form
109  Exercised  21.126606  True
110  Exercised   3.729578  True
111  Exercised   0.357229  True
220    Control  20.556481  True
221    Control  20.556481  True
222    Control   3.430481  True
223    Control   0.328580  True
all 112 112 20.785834033698382 20.222964502365503 TtestResult(statistic=np.float64(0.9702187367368937), pvalue=np.float64(0.3329933402658751), df=np.float64(222.0))
fish 109 108 21.126605504587157 20.55648148148148 TtestResult(statistic=np.float64(1.1692080629092172), pvalue=np.float64(0.2436144470309793), df=np.float64(215.0))
                    n         W0         W1       SGR
tr        time                                       
Control   3 weeks  28  21.682143  24.660714  0.027081
          8 weeks  73  20.195890  29.268493  0.077686
Exercised 3 weeks  28  20.700000  24.225000  0.033688
          8 weeks  78  21.216667  32.105128  0.087365
dup fish [] pit [] SGR formula check 9.71445146547012e-17
{')/(100/21)'}
Exercised start list not in per-fish [23.1, 27.2, 18.0] rev []
[... 47 more lines not kept]
```

Result: the fetched text is not kept.

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; sed -i 's/r=stats.tukey_hsd(\*g.values()); k=list(g)/g={k:v for k,v in g.items() if len(v)>1}; r=stats.tukey_hsd(*g.values()); k=list(g)/; s/combinations(range(4),2)}/combinations(range(len(k)),2)}/' an.py
cat >> an.py <<'E'
print(s[~s.form].w.describe(), m[["L0","W0"]].agg(["mean","std"]))
print("welch",stats.ttest_ind(s.w[s.tr=="Exercised"],s.w[s.tr=="Control"],equal_var=False))
for nm,d in (("fish",s[~s.form]),("withsummary",s)):
    d=d.assign(time="0")
    for k,q in rd(d,"w").items(): print(nm,k,len(q),stats.ttest_ind(q.w[q.tr=="Exercised"],q.w[q.tr=="Control"]))
print(stats.ttest_ind(m.L0[m.tr=="Exercised"],m.L0[m.tr=="Control"]))
print(m.assign(K=m.W0/m.L0**3*1e5,K1=m.W1/m.L1**3*1e5)[["K","K1"]].describe(), m[m.W0/m.L0**3*1e5>1.3])
for y in P:
    if y!="syt_Dl":
        print(y,an(g[["time","tr",y]].dropna(),y,0,1),"int",an(g[["time","tr",y]].dropna(),y,1,3))
E
uv run --no-project --with fsspec --with aiohttp --with requests --with openpyxl --with pandas --with scipy --with statsmodels python -I $TMPDIR/an.py 2>&1 | sed 's/np.float64(\([^)]*\))/\1/g' | sed -n '/== syt_Dl/,$p'; date -u
```

**Agent calls Bash**

```bash
curl -sL -m 60 https://edepot.wur.nl/517329 -o $TMPDIR/p.pdf; ls -l $TMPDIR/p.pdf; uv run --no-project --with pypdf python -I -c "
import pypdf,sys
r=pypdf.PdfReader(sys.argv[1])
for p in r.pages[:4]:
    t=p.extract_text()
    i=t.find('specific growth rate')
    if 'calculated as' in t: j=t.find('calculated as'); print(t[j-200:j+500])
" $TMPDIR/p.pdf
curl -s "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=sra&id=38974709,38974690&retmode=json" | head -c 2500; sleep 1
curl -s "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi?dbfrom=pubmed&db=sra&id=32218940&retmode=json" | head -c 600; sleep 1
for db in sra gds bioproject; do curl -s "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=$db&term=Salmo+salar+AND+(swimming+OR+exercise)+AND+(brain+OR+forebrain+OR+telencephalon)&retmode=json&retmax=30" | head -c 330; echo; sleep 1; done
curl -s "https://www.ebi.ac.uk/ena/portal/api/search?result=study&query=tax_eq(8030)%20AND%20(study_title=%22*swim*%22%20OR%20study_title=%22*exerc*%22%20OR%20study_title=%22*telenceph*%22)&fields=study_accession,study_title,center_name,first_public&format=tsv" | head -40
curl -s "https://www.ebi.ac.uk/biostudies/api/v1/arrayexpress/search?query=salmo%20salar%20telencephalon&pageSize=20" | head -c 1200
```

```
== syt_Dl 26
a 30 (26, {'tr': (7.696, 0.0101), 'time': (3.351, 0.0786), 'tr:time': (7.81, 0.0096)}) II (26, {'tr': (6.694, 0.0156), 'time': (3.169, 0.0867), 'tr:time': (7.81, 0.0096)}) [1.0, 0.329, 0.192, 0.332] {('C3', 'C8'): 0.0161, ('C3', 'E3'): 0.004, ('C3', 'E8'): 0.0248, ('C8', 'E3'): 0.8894, ('C8', 'E8'): 1.0, ('E3', 'E8'): 0.9008}
b 30 (26, {'tr': (7.696, 0.0101), 'time': (3.351, 0.0786), 'tr:time': (7.81, 0.0096)}) II (26, {'tr': (6.694, 0.0156), 'time': (3.169, 0.0867), 'tr:time': (7.81, 0.0096)}) [1.0, 0.329, 0.192, 0.332] {('C3', 'C8'): 0.0161, ('C3', 'E3'): 0.004, ('C3', 'E8'): 0.0248, ('C8', 'E3'): 0.8894, ('C8', 'E8'): 1.0, ('E3', 'E8'): 0.9008}
c 30 (26, {'tr': (7.696, 0.0101), 'time': (3.351, 0.0786), 'tr:time': (7.81, 0.0096)}) II (26, {'tr': (6.694, 0.0156), 'time': (3.169, 0.0867), 'tr:time': (7.81, 0.0096)}) [1.0, 0.329, 0.192, 0.332] {('C3', 'C8'): 0.0161, ('C3', 'E3'): 0.004, ('C3', 'E8'): 0.0248, ('C8', 'E3'): 0.8894, ('C8', 'E8'): 1.0, ('E3', 'E8'): 0.9008}
d 29 (25, {'tr': (7.985, 0.0091), 'time': (1.716, 0.2021), 'tr:time': (8.171, 0.0085)}) II (25, {'tr': (6.219, 0.0196), 'time': (1.209, 0.282), 'tr:time': (8.171, 0.0085)}) [0.705, 0.329, 0.192, 0.332] {('C3', 'C8'): 0.0409, ('C3', 'E3'): 0.0044, ('C3', 'E8'): 0.0573, ('C8', 'E3'): 0.6406, ('C8', 'E8'): 1.0, ('E3', 'E8'): 0.6699}
e 17 (13, {'tr': (0.051, 0.8251), 'time': (0.622, 0.4445), 'tr:time': (0.904, 0.359)}) II (13, {'tr': (0.044, 0.8378), 'time': (0.127, 0.7278), 'tr:time': (0.904, 0.359)}) [0.218, 0.136, 0.162, 0.17] {('C8', 'E3'): 0.819, ('C8', 'E8'): 0.7776, ('E3', 'E8'): 0.9854}
== syt_Dm 31
a 34 (31, {'tr': (0.114, 0.7381), 'time': (0.922, 0.3445)}) II  [1.0, 0.805, 1.001, 0.592] 
b 32 (29, {'tr': (0.718, 0.4036), 'time': (0.1, 0.7542)}) II  [0.689, 0.805, 0.599, 0.592] 
c 32 (29, {'tr': (0.718, 0.4036), 'time': (0.1, 0.7542)}) II  [0.689, 0.805, 0.599, 0.592] 
d 33 (30, {'tr': (1.747, 0.1962), 'time': (0.226, 0.6381)}) II  [1.0, 0.805, 0.599, 0.592] 
e 23 (20, {'tr': (3.19, 
[... 148 more lines not kept]
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
ls schemas; cat schemas/attempt*.json | head -c 16000; sed -n '/^findings/,/^verifications/p' attempts/fouke-2025-01.yaml | head -30; cat questions/README.md | head -40
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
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
[... 541 more lines not kept]
```

**Agent calls Bash**

```bash
curl -s -m 30 -X POST https://api.figshare.com/v2/articles/search -H 'Content-Type: application/json' -d '{"search_for":"\"Swimming exercise enhances brain plasticity in fish\"","page_size":20}' | python3 -c "import json,sys; [print(a['id'],a['title'],a['doi']) for a in json.load(sys.stdin)]"
curl -s -m 30 -X POST https://api.figshare.com/v2/collections/search -H 'Content-Type: application/json' -d '{"search_for":"\"Swimming exercise enhances brain plasticity in fish\""}' | head -c 600; which quarto; python3 --version
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
python3 - <<'E'
import json
print(json.dumps(json.load(open('schemas/attempt.schema.json'))['properties']['findings']['items'],indent=0)[:5000])
print(list(json.load(open('schemas/entry.schema.json'))['properties']))
E
curl -s -m 30 https://api.figshare.com/v2/articles/11447808/versions/2 | python3 -c "import json,sys; print(json.load(sys.stdin)['files'])"
grep -n "large literal\|MAX_LIT\|helper" tools/entry.py | head -20; ls entries/fouke-2025/ -la; cat .gitignore | head -20
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
sed -n 28,50p tools/entry.py; grep -n "Summary\|Result:" tools/entry.py | head; cat entries/fouke-2025/requirements.in | tr '\n' ' '; cat .protocol 2>/dev/null | head -3; tail -c 1500 README.md; grep -n "fouke-2025" -r --include=*.md --include=*.yaml --include=*.json . -l 2>/dev/null | grep -v node_modules | head
```

```
go to --output-dir (default: executed/<name>/, which git ignores). A notebook
that takes longer than --max-minutes fails, even if it ran without error.
A run that passes leaves a stamp beside the executed copies (.clean-run.json):
a hash of everything the run read (`hash` prints it) and of each executed
copy. `run` asked again with nothing changed since reuses those copies and says
so, without executing anything; --fresh executes all the same.

`handover` builds what a verifier is given in its first round
(docs/protocol.md): the executed notebooks with the conclusions removed (every
markdown cell that begins "**Result:" and everything from the "## Summary"
heading on), the helper modules and the claims files, in
executed/<name>/handover/. Run the entry first.

Requires `uv` on PATH, and `pyyaml`, `jsonschema` and `nbformat` to run this
script itself. The entry's own dependencies come only from its lock file.
"""

from __future__ import annotations

import argparse
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/mes-2020; cd entries/mes-2020
printf 'aiohttp\nfsspec\nnumpy\nopenpyxl\npandas\nrequests\nscipy\nstatsmodels\n' > requirements.in
cat > entry.yaml <<'E'
schema_version: 1
name: mes-2020
type: reproduction
title: Growth and brain gene expression of exercised Atlantic salmon (Mes et al. 2020)
description: Tests the growth and qPCR findings of Mes, Palstra, Henkel, Mayer and Vindas (2020) on
  Figshare item 11447811, the workbook of body measurements and of synaptotagmin, bdnf, pcna and
  neurod expression in three telencephalic regions of exercised and control salmon at three and eight
  weeks. It recomputes the paper's t-test, two-way ANOVAs and Tukey-Kramer comparisons, and shows what
  the deposited growth rate column holds. The RNA-seq data are not in the item.
license: Apache-2.0
notebooks:
- path: reproduce_mes_2020.ipynb
  title: Reproducing Mes et al. (2020) from Figshare 11447811
  runtime_minutes: 1
helpers:
- mes.py
related:
- id: figshare:11447811/2
  relation: uses_data
- id: doi:10.1098/rsos.191640
  relation: reproduces
E
cat > mes.py <<'E'
"""Loading and statistics for Figshare 11447811 version 2, the data of Mes et al. (2020).

The item is one workbook with two sheets, read into memory from Figshare. Where each choice comes from:

- Two-way ANOVA on treatment and time, Student's t-test, Tukey-Kramer post hoc test: the paper's
  Methods, "Statistical analyses", as the claims file gives them.
- Type III sums of squares with sum-to-zero contrasts decide where types differ, as an assumption the
  claims file makes (the paper names no type). Type II and sequential sums are shown beside them.
- Outlier readings (a) to (e): the claims file. Squared deviation from the mean over the variance,
  against chi-squared with 1 df at 95% (3.84), is its assumed form of the paper's "chi-squared test".
  The variance is the sample variance (n - 1), a standard choice.
- Relative expression: the deposited values, divided by the three-week control mean of the measure
  (Methods, "Relative transcript abundance"). The scaling cannot change an F or a p.
- SGR by the paper's definition: Methods, "Swimming exercise regime", (ln final - ln initial mass)
  x 100 / t, with t in days. The text under paper/ lacks the equation line; the claims file gives this
  form, and 21 and 56 days for three and eight weeks.
"""
import hashlib
import io
import itertools

import fsspec
import numpy as np
import openpyxl
import pandas as pd
import requests
import statsmodels.api as sm
from scipy import stats
from statsmodels.formula.api import ols

ARTICLE, VERSION = "11447811", "2"           # figshare:11447811/2
API = f"https://api.figshare.com/v2/articles/{ARTICLE}/versions/"
CHI2_CUT = stats.chi2.ppf(0.95, 1)
READINGS = {"a": "as deposited", "b": "one per group", "c": "repeated per group",
            "d": "one over all", "e": "repeated over all"}
GENES, REGIONS = ["syt", "bdnf", "pcna", "neurod"], ["Dl", "Dm", "Vv"]


def files(version=VERSION):
    """The file list of a version of the item, from Figshare's public API."""
    r = requests.get(API + str(version), timeout=60)
    r.raise_for_status()
    return r.json()["files"]


def workbook(formulas=False):
    """The pinned workbook, read into memory; `formulas` gives the formulas in place of their values."""
    f = files()[0]
    with fsspec.open(f"https://ndownloader.figshare.com/files/{f['id']}", block_size=2**20) as h:
        raw = h.read()
    if hashlib.md5(raw).hexdigest() != f["computed_md5"]:
        raise ValueError("the file read does not have the MD5 Figshare lists")
    return openpyxl.load_workbook(io.BytesIO(raw), data_only=not formulas)


def start_masses(values, formulas):
    """Columns A to C of the first sheet: every value under Weight, and whether its cell is a formula."""
    a, b = values["Morphometric data"], formulas["Morphometric data"]
    d = pd.DataFrame([{"row": i, "treatment": a.cell(i, 1).value.strip(), "mass": a.cell(i, 2).value,
                       "formula": b.cell(i, 2).value if isinstance(b.cell(i, 2).value, str) else None}
                      for i in range(2, a.max_row + 1) if a.cell(i, 2).value is not None])
    return d


def fish_table(values):
    """Columns E to N of the first sheet: one row per fish, with its start and end measurements."""
    names = ["fish", "pit", "treatment", "sex", "time", "length_start", "mass_start", "length_end",
             "mass_end", "sgr_deposited"]
    rows = [[c.value for c in r[4:14]] for r in values["Morphometric data"].iter_rows(min_row=2)]
    d = pd.DataFrame([r for r in rows if r[0] is not None], columns=names)
    d["sex"] = d.sex.str.upper()
    d["sgr_definition"] = sgr(d, 21, 56)
    return d


def sgr(d, days3, days8):
    """The paper's definition: (ln final - ln initial mass) x 100 / t, t in days."""
    return 100 * np.log(d.mass_end / d.mass_start) / d.time.map({"3 weeks": days3, "8 weeks": days8})


def expression_table(values):
    """The second sheet, one row per fish. `Exercise` there is the `Exercised` of the first sheet."""
    names = ["assay", "sample", "time", "treatment", "sex", "length", "mass"]
    names += [f"{g}_{r}" for r in REGIONS for g in GENES]
    d = pd.DataFrame([[c.value for c in r] for r in values["Gene expression data"].iter_rows(min_row=2)],
                     columns=names)
    d["treatment"] = d.treatment.replace({"Exercise": "Exercised"})
    return d.astype({c: float for c in names[7:]})


def relative(d, measure):
    """Rows with a value, scaled so that the three-week control mean is 1."""
    d = d[["treatment", "time", measure]].dropna().copy()
    d[measure] /= d.loc[(d.treatment == "Control") & (d.time == "3 weeks"), measure].mean()
    return d


def drop_outliers(d, y, by, repeat):
    """Remove the value farthest from the mean when its squared deviation over the variance exceeds
    3.84, in each group of `by` (or over all values when `by` is None), once or until none exceeds it."""
    dropped = []
    for idx in ([list(g.index) for _, g in d.groupby(by)] if by else [list(d.index)]):
        while len(idx) > 2:
            v = d.loc[idx, y]
            x = (v - v.mean()) ** 2 / v.var()
            if x.max() <= CHI2_CUT:
                break
            dropped.append(x.idxmax())
            idx.remove(x.idxmax())
            if not repeat:
                break
    return d.drop(dropped)


def readings(d, y, by=("treatment", "time")):
    by = list(by)
    return {"a": d, "b": drop_outliers(d, y, by, False), "c": drop_outliers(d, y, by, True),
            "d": drop_outliers(d, y, None, False), "e": drop_outliers(d, y, None, True)}


def anova(d, y, interaction, typ):
    """Residual df and {effect: (F, p)}. `typ` is 3, 2, "treatment first" or "time first" (sequential)."""
    a, b = "C(treatment, Sum)", "C(time, Sum)"
    first, second = (b, a) if typ == "time first" else (a, b)
    fit = ols(f"y ~ {first} {'*' if interaction else '+'} {second}", d.rename(columns={y: "y"})).fit()
    t = sm.stats.anova_lm(fit, typ=typ if isinstance(typ, int) else 1)
    names = {a: "treatment", b: "time", f"{a}:{b}": "interaction", f"{b}:{a}": "interaction"}
    return int(fit.df_resid), {names[k]: (t.F[k], t["PR(>F)"][k]) for k in t.index if k in names}


def effects(d, y, interaction):
    """Exercised minus control and eight minus three weeks, each averaged over the other factor, with
    95% confidence intervals, from the sum-to-zero model."""
    fit = ols(f"y ~ C(treatment, Sum) {'*' if interaction else '+'} C(time, Sum)",
              d.rename(columns={y: "y"})).fit()
    out = {}
    for name, term in (("treatment", "C(treatment, Sum)[S.Control]"), ("time", "C(time, Sum)[S.3 weeks]")):
        lo, hi = fit.conf_int().loc[term]
        out[name] = (-2 * fit.params[term], -2 * hi, -2 * lo)
    return out


def tukey(d, y):
    """Tukey-Kramer p for every pair of the four groups (C3, C8, E3, E8)."""
    g = {k[0][0] + k[1][0]: v[y].to_numpy() for k, v in d.groupby(["treatment", "time"]) if len(v) > 1}
    p = stats.tukey_hsd(*g.values()).pvalue
    names = list(g)
    return {f"{names[i]}-{names[j]}": p[i, j] for i, j in itertools.combinations(range(len(names)), 2)}


def group_means(d, y):
    return {k[0][0] + k[1][0]: v[y].mean() for k, v in d.groupby(["treatment", "time"])}


def analyse(d, y, interaction, paper_df):
    """Every outlier reading and type of sums of squares, and the reading that decides: the first of (a)
    to (e) with a residual df the paper prints (tried in the order given), else (a) as an assumption."""
    sets = readings(d, y)
    types = [3, 2] if interaction else [3, "treatment first", "time first"]
    res = {k: {t: anova(q, y, interaction, t) for t in types} for k, q in sets.items()}
    decides = next((k for df in paper_df for k in sets if res[k][3][0] == df), None)
    return {"sets": sets, "res": res, "decides": decides or "a", "df_matched": decides is not None,
            "y": y, "interaction": interaction, "paper_df": paper_df}


def show(an, terms, paper, pairs=()):
    """Print the readings for the effects a claim names, beside the paper's F and p."""
    y = an["y"]
    print(f"{y}: residual df the paper prints {' or '.join(map(str, an['paper_df']))}; deciding reading "
          f"({an['decides']})" + ("" if an["df_matched"] else ", as no reading gives that df"))
    for t in terms:
        print(f"  paper, {t}: F = {paper[t][0]}, p {paper[t][1]}")
    for k, by_type in an["res"].items():
        q = an["sets"][k]
        print(f"({k}) {READINGS[k]}: n = {len(q)}, dropped {len(an['sets']['a']) - len(q)}")
        for typ, (df, eff) in by_type.items():
            label = f"type {typ}" if isinstance(typ, int) else f"sequential, {typ}"
            if not an["interaction"] and typ == 3:
                label = "types II and III"
            print(f"    {label:29s} " + "; ".join(
                f"{t} F(1,{df}) = {eff[t][0]:.3f}, p = {eff[t][1]:.4g}" for t in terms))
        size = effects(q, y, an["interaction"])
        for t in terms:
            if t in size:
                e = size[t]
                print(f"    {'exercised - control' if t == 'treatment' else '8 - 3 weeks':29s} "
                      f"{e[0]:.4g} (95% CI {e[1]:.4g} to {e[2]:.4g})")
        if pairs:
            tk = tukey(q, y)
            print("    Tukey-Kramer p                " + "; ".join(
                f"{a} {tk[a]:.4g}" if a in tk else f"{a} not computed (a group of one)" for a in pairs))
        print("    group means                   " + ", ".join(
            f"{g} {v:.4g}" for g, v in group_means(q, y).items()))


def deciding(an, typ=3):
    """The deciding reading's data and its {effect: (F, p)}."""
    return an["sets"][an["decides"]], an["res"][an["decides"]][typ][1]
E
date -u
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd 
cat > $TMPDIR/gen.py <<'E'
import sys, yaml, json, textwrap
sys.path.insert(0,"entries/mes-2020")
import mes, nbformat, numpy as np, pandas as pd
from scipy import stats
from nbformat.v4 import new_notebook,new_markdown_cell as M,new_code_cell
C={c["id"]:c for c in yaml.safe_load(open("claims/mes-2020.yaml"))["claims"]}
V,F=mes.workbook(),mes.workbook(True)
start,fish,expr=mes.start_masses(V,F),mes.fish_table(V),mes.expression_table(V)
def cell(src,tag=None):
    c=new_code_cell(textwrap.dedent(src).strip()); 
    if tag: c.metadata["tags"]=[tag]
    return c
def p(x): return "p < 0.001" if x<0.001 else f"p = {x:.3f}" if x>=.01 else f"p = {x:.4f}"
pr={}  # paper stats
MEAS={"mass_end":(203,),"sgr_deposited":(203,),"syt_Dl":(26,),"syt_Dm":(31,),"syt_Vv":(28,),"bdnf_Dl":(32,),"bdnf_Dm":(32,),"bdnf_Vv":(32,),
"pcna_Dl":(25,),"pcna_Dm":(23,),"pcna_Vv":(26,23),"neurod_Dl":(31,),"neurod_Dm":(31,),"neurod_Vv":(28,32)}
AN={}
for y,df in MEAS.items():
    inter=y in("mass_end","sgr_deposited","syt_Dl")
    AN[y]=mes.analyse(fish if y in("mass_end","sgr_deposited") else mes.relative(expr,y),y,inter,list(df))
S={ # id: (measure, terms{paper}, pairs, check code, kind)
"body-mass-time-effect":("mass_end",{"time":(68.6,"< 0.001")},[]),
"body-mass-no-treatment-main-effect":("mass_end",{"treatment":(2.54,"= 0.11")},[]),
"body-mass-higher-eight-weeks":("mass_end",{"interaction":(4.7,"= 0.03")},["C8-E8"]),
"body-mass-no-difference-three-weeks":("mass_end",{},["C3-E3"]),
"sgr-higher-with-exercise":("sgr_deposited",{"treatment":(8.16,"= 0.005")},["C8-E8"]),
"sgr-no-difference-three-weeks":("sgr_deposited",{},["C3-E3"]),
"sgr-time-effect":("sgr_deposited",{"time":(334,"< 0.001")},[]),
"sgr-no-interaction":("sgr_deposited",{"interaction":(0.29,"= 0.59")},[]),
"syt-dl-control-three-weeks-highest":("syt_Dl",{"treatment":(7.7,"= 0.01"),"interaction":(7.81,"= 0.001 (as printed)")},["C3-C8","C3-E3","C3-E8"]),
"syt-dl-no-time-effect":("syt_Dl",{"time":(3.35,"= 0.08")},[]),
"syt-dm-no-effects":("syt_Dm",{"time":(0.92,"= 0.34"),"treatment":(0.11,"= 0.74")},[]),
"syt-vv-higher-with-exercise":("syt_Vv",{"treatment":(6.06,"= 0.02")},[]),
"syt-vv-no-time-effect":("syt_Vv",{"time":(0.26,"= 0.61")},[]),
"bdnf-dl-no-effects":("bdnf_Dl",{"time":(0.11,"= 0.74"),"treatment":(0.63,"= 0.43")},[]),
"bdnf-dm-no-effects":("bdnf_Dm",{"time":(1.76,"= 0.19"),"treatment":(0.05,"= 0.83")},[]),
"bdnf-vv-higher-with-exercise":("bdnf_Vv",{"treatment":(4.22,"= 0.05")},[]),
"bdnf-vv-no-time-effect":("bdnf_Vv",{"time":(0.42,"= 0.52")},[]),
"pcna-dl-higher-with-exercise":("pcna_Dl",{"treatment":(5.15,"= 0.03")},[]),
"pcna-dl-higher-at-both-times":("pcna_Dl",{"treatment":(5.15,"= 0.03")},["C3-E3","C8-E8"]),
"pcna-dl-no-time-effect":("pcna_Dl",{"time":(0.02,"= 0.9")},[]),
"pcna-dm-no-effects":("pcna_Dm",{"time":(0.61,"= 0.44"),"treatment":(0.2,"= 0.66")},[]),
"pcna-vv-no-effects":("pcna_Vv",{"time":(0.28,"= 0.6"),"treatment":(0.54,"= 0.47")},[]),
"neurod-dm-decreases-over-time":("neurod_Dm",{"time":(4.75,"= 0.04")},[]),
"neurod-dm-no-treatment-effect":("neurod_Dm",{"treatment":(1.98,"= 0.17")},[]),
"neurod-dl-no-effects":("neurod_Dl",{"time":(0.15,"= 0.7"),"treatment":(2.77,"= 0.12")},[]),
"neurod-vv-no-effects":("neurod_Vv",{"time":(2.15,"= 0.15"),"treatment":(2.11,"= 0.16")},[]),
}
ASSUMED={"initial-mass-no-difference","body-mass-no-treatment-main-effect","syt-dl-no-time-effect","bdnf-vv-higher-with-exercise","bdnf-vv-no-time-effect","pcna-vv-no-effects","neurod-vv-no-effects"}
UNIT={"mass_end":" g","sgr_deposited":""}
paper_t={"body-mass-no-difference-three-weeks":"0.99","body-mass-higher-eight-weeks":"0.002","sgr-higher-with-exercise":"0.007","sgr-no-difference-three-weeks":"0.53"}
MAIN={}; NOTES={}
def sentence(id):
    """numbers of the deciding reading, then how other readings behave"""
    y,terms,pairs=S[id]; an=AN[y]; k=an["decides"]; q=an["sets"][k]; df,eff=an["res"][k][3]
    out=[]
    for t in terms:
        f,pv=eff[t]; s=f"{t} F(1,{df}) = {f:.2f}, {p(pv)} (paper F = {terms[t][0]}, p {terms[t][1]})"; out.append(s)
    e=mes.effects(q,y,an["interaction"]); u=UNIT.get(y," in units of the three-week control mean")
    for t in terms:
        if t in e: out.append(f"{'exercised minus control' if t=='treatment' else 'eight minus three weeks'} {e[t][0]:.3g}{u} (95% CI {e[t][1]:.3g} to {e[t][2]:.3g})")
    if pairs:
        tk=mes.tukey(q,y); names={"C3":"control 3 weeks","E3":"exercised 3 weeks","C8":"control 8 weeks","E8":"exercised 8 weeks"}
        for a in pairs:
            i,j=a.split("-"); out.append(f"Tukey-Kramer {names[i]} against {names[j]} {p(tk[a])}"+(f" (paper p = {paper_t[id]})" if id in paper_t else ""))
    m=mes.group_means(q,y); g="group means control 3 weeks %.3g, control 8 weeks %.3g, exercised 3 weeks %.3g, exercised 8 weeks %.3g"%tuple(m[x] for x in("C3","C8","E3","E8"))
    out.append(g)
    return "; ".join(out)
def others(id):
    """range of the p values in the other outlier readings and types"""
    y,terms,pairs=S[id]; an=AN[y]; bits=[]
    for t in terms:
        L=[]
        for k,bt in an["res"].items():
            if k!="a": L.append(f"({k}) {bt[3][1][t][1]:.2g}")
        bits.append(f"{t} p with outliers removed "+", ".join(L))
        ty=[x for x in an["res"]["a"] if x!=3]
        v=[(f"type {x}" if x==2 else f"sequential, {x}")+f" {an['res']['a'][x][1][t][1]:.2g}" for x in ty]
        if t!="interaction": bits.append(f"{t} p as deposited by "+", ".join(v))
    for a in pairs:
        L=[]
        for k,q in an["sets"].items():
            if k!="a":
                tk=mes.tukey(q,y); L.append(f"({k}) "+(f"{tk[a]:.2g}" if a in tk else "not computed"))
        bits.append(f"Tukey-Kramer {a} p with outliers removed "+", ".join(L))
    return "; ".join(bits)
if __name__=="__main__":
    for id in S: print("##",id,"\n",sentence(id),"\n   ",others(id))
E
cat > $TMPDIR/req.txt <<'E'
fsspec
aiohttp
requests
openpyxl
pandas
scipy
statsmodels
pyyaml
nbformat
jsonschema
E
uv venv -q $TMPDIR/v && uv pip install -q --python $TMPDIR/v/bin/python -r $TMPDIR/req.txt && $TMPDIR/v/bin/python $TMPDIR/gen.py
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/x.py <<'E'
import sys; sys.path.insert(0,"entries/mes-2020")
import mes,itertools,collections
from scipy import stats
V,F=mes.workbook(),mes.workbook(True); s,f,e=mes.start_masses(V,F),mes.fish_table(V),mes.expression_table(V)
import numpy as np
r=[]
for a,b in itertools.product(range(19,24),range(54,59)):
    d=f.assign(z=mes.sgr(f,a,b)); an=mes.anova(d,"z",True,3)[1]; t=mes.tukey(d,"z"); r.append((an["treatment"][1],an["time"][1],an["interaction"][1],t["C3-E3"],t["C8-E8"]))
r=np.array(r); print(r.min(0),r.max(0)); print(r[12])
print((mes.sgr(f,21,56)).groupby([f.treatment,f.time]).mean(), "ratio", (f.sgr_deposited/f.sgr_definition).groupby(f.time).agg(["min","max"]))
j=e.merge(f,left_on=["length","mass","time","treatment"],right_on=["length_end","mass_end","time","treatment"],how="left",suffixes=("","_f"))
print(j.groupby("sample").fish.agg(["count",list])); 
print(f[(f.time=="3 weeks")&(f.treatment=="Control")&f.sex.notna()][["fish","sex","length_end","mass_end"]]); 
m=e.merge(f,left_on="sample",right_on="fish",suffixes=("","_f")); print(len(m),(m.treatment!=m.treatment_f).sum(),(m.time!=m.time_f).sum(),((m.mass==m.mass_end)).sum())
print(e[e.columns[7:]].agg(["min","max","count"]).T)
print(f.sex.notna().groupby([f.treatment,f.time]).sum())
for y in ("syt_Dl",): print(mes.tukey(mes.relative(e,y),y))
E
$TMPDIR/v/bin/python $TMPDIR/x.py
```

```
## body-mass-time-effect 
 time F(1,203) = 68.62, p < 0.001 (paper F = 68.6, p < 0.001); eight minus three weeks 6.24 g (95% CI 4.76 to 7.73); group means control 3 weeks 24.7, control 8 weeks 29.3, exercised 3 weeks 24.2, exercised 8 weeks 32.1 
    time p with outliers removed (b) 3.3e-15, (c) 1.1e-25, (d) 1.1e-14, (e) 3e-11; time p as deposited by type 2 1.4e-14
## body-mass-no-treatment-main-effect 
 treatment F(1,203) = 2.54, p = 0.113 (paper F = 2.54, p = 0.11); exercised minus control 1.2 g (95% CI -0.286 to 2.69); group means control 3 weeks 24.7, control 8 weeks 29.3, exercised 3 weeks 24.2, exercised 8 weeks 32.1 
    treatment p with outliers removed (b) 0.27, (c) 0.39, (d) 0.14, (e) 0.29; treatment p as deposited by type 2 0.004
## body-mass-higher-eight-weeks 
 interaction F(1,203) = 4.71, p = 0.031 (paper F = 4.7, p = 0.03); Tukey-Kramer control 8 weeks against exercised 8 weeks p = 0.0021 (paper p = 0.002); group means control 3 weeks 24.7, control 8 weeks 29.3, exercised 3 weeks 24.2, exercised 8 weeks 32.1 
    interaction p with outliers removed (b) 0.0052, (c) 3.8e-05, (d) 0.038, (e) 0.04; Tukey-Kramer C8-E8 p with outliers removed (b) 0.0011, (c) 7e-05, (d) 0.0041, (e) 0.016
## body-mass-no-difference-three-weeks 
 Tukey-Kramer control 3 weeks against exercised 3 weeks p = 0.987 (paper p = 0.99); group means control 3 weeks 24.7, control 8 weeks 29.3, exercised 3 weeks 24.2, exercised 8 weeks 32.1 
    Tukey-Kramer C3-E3 p with outliers removed (b) 0.74, (c) 0.17, (d) 0.99, (e) 0.93
## sgr-higher-with-exercise 
 treatment F(1,203) = 8.16, p = 0.0047 (paper F = 8.16, p = 0.005); exercised minus control 0.00814 (95% CI 0.00252 to 0.0138); Tukey-Kramer control 8 weeks against exercised 8 weeks p = 0.0071 (paper p = 0.007); group means control 3 weeks 0.0271, control 8 weeks 0.0777, exercised 3 weeks 0.0337, exercised 8 weeks 0.0874 
    treatment p with outliers removed (b) 0.011, (c) 0.00017, (d) 0.0059, (e) 0.0017; treatment p as deposited by type
[... 63 more lines not kept]
```

```
[0.00029266 0.00187593 0.19666847 0.0204045  0.04645531] [4.84761377e-04 9.88593515e-01 4.12460514e-01 5.44374013e-02
 1.02126442e-01]
[3.69689201e-04 6.90768086e-01 2.93382046e-01 3.38243567e-02
 6.81102594e-02]
treatment  time   
Control    3 weeks    0.614074
           8 weeks    0.660598
Exercised  3 weeks    0.763890
           8 weeks    0.742898
dtype: float64 ratio             min     max
time                   
3 weeks  0.0441  0.0441
8 weeks  0.1176  0.1176
        count            list
sample                       
24          0           [nan]
25          1         [283.0]
26          1          [36.0]
27          1          [35.0]
28          1         [208.0]
[... 70 more lines not kept]
```

**Agent calls Bash**

```bash
E=https://eutils.ncbi.nlm.nih.gov/entrez/eutils
P=$(curl -s "$E/esearch.fcgi?db=pubmed&term=10.1098/rsos.191640&retmode=json" | python3 -c "import json,sys;print(json.load(sys.stdin)['esearchresult']['idlist'][0])"); echo pmid $P; sleep 1
curl -s "$E/elink.fcgi?dbfrom=pubmed&id=$P&cmd=acheck&retmode=json" | grep -o '"dbto":"[a-z]*"' | tr '\n' ' '; sleep 1
curl -s "$E/elink.fcgi?dbfrom=pmc&id=7029906&cmd=acheck&retmode=json" | grep -o '"dbto":"[a-z]*"'| tr '\n' ' '; echo
for q in 'salmo%20salar%20exercise%20brain%20Henkel' '%22salmo%20salar%22%20AND%20swimming' '%22salmo%20salar%22%20AND%20telencephalon%20AND%20exercise' 'Vindas%20salmo%20salar'; do echo "== $q"; curl -s "https://www.ebi.ac.uk/biostudies/api/v1/arrayexpress/search?query=$q&pageSize=8" | python3 -c "
import json,sys; d=json.load(sys.stdin); print(d['totalHits']); [print(h['accession'],h['title'][:110],h.get('author','')[:60]) for h in d['hits']]"; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat >> entries/mes-2020/mes.py <<'E'


def show_definition(fish, days3=(19, 23), days8=(54, 58)):
    """The growth-rate tests on SGR by the paper's definition, as a variant. The sampling days are given
    only in weeks, so the last lines give the range of each p over a few days either side (a standard
    robustness check, not a choice that decides anything)."""
    an = analyse(fish, "sgr_definition", True, [203])
    show(an, [], {}, ["C3-E3", "C8-E8"])
    for k, by_type in an["res"].items():
        df, eff = by_type[3]
        print(f"({k}) type 3: " + "; ".join(f"{t} F(1,{df}) = {f:.3f}, p = {p:.4g}" for t, (f, p) in eff.items()))
    grid = []
    for a, b in itertools.product(range(days3[0], days3[1] + 1), range(days8[0], days8[1] + 1)):
        d = fish.assign(z=sgr(fish, a, b))
        eff, tk = anova(d, "z", True, 3)[1], tukey(d, "z")
        grid.append({**{t: eff[t][1] for t in eff}, "C3-E3": tk["C3-E3"], "C8-E8": tk["C8-E8"]})
    grid = pd.DataFrame(grid)
    print(f"p over sampling days {days3[0]} to {days3[1]} and {days8[0]} to {days8[1]} (as deposited, type 3):")
    print("  " + "; ".join(f"{c} {grid[c].min():.3g} to {grid[c].max():.3g}" for c in grid))
E
cat > $TMPDIR/build.py <<'E'
import sys,os; sys.path.insert(0,os.environ["TMPDIR"])
from gen import *
NB="reproduce_mes_2020.ipynb"
CHK={ # code printed in each claim cell, applied to the deciding reading
"body-mass-time-effect":'print("time p < 0.05:", eff["time"][1] < 0.05)',
"body-mass-no-treatment-main-effect":'print("treatment p >= 0.05, type III:", eff["treatment"][1] >= 0.05)',
"body-mass-higher-eight-weeks":'tk, m = mes.tukey(q, y), mes.group_means(q, y)\nprint("interaction p < 0.05:", eff["interaction"][1] < 0.05)\nprint("exercised heavier at eight weeks:", m["E8"] > m["C8"], "; Tukey-Kramer p < 0.05:", tk["C8-E8"] < 0.05)',
"body-mass-no-difference-three-weeks":'print("Tukey-Kramer p >= 0.05:", mes.tukey(q, y)["C3-E3"] >= 0.05)',
"sgr-higher-with-exercise":'tk, m = mes.tukey(q, y), mes.group_means(q, y)\nprint("treatment p < 0.05:", eff["treatment"][1] < 0.05)\nprint("exercised higher at eight weeks:", m["E8"] > m["C8"], "; Tukey-Kramer p < 0.05:", tk["C8-E8"] < 0.05)',
"sgr-no-difference-three-weeks":'print("Tukey-Kramer p >= 0.05:", mes.tukey(q, y)["C3-E3"] >= 0.05)',
"sgr-time-effect":'print("time p < 0.05:", eff["time"][1] < 0.05)',
"sgr-no-interaction":'print("interaction p >= 0.05:", eff["interaction"][1] >= 0.05)',
"syt-dl-control-three-weeks-highest":'tk, m = mes.tukey(q, y), mes.group_means(q, y)\nprint("treatment and interaction p < 0.05:", eff["treatment"][1] < 0.05, eff["interaction"][1] < 0.05)\nprint("three-week controls highest:", max(m, key=m.get) == "C3", "; each Tukey-Kramer p < 0.05:",\n      [bool(tk[k] < 0.05) for k in ("C3-C8", "C3-E3", "C3-E8")])',
"pcna-dl-higher-at-both-times":'tk, m = mes.tukey(q, y), mes.group_means(q, y)\nprint("(i) treatment p < 0.05:", eff["treatment"][1] < 0.05, "; exercised mean higher at 3 and 8 weeks:",\n      m["E3"] > m["C3"], m["E8"] > m["C8"])\nprint("(ii) Tukey-Kramer p < 0.05 at 3 and 8 weeks:", tk["C3-E3"] < 0.05, tk["C8-E8"] < 0.05)',
"neurod-dm-decreases-over-time":'m = mes.effects(q, y, False)["time"][0]\nprint("time p < 0.05:", eff["time"][1] < 0.05, "; three weeks above eight weeks:", m < 0)\nprint("3 weeks above 8 weeks in controls and in exercised:", mes.group_means(q, y)["C3"] > mes.group_means(q, y)["C8"],\n      mes.group_means(q, y)["E3"] > mes.group_means(q, y)["E8"])',
}
for i in S:
    if i in CHK: continue
    if i.endswith("higher-with-exercise"): CHK[i]='print("treatment p < 0.05:", eff["treatment"][1] < 0.05, "; positive for exercised fish:",\n      mes.effects(q, y, False)["treatment"][0] > 0)'
    elif i.endswith("no-time-effect"): CHK[i]='print("time p >= 0.05:", eff["time"][1] >= 0.05)'
    elif i.endswith("no-treatment-effect"): CHK[i]='print("treatment p >= 0.05:", eff["treatment"][1] >= 0.05)'
    else: CHK[i]='print("time p >= 0.05:", eff["time"][1] >= 0.05, "; treatment p >= 0.05:", eff["treatment"][1] >= 0.05)'
dn=mes.analyse(fish,"sgr_definition",True,[203]); D=dn["res"]["a"][3][1]; DT=mes.tukey(fish,"sgr_definition"); DM=mes.group_means(fish,"sgr_definition")
SG=f"By the paper's definition of SGR, with 21 and 56 days, "
rest=" The deposited column is not SGR by that definition: it divides by 100/21 for every fish, so it is the log mass gain times 0.21 whatever the number of days."
COM={
"body-mass-time-effect":"Every outlier reading and both types of sums of squares give the same answer.",
"body-mass-no-treatment-main-effect":f"The outcome rests on the type of sums of squares: type III reproduces the paper's F, and type II gives a significant treatment effect (F = {AN['mass_end']['res']['a'][2][1]['treatment'][0]:.2f}, {p(AN['mass_end']['res']['a'][2][1]['treatment'][1])}). With an interaction present, the main effect says little by itself.",
"body-mass-higher-eight-weeks":"Both parts hold under every outlier reading.",
"body-mass-no-difference-three-weeks":"No outlier reading finds a difference at three weeks. The three-week groups have 28 fish each, against 73 and 78 at eight weeks.",
"sgr-higher-with-exercise":SG+f"the treatment effect remains ({p(D['treatment'][1])}), but the eight-week difference is no longer significant (Tukey-Kramer {p(DT['C8-E8'])}), which would be partially reproduced."+rest,
"sgr-no-difference-three-weeks":SG+f"exercised fish are higher at three weeks (Tukey-Kramer {p(DT['C3-E3'])}; means {DM['E3']:.3f} and {DM['C3']:.3f} % per day), which would be not reproduced. That p lies close to 0.05 and passes it for some sampling days within two days of 21 and 56."+rest,
"sgr-time-effect":SG+f"there is no time effect (F = {D['time'][0]:.2f}, {p(D['time'][1])}; means between {min(DM.values()):.3f} and {max(DM.values()):.3f} % per day), which would be not reproduced. The outcome confirms the paper's computation on the deposited column and does not show that growth rate changed over time."+rest,
"sgr-no-interaction":SG+f"there is no interaction either ({p(D['interaction'][1])}). Outlier reading (c) of the deposited column, which drops 24 fish, gives one ({p(AN['sgr_deposited']['res']['c'][3][1]['interaction'][1])})."+rest,
"syt-dl-control-three-weeks-highest":"The paper prints 0.001 for the interaction p; its own F gives 0.0096. The three-week control mean rests on 6 fish, one of them at 0.173 where the other five are between 0.015 and 0.075 in the deposited units; without it (reading d) the Tukey-Kramer comparison with exercised fish at eight weeks passes 0.05, and reading (e) removes most of that group and the effect.",
"syt-dl-no-time-effect":"Type II gives the same answer, as does every outlier reading.",
"syt-dm-no-effects":"Every outlier reading gives the same answer.",
"syt-vv-higher-with-exercise":"Readings (b) to (d) agree, and reading (e), which drops two fish, gives p above 0.05.",
"syt-vv-no-time-effect":"Every outlier reading gives the same answer.",
"bdnf-dl-no-effects":"Every outlier reading gives the same answer.",
"bdnf-dm-no-effects":"Every outlier reading gives the same answer.",
"bdnf-vv-higher-with-exercise":"The paper prints 32 residual df. The sheet holds 33 values, which give 30, and no outlier reading gives 32, so the values as deposited decide, as an assumption. They return the paper's F to two decimals, so 32 is probably a misprint. The result is marginal: removing one outlier or more (readings b to e) puts p above 0.05, and the exercised mean exceeds the control mean mainly at eight weeks.",
"bdnf-vv-no-time-effect":"The paper prints 32 residual df and the deposited values give 30, so the values as deposited decide, as an assumption. Every other reading gives the same answer.",
"pcna-dl-higher-with-exercise":"Every outlier reading gives p below 0.05. The three-week control group has 4 fish.",
"pcna-dl-higher-at-both-times":"The exercised mean is higher at both times and the overall effect is significant, which is the reading that decides. Neither single time point is significant by Tukey-Kramer, so the data do not establish the difference at three weeks or at eight weeks taken alone.",
"pcna-dl-no-time-effect":"Every outlier reading gives the same answer.",
"pcna-dm-no-effects":"Every outlier reading gives the same answer.",
"pcna-vv-no-effects":"The deposited values give 26 residual df, so the 23 the paper prints for the treatment effect is the misprint. Every outlier reading gives the same answer.",
"neurod-dm-decreases-over-time":"Three weeks is above eight weeks in both groups. The effect is sensitive to outliers: reading (d), one value fewer, and reading (e) give p above 0.05, as do sequential sums of squares with time first.",
"neurod-dm-no-treatment-effect":"Every outlier reading gives the same answer.",
"neurod-dl-no-effects":"The paper prints p = 0.12 for the treatment effect; its F gives 0.106. If outliers were still to be removed within groups (readings b and c), exercised fish would have significantly lower neurod; those readings do not give the paper's 31 residual df.",
"neurod-vv-no-effects":"The deposited values give 28 residual df, so the 32 the paper prints for the treatment effect is the misprint. If outliers were still to be removed within groups (readings b and c), exercised fish would have significantly lower neurod; those readings do not give 28 or 32 df.",
}
ORDER=["initial-mass-no-difference"]+list(S)
BL=[c for c in C if c not in ORDER]
assert len(ORDER)+len(BL)==len(C),BL
tt=lambda d:stats.ttest_ind(d.mass[d.treatment=="Exercised"],d.mass[d.treatment=="Control"])
real=start[start.formula.isna()]; T=tt(real); TA=tt(start)
W=stats.ttest_ind(start.mass[start.treatment=="Exercised"],start.mass[start.treatment=="Control"],equal_var=False)
ma=start.groupby("treatment").mass.mean(); mr=real.groupby("treatment").mass.mean(); ci=T.confidence_interval()
rs=mes.readings(real,"mass",["treatment"]); rp={k:tt(v) for k,v in rs.items()}
TL=stats.ttest_ind(fish.length_start[fish.treatment=="Exercised"],fish.length_start[fish.treatment=="Control"])
INIT=(f"On the 217 fish, exercised {mr.Exercised:.2f} g (109 fish) and control {mr.Control:.2f} g (108 fish), difference {mr.Exercised-mr.Control:.2f} g (95% CI {ci.low:.2f} to {ci.high:.2f}), t({T.df:.0f}) = {T.statistic:.2f}, {p(T.pvalue)}. "
 f"Outlier readings (b) to (e) give p {', '.join(f'({k}) {rp[k].pvalue:.2f}' for k in 'bcde')}, with residual df {', '.join(f'{rp[k].df:.0f}' for k in 'bcde')}, so none gives the paper's 221 and the values as deposited decide, as an assumption. "
 f"The paper's t(221) = 0.97, p = 0.33 comes back only when the seven summary rows of the Weight column (means, standard deviations and standard errors) are counted as fish: t({TA.df:.0f}) = {TA.statistic:.2f}, {p(TA.pvalue)}, or {W.df:.1f} df with Welch's test. "
 f"Start fork length of the 207 fish with a full record does not differ either ({p(TL.pvalue)}).")
def res_text(i):
    return INIT if i=="initial-mass-no-difference" else sentence(i)[0].upper()+sentence(i)[1:]+". "+COM[i]
cells=[]
rows="\n".join(f"| {i} | {'tested' if i in ORDER else 'blocked: data missing'} |" for i in C)
f0=mes.files()[0]
cells.append(M(f"""# Reproducing Mes et al. (2020) from Figshare 11447811

**Paper.** Mes D, Palstra AP, Henkel CV, Mayer I, Vindas MA (2020). Swimming exercise enhances brain plasticity in fish. *Royal Society Open Science* 7, 191640. [doi:10.1098/rsos.191640](https://doi.org/10.1098/rsos.191640). The claims file was written from the version of record in Europe PMC (PMC7029906) and its supplement 1.

**Dataset.** [Figshare 11447811, version 2](https://doi.org/10.6084/m9.figshare.11447811.v2), one workbook, `{f0['name']}` (MD5 {f0['computed_md5']}). The paper cites no version, so the most recent published one is pinned. Version 1 holds the same file with the same MD5 (shown in the data check), so every result here holds for both.

**What it holds.** Body measurements of the fish at the start and at sampling, and relative expression of syt, bdnf, pcna and neurod in three telencephalic regions of 40 fish. The RNA-seq reads, counts and gene annotation are not in it.

**Outside inputs.** None. No random numbers are drawn anywhere in this notebook.

**How a claim is decided.** The claims file names five outlier readings, (a) the values as deposited and (b) to (e) with outliers removed in four ways, and lets the one that gives the paper's residual degrees of freedom decide. Every reading is printed. Groups are named C3, C8, E3 and E8: control and exercised, three and eight weeks.

| Claim | Status |
|---|---|
{rows}"""))
cells.append(cell('''
    import pandas as pd
    from scipy import stats

    import mes

    pd.set_option("display.width", 160)
    pd.set_option("display.max_columns", 30)
    values, formulas = mes.workbook(), mes.workbook(formulas=True)
    start, fish, expr = mes.start_masses(values, formulas), mes.fish_table(values), mes.expression_table(values)
    growth = {y: mes.analyse(fish, y, True, [203]) for y in ("mass_end", "sgr_deposited")}
'''))
cells.append(M("## Data check\n\nEach check of the metadata against the values is stated under its output."))
cells.append(cell('''
    for v in ("1", "2"):
        print("version", v, [(f["name"], f["size"], f["computed_md5"]) for f in mes.files(v)])
    for ws in values:
        print("sheet:", ws.title, ws.dimensions, "\\n  columns:", [c.value for c in ws[1]])
    fishes = start[start.formula.isna()]
    print("\\nStart masses (columns A to C):", fishes.groupby("treatment").mass.agg(["count", "mean", "std", "min", "max"]).round(2).to_string(), sep="\\n")
    print("  all:", len(fishes), f"values, {fishes.mass.mean():.2f} +/- {fishes.mass.std():.2f} g; paper 20.8 +/- 3.6 g")
    print("\\nFish with start and end measurements (columns E to N):", len(fish), "; repeated fish numbers or tags:",
          int(fish.fish.duplicated().sum()), int(fish.pit.duplicated().sum()))
    print(fish.groupby(["treatment", "time"])[["length_start", "mass_start", "length_end", "mass_end"]].agg(["count", "min", "max"]).to_string())
    print(f"  start length {fish.length_start.mean():.1f} +/- {fish.length_start.std():.1f} mm; paper 123 +/- 5 mm")
    print("  condition factor (100 g / cm^3), start and end:",
          (1e5 * fish.mass_start / fish.length_start**3).agg(["min", "max"]).round(2).tolist(),
          (1e5 * fish.mass_end / fish.length_end**3).agg(["min", "max"]).round(2).tolist())
    measures = [c for c in expr if "_" in c]
    print("\\nExpression: fish per group", expr.groupby(["treatment", "time"]).size().to_dict())
    print("  values per measure (of 10 fish per group) and range:")
    n = expr.groupby(["treatment", "time"])[measures].count().T
    n.columns = [a[0] + b[0] for a, b in n.columns]
    print(n.assign(total=n.sum(axis=1), missing=40 - n.sum(axis=1), min=expr[measures].min(), max=expr[measures].max()).to_string())
''',"sanity"))
mi=f"{fish.length_start.mean():.1f} ± {fish.length_start.std():.1f}"
cells.append(M(f"""- Both versions hold the same file.
- Units are not stated in the workbook. The start masses average 20.84 ± 3.59 g and the start lengths {mi} mm, against 20.8 ± 3.6 g and 123 ± 5 mm in the paper, so masses are in grams and lengths in millimetres. Condition factors near 1.1 agree.
- The 207 fish with end measurements are the number the paper's 203 residual degrees of freedom imply. Each fish has one end measurement, at three or at eight weeks, and no fish number or tag repeats. The "repeated-measures ANOVA" of the Figure 1 legend therefore cannot be run on time: the groups hold different fish.
- The expression sheet has the 10 fish per group of the Methods, with 5 to 14 values missing per measure. The Methods drop samples with high Cq or replicate spread; the sheet does not say why each value is missing.
- The labels vary (`Control ` with a trailing space, `Exercise` and `Exercised`, one lower-case sex) and are made uniform on loading.

The next cells show the problems found in the data."""))
cells.append(cell('''
    # SGR is (ln final - ln initial mass) / (100/21) for every fish, the eight-week ones included
    f = formulas["Morphometric data"]
    print("first three-week fish, row 2: ", f["I2"].value, f["N2"].value)
    print("first eight-week fish, row 58:", f["I58"].value, f["N58"].value)
    print("divisors used in the column:", {f.cell(i, 14).value.split(")/")[1] for i in range(2, 209)})
    print("deposited / (100 x log gain / days), by time:")
    print((fish.sgr_deposited / fish.sgr_definition).groupby(fish.time).agg(["min", "max"]).round(4).to_string())
    print("mean by group, deposited and by the paper's definition (% per day):")
    print(fish.groupby(["treatment", "time"])[["sgr_deposited", "sgr_definition"]].mean().round(4).to_string())
''',"finding-sgr-days"))
cells.append(cell('''
    # Rows of the Weight column that are summary formulas, labelled with a treatment like the fish
    print(start[start.formula.notna()].to_string(index=False))
    for name, d in (("fish only", start[start.formula.isna()]), ("all rows", start)):
        e, c = (d.mass[d.treatment == t] for t in ("Exercised", "Control"))
        s, w = stats.ttest_ind(e, c), stats.ttest_ind(e, c, equal_var=False)
        print(f"{name}: n = {len(e)} and {len(c)}, means {e.mean():.2f} and {c.mean():.2f} g; Student t({s.df:.0f}) = "
              f"{s.statistic:.3f}, p = {s.pvalue:.3f}; Welch t({w.df:.1f}) = {w.statistic:.3f}, p = {w.pvalue:.3f}")
    print("paper: t(221) = 0.97, p = 0.33")
''',"finding-summary-rows"))
cells.append(cell('''
    # Columns named "dCp" hold expression relative to s20, not differences of Cp (where higher means less)
    print([c.value for c in values["Gene expression data"][1]][7:11])
    print("range over all measures:", expr[measures].min().min(), "to", expr[measures].max().max())
    paper = {"syt_Dl": "control 3 weeks highest", "syt_Vv": "exercised higher", "bdnf_Vv": "exercised higher",
             "pcna_Dl": "exercised higher", "neurod_Dm": "3 weeks higher"}
    for m, says in paper.items():
        print(f"{m}: paper, {says}; means", {k: round(v, 3) for k, v in mes.group_means(mes.relative(expr, m), m).items()})
''',"finding-delta-cp-labels"))
cells.append(cell('''
    # The two sheets share no fish identifier: Sample ID is not Fish
    by_id = expr.merge(fish, left_on="sample", right_on="fish", suffixes=("", "_f"))
    print("Sample IDs that are also a Fish number:", len(by_id), "; of these, other treatment:",
          int((by_id.treatment != by_id.treatment_f).sum()), ", other time:", int((by_id.time != by_id.time_f).sum()),
          ", same end mass:", int((by_id.mass == by_id.mass_end).sum()))
    j = expr.merge(fish, left_on=["time", "treatment", "length", "mass"],
                   right_on=["time", "treatment", "length_end", "mass_end"], how="left", suffixes=("", "_f"))
    print("matched by time, treatment, end length and end mass:", j[j.fish.notna()]["sample"].nunique(), "of 40;",
          "more than one candidate:", int((j.groupby("sample").fish.count() > 1).sum()))
    s = expr[~expr["sample"].isin(j[j.fish.notna()]["sample"])][["sample", "time", "treatment", "sex", "length", "mass"]]
    print("unmatched:\\n" + s.to_string(index=False))
    print("the fish with that mass:\\n" + fish[fish.mass_end.isin(s.mass) & (fish.time == "3 weeks") & (fish.treatment == "Control")][
        ["fish", "sex", "length_end", "mass_end"]].to_string(index=False))
''',"finding-sample-ids"))
cells.append(cell('''
    # Start masses have no fish number, and ten of them belong to no fish with an end measurement
    from collections import Counter
    for t in ("Exercised", "Control"):
        a = Counter(start[start.formula.isna() & (start.treatment == t)].mass)
        b = Counter(fish[fish.treatment == t].mass_start)
        print(f"{t}: {sum(a.values())} start masses, {sum(b.values())} fish with a full record; start masses left over:",
              sorted((a - b).elements()), "; missing from the start list:", list((b - a).elements()))
    print("paper: 110 fish per tank")
''',"finding-start-fish"))
cells.append(cell('''
    # What the item holds, against the paper's RNA-seq
    print([f["name"] for f in mes.files()], "sheets:", values.sheetnames)
    print("columns that name a gene:", [c.value for ws in values for c in ws[1] if c.value and "Cp" in str(c.value)])
''',"finding-no-rnaseq"))
def quote(i): return "> "+" ".join(C[i]["quote"].split())
def sec(i): return M(f"## {i}\n\n{' '.join(C[i]['statement'].split())}\n\n{quote(i)}\n\n({' '.join(C[i]['source'].split())})")
i="initial-mass-no-difference"
cells+= [sec(i),cell('''
    fishes = start[start.formula.isna()]
    def t_line(name, d, y="mass"):
        e, c = (d[y][d.treatment == t] for t in ("Exercised", "Control"))
        r = stats.ttest_ind(e, c)
        lo, hi = r.confidence_interval()
        print(f"{name:34s} n = {len(e)} and {len(c)}; {e.mean():.2f} and {c.mean():.2f}, difference {e.mean() - c.mean():.3f} "
              f"(95% CI {lo:.3f} to {hi:.3f}); t({r.df:.0f}) = {r.statistic:.3f}, p = {r.pvalue:.4f}")
        return r
    print("paper: t(221) = 0.97, p = 0.33. Mass in g:")
    sets = mes.readings(fishes, "mass", ["treatment"])
    out = {k: t_line(f"({k}) {mes.READINGS[k]}", d) for k, d in sets.items()}
    print("reading with 221 residual df:", [k for k, r in out.items() if round(r.df) == 221] or "none, so (a) decides")
    print("Variants:")
    for k, d in mes.readings(start, "mass", ["treatment"]).items():
        t_line(f"  with the 7 summary rows, ({k})", d)
    e, c = (start.mass[start.treatment == t] for t in ("Exercised", "Control"))
    w = stats.ttest_ind(e, c, equal_var=False)
    print(f"  with the 7 summary rows, Welch       t({w.df:.1f}) = {w.statistic:.3f}, p = {w.pvalue:.4f}")
    t_line("  start fork length, mm, 207 fish", fish, "length_start")
    print("p >= 0.05 in the deciding reading:", out["a"].pvalue >= 0.05)
''',"claim:"+i),M(f"**Result: reproduced.** {INIT}")]
for i,(y,terms,pairs) in S.items():
    cells.append(sec(i)); g=y in("mass_end","sgr_deposited"); a=AN[y]
    src=f'y = "{y}"\n'
    src+= "an = growth[y]\n" if g else f"an = mes.analyse(mes.relative(expr, y), y, interaction={a['interaction']}, paper_df={a['paper_df']})\n"
    src+=f"mes.show(an, {list(terms)}, {json.dumps(terms)}"+(f", pairs={json.dumps(pairs)}" if pairs else "")+")\nq, eff = mes.deciding(an)\n"+CHK[i]
    if y=="sgr_deposited": src+='\n\nprint("\\nVariant: SGR by the paper\'s definition, 21 and 56 days")\nmes.show_definition(fish)'
    if i=="syt-dl-control-three-weeks-highest": src+='\nprint("three-week controls, deposited units:", sorted(expr[(expr.treatment == "Control") & (expr.time == "3 weeks")].syt_Dl.dropna().round(3)))'
    if i.startswith("bdnf-vv"): src+='\nprint("values in the sheet:", int(expr[y].notna().sum()))'
    cells.append(cell(src,"claim:"+i)); cells.append(M(f"**Result: reproduced.** {res_text(i)}"))
TAB="\n".join(f"| {i} | {'reproduced'+(' (rests on an assumption)' if i in ASSUMED else '') if i in ORDER else 'blocked: data missing'} |" for i in C)
SUMMARY=f"""## Summary

| Claim | Outcome |
|---|---|
{TAB}

All {len(ORDER)} claims that the workbook can test are reproduced, and {len(BL)} are blocked because the RNA-seq data are not deposited. For every ANOVA claim the values as deposited return the F the paper prints, to within 0.01.

**What "reproduced" does not say here.**

- The four SGR claims are reproduced on the deposited SGR column, which uses 21 days for the eight-week fish too. With SGR as the paper defines it, the time effect is gone (F = {D['time'][0]:.2f}, {p(D['time'][1])}), the treatment effect stays ({p(D['treatment'][1])}), and the difference between treatments is significant at three weeks ({p(DT['C3-E3'])}) and not at eight ({p(DT['C8-E8'])}).
- Exercise had one tank per treatment, so no test here separates exercise from tank.
- The higher bdnf in the Vv, the higher syt in the Vv, the fall of neurod in the Dm and the syt result in the Dl each lose significance, in whole or in part, under at least one of the outlier readings (b) to (e).

**How the analysis differs from the paper's.** The type of sums of squares is assumed to be III, which returns the paper's F values. Outliers are taken as already removed, as the deposited values return the paper's residual df in all measures but bdnf in the Vv. The start-mass test leaves out the seven summary rows that the paper's own figures include.

**What was found about the dataset.** The SGR column is wrong for eight-week fish; summary rows sit among the start masses; columns named ∆Cp hold relative expression; the two sheets share no fish identifier; ten start masses belong to no fish with an end record; and there is no RNA-seq data."""
cells.append(M(SUMMARY))
nb=new_notebook(cells=cells,metadata={"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"}})
for n,c in enumerate(nb.cells): c["id"]=f"c{n:03d}"
nbformat.write(nb,"entries/mes-2020/"+NB)
# README
lab=lambda i:" ".join(C[i]["statement"].split()).rstrip(".")
README=f"""# Mes et al. (2020) from Figshare 11447811

Tests the findings of [Mes et al. (2020)](https://doi.org/10.1098/rsos.191640) on
[Figshare 11447811, version 2](https://doi.org/10.6084/m9.figshare.11447811.v2), the workbook of body
measurements and qPCR values of exercised and control Atlantic salmon.

| Claim | Outcome |
|---|---|
"""+"\n".join(f"| {lab(i)} | {'Reproduced' if i in ORDER else 'Blocked: data missing'} |" for i in C)+f"""

Read the four growth rate (SGR) results with care. They are reproduced on the deposited SGR column,
which uses 21 days for the eight-week fish as well as the three-week ones. With SGR as the paper
defines it, growth rate does not change over time, and the treatments differ at three weeks and not
at eight. The notebook shows both.

Checks made: both versions of the item hold the same file; masses and lengths agree with the paper's
start values in grams and millimetres; 207 fish have end measurements, as the paper's degrees of freedom
imply; no fish number or tag repeats; each expression group has 10 fish.

The attempt record, with the reasons, the assumptions and the differences from the paper's method, is
[`attempts/mes-2020-01.yaml`](../../attempts/mes-2020-01.yaml).

- `reproduce_mes_2020.ipynb`: the analysis. It takes under a minute.
- `mes.py`: loading the workbook, the outlier readings, the ANOVAs and the Tukey-Kramer comparisons.
"""
open("entries/mes-2020/README.md","w").write(README)
# record
DEV_A="Outliers are taken as already removed (reading a): the values as deposited give the residual df the paper prints. The paper's chi-squared outlier test (Methods, Statistical analyses) is not described well enough to repeat; four forms of it are shown."
DEV_T="The paper does not name the type of sums of squares. Type III with sum-to-zero contrasts is used, as the claims file says, and types II or sequential are shown."
DEV_S="SGR is the deposited column, as the criterion says, not the paper's definition (Methods, Swimming exercise regime: t is the experimental time in days). The definition, with 21 and 56 days, is shown as a variant."
outs=[]
for i in C:
    if i in BL:
        n=("The item holds one workbook with body measurements and qPCR values. The RNA-seq reads, gene counts and RPKM values are not in it, and the paper names no archive for them. Searches of NCBI GEO, SRA and BioProject, of ENA study titles and of ArrayExpress for Atlantic salmon with swimming, exercise or telencephalon on 2026-12-26 found no deposit of this study, and PubMed links none. "
           "The authors' other item, figshare 11447808, holds supplement 1, whose tables list the significant genes and GO categories: those are the results to be tested, not data to test them on.")
        if i.startswith("go-"): n+=" The GO tests start from the differentially expressed genes, so this claim is blocked with rnaseq-1772-genes-differ."
        if i.startswith("heatmap"): n+=" The heat map needs RPKM per sample, which no table gives."
        outs.append({"claim":i,"outcome":"blocked","blocked_by":"data_missing","notes":n}); continue
    o={"claim":i,"outcome":"reproduced","notebook":NB,"output":"claim:"+i}
    if i in ASSUMED: o["assumed"]=True
    if i=="initial-mass-no-difference":
        o["notes"]=INIT+" Question for the authors: were the summary rows part of the reported test?"
        dv=["No outlier reading gives the paper's 221 residual df, so the values as deposited are assumed to be already cleaned, as the criterion says. All readings give the same outcome.",
            "The seven cells of the Weight column that hold means, standard deviations and standard errors are left out, as they are not fish. The paper's t and p are returned only with them in."]
    else:
        y=S[i][0]; o["notes"]=res_text(i)+" Other readings: "+others(i)+"."
        dv=[DEV_A] if not i.startswith("bdnf-vv") else ["The paper prints 32 residual df and no outlier reading gives it (the values as deposited give 30). The values as deposited are assumed to be the ones the paper used, as the criterion says and as they return the paper's F."]
        nm="three-weeks" in i and "no-difference" in i
        if not nm:
            if i in("body-mass-no-treatment-main-effect","syt-dl-no-time-effect"): dv.append("Assumed: type III sums of squares with sum-to-zero contrasts decide, because the paper does not name the type and type III returns its F. "+("Type II would give not reproduced." if i.startswith("body") else "Type II gives the same outcome."))
            else: dv.append(DEV_T)
        if i=="pcna-vv-no-effects": dv.append("Assumed: of the two residual df the paper prints for one model, 26 is the right one. The deposited values give 26, and no reading gives 23.")
        if i=="neurod-vv-no-effects": dv.append("Assumed: of the two residual df the paper prints for one model, 28 is the right one. The deposited values give 28, and no reading gives 32.")
        if i.startswith("sgr"): dv.append(DEV_S); o["notes"]+=" Question for the authors: was SGR meant to use 21 days for the fish sampled at eight weeks?"
        if i.startswith("body-mass-no-treat"): o["notes"]+=" Question for the authors: which type of sums of squares was used?"
        if i=="pcna-dl-higher-at-both-times": dv.append("The paper reports no test at each time. The criterion's reading (i), the overall effect with the exercised mean higher at both times, decides; under reading (ii), a significant difference at each time, the claim would not hold.")
    o["deviations"]=dv; outs.append(o)
def fd(kind,st,sev,tag=None,**k):
    d={"kind":kind,"statement":st,"severity":sev,"versions":["1","2"],**k}
    if tag: d.update(notebook=NB,output=tag)
    return d
FND=[
 fd("metadata_error",f"The SGR column of the sheet Morphometric data is not the specific growth rate the paper defines. Every row, the 151 eight-week fish included, holds (ln final mass - ln initial mass) / (100/21), where the definition is the log gain times 100 over the time in days. The values are therefore the log mass gain times 0.21, with no account of the time elapsed: they are 0.0441 of the defined rate for three-week fish and 0.1176 of it for eight-week fish. Comparisons between the two times are wrong (time effect F = 334.4 as deposited, F = {D['time'][0]:.2f} with 21 and 56 days). The rate can be recomputed from the mass columns.","major","finding-sgr-days"),
 fd("format_error","The Weight column of the start masses (columns A to C of Morphometric data) holds seven summary formulas among the fish, in rows 111 to 113 and 222 to 225: means, standard deviations and standard errors, labelled Exercised or Control at time 0 like the fish. A program that reads the column takes them as fish of 0.33 to 21.1 g. They change the group means from 21.13 and 20.56 g to 20.79 and 20.22 g.","major","finding-summary-rows"),
 fd("metadata_error","The twelve expression columns are named ∆Cp (synap ∆Cp Dl and so on) but hold expression relative to s20, where a higher value means more transcript. All values are positive (0.0006 to 6.4), and the group means go in the direction the paper reports for all five of its directional results. Read as Cp differences, where a higher value means less transcript, every effect would be reversed. No description of the columns is given.","major","finding-delta-cp-labels"),
 fd("data_missing","The RNA-seq data are not deposited: no reads, gene counts or RPKM values, here or in any archive found, although the paper says all relevant data are in the paper or its supplement. Nine claims cannot be tested, among them the 1772 differentially expressed genes and the GO results.","major","finding-no-rnaseq"),
 fd("identifier_missing","The two sheets share no fish identifier. Sample ID in Gene expression data is not Fish in Morphometric data, although 35 of the 40 sample numbers are also fish numbers; joined on them, no pair has the same mass and 21 have the other treatment. Fish can be matched by time, treatment, length and mass for 39 of 40 samples, four of them with two candidates. Sample 24 (130 mm, 27.8 g) has no match; the fish of that mass and group, number 52, is 139 mm, so one of the two lengths is probably wrong.","minor","finding-sample-ids"),
 fd("data_missing","The start masses carry no fish number, and ten of the 217 (3 exercised, 7 control) match no fish with an end measurement. The item does not say what became of those fish. The paper states 110 fish per tank; the sheet has 109 and 108.","minor","finding-start-fish"),
 {"kind":"paper_inconsistency","statement":f"The paper's start-mass test, t(221) = 0.97, p = 0.33, matches a test that counts the seven summary rows of the workbook as fish (t = 0.970, p = 0.333, with 222 df by Student's test and 221.1 by Welch's). The 217 fish give t(215) = {T.statistic:.2f}, {p(T.pvalue)}. The conclusion, no difference, does not change. The df suggests Welch's test, where the Methods name Student's.","notebook":NB,"output":"claim:initial-mass-no-difference"},
 {"kind":"paper_inconsistency","statement":f"The paper's SGR statistics (F = 8.16, 334 and 0.29; p = 0.007 and 0.53) come from the deposited column that uses 21 days for all fish, which disagrees with the paper's own definition of SGR by the experimental time in days. By the definition, with 21 and 56 days, there is no time effect ({p(D['time'][1])}), the treatment effect remains ({p(D['treatment'][1])}), and the treatments differ at three weeks ({p(DT['C3-E3'])}) and not significantly at eight ({p(DT['C8-E8'])}). Question for the authors: was the eight-week SGR meant to be divided by 56 days, and what were the exact sampling days?","notebook":NB,"output":"claim:sgr-time-effect"},
 {"kind":"paper_inconsistency","statement":"Several printed statistics do not follow from the deposited values or from each other, although the F values do: residual df of 32 for bdnf in the Vv (the values give 30), 23 for the treatment effect of pcna in the Vv (26), 32 for the treatment effect of neurod in the Vv (28); p = 0.001 for the syt interaction in the Dl (0.0096) and p = 0.12 for the treatment effect on neurod in the Dl (0.106). No conclusion at 0.05 changes. The Figure 1 legend names a repeated-measures ANOVA, but each fish was measured at one of the two times."},
 {"kind":"methods_unavailable","statement":f"The type of sums of squares is not stated, and it decides whether exercise has a main effect on body mass: type III gives the paper's F = 2.54, p = 0.11, and type II gives F = {AN['mass_end']['res']['a'][2][1]['treatment'][0]:.2f}, {p(AN['mass_end']['res']['a'][2][1]['treatment'][1])}. Question for the authors: was type III used?","notebook":NB,"output":"claim:body-mass-no-treatment-main-effect"},
 {"kind":"methods_unavailable","statement":"The chi-squared outlier test is named without its statistic, the set of values tested or whether it is repeated. The deposited values return the paper's F values, so any outliers seem to have been removed before deposit, which the item does not say. Applied to the deposited values, some forms of the test change the result for bdnf and syt in the Vv, neurod in all three regions, syt in the Dl and the SGR interaction. Question for the authors: how was the test applied, which values were removed, and is each missing expression value an outlier or a failed qPCR sample?"},
]
class Dm(yaml.SafeDumper):
    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,False)
rec={"schema_version":3,"id":"mes-2020-01","datasets":[{"archive":"figshare","id":"11447811","version":"2","doi":"10.6084/m9.figshare.11447811.v2","relation":"primary"}],
"paper":"doi:10.1098/rsos.191640","date":"2026-12-26","entry":"mes-2020",
"provenance":{"kind":"agent","accountable":{"name":"CatalystNeuro"},"agent":{"harness":"Claude Code","model":"claude-opus-5-6","protocol":"pilot-20"},"runner":{"platform":"GitHub Actions","url":"https://github.com/encorescience/encore-registry/actions/runs/51893303442"}},
"outcomes":outs,"findings":FND}
t=yaml.dump(rec,Dumper=Dm,sort_keys=False,allow_unicode=True,width=100).replace("date: '2026-12-26'","date: 2026-12-26")
open("attempts/mes-2020-01.yaml","w").write(t)
import re
for fn in("attempts/mes-2020-01.yaml","entries/mes-2020/README.md","entries/mes-2020/"+NB,"entries/mes-2020/mes.py"):
    s=open(fn).read(); print(fn,"emdash" if "—" in s else "ok", re.findall(r"\brather\b",s))
print(len(ORDER),len(BL),INIT); print({k:v for k,v in COM.items() if k.startswith("sgr") or "main" in k})
E
$TMPDIR/v/bin/python $TMPDIR/build.py && python tools/entry.py lock entries/mes-2020 && python tools/entry.py all entries/mes-2020; date -u
```

```
attempts/mes-2020-01.yaml ok []
entries/mes-2020/README.md ok []
entries/mes-2020/reproduce_mes_2020.ipynb ok []
entries/mes-2020/mes.py ok []
27 9 On the 217 fish, exercised 21.13 g (109 fish) and control 20.56 g (108 fish), difference 0.57 g (95% CI -0.39 to 1.53), t(215) = 1.17, p = 0.244. Outlier readings (b) to (e) give p (b) 0.24, (c) 0.76, (d) 0.33, (e) 0.76, with residual df 213, 181, 214, 181, so none gives the paper's 221 and the values as deposited decide, as an assumption. The paper's t(221) = 0.97, p = 0.33 comes back only when the seven summary rows of the Weight column (means, standard deviations and standard errors) are counted as fish: t(222) = 0.97, p = 0.333, or 221.1 df with Welch's test. Start fork length of the 207 fish with a full record does not differ either (p = 0.504).
{'body-mass-no-treatment-main-effect': "The outcome rests on the type of sums of squares: type III reproduces the paper's F, and type II gives a significant treatment effect (F = 8.48, p = 0.0040). With an interaction present, the main effect says little by itself.", 'sgr-higher-with-exercise': "By the paper's definition of SGR, with 21 and 56 days, the treatment effect remains (p < 0.001), but the eight-week difference is no longer significant (Tukey-Kramer p = 0.068), which would be partially reproduced. The deposited column is not SGR by that definition: it divides by 100/21 for every fish, so it is the log mass gain times 0.21 whatever the number of days.", 'sgr-no-difference-three-weeks': "By the paper's definition of SGR, with 21 and 56 days, exercised fish are higher at three weeks (Tukey-Kramer p = 0.034; means 0.764 and 0.614 % per day), which would be not reproduced. That p lies close to 0.05 and passes it for some sampling days within two days of 21 and 56. The deposited column is not SGR by that definition: it divides by 100/21 for every fish, so it is the log mass gain times 0.21 whatever the number of days.", 'sgr-time-effect': "By the paper's definition of SGR
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/For every ANOVA claim the values as deposited return the F the paper prints, to within 0.01\./For every ANOVA claim the values as deposited return the F the paper prints, apart from rounding in the last digit./' $TMPDIR/build.py; $TMPDIR/v/bin/python - <<'E'
import nbformat
nb=nbformat.read("executed/mes-2020/reproduce_mes_2020.ipynb",4)
for c in nb.cells:
    t=(c.metadata.get("tags") or [""])[0]
    if t.startswith(("finding","sanity")) or t in("claim:initial-mass-no-difference","claim:sgr-time-effect","claim:syt-dl-control-three-weeks-highest","claim:body-mass-no-difference-three-weeks","claim:bdnf-vv-higher-with-exercise","claim:pcna-dl-higher-at-both-times"):
        print("=====",t); print("".join(o.get("text","") for o in c.outputs))
    elif t: print("==",t,"|"," ".join("".join(o.get("text","") for o in c.outputs).split("\n")[-4:])[-230:])
E
```

```
===== sanity
version 1 [('rsos191640_si_002.xlsx', 38178, 'd45bbf31ed891b23d28bdd31a181a23a')]
version 2 [('rsos191640_si_002.xlsx', 38178, 'd45bbf31ed891b23d28bdd31a181a23a')]
sheet: Morphometric data A1:O225 
  columns: ['Treatment', 'Weight', 'Timepoint ', None, 'Fish', 'PIT', 'Treatment', 'sex', 'Time ', 'Length start', 'Weight start', 'Length end', 'Weight end', 'SGR', None]
sheet: Gene expression data A1:S41 
  columns: ['Assay #', 'Sample ID', 'Timepoint', 'Treatment', 'Sex', 'Length', 'Weight', 'synap ∆Cp Dl', 'bdnf ∆Cp Dl', 'pcna ∆Cp Dl', 'neurod ∆Cp Dl', 'synap ∆Cp Dm', 'bdnf ∆Cp Dm', 'pcna ∆Cp Dm', 'neurod ∆Cp Dm', 'synap ∆Cp Vv', 'bdnf ∆Cp Vv', 'pcna ∆Cp Vv', 'neurod ∆Cp Vv']

Start masses (columns A to C):
           count   mean   std   min   max
treatment                                
Control      108  20.56  3.45  14.2  29.9
Exercised    109  21.13  3.73  14.5  32.1
  all: 217 values, 20.84 +/- 3.59 g; paper 20.8 +/- 3.6 g

Fish with start and end measurements (columns E to N): 207 ; repeated fish numbers or tags: 0 0
                  length_start           mass_start             length_end           mass_end            
                         count  min  max      count   min   max      count  min  max    count   min   max
treatment time                                                                                           
Control   3 weeks           28  111  140         28  14.9  29.9         28  116  142       28  15.6  32.6
[... 328 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/fix.py <<'E'
import os
f=os.environ["TMPDIR"]+"/build.py"; s=open(f).read()
def r(a,b,n=1):
    global s
    assert s.count(a)>=1,a; s=s.replace(a,b)
r('''SG+f"there is no time effect (F = {D['time'][0]:.2f}, {p(D['time'][1])}; means between {min(DM.values()):.3f} and {max(DM.values()):.3f} % per day), which would be not reproduced. The outcome confirms''',
'''SG+f"there is no time effect (F = {D['time'][0]:.2f}, {p(D['time'][1])}; means between {min(DM.values()):.3f} and {max(DM.values()):.3f} % per day), which would be not reproduced. That p depends on the exact sampling days, which the paper gives only in weeks: it runs from {G['time'].min():.2g} to {G['time'].max():.2g} for days within two of 21 and 56. The large rise of the deposited values, 2.9 times in controls and 2.6 times in exercised fish, comes from the missing days. The outcome confirms''')
r('''does not show that growth rate changed over time."''','''does not show that growth rate changed over time."''')
r('''(Tukey-Kramer {p(DT['C8-E8'])}), which would be partially reproduced."''','''(Tukey-Kramer {p(DT['C8-E8'])}, {G['C8-E8'].min():.2g} to {G['C8-E8'].max():.2g} for sampling days within two of 21 and 56), which would be partially reproduced."''')
r('''That p lies close to 0.05 and passes it for some sampling days within two days of 21 and 56."''','''That p runs from {G['C3-E3'].min():.2g} to {G['C3-E3'].max():.2g} for sampling days within two of 21 and 56, and is above 0.05 under outlier readings (b) to (e)."''')
r('''rest=" The dep''','''import itertools
G=pd.DataFrame([{**{k:v[1] for k,v in mes.anova(z,"z",True,3)[1].items()},**mes.tukey(z,"z")} for z in (fish.assign(z=mes.sgr(fish,a,b)) for a,b in itertools.product(range(19,24),range(54,59)))])
rest=" The dep''')
r('''With SGR as the paper defines it, the time effect is gone (F =''','''With SGR as the paper defines it and 21 and 56 days, the time effect is gone (F =''')
r('''and not at eight ({p(DT['C8-E8'])}).
- Exercise''','''and not at eight ({p(DT['C8-E8'])}). Only the treatment effect is secure: the other three p values cross 0.05 when the sampling days move by up to two days.
- Exercise''')
r('''With SGR as the paper
defines it, growth rate does not change over time, and the treatments differ at three weeks and not
at eight. The notebook shows both.''','''With SGR as the paper
defines it, and 21 and 56 days, exercised fish still grow faster overall, but there is no time effect,
and the treatments differ at three weeks and not at eight. The last three results depend on the exact
sampling days, which the paper does not give. The notebook shows both.''')
r('''F = {D['time'][0]:.2f} with 21 and 56 days). The rate''','''F = {D['time'][0]:.2f} by the definition with 21 and 56 days). The rate''')
r('''at eight ({p(DT['C8-E8'])}). Question''','''at eight ({p(DT['C8-E8'])}). All but the treatment effect cross 0.05 when the sampling days, given only in weeks, move by up to two days. Question''')
r('fd("format_error","The Weight','fd("other","The Weight'); r('"major","finding-summary-rows")','"major","finding-summary-rows",about="data")')
r('{k: round(v, 3) for k','{k: round(float(v), 3) for k')
open(f,"w").write(s)
f="entries/mes-2020/mes.py"; s=open(f).read()
r('        for typ, (df, eff) in by_type.items():\n            label','        for typ, (df, eff) in by_type.items():\n            if not terms:\n                break\n            label')
r('print(f"{y}: residual df the paper prints {','print(f"{y}: residual df {by_type_note}the paper prints {') if 0 else None
open(f,"w").write(s)
E
python3 $TMPDIR/fix.py && $TMPDIR/v/bin/python $TMPDIR/build.py | head -5 && python tools/entry.py all entries/mes-2020 && python tools/entry.py handover entries/mes-2020
$TMPDIR/v/bin/python - <<'E'
import nbformat,yaml
nb=nbformat.read("executed/mes-2020/reproduce_mes_2020.ipynb",4)
for i,c in enumerate(nb.cells):
    if c.cell_type=="markdown" and ("Result:" in c.source or "## Summary" in c.source): print(c.source,"\n")
    if "claim:sgr-no-d" in str(c.metadata): print("".join(o.get("text","") for o in c.outputs)[-1700:])
r=yaml.safe_load(open("attempts/mes-2020-01.yaml")); print(len(r["outcomes"]),[o["claim"] for o in r["outcomes"] if o.get("assumed")]); print(yaml.dump(r["findings"],width=150))
E
git status --short; date -u
```

```
attempts/mes-2020-01.yaml ok []
entries/mes-2020/README.md ok []
entries/mes-2020/reproduce_mes_2020.ipynb ok []
entries/mes-2020/mes.py ok []
27 9 On the 217 fish, exercised 21.13 g (109 fish) and control 20.56 g (108 fish), difference 0.57 g (95% CI -0.39 to 1.53), t(215) = 1.17, p = 0.244. Outlier readings (b) to (e) give p (b) 0.24, (c) 0.76, (d) 0.33, (e) 0.76, with residual df 213, 181, 214, 181, so none gives the paper's 221 and the values as deposited decide, as an assumption. The paper's t(221) = 0.97, p = 0.33 comes back only when the seven summary rows of the Weight column (means, standard deviations and standard errors) are counted as fish: t(222) = 0.97, p = 0.333, or 221.1 df with Welch's test. Start fork length of the 207 fish with a full record does not differ either (p = 0.504).
Installed kernelspec registry-mes-2020 in executed/mes-2020/.venv/share/jupyter/kernels/registry-mes-2020
0 error(s)
pass  reproduce_mes_2020.ipynb  (33 s)
wrote executed/mes-2020/handover
**Result: reproduced.** On the 217 fish, exercised 21.13 g (109 fish) and control 20.56 g (108 fish), difference 0.57 g (95% CI -0.39 to 1.53), t(215) = 1.17, p = 0.244. Outlier readings (b) to (e) give p (b) 0.24, (c) 0.76, (d) 0.33, (e) 0.76, with residual df 213, 181, 214, 181, so none gives the paper's 221 and the values as deposited decide, as an assumption. The paper's t(221) = 0.97, p = 0.33 comes back only when the seven summary rows of the Weight column (means, standard deviations and standard errors) are counted as fish: t(222) = 0.97, p = 0.333, or 221.1 df with Welch's test. Start fork length of the 207 fish with a full record does not differ either (p = 0.504). 

**Result: reproduced.** Time F(1,203) = 68.62, p < 0.001 (paper F = 68.6, p < 0.001); eight minus three weeks 6.24 g (95% CI 4.76 to 7.73); group means control 3 weeks 24.7, control 8 weeks 29.3, exercised 3 weeks 24.2, exercised 8 weeks 32.1. Every outlier reading and both types of sums of squares give the same answe
[... 233 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/fix2.py <<'E'
import os
f=os.environ["TMPDIR"]+"/build.py"; s=open(f).read()
for a,b in [("All but the treatment effect cross 0.05 when","The p values for time and for the two single times cross 0.05 when"),
 ("t is the experimental time in days). The definition,","t is the experimental time in days). The equation line is missing from the text under paper/; the published PDF (https://edepot.wur.nl/517329) prints it as (ln final - ln initial mass) x 100 / t. The definition,"),
 ("residual df in all measures but bdnf in the Vv. The start","residual df in every ANOVA but those of bdnf in the Vv. The start")]:
    assert a in s,a; s=s.replace(a,b)
open(f,"w").write(s)
f="entries/mes-2020/mes.py"; s=open(f).read()
a="""The text under paper/ lacks the equation line; the claims file gives this
  form, and 21 and 56 days for three and eight weeks."""
assert a in s
s=s.replace(a,"""The text under paper/ lacks the equation line; the claims file gives this
  form, as does the published PDF (https://edepot.wur.nl/517329), and the claims file gives 21 and 56
  days for three and eight weeks.""")
open(f,"w").write(s)
E
python3 $TMPDIR/fix2.py && $TMPDIR/v/bin/python $TMPDIR/build.py | head -4 && python tools/entry.py all entries/mes-2020 && python tools/entry.py handover entries/mes-2020; ls executed/mes-2020/handover; git status --short | grep mes; git diff --stat; date -u
```

Result: not kept, because it reads the paper's text.

**Agent**

# Attempt mes-2020-01: report

All 27 claims the deposited workbook can test are reproduced. The other 9 are blocked because the RNA-seq data are not deposited. The entry, record and handover package are written, and `entry.py all` gives 0 errors. The work has not been verified, and nothing is committed.

## 1. Outcomes

† marks an outcome resting on an assumption (`assumed: true`).

| Claim | Outcome | Main result (paper's value) |
|---|---|---|
| initial-mass-no-difference † | reproduced | t(215) = 1.17, p = 0.24 (t(221) = 0.97, p = 0.33) |
| body-mass-time-effect | reproduced | F = 68.6 (68.6) |
| body-mass-no-treatment-main-effect † | reproduced | F = 2.54, p = 0.11 (same); type II gives p = 0.004 |
| body-mass-higher-eight-weeks | reproduced | interaction p = 0.031 (0.03), post hoc p = 0.0021 (0.002) |
| body-mass-no-difference-three-weeks | reproduced | p = 0.99 (0.99) |
| sgr-higher-with-exercise | reproduced, see section 2 | F = 8.16 (8.16), post hoc p = 0.0071 (0.007) |
| sgr-no-difference-three-weeks | reproduced, see section 2 | p = 0.53 (0.53) |
| sgr-time-effect | reproduced, see section 2 | F = 334 (334) |
| sgr-no-interaction | reproduced, see section 2 | p = 0.59 (0.59) |
| syt-dl-control-three-weeks-highest | reproduced | F = 7.70 and 7.81 (7.7, 7.81); post hoc p = 0.004 to 0.025 |
| syt-dl-no-time-effect † | reproduced | p = 0.079 (0.08) |
| syt-dm-no-effects | reproduced | p = 0.34 and 0.74 (same) |
| syt-vv-higher-with-exercise | reproduced | F = 6.06, p = 0.020 (6.06, 0.02) |
| syt-vv-no-time-effect | reproduced | p = 0.61 (0.61) |
| bdnf-dl-no-effects | reproduced | p = 0.74 and 0.43 (same) |
| bdnf-dm-no-effects | reproduced | p = 0.19 and 0.83 (same) |
| bdnf-vv-higher-with-exercise † | reproduced, marginal | F = 4.22, p = 0.049 (4.22, 0.05) |
| bdnf-vv-no-time-effect † | reproduced | p = 0.52 (0.52) |
| pcna-dl-higher-with-exercise | reproduced | F = 5.15, p = 0.032 (5.15, 0.03) |
| pcna-dl-higher-at-both-times | reproduced | overall effect as above, mean higher at both times; neither time significant alone (p = 0.17, 0.63) |
| pcna-dl-no-time-effect | reproduced | p = 0.90 (0.9) |
| pcna-dm-no-effects | reproduced | p = 0.44 and 0.66 (same) |
| pcna-vv-no-effects † | reproduced | p = 0.60 and 0.47 (same) |
| neurod-dm-decreases-over-time | reproduced | F = 4.75, p = 0.037 (4.75, 0.04) |
| neurod-dm-no-treatment-effect | reproduced | p = 0.17 (0.17) |
| neurod-dl-no-effects | reproduced | p = 0.70 and 0.106 (0.7, 0.12) |
| neurod-vv-no-effects † | reproduced | p = 0.15 and 0.16 (same) |
| rnaseq-mds-separates-treatments, rnaseq-1772-genes-differ, rnaseq-plasticity-pathway-genes-up, rnaseq-glutamate-up-gaba-mixed | blocked | data_missing |
| go-categories-overrepresented, go-up-plasticity-proliferation-cognition, go-down-plasticity-proliferation, go-down-apoptosis | blocked | data_missing |
| heatmap-clusters-by-treatment | blocked | data_missing |

## 2. The dataset, assumptions and questions

**Problems in the data** (versions 1 and 2 hold the same file):
- **SGR column (major).** It uses 21 days for every fish, including those sampled at eight weeks, so "reproduced" confirms only the paper's computation.
  - By the paper's own definition, with 21 and 56 days, the time effect disappears (p = 0.69).
  - The treatments then differ at three weeks (p = 0.034) and not at eight (p = 0.068). The overall treatment effect stays.
  - The time, three-week and eight-week p values cross 0.05 if the sampling days move by up to two days.
- **Summary rows (major).** Seven mean, SD and SEM rows sit among the start masses, labelled like fish. The paper's t and p come back only when they are counted as fish.
- **Column names (major).** The columns named ∆Cp hold relative expression. Read literally, every effect would reverse.
- **RNA-seq (major).** No reads or counts are in the item, and searches of GEO, SRA, BioProject, ENA and ArrayExpress found none.
- **Fish identifiers (minor).** The two sheets share no fish identifier.
- **Start masses (minor).** Ten start masses match no fish with an end record.

**Problems in the paper:** besides the start-mass test and SGR, several printed df and two p-values do not match the data. No conclusion at 0.05 changes.

**Assumptions:**
- Type III sums of squares decide.
- The deposited values decide where no outlier reading gives the paper's df (start mass, and bdnf in the Vv).
- The correct df are 26 for pcna and 28 for neurod in the Vv.

**Outlier sensitivity:** the syt result in the Dl, syt and bdnf in the Vv, and the neurod decrease in the Dm each lose significance, wholly or in part, under at least one other outlier reading.

**Questions for the paper's authors:**
1. Was the eight-week SGR meant to use 56 days, and what were the exact sampling days?
2. Were the summary rows part of the start-mass test?
3. Was type III used?
4. How was the outlier test applied, and why is each expression value missing?

**Questions to a reader:** none.

**Another item by the same authors:** figshare 11447808 holds supplement 1 (tables of significant genes and GO categories). I did not use it, because those tables are the results under test. You may want to list the paper on it.

## 3. Points in the protocol

1. **Deposited column that contradicts its definition.** The criterion says to use SGR "as deposited", and the protocol does not cover a column that is wrong. I kept the criterion and showed the corrected version in the notes, summary and README.
2. **When to set `assumed`.** It is unclear whether to set it when every reading agrees. I set it wherever the criterion itself calls the deciding choice an assumption.
3. **Severity of the SGR error.** It fits both "critical" (wrong values) and "major" (a scale that differs within a series). I chose major, because the formula is visible in the cells.
4. **No finding kind for summary rows mixed into data.** I used `other`, about the data.
5. **Paper text missing its SGR equation.** I confirmed the equation in the published PDF at edepot.wur.nl and cited it. The protocol does not say whether an author may fetch the paper elsewhere.
6. **Supplementary items holding only results.** The protocol says to use other deposits by the authors, but not what to do when they hold only the results being tested. I left it out and reported it.
7. **Example entry uses an older format.** `fouke-2025` follows pilot-5 and lacks `severity`, `assumed` and finding tags. I followed the schema.

## 4. Runtime and failures

The notebook runs in 33 s from a clean environment, and the work ended at 04:22 UTC. No entry run failed. One exploratory script crashed on a group left with a single fish, and the helper now handles that case. Some NCBI searches hit a rate limit, and I ran a broader search in their place. The notebook has no figures; every result is printed as numbers.

## End of run

33 turns, 13 minutes, $3.57 at API prices, result: success.
