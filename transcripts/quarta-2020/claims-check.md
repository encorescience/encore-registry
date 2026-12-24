# quarta-2020 · claims-check · run 50974100054

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims; wc paper/*; python tools/claims_check.py claims/quarta-2020.yaml paper/*.txt; grep -n -A40 -i 'reader' docs/protocol.md | head -150
```

**Agent calls Read**

```json
{
 "file_path": "claims/quarta-2020.yaml"
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Quarta, Scaglione, Lucchesi, Sacconi, Allegra Mascaro & Pavone, registered under the
2	# preprint doi:10.1101/2020.01.20.911412 ("A distributed neocortical action map associated with
3	# reach-to-grasp"), whose data are in EBRAINS:C8P7-6X0.
4	#
5	# Provenance. Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
6	# 2026-12-22, protocol as stated in docs/protocol.md (version pilot-20), Reader steps 1 to 4. The
7	# reader has not opened the dataset's data. Its archive title and description were read. Looking
8	# them up in targets/ebrains.json also printed the start of the file list (names and sizes for two
9	# recordings); nothing below was taken from it.
10	#
11	# Text read. The text under paper/ is headed "preprint", but it is the version of record,
12	# "Distributed and Localized Dynamics Emerge in the Mouse Neocortex during Reach-to-Grasp
13	# Behavior", J Neurosci 42(5):777-788, 2 February 2022, doi:10.1523/JNEUROSCI.0762-20.2021. Main
14	# text, Materials and Methods and legends were read in full, with the supplement (Table 1, the
15	# post hoc comparisons the paper cites as Extended Data Fig. 4-1). The PDF pages of Figures 2 to 7
16	# were read for the panels. The preprint's own text was not supplied, so differences between the
17	# versions are not known. Movies 1 to 3 were not supplied; no claim rests on them alone.
18	#
19	# Code read. None. The paper has no code or data availability statement and links no repository.
20	#
[... 887 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 120,185p docs/protocol.md; T=paper/10.1101-2020.01.20.911412.txt; grep -n -i -E 'supplement|^#|=====|page ' $T | head -60; awk 'length>0' $T | head -c 24000; grep -n -A12 '^checks' claims/tingley-2021.yaml claims/celotto-2020.yaml | head -50
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 148,176p docs/protocol.md; T=paper/10.1101-2020.01.20.911412.txt; grep -n -i -E '^#|=====|table 1' $T | head -30; grep -c . $T; sed -n 1,60p $T | cut -c1-600
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -h -A14 '^checks' claims/*.yaml | head -45; grep -n -E '"?data"?|checks|ready' tools/claims_check.py | head -30
```

```
checks:
- date: 2026-12-03
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - Header O1, table7-fig6-group-a. Added reading (e), metrics computed per fold and averaged over the ten folds, which "results from the ten k-folds were then averaged to produce a single estimation" (Data reliability and cross-validation, paragraph 1) allows; the criterion now names O1 a to e.
  - Header O3. Reading (b) named only version 0.19, released after the data collection ended (March 2017); it now names the 2017 releases 0.18 or 0.19.
  - Header O7. The reading asserted from outside the paper that the early-PD cohort of nqmitcsxpd typed at two visits; the paper says nothing of visits. Restated as the open treatment of a subject with more than one recording.
  - Header O8. The mapping put the semicolon and slash among the right-hand keys, while Table 6 says punctuation keys were removed from Group B. The mapping now covers letter keys only, punctuation dropped.
  - Header, standard choices. Folds were fixed as formed without shuffling, called unable to change the outcome; fold assignment can change it, and Pre-processing paragraph 2 says the data were separated randomly. Folds and split are now drawn at random with the stated seeds.
  - table3-all-participants. The statement gives Medium 70 and Severe 24 but expected lacked them; added (Table 3, 10%).
  - table3-analysis-subset. The statement gives 27 female and sidedness 7, 8 and 5 but expected lacked them; added (Table 3, 10%).
  - ensemble-better-than-single-models, lda-improves-accuracy, weight-1-2-optimal. Source cited Data reliability and cross-validation paragraph 3, which is ambiguous with the bulleted list; now the paragraph after the list.
  - abstract-two-groups-combined. Added. The abstract's headline result (96% sensitivity, 97% specificity, AUC 0.98 over both groups) had no claim; how the groups are combined is not said, so mean and pooled readings are named.
--
checks:
- date: 2026-12-08
  kind: agent
 
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 60,330p paper/10.1101-2020.01.20.911412.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 330,620p paper/10.1101-2020.01.20.911412.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 620,1040p paper/10.1101-2020.01.20.911412.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
which pdftoppm; python -c "import fitz;print(fitz.__doc__)"; echo $TMPDIR; cat papers/datasets/quarta-2020.yaml
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import fitz;print(fitz.__doc__)
    ^^^^^^^^^^^
ModuleNotFoundError: No module named 'fitz'
/tmp/claude-1001
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1101/2020.01.20.911412
title: A distributed neocortical action map associated with reach-to-grasp
datasets:
- archive: ebrains
  id: c8p7-6x0
  relation: primary
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t.py <<'E'
import re,collections
L=open('paper/10.1101-2020.01.20.911412.txt').read().split('##### Supplement')[1].split('\n')
D={};A=set()
for i,l in enumerate(L):
    m=re.match(r'(\S+ [LR]) (rest|plan|move) vs (\S+ [LR]) (rest|plan|move)\s*(.*)$',l)
    if m:
        a=m[1]+' '+m[2];b=m[3]+' '+m[4];p=m[5] or L[i+1]
        D[frozenset((a,b))]=float(p);A|={a,b}
print(len(D),len(A)); ar=sorted({x.rsplit(' ',1)[0] for x in A});print(ar,len(ar))
g=lambda a,b:D.get(frozenset((a,b)))
for a in ar: print(a,'rest-move',g(a+' rest',a+' move'),'rest-plan',g(a+' rest',a+' plan'),'plan-move',g(a+' plan',a+' move'))
for a in sorted({x[:-2] for x in ar}): print(a,*(g(a+' L '+s,a+' R '+s) for s in('rest','plan','move')))
for h in 'LR':
  for a in 'MOs RFA MOp CFA RSPd RSPagl'.split(): print(h,a,'vs bfd', g(a+' '+h+' move','SSp-bfd '+h+' move'))
E
python $TMPDIR/t.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1101-2020.01.20.911412.pdf",
 "pages": "5-10"
}
```

Result: not kept, because it reads the paper's text.

**Agent**

Every post hoc value recorded in the file matches the supplement. One thing left to test is which correction the table actually used, and I also need a way to view the figure pages.

**Agent calls Bash**

```bash
cat >> $TMPDIR/t.py <<'E'
print('---')
v=list(D.values());import collections
print('p==1',sum(x==1 for x in v),[(k/10,sum(k/10<=x<(k+1)/10 for x in v if x<1)) for k in range(10)])
# pairs: same diff scale; rest-move etc
E
python $TMPDIR/t.py | sed -n '/---/,$p'
which gs mutool convert magick inkscape chromium google-chrome firefox node libreoffice qpdf; python -c "import pypdfium2" ; python -c "import pypdf;print('pypdf')"; python -c "import PIL,numpy,scipy;print('ok')"; pip download pymupdf -d $TMPDIR/w -q 2>&1 | tail -2; ls $TMPDIR/w
```

```
---
p==1 1368 [(0.0, 3266), (0.1, 78), (0.2, 61), (0.3, 43), (0.4, 38), (0.5, 40), (0.6, 40), (0.7, 40), (0.8, 51), (0.9, 126)]
/usr/bin/chromium
/usr/bin/google-chrome
/usr/bin/firefox
/opt/hostedtoolcache/node/22.24.0/x64/bin/node
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdfium2
ModuleNotFoundError: No module named 'pypdfium2'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdf;print('pypdf')
    ^^^^^^^^^^^^
ModuleNotFoundError: No module named 'pypdf'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import PIL,numpy,scipy;print('ok')
    ^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'PIL'
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python -m venv v && v/bin/pip install -q pymupdf scipy numpy 2>&1 | tail -1; mkdir -p img; cat > r.py <<'E'
import fitz
R='paper/'
d=fitz.open(R+'10.1101-2020.01.20.911412.pdf')
for p in (4,5,6,7,8,9): d[p].get_pixmap(dpi=200).save(f'img/p{p+1}.png'); print(p+1,d[p].rect)
E
v/bin/python r.py
cat > q.py <<'E'
exec(open('t.py').read().split("print(len(D)")[0].replace("open('paper","open('paper"))
import numpy as np
from scipy.stats import studentized_range as S,norm
from scipy.optimize import least_squares
names=sorted(A);ix={n:i for i,n in enumerate(names)}
qs=np.linspace(0.5,12,400);ps=S.sf(qs,102,np.inf)
tk=lambda p:np.interp(-p,-ps,qs)/2**.5
bf=lambda p:norm.isf(p/5151/2)
for nm,f in(('tukey',tk),('bonf',bf)):
    P=[(ix[a],ix[b],f(p)) for (k,p) in D.items() if 1e-6<p<.99 for a,b in[tuple(k)]]
    i,j,z=map(np.array,zip(*P));best=None
    # start from ordering: iterative sign
    m=np.array([dict(rest=0,plan=6,move=14)[n.split()[-1]] for n in names],float)+np.random.default_rng(0).normal(0,.5,102)
    for t in range(500):
        s=np.sign(m[i]-m[j]);Am=np.zeros((len(z)+1,102));r=np.arange(len(z));Am[r,i]=1;Am[r,j]=-1;Am[-1]=1
        m2=np.linalg.lstsq(Am,np.r_[s*z,0],rcond=None)[0]
        if np.allclose(m,m2):break
        m=m2
    res=abs(m[i]-m[j])-z
    print(nm,len(z),'rms',res.std(),'med',np.median(abs(res)))
    d1=[abs(m[ix[a]]-m[ix[b]]) for k,p in D.items() if p==1 for a,b in[tuple(k)]]
    print(' max |d| among p=1',max(d1),'expected bound',f(.995))
E
v/bin/python q.py
```

Result: not kept, because it reads the paper's text.

**Agent**

The additivity fit got stuck in a poor starting point, so I'm giving it a better one. I'm also opening the figure pages.

**Agent calls Bash**

```bash
cd $TMPDIR && sed -i 's/^    m=np.array(\[dict.*$/    Z=np.zeros((102,102))\n    for (k,p) in D.items():\n        a,b=[ix[x] for x in k];Z[a,b]=Z[b,a]=0.5 if p==1 else min(f(max(p,1e-9)),8)\n    J=np.eye(102)-1\/102;w,V=np.linalg.eigh(-J@Z**2@J\/2);m=V[:,-1]*w[-1]**.5/' q.py && time timeout 60 v/bin/python q.py; cd - >/dev/null
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p5.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p7.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p8.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p9.png"
}
```

```
tukey 1282 rms 1.0640183096575573 med 0.2703170075587651
 max |d| among p=1 6.437849165738442 expected bound 2.6304585623147725
bonf 1282 rms 1.068845831084085 med 0.22851341718164297
 max |d| among p=1 6.586687650146736 expected bound 3.727789807455882

real	0m1.460s
user	0m2.778s
sys	0m0.096s
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p10.png"
}
```

Result: no output.

## Prompt

[Image: original 1625x2175, displayed at 1494x2000. Multiply coordinates by 1.09 to map to original image.]

Result: no output.

**Message**

[Image: original 1625x2175, displayed at 1494x2000. Multiply coordinates by 1.09 to map to original image.]

Result: no output.

**Message**

[Image: original 1625x2175, displayed at 1494x2000. Multiply coordinates by 1.09 to map to original image.]

Result: no output.

**Message**

[Image: original 1625x2175, displayed at 1494x2000. Multiply coordinates by 1.09 to map to original image.]

Result: no output.

**Message**

[Image: original 1625x2175, displayed at 1494x2000. Multiply coordinates by 1.09 to map to original image.]

**Agent calls Bash**

```bash
cat > $TMPDIR/z.py <<'E'
import pymupdf as f
d=f.open('paper/10.1101-2020.01.20.911412.pdf')
d[6].get_pixmap(dpi=500,clip=f.Rect(40,238,325,405)).save('/tmp/claude-1001/img/z4b.png')
E
$TMPDIR/v/bin/python $TMPDIR/z.py
cat > $TMPDIR/q2.py <<'E'
exec(open('/tmp/claude-1001/q.py').read().split("for nm,f in")[0])
from itertools import combinations
for st in('move',):
  N=[n for n in names if n.endswith(st)];n=len(N)
  for nm,f in(('tukey',tk),('bonf',bf)):
    # order by profile: anchor at SSp-ll R (top) with visible p's; try many random/greedy starts
    best=None;P=[(a,b,f(D[frozenset((N[a],N[b]))])) for a,b in combinations(range(n),2) if 1e-7<D[frozenset((N[a],N[b]))]<.99]
    i,j,z=map(np.array,zip(*P));A2=np.zeros((len(z)+1,n));r=np.arange(len(z));A2[r,i]=1;A2[r,j]=-1;A2[-1]=1
    Z=np.array([[0 if a==b else (0 if D[frozenset((N[a],N[b]))]==1 else min(f(max(D[frozenset((N[a],N[b]))],1e-9)),7)) for b in range(n)] for a in range(n)])
    J=np.eye(n)-1/n;w,V=np.linalg.eigh(-J@Z**2@J/2);m0=V[:,-1]*w[-1]**.5
    for s0 in range(300):
      m=m0+np.random.default_rng(s0).normal(0,.8,n)*(s0>0)
      for t in range(60):
        s=np.sign(m[i]-m[j]);m2=np.linalg.lstsq(A2,np.r_[s*z,0],rcond=None)[0]
        if np.allclose(m,m2):break
        m=m2
      res=abs(m[i]-m[j])-z
      if best is None or res.std()<best[0]: best=(res.std(),abs(res).max(),m)
    m=best[2];d1=max(abs(m[a]-m[b]) for a,b in combinations(range(n),2) if D[frozenset((N[a],N[b]))]==1)
    print(st,nm,len(z),'rms %.3f max %.3f'%best[:2],'max d at p=1 %.2f bound %.2f'%(d1,f(.995)))
E
time timeout 60 $TMPDIR/v/bin/python $TMPDIR/q2.py
grep -n -B2 -A8 'p_relation' schemas/claims.schema.json; grep -n -A25 '"checks"' schemas/claims.schema.json
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/z4b.png"
}
```

Result: not kept, because it reads the paper's text.

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR; time timeout 60 v/bin/python q2.py; cd - >/dev/null; git status --short
```

```
move tukey 237 rms 0.004 max 0.021 max d at p=1 2.62 bound 2.63
move bonf 237 rms 0.292 max 0.904 max d at p=1 2.80 bound 3.73

real	0m1.889s
user	0m2.446s
sys	0m0.099s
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

**Agent calls Bash**

```bash
cd $TMPDIR; cat > q3.py <<'E'
exec(open('q2.py').read().split("    m=best[2];d1")[0].replace("(('tukey',tk),('bonf',bf))","(('tukey',tk),)"))
pos=dict(zip(N,best[2]))
if pos['MOp L move']<pos['SSp-bfd L move']: pos={k:-v for k,v in pos.items()}
g=lambda a,b:D[frozenset((a,b))]
grid=np.arange(-30,15,.01)
for st in('plan','rest'):
  known=list(pos)
  for n in [x for x in names if x.endswith(st)]:
    v=[(pos[k],f(g(n,k)) ) for k in known if 1e-7<g(n,k)<.99]
    if len(v)<4: print('few',n,len(v));continue
    a,z=map(np.array,zip(*v));e=np.median(abs(abs(grid[:,None]-a)-z),1);pos[n]=grid[e.argmin()]
for s,t in combinations_with_replacement(('rest','plan','move'),2) if 0 else [('rest','plan'),('plan','move'),('rest','move'),('rest','rest'),('plan','plan')]:
  for kind in('same','diff'):
    r=[abs(pos[a]-pos[b])-f(p) for k,p in D.items() if 1e-7<p<.99 for a,b in[tuple(k)] if a in pos and b in pos and {a.split()[-1],b.split()[-1]}=={s,t} and (a.rsplit(' ',1)[0]==b.rsplit(' ',1)[0])==(kind=='same')]
    if r: print(s,t,kind,len(r),'median abs err %.3f'%np.median(np.abs(r)))
E
timeout 60 v/bin/python q3.py; cd - >/dev/null
```

```
rest plan same 24 median abs err 0.004
rest plan diff 668 median abs err 0.003
plan move same 15 median abs err 0.003
plan move diff 330 median abs err 0.003
rest move diff 24 median abs err 0.002
plan plan diff 139 median abs err 0.005
```

**Agent**

The whole table is Tukey's HSD over 102 cells with a single standard error, within areas and between them. Now I'll make the corrections.

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
P='claims/quarta-2020.yaml';s=open(P).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
r("""# 113); the post hoc test (Tukey's HSD in the Methods, Bonferroni in the Results); the baseline and
""","""# 113); the post hoc test (Tukey's HSD in the Methods, Bonferroni in the Results; see below); the
# contralateral CFA's late peak in the text against its middle rank in Figure 4B; the baseline and
""")
r("""# Tolerances. A mean""","""# Post hoc test. The supplement's table does not name its test, but its adjusted p-values identify it.
# Turned back into distances between cell means, they are additive along one axis (median error 0.005
# standard errors or less, within and between areas) under Tukey's HSD over its 102 cells (34 areas x
# 3 windows) with one standard error for all pairs. A Bonferroni correction over the 5151 pairs does
# not fit (rms error 0.29 against 0.004 on the pairs of move cells). The table, which the Results cite
# for all pairwise comparisons, is therefore Tukey's HSD, as the Methods say, with one pooled error
# term. That test decides the post hoc claims; Bonferroni (Results) is a variant.
#
# Tolerances. A mean""")
# vigorous
r("""    p: 7.0e-08
  criterion""","""    p: 7.0e-08
"""+"".join(f"""  - about: {a} against SSp-bfd {a[-1]}, move window
    test: pairwise post hoc comparison after two-way mixed-model ANOVA (supplement, Table 1)
    p: {p}
""" for a,p in [("RSPd L","5.8e-08"),("RSPagl L","0.053"),("MOs R","0"),("MOp R","0.0019"),("CFA R","5.4e-05"),("RSPd R","0.0017"),("RSPagl R","0.34")])+"  criterion")
r("""only some of the five exceed it in each hemisphere. RSPagl is reported too.""","""only some of the five exceed it in each hemisphere. The five are those the Figure 3 legend lists as
    increased, with the SSp-bfd increased "to a lesser extent". RSPagl, the other retrosplenial area,
    is not in that list or in the panels and does not differ from SSp-bfd in the supplement's table,
    so it is reported but does not decide.""")
r("""fig4c-anova-window-area at adjusted p < 0.05. The sentence""","""fig4c-anova-window-area (Tukey's HSD, see the header) at adjusted p < 0.05. The sentence""")
r("""the traces of Figures 3 and 4); both are readings. The signal is the trace averaged over
    the 78 successful RtGs, or single movements (D5 in the header); under the second an area counts
    when its mean over movements of the crossing statistic passes, and the fraction of movements
    that cross is shown. Reproduced when all 44 areas pass under a reading.""","""the traces of Figures 3 and 4); both are readings. The signal is the trace averaged over
    the 78 successful RtGs, as in Figure 4A and 4B. On single movements (D5 in the header) the paper
    gives no rule for turning crossings into one verdict per area, so the fraction of movements that
    cross is shown for each area and does not decide. Reproduced when all 44 areas pass under a
    reading of the window.""")
r("""    Partially reproduced when only the first part, or only the second, holds.
""","""    Partially reproduced when only the first part, or only the second, holds. Figure 4B, right, does
    not bear out the text on the CFA. It ranks CFA_R 21st of the 44 and CFA_L 32nd, and MOp, MOs_R and
    RFA_R are among the latest areas. The text is followed; the full ranking and CFA_L are shown.
""")
r("""< 0.05. The paper names two post hoc procedures, (a) Bonferroni (Results) and (b) Tukey's HSD
    (Methods). The supplement's table has 5151 comparisons, all pairs of 34 areas by 3 windows; the
    ANOVA has 44 areas. The family is read as all pairs of the table's 102 cells, or of all 132
    cells.""","""< 0.05. The test is Tukey's HSD (Methods), which the supplement's p-values follow (header);
    Bonferroni (Results) is a variant. The supplement's table has 5151 comparisons, all pairs of 34
    areas by 3 windows; the ANOVA has 44 areas. The family is read as (a) all pairs of the table's 102
    cells, which its p-values fit, or (b) all pairs of the 132 cells of the ANOVA.""")
r("""The same post hoc comparisons and readings (Bonferroni or Tukey's HSD; 34 or 44 areas) as
    fig4c""","""The same post hoc test and readings (Tukey's HSD; 34 or 44 areas) as
    fig4c""")
r("""0.05. The Results name Bonferroni for this test, so it decides; Tukey's HSD (Methods) is a
    variant.""","""0.05. The p-values behind the finding are the supplement's, which are Tukey's HSD over the 102
    cells of its 34 areas (header; Methods), so that test decides. Bonferroni, named in the Results,
    and the family of all 44 areas are variants.""")
r("""dendrogram, as the panels and inset of Figure 5 agree.""","""dendrogram. In Figure 5 the last merges of the three panels (about 7.9, 3.4 and 11) follow the
    inset (about 7.8, 2.8 and 10.6), though not exactly.""")
r("""- id: fig2e-contralateral-bias""","""- id: fig2ab-late-rostrolateral-increase
  statement: >-
    In successful RtGs, the later phase of the movement (after 0.48 s) is characterized by an increase
    in activity in the rostro-lateral regions of both hemispheres.
  source: Results, Neural activity increases across several areas, paragraph 1; Figure 2A and 2B
  quote: >-
    phases of movement activity are characterized by an increase in neural activity in the rostro-lateral
    regions of both hemispheres.
  criterion: >-
    Average images of the 78 successful RtGs. The late phase is 0.5 to 1 s, the last window of Figure
    2A. No test is reported, the comparison is not stated and the rostro-lateral regions are not
    listed; read from the outlines of Figure 2B as MOp, SSp-ul, SSp-un, SSp-n and SSp-m, as in
    fig2g-errors-no-lateral-spread, which is an assumption. Readings of the increase, (a) against the
    preceding window of Figure 2A (0 to 0.5 s); (b) against rest (-2 to -1.5 s). Reproduced when the
    mean DF/F0 over these areas is higher in the late phase in both hemispheres. When the readings
    differ, (a) is adopted, as an assumption, since the text contrasts the late phase with the earlier
    one. Partially reproduced when it holds in one hemisphere only.
- id: fig2e-contralateral-bias""")
r("""- id: fig6-kinematics
""","""- id: fig5-seed-anticorrelated-networks
  statement: >-
    The seed-pixel analysis shows two anticorrelated networks emerging across both hemispheres during
    grasp.
  source: Figure 5 legend; Figure 5, bottom right insets
  quote: >-
    This analysis also highlights that during the grasp phase two anticorrelated networks emerge across
    both hemispheres.
  criterion: >-
    The seed maps of fig5-seed-pixel-agrees (same seeds and readings) in the grasp window (0.4 to 0.9
    s) and the onset window. The legend does not name the two networks and gives no test or size. In
    the insets the SSp-m seed's map is negative over much of the caudal and medial cortex of both
    hemispheres and positive around the snout areas. Reproduced when, for the SSp-m seed, the grasp
    map has negative correlations in both hemispheres and positive ones in both, and the share of
    negative pixels is larger than at onset. Partially reproduced when this holds in one hemisphere
    only. The share of negative pixels is shown for all four seeds and three windows.
- id: fig6-kinematics
""")
s=s.rstrip('\n')+"""
checks:
- date: 2026-12-22
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header, post hoc test. Added what the supplement's p-values show. They fit Tukey's HSD over the table's 102 cells with one standard error and do not fit Bonferroni, so Tukey's HSD (Methods) decides the post hoc claims.
  - fig4c-no-premove-increase-few-areas. Bonferroni decided this claim of absence; the p-values behind the finding are Tukey's HSD, which now decides, with Bonferroni as a variant.
  - fig4c-rest-to-move-increase, fig4c-rest-to-premove-increase, fig3-homologous-areas-comparable. Post hoc test set to Tukey's HSD for the same reason; the 34-area and 44-area families stay as readings in the first two.
  - fig3cd-vigorous-and-modest-areas, statistics. Only two favourable left-hemisphere comparisons were recorded; added others from the same table, among them RSPagl, which does not differ from SSp-bfd (0.053 L, 0.34 R).
  - fig3cd-vigorous-and-modest-areas, criterion. Now says where the five areas come from (Figure 3 legend) and why RSPagl does not decide.
  - fig4a-all-areas-movement-associated, criterion. The single-movement reading used an average "crossing statistic" that is not in the paper; removed. The fraction of movements that cross is shown and does not decide.
  - fig4b-peak-after-onset, criterion, and header. Added that Figure 4B ranks CFA_R 21st of 44 and CFA_L 32nd, against the text's late contralateral CFA.
  - fig5-ward-distance-lowest-at-onset, criterion. It said the panels and inset of Figure 5 agree on the Ward distance; they agree only roughly (onset about 3.4 against 2.8), now stated.
  - fig2ab-late-rostrolateral-increase. Added; the Results state this finding and no claim covered it.
  - fig5-seed-anticorrelated-networks. Added; the Figure 5 legend states this finding and no claim covered it.
  - Not settled. The ANOVA's degrees of freedom imply 44 areas while the supplement's table has 34; the paper does not explain the five missing pairs of areas.
  - Not settled. The interaction is printed as p at or below 0.0001, which the schema cannot record; it stays as "<", with the printed form in the criterion.
  - Not settled. The correlation coefficient of Figure 7 is not named, and its adjusted p-values fit Bonferroni over 44 areas although the legend names Benjamini-Hochberg; the readings in fig7a-only-eight-areas stand.
  - Not settled. Figure 6D does not match the printed mean distance (54.54 mm), and the number of error RtGs is 117 or 113; both are noted at their claims.
"""
open(P,'w').write(s)
E
python $TMPDIR/e.py && python tools/claims_check.py claims/quarta-2020.yaml paper/10.1101-2020.01.20.911412.txt
grep -nE '—|–|\brather\b' claims/quarta-2020.yaml
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/quarta-2020.yaml'))
print(len(c['claims']),all(isinstance(x,str) for x in c['checks'][0]['changes']),type(c['checks'][0]['date']))
E
git status --short claims; git diff --stat; python -c "
exec(open('$TMPDIR/t.py').read().split('print(len(D)')[0])
for a in ['RSPd L','RSPagl L','MOs R','MOp R','CFA R','RSPd R','RSPagl R']: print(a,D[frozenset((a+' move','SSp-bfd '+a[-1]+' move'))])"
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker:** `claims/quarta-2020.yaml: 34 claims, 33 quotes, 39 statistical values, 0 problems`. There were 32 claims before.

**Ready: yes.** The entry is under `checks`. Only the claims file was changed, and nothing was committed.

I checked the text, the supplement and Figures 2, 4, 5, 6 and 7. Figures 1 and 3 I checked only through their legends and the text.

## Changes by claim
- **Header, post hoc test:** the paper names two tests, Bonferroni in the Results and Tukey's HSD in the Methods. I worked backwards from the supplement's p-values. They fit Tukey over its 102 cells almost exactly (rms error 0.004) and do not fit Bonferroni (0.29).
- **`fig4c-no-premove-increase-few-areas`:** Bonferroni decided this claim of no difference. Tukey now decides, and Bonferroni is a variant.
- **`fig4c-rest-to-move-increase`, `fig4c-rest-to-premove-increase`, `fig3-homologous-areas-comparable`:** also set to Tukey.
- **`fig3cd-vigorous-and-modest-areas`:**
  - Only two favourable left-side comparisons were recorded. I added seven, including RSPagl, which does not differ from SSp-bfd (p = 0.053 left, 0.34 right).
  - The criterion now says why RSPagl does not decide.
- **`fig4a-all-areas-movement-associated`:** removed an averaged "crossing statistic" that is not in the paper.
- **`fig4b-peak-after-onset`:** now notes that Figure 4B contradicts the text. The contralateral CFA ranks 21st of 44 for time to peak, and the ipsilateral CFA 32nd.
- **`fig5-ward-distance-lowest-at-onset`:** the panels and inset of Figure 5 agree only roughly, and the claim now says so.
- **Added `fig2ab-late-rostrolateral-increase`:** activity rises late in the rostro-lateral regions of both hemispheres. The paper does not list these regions, so the grouping is marked as an assumption.
- **Added `fig5-seed-anticorrelated-networks`:** two anticorrelated networks emerge during grasp.

## Still open
- The ANOVA's degrees of freedom imply 44 areas, but the supplement's table has 34. The paper does not explain this.
- The interaction is printed as p ≤ 0.0001. The schema has no "≤", so it is stored as "<" and noted in the criterion.
- Figure 7 never names its correlation coefficient. Its adjusted p-values fit Bonferroni, though the legend says Benjamini-Hochberg. The claims keep both readings.
- Figure 6D does not match the printed mean distance (54.54 mm).
- The number of error reaches is 117 in the Methods and 113 in the Figure 2 legend.

## End of run

30 turns, 3 minutes, $1.49 at API prices, result: success.
