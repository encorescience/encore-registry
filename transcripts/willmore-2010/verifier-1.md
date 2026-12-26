# willmore-2010 · verifier-1 · run 51830245172

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  find . -type f -not -path './.claude/*' | head -100 | xargs ls -la; ls docs docs/archives
```

```
Exit code 2
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 25 18:36 ./.bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 25 18:36 ./.bashrc
-rw-r--r-- 1 runner runner       0 Dec 25 19:08 ./.env
-rw-r--r-- 1 runner runner       0 Dec 25 19:08 ./.env.development
-rw-r--r-- 1 runner runner       0 Dec 25 19:08 ./.env.development.local
-rw-r--r-- 1 runner runner       0 Dec 25 19:08 ./.env.local
-rw-r--r-- 1 runner runner       0 Dec 25 19:08 ./.env.production
-rw-r--r-- 1 runner runner       0 Dec 25 19:08 ./.env.production.local
-rw-r--r-- 1 runner runner       0 Dec 25 19:08 ./.env.test
-rw-r--r-- 1 runner runner       0 Dec 25 19:08 ./.env.test.local
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 25 18:36 ./.gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 25 18:36 ./.github
-rw-r--r-- 1 runner runner       0 Dec 25 19:08 ./.gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 25 18:36 ./.idea
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 25 18:36 ./.mcp.json
-rw-r--r-- 1 runner runner       0 Dec 25 19:08 ./.npmrc
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 25 18:36 ./.profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 25 18:36 ./.ripgreprc
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 25 18:36 ./.vscode
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat willmore-2010.yaml | head -c 30000
```

```
# Claims for Willmore, Prenger & Gallant (2010), "Neural Representation of Natural Images in Visual
# Area V2", Journal of Neuroscience 30(6), 2102-2114, doi:10.1523/jneurosci.4099-09.2010, on CRCNS
# data set v2-1.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
# protocol as stated in docs/protocol.md (Reader), version pilot-20.
#
# Text read: the version of record as the PubMed Central article page, flattened to text under
# paper/ (main text, Materials and Methods, figure legends, Table 1). The text cites no supplement.
# No PDF was supplied, so no figure was seen, and the displayed equations are missing from the text:
# the STRF model, the loss, the two boosting updates, and the definition of the excitation index E
# in the Figure 6 inset. The prose around each one says what it does; see E below. The data set's
# description (paper/v2-1.data-description.txt) was read only to know what it holds; no claim comes
# from it.
#
# Code: the paper links none. It cites other papers for the wavelet transform (BWT, Willmore et al.,
# 2008), for boosting (Friedman, 2001) and for explainable variance (David and Gallant, 2005). Those
# were not read. Every method below comes from the Methods, Results, legends and Table 1.
#
# Data the paper used (Methods, Data collection; Results, paragraph 1): well isolated single neurons
# in parafoveal V1 (46) and V2 (96) of three awake, fixating male Macaca mulatta, tungsten
[... 461 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat willmore-2010.yaml | tail -c +30001
```

```
Results, One-half of V2 neurons are distinguished by strong suppression, paragraph 3
  quote: The V1 distribution is not significantly non-unimodal ( p = 0.70). ... V1, however, is
    relatively homogeneous.
  statistics:
  - test: Hartigan's dip test, 1000 bootstraps
    p: 0.7
    n: 46 V1 neurons
  criterion: A claim of absence, judged on the paper's test, Hartigan's dip test with 1000 bootstraps on
    E of the V1 neurons, at p < 0.05. Reproduced when it is not significant and not reproduced when it
    is. The dip statistic is reported.
- id: fig6c-cluster-b-more-suppressed
  statement: Neurons of cluster B have significantly stronger tuned suppression (lower excitation index)
    than those of cluster A.
  source: Figure 6c
  quote: Cluster B (pink, orange) contains neurons with significantly stronger tuned suppression than
    cluster A
  statistics:
  - test: Welch's t test
    statistic: df = 121
    p: 0.001
[... 377 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat strf.py; cat paper/v2-1*
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  cat v2data.py measures.py
```

```
"""Load the V2 recordings of CRCNS data set v2-1 and reduce their stimuli, for Willmore et al. (2010).

Everything is streamed from the public bucket of the CRCNS archive. The 18 zip files are opened in place
and only the members needed are read. V2Data09 and V2Data18 are tar.gz files, which have no index, so
they are read as a stream from start to end, once for the response files and once for the stimuli. No
file is written to disk; each stimulus movie is reduced to 27 x 27 pixels as it is read.

Where the choices come from (the paper is Willmore, Prenger and Gallant 2010; "criterion" and P1 to P6
are in claims/willmore-2010.yaml):
- Runs: natural image sequences ("NatRev") whose image changes in every 16.7 ms frame (Methods, Data
  collection). These are the movies named index60. The 9 cells with only "indexfast" movies hold each
  image for several frames, and other cells have only 15, 7.5, 30 or 72 Hz movies; they are left out.
- Region: P1 (a), the square of 3 x 3 CRF diameters centred on the image, cropped where the image is
  larger and padded with the image's gray background where it is smaller; P1 (b), the whole image.
- Resampling to 27 x 27: area averaging, a standard choice; the paper does not describe it.
- Pixel order: MATLAB column order (the data set's loadimfile.m), checked by eye: skies are at the top.
"""
import collections
import io
import json
[... 560 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E' > $TMPDIR/nb.txt
import json
nb=json.load(open('reproduce_willmore_2010.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f'\n##### [{i}] {c["cell_type"]}');print(''.join(c['source']))
    for o in c.get('outputs',[]):
        print('--- OUT');
        if 'text' in o: print(''.join(o['text']))
        elif 'data' in o: print(''.join(o['data'].get('text/plain','')), list(o['data']))
        else: print(o.get('ename'),o.get('evalue'))
E
wc $TMPDIR/nb.txt; head -c 29000 $TMPDIR/nb.txt
```

```
1113 10390 79917 /tmp/claude-1001/nb.txt

##### [0] markdown
# Reproducing Willmore, Prenger and Gallant (2010) from CRCNS v2-1

**Paper.** Willmore BDB, Prenger RJ, Gallant JL (2010). Neural representation of natural images in visual area V2. *Journal of Neuroscience* 30(6), 2102-2114. [doi:10.1523/jneurosci.4099-09.2010](https://doi.org/10.1523/jneurosci.4099-09.2010). The claims file was written from the version of record (PubMed Central page, no PDF, displayed equations missing).

**Data set.** [CRCNS v2-1](https://crcns.org/data-sets/vc/v2-1), streamed from the archive's public bucket. CRCNS data sets have no versions and the paper cites none, so the version is recorded as `unversioned`; the archive's MD5 checksums, printed in the first data check, say which files were read.

**What it holds.** Responses of V2 neurons only. The natural image runs of 96 of them match the paper's V2 sample. The paper's 46 V1 neurons are not in it, so every claim that compares V1 with V2 is blocked.

**From outside the data set.** The nine 3 x 3 mother wavelets of the Berkeley wavelet transform (BWT), from the first author's code (MATLAB File Exchange 19860, version 1.1.0). The metadata of CRCNS pvc-4 are read once, to show that it does not hold the missing V1 neurons.

**The model.** One STRF per neuron: 1458 half-wave rectified wavelet channels at 10 lags, fitted by boosting (`strf.py`). Details the paper leaves open are the readings P1 to P6 of the claims file. The first reading of each is adopted and the others are shown.

**Seeds.** Each claim's generator is seeded with `zlib.crc32(b"willmore-2010/<claim>")`, and again with 1000 to 4000 added. The paper does not say which tenths of the training data are reserved for stopping and testing, so they are drawn at random. All claims share the fits, so this draw uses the seed of `strf-prediction-accuracy`; "draw 1" to "draw 4" are its four further seeds. While this was being developed the last two tenths were reserved instead. That 
[... 459 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/nb.txt | head -c 26000
```

```
EV2 median
bwt                  0.338     0.324    0.164      0.122     0.163       0.121
bwt_draw_1           0.336     0.319    0.163      0.120     0.162       0.120
bwt_draw_2           0.335     0.324    0.164      0.120     0.163       0.120
bwt_draw_3           0.336     0.319    0.162      0.119     0.162       0.119
bwt_draw_4           0.335     0.324    0.163      0.129     0.162       0.130
bwt_last_tenths      0.336     0.327    0.162      0.129     0.162       0.129
bwt_random_frames    0.335     0.311    0.162      0.113     0.161       0.113
bwt_whole_image      0.343     0.340    0.169      0.132     0.168       0.132
bwt_no_constant      0.332     0.324    0.161      0.124     0.160       0.124
bwt_11_lags          0.336     0.325    0.163      0.122     0.162       0.123
bwt_best_mse         0.342     0.328    0.166      0.124     0.165       0.125
bwt_fall             0.201     0.191    0.063      0.046     0.063       0.045
bwt_fall_mse         0.264     0.243    0.110      0.069     0.110       0.069
bwt_jackknife_mean   0.355     0.338    0.177      0.137     0.176       0.136

All 73 neurons with a validation run:
            r mean  r median  EV mean  EV median  EV2 mean  EV2 median
bwt          0.340     0.325    0.172      0.122     0.170       0.121
bwt_draw_1   0.338     0.330    0.171      0.130     0.170       0.130
[... 331 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +55001 $TMPDIR/nb.txt
```

```
()}; with 45 as the mean of its two orientations {(m['sup'] / [1, 2, 1]).round(3).tolist()}")
print("A1 neurons with any suppressive weight:", int((main["E"][main["label"] == "A1"] < 1).sum()), "of", main["sizes"]["A1"])
print("Under the five draws, (a), (b), size of A:", [(int(o["dominated"]["a"]), int(o["dominated"]["b"]), o["sizes"]["A1"] + o["sizes"]["A2"]) for o in draws])
print("A1 mean suppression under the five draws:", [M.mean_by_cluster(o)["A1"]["sup"].round(2).tolist() for o in draws])
by_draw("cluster-a-single-channel")
--- OUT
Neurons of cluster A dominated by one channel: (a) more than half of the excitatory weight 6 of 13; (b) more than twice the next 8 of 13
A1: median E 1.00; mean suppression at 0, 45, 90 degrees [0.0, 0.0, 0.0]; with 45 as the mean of its two orientations [0.0, 0.0, 0.0]
A1 neurons with any suppressive weight: 1 of 7
Under the five draws, (a), (b), size of A: [(6, 8, 13), (6, 14, 26), (5, 14, 39), (4, 13, 38), (3, 13, 47)]
A1 mean suppression under the five draws: [[0.0, 0.0, 0.0], [0.0, 0.0, 0.0], [0.0, 0.0, 0.0], [0.0, 0.0, 0.0], [0.09, 0.13, 0.09]]
Outcome by the criterion under each of the five draws of the reserved tenths (R, P, N or yes/no): ['P', 'P', 'N', 'N', 'N']


##### [35] code
nB = main["sizes"]["B1"] + main["sizes"]["B2"]
print(f"Neurons of cluster B with more suppressive than excitatory channels: (a) nonzero channels {main['more_suppressive']['a']} of {nB}; (b) channels holding half the weight {main['more_suppressive']['b']} of {nB}")
print("Median number of nonzero channels in cluster B, excitatory and suppressive:", main["channel_counts"])
print("Under the five draws, (a), (b), size of B:", [(int(o["more_suppressive"]["a"]), int(o["more_suppressive"]["b"]), o["sizes"]["B1"] + o["sizes"]["B2"]) for o in draws])
by_draw("cluster-b-few-excitatory-many-suppressive")
[... 269 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i -E "boost|jackknif|cluster|cross-valid|explainable|threshold|center-surround|half-squar|logistic|contrast|dip|zero-DC|transient|sustained|reserved|repeat" paper/10*.txt | cut -c1-1800 | head -120
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 25,85p paper/10*.txt | cut -c1-3500 | head -c 29500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 86,200p paper/10*.txt | head -c 29500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  B=https://crcnsarchive.s3-us-west-2.amazonaws.com/; curl -s -m 60 ${B}v2-1/filelist.txt | head -c 1500; echo; curl -s -m 60 "${B}?list-type=2&prefix=v2-1/" | head -c 3000; echo; curl -s -m 60 "${B}pvc-4/filelist.txt" | head -c 1000; python3 -c "import numpy,scipy,diptest,requests,fsspec;print('ok')"
```

```
Exit code 1
# CRCNS.org 'v2-1' dataset files
# To use this for fetching files, comment out files that are
# not needed by putting a '#' as the first character on the line (default mode)
# or put a '+' as the first character to specifiy files to be fetched (+ mode).
# mode='default' (change to '+' for + mode).
 CONDITIONS.txt	573
 RESTRICTIONS.txt	221
 V2Data01.zip	490553811 (467.8 MB)
 V2Data02.zip	442102600 (421.6 MB)
 V2Data03.zip	725410403 (691.8 MB)
 V2Data04.zip	424669328 (404.9 MB)
 V2Data05.zip	326561711 (311.4 MB)
 V2Data06.zip	597873278 (570.1 MB)
 V2Data07.zip	1592768353 (1.4 GB)
 V2Data08.zip	1212435632 (1.1 GB)
 V2Data09.tar.gz	4475696578 (4.1 GB)
 V2Data10.zip	2083476378 (1.9 GB)
 V2Data11.zip	1223531739 (1.1 GB)
 V2Data12.zip	1047861051 (999.3 MB)
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 --version; python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip -q install numpy scipy diptest requests fsspec aiohttp 2>&1 | tail -3; $TMPDIR/v/bin/python -c "import numpy,scipy,diptest;print(numpy.__version__)"
```

**Agent calls Bash**

```bash
cd  sed -n 200,480p paper/10*.txt | grep -v '^$' | head -c 28000
```

```
Python 3.13.18

[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
2.5.5
```

Result: not kept, because it reads the paper's text.

**Agent**

Everything is read. Next I'm testing the helpers on synthetic input, including a suspected counter bug in cell 36, and checking the archive's metadata.

**Agent calls Bash**

```bash
cd  export PYTHONDONTWRITEBYTECODE=1; cat > $TMPDIR/t.py <<'E'
import sys; sys.path.insert(0,'
import numpy as np, collections
import strf, measures as M
B=strf.BWT; print('orthonormal err',abs(B@B.T-np.eye(729)).max())
S=M.SCALE;O=M.ORI
print('CRF counts by scale',[(s,int(M.CRF[S==s].sum()),int((S==s).sum())) for s in (1,2,3)])
# orientation: vertical grating
y,x=np.mgrid[:27,:27]
for nm,im in dict(vert=np.sin(2*np.pi*x/9+.4),horiz=np.sin(2*np.pi*y/9+.4),d45=np.sin(2*np.pi*(x+y)/9/1.4+.4),d135=np.sin(2*np.pi*(x-y)/9/1.4+.4)).items():
    w=(B@im.ravel())[:728]**2; print(nm,{o:round(float(w[O[:728]==o].sum()/w.sum()),2) for o in(0,45,90,135)})
# Counter with np.bool_
c=collections.Counter()
for i in range(10): c.update({'np':np.int64(0)==0,'py':True,'three':(np.int64(0)==0) and (np.int64(0)==0) and True, 'mix':(np.int64(i%2)==0) and True})
print('Counter',dict(c),{k:int(v) for k,v in c.items()})
# explainable fraction
r=np.random.default_rng(0)
for sn in (.1,.3,1):
    s=r.normal(size=(590,1))*np.sqrt(sn); R=s+r.normal(size=(590,12)); print('EF true',round(sn/(sn+1/12),3),M.explainable_fraction(R))
# boost synthetic
T=9000;P=r.normal(size=(T,729)).astype('f');X=strf.rectify(P@B.T);X=((X-X.mean(0))/X.std(0)).astype('f')
h=np.zeros((10,1458),'f');h[3,100]=1;h[3,900]=.6;h[4,300]=-.7
t=np.arange(10,T);yy=np.zeros(T,'f');yy[t]=strf.predict(X,h,t);yy=yy+3+r.normal(size=T).astype('f')*2
bl=np.array_split(t,10);C=strf.Columns(X,yy,bl);hs,inf=strf.boost(C,bl[8],leave=(8,9))
g=hs['best'];print(inf,[(i,round(float(g[i]),2)) for i in((3,100),(3,900),(4,300))],'nonzero',(g!=0).sum(),'E true',strf.excitation_index(h),'E est',strf.excitation_index(g),'test r',strf._corr(strf.predict(X,g,bl[9]),yy[bl[9]]))
v=M.vector25(g);print('v25 len',len(v),np.linalg.norm(v))
# prior of class sizes, pooling rule under random weights
print('B2 dip with atoms:')
import diptest
for n1 in (0,6,12):
    e=np.concatenate([r.normal(.3,.3,96-n1).clip(-1,.99),np.ones(n1)]);print(n1,M.dip_test(e,np.random.default_rng(1)))
# column shuffle test on unimodal correlated data
p=[]
for k in range(20):
    f=r.normal(size=(96,3));V=M._unit(f@r.normal(size=(3,25))+r.normal(size=(96,25))*.7+.5)
    p.append(M.shuffle_test(V,'columns',np.random.default_rng(k),200)[1])
print('column test on single-cluster correlated data: share p<.01',np.mean(np.array(p)<.01))
# pooling / fig5b rule for random sparse STRFs
import itertools
pool=0;N=200
for k in range(N):
    w=np.zeros(1456);j=r.choice(1456,60,replace=False);w[j]=r.exponential(size=60)
    tt=np.array([[w[(S==q)&(O==a)].sum() for a in(0,45,90,135)] for q in(1,2,3)]);best=np.where(tt.max(1)>0,tt.argmax(1),-1);crf=M.CRF|(S==1);hit=0
    for a in range(4):
        q=np.flatnonzero(best==a)+1;on=(w>0)&(O==(0,45,90,135)[a])&np.isin(S,q)
        if len(q)>1 and crf[on].any() and (~crf[on]).any(): hit=1
    pool+=hit
print('pooling rule, random weights:',pool/N)
E
$TMPDIR/v/bin/python $TMPDIR/t.py
```

```
orthonormal err 1.6719568520784378e-06
CRF counts by scale [(1, 16, 16), (2, 16, 144), (3, 144, 1296)]
vert {0: 1.0, 45: 0.0, 90: 0.0, 135: 0.0}
horiz {0: 0.0, 45: 0.0, 90: 1.0, 135: 0.0}
d45 {0: 0.22, 45: 0.47, 90: 0.22, 135: 0.09}
d135 {0: 0.23, 45: 0.09, 90: 0.23, 135: 0.46}
Counter {'np': np.True_, 'py': 10, 'three': 10, 'mix': np.True_} {'np': 1, 'py': 10, 'three': 10, 'mix': 1}
EF true 0.545 (0.587609476819866, 0.5877628608577935)
EF true 0.783 (0.7820416700420353, 0.7825881341860864)
EF true 0.923 (0.9204670535531563, 0.9206225432293165)
{'best': 66, 'best_mse': 92, 'fall': 3, 'fall_mse': 85, 'ran': 292, 'n': 7192, 'capped': False} [((3, 100), 0.78), ((3, 900), 0.39), ((4, 300), -0.44)] nonzero 3 E true 0.3913043737411499 E est 0.45454540848731995 test r 0.5613844990730286
v25 len 25 0.9999999999999999
B2 dip with atoms:
0 (0.02347698329695888, 0.988)
6 (0.03954547685385082, 0.322)
12 (0.06481159363278709, 0.005)
column test on single-cluster correlated data: share p<.01 1.0
pooling rule, random weights: 0.405
```

**Agent calls Bash**

```bash
cd  export PYTHONDONTWRITEBYTECODE=1; cat > $TMPDIR/a.py <<'E'
import sys; sys.path.insert(0,'
import v2data, collections
from concurrent.futures import ThreadPoolExecutor
def f(i):
    z=v2data.open_zip(v2data.url(i)); rows=[];cls=collections.Counter()
    for x in z.infolist():
        if x.is_dir(): continue
        for k in('DGrat','NatRev','Nat'):
            if f'/{k}/' in x.filename: cls[k]+=1;break
        else: cls['other:'+x.filename[:60]]+=1
        if 'summary' in x.filename: 
            k=[q for q in('DGrat','NatRev','Nat') if f'/{q}/' in x.filename]
            try: rows+=[dict(r,cls=k[0] if k else '?') for r in v2data.read_summary(z.read(x))]
            except Exception as e: print('err',i,x.filename,repr(e)[:100])
    return i,cls,rows
with ThreadPoolExecutor(6) as ex: R=list(ex.map(f,v2data.ZIPS))
allr=[]
for i,c,r in R: print(i,dict(c),len(r)); allr+=r
print('area by class',collections.Counter((r['cls'],str(r['area'])) for r in allr))
nat=[r for r in allr if r['cls']=='NatRev']
d=collections.defaultdict(lambda:([],[]))
for r in nat:
    if v2data.NAT60.search(r['stimfile']) and 2<=float(r['stimfilecrf'])<=4: d[r['cellid']]['conf' in r['stimfile']].append((r['stimfile'],float(r['stimfilecrf']),r['respfile']))
d={k:v for k,v in d.items() if v[0]}
print('zip-only cells',len(d))
print('val runs >1:',{k:[(a,b) for a,b,_ in v[1]] for k,v in d.items() if len(v[1])>1})
print('repeated training movie:',{k:[x[0] for x in v[0]] for k,v in d.items() if len({x[0] for x in v[0]})<len(v[0])})
print('val crf differs from est:',{k:(v[0][0][1],v[1][0][1]) for k,v in d.items() if v[1] and v[0][0][1]!=v[1][0][1]})
print('several crf in est',{k:sorted({x[1] for x in v[0]}) for k,v in d.items() if len({x[1] for x in v[0]})>1})
E
$TMPDIR/v/bin/python $TMPDIR/a.py
curl -s -m 60 "https://crcnsarchive.s3-us-west-2.amazonaws.com/?list-type=2&delimiter=/" | grep -o '<Prefix>[^<]*' | tr '\n' ' '
```

Result: the fetched text is not kept.

**Agent**

The cell 36 counter bug is confirmed, and the zip archives list only V2 runs. Last checks: the claim count and the V1 candidate dataset (pvc-4).

**Agent calls Bash**

```bash
cd  export PYTHONDONTWRITEBYTECODE=1; grep -c '^- id:' willmore-2010.yaml; cat > $TMPDIR/b.py <<'E'
import sys; sys.path.insert(0,'
import v2data,collections
z=v2data.open_zip(v2data.BUCKET+"pvc-4/crcns-pvc4-data.zip"); c=collections.defaultdict(set); m=[]
for n in z.namelist():
    if 'summary' in n:
        for r in v2data.read_summary(z.read(n)):
            k=n.split('/')[1:3][0] if '/' in n else '?'
            c[k,str(r['area']),str(r['stimspeedid'])].add(r['cellid'])
            if '/NatRev/' in n: m.append((r['repcount'],r['resplen'],r['stimfilecrf']))
print({k:len(v) for k,v in c.items()}); print(sorted(m))
E
$TMPDIR/v/bin/python $TMPDIR/b.py; curl -s -m 60 "https://crcnsarchive.s3-us-west-2.amazonaws.com/?list-type=2&prefix=v1v2-1/" | grep -o '<Key>[^<]*'
cat > $TMPDIR/c.py <<'E'
import sys; sys.path.insert(0,'
import numpy as np, measures as M
# clusters from unimodal weights: is E lower in B by construction?
print('45-out share',((M.SCALE>1)&(M.ORI%90==45)&~M.CRF).mean())
r=np.random.default_rng(0);k=[]
for i in range(300):
    w=np.zeros(1456);j=r.choice(1456,40,replace=False);w[j]=r.exponential(size=40)
    crf=M.CRF|(M.SCALE==1);rel=M.relative(M.ORI,r.choice([0,45,90,135]))
    k.append(np.argmax([w[(rel==a)&(crf==b)].sum() for a in(0,45,90) for b in(True,False)]))
print('strongest class, random suppressive weights',np.bincount(k,minlength=6)/300)
E
$TMPDIR/v/bin/python $TMPDIR/c.py; rm -rf __pycache__; ls
```

Result: the fetched text is not kept.

**Agent**

## A. Outcomes

The claims file has 33 claims: the notebook tests 20 on V2 only and treats 13 as blocked. "Adopted" is the notebook's `bwt` fit, and the "draws" are its five draws of the reserved tenths.

| Claim | My outcome | Reason |
|---|---|---|
| strf-prediction-accuracy | partially_reproduced (weak) | V2 passes only when "explained variance" is read as r itself (median 0.324, limit 0.33). True explained variance is 0.164 mean and 0.122 median against 0.30, so it fails under every pipeline reading. V1 is untestable. |
| prediction-no-area-difference | blocked: data_missing | No V1 neurons. |
| prediction-no-cluster-difference | not_reproduced (fragile) | Adopted p = 0.005 (n = 6 against 44), and p = 0.001 over all neurons with validation data. The other four draws give p = 0.19 to 0.59. |
| prediction-correlation | reproduced (V2 only) | Median validation r is 0.324, and p at that r is 6.8e-16. The mean (0.338) is just outside, and the second reserved 10% gives a median of 0.168. |
| jackknife-excitation-index | not_reproduced | The V2 mean E is 0.41, 0.41 and 0.35 under the three combination rules, against 0.186 to 0.314 allowed. V1 could not rescue "reproduced" or "partially". Only the adopted pipeline was jackknifed. |
| table1-bwt-predicts-best | partially_reproduced | In V2 no alternative exceeds 1.10 times the BWT over the 50 fully repeated neurons (largest ratio 1.069). V1 is untestable. |
| table1-linear-model | partially_reproduced | The linear model is the worst of all fits in V2 (EV mean 0.063 against 0.164). The V1 half and the test on E are untestable. |
| fig4-two-clusters | reproduced (V2 only) | 0 of 1000 reshuffles were as large, in all eight class readings. Two other pipeline readings give P and one gives N (cell 46). |
| fig4-area-distribution | blocked: data_missing | No V1 neurons. |
| fig4-subclusters | partially_reproduced | B divides under every reading. A (n = 13) divides only for column shuffles within the cluster (p = 0.001), not for rows (0.998) or the complete sample (0.309, 1.000). |
| fig7-suppression-by-subcluster | partially_reproduced | B exceeds A, but B1 and B2 are tied (0.419 ± 0.072, 0.427 ± 0.060). The order reverses at peak latency, and three of five draws give P. |
| fig7-excitation-similar | partially_reproduced | Excitation is largest at 0° in three of four subclusters. With 45° averaged over its two orientations it is four of four in every draw. |
| fig4-a2-broad-orientation | not_reproduced (fragile) | p = 0.33 and 0.18, with n = 7 and 6. Reading (a) alone is significant in three of five draws. |
| fig6ab-excitation-index | blocked: data_missing | The test needs V1. V2 median E is 0.35 against 0.28 ± 0.064, just outside. |
| fig6bc-bimodal | partially_reproduced (weak) | V2 dip p = 0.003. The combined sample is untestable, and the effect disappears without the 12 neurons at E = 1 (p = 0.907). |
| fig6a-v1-unimodal | blocked: data_missing | No V1 neurons. |
| fig6c-cluster-b-more-suppressed | reproduced (weak) | Adopted p = 4.5e-9, but the direction is fixed by how A is defined (B2). Random-frame and whole-image fits fail. |
| fig6de-no-animal-difference | partially_reproduced | V2 shows no difference (p = 0.299; 0.19 to 0.97 over draws). V1 is untestable. |
| fig6f-suppression-in-crf | not_reproduced | C > 0 in 18 of 74 neurons, and in a minority under all three scale readings and both lag readings. |
| fig5a-v1-example | blocked: data_missing | Needs a V1 neuron. |
| cluster-a-single-channel | partially_reproduced (weak) | Dominance holds only under reading (b), 8 of 13; (a) gives 6 of 13. The A1 part fails: one of seven neurons has any suppression. Three of five draws give N. |
| fig5b-v2-example | reproduced (existence only, weak) | One neuron, z0109. Three of five draws find none. |
| cluster-b-few-excitatory-many-suppressive | not_reproduced (reading-dependent) | Reading (a) gives 26 of 83, and fails in every draw. Reading (b) gives 52 of 83, a majority in three of five draws. |
| suppression-diverse | not_reproduced | One class is strongest in 76% of neurons, and suppressive distance (0.596) is below excitatory (0.672). Both readings fail in all draws, but see B5. |
| table1-spatial-structure, table1-output-nonlinearity, table1-logistic-threshold, table1-contrast-normalization | blocked: data_missing (all four) | Each depends on a V1 against V2 test of E. |
| fig8a-no-strength-bias | blocked: data_missing | Compares the areas. |
| fig8b-no-fit-quality-bias | reproduced (V2 only, reading-dependent) | "No strong relationship" holds (r² = 0.03 to 0.14). "No systematic relationship" fails in the adopted fit (p = 0.049) and over all 73 neurons (p = 0.001). |
| fig9-suppression-increases-selectivity, fig9b-suppressive-channel-twice | blocked: data_missing (both) | Both compare with a V1 neuron. For the second, the example cells are also unidentified. |
| fig10-frequency-pooling | reproduced (existence only) | 65 of 83 cluster B neurons meet the rule, 16 of them over three scales. The rule is weak (B6). |

**Archive check for the blocked claims**
- The summaries in all 18 zip files list only area V2: 271 NatRev, 86 DGrat and 5 Nat runs. For the two tar files I rely on cell 7, which shows all 326 NatRev runs as V2.
- pvc-4 has 23 V1 cells with natural-image runs, all at 72 Hz, of 3465 to 10,741 frames. None has a 600-image repeated set, so it is not the paper's V1 sample.
- v1v2-1 holds only a gratings file.
- Data_missing is therefore correct, except that the V2 half already decides jackknife-excitation-index. A V2-only version of Figure 9 (cluster A against B) could be run as a variant.

## B. Problems

1. **[affects a conclusion] Open readings are resolved inconsistently (`measures.judge`).**
   - cluster-a-single-channel takes the more favourable of its two readings.
   - cluster-b-few-excitatory-many-suppressive uses only (a), although (b) reverses it.
   - fig4-a2-broad-orientation requires both readings.
   - fig4-subclusters uses only the within-cluster column shuffle, which is the only one A passes.
   - The R/P/N rows in cells 28 to 46 therefore hide disagreement between readings.
2. **[affects a conclusion] Cluster A is defined by higher median E (`name_clusters`).** The claims file defines A by its V1 share.
   - The direction in fig6c-cluster-b-more-suppressed is true by construction, and B > A suppression in Figure 7 is favoured.
   - B2 ≥ B1 is also true by naming, at least for unit-scaled weights.
   - The relabelling null in cell 41 does not re-pick A by its median, and does not address that the clustered vectors already contain the suppressive sums.
   - The notebook states the assumption but not this consequence.
3. **[affects a conclusion] The dip result comes from ties at E = 1 (cell 40).** In my simulation, 84 unimodal values plus 12 ties at 1 gave p = 0.005; without ties p = 0.99. This does not support two groups of neurons.
4. **[affects a conclusion] Many cluster outcomes depend on the random draw (cells 28 to 46).** Cluster A has 13, 26, 39, 38 and 47 neurons over the five draws, against 41 of 96 in the paper. Single-draw outcomes for prediction-no-cluster-difference, fig4-a2, fig7, cluster-a and fig5b should not be stated firmly.
5. **[affects a conclusion] Reading (a) of suppression-diverse has no chance level (cell 38).** The "45°, outside" class holds 44% of the wavelets. With random suppressive weights it was strongest in 84% of simulated neurons, so 76% says nothing against diversity. Only reading (b) carries information.
6. **[affects a conclusion] The existence rules are permissive (cells 36 and 37).** Random sparse excitatory weights (60 per neuron) met the two-scale pooling rule in about 40% of simulated neurons. The fig5b rule accepts any nonzero negative weight as "strong" suppression.
7. **[affects a conclusion] P6 (b), peak latency only, was not run for E.** The claims file applies P6 to E, yet no peak-lag version is shown for the median, dip test, Welch test, animal test or fig8b. It is shown for Figure 7 and C.
8. **[affects a conclusion] Explained variance is about half the paper's (cell 22).** The explainable fraction (median 0.85) looks sound: my synthetic tests recovered the true values approximately. The David and Gallant formula was not obtained, so the size of the shortfall is uncertain. Calling V2 "within tolerance" rests on treating r as explained variance.
9. **[does not affect a conclusion] Wrong counts in cell 36.** `Counter.update` with NumPy booleans saturates at 1; I reproduced this. "Primary vertical: 1" and "primary at the middle scale: 1" of 49 are artifacts. "Vertical, middle and central" may saturate too. The neuron lists are unaffected, but these counts must not be quoted.
10. **[does not affect a conclusion] Column reshuffling does not test for two groups (`shuffle_test`).** It flagged single-cluster correlated data as significant in 20 of 20 simulations. It is the paper's own kind of test, so the outcome stands, but not as evidence for discrete clusters.
11. **[does not affect a conclusion] Repeated training movies.** At least e0073, e0083 and r0318 saw the same training movie twice, so reserved tenths can share images with training frames. This can touch stopping and the second reserved 10%, not the validation scores.
12. **[does not affect a conclusion] Validation images in training.** Ten neurons share one validation image with training (cell 9), which is disclosed.
13. **[does not affect a conclusion] The alternative models were fitted on one draw only.** This is disclosed. Over all 73 neurons, `threshold_bb` reaches 1.13 times the BWT on median EV, above the 1.10 margin.
14. **[does not affect a conclusion] The reserved-tenth rule was changed after results were seen (cell 0).** This is disclosed, and the old choice is shown.
15. **[does not affect a conclusion] A1 suppression is printed as [0.0, 0.0, 0.0] (cell 34).** The rounding hides which orientation is largest, which is what the criterion asks.

**Checks that passed**
- The wavelet basis is orthonormal, with correct orientation labels.
- Boosting recovered a synthetic STRF.
- For the neurons in the zip files, repeated validation runs use the same movie.
- The jackknife SEM formula is right.
- The selection gives 96 neurons from three animals.

**Claims file:** I found no misreading that changes an outcome. Several criteria do not say what to do when their readings disagree (cluster-b-few-excitatory-many-suppressive, fig4-a2-broad-orientation, fig4-subclusters, fig8b-no-fit-quality-bias).

## C. What I could not check

- **Protocol and archive page:** `docs/protocol.md` and `docs/archives/` were not in my materials, so I relied on your summary of them.
- **Fits on real data:** I did not re-run them, as instructed. A per-neuron table (E, validation r, cluster label, primary orientation, scale and position, nonzero weights) would allow independent recomputation.
- **Preferred orientation and scale:** the only output is the faulty one in cell 36. A corrected count over all 96 neurons is needed.
- **E at peak latency:** needs its median, dip, Welch and animal results, per draw.
- **Jackknife E under other readings:** needs the ten values for the other draws and the whole-image region.
- **A1 suppression by orientation:** needs unrounded values.
- **Mother wavelets:** I could not compare them with `makebw.m`, only confirm that they are a valid basis.
- **Explainable-variance formula and the equation for E:** David and Gallant (2005) and the Figure 6 inset were not available.
- **Tar archives (V2Data09 and 18):** I did not stream them, so their non-NatRev areas and repeated movies are unchecked.

## End of run

18 turns, 3 minutes, $1.61 at API prices, result: success.
