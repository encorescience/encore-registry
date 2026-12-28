# lecca-2020 · claims-check · run 52075796589

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims; wc paper/*.txt claims/lecca-2020.yaml; for t in paper/*.txt; do python tools/claims_check.py claims/lecca-2020.yaml $t; done
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
}
```

Result: not kept, because it reads the paper's text.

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
 "file_path": "claims/lecca-2020.yaml"
}
```

```
1	# Claims for Lecca et al. (2020), "Heterogeneous Habenular Neuronal Ensembles during Selection
2	# of Defensive Behaviors", Cell Reports 31, 107752, on ZENODO:7735944.
3	#
4	# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub
5	# Actions"), 2026-12-27, protocol as stated in docs/protocol.md.
6	#
7	# Text read: the version of record as served by Europe PMC (PMC7296347, open access JATS,
8	# flattened), with its Results, figure legends, Discussion and STAR Methods; Document S1
9	# (Figures S1 to S4 and their legends); and Document S2 (the article PDF with the supplement).
10	# The pages with Figures 1 to 4 and S2 to S4 were viewed. Videos S1 to S4 were not.
11	#
12	# Code: the paper links no analysis code. Its availability statement says that "The dataset and
13	# code supporting the current study have not been yet deposited in a public repository". The key
14	# resources table links CNMF-E (github.com/zhoupc/cnmf_e, a general tool used on "a subset of
15	# data" as a comparison whose result is not reported) and gives "N/A" for the clustering
16	# algorithm of Namboodiri et al. (2019). No repository was read. The clustering follows
17	# Namboodiri et al. (2019), a separate paper that was not under paper/ and was not read.
18	#
19	# What the reader knew of the dataset: its title and description on Zenodo, which repeat the
20	# paper's title and summary. No file, file name or value was looked at.
[... 1122 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; for f in *.pdf; do pdfinfo $f | grep Pages; done; awk 'length>0' *.txt | grep -n -i -E "^(introduction|results|discussion|star|references|supplement|key resources)" | head -30
```

```
/bin/bash: line 1: pdfinfo: command not found
/bin/bash: line 1: pdfinfo: command not found
162:Supplemental Information can be found online at https://doi.org/10.1016/j.celrep.2020.107752 .
191:Supplemental Information
846:Start moving
950:INTRODUCTION
1012:RESULTS
1184:DISCUSSION
1394:STAR+METHODS
1413:SUPPLEMENTAL INFORMATION
1414:Supplemental Information can be found online at https://doi.org/10.1016/j.
1438:REFERENCES
1598:STAR+METHODS
1599:KEY RESOURCES TABLE
1822:Supplemental Information
2477:Start moving
```

**Agent calls Bash**

```bash
sed -n 1,420p paper/*.txt | grep -v '^\s*$' | cut -c1-6000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd ..; sed -n 1,330p paper/*.txt | grep -v '^\s*$'
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 330,1130p paper/*.txt | grep -v '^\s*$'
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  which pdftoppm mutool; python -c "import fitz; print(fitz.__doc__)"; python -c "import pypdfium2"; ls claims/*.yaml | head -2; grep -l "^checks:" claims/*.yaml | head -3; sed -n '/^checks:/,$p' $(grep -l "^checks:" claims/*.yaml | head -1)
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import fitz; print(fitz.__doc__)
    ^^^^^^^^^^^
ModuleNotFoundError: No module named 'fitz'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdfium2
ModuleNotFoundError: No module named 'pypdfium2'
claims/adams-2017.yaml
claims/agarwal-2018.yaml
claims/adams-2017.yaml
claims/agarwal-2018.yaml
claims/aimon-2019.yaml
checks:
- date: 2026-12-03
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
[... 12 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ee0e91a5-da4d-4e7c-bb9b-4bc32888f150/tool-results/bnr9zrywb.txt",
 "allow_large": true
}
```

```
1	DOI: 10.1016/j.celrep.2020.107752
2	Version: as served by europe_pmc
3	Source: europe_pmc (PMC7296347, open access JATS)
4	Stored: 2026-12-08
5	Extracted: JATS XML flattened
6	------------------------------------------------------------------------
7	Heterogeneous Habenular Neuronal Ensembles during Selection of Defensive Behaviors
8	## Summary
9	Optimal selection of threat-driven defensive behaviors is paramount to an animal’s survival. The lateral habenula (LHb) is a key neuronal hub coordinating behavioral responses to aversive stimuli. Yet, how individual LHb neurons represent defensive behaviors in response to threats remains unknown. Here, we show that in mice, a visual threat promotes distinct defensive behaviors, namely runaway (escape) and action-locking (immobile-like). Fiber photometry of bulk LHb neuronal activity in behaving animals reveals an increase and a decrease in calcium signal time-locked with runaway and action-locking, respectively. Imaging single-cell calcium dynamics across distinct threat-driven behaviors identify independently active LHb neuronal clusters. These clusters participate during specific time epochs of defensive behaviors. Decoding analysis of this neuronal activity reveals that some LHb clusters either predict the upcoming selection of the defensive action or represent the selected action. Thus, heterogeneous neuronal clusters in LHb predict or reflect the selection of distinct threat-driven defensive behaviors.
10	Keywords: lateral habenula, defensive behaviors, calcium imaging, cluster analysis
11	## Introduction
12	When facing an external threat, animals select from a repertoire of innate behavioral responses, ranging from escape (runaway) to immobile-like (action-locking) strategies ( Evans et al., 2019 ). These behaviors ultimately increase individual survival, rely on the external environment, and can be adopted by the same animal ( Blanchard et al., 2011 , De Franceschi et al., 2016 , Eilam, 2005 ). The detection of a 
[... 157 more lines not kept]
```

**Agent calls Bash**

```bash
ls paper -la; python -c "import pypdf" ; python -c "import scipy, numpy; print(scipy.__version__)"; which gs mutool qpdf convert uv; pip --version
```

```
total 37512
drwxr-xr-x  3 runner runner     4096 Dec 27 07:45 .
drwxr-xr-x 20 runner runner     4096 Dec 27 07:45 ..
drwxr-xr-x  3 runner runner     4096 Dec 27 07:45 .claude
-rw-r--r--  1 runner runner 17447565 Dec 27 07:45 10.1016-j.celrep.2020.107752.supp-mmc1.pdf
-rw-r--r--  1 runner runner 20807508 Dec 27 07:45 10.1016-j.celrep.2020.107752.supp-mmc6.pdf
-rw-r--r--  1 runner runner   142257 Dec 27 07:45 10.1016-j.celrep.2020.107752.txt
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdf
ModuleNotFoundError: No module named 'pypdf'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import scipy, numpy; print(scipy.__version__)
    ^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'scipy'
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
pip 26.3.1 from /opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/pip (python 3.13)
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.celrep.2020.107752.supp-mmc6.pdf",
 "pages": "4-7"
}
```

Result: not kept, because it reads the paper's text.

**Agent**

Rendering the figures and checking the file's arithmetic claims.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/v && cd $TMPDIR/v && uv venv -q e && uv pip install -q --python e/bin/python pymupdf scipy numpy 2>&1 | tail -3
R=
cat > r.py <<'E'
import fitz,sys,os
o=sys.argv[2]
d=fitz.open(sys.argv[1]+"/paper/10.1016-j.celrep.2020.107752.supp-mmc6.pdf")
print(len(d))
for i,p in enumerate(d):
    t=p.get_text()[:80].replace("\n"," ")
    print(i+1,t)
    p.get_pixmap(dpi=170).save(f"{o}/p{i+1}.png")
E
e/bin/python r.py $R $PWD
cat > s.py <<'E'
import numpy as np
from scipy import stats as S
c=lambda t:S.chi2_contingency(t,correction=False)[:3]
R=[4,7,8,10,11,9,3,4];A=[0,0,0,2,0,6,3,12]
print("1D",c([R,A]))
x=np.arange(3,11)/10;pr=np.array(R)/(np.array(R)+A)
print("r",S.pearsonr(x,pr))
print("S1A",c([[20,21],[36,2]]));print("S2D",c([[6,4,18],[19,9,0]]))
print("2D",c([[30,12,3],[10,8,27]]))
print("S3F",c([[10,4,1],[13,2,0],[7,6,2]]),c([[3,2,10],[5,2,8],[2,4,9]]))
print("S4G",c([[9,48],[83,108]]))
r=-.208;n=248;t=r*np.sqrt((n-2)/(1-r*r));print("rp",2*S.t.sf(abs(t),n-2))
n=[26,30,22,33,28,35,29,45]
T=[[.44,.12,2.54,1.20,.35,2.58,.78,1.94],[6.62,5.03,4.16,4.20,2.07,-.19,2.25,4.33],[3.13,8.66,2.99,4.43,3.27,-2.44,2.42,1.67]]
P=[[.755,.907,.0299,.296,.797,.0263,.528,.0791],[2.87e-7,4.07e-5,5.35e-4,3.39e-4,.0654,.443,.0454,1.89e-4],[7.78e-3,1.18e-10,.0112,1.89e-4,5.67e-3,.984,.0322,.131]]
for name,f in [("2n-2 two",lambda t,k:2*S.t.sf(abs(t),2*k-2)),("247 two",lambda t,k:2*S.t.sf(abs(t),247)),("n-1 two",lambda t,k:2*S.t.sf(abs(t),k-1)),("2n-2 one",lambda t,k:S.t.sf(t,2*k-2))]:
    p=np.array([[f(t,k) for t,k in zip(row,n)] for row in T])
    q=S.false_discovery_control(p.ravel()).reshape(3,8);print(name);print(np.array2string(q,precision=3))
print("printed");print(np.array(P))
for name,df in [("494",494),("247",247)]:
    print(df,S.false_discovery_control([2*S.t.sf(t,df) for t in (3.23,9.37,7.54)]))
for tt,df in [(0.53,77),(5.29,77),(2.10,77),(1.348,77),(.066,67),(2.87,49),(2.54,24),(1.28,20),(7.35,20),(1.19,18),(3.61,18),(1.303,31),(.094,10),(.794,10),(.561,8),(1.5,8),(1.05,14),(.45,14)]:
    print(tt,df,round(2*S.t.sf(tt,df),4))
# RM anova with GG eps for various
for lab,F,k,ntr,p in [("2Brun",40.5,71,56,1e-4),("2Bal",3.122,71,23,.033),("S2Crun",5.79,52,51,.008),("S2Cal",10.12,52,18,.0003),("S2Efr",.671,51,26,.502),("S2Eov",10.15,51,25,.0005),("S2Lr",2,71,21,.074),("S2Lal",3.347,71,12,.269)]:
    ps=[S.f.sf(F,e*(k-1),e*(k-1)*(ntr-1)) for e in (1/(k-1),2/(k-1),.05,.1,1)]
    print(lab,p,np.round(ps,5))
# which df factorisations
for d,ns in [(3850,56),(1540,23),(2550,51),(867,18),(1250,26),(2250,25),(1400,21),(770,12)]:print(d,ns,d/(ns-1))
# speed/auc t
def t2(m1,s1,m2,s2):return (m1-m2)/np.hypot(s1,s2)
print("welch-ish 2B",t2(26.14,6.56,3.05,5.0),"S2E",t2(1.97,.42,.53,.27),"1Edur",t2(9.58,2.37,1.52,.14))
E
e/bin/python s.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/v; cat > c.py <<'E'
import fitz,sys
d=fitz.open(sys.argv[1]+"/paper/10.1016-j.celrep.2020.107752.supp-mmc6.pdf")
for i in (2,3,4,5,15,19):
    p=d[i]
    print("PAGE",i+1,p.rect)
    if i in(3,4,5): 
        for b in p.get_text("blocks"):
            t=b[4].replace("\n"," ")
            if len(t)<60: print([round(v) for v in b[:4]],t)
E
e/bin/python c.py  2>/dev/null | head -150; echo $PWD; ls
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/p4.png"
}
```

Result: not kept, because it reads the paper's text.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/p16.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/p20.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/p5.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/p6.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/p7.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/p18.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/v; cat > d.py <<'E'
import numpy as np
from scipy import stats as S
print([2*S.false_discovery_control([2*S.t.sf(t,494) for t in (3.23,9.37,7.54)])])
def eps_for(F,k,n,p):
    from scipy.optimize import brentq
    g=lambda e:S.f.sf(F,e*(k-1),e*(k-1)*(n-1))-p
    try:return brentq(g,1/(k-1),1)*(k-1)
    except Exception as e:return None
for a in [("2B al",3.122,71,23,.033),("S2C run",5.79,52,51,.008),("S2C al",10.12,52,18,.0003),("S2E fr",.671,51,26,.502),("S2E ov",10.15,51,25,.0005),("S2L run",2,71,21,.074),("S2L al",3.347,71,12,.269)]: print(a,"GG df",eps_for(*a[1:]))
E
e/bin/python d.py
```

```
[array([2.64073472e-03, 1.55195563e-18, 6.80500435e-13])]
('2B al', 3.122, 71, 23, 0.033) GG df 2.925642812307318
('S2C run', 5.79, 52, 51, 0.008) GG df 1.5816851491733646
('S2C al', 10.12, 52, 18, 0.0003) GG df 2.063646238586199
('S2E fr', 0.671, 51, 26, 0.502) GG df 1.8110984162947503
('S2E ov', 10.15, 51, 25, 0.0005) GG df 1.7036221720341052
('S2L run', 2, 71, 21, 0.074) GG df 5.761997750529254
('S2L al', 3.347, 71, 12, 0.269) GG df None
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/v/ed.py <<'E'
import sys
f=sys.argv[1]; s=open(f).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
r('''#     degrees of freedom: they equal 70 x (trials - 1) in Figures 2B and S2L (71 time points) and
#     51 x (trials - 1) in Figure S2C (52 time points).''','''#     degrees of freedom: they equal 70 x (trials - 1) in Figures 2B and S2L (71 time points),
#     51 x (trials - 1) in Figure S2C (52 time points) and 50 x (trials - 1) for the frontal
#     looming of Figure S2E (51 time points).''')
r('''#     and (b) from the event to its end. The bins are the ones that give the printed number of
#     time points in the window.
''','''#     and (b) from the event to its end. The bins are the ones that give the printed number of
#     time points in the window. The counts favour (b): 0 to 7 s in steps of 0.1 s has 71 points,
#     where -3 to 7 s would need steps of 1/7 s; 0 to 0.5 s at the photometry's 100 Hz has 51
#     points, though -0.5 to 0.5 s in steps of 0.02 s has 51 too. Where one window must decide a
#     claim of absence, (b) is used, as an assumption, and (a) is shown.
''')
r('''#     (two-sample test, two-sided, Benjamini-Hochberg over 24 tests), as the Methods describe.
''','''#     (two-sample test, two-sided, Benjamini-Hochberg over 24 tests), as the Methods describe.
#     The printed p-values of Figure 4C are twice those that the printed t give with 494 degrees
#     of freedom (two-sample test on 248 cells, two-sided, Benjamini-Hochberg over 3 tests), and
#     do not follow from 247.
#   - Figure 3B: 46 neurons "imaged within a single mouse", while the legend of Figure S4F gives 52,
#     74, 27 and 95 cells per mouse.
''')
r('''its
    window is open (shared methods), and the verdict uses (a), the plotted -0.5 to 0.5 s, as an
    assumption, with (b) 0 to 0.5 s shown.''','''its
    window is open (shared methods), and the verdict uses (b), 0 to 0.5 s, which the printed degrees
    of freedom fit at the 100 Hz of the recordings, as an assumption, with (a) the plotted -0.5 to
    0.5 s shown.''')
r('''The window is open (shared methods); the verdict uses (a) the plotted
    -3 to 7 s, as an assumption, and (b) 0 to 7 s is shown.''','''The windows are open (shared methods). For the ANOVA the verdict uses
    (b) 0 to 7 s, which the printed degrees of freedom fit in steps of 0.1 s, and (a) the plotted -3
    to 7 s is shown. For the AUC it uses (a), as the Methods take "all the curve" of the figure, and
    (b) is shown. Both choices are assumptions.''')
r('Single cells respond unreliably across trials; on average','The responses of single cells vary across trials of the same behaviour; on average')
r('''    The paper does not state the affinity of the spectral clustering, its parameters, the range of
    cluster numbers tried, or whether the silhouette is taken on the component scores. It cites''','''    The paper does not state the affinity of the spectral clustering, its parameters or the range of
    cluster numbers tried. It cites''')
r('''The range is 2 to at least 12, and the silhouette is on the component scores;
    both are assumptions.''','''The range is 2 to at least 12. The affinities, the choice of their parameters
    and the range are assumptions. The silhouette is taken on the component scores, on which the
    Methods say the clustering and the selection by silhouette were run.''')
r('''which the Results also describe; the Methods' two-sample test gives the verdict and the paired
    test is a variant.''','''which the Results also describe, but the printed p-values are twice those of a two-sample test
    with 494. The Methods' two-sample test gives the verdict and the paired test is a variant.''')
s=s.rstrip("\n")+'''
checks:
- date: 2026-12-27
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header, RM one-way ANOVA. Added the degrees of freedom of the frontal looming in Figure S2E (50 x 25, 51 time points), and that the printed counts of time points favour the window from the event on (0 to 7 s in steps of 0.1 s has 71 points; -3 to 7 s would need steps of 1/7 s). The file called the window open without this evidence.
  - figs2l-gfp-no-transients. The verdict of the ANOVA used -3 to 7 s; it now uses 0 to 7 s, which the printed degrees of freedom fit, with the other shown. The AUC keeps the whole plotted curve (Statistics, "all the curve reported in the relative figure").
  - figs2e-frontal-looming-no-response. The verdict used -0.5 to 0.5 s; it now uses 0 to 0.5 s for the same reason (51 points at 100 Hz), with the other shown. The evidence is weaker here, as 51 points also fit -0.5 to 0.5 s in steps of 0.02 s.
  - fig4c-decoding-all-neurons and header. Added that the printed p-values are twice those of a two-sample test with 494 degrees of freedom and do not follow from 247, which supports the two-sample test the criterion uses.
  - figs4c-single-trial-reliability. The statement said that cells respond "unreliably"; the paper says the activity is "variable" across trials.
  - fig3c-eight-clusters. The criterion called it open whether the silhouette is taken on the component scores; the Methods say the clustering and the selection by silhouette scores were used on them (Clustering and decoding, paragraph 1). The affinities and the choice of their parameters are now named as assumptions too.
  - Header, inconsistencies. Added that Figure 3B shows 46 neurons from one mouse, a count that matches none of the four mice of Figure S4F.
  - Open. The windows of the RM ANOVAs and of the AUCs, and the sphericity correction, are not stated; they are read from the printed numbers.
  - Open. The affinity, its parameters and the range of cluster numbers are not stated, and Namboodiri et al. (2019), cited for the procedure, was not under paper/. The claims on clusters rest on them unless the dataset has the paper's cluster labels.
  - Open. The paper gives no measure or test for clusters 1 to 5 following the bulk signal, clusters 7 and 8 being weak, the pre-action difference of clusters 3 and 6, and the absence of a response to locomotion; these criteria are the file's operational choices and say so.
  - Open. The line between rostral and caudal, the borders of the shadow zones, the time at which the distance is taken and the rule for choosing off-looming episodes are not given; the criteria name readings or an assumption.
'''
open(f,"w").write(s)
E
python $TMPDIR/v/ed.py claims/lecca-2020.yaml && python tools/claims_check.py claims/lecca-2020.yaml paper/*.txt; git status --short; git diff --stat; grep -nE "—|rather" claims/lecca-2020.yaml; python -c "
import yaml;d=yaml.safe_load(open('claims/lecca-2020.yaml'));print(len(d['claims']),[type(c).__name__ for c in d['checks'][0]['changes']])"
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker:** `claims/lecca-2020.yaml: 40 claims, 40 quotes, 60 statistical values, 0 problems` (after the edits).

I read the main text, Methods, legends and supplement, and looked at Figures 1 to 4 and S2 to S4. I also recomputed the chi-square tests, most of the t tests, the correlations, the ANOVA degrees of freedom and the decoding p-values. Expected values match the paper, every main finding has a claim, and nothing comes from another source.

**Changes**
- **`figs2l-gfp-no-transients`**: the ANOVA verdict now uses 0 to 7 s; it used -3 to 7 s. The printed degrees of freedom imply 71 time points, which 0 to 7 s gives in 0.1 s steps. The other window is shown as a variant. The area-under-curve test keeps the whole plotted curve, as the Methods say.
- **`figs2e-frontal-looming-no-response`**: the verdict now uses 0 to 0.5 s, for the same reason (51 points at 100 Hz). The evidence is weaker here, because 51 points also fit the wider window in 20 ms steps.
- **`fig4c-decoding-all-neurons`**: the printed p-values are twice those of a two-sample test with 494 degrees of freedom and do not follow from the printed 247. This supports the two-sample test already in the criterion, and is now noted there.
- **`figs4c-single-trial-reliability`**: "unreliably" was stronger than the paper's "variable", so I reworded the statement.
- **`fig3c-eight-clusters`**: the file called it open whether the silhouette score is taken on the component scores, but the Methods say it is. The affinities and the choice of their parameters are now named as assumptions.
- **Header**: added the ANOVA evidence, the Figure 4C finding, and a new inconsistency. Figure 3B shows 46 neurons from one mouse, which matches none of the per-mouse counts in Figure S4F.

**Still open (recorded under `checks`)**
- The ANOVA and area-under-curve windows and the sphericity correction are not stated in the paper.
- The spectral clustering affinity, its parameters and the range of cluster numbers are not stated. The paper cited for the procedure, Namboodiri et al. (2019), was not supplied. The cluster claims depend on this unless the dataset includes the paper's cluster labels.
- The paper gives no test for four qualitative cluster claims: clusters 1 to 5 following the bulk signal, 7 and 8 being weak, the pre-action difference in 3 and 6, and no locomotion response. Their criteria are the file's own choices and say so.
- The rostral/caudal line, the shadow zone borders, when the distance is taken, and how off-looming episodes were chosen are not given.

**Ready for an attempt:** yes (`ready: true`). Nothing was committed or pushed.

## End of run

23 turns, 2 minutes, $1.53 at API prices, result: success.
