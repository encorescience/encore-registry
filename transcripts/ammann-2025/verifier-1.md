# ammann-2025 · verifier-1 · run 52078942205

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -size +0 | head -100; wc -c $(find . -type f -size +0 | head -50) | tail -60
```

```
./paper/10.1002-mds.30171.supp-MDS-40-1085-s003.docx
./paper/10.1002-mds.30171.txt
./paper/10.1002-mds.30171.supp-MDS-40-1085-s002.docx
./sici.py
./ammann-2025.yaml
./reproduce_ammann_2025.ipynb
311993 ./paper/10.1002-mds.30171.supp-MDS-40-1085-s003.docx
 65217 ./paper/10.1002-mds.30171.txt
150903 ./paper/10.1002-mds.30171.supp-MDS-40-1085-s002.docx
 19218 ./sici.py
 56682 ./ammann-2025.yaml
239756 ./reproduce_ammann_2025.ipynb
843769 total
```

**Agent calls Bash**

```bash
cat ammann-2025.yaml
```

```
<persisted-output>
Output too large (55.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/ff44ef20-861c-4dd6-9040-be843bb169d7/tool-results/bq1wjlyky.txt

Preview (first 2KB):
# Claims for Ammann et al. (2025), "Motor Cortex Disinhibition Correlates with Olfactory
# Dysfunction in Parkinson's Disease", Movement Disorders, doi:10.1002/mds.30171.
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-27, protocol as stated in docs/protocol.md.
#
# Text read: the open access full text of the published article from Europe PMC (PMC12160977, JATS
# flattened to paper/10.1002-mds.30171.txt), with its supplement: Data S1 (Supplementary Methods and
# Results, s002.docx) and Tables S1 and S2 (s003.docx). Table S2 is a picture inside s003.docx, so
# its text is not in the .txt; it was read by eye from the picture. The main text's figures were not
# available as images; only their legends were read. The dataset's title and description on Zenodo
# were read; none of its files was opened or listed.
#
# Code: the paper links none. It says only that the MEP analysis was automated in MATLAB and the
# statistics were run in JASP 0.18.
#
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat sici.py
```

```
"""Loading, MEP measures and JASP-style Bayes factors for Ammann et al. (2025), Zenodo 15053174.

Where each parameter comes from ([M], [T], [C], [A], [R], [O] are the shared methods in the header of
claims/ammann-2025.yaml):

- MEP window, 10 to 60 ms after the test stimulus, peak to peak: [M], paper Methods, Data Analysis.
- SICI (%) = 100 x (MEP_CS - MEP_TS) / MEP_TS, intervals pooled by available trials, subject value the
  plain mean of the two hemispheres: [M].
- Meaning of the state codes: not in the files. Read from the stimulus artifacts (`artifact_ratio`) and
  the intervals in Data S1, Transcranial magnetic stimulation (SICI 2 and 3 ms, ICF 10 ms with the
  conditioning stimulus first; SICF 1.2, 1.4 and 1.6 ms with it second).
- Two states hold the test stimulus alone. They are pooled, as Data S1 gives 12 to 14 test trials
  and 6 to 7 per interval.
- Recorded muscle: the files hold both FDI muscles and do not say which hemisphere was stimulated. The
  target is the FDI with the larger median response to the test stimulus alone (assumption; the MEP
  is recorded from the contralateral FDI, Figure 1 legend).
- t-test prior Cauchy 0.707 [T]; correlation priors [C]; ANOVA fixed effects scale 0.5 [A], random
  effects scale 1 (the default of JASP and of the BayesFactor package it uses; the paper is silent);
  regression JZS scale 0.354 with uniform model prior [R].
"""
[... 405 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/r.py <<'E'
import json
nb=json.load(open('reproduce_ammann_2025.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f'=== [{i}] {c["cell_type"]}'); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        print('--- out'); 
        if 'text' in o: print(''.join(o['text']))
        else:
            d=o.get('data',{}); print(''.join(d.get('text/plain',[])), list(d)); print(o.get('evalue',''))
E
python3 $TMPDIR/r.py > $TMPDIR/nb.txt; wc $TMPDIR/nb.txt; head -c 48000 $TMPDIR/nb.txt
```

```
<persisted-output>
Output too large (44KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/ff44ef20-861c-4dd6-9040-be843bb169d7/tool-results/bv50b1tth.txt

Preview (first 2KB):
  792  6139 45036 /tmp/claude-1001/nb.txt
=== [0] markdown
# Reproducing Ammann et al. (2025) from Zenodo 15053174

**Paper.** Ammann C, Pagge C, et al. (2025). Motor Cortex Disinhibition Correlates with Olfactory Dysfunction in
Parkinson's Disease. *Movement Disorders*. [doi:10.1002/mds.30171](https://doi.org/10.1002/mds.30171). The claims
were written from the open access full text (PMC12160977) with Data S1 and Tables S1 and S2.

**Dataset.** [ZENODO:15053174](https://zenodo.org/records/15053174), DOI 10.5281/zenodo.15053174. This is the record
the paper cites in its data statement, and the only version of the deposit. It holds one file, `RAW data.zip`
(281,638,707 bytes, MD5 `0db6108aaee970a9cdabf2cba0886bee`), read into memory and checked against that MD5 below.

**What it holds.** 160 EMG recordings (45 patients and 35 controls, both hemispheres) and a spreadsheet with SST-12
totals and items, total MDS-UPDRS-III and resting motor thresholds. It has no age, gender, levodopa status or
lateralized MDS-UPDRS-III. No outside data are used.

[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/10.1002-mds.30171.txt | head -c 48000
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "ammann-2025.yaml",
 "allow_large": true
}
```

```
1	# Claims for Ammann et al. (2025), "Motor Cortex Disinhibition Correlates with Olfactory
2	# Dysfunction in Parkinson's Disease", Movement Disorders, doi:10.1002/mds.30171.
3	#
4	# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2026-12-27, protocol as stated in docs/protocol.md.
6	#
7	# Text read: the open access full text of the published article from Europe PMC (PMC12160977, JATS
8	# flattened to paper/10.1002-mds.30171.txt), with its supplement: Data S1 (Supplementary Methods and
9	# Results, s002.docx) and Tables S1 and S2 (s003.docx). Table S2 is a picture inside s003.docx, so
10	# its text is not in the .txt; it was read by eye from the picture. The main text's figures were not
11	# available as images; only their legends were read. The dataset's title and description on Zenodo
12	# were read; none of its files was opened or listed.
13	#
14	# Code: the paper links none. It says only that the MEP analysis was automated in MATLAB and the
15	# statistics were run in JASP 0.18.
16	#
17	# Data the paper used: 45 patients with early to mid-stage Parkinson's disease (PD; 17 women, 58.0
18	# +/- 10.3 years), of whom 20 were levodopa-naive, and 35 healthy controls (15 women, 57.4 +/- 12.0
19	# years). Patients were tested levodopa-naive or OFF medication for at least 12 h. For each hemisphere, EMG of
20	# the contralateral first dorsal interosseous (FDI) muscle at 5 kHz during TMS: test stimulus alone
[... 1079 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 $TMPDIR/nb.txt
```

```
=== [0] markdown
# Reproducing Ammann et al. (2025) from Zenodo 15053174

**Paper.** Ammann C, Pagge C, et al. (2025). Motor Cortex Disinhibition Correlates with Olfactory Dysfunction in
Parkinson's Disease. *Movement Disorders*. [doi:10.1002/mds.30171](https://doi.org/10.1002/mds.30171). The claims
were written from the open access full text (PMC12160977) with Data S1 and Tables S1 and S2.

**Dataset.** [ZENODO:15053174](https://zenodo.org/records/15053174), DOI 10.5281/zenodo.15053174. This is the record
the paper cites in its data statement, and the only version of the deposit. It holds one file, `RAW data.zip`
(281,638,707 bytes, MD5 `0db6108aaee970a9cdabf2cba0886bee`), read into memory and checked against that MD5 below.

**What it holds.** 160 EMG recordings (45 patients and 35 controls, both hemispheres) and a spreadsheet with SST-12
totals and items, total MDS-UPDRS-III and resting motor thresholds. It has no age, gender, levodopa status or
lateralized MDS-UPDRS-III. No outside data are used.

| Claim | Status |
|---|---|
| `tables2-rmt-test-amplitude-similar` | tested |
| `fig2ab-isi-similar` | tested |
| `fig2-hemispheres-similar` | tested |
[... 470 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/nb.txt
```

```
9e+09
1          group   31.4    (1, 66)  4.4e-07  8.27e+03   0.0036  8.25e+03  8.28e+03
2  group x items  0.815  (11, 726)    0.625   0.00686  0.00454   0.00684   0.00692
paper: items F 7.511, BFincl 4.23e9, group F 31.42, BFincl 8.23e3, interaction F 0.82, BFincl 0.007

percent correct per item
       SNIFF It1  SNIFF It2  SNIFF It3  SNIFF It4  SNIFF It5  SNIFF It6  SNIFF It7  SNIFF It8  SNIFF It9  SNIFF It10  SNIFF It11  SNIFF It12
group                                                                                                                                       
HC            77         74         54         94         80         51         80         91         69          80          89          94
PD            67         61         33         70         39         30         39         67         48          48          67          73

=== [30] markdown
## `anosmia-proportions`

> Anosmia (SST-12 of 6 or less) was present in 51.1% of patients and 9.3% of controls.
=== [31] code
for c in (5, 6, 7):
    print(f"SST-12 <= {c}: patients {(PD.SST <= c).sum()} of {len(PD)} ({100 * (PD.SST <= c).mean():.1f}%), controls {(HC.SST <= c).sum()} of {len(HC)} ({100 * (HC.SST <= c).mean():.1f}%)")
printed(patients="51.1%", controls="9.3%")
print("controls' scores:", HC.SST.value_counts().sort_index().to_dict())
[... 282 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1002-mds.30171.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -sS -m 60 https://zenodo.org/api/records/15053174 | python3 -c "
import json,sys;d=json.load(sys.stdin);m=d['metadata'];print(m['title'],m.get('version'),m['description']);print([(f['key'],f['size'],f['checksum']) for f in d['files']]);print(m.get('related_identifiers'),d.get('conceptrecid'))"
curl -sS -m 60 "https://zenodo.org/api/records/15053174/versions" | python3 -c "
import json,sys;d=json.load(sys.stdin);print(d['hits']['total'],[h['id'] for h in d['hits']['hits']])"
curl -sS -m 60 -L "https://zenodo.org/api/records/15053174/files/RAW%20data.zip/container" | head -c 6000
mkdir -p $TMPDIR/x && cd $TMPDIR/x && unzip -qo ~-/paper/10.1002-mds.30171.supp-MDS-40-1085-s003.docx && ls -la word/media; pip list 2>/dev/null | grep -i -E "numpy|scipy|fsspec|pandas|pingouin"; which R
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cp $TMPDIR/x/word/media/image1.png ./.t2.png 2>/dev/null; echo $TMPDIR; python3 -c "
import numpy,scipy,pandas,fsspec;print('ok')" || pip install -q --target $TMPDIR/lib numpy scipy pandas fsspec openpyxl 2>&1 | tail -2
cat > $TMPDIR/t.py <<'E'
import sys,os;sys.path[:0]=[os.environ['TMPDIR']+'/lib','.']
import numpy as np,sici
from scipy import stats
print('t', sici.bf_t(2.16,45,35,1),sici.bf_t(-5.60,45,35,-1),sici.bf_t(.49,45,35,0),sici.bf_t(-2.02,80,None,-1))
print('r', sici.bf_pearson(-.45,44,-1),sici.bf_pearson(-.5,35,-1),sici.bf_pearson(.41,35))
print('tau', sici.bf_kendall(-.32,45,-1),sici.bf_kendall(-.30,35,-1),sici.bf_kendall(.13,45,1))
# brute-force check: marginal likelihood with full covariance, MC over g
rng=np.random.default_rng(1)
def brute(y,blocks,scales,n=40000):
    N=len(y);one=np.ones(N);g=[s**2/rng.chisquare(1,n) for s in scales];L=np.empty(n)
    for i in range(n):
        V=np.eye(N)+sum(gg[i]*B for gg,B in zip(g,blocks))
        c=np.linalg.cholesky(V);a=np.linalg.solve(c,np.c_[y,one]);u,v=a.T
        q=u@u-(u@v)**2/(v@v);L[i]=-np.log(np.diag(c)).sum()-.5*np.log(v@v)-(N-1)/2*np.log(q)
    m=L.max();return m+np.log(np.exp(L-m).mean())
S=6;Y=rng.normal(size=(S,2,2))+rng.normal(size=(S,1,1))+np.array([.6,0])[None,:,None]
s=np.repeat(np.arange(S),4);a=np.tile([0,0,1,1],S);b=np.tile([0,1,0,1],S);y=Y.reshape(-1)
za=(1-2*a)/2**.5;zb=(1-2*b)/2**.5;Z=np.eye(S)[s];K=lambda X:X@X.T;c=lambda z:z[:,None]
F={'A':K(c(za)),'B':K(c(zb)),'AB':K(c(za*zb))}
for sl in (False,True):
    R=[K(Z)]+([K(Z*c(za)),K(Z*c(zb))] if sl else [])
    ml={m:(brute(y,[F[e] for e in sorted(m)]+R,[.5]*len(m)+[1]*len(R)),0) for m in sici.MODELS}
    r=sici.rm_anova(Y,np.random.default_rng(0),sl)
    print('rm',sl,{e:(round(sici._inclusion(ml,e,sici.MODELS)[0],3),round(r[e]['BFincl'],3)) for e in F})
I=3;S=8;grp=np.array([1,1,1,0,0,0,0,0],bool);W=rng.normal(size=(S,I))+grp[:,None]*.8+rng.normal(size=(S,1))*.5
Q=np.linalg.svd(np.eye(I)-1/I)[0][:,:I-1];s=np.repeat(np.arange(S),I);it=np.tile(np.arange(I),S)
XA=Q[it];zg=np.where(grp,1,-1)[s]/2**.5;F={'A':K(XA),'B':K(c(zg)),'AB':K(XA*c(zg))};R=[K(np.eye(S)[s])]
ml={m:(brute(W.reshape(-1),[F[e] for e in sorted(m)]+R,[.5]*len(m)+[1]),0) for m in sici.MODELS}
r=sici.mixed_anova(W,grp,np.random.default_rng(0));print('mixed',{e:(round(sici._inclusion(ml,e,sici.MODELS)[0],3),round(r[e]['BFincl'],3)) for e in F})
for x in ['HC_SICI D_mat/CTRL07_DC_001.mat','STN19_PRE / PD10_SICI_24m','STN19_PD10_SICI_24m','05_PD5_SICI','SMACR02_pre']: print(x,sici.subject_key(x))
E
python3 $TMPDIR/t.py
```

**Agent calls Bash**

```bash
ls -la .t2.png; python3 - <<'E'
import json
nb=json.load(open('reproduce_ammann_2025.ipynb'))
print([(i,c.get('execution_count')) for i,c in enumerate(nb['cells']) if c['cell_type']=='code'])
E
```

**Agent calls Read**

```json
{
 "file_path": ".t2.png"
}
```

```
/tmp/claude-1001
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    import numpy,scipy,pandas,fsspec;print('ok')
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'numpy'
t 3.3575220554607133 80477.26021014382 0.2596554211683487 1.6480852327697706
r 35.35403142982759 37.44668829662266 3.7226631736306555
tau 41.61907721916918 9.71949856764957 0.7479892853458072
rm False {'A': (np.float64(2.765), np.float64(2.77)), 'B': (np.float64(0.392), np.float64(0.391)), 'AB': (np.float64(0.501), np.float64(0.5))}
rm True {'A': (np.float64(1.279), np.float64(1.308)), 'B': (np.float64(0.493), np.float64(0.488)), 'AB': (np.float64(0.529), np.float64(0.516))}
mixed {'A': (np.float64(2.213), np.float64(2.212)), 'B': (np.float64(1.031), np.float64(1.033)), 'AB': (np.float64(0.626), np.float64(0.632))}
HC_SICI D_mat/CTRL07_DC_001.mat CTRL07
STN19_PRE / PD10_SICI_24m STN19
STN19_PD10_SICI_24m STN19
05_PD5_SICI PD05
SMACR02_pre SMACR02
```

```
-rw-r--r-- 1 runner runner 236511 Dec 27 08:20 .t2.png
[(1, 1), (2, 2), (4, 3), (5, 4), (7, 5), (8, 6), (9, 7), (10, 8), (13, 9), (15, 10), (16, 11), (18, 12), (20, 13), (22, 14), (24, 15), (26, 16), (27, 17), (29, 18), (31, 19), (33, 20), (35, 21), (36, 22), (38, 23), (40, 24), (42, 25), (44, 26), (46, 27), (48, 28)]
```

Result: no output.

## Prompt

[Image: original 2284x918, displayed at 2000x804. Multiply coordinates by 1.14 to map to original image.]

**Agent calls Bash**

```bash
rm -f .t2.png
cat > $TMPDIR/t2.py <<'E'
import sys,os;sys.path[:0]=[os.environ['TMPDIR']+'/lib','.']
import numpy as np,sici,pandas as pd
from scipy import integrate,stats
# regression BF: p=1 must equal the JZS t-test-type result by independent integration over g
def ind(R2,n,p,r=.354):
    f=lambda g:(1+g)**((n-p-1)/2)*(1+(1-R2)*g)**(-(n-1)/2)*stats.invgamma.pdf(g,.5,scale=n*r*r/2)
    return sum(integrate.quad(f,a,b,limit=400)[0] for a,b in ((0,1),(1,10),(10,100),(100,1e3),(1e3,np.inf)))
for a in ((.3,79,1),(.05,79,3),(.4,80,3)): print(a,sici.bf_regression(*a),ind(*a))
rng=np.random.default_rng(0);x=rng.normal(size=80);m=(x+rng.normal(size=80)>0)*1.;y=-.4*x-.5*m+rng.normal(size=80)
print('mediation z',sici.mediation(x,m,y))
n=80;c=np.cov(np.c_[x,m,y].T)
B=[]
for _ in range(4000):
    i=rng.integers(0,n,n);X=np.c_[np.ones(n),x[i],m[i]];b=np.linalg.lstsq(X,y[i],rcond=None)[0];a=np.polyfit(x[i],m[i],1)[0];B.append((b[1],a*b[2]))
B=np.array(B);print('bootstrap z approx',B.mean(0)/B.std(0))
# amplitude/percent change on a synthetic trial table
tr=pd.DataFrame(dict(subject='a',hemi='D',state=[1,8,2,2,3],cond=['TS','TS','SICI2','SICI2','SICI3'],amp=[1.,3.,1.,1.,.4]))
print(sici.change(tr,['SICI2','SICI3']).values,'expected',100*(.8-2)/2)
E
python3 $TMPDIR/t2.py; ls -A | head -30
```

```
(0.3, 79, 1) 67931.19412954389 67931.1941487101
(0.05, 79, 3) 0.15652828558678386 0.15652828558683923
(0.4, 80, 3) 840419.4630750477 840419.4630750475
mediation z (np.float64(-3.9626921374965587), np.float64(-1.6411607023375863))
bootstrap z approx [-3.79200603 -1.58443281]
[[-60.]] expected -60.0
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
[... 16 more lines not kept]
```

**Agent**

## A. Outcomes

Tested: 15 claims. Blocked: 15 claims.

| Claim | Outcome | Reason |
|---|---|---|
| `tables2-rmt-test-amplitude-similar` | reproduced | Cell 15: BF+0 is 0.352 (RMT) and 0.580 (test MEP), both below 1. All four means are within tolerance (47.14/46.3; 1.467/1.347). |
| `fig2ab-isi-similar` | reproduced | Cell 18: the BFincl of interval is 0.24/0.162 (PD) and 0.353/0.192 (HC), below 1 under both subject-term readings. |
| `fig2-hemispheres-similar` | reproduced | Cell 20: BFincl is 0.478/0.417 (PD) and 0.81/0.667 (HC), and the paired BF+0 is 0.551. All are below 1, and the four means are within tolerance. |
| `fig2c-sici-reduced-in-pd` | reproduced | Cell 22: -39.8 against -58.6%, BF+0 = 3.57 (above 3). The margin is thin: 2.57 without the outlier, a variant the criterion does not use. |
| `fig2d-sici-updrs-no-correlation` | reproduced | Cell 24: r = 0.149 (BF 0.488) and tau = 0.128 (BF 0.727). Both BFs are at most 3, and also below 1. |
| `fig3a-sst12-lower-in-pd` | reproduced | Cell 26: 6.6 against 9.34, BF-0 = 7.98e4. |
| `fig3b-deficit-not-item-specific` | reproduced | Cell 29: BFincl is 4.09e9 (items), 8.27e3 (group) and 0.00686 (interaction). |
| `anosmia-proportions` | partially_reproduced | Cell 31: patients 23/45 = 51.1%. Controls are 2/35 = 5.7%, outside 9.3 ± 0.93. |
| `fig3c-sst12-updrs-no-correlation` | reproduced | Cell 33: r = -0.163 (BF 0.552) and tau = -0.067 (BF 0.351). |
| `fig4a-sici-sst12-all` | reproduced | Cell 35: r = -0.501 (BF 1.46e4) and tau = -0.341 (BF 5.55e3). |
| `fig4b-sici-sst12-patients` | reproduced | Cell 38: r = -0.454 (BF 38.4) and tau = -0.318 (BF 39.1). Both BFs are above 10. |
| `fig4c-sici-sst12-controls` | reproduced | Cell 40: r = -0.496 (BF 34.6) and tau = -0.304 (BF 10.6). |
| `supp-facilitation-not-increased` | reproduced | Cell 42: BF+0 is 0.217 (ICF) and 0.0954 (SICF), both below 1/3. |
| `supp-icf-sst12-correlation` | partially_reproduced | Cell 44: all six coefficients are within tolerance under reading (a), and the patient and control levels hold. The all-subject Pearson BF-0 is 3.09 to 3.10 in every reading, just above the required maximum of 3. |
| `supp-sicf-sst12-correlation` | partially_reproduced | Cell 46: both absences hold and the patients' coefficients are negative. No reading puts the patients' r within -0.27 ± 0.027: it is -0.237 in (a) and -0.318 in (b) and (c). |
| `tables1-groups-matched` | blocked (data_missing) | No age or gender. |
| `sici-lateralized-updrs-no-correlation` | blocked (data_missing) | Only the total MDS-UPDRS-III is deposited. |
| `fig4d-sici-sst12-levodopa-naive` | blocked (metadata_insufficient) | The recordings are present, but no field marks the 20 levodopa-naive patients. |
| `figs1a-sst12-age-controls` | blocked (data_missing) | No age. |
| `figs1b-sst12-age-patients` | blocked (data_missing) | No age. |
| `figs1c-sici-age-controls` | blocked (data_missing) | No age. |
| `figs1d-sici-age-patients` | blocked (data_missing) | No age. |
| `partial-age-sici-sst12-all-and-patients` | blocked (data_missing) | No age. |
| `partial-age-sici-sst12-controls` | blocked (data_missing) | No age. |
| `fig5a-pd-not-moderator-sici-predicts-sst12` | blocked (data_missing) | The criterion's model needs age. |
| `fig5b-pd-not-moderator-sst12-predicts-sici` | blocked (data_missing) | Same. |
| `fig5cd-indirect-effect-favours-model-1` | blocked (data_missing) | The mediation needs age as background confounder. |
| `fig5cd-direct-effect-equal` | blocked (data_missing) | Same. |
| `supp-pd-not-moderator-facilitation` | blocked (data_missing) | The criterion uses the fig5a model, which needs age. See B3. |
| `supp-only-sici-predicts-sst12` | blocked (data_missing) | Regressions (2) and (3) need age. Regression (1) is testable and meets its part: SICI 3040, ICF 0.346, SICF 0.537 (cell 48). ICF is barely above 1/3. |

**Archive check.** The Zenodo API lists one version and one file, `RAW data.zip`, with the size and MD5 the notebook uses. The description names only the recordings, SST-12, total UPDRS III and RMT. This agrees with the columns and file list in cell 8. No blocked claim can be fully tested from the listed contents; only regression (1) can be tested in part.

## B. Problems

I found none that affects a conclusion.

1. [does not affect a conclusion] **SICF differs from the paper without explanation (cell 46).** In controls r = +0.20 against -0.01 printed, and tau = +0.147 against -0.03. Across all subjects r = +0.042 against -0.08. SICI and ICF match closely, so something specific to SICF probably differs. The state, median and single-interval variants do not resolve it.
2. [does not affect a conclusion] **Pooling states 1 and 8 is an inference (`CONDITIONS`, cells 4 and 6).** It is reasonable: the artifacts are identical and the 14 trials match Data S1. It matters for one variant: with state 8 alone, `fig4c` has BF 8.69 and 2.69, which would be partial. The all-trials reading fits the paper best.
3. [does not affect a conclusion] **Possible over-reading in the claims file, `supp-pd-not-moderator-facilitation`.** Data S1 does not say that age was in the ICF and SICF moderation models.
   - Without age, cell 48 gives 0.858 and 0.388 for ICF with the outlier, close to the printed 0.91 and 0.39.
   - SICF does not match: 1.37 and 1.53, against 0.53 and 0.45.
   - Without the outlier, one SICF value is 3.75, above the criterion's bound of 3. The two outlier readings would therefore disagree if age were dropped.
4. [does not affect a conclusion] **Overstatement in cell 6.** It says the states are named by the artifacts "in every recording". Cell 4 shows the SICF order 1.2 < 1.4 < 1.6 ms in 155 of 160. All three intervals are pooled, so the main SICF result does not depend on this order.
5. [does not affect a conclusion] **Target muscle is inferred from the larger response (`load_recording`).** The assumption is stated and well supported: opposite hands in all 80 subjects, median ratio 42. PD41 MA is weak, at 1.8.
6. [does not affect a conclusion] **Patients' RMT labels conflict with the recordings (cells 9 and 11).** The notebook discloses this. Only the mean of the two hemispheres is used, and it matches Table S2 exactly.
7. [does not affect a conclusion] **Partly circular support for subject matching (cell 11).** Agreement of the SICI–SST-12 correlation with the paper is offered as evidence for the match. The prefix-and-number key and the complete 80-to-80 match are sufficient without it.
8. [does not affect a conclusion] **Small residual differences in SICI.** The outlier is 134.9% against 137.7%, and the control hemisphere F is 2.41 against 2.77. This suggests a small undocumented processing difference.

**Checks that passed**
- **Method choices:** the MEP window (10 to 60 ms), percent change, weighted pooling, hemisphere averaging, outlier handling and test directions follow the claims file. There is no train/test split, so no leakage, and no chance level applies.
- **t-test and correlation helpers:** they return the printed Bayes factors from the printed statistics, within rounding.
- **ANOVA helpers:** `rm_anova` and `mixed_anova` agree with an independent brute-force marginal likelihood on synthetic data, within about 3%.
- **Other helpers:** `bf_regression` matches direct integration, `mediation` is close to a bootstrap, and `change` returns the expected value.
- **Claims file:** its test statistics, p-values, intervals and Bayes factors agree with the Table S2 picture. I found no misreading that changes a tested outcome.

## C. What I could not check

- **The raw data steps.** I did not download the data, so state decoding, muscle choice and trial counts rest on the printed outputs. A per-subject table (SICI, ICF, SICF, test MEP, SST-12, UPDRS, chosen muscle) would let me recompute every test.
- **Whether levodopa-naive patients can be identified indirectly.** Codes carry prefixes such as PD, SMACR and STN. Patient counts and mean UPDRS per prefix, set against Table S1 (n = 20, 13.3 ± 7.2), would show whether a prefix is a candidate. Even a match would be an inference, not a label.
- **The cause of the SICF mismatch.** SICF per subject and interval, with the mean waveforms after the test stimulus, would help. The notebook plots waveforms only for the test stimulus and SICI.
- **PD41 MA.** The affected results with this recording's other FDI, or without the subject, would show whether it matters.
- **The archive's internal file list.** The API's container listing returned 403, so the contents of the zip rest on cell 8.

## End of run

16 turns, 2 minutes, $1.18 at API prices, result: success.
