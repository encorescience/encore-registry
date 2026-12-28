# hubner-2017 · verifier-1 · run 52119115111

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  find . -type f | head -100 | xargs ls -la; find . -name "*claims*" -type f | xargs cat
```

```
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 27 14:21 ./.bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 27 14:21 ./.bashrc
-rw-r--r-- 1 runner runner       0 Dec 27 14:51 ./.env
-rw-r--r-- 1 runner runner       0 Dec 27 14:51 ./.env.development
-rw-r--r-- 1 runner runner       0 Dec 27 14:51 ./.env.development.local
-rw-r--r-- 1 runner runner       0 Dec 27 14:51 ./.env.local
-rw-r--r-- 1 runner runner       0 Dec 27 14:51 ./.env.production
-rw-r--r-- 1 runner runner       0 Dec 27 14:51 ./.env.production.local
-rw-r--r-- 1 runner runner       0 Dec 27 14:51 ./.env.test
-rw-r--r-- 1 runner runner       0 Dec 27 14:51 ./.env.test.local
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 27 14:21 ./.gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 27 14:21 ./.github
-rw-r--r-- 1 runner runner       0 Dec 27 14:51 ./.gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 27 14:21 ./.idea
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 27 14:21 ./.mcp.json
-rw-r--r-- 1 runner runner       0 Dec 27 14:51 ./.npmrc
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 27 14:21 ./.profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 27 14:21 ./.ripgreprc
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 27 14:21 ./.vscode
-rw-r--r-- 1 runner runner       0 Dec 27 14:51 ./.yarnrc
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd  head -c 28000 hubner-2017.yaml
```

```
# Claims for Hübner, Verhoeven, Schmid, Müller, Tangermann & Kindermans (2017), PLoS ONE 12(4)
# e0175856, on Zenodo 5831826 ("Raw EEG Data for: Learning from Label Proportions in
# Brain-Computer Interfaces", version 1.0.0).
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-27, protocol as stated in docs/protocol.md, reader role.
#
# Text read: the version of record as served by Europe PMC (PMC5391120, open access JATS), full
# text with Methods, Results, legends, Table 1 and Discussion
# (paper/10.1371-journal.pone.0175856.txt). The article has no supplement. The stored text drops
# the equations and the figures (among them the mixing matrices and noise amplification factors
# printed inside Figure 2), and no PDF was supplied, so the equations and Figures 2 to 7 were read
# from the publisher's open access copy of the same article (journals.plos.org, 2026-12-27).
# Values said below to be "read from the figure" are readings by eye, except for Figure 6, whose
# coloured squares were counted from the image by a script. Figure 6 draws 62 columns, not 63, in
# both panels, so one of the 63 characters is not shown; counts from it are over 2418 characters
# (62 for each of 39 sentences) and the figure does not say which character is missing.
#
# Data: the paper cites Zenodo 10.5281/zenodo.192684, which its description says holds the
# preprocessed, epoched data of the online study (N = 13), the auditory and visual offline data
# used for the simulations (N = 5), and sequence.mat, "Sequence data necessary for applying LLP to
[... 389 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -c +28001 hubner-2017.yaml
```

```
averages at O1 over the N150 window [100 200] ms, taken as
    the difference of the two minima (the paper shows this only as curves in Figure 4, so the
    measure is the registry's). (3) Neither test of S11 in homogeneity-bootstrap is significant at
    0.05/13. Reproduced when all three hold, partially reproduced when part 1 and one other do.
- id: s4-performs-well-despite-violation
  statement: S4, the one subject whose target responses differed significantly between the
    sequences, nevertheless performed well.
  source: Results, Homogeneity, paragraph 1; Conclusion, paragraph 2; Figure 6A
  quote: We will later see that subject S4 nevertheless performed well
  depends_on:
  - homogeneity-bootstrap
  - fig6a-online-accuracy
  criterion: The paper gives no accuracy that counts as performing well, so the limit is the
    registry's. Reproduced when, in the selections of fig6a-online-accuracy, the share of
    characters of S4 spelled correctly is at least the average over the 13 subjects. The squares
    counted in Figure 6A give S4 about 95% against 84% on average. The post hoc errors of S4 (none in
    Figure 6B) are reported, and whether S4 is the significant subject in homogeneity-bootstrap is
    stated beside the outcome.
- id: fig6b-post-hoc
  statement: Re-analysing every character with the LLP classifier obtained at the end of its sentence
[... 148 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat llp.py
```

```
"""Loading and measures for the visual speller EEG of Zenodo 5831826 (Huebner et al. 2017).

Huebner, Verhoeven, Schmid, Mueller, Tangermann & Kindermans (2017), PLoS ONE 12(4) e0175856.

Each subjectNN.zip holds BrainVision recordings, one per group of 7 characters (3 blocks, one per
spelling of the sentence, of 9 runs). A file is fetched with one request into memory (Zenodo limits
the number of requests), its MD5 is checked, and the zip is read in place. Nothing is written to disk.

Where the parameters come from ("claims header" is the opening comment of claims/hubner-2017.yaml):

- Filter: third order Chebyshev Type II band-pass, 0.5 to 8 Hz [Methods, Preprocessing]. Attenuation
  and direction are open; FILTERS i, ii and iii are the claims header's readings, in which 0.5 and
  8 Hz are the stop-band edges, as the toolbox's cheby2 call takes them. Readings iv (forward) and v
  (forward and backward) take "between 0.5 and 8 Hz" as the pass band (-3 dB points of one pass, 20 dB).
  OFFLINE (v) and ONLINE (iv) are the readings adopted, as an assumption. The authors' own epochs of
  this study (Zenodo 192684, which the paper cites as its data) are zero phase and have about 6% of their
  power (1 to 13 Hz) above 8 Hz, which a filter with its stop band from 8 Hz would remove, so the offline analysis filtered
  both ways and 8 Hz is not the stop-band edge. Online only a forward filter is possible. FILTERS "dep" is
  not a reading of the paper: it is a third order Chebyshev II band-pass whose parameters were fitted
  here to the authors' own epoched data (Zenodo 192684, S1), which are zero phase and pass about 0.5
[... 445 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/nb.py <<'E'
import json
nb=json.load(open('reproduce_hubner_2017.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n##### [{i}] {c['cell_type']}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        print('--- out',o['output_type'])
        if 'text' in o: print(''.join(o['text'])[:9000])
        if 'data' in o:
            for k,v in o['data'].items():
                print(k, ''.join(v)[:5000] if k=='text/plain' else len(v))
E
python3 $TMPDIR/nb.py > $TMPDIR/nb.txt; wc $TMPDIR/nb.txt; head -c 28000 $TMPDIR/nb.txt
```

```
1196 14433 91989 /tmp/claude-1001/nb.txt

##### [0] markdown
# Learning from label proportions in a visual ERP speller (Huebner et al. 2017)

Tests the findings of Huebner, Verhoeven, Schmid, Mueller, Tangermann and Kindermans (2017), "Learning from label proportions in brain-computer interfaces: Online unsupervised learning with guarantees", PLoS ONE 12(4) e0175856, [doi:10.1371/journal.pone.0175856](https://doi.org/10.1371/journal.pone.0175856).

- **Dataset.** Zenodo record 5831826, version 1.0.0 ([doi:10.5281/zenodo.5831826](https://doi.org/10.5281/zenodo.5831826)), the raw EEG of the online study with 13 subjects. It is the only version of the deposit, so it is the one pinned. The MD5 of each file is printed in the data check.
- **Second deposit of the paper.** Zenodo record 192684 ([doi:10.5281/zenodo.192684](https://doi.org/10.5281/zenodo.192684)), which the paper cites. Its offline auditory and visual data are used for Figure 2, and its epochs of S6 to check the filter and the timing. Members of its zips are read by range and checked by their CRC.
- **Claims file.** `claims/hubner-2017.yaml`, written from the version of record (Europe PMC full text, with equations and figures read from the publisher's copy).
- **Open methods.** The paper does not fix the filter's attenuation, direction or whether 0.5 and 8 Hz are pass-band or stop-band edges. Five readings are run for every claim on the online study. i, ii and iii are the claims file's; iv (forward) and v (forward and backward) take 0.5 to 8 Hz as the pass band. v is adopted for offline analysis and iv for online decoding, as an assumption: the authors' own epochs are zero phase and hold activity above 8 Hz, and only a forward filter can run online. The claims file, written without the data, ranks i first; the outcome under i is given wherever it differs. "dep" is a filter fitted to the authors' epochs, a check and not a reading.

All claims are tested and none is blocked. The five claims on Figure 2 use rec
[... 384 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -c +28001 $TMPDIR/nb.txt | head -c 29000
```

```
: 63.7, 'P4': 57.2} visual {'P1': 97.8, 'P2': 93.8, 'P3': 91.7, 'P4': 77.5} | P1, P2 auditory > 70: True False | visual higher, all four: True | visual P1 to P3 at least 95: [True, False, False]
('a', 'train') auditory {'P1': 71.7, 'P2': 65.6, 'P3': 63.9, 'P4': 57.0} visual {'P1': 97.8, 'P2': 93.8, 'P3': 91.7, 'P4': 77.5} | P1, P2 auditory > 70: True False | visual higher, all four: True | visual P1 to P3 at least 95: [True, False, False]
('a', 'train') auditory {'P1': 71.7, 'P2': 65.7, 'P3': 63.9, 'P4': 56.9} visual {'P1': 97.8, 'P2': 93.7, 'P3': 91.7, 'P4': 77.5} | P1, P2 auditory > 70: True False | visual higher, all four: True | visual P1 to P3 at least 95: [True, False, False]
('a', 'train') auditory {'P1': 71.7, 'P2': 65.6, 'P3': 63.7, 'P4': 57.1} visual {'P1': 97.8, 'P2': 93.8, 'P3': 91.6, 'P4': 77.2} | P1, P2 auditory > 70: True False | visual higher, all four: True | visual P1 to P3 at least 95: [True, False, False]
('b', 'whole') auditory {'P1': 72.1, 'P2': 65.5, 'P3': 60.3, 'P4': 57.1} visual {'P1': 98.0, 'P2': 93.6, 'P3': 85.7, 'P4': 77.1} | P1, P2 auditory > 70: True False | visual higher, all four: True | visual P1 to P3 at least 95: [True, False, False]
('b', 'whole') auditory {'P1': 72.2, 'P2': 65.6, 'P3': 60.3, 'P4': 56.5} visual {'P1': 98.0, 'P2': 93.5, 'P3': 85.4, 'P4': 76.6} | P1, P2 auditory > 70: True False | visual higher, all four: True | visual P1 to P3 at least 95: [True, False, False]
('b', 'whole') auditory {'P1': 72.5, 'P2': 65.2, 'P3': 60.5, 'P4': 57.1} visual {'P1': 98.0, 'P2': 93.6, 'P3': 85.4, 'P4': 77.1} | P1, P2 auditory > 70: True False | visual higher, all four: True | visual P1 to P3 at least 95: [True, False, False]
('b', 'whole') auditory {'P1': 72.4, 'P2': 65.5, 'P3': 60.1, 'P4': 56.7} visual {'P1': 98.0, 'P2': 93.6, 'P3': 85.4, 'P4': 76.9} | P1, P2 auditory > 70: True False | visual higher, all four: True | visual P1 to P3 at least 95: [True, False, False]
('b', 'whole') auditory {'P1': 72.2, 'P2': 65.3, 'P3': 60.5, 'P4': 56
[... 384 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -c +57001 $TMPDIR/nb.txt | head -c 29000
```

```
(0.897, 0.975)}


##### [39] markdown
### fig5c-mean-convergence

> As data accumulate over a sentence, the LLP estimate of the target pattern of S6 in [120 200] ms stabilises towards the supervised mean, with the occipital negativity going from strong to weak.

##### [40] code
from scipy.stats import spearmanr
NC = [1, 3, 7, 14, 28, 42, 63]; w = (TIMES >= 120) & (TIMES <= 200); d = D[6]; occ = [d["channels"].index(c) for c in ("O1", "O2")]; fc = [d["channels"].index(c) for c in ("Fz", "Cz")]
for k in FILTERS:
    for b in (0, 1, 2):
        pat = np.array([reconstructed(d, k, slice(b * 63, b * 63 + n))[0][w].mean(0) for n in NC])
        for ref in ("sentence", "all"):
            c = slice(b * 63, b * 63 + 63) if ref == "sentence" else slice(None)
            true = (d["sums"][k][c].sum((0, 1)) / d["counts"][c].sum((0, 1))[:, None, None])[0][w].mean(0)
            dist = np.linalg.norm(pat - true, axis=1); neg = pat[:, occ].mean(1)
            ok1 = spearmanr(NC, dist)[0] < 0 and dist[-1] < dist[:3].min(); ok2 = neg[-1] > neg[0] and neg[0] < 0
            if k in READINGS or ref == "all":
[... 333 more lines not kept]
```

**Agent calls Bash**

```bash
cd  head -c 29000 paper/*.txt
```

**Agent calls Bash**

```bash
cd  tail -c +29001 paper/*.txt
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  tail -c +29001 paper/*.txt | head -c 22000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  tail -c +85500 $TMPDIR/nb.txt; ls $TMPDIR | head
```

```
20, 30, 63 characters [13, 3, 2, 0, 0]
subjects of the sentences below 70% after 10: [8, 8, 11]


##### [63] markdown
### fig7b-after-five-characters

> After 5 characters the LLP AUC lies between 65% and 90% for every subject and sentence, while the EM AUC is very spread out, from below chance to almost perfect.

##### [64] code
for k in FILTERS:
    v = LLP[k][:, 4]; print(f"LLP {k:4s} after 5 characters {v.min():.1f} to {v.max():.1f}; within 65 to 90: {((v >= 65) & (v <= 90)).sum()} of 39; all within 58.5 to 99: {bool(((v >= 58.5) & (v <= 99)).all())}")
for c in CONF:
    x = EM[c][:, :, 4]; v = LLP[c[0]][:, 4]
    print(f"EM {name(c)}: ranges {[(round(a, 1), round(b, 1)) for a, b in zip(x.min(1), x.max(1))]}; below 50: {(x < 50).sum(1)}, 95 or more: {(x >= 95).sum(1)}; all parts hold in {sum((q.min() < 50) & (q.max() >= 95) & (np.ptp(q) > np.ptp(v)) for q in x)} of 5 seeds")
--- out stream
LLP i    after 5 characters 64.1 to 88.5; within 65 to 90: 38 of 39; all within 58.5 to 99: True
LLP ii   after 5 characters 60.5 to 86.7; within 65 to 90: 33 of 39; all within 58.5 to 99: True
LLP iii  after 5 characters 66.8 to 89.0; within 65 to 90: 39 of 39; all within 58.5 to 99: True
LLP iv   after 5 characters 67.1 to 90.8; within 65 to 90: 38 of 39; all within 58.5 to 99: True
[... 54 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/t.py <<'E'
import sys; sys.path.insert(0,'.')
import numpy as np
try:
    import llp
except Exception as e:
    print('import',e); raise
rng=np.random.default_rng(0)
x=rng.standard_normal((300,20))@rng.standard_normal((20,20))
xc=x-x.mean(0)
try:
    from sklearn.covariance import ledoit_wolf; from sklearn.metrics import roc_auc_score
    c,s=ledoit_wolf(xc,assume_centered=True); m=llp.shrunk_cov(xc); print('LW reldiff',np.abs(m-c*300/299).max()/np.abs(c).max(),s)
    y=rng.random(300)<.3; print('auc',llp.auc(x[:,0],y),100*roc_auc_score(y,x[:,0]))
except ImportError as e: print(e)
print(np.linalg.pinv(llp.PI)); print({k:len(v)*(np.linalg.pinv(np.array(v))**2).sum() for k,v in llp.MATRICES.items()})
print(llp.FILTERS)
from scipy.signal import cheby2,sosfreqz
for k,(a,lo,hi,b) in llp.FILTERS.items():
    h=20*np.log10(np.abs(sosfreqz(cheby2(3,a,np.array([lo,hi])/500,'bandpass',output='sos'),[.5,1,5,8,10,13],fs=1000)[1]))*(2 if b else 1); print(k,h.round(1))
for m in llp.MATRICES:
  for r in 'ab': print(m,r,llp.group_sizes(llp.MATRICES[m],810,4050,r))
# synthetic speller
def sent(rng,d,snr):
    stim=np.zeros((63*68,42),bool); seq=np.zeros(63*68,int); t=np.zeros(63*68,bool); sel=np.flatnonzero(llp.SELECTABLE); att=[]
    for c in range(63):
        a=rng.choice(sel); att.append(a+1); i=c*68
        for q,L,k in [(1,8,3)]*4+[(2,18,2)]*2:
            for s in sel: stim[i+rng.choice(L,k,False),s]=True
            seq[i:i+L]=q; i+=L
        t[c*68:(c+1)*68]=stim[c*68:(c+1)*68,a]
    mu=rng.standard_normal(d); mu*=snr/np.linalg.norm(mu)
    return rng.standard_normal((len(t),d))+t[:,None]*mu,seq,stim,t,np.array(att)
for snr in (0,2):
    X,q,st,t,att=sent(rng,60,snr); o=llp.llp_sentence(X,q,st,t)
    e=llp.em_sentence(X,st,t,[[1,1],[2,1]])
    print(snr,'acc a,b,post',[(o[k]==att).mean().round(2) for k in('a','b','posthoc')],'curve',o['curve'][[0,4,19,62]].round(1),'EM',e[:,[0,4,9,62]].round(1),'sup',llp.supervised_auc(X,t))
# boot null
ch=31;keep=np.ones(31,bool);keep[:2]=False; R=[]
for i in range(60):
    ep=rng.standard_normal((800,91,31)).astype('f4'); ep=np.cumsum(ep,1)*.2
    tg=np.ones(800,bool);tg[600:]=False; tg[:]=True; sq=np.r_[np.ones(600,int),np.full(200,2)]
    a,b=ep[:600,20:],ep[600:,20:]; m1=(a.sum(0)[None]-a)/599
    d1=((a-m1)**2).sum((1,2)); d2=((a-b.mean(0))**2).sum((1,2))
    from scipy import stats; R.append((stats.ttest_rel(d1,d2).pvalue,stats.ttest_ind(d1,d2).pvalue))
R=np.array(R); print('null boot frac p<.00385 paired,two', (R<.05/13).mean(0),'median',np.median(R,0))
E
python3 $TMPDIR/t.py 2>&1 | tail -50
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/t.py", line 2, in <module>
    import numpy as np
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
cd $TMPDIR; for r in 5831826 192684; do curl -sS -m 60 https://zenodo.org/api/records/$r | python3 -I -c "
import json,sys
d=json.load(sys.stdin);print(d['id'],d['metadata']['title'],d['metadata'].get('version'));print(d['metadata']['description'][:3500])
for f in d['files']:print(f['key'],f['size'],f['checksum'])"; done
curl -sS -m 60 "https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0033758&type=manuscript" -o k.xml; ls -la k.xml
python3 -I - <<'E'
import re
t=re.sub(r'<[^>]+>',' ',open('k.xml',errors='replace').read());t=re.sub(r'\s+',' ',t)
for k in ('unit variance','bias term','zero mean','iterations','initiali','opposite','maximum value','Common Average'):
    for m in list(re.finditer(k,t))[:4]: print('*',k,':',t[max(0,m.start()-250):m.end()+250],'\n')
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; python3 -m venv v 2>&1 | tail -2; v/bin/pip -q install numpy scipy scikit-learn fsspec 2>&1 | tail -3; cd  timeout 1500 $TMPDIR/v/bin/python $TMPDIR/t.py 2>&1 | tail -60
```

**Agent calls Bash**

```bash
cd $TMPDIR; id=$(curl -sS -m 60 "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.1371/journal.pone.0033758&format=json" | grep -o 'PMC[0-9]\+' | head -1); echo "id $id"
curl -sSL -m 60 "https://www.ebi.ac.uk/europepmc/webservices/rest/$id/fullTextXML" -o k.xml; ls -la k.xml
python3 -I - <<'E'
import re
t=re.sub(r'<[^>]+>',' ',open('k.xml',errors='replace').read());t=re.sub(r'\s+',' ',t)
for k in ('unit variance','bias term','zero mean','iterations','initiali','opposite','maximum value','ormali[sz]'):
    for m in list(re.finditer(k,t))[:4]: print('*',k,':',t[max(0,m.start()-300):m.end()+300],'\n')
E
```

```
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
LW reldiff 0.00011332677666443913 0.06652170194359013
auc 52.26581178004781 52.26581178004781
[[ 3.36842105 -2.36842105]
 [-0.42105263  1.42105263]]
{'P1': np.float64(21.777777777777782), 'P2': np.float64(38.30470914127425), 'P3': np.float64(55.85204736767015), 'P4': np.float64(375.2499999999996)}
{'i': (20, 0.5, 8, False), 'ii': (50, 0.5, 8, False), 'iii': (20, 0.5, 8, True), 'iv': (20, np.float64(0.3366394574434751), np.float64(11.879138289782144), False), 'v': (20, np.float64(0.3366394574434751), np.float64(11.879138289782144), True), 'dep': (80, 0.036, 160, True)}
i [-20.   -0.1  -1.2 -20.  -27.2 -20.5]
ii [-50.  -15.3 -25.2 -50.  -57.2 -50.5]
iii [-40.   -0.3  -2.5 -40.  -54.3 -40.9]
iv [ -3.   -0.   -0.1  -3.   -9.9 -31. ]
v [ -6.   -0.   -0.2  -6.  -19.9 -62.1]
dep [-4.6 -0.  -0.  -0.3 -1.2 -5.3]
P1 a [array([810,   0]), array([1350, 2160])]
P1 b [array([810,   0]), array([1350, 2700])]
P2 a [array([624, 185]), array([1041, 1481])]
P2 b [array([383, 426]), array([ 639, 3410])]
P3 a [array([442, 236, 131]), array([ 737,  944, 1049])]
P3 b [array([148, 372, 289]), array([ 247, 1488, 2314])]
[... 7 more lines not kept]
```

Result: the fetched text is not kept.

**Agent**

## A. Outcomes

All 25 claims in the claims file are tested and none is blocked. I judged them under the notebook's adopted filters, v offline and iv online, and note where another reading changes the outcome.

| Claim | Outcome | Reason |
|---|---|---|
| fig2-llp-above-chance | reproduced | The lowest subject-averaged AUC over all matrices, sizes, readings and seeds is 51.85% auditory and 58.8% visual (cell 11). It is above 50% everywhere, but only barely for P4 on auditory data. |
| fig2-visual-better-than-auditory | not_reproduced | At 4860 epochs, auditory P2 is about 65.5%, not above 70%. Visual P2 is about 93.7% and P3 is 85 to 92%, not at least 95% (cell 14). Partial needs auditory P1 and P2 both above 70%, and this fails in every reading and seed. Visual is higher than auditory for all four matrices. |
| fig2-naf-ranking | reproduced | The NAFs are 21.78, 38.30, 55.85 and 375.25, which I recomputed. The order holds at 8 of 8 points in both paradigms, all readings and all seeds (cell 16). |
| fig2-llp-needs-more-data | reproduced | Supervised exceeds LLP everywhere (smallest gap 1.03 points) and every curve rises (cell 18). |
| fig2-two-sequences-beat-three | reproduced | P2 minus P3 is 1.0 to 3.8 points auditory and 2.9 to 9.7 visual, and P2 has the lower NAF (cell 20). |
| fig3-n150 | reproduced (depends on filter) | Reading v gives -7.31 uV and 155.4 ms, with the non-target minimum below half (cell 24). Reading iii is partial. Readings i, ii and iv miss both means. |
| fig3-p300 | reproduced (depends on filter) | Reading v gives 1.87 uV and 396.2 ms (cell 26). Readings iii and iv are partial. Readings i and ii fail both. |
| table1-supervised-auc | reproduced | The mean is 97.75% under v. All readings give 94.2 to 97.75%, within 4.75 of 97.5 (cell 28). |
| homogeneity-bootstrap | partially_reproduced | Under v, the paired test on 31 channels finds S4 and S8 targets, and the two-sample tests find none; both are partial. The paired test on 29 channels finds three, which fails (cell 33). No combination gives S4 alone. |
| fig4-s11-sequences-similar | reproduced | The four S11 correlations are 0.931 to 0.980 under v (cell 35). Only reading ii falls below 0.9. |
| fig5ab-reconstructed-means | reproduced | S6 under v gives 0.936 for targets and 0.979 for non-targets (cell 38). Reading iv is partial (target 0.874) and reading ii fails. |
| fig5c-mean-convergence | reproduced (sentence 2 only) | Under v, sentence 2 has distance rho of -0.96 or -1.00, and O1/O2 goes from -22.6 to -9.0 uV (cell 40). The criterion accepts one reading. In sentences 1 and 3 the negativity does not weaken. |
| fig6a-online-accuracy | reproduced | 83.9% under (iv, b), and 78.8 to 85.2% over all readings, against 84.5 ± 8.45. Chance is 3.1%, against the paper's 3% (cell 44). |
| fig6a-accuracy-after-ramp-up | reproduced | 90.2% from character 8 on, against 33.0% for characters 1 to 7 (cell 46). |
| fig6a-all-but-s11 | reproduced | S11 is at 29.6% and the next lowest is S8 at 73.0%; both are fully recorded online (cell 48). |
| s11-low-snr | reproduced | S11 has the lowest AUC (89.21%), the smallest N150 difference (0.30 uV, next 2.81), and no significant homogeneity test (cells 33, 52). |
| s4-performs-well-despite-violation | reproduced | S4 is at 92.1% against a mean of 83.9%, with 0 post hoc errors (cell 50). S4's online selections are entirely recomputed. S4 is significant only in the paired tests, and not alone. |
| fig6b-post-hoc | not_reproduced | 8 subjects have at most one error, outside 10 ± 1. Readings i and ii give 6 and 5; iii, iv and v give 8 (cell 54). The criterion defines no partial outcome. Overall accuracy is high (96.8%). |
| fig6b-resolves-online-errors | reproduced | 73 to 83% of online errors are right post hoc under the adopted online reading, and at least 62% under any reading (cell 56). |
| fig7a-llp-steady-improvement | reproduced | The mean goes 74.0, 79.5, 86.2, 90.7% at 1, 5, 20 and 63 characters, with a minimum of 63.6% (cell 60). The whole-sentence reading also passes under v, narrowly (minimum 50.1%). |
| fig7a-em-dichotomous | partially_reproduced (depends on reading) | With v and bias, the claims file's best-supported EM reading, both groups are present in only 1 of 5 seeds, because 3 sentences rather than 4 are below 70% (cell 62). No bias, or bias with scaled features, gives 5 of 5. |
| fig7b-after-five-characters | reproduced | LLP spans 66.9 to 91.8%, inside 58.5 to 99, with 38 of 39 inside 65 to 90. All EM parts hold in 5 of 5 seeds with v and bias (cell 64). |
| fig7a-em-beats-llp-at-end | reproduced | EM is above LLP in 39 of 39 sentences. Mean EM is 98.4% against 97.5% supervised (cell 66). EM slightly exceeds supervised rather than "almost reaching" it, but it is scored on its training data. |
| fig7a-llp-and-em-lead-at-different-times | reproduced | Characters 1 to 3: LLP 76.0%, EM 56 to 59%. After 63: LLP 90.7%, EM 98.4% (cell 68). |
| optical-markers-improve-auc | partially_reproduced | The gain under v is 0.225 points (0.231% relative), positive but outside 0.5 ± 0.05 (cell 30). No filter reading falls within tolerance. |

## B. Problems

1. **[affects a conclusion] Filter choice (`llp.FILTERS`, cells 0, 7, 24, 26).**
   - Readings iv and v are the author's additions, and v is adopted over the claims file's best-supported reading i. This moves fig3-n150 and fig3-p300 from not_reproduced to reproduced.
   - The assumption is stated and has evidence. The authors' S6 epochs correlate at 0.969 with v, 0.906 with iii and 0.514 with i. For online decoding, iv with (b) agrees best with the recorded outcomes (93.9%).
   - Placing 0.5 and 8 Hz at -3 dB is not the usual meaning of Chebyshev II edges. Run in both directions, v is -6 dB there.
   - The best match to the deposit is "dep" (0.988), and it gives an N150 of -9.01 uV, outside tolerance. So v is not shown to be the filter behind Table 1. The conclusion should state this dependence.

2. **[affects a conclusion] EM features (`em_sentence`, cells 58, 62).**
   - Kindermans et al. 2012 lists "Normalization of each EEG channel to zero mean and unit variance" in its preprocessing, just before the bias term. I checked this in its full text.
   - The claims file omits this step, and the notebook presents scaling only as a third configuration without citing it.
   - It is arguably part of "the same parameters as described in [22]", and it changes fig7a-em-dichotomous from 1 of 5 to 5 of 5 seeds.
   - The notebook's version divides each feature by its standard deviation over the whole sentence. That uses future epochs, does not centre, and works per feature rather than per channel.

3. **[affects a conclusion] The homogeneity test is biased by unequal counts (`bootstrap_test`, cell 33).**
   - The sequence 2 target mean uses 756 epochs and the sequence 1 mean 2267. Under perfect homogeneity the expected change in squared distance is about 1/2267 - 1/756 = -0.09%.
   - Most subjects' target values are of this size (-0.06 to -0.18%). Only S4 (-0.87%), S8 (-0.58%) and S9 (-0.27%) clearly exceed it.
   - In my synthetic homogeneous data with the same 3:1 ratio, the paired test rejected at 0.05/13 in 67% of runs and the two-sample test in none.
   - This is a weakness of the paper's method and not a coding error. A count of paired rejections, or the two-sample p-values near 1, should not be read as clean evidence for or against homogeneity.

4. **[affects a conclusion] fig2 simulation inputs are not fully checked (`load_offline`, cells 3, 14).**
   - The features have 378 columns, which is 63 channels, where the paper says 64. The notebook does not mention this.
   - It also never says whether EOG was already regressed out of the deposited epochs, which the criterion requires.
   - Either could contribute to the shortfall for P2 and P3. The one channel-related variant (dropping Fp1 and Fp2) changes little.

5. **[does not affect a conclusion] Mixed online outcomes (cell 42).**
   - 1447 of 2457 characters are recorded and 1010 are recomputed. S1 to S5 are entirely recomputed.
   - The meaning of S 50 and S 51 is inferred. It is well supported: 0 of 23 first characters are correct, S8 and S11 match Figure 6A, and agreement with recomputation is 93.9%.
   - The 0 of 23 also supports reading (b) over the claims file's preferred (a).

6. **[does not affect a conclusion] fig5c rests on one sentence of three (cell 40).** Under v, O1/O2 at one character is +22.5 uV in sentence 1 and -2.4 uV in sentence 3, so "strong to weak" is not general.

7. **[does not affect a conclusion] S6 marker problem (cells 6, 7).** Four runs lack optical markers, and software marker plus median delay is a reasonable substitute. The authors' own epochs appear to be cut 60 ms early in those runs. This plausibly explains the S6 AUC difference (99.54 here, 97.12 in Table 1), and it means Table 1's S6 row is not a clean target.

8. **[does not affect a conclusion] Label in cell 52.** "Smallest p of S11, any combination" takes only the paired tests. Cell 33 shows no S11 test is significant in either form.

9. **[does not affect a conclusion] Stimulus asynchrony (cell 3).** It averages 253.6 ms and alternates between about 14 and 16 frames, against the paper's 250 ms. The notebook reports this.

**Code checks that passed**
- `shrunk_cov` matches scikit-learn's Ledoit-Wolf up to the n/(n-1) factor, and `auc` matches `roc_auc_score`.
- The LLP inverse gives 3.37, -2.37, -0.42 and 1.42.
- `group_sizes` follows the matrices.
- On a synthetic speller with no signal, `llp_sentence` decodes at chance. With signal, it decodes 94 to 100% correctly and EM converges.
- Supervised folds are chronological with no leakage. LLP and EM do not use labels for training.
- Values from the paper are used only for comparison.

## C. What I could not check

- **Which filter produced Table 1.** Adding N150, P300 and AUC computed directly from the authors' epochs (record 192684, all 13 subjects), beside Table 1, would settle problem 1. The notebook gives only the AUC, and only for S6.
- **Whether EOG was regressed out, and which channel is missing.** Printing the channel list of the simulation files and the relevant text of `description.pdf` in record 192684 would answer this. I saw that file in the listing but did not download it.
- **Whether the homogeneity hits exceed the count bias.** A permutation of sequence labels within class, or a test with matched epoch counts, would show this.
- **EM with the cited normalisation.** A run normalised per channel to zero mean and unit variance, using only data up to the current character, would settle fig7a-em-dichotomous.
- **Which subjects drive the post hoc miss.** Figure 6B's per-subject error counts beside the notebook's would help. Here S1, S2, S3, S8 and S11 exceed one error under v, while the claims file names only S3, S8 and S11.
- **Marker parsing and raw file reading.** I checked these only through the notebook's printed counts, since I did not load the data.

## End of run

16 turns, 3 minutes, $1.28 at API prices, result: success.
