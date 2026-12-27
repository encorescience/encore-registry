# banjac-2025 · author-revise-1 · run 52125100639

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; git status --short; ls -R entries/banjac-2025 transcripts/banjac-2025 paper | head -80; cat transcripts/banjac-2025/verifier-1-report.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
Sun Dec 27 14:52:54 UTC 2026
 M tools/build_site.py
 M tools/site_assets/list.js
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
entries/banjac-2025:
README.md
banjac.py
entry.yaml
reproduce_banjac_2025.ipynb
requirements.in
[... 113 more lines not kept]
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/22ee33fc-9cda-4bca-a757-03ec44487854/tool-results/bloag99xc.txt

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

**Agent calls Bash**

```bash
sed -n 40,420p docs/protocol.md
```

```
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
are enough to know which paper and which experiments it is meant to hold. A
data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
documentation) is a longer description, to be read for that alone; it is not
the paper, and no claim comes from it.

### 2. Read the paper's code
[... 361 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 420,900p docs/protocol.md
```

```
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
  over it, or read the slices needed), not whole into memory; hold one large
  file's contents at a time; and run in parallel only as many as fit. A run
  that exhausts the memory ends the whole job, with nothing saved: on
[... 380 more lines not kept]
```

**Agent calls Bash**

```bash
ls attempts* questions claims 2>/dev/null | head -50; git ls-files | grep -i banjac; cat transcripts/banjac-2025/author-report.md; wc entries/banjac-2025/* ; cat entries/banjac-2025/entry.yaml entries/banjac-2025/README.md entries/banjac-2025/banjac.py
```

```
attempts:
adams-2017-01.yaml
agarwal-2018-01.yaml
aimon-2019-01.yaml
alasfour-2024-01.yaml
ali-2023-01.yaml
allen-2026-01.yaml
alonso-2020-01.yaml
alvarez-estevez-2022-01.yaml
amjad-2025-01.yaml
amjad-2025-02.yaml
ammann-2025-01.yaml
anderson-2025-01.yaml
andreassen-2022-01.yaml
andrews-2024-01.yaml
arbabi-2023-01.yaml
arbabi-2023-02.yaml
armstrong-2026-01.yaml
arsenault-2019-01.yaml
asari-2009-01.yaml
[... 461 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/banjac-2025-01.yaml
```

```
<persisted-output>
Output too large (29.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/22ee33fc-9cda-4bca-a757-03ec44487854/tool-results/bx9czkw5h.txt

Preview (first 2KB):
schema_version: 3
id: banjac-2025-01
datasets:
- archive: zenodo
  id: '24302716'
  version: '24302716'
  doi: 10.5281/zenodo.24302716
  relation: primary
paper: doi:10.1038/s41598-025-27298-x
date: 2026-12-27
entry: banjac-2025
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
ls executed/banjac-2025 2>/dev/null; python - <<'E'
import json,os
p='executed/banjac-2025/reproduce_banjac_2025.ipynb'
p=p if os.path.exists(p) else 'entries/banjac-2025/reproduce_banjac_2025.ipynb'
print(p)
n=json.load(open(p))
o=open(os.environ['TMPDIR']+'/nb.txt','w')
for i,c in enumerate(n['cells']):
    o.write(f"\n##### {i} {c['cell_type']} {c.get('id')} {c['metadata'].get('tags','')}\n{''.join(c['source'])}\n")
    for u in c.get('outputs',[]):
        t=u.get('text') or u.get('data',{}).get('text/plain') or u.get('traceback','')
        o.write('--- out\n'+''.join(t)+'\n')
E
wc $TMPDIR/nb.txt; head -c 29000 $TMPDIR/nb.txt
```

```
reproduce_banjac_2025.ipynb
result.json
executed/banjac-2025/reproduce_banjac_2025.ipynb
 1923 12474 94078 /tmp/claude-1001/nb.txt

##### 0 markdown cell-000 
# Reproducing Banjac et al. (2025) from ZENODO:24302716

**Paper.** Banjac A, Elersič K, Živin M, Zorović M (2025). Differential effects of amphetamine on
ultrasonic vocalizations and locomotor activity in a rat model of endogenous depression.
*Scientific Reports*. [doi:10.1038/s41598-025-27298-x](https://doi.org/10.1038/s41598-025-27298-x).
The claims file was written from the open access version of record (Europe PMC, PMC12686103) and
Supplementary file 1. Figures 1 to 6 were not seen.

**Dataset.** [ZENODO:24302716](https://zenodo.org/records/24302716), doi:10.5281/zenodo.24302716,
published 2025-05-22. The paper cites no Zenodo version. This record is pinned because it is the only
version of the deposit (concept record 24302715). A published record's files cannot change. MD5 of
the files read:

| File | MD5 |
[... 589 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/banjac-2025.yaml | head -c 29000
```

```
# Claims for Banjac et al. (2025), Scientific Reports, "Differential effects of amphetamine on
# ultrasonic vocalizations and locomotor activity in a rat model of endogenous depression". Its
# data are in ZENODO:24302716 (doi:10.5281/zenodo.24302716).
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-27, protocol as stated in docs/protocol.md, reader role.
#
# Text read: the open access version of record in Europe PMC (PMC12686103, JATS flattened,
# paper/10.1038-s41598-025-27298-x.txt), with Methods, Results, Tables 1 and 2, Discussion and
# legends, and Supplementary file 1 (tables S1 to S4, two tables both numbered S5, legend of
# Fig. S1), extracted in the same text file. No PDF of the main text was supplied and Figures 1 to 6
# were not seen, so claims rest on the text, the tables and the legends. The image of Fig. S1, in the
# PDF of the supplement, was seen by the second reader.
#
# Code: the paper links none. Analyses were made in R 4.4.3. The OSF project it links (ekxm2) was
# listed by file type only on 2026-12-27: 13 xlsx files and no script. No data file was opened and
# no detail below comes from code.
#
# Data the paper used. Male Wistar (W, n = 36) and Wistar-Kyoto (WKY, n = 36) rats, 8 weeks old.
# Six groups of 12, by line and treatment: d-amphetamine (AMPH) 1 mg/kg, morphine (MORPH) 1 mg/kg,
# or saline (SAL), all subcutaneous.
[... 496 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/22ee33fc-9cda-4bca-a757-03ec44487854/tool-results/bx9czkw5h.txt",
 "offset": 40
}
```

```
40	  - The paper does not say how zero counts were logged. Both LOG readings of the claims file are run,
41	    ln(N + 1) and ln(N) with zeros kept as 0.
42	- claim: fig2b-basal-line-by-type-interaction
43	  outcome: reproduced
44	  notebook: reproduce_banjac_2025.ipynb
45	  output: claim:fig2b-basal-line-by-type-interaction
46	  notes: F(2,140) = 7.51, p = 0.0008 with zeros kept as 0, and 6.41, p = 0.0022 with ln(N + 1). Greenhouse-Geisser
47	    p 0.0010 and 0.0025. The paper prints F = 3.71, p = 0.0269 with the same df, and the difference is
48	    not explained, although the means of the call types are the printed ones.
49	  deviations:
50	  - The paper does not say how zero counts were logged. Both LOG readings of the claims file are run,
51	    ln(N + 1) and ln(N) with zeros kept as 0.
52	- claim: fig2b-basal-type-order
53	  outcome: reproduced
54	  notebook: reproduce_banjac_2025.ipynb
55	  output: claim:fig2b-basal-type-order
56	  measured:
57	  - 1.612
58	  - 4.183
59	  - 2.984
[... 520 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29000 $TMPDIR/nb.txt | head -c 29500
```

```
mean     3.487      3.49      0.349    True
WKY mean     1.684      1.68      0.168    True
  variant, mixed model with rat as random factor: line z = 8.24, p = 1.65e-16


##### 29 markdown cell-029 
**Result: reproduced.** F(1,138) = 65.19 under LOG (b), the printed value, with both means within
tolerance. The effect holds under LOG (a) and in the mixed model.

##### 30 markdown cell-030 
### fig3a-calls-line-by-treatment-interaction

> The effect of treatment on the number of 50-kHz calls differs between the lines, with a significant
> interaction of line and treatment group.

##### 31 code cell-031 ['claim:fig3a-calls-line-by-treatment-interaction']
for r in "ab":
    a = bj.between_anova(evoked, f"USV_{r}").loc["interaction"]
    print(f"LOG {r}: F(2,{int(a.df2)}) = {a.F:.2f}, p = {bj.fmt_p(a.p)}, partial omega squared {a.omega_sq:.2f}")
print("The paper prints F(2,138) = 10.70, omega squared 0.12.")
[... 578 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58500 $TMPDIR/nb.txt | head -c 29500
```

```
.emission_model(d, call, terms)
    print(f"--- {call}, {terms}: " + ", ".join(f"{k} = {v:.4g}" for k, v in info.items()))
    print(table.T.to_string())
    return table, info


def emitting(d, types=bj.TYPES):
    share = d.assign(**{t: (d[t] > 0).astype(int) for t in types})
    print("Rats or sessions emitting the type, of n:")
    print(share.groupby(["line", "treatment"])[list(types)].sum().assign(n=share.groupby(["line", "treatment"]).size()).to_string())


first, fourth = evoked[evoked.occasion == "first"], evoked[evoked.occasion == "fourth"]
binary = fm[fm.occasion != "basal"]
print("Sessions in which FM > 0 differs between Zenodo and OSF:",
      binary[(binary.FM > 0) != (binary.FM_osf > 0)][["rat", "treatment", "occasion", "FM", "FM_osf"]].values.tolist())
fm_from_osf = binary.assign(FM=binary.FM_osf)
--- out
Sessions in which FM > 0 differs between Zenodo and OSF: [['WKY32', 'SAL', 'fourth', 10.0, 0], ['WKY34', 'SAL', 'fourth', 0.0, 10]]

[... 589 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +88000 $TMPDIR/nb.txt
```

```
.88, McFadden = 0.2467
            Intercept      AMPH  MORPH
odds_ratio  5.826e-11 1.560e+09      1
p              0.9992    0.9993      1

Reading (b), both lines

--- out
--- trill, line * treatment: n = 71, AIC = 64.88, McFadden = 0.2499, LR_p_line = 9.214e-05, LR_p_treatment = 0.8459, LR_p_interaction = 0.3495
            Intercept       WKY   AMPH  MORPH  WKY:AMPH  WKY:MORPH
odds_ratio        0.5 1.165e-10  1.143  1.429 1.365e+09        0.7
p              0.2577    0.9992 0.8789 0.6738    0.9993          1

Reading (a), W rats

--- out
--- flat, treatment: n = 35, AIC = 46.23, McFadden = 0.03943
            Intercept   AMPH  MORPH
odds_ratio          3    1.5 0.4667
p             0.09937 0.6931 0.3904
[... 95 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29000 claims/banjac-2025.yaml | tail -c 29500; wc -c claims/banjac-2025.yaml
```

```
0001; WKY: p < 0.0001)."
  statistics:
  - about: W, AMPH against SAL
    test: Welch's t-test
    p: 0.0001
    p_relation: "<"
    corrected: Bonferroni
  - about: WKY, AMPH against SAL
    test: Welch's t-test
    p: 0.0001
    p_relation: "<"
    corrected: Bonferroni
  expected:
  - quantity: W, AMPH, mean distance
    value: 4638.15
    tolerance: 463.8
    unit: cm
  - quantity: W, SAL, mean distance
    value: 1738.27
    tolerance: 173.8
[... 499 more lines not kept]
```

**Agent calls Bash**

```bash
P=paper/10.1038-s41598-025-27298-x.txt; wc $P; grep -n -i -E "bonferroni|post hoc|post-hoc|outlier|counterbalanc|second half|last 10|log-transf|within-subject|3\.71|8\.52|Intercept|WKY25|excluded" $P | cut -c1-900; grep -n -i "table s[1-5]" $P | cut -c1-200
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -a; which python uv; cat tools/entry.py | head -60; ls questions/ 2>/dev/null; grep -l "^verifications" attempts/*.yaml | head -4; f=$(grep -l "protocol: pilot-20" $(grep -l "^verifications" attempts/*.yaml) | head -1); echo $f; sed -n '/^verifications/,$p' $f | head -90; grep -n -A60 '"verifications"' schema/*attempt* | head -150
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
[... 531 more lines not kept]
```

**Agent**

The verifier agreed with all 35 outcomes, so this round adds outputs and corrects text. First I'm looking at the open questions in the data: the two unmatched F values, WKY8, and the CPP rows.

**Agent calls Bash**

```bash
P=paper/10.1038-s41598-025-27298-x.txt; sed -n 505,610p $P | paste -sd' ' | cut -c1-4500; echo; sed -n 895,1062p $P | paste -sd' ' ; sed -n 215,330p $P | paste -sd' '; grep -n -i "Figure 2\|Fig. 2\|10 min" $P | cut -c1-500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
date -u; cat entries/banjac-2025/requirements.in; uv venv $TMPDIR/v -p 3.13 -q && uv pip install -q -p $TMPDIR/v --require-hashes -r entries/banjac-2025/requirements.lock.txt 2>&1 | tail -3
cat > $TMPDIR/x.py <<'E'
import sys; sys.path.insert(0,'entries/banjac-2025')
import warnings; warnings.filterwarnings('ignore')
import banjac as bj, pandas as pd, numpy as np, fsspec
pd.set_option('display.width',250); pd.set_option('display.max_columns',40)
for m,n in ((5,"CPP_TEST_5min.xlsx"),(15,"CPP_TEST_15min (1).xlsx"),(30,"CPP_TEST_30min.xlsx")):
    d=bj.read_osf(n); print(n,d.shape); print(d.head(6).to_string())
    w=bj.load_cpp(m); print(w[w[['drug','saline']].isna().any(axis=1)])
d=bj.read_osf("CPP_TEST_5min.xlsx"); print(d[(d.line.str.contains('K'))&(d.animal_ID==25)].to_string())
o=bj.read_osf("USVs_FINAL.xlsx"); print(o.Reward.unique()); print(o[(o.animal_ID==8)].to_string())
with fsspec.open("https://zenodo.org/api/records/24302716/files/README_USVs.txt/content") as f: print(f.read().decode('utf8','replace'))
E
$TMPDIR/v/bin/python $TMPDIR/x.py
```

```
Sun Dec 27 14:53:24 UTC 2026
aiohttp
fsspec
matplotlib
numpy
openpyxl
pandas
scipy
statsmodels
CPP_TEST_5min.xlsx (143, 13)
  line  animal_ID treatment drug_paired_chamber drug_with  zone  distance  In zone L / Center-point Frequency  In zone L / Center-point Cumulative Duration s In zone L / Center-point Latency to First s  In zone R / Center-point Frequency  In zone R / Center-point Cumulative Duration s In zone R / Center-point Latency to First s
0    W          1      AMPH                   L   stripes  In L  1068.580                                   5                                         94.4068                                     27.5286                                   0                                          0.0000                                           -
1    W          1      AMPH                   L   stripes  In R   860.849                                   0                                          0.0000                                           -                                   4                                         83.1469                                     60.1463
2    W          6      AMPH                   L   circles  In L  1131.800                                   9                                         67.4794                                      46.362                                   0                                          0.0000                                           -
3    W          6      AMPH                   L   circles  In R  1315.280                                   0                                          0.0000                                           -                                   8                                        103.6630                                     4.44787
4    W          9      AMPH                   L   stripes  In L  1340.500                                   7                                         82.4242                                     47.6033                         
[... 100 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/y.py <<'E'
import sys; sys.path.insert(0,'entries/banjac-2025')
import warnings; warnings.filterwarnings('ignore')
import banjac as bj, pandas as pd, numpy as np
from scipy import stats
import statsmodels.formula.api as smf, statsmodels.api as sm
pd.set_option('display.width',250); pd.set_option('display.max_columns',40)
d=bj.read_osf("CPP_TEST_30min.xlsx"); print(d[(d.line=='WKY')&(d.animal_ID==25)].to_string())
c=bj.load_calls(); o=bj.read_osf("USVs_FINAL.xlsx")
o=pd.DataFrame({'rat':o.line.map({'Wistar':'W','Wistar Kyoto':'WKY'})+o.animal_ID.astype(str),'occasion':o.Reward,'USV_osf':o.USV,'trill_osf':o.trill,'flat_osf':o.flat,'other_osf':o.other})
m=c.merge(o,on=['rat','occasion']); print(len(m),{k:int((m[k]!=m[k+'_osf']).sum()) for k in ('USV','trill','flat','other')}); print(m[(m.USV!=m.USV_osf)|(m.flat!=m.flat_osf)|(m.trill!=m.trill_osf)|(m.other!=m.other_osf)].to_string())
b=c[c.occasion=='basal']
print("== basal target 3.71 (2,140)")
def rep(w,g,l): 
    r=bj.within_interaction(w,g); print(l,r['df1'],r['df2'],round(r['F'],2),round(r['p'],4))
T=['trill','FM','flat']
A=b[T+['other','USV']]
rep(A[T],b.line,'raw'); rep(np.sqrt(A[T]),b.line,'sqrt'); rep(A[T].div(b.USV,axis=0),b.line,'share')
rep(bj.ln_zero_kept(A[['trill','other','flat']]),b.line,'other for FM b')
for off in (.001,.01,.1,.5,1,2,5,10): rep(np.log(A[T]+off),b.line,f'ln+{off}')
long=b.melt(id_vars=['rat','line'],value_vars=T,var_name='type',value_name='n'); 
long['y']=bj.ln_zero_kept(long.n)
pr=lambda q,y,f:print(f, sm.stats.anova_lm(smf.ols(f"{y} ~ C({f[0]},Sum)*C({f[1]},Sum)",q).fit(),typ=2).round(4).to_string())
pr(long,'y',('line','type')); pr(long[long.n>0],'y',('line','type'))
cc=b[(b[T]>0).all(axis=1)]; print(len(cc)); rep(np.log(cc[T]),cc.line,'complete nonzero')
print("== WKY target 8.52 (2,60)")
e=c[c.occasion.isin(['first','fourth'])&(c.line=='WKY')].copy(); print('zeros',e.groupby(['treatment','occasion']).USV.apply(lambda x:(x==0).sum()).to_dict())
e['b']=bj.ln_zero_kept(e.USV); e['a']=np.log1p(e.USV)
for n,q in (('raw',e.assign(y=e.USV)),('nozero',e[e.USV>0].assign(y=lambda x:np.log(x.USV))),):
    pr(q,'y',('occasion','treatment'))
    if n=='raw':
        w=bj.first_fourth(c,'USV','WKY'); rep(w[['first','fourth']],w.treatment,'raw rep')
w=bj.first_fourth(c,'USV','WKY'); z=w[(w['first']>0)&(w.fourth>0)]; print(len(z)); rep(np.log(z[['first','fourth']]),z.treatment,'pairs nonzero')
for off in (.01,.1,.5,2,5): rep(np.log(w[['first','fourth']]+off),w.treatment,f'ln+{off}')
for t in ('W',):
    q=c[c.occasion.isin(['first','fourth'])&(c.line=='W')]; q=q.assign(b=bj.ln_zero_kept(q.USV)); pr(q,'b',('occasion','treatment'))
# 3 occasions, both lines
for L in ('W','WKY'):
  q=c[c.line==L]
  for occ in (['basal','first','fourth'],['anticipation','first','fourth'],['anticipation','fourth'],['basal','first'],['basal','fourth']):
    p=q[q.occasion.isin(occ)].assign(y=lambda x:bj.ln_zero_kept(x.USV)).pivot(index=['rat','treatment'],columns='occasion',values='y').dropna().reset_index('treatment'); rep(p[occ],p.treatment,L+str(occ))
  for y in T:
    p=q[q.occasion.isin(['first','fourth'])].assign(y=lambda x:bj.ln_zero_kept(x[y])).pivot(index=['rat','treatment'],columns='occasion',values='y').reset_index('treatment'); rep(p[['first','fourth']],p.treatment,L+y)
print("== S4 5min W from summary")
E
timeout 100 $TMPDIR/v/bin/python $TMPDIR/y.py
```

```
line  animal_ID treatment drug_paired_chamber drug_with       zone drug_paired  distance  frequency  cumulative_duration   latency
60  WKY         25      AMPH                   L   stripes  In MIDDLE           -  5360.020         36             1420.760     0.000
61  WKY         25      AMPH                   L   stripes       In L         YES  1929.040         27              250.906   111.447
62  WKY         25      AMPH                   L   stripes       In R          NO   771.772          8              108.241  1295.890
192 {'USV': 0, 'trill': 0, 'flat': 0, 'other': 0}
Empty DataFrame
Columns: [line, treatment, rat, occasion, USV, trill, FM, flat, other, USV_osf, trill_osf, flat_osf, other_osf]
Index: []
== basal target 3.71 (2,140)
raw 2 140 20.31 0.0
sqrt 2 140 18.77 0.0
share 2 140 0.94 0.3942
other for FM b 2 140 7.5 0.0008
ln+0.001 2 140 3.22 0.0429
ln+0.01 2 140 2.98 0.0538
ln+0.1 2 140 3.14 0.0465
ln+0.5 2 140 4.73 0.0103
ln+1 2 140 6.41 0.0022
ln+2 2 140 8.94 0.0002
ln+5 2 140 13.47 0.0
[... 55 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 326,350p paper/10.1038-s41598-025-27298-x.txt | paste -sd' '
cat > $TMPDIR/z.py <<'E'
import sys; sys.path.insert(0,'entries/banjac-2025')
import warnings; warnings.filterwarnings('ignore')
import banjac as bj, pandas as pd, numpy as np, time
from scipy import stats
c=bj.load_calls()
fix=c.copy(); fix.loc[(fix.rat=='WKY8')&(fix.occasion=='fourth'),'USV']=27
for n,q in (('4',c),('27',fix)):
  for r,log in bj.LOGS.items():
    e=q[q.occasion.isin(['first','fourth'])].assign(y=lambda x:log(x.USV))
    g=lambda l,t:e[(e.line==l)&(e.treatment==t)].y
    for a,b in ((('WKY','SAL'),('W','SAL')),(('WKY','MORPH'),('WKY','SAL')),(('WKY','AMPH'),('WKY','SAL')),(('WKY','MORPH'),('W','MORPH'))):
      w=bj.welch(g(*a),g(*b),3); s=stats.ttest_ind(g(*a),g(*b)); print(n,r,a,b,round(w['mean1'],3),'welch',round(w['p'],6),'x3',round(w['p_bonf'],5),'student',round(s.pvalue,6))
    A=bj.between_anova(e,'y'); print(A[['F','p']].round(5).to_string())
e=c[c.occasion.isin(['first','fourth'])&(c.line=='WKY')].assign(y=lambda x:bj.ln_zero_kept(x.USV)); t=time.time()
F=lambda q: bj.between_anova(q,'y',('occasion','treatment')).F['interaction']
for pool in (['SAL','MORPH'],['SAL','MORPH','AMPH']):
  q=e
  for _ in range(6):
    k=min((i for i in q.index if q.treatment[i] in pool),key=lambda i:F(q.drop(i))); q=q.drop(k)
  print(pool,F(q),time.time()-t)
S={'AMPH':((4.44,.23),(4.12,.64)),'SAL':((4.33,.25),(4.37,.29)),'MORPH':((4.15,.34),(4.42,.35))}
M=np.array([[x[0] for x in v] for v in S.values()]);V=np.array([[x[1]**2 for x in v] for v in S.values()])
I=M-M.mean(0)-M.mean(1,keepdims=True)+M.mean(); f=12*(I**2).sum()/2/V.mean(); print(f,stats.f.sf(f,2,66))
E
timeout 170 $TMPDIR/v/bin/python $TMPDIR/z.py
python - <<'E'
import json
n=json.load(open('entries/banjac-2025/reproduce_banjac_2025.ipynb'));print({k:v for k,v in n['cells'][19].items()});print(n['metadata'],n['nbformat_minor'])
E
grep -n "indent" tools/entry.py | head; head -c 300 entries/banjac-2025/reproduce_banjac_2025.ipynb
grep -n "verifications" -A45 schemas/attempt*.json | head -120
```

Result: not kept, because it reads the paper's text.

**Agent**

All checks ran and none changes an outcome. Now I'll put them into the notebook, with the text corrections.

**Agent calls Bash**

```bash
cat > $TMPDIR/edit.py <<'E'
import json
P='entries/banjac-2025/reproduce_banjac_2025.ipynb'
nb=json.load(open(P)); C={c['id']:c for c in nb['cells']}
def lines(s): 
    L=s.split('\n'); return [x+'\n' for x in L[:-1]]+[L[-1]]
def rep(i,old,new,flat=False):
    c=C[f'cell-{i:03d}']; s=''.join(c['source'])
    assert s.count(old)==1,(i,old,s.count(old)); c['source']=lines(s.replace(old,new))
def add(i,s): c=C[f'cell-{i:03d}']; c['source']=lines(''.join(c['source'])+'\n'+s.strip('\n'))
def setmd(i,s): C[f'cell-{i:03d}']['source']=lines(s.strip('\n'))
def after(i,cid,typ,s,tags=()):
    k=[c['id'] for c in nb['cells']].index(i)
    c=dict(cell_type=typ,id=cid,metadata={'tags':list(tags)} if tags else {},source=lines(s.strip('\n')))
    if typ=='code': c.update(execution_count=None,outputs=[])
    nb['cells'].insert(k+1,c)

# --- data check: README windows
after('cell-004','cell-readme','code','''
import fsspec
with fsspec.open(f"https://zenodo.org/api/records/{bj.RECORD}/files/README_USVs.txt/content") as f:
    readme = f.read().decode("utf-8")
print("README, columns with a time window, and the occasions:")
for text in readme.splitlines():
    if "post-administration" in text or text.startswith(("Reward", "reward")):
        print("  ", text.strip())
''',['finding-readme-window'])
after('cell-readme','cell-readme-text','markdown','''
The README gives every call count and distance the window of 10 to 20 min after administration, for all
occasions. That fits the first and fourth administrations (Methods, Recording and acoustic analysis).
It cannot hold for the anticipatory session, which ran for 10 min before the injection
(Supplementary file 1), and the legend of Figure 2 says the basal calls were recorded for 10 min after SAL.
The files hold counts only, so the window of the counts cannot be checked here. It is taken as described.
''')
# OSF totals
rep(15,'import json\nimport fsspec\n','import json\n')
add(15,'''
osf_calls["rat"] = osf_calls.line.map({"Wistar": "W", "Wistar Kyoto": "WKY"}) + osf_calls.animal_ID.astype(str)
both = calls.merge(osf_calls.rename(columns={"Reward": "occasion"}), on=["rat", "occasion"], suffixes=("", "_osf"))
print("Sessions in both call tables:", len(both), "; that differ in",
      {k: int((both[k] != both[f"{k}_osf"]).sum()) for k in ("USV", "trill", "flat", "other")})
print("WKY8, fourth, on OSF:", both[(both.rat == "WKY8") & (both.occasion == "fourth")][
      ["USV_osf", "trill_osf", "flat_osf", "other_osf"]].to_dict("records"))
''')
rep(9,'No claim uses `other`.','''No claim uses `other`.

Two errors remain in both deposits. WKY8 (SAL, fourth) has 4 calls in total and 27 "other" calls, and the OSF
table has the same two numbers (last cell of this data check), so neither deposit says which is right. The
claims are tested with 4, which gives the printed means, and repeated with 27 at the end of the section on
calls after the drugs. W23 (AMPH, fourth) has more FM calls (1108) than calls in total (1054) with the OSF
count too. It emits FM calls either way, so no logistic model depends on it.''')
rep(13,'nothing in the file or the\nREADME says so.','''nothing in the file or the
README says so. W33 and WKY32 have no SPT2 value, so leaving out W8 too gives 34 W and 35 WKY rats and the
printed 63 error df.''')

# --- basal F
add(22,'''
print("\\nLooking for the printed F, variants of the counts (interaction F, df, p):")
counts = basal[bj.TYPES]
full = (counts > 0).all(axis=1)
for name, y, g in [("untransformed", counts, basal.line), ("square root", np.sqrt(counts), basal.line)] + [
        (f"ln(N + {c})", np.log(counts + c), basal.line) for c in (0.01, 0.1, 0.25, 0.5)] + [
        (f"ln(N), the {full.sum()} rats with calls of all three types", np.log(counts[full]), basal.line[full])]:
    i = bj.within_interaction(y, g)
    print(f"  {name}: F({i['df1']},{i['df2']}) = {i['F']:.2f}, p = {bj.fmt_p(i['p'])}")
print("Means of ln(N + 0.25), WKY:", np.log(counts[basal.line == "WKY"] + 0.25).mean().round(2).to_dict(), "; printed 0.18, 2.13, 0.62")
''')
setmd(23,'''
**Result: reproduced.** The interaction is significant under both LOG readings (F(2,140) = 6.41 and
7.51). The printed statistic is not recovered: F = 3.71 is about half of ours, with the same df. The F depends
strongly on how zero counts enter. ln(N + c) with c between 0.1 and 0.5 gives F from 3.14 to 4.73,
but ln(N + 0.25), whose F is close to the printed one, does not give the printed means, which
LOG (b) does.
''')

# --- fig3a each treatment
rep(37,'print("The paper prints','''    for t in bj.TREATMENTS:
        s = stats.ttest_ind(pick(evoked, f"USV_{r}", line="WKY", treatment=t), pick(evoked, f"USV_{r}", line="W", treatment=t))
        print(f"  variant, Student's t-test (equal variances), {t}: t = {s.statistic:.3f}, df = {s.df:.0f}, "
              f"p = {s.pvalue:.6f}, corrected {min(1, 3 * s.pvalue):.6f}")
print("The paper prints''')
setmd(38,'''
**Result: reproduced, on an assumption.** Uncorrected, WKY rats call less in all three groups (Welch, LOG b,
p = 0.0250, 0.00028 and 1.7e-07). The printed SAL and MORPH p-values, 0.0249 and 0.00019, are those of an
uncorrected Student's t-test under LOG (b) (0.02491 and 0.000194), so the paper probably used that test where
the Methods name Welch's. This supports the assumption that the printed p-values are uncorrected. Corrected
over the three treatments, the SAL comparison under LOG (b) has p = 0.075 with either test and only
MORPH and AMPH hold, which would be a partial reproduction.
''')

# --- F(2,60)
add(43,'''
wky = evoked[evoked.line == "WKY"]
print("\\nLooking for the printed F, variants (interaction F, independent observations):")
some = wky[wky.USV > 0]
for name, q in (("untransformed counts", wky.assign(y=wky.USV)), ("ln(N), zero counts dropped", some.assign(y=np.log(some.USV)))):
    j = bj.between_anova(q, "y", ("occasion", "treatment")).loc["interaction"]
    print(f"  {name}: F({int(j.df1)},{int(j.df2)}) = {j.F:.2f}")


def interaction_f(q):
    return bj.between_anova(q, "USV_b", ("occasion", "treatment")).loc["interaction"]


q = wky
for _ in range(6):  # each time, the row whose removal lowers F most
    q = q.drop(min(q.index, key=lambda k: interaction_f(q.drop(k)).F))
j = interaction_f(q)
print(f"  LOG b, six rows dropped one by one, each the one that lowers F most: F({int(j.df1)},{int(j.df2)}) = {j.F:.2f}")
print("  rows dropped:", (wky.drop(q.index).rat + " " + wky.drop(q.index).treatment + " " + wky.drop(q.index).occasion).tolist())
''')
setmd(44,'''
**Result: reproduced.** Calls rise from 1.64 to 5.32 (LOG b, corrected p below 0.0001, 12 of 12 rats), and
the interaction is significant under both readings of the design. The printed statistic is not recovered:
F is 31.28 or 24.89 here against 8.52, whose 60 error df fit neither design. Untransformed counts and
dropped zero counts give larger F values than the printed one too. Dropping six rows gives 60 error df, but
even when each is chosen to lower F the most, F is 10.01.
''')

# --- WKY8 rerun
after('cell-056','cell-wky8','markdown','''
### Check: the total of WKY8

WKY8 (SAL, fourth administration) has a total of 4 calls, while its trill, flat and other calls sum to 27. The
tests that use this value are repeated with 27.
''')
after('cell-wky8','cell-wky8-code','code','''
altered = evoked.copy()
altered.loc[(altered.rat == "WKY8") & (altered.occasion == "fourth"), "USV"] = 27
for r, log in bj.LOGS.items():
    altered[f"USV_{r}"] = log(altered.USV)
for r in "ab":
    y = f"USV_{r}"
    for total, d in ((4, evoked), (27, altered)):
        a = bj.between_anova(d, y)
        print(f"LOG {r}, total {total}: line F = {a.F['line']:.2f}, interaction F = {a.F['interaction']:.2f} "
              f"(p = {bj.fmt_p(a.p['interaction'])}); WKY SAL mean {pick(d, y, line='WKY', treatment='SAL').mean():.3f}")
        sal = pick(d, y, line="WKY", treatment="SAL")
        tests({"SAL, WKY - W": bj.welch(sal, pick(d, y, line="W", treatment="SAL"), 3),
               "WKY, MORPH - SAL": bj.welch(pick(d, y, line="WKY", treatment="MORPH"), sal, 3),
               "WKY, AMPH - SAL": bj.welch(pick(d, y, line="WKY", treatment="AMPH"), sal, 3),
               "WKY fourth, AMPH - SAL": bj.welch(pick(d, y, line="WKY", treatment="AMPH", occasion="fourth"),
                                                  pick(d, y, line="WKY", treatment="SAL", occasion="fourth"), 3)})
    w = bj.first_fourth(altered, y, "WKY")
    i = bj.within_interaction(w[["first", "fourth"]], w.treatment)
    print(f"LOG {r}, total 27: administration x treatment F({i['df1']},{i['df2']}) = {i['F']:.2f}, p = {bj.fmt_p(i['p'])}")
print("The paper prints a WKY SAL mean of 1.03.")
''')
after('cell-wky8-code','cell-wky8-text','markdown','''
With 27 no outcome changes. The comparison of the lines under SAL becomes borderline (LOG b, uncorrected p = 0.0497
against 0.0250). In WKY rats MORPH against SAL falls below 0.05 uncorrected under LOG (a) (p = 0.036) and
stays above it under LOG (b) (0.053), and neither is significant with the correction the criterion asks for (0.11 and
0.16). The total of 4 gives the printed WKY SAL mean of 1.03, so the paper used it.
''')

# --- locomotion morph
add(73,'''
print("\\nW rats, change in distance from the first to the fourth administration (cm):")
w = bj.first_fourth(loco, "distance", "W")
change = (w.fourth - w["first"]).groupby(w.treatment)
print(change.agg(["mean", "std", "count"]).round(1).to_string())
tests({"change, MORPH - SAL": bj.welch(change.get_group("MORPH"), change.get_group("SAL"))})
''')
setmd(74,'''
**Result: reproduced.** None of the four tests is significant after the correction the criterion asks for, and the
outcome depends on that correction. W rats travel less after the fourth MORPH administration than after the
first (1749 against 2155 cm, p = 0.048 uncorrected, 0.14 corrected). The paper's printed p-values for AMPH
in the same family of tests (0.006 and 0.00081) are uncorrected ones, as assumed for
fig3a-wky-fewer-calls-each-treatment. By that rule this test would be significant and the claim not
reproduced. The criterion of this claim fixes the correction, so the corrected p decides. The
change is a fall, and W rats given SAL fall more (by 691 against 406 cm), so it looks like habituation and not
an effect of MORPH.
''')

# --- logistic
rep(84,'''**Result: reproduced.** The odds ratio is 529, McFadden's R² 0.63 and the AIC 75.00, as printed, and only
the AMPH coefficient is significant.''','''**Result: reproduced.** The odds ratio is 529, McFadden's R² 0.63 and the AIC 75.00, as printed, and only
the AMPH coefficient is significant. This reproduces the paper's test. The data do not support the plain
statement that line has no effect: the likelihood-ratio test of line gives p = 0.00013.''')
rep(87,'''so "treatment was not a significant predictor" describes the test and not the calls.''','''so the paper's test is reproduced, and the data contradict the plain statement that treatment does not predict
FM calls.''')
add(90,'The paper\'s test is reproduced, and the data contradict the plain statement that nothing predicts flat calls.')
add(92,'print("The paper prints p = 0.002 for the intercept and 0.0011 for AMPH.")')
add(93,'The intercept has p = 0.022, where Table 2 prints 0.002 for the same odds ratio of 0.09.')
add(95,'''
f = {(l, t): int((pick(first, "trill", line=l, treatment=t) > 0).sum()) for l in bj.LINES for t in ("AMPH", "SAL")}
for l in bj.LINES:
    a, s = f[(l, "AMPH")], f[(l, "SAL")]
    print(f"{l}, rats with trills, AMPH {a} of 12, SAL {s} of 12: Fisher's exact p = {bj.fmt_p(stats.fisher_exact([[a, 12 - a], [s, 12 - s]])[1])}")
''')
setmd(96,'''
**Result: reproduced.** Neither treatment coefficient is significant by the paper's Wald test (both
p = 0.999). The paper's test is reproduced, and the data contradict the plain statement. The Wald test could
not have found an effect: all 12 W rats given AMPH trilled and no SAL rat did (Fisher's exact p = 7e-07). The
likelihood-ratio test gives p = 2e-10 for treatment. In WKY rats, where 2 of 12 trilled with AMPH, Fisher's test
finds no difference (p = 0.48).
''')
add(99,'The paper\'s test is reproduced, and the data contradict the plain statement that neither predicts these calls.')

# --- CPP
after('cell-100','cell-cpp-rows','code','''
raw30 = bj.read_osf("CPP_TEST_30min.xlsx")
print("First rows of the 30 min file:")
print(raw30.head(6).to_string(index=False))
for name in ("CPP_TEST_5min.xlsx", "CPP_TEST_15min (1).xlsx"):
    raw = bj.read_osf(name)
    short = raw.rename(columns=lambda c: c.replace(" / Center-point", ",").replace("Cumulative Duration s", "seconds"))
    columns = ["line", "animal_ID", "treatment", "drug_paired_chamber", "zone", "In zone L, seconds", "In zone R, seconds"]
    print(f"\\n{name}, first rows, and rats without a row for both side compartments:")
    print(short[columns].head(4).to_string(index=False))
    n = short.groupby(["line", "animal_ID"]).zone.transform("size")
    print(short[n < 2][columns].to_string(index=False))
print("\\nWKY25 in the 30 min file (latency = first entry, s):")
print(raw30[(raw30.line == "WKY") & (raw30.animal_ID == 25)][["zone", "drug_paired", "frequency", "cumulative_duration", "latency"]].to_string(index=False))

S4 = {5: dict(W=dict(AMPH=(4.44, 4.12), SAL=(4.33, 4.37), MORPH=(4.15, 4.42)), WKY=dict(AMPH=(4.15, 4.18), SAL=(4.26, 4.32), MORPH=(4.27, 4.23))),
      15: dict(W=dict(AMPH=(5.51, 5.39), SAL=(5.44, 5.50), MORPH=(5.17, 5.45)), WKY=dict(AMPH=(5.32, 5.28), SAL=(5.39, 5.49), MORPH=(5.62, 5.16))),
      30: dict(W=dict(AMPH=(5.93, 6.07), SAL=(6.05, 6.17), MORPH=(5.77, 6.12)), WKY=dict(AMPH=(5.75, 5.92), SAL=(6.13, 6.30), MORPH=(6.35, 5.91)))}
rows = []
for minutes, by_line in S4.items():
    for line, by_treatment in by_line.items():
        for t, printed in by_treatment.items():
            q = cpp[minutes]
            q = np.log(q[(q.line == line) & (q.treatment == t)][["drug", "saline"]])
            both = q.dropna()
            rows.append(dict(min=minutes, line=line, treatment=t, drug=both.drug.mean(), drug_S4=printed[0], saline=both.saline.mean(), saline_S4=printed[1],
                             drug_all_rows=q.drug.mean()))
table = pd.DataFrame(rows)
print("\\nMean ln(s) of the rats with both compartments, beside table S4 (drug_all_rows also has WKY25):")
print(table.round(3).to_string(index=False))
print("Largest difference from table S4: drug", (table.drug - table.drug_S4).abs().max().round(3), ", saline",
      (table.saline - table.saline_S4).abs().max().round(3), ", drug with all rows", (table.drug_all_rows - table.drug_S4).abs().max().round(3))
''',['finding-cpp-wky25'])
after('cell-cpp-rows','cell-cpp-rows-text','markdown','''
The compartments are read as the paper read them: the 36 means are those of table S4, up to rounding, except one. The
drug-paired mean of WKY AMPH rats at 5 min is 4.198 with the 11 rats that have both compartments and 4.147 with
WKY25, and the paper prints 4.15, so table S4 includes WKY25's one value there.

WKY25 has no row for the SAL-paired compartment at 5 min or 15 min. The paper reports this as missing data,
at 15 min only. The 30 min file shows that the rat first entered that compartment at 1296 s, so
its time there was 0 s at both times, and not lost. A zero has no logarithm. The claims are tested without
WKY25, as the criterion says and the printed df show, and the next two sections repeat the tests in seconds with its 0.
''')
add(101,'''
def in_seconds(minutes, line):
    out = {}
    for label, q in (("without WKY25", cpp[minutes].dropna(subset=["drug", "saline"])), ("with WKY25 at 0 s", cpp[minutes].fillna({"saline": 0}))):
        q = q[q.line == line]
        long = q.melt(id_vars=["rat", "treatment"], value_vars=["drug", "saline"], var_name="compartment", value_name="s")
        out[label] = bj.between_anova(long, "s", ("compartment", "treatment")).loc["interaction"]
    return out


for label, a in in_seconds(15, "WKY").items():
    print(f"variant, untransformed seconds, {label}: F(2,{int(a.df2)}) = {a.F:.2f}, p = {a.p:.4f}")
''')
setmd(102,'@@102')
add(104,'''
print()
for label, a in in_seconds(5, "WKY").items():
    print(f"variant, WKY 5 min, untransformed seconds, {label}: F(2,{int(a.df2)}) = {a.F:.2f}, p = {a.p:.4f}")
mean = np.array([S4[5]["W"][t] for t in ("AMPH", "SAL", "MORPH")])
sd = np.array([(0.23, 0.64), (0.25, 0.29), (0.34, 0.35)])
part = mean - mean.mean(0) - mean.mean(1, keepdims=True) + mean.mean()
f = 12 * (part**2).sum() / 2 / (sd**2).mean()
print(f"W, 5 min, from the means and SDs printed in table S4 alone (12 rats per group): F(2,66) = {f:.2f}, p = {stats.f.sf(f, 2, 66):.4f}")
''')
rep(105,'The W\nresult is weak','The means and\nSDs the paper prints in table S4 give the same result without the data (F = 3.76, p = 0.028), so it is not a loading\nerror. The W\nresult is weak')
rep(105,'away from the drug side).\n','away from the drug side).\n@@105\n')

# --- summary
rep(124,'''uncorrected, and that the post hoc test of the CPP is the Welch test.''','''uncorrected, and that the post hoc test of the CPP is the Welch test. A third, locomotion-morph-no-effect,
depends on the correction its criterion fixes: uncorrected, W rats move less after the fourth MORPH administration
(p = 0.048).''')
rep(124,'''come from Wald tests in models with complete separation. Likelihood-ratio tests find the effects.''','''come from Wald tests in models with complete separation. Likelihood-ratio tests find the effects. The same holds
  for the line in the overall trill and flat models. The paper's tests are reproduced, and the data contradict the plain
  statements.''')
rep(124,'''Several printed post hoc p-values (0.0249 for calls, 0.006 and 0.00081 for distance) are the uncorrected ones, while the Methods state a Bonferroni correction.''','''Several printed post hoc p-values are uncorrected ones, while the Methods state a Bonferroni correction: 0.0249 and
  0.00019 for calls, which are those of Student's t-test and not of the Welch test the Methods name, and
  0.006 and 0.00081 for distance (paired tests).
- WKY25's CPP value is called missing. The rat had not entered the SAL-paired compartment by 15 min, so its
  time there was 0 s, at 5 min as well.
- Table 2 prints p = 0.002 for the intercept, and the model gives 0.022.''')
rep(124,'''and one session's counts do not add up.''','''and one session's counts do not add up (WKY8, in both deposits).
- The README gives the window of 10 to 20 min after administration for every occasion, which cannot hold for the
  anticipatory session.''')
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
E
cp entries/banjac-2025/reproduce_banjac_2025.ipynb $TMPDIR/orig.ipynb
tail -c 20 $TMPDIR/orig.ipynb | xxd | tail -2
python $TMPDIR/edit.py && git diff --stat && time python tools/entry.py run entries/banjac-2025 2>&1 | tail -15; date -u
```

```
00000000: 6266 6f72 6d61 745f 6d69 6e6f 7222 3a20  bformat_minor": 
00000010: 350a 7d0a                                5.}.
 entries/banjac-2025/reproduce_banjac_2025.ipynb | 321 +++++++++++++++++++++---
 tools/build_site.py                             |  62 +++--
 tools/site_assets/list.js                       |   2 +-
 3 files changed, 318 insertions(+), 67 deletions(-)
Installed kernelspec registry-banjac-2025 in executed/banjac-2025/.venv/share/jupyter/kernels/registry-banjac-2025
pass  reproduce_banjac_2025.ipynb  (56 s)

real	1m1.133s
user	0m19.352s
sys	0m5.056s
Sun Dec 27 14:57:43 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/show.py <<'E'
import json,sys
n=json.load(open('executed/banjac-2025/reproduce_banjac_2025.ipynb'))
want=sys.argv[1:]
for i,c in enumerate(n['cells']):
    if c['id'] in want:
        print('#####',i,c['id'])
        for u in c.get('outputs',[]): print(''.join(u.get('text') or u.get('data',{}).get('text/plain') or u.get('traceback','')))
E
python $TMPDIR/show.py cell-readme cell-015 cell-022 cell-037 cell-043 cell-wky8-code cell-073 cell-095 cell-cpp-rows cell-101 cell-104
```

```
##### 5 cell-readme
README, columns with a time window, and the occasions:
   Reward (basal / anticipation / fourth / first) - the occasion in which USVs were measured
   USV (discrete) - overall count of 50-kHz USV calls 10-20 min. post-administration
   trill (discrete) - count of specific subtype of 50-kHz USV calls 10-20 min. post-administration
   flat (discrete) - count of specific subtype of 50-kHz USV calls 10-20 min. post-administration
   FM (discrete)  - count of specific subtype of 50-kHz USV calls 10-20 min. post-administration
   other (discrete)- count of specific subtype of 50-kHz USV calls 10-20 min. post-administration
   reward (basal / anticipation / fourth / first) - the occasion in which locomotion was measured
   Distance_moved (continuous) - total distance moved 10-20 min. post-administration (in cm)
   Velocity (continuous) - mean velocity moved 10-20 min. post-administration (in cm/s)

##### 17 cell-015
Files of the Zenodo record:
   IHC_results_FINAL.xlsx 12983
   USVs_2024_LOCOMOTION_FINAL_last10min.xlsx 18806
   USVs_FINAL.xlsx 21252
   ISH_data_FINAL.xlsx 12886
   SPT_rez_FINAL.xlsx 15729
   Western_blot_FINAL.xlsx 46740
[... 259 more lines not kept]
```

**Agent**

Numbers hold up. Filling in the CPP conclusions, fixing a few roundings, and rerunning alongside writing the record.

**Agent calls Bash**

```bash
cat > $TMPDIR/fix.py <<'E'
import os
p=os.environ['TMPDIR']+'/edit.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r('p = {s.pvalue:.6f}, corrected {min(1, 3 * s.pvalue):.6f}','p = {s.pvalue:.4g}, corrected {min(1, 3 * s.pvalue):.4g}')
r('(0.02491 and 0.000194)','(0.02491 and 0.00019)')
r("LOG (b) does.\n","LOG (b) does. With c = 0.01 the interaction has p = 0.054.\n")
r("even when each is chosen to lower F the most, F is 10.01.","even when each in turn is the one that lowers F the most, F is 10.01. Those six are all AMPH rats at the first\nadministration, whose printed mean is that of all 12.")
r('(F = 3.76, p = 0.028), so','(F = 3.76, p = 0.0285), so')
r("setmd(102,'@@102')","""setmd(102,'''
**Result: reproduced, on an assumption.** The interaction is F(2,64) = 3.34, p = 0.0415, as printed, and both
means are the printed ones. The paper does not name its post hoc test here, and the readings disagree: the
test is significant as a Welch test (p = 0.0063, corrected 0.019) and as an uncorrected paired test (0.023), but
not as a corrected paired test (0.069), which would make the claim partially reproduced. The Welch test is adopted.
The Methods name it for the CPP, and it treats the two compartments as independent samples, as the printed
ANOVA does. With compartment as a repeated factor the interaction is not significant (p = 0.084). In
untransformed seconds it is significant without WKY25 (p = 0.023) and with that rat at 0 s (p = 0.029).
''')""")
r("'away from the drug side).\\n@@105\\n'","'away from the drug side).\\nWKY25 is left out of the WKY test at 5 min for want of a logarithm of 0 s. In seconds that test gives p = 0.90 without\\nthe rat and 0.85 with it.\\n'")
open(p,'w').write(s)
E
python $TMPDIR/fix.py && cp $TMPDIR/orig.ipynb entries/banjac-2025/reproduce_banjac_2025.ipynb && python $TMPDIR/edit.py && grep -c '@@' entries/banjac-2025/reproduce_banjac_2025.ipynb
sed -n 440,560p schemas/attempt*.json; grep -n '"version"\|versions' schemas/attempt*.json | head; grep -n "width\|yaml.dump" tools/*.py | head
```

```
0
                  "type": "boolean"
                },
                "reason": {
                  "description": "The verifier's reason, in its own words.",
                  "type": "string"
                },
                "response": {
                  "description": "What the author changed or replied, kept apart from the verifier's reason.",
                  "type": "string"
                },
                "outcome": {
                  "description": "The outcome the verifier would give.",
                  "enum": [
                    "reproduced",
                    "partially_reproduced",
                    "not_reproduced",
                    "blocked"
                  ]
                }
[... 116 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import yaml,re
P='attempts/banjac-2025-01.yaml'
r=yaml.safe_load(open(P)); O={o['claim']:o for o in r['outcomes']}
def sub(d,k,a,b):
    assert d[k].count(a)==1,(a,d[k]); d[k]=d[k].replace(a,b)
def addn(c,s): O[c]['notes']=O[c]['notes'].rstrip()+' '+s
sub(O['fig2b-basal-line-by-type-interaction'],'notes','and the difference is not explained, although the means of the call types are the printed ones.',
 'and this statistic is not recovered, although the means of the call types are the printed ones. The F depends on how zeros enter. ln(N + c) gives 2.98 (p = 0.054) for c = 0.01, 3.14 for 0.1, 3.74 for 0.25 and 4.73 for 0.5, but with c = 0.25 the means are not the printed ones. Untransformed counts give 20.31.')
n=O['fig3a-wky-fewer-calls-each-treatment']
n['notes']=('With zeros kept as 0, uncorrected Welch p are 0.0250 (SAL), 0.00028 (MORPH) and 1.7e-07 (AMPH). An uncorrected Student\'s t-test gives the printed values, 0.0249 (SAL) and 0.00019 (MORPH). '
 'Corrected over the three treatments the SAL p is 0.075 with either test, which would make the claim partially reproduced. With ln(N + 1) all three hold corrected or not (SAL 0.0165 and 0.0496). '
 'WKY8 (SAL, fourth) has a total of 4 calls while its types sum to 27. With 27 the uncorrected SAL p is 0.0497. '
 'Question for the authors, are the post hoc p-values of Figure 3a corrected, over which comparisons, and are they from Student\'s or Welch\'s test. The Methods state a Bonferroni correction and Welch tests, and the printed p equal those of uncorrected Student\'s tests.')
n['deviations'][0]=('Assumed that the printed post hoc p-values are uncorrected, and the claim is judged on uncorrected p. The Methods (Statistical analyses, paragraph 2) state a Bonferroni correction, but the printed p of SAL and MORPH are those of uncorrected Student\'s t-tests, and the uncorrected Welch p of SAL is within 0.0001 of the printed one. With the correction the SAL comparison is not significant when zeros are kept as 0.')
n['deviations'].insert(1,'The criterion\'s Welch test decides. Student\'s t-test, which matches the printed p better, is shown and gives the same outcome.')
sub(O['calls-wky-first-to-fourth-amph'],'notes','which neither design gives.','which neither design gives. Untransformed counts (55.31), zero counts dropped (19.75, 48 error df) and six rows dropped one by one to lower F the most (10.01, 60 error df) do not give it either.')
addn('calls-morph-no-effect','With 27 calls in place of 4 for WKY8 (SAL, fourth), whose total does not match its types, MORPH against SAL in WKY has uncorrected p = 0.036 with ln(N + 1) and 0.053 with zeros kept as 0, and 0.11 and 0.16 corrected.')
sub(O['locomotion-morph-no-effect'],'notes','SAL rats of the line fall too.','The outcome depends on the correction, which the criterion fixes. The paper\'s printed p for AMPH in the same family of tests are uncorrected ones, as assumed for fig3a-wky-fewer-calls-each-treatment, and by that rule the claim would be not reproduced. W rats given SAL fall more (by 691 cm against 406), so the fall looks like habituation and not an effect of MORPH.')
plain='The paper\'s test is reproduced, and the data contradict the plain statement that '
addn('table1-trill-overall-treatment-only',f'The likelihood-ratio test of line gives p = 0.00013. {plain}only treatment matters.')
addn('table1-fm-overall-line-only',plain+'treatment does not predict FM calls.')
addn('flat-overall-no-predictor',plain+'nothing predicts flat calls.')
addn('fm-flat-no-predictor-by-administration',plain+'neither factor predicts these calls.')
sub(O['trill-first-no-treatment-association'],'notes','The likelihood-ratio test of treatment gives p = 1.8e-10.','The likelihood-ratio test of treatment gives p = 1.8e-10, and Fisher\'s exact test of AMPH against SAL gives 7e-07 in W and 0.48 in WKY rats.')
addn('table2-trill-fourth-treatment','The intercept has p = 0.022, where Table 2 prints 0.002.')
c=O['cpp-morph-wky-15min']
sub(c,'notes','With compartment as a repeated factor the interaction has p = 0.084.','With compartment as a repeated factor the interaction has p = 0.084. In untransformed seconds it has p = 0.023 without WKY25 and 0.029 with that rat at 0 s.')
c['deviations'][0]=c['deviations'][0].rstrip()+' The Welch test also treats the compartments as independent samples, as the printed ANOVA does.'
wk='WKY25 has no row for the SAL-paired compartment and is left out, as the criterion says. The 30 min table shows that it first entered it at 1296 s, so its time was 0 s and not missing.'
c['deviations'].append(wk)
c=O['cpp-no-other-preference']
sub(c,'notes','The W result has p = 0.088','The means and SDs printed in table S4 alone give F(2,66) = 3.76, p = 0.0285. The W result has p = 0.088')
c['deviations'].append('WKY25 has no row for the SAL-paired compartment at 5 min and is left out of that test. The 30 min table shows its time there was 0 s. In untransformed seconds the WKY 5 min interaction has p = 0.90 without it and 0.85 with it at 0 s.')
# findings
F=r['findings']
sub(F[1],'statement','In WKY8 (saline, fourth) the counts do not add up (USV 4, other 27)','In WKY8 (saline, fourth) the counts do not add up (USV 4, other 27, the same in the OSF table)')
sub(F[7],'statement','but p = 0.0249 (calls, SAL, WKY against W), 0.006 and 0.00081 (distance, first against fourth AMPH) are the uncorrected p-values of these data.',
 'but p = 0.0249 and 0.00019 (calls, WKY against W, SAL and MORPH) are those of uncorrected Student\'s t-tests, where the Methods name Welch tests (0.0250 and 0.00028), and 0.006 and 0.00081 (distance, first against fourth AMPH) are those of uncorrected paired tests.')
F+= [
 dict(kind='other',about='paper',statement='The paper reports the place preference value of WKY25 as missing at 15 min. In its OSF tables this rat has no row for the SAL-paired compartment at 5 min or 15 min, and the 30 min table shows that it first entered that compartment at 1296 s. Its time there was 0 s at both times, which cannot be log-transformed, and not lost. The mean of table S4 for WKY AMPH, drug-paired, 5 min (4.15) includes this rat.'),
 dict(kind='metadata_insufficient',severity='minor',statement='README_USVs.txt gives every call count, distance and velocity the window of 10 to 20 min after administration, for all occasions. This cannot hold for the anticipatory session, which the supplement places in the 10 min before the injection, and the legend of Figure 2 gives 10 min after saline for the basal calls. The files do not say which window those counts cover.',notebook='reproduce_banjac_2025.ipynb',output='finding-readme-window'),
 dict(kind='other',about='paper',statement='Table 2 prints p = 0.002 for the intercept of the trill model after the fourth administration. The model gives 0.022, with the printed odds ratio of 0.09 and the printed AMPH odds ratio, R2 and AIC.'),
]
# verification
rows={}
for l in open('transcripts/banjac-2025/verifier-1-report.md'):
    m=re.match(r'\| ([a-z0-9-]+) \| \**(\w+)\** \| (.*) \|$',l.strip())
    if m and m[1] in O: rows[m[1]]=(m[2],m[3])
assert len(rows)==35
L='The LOG and FAMILY readings are unchanged.'
extra={
 'fig2b-basal-line-by-type-interaction':('(B5) The criteria judge p only, but the conclusions should not imply that these statistics match.','The conclusion says the printed F is not recovered. The notebook now tries untransformed counts, square roots, ln(N + c) and the rats with calls of all three types. None gives both the printed F and the printed means.'),
 'fig3a-wky-fewer-calls-each-treatment':("(B3) The paper's post hoc test was probably Student's t, not Welch's. This strengthens the \"uncorrected\" reading. (B6) I rebuilt the SAL comparison from the summary statistics with 27 in place of 4. The uncorrected LOG b p moves from 0.0250 to about 0.0497, just under 0.05.","Added Student's t-test, which gives 0.02491 and 0.000194 and confirms B3, and corrected the text that called 0.0249 the Welch p. Added the tests with 27 calls for WKY8, where the SAL p is 0.0497. The OSF table has the same total of 4, so the correct value stays unknown. The outcome stays marked as assumed."),
 'calls-wky-first-to-fourth-amph':('(B5) They are 3.71 against 7.51, and F(2,60) = 8.52 against 31.28 or 24.89.','The conclusion says the printed F is not recovered. The notebook now tries untransformed counts (55.31), zero counts dropped (19.75) and six rows dropped to lower F the most (10.01). None gives 8.52.'),
 'calls-morph-no-effect':('(B6) One inconsistent call total is flagged and never tested.','Added the test with 27 calls for WKY8. MORPH against SAL in WKY has uncorrected p = 0.036 (LOG a) and 0.053 (LOG b), and is not significant when corrected (0.11 and 0.16). Outcome unchanged.'),
 'locomotion-morph-no-effect':('(B2) The criterion for that claim fixes the correction, so I keep "reproduced". The conflict must be stated. The W change is a fall, and W SAL falls more, so it looks like habituation and not a morphine effect.','The conclusion, the summary and the notes now state the conflict with the assumption on Figure 3a and that the outcome depends on the correction. The change of the W rats is printed for each treatment (SAL -691 cm, MORPH -406 cm).'),
 'tables3-call-types-under-amph':('(B11) FM counts are wrong on Zenodo in 15 of 216 sessions. The notebook handles this well.','The text now names W23, whose FM count is above its total in both deposits.'),
 'table1-trill-overall-treatment-only':('(B1) Line has likelihood-ratio p = 0.00013, and Wald p = 0.005 without the interaction. The conclusions must say that the reported test is reproduced and that the data contradict the plain statement.','The conclusion and notes now say so, with the likelihood-ratio p of line.'),
 'table1-fm-overall-line-only':('(B1) Likelihood-ratio p for treatment is 6.1e-8. The conclusions must say that the reported test is reproduced and that the data contradict the plain statement.','The conclusion and notes now say so.'),
 'flat-overall-no-predictor':('(B1) Likelihood-ratio p is 3.5e-5 for line and 1.1e-11 for treatment. The conclusions must say that the reported test is reproduced and that the data contradict the plain statement.','The conclusion and notes now say so.'),
 'table2-trill-fourth-treatment':('(B12) Table 2 prints an intercept p of 0.002, where the model gives 0.0217.','The conclusion and notes state the difference, and it is recorded as a finding about the paper.'),
 'trill-first-no-treatment-association':("(B1) Likelihood-ratio p for treatment is 1.8e-10. Fisher's test on W, AMPH against SAL, gives 7e-7. The conclusions must say that the reported test is reproduced and that the data contradict the plain statement.","The conclusion and notes now say so. Added Fisher's test in both lines (W 7e-07, WKY 0.48)."),
 'fm-flat-no-predictor-by-administration':('(B1) Every likelihood-ratio p for line and for treatment is below 0.05. The conclusions must say that the reported test is reproduced and that the data contradict the plain statement.','The conclusion and notes now say so.'),
 'cpp-morph-wky-15min':('(B4) Three of the four variants are significant, and the corrected paired test is not (0.069). I adopted Welch, which the claims file lists first and which matches the independent-samples ANOVA. The notebook needs to state this.','The conclusion states the four variants, the assumption and the reason for it. Added raw rows of the CPP files, all 36 means beside table S4, and the test in seconds with WKY25, whose time was 0 s and not missing. The outcome stays marked as assumed.'),
 'cpp-no-other-preference':("(B7) The W 5 min CPP result is not a loading error. The paper's own table therefore contradicts \"only when first 15 min. were tested\". (B8) One WKY rat is dropped, while the paper reports a missing value only at 15 min. (B9) Drug and side are confounded for AMPH.",'Added the F from the printed means and SDs of table S4 (3.76, p = 0.0285), and all means beside that table. The rat dropped at 5 min is WKY25. It first entered the SAL-paired compartment at 1296 s, and with its time as 0 s the WKY 5 min test in seconds has p = 0.85. The conclusion states the side imbalance of the AMPH rats, which the round 1 package did not show.'),
 'fig6-spt2-wky-less-sucrose':('(B10) Without W8, the printed F = 6.91 is matched by Type I (6.912). (B12) The data suggest W8, W33 and WKY32, which gives 34 W and 35 WKY.','The conclusion already gave the Type I match, and it is a finding about the paper. The data check now names the three rats and the 34 W and 35 WKY rats behind the 63 error df.'),
}
res=[]
for o in r['outcomes']:
    out,why=rows[o['claim']]; assert out==o['outcome']
    d=dict(claim=o['claim'],agrees=True,outcome=out,reason=why,response='No change.')
    if o['claim'] in extra: d['reason']=why+' '+extra[o['claim']][0]; d['response']=extra[o['claim']][1]
    res.append(d)
r['verifications']=[dict(date='2026-12-27',kind='agent',by='Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
 reviewed='Round 1. The first executed notebook with the conclusion cells and the summary removed, the helper module banjac.py and the claims file, with the paper\'s text and the metadata of the Zenodo record. The verifier did not download data or re-run the notebook, and tested helper functions on synthetic data and on tables rebuilt from printed values. It had no attempt record. Its report is transcripts/banjac-2025/verifier-1-report.md.',results=res)]
s=yaml.safe_dump(r,sort_keys=False,allow_unicode=True,width=105)
assert '—' not in s and yaml.safe_load(s)==r
open(P,'w').write(s)
R='entries/banjac-2025/README.md'; t=open(R).read()
def rr(a,b):
    global t
    assert t.count(a)==1,a; t=t.replace(a,b)
rr('A failure to reproduce here may','''"MORPH did not affect locomotor activity" is reproduced with the Bonferroni correction that its criterion fixes. Without it,
W rats move less after the fourth MORPH administration than after the first (p = 0.048).

The claims that treatment or line does not predict trill, FM or flat calls are reproduced by the paper's Wald
tests only. Likelihood-ratio tests of the same models find these effects.

A failure to reproduce here may''')
rr('and FM counts against OSF.','FM counts and call totals against OSF, and the place preference means against the paper\'s table S4.')
open(R,'w').write(t)
E
cp attempts/banjac-2025-01.yaml $TMPDIR/orig.yaml
python $TMPDIR/rec.py && git diff --stat -- attempts entries && git diff attempts | grep '^-' | wc -l
python tools/entry.py all entries/banjac-2025 2>&1 | tail -20
python $TMPDIR/show.py cell-037 cell-104 | grep -n "Student\|table S4\|WKY 5 min"; date -u
```

```
attempts/banjac-2025-01.yaml                    | 718 ++++++++++++++++--------
 entries/banjac-2025/README.md                   |   8 +-
 entries/banjac-2025/reproduce_banjac_2025.ipynb | 327 +++++++++--
 3 files changed, 794 insertions(+), 259 deletions(-)
220
Installed kernelspec registry-banjac-2025 in executed/banjac-2025/.venv/share/jupyter/kernels/registry-banjac-2025
0 error(s)
pass  reproduce_banjac_2025.ipynb  (78 s)
7:  variant, Student's t-test (equal variances), SAL: t = -2.488, df = 46, p = 0.01652, corrected 0.04955
8:  variant, Student's t-test (equal variances), MORPH: t = -3.956, df = 46, p = 0.0002612, corrected 0.0007836
9:  variant, Student's t-test (equal variances), AMPH: t = -7.222, df = 46, p = 4.236e-09, corrected 1.271e-08
16:  variant, Student's t-test (equal variances), SAL: t = -2.319, df = 46, p = 0.02491, corrected 0.07473
17:  variant, Student's t-test (equal variances), MORPH: t = -4.052, df = 46, p = 0.0001936, corrected 0.0005808
18:  variant, Student's t-test (equal variances), AMPH: t = -6.988, df = 46, p = 9.51e-09, corrected 2.853e-08
52:variant, WKY 5 min, untransformed seconds, without WKY25: F(2,64) = 0.10, p = 0.9012
53:variant, WKY 5 min, untransformed seconds, with WKY25 at 0 s: F(2,66) = 0.16, p = 0.8546
54:W, 5 min, from the means and SDs printed in table S4 alone (12 rats per group): F(2,66) = 3.76, p = 0.0285
Sun Dec 27 15:00:19 UTC 2026
```

**Agent**

All checks pass. The README still says the notebook takes under a minute, so I'll correct that and do the final run and style check.

**Agent calls Bash**

```bash
sed -i 's/It takes under a minute\./It takes one to two minutes./' entries/banjac-2025/README.md; sed -i 's/runtime_minutes: 1$/runtime_minutes: 2/' entries/banjac-2025/entry.yaml
grep -nE "—|\brather\b" entries/banjac-2025/{README.md,entry.yaml,banjac.py,reproduce_banjac_2025.ipynb} attempts/banjac-2025-01.yaml
python tools/entry.py all entries/banjac-2025 2>&1 | tail -3
python - <<'E'
import yaml,json,collections
r=yaml.safe_load(open('attempts/banjac-2025-01.yaml'))
print(collections.Counter(o['outcome'] for o in r['outcomes']),[f['kind'] for f in r['findings']][-3:],len(r['verifications'][0]['results']))
n=json.load(open('executed/banjac-2025/reproduce_banjac_2025.ipynb'))
tags={t for c in n['cells'] for t in c['metadata'].get('tags',[])}
print([x['output'] for x in r['findings']+r['outcomes'] if x.get('output') and x['output'] not in tags])
print([u for c in n['cells'] for u in c.get('outputs',[]) if u['output_type']=='error' or u.get('name')=='stderr'])
E
git status --short -- attempts entries claims questions transcripts; date -u
```

```
Installed kernelspec registry-banjac-2025 in executed/banjac-2025/.venv/share/jupyter/kernels/registry-banjac-2025
0 error(s)
pass  reproduce_banjac_2025.ipynb  (102 s)
Counter({'reproduced': 33, 'not_reproduced': 2}) ['other', 'metadata_insufficient', 'other'] 35
[]
[]
 M attempts/banjac-2025-01.yaml
 M entries/banjac-2025/README.md
 M entries/banjac-2025/entry.yaml
 M entries/banjac-2025/reproduce_banjac_2025.ipynb
Sun Dec 27 15:02:28 UTC 2026
```

**Agent**

No outcomes changed. The verifier gave the same outcome as the record on all 35 claims: 33 reproduced (two on a stated assumption) and 2 not reproduced. The final `entry.py all` run had 0 errors and took 102 s. The round is recorded under `verifications` with the verifier's reasons and my responses, and nothing is committed.

## Added to the notebook
- **Unmatched F values (B5):** I tried several variants and none explains the printed values.
  - **3.71 (basal calls):** ln(N + 0.25) gives 3.74, but then the means are not the printed ones.
  - **8.52 (WKY calls):** dropping six rows one at a time, each chosen to lower F the most, only gets it down to 10.01.
- **WKY8's call total (B6):** the OSF table has the same inconsistent counts, so the correct total stays unknown. With 27 calls in place of 4, no outcome changes, but the uncorrected saline p rises from 0.0250 to 0.0497.
- **Student's t-test (B3):** it gives the printed 0.0249 and 0.00019, so the verifier's guess about the paper's test looks right.
- **Place preference (B7, B8):**
  - **Table S4:** all 36 means are now shown beside it, and its printed values alone give F = 3.76, p = 0.0285 for W rats at 5 min.
  - **The rat missing at 5 min:** it is WKY25, which first entered that compartment at 1,296 s. Its time was 0 s, not lost as the paper says.
- **Smaller additions:** a Fisher's test for trills, raw place preference rows, the README's time windows, and the change in distance of W rats by treatment.

## Corrected in the text
- **"No predictor" claims (B1):** the conclusions now say the paper's test is reproduced but the data contradict the plain statement.
- **Morphine and locomotion (B2):** the conclusion now says the outcome depends on the correction its criterion fixes, which conflicts with the assumption used for Figure 3a.
- **Place preference post hoc test (B4):** the reasons for adopting the Welch test are spelled out.
- **My error:** the record called 0.0249 the Welch p-value. The Welch value is 0.0250.

Three findings were added at the end of the list: WKY25's zero, the README's time window, and the Table 2 intercept (printed p = 0.002, the model gives 0.022).

## Not done
- **No reader question:** the verifier found no misreading in the claims file that changes an outcome.
- **Still open:** the time window of the call counts can't be checked because the files hold only counts. Figures 1 to 6 were not supplied, so their significance marks are unchecked.

## End of run

25 turns, 10 minutes, $2.41 at API prices, result: success.
