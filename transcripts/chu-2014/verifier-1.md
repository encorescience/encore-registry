# chu-2014 · verifier-1 · run 50987972009

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  find . -type f -size +0 | grep -v '^./.claude' | xargs ls -la; for f in $(find . -name '*claims*' -type f); do cat $f; done
```

```
-rw-r--r-- 1 runner runner   75506 Dec 22 06:29 ./chu-2014.yaml
-rw-r--r-- 1 runner runner 3109566 Dec 22 06:41 ./paper/10.1016-j.visres.2014.01.008.pdf
-rw-r--r-- 1 runner runner  117037 Dec 22 06:41 ./paper/10.1016-j.visres.2014.01.008.txt
-rw-r--r-- 1 runner runner    5451 Dec 22 06:41 ./paper/pvc-5.data-description.txt
-rw-r--r-- 1 runner runner   15344 Dec 22 06:29 ./pvc5.py
-rw-r--r-- 1 runner runner  279656 Dec 22 06:29 ./reproduce_chu_2014.ipynb
```

**Agent calls Bash**

```bash
cd  head -c 40000 chu-2014.yaml
```

**Agent calls Bash**

```bash
cd  tail -c +40001 chu-2014.yaml
```

```
<persisted-output>
Output too large (39.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/f75e2f97-8df2-472f-922e-f8341d7bc80a/tool-results/b6hdlmcan.txt

Preview (first 2KB):
# Claims for Chu, Chien & Hung (2014), "Tuning dissimilarity explains short distance decline of
# spontaneous spike correlation in macaque V1", Vision Research 96, 113-132,
# doi:10.1016/j.visres.2014.01.008, on CRCNS data set pvc-5.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# protocol as stated in docs/protocol.md.
#
# Text read: paper/10.1016-j.visres.2014.01.008.txt, main text, Methods, tables and legends. Its
# header calls it the version of record; its pages are the publisher's "article in press" proof
# (4 February 2014, 20 pages). The proof's line numbers fall inside the sentences and words broken
# at a line end have lost their hyphen, so quotes are cut with "..." at line ends.
# Not read: the supplementary material (Figs S1 to S3), which is cited but not supplied. The main
# text carries every number used here and the whole Methods; only figs1-temporal-cutoff,
# figs2-evoked-vs-spontaneous, od-third-monkey and part of fig8-layer4-od lean on it, and each says
# so. The first reader could not render the PDF and saw no figure. The check of 2026-12-22 rendered it
# (PyMuPDF) and read Figures 1 to 11; values read off a figure are approximate and are said to be so.
# The data description (paper/pvc-5.data-description.txt) was read only to know what the data set
[... 10 more lines not kept]
```

```
<persisted-output>
Output too large (34.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/f75e2f97-8df2-472f-922e-f8341d7bc80a/tool-results/byocowzy1.txt

Preview (first 2KB):
1 STRF
    value: 6.5
    tolerance: 0.65
    unit: percent
  - quantity: M2 STRF
    value: 4.0
    tolerance: 0.4
    unit: percent
  - quantity: M1 color
    value: 4.6
    tolerance: 0.8
    unit: percent
  - quantity: M2 color
    value: 3.2
    tolerance: 0.4
    unit: percent
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat pvc5.py paper/pvc-5.data-description.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/nb.py <<'E'
import json,sys
nb=json.load(open('reproduce_chu_2014.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f'\n##### [{i}] {c["cell_type"]}'); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        d=o.get('data',{})
        t=''.join(o.get('text',d.get('text/plain','')) ) if 'ename' not in o else o['ename']+o['evalue']
        print('--- OUT', [k for k in d]); print(t)
E
python3 $TMPDIR/nb.py > $TMPDIR/nb.txt; wc $TMPDIR/nb.txt; head -c 48000 $TMPDIR/nb.txt
```

```
<persisted-output>
Output too large (46.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/f75e2f97-8df2-472f-922e-f8341d7bc80a/tool-results/bgbh3sy9e.txt

Preview (first 2KB):
  1984  21137 132226 /tmp/claude-1001/nb.txt

##### [0] markdown
# Tuning similarity, distance and spontaneous spike correlation in macaque V1 (Chu et al. 2014)

Paper. Chu, Chien and Hung (2014), "Tuning dissimilarity explains short distance decline of spontaneous spike correlation in macaque V1", Vision Research 96, 113-132, [doi:10.1016/j.visres.2014.01.008](https://doi.org/10.1016/j.visres.2014.01.008).

Data set. [CRCNS pvc-5](https://crcns.org/data-sets/vc/pvc-5), doi:10.6080/K0J1012K, version `unversioned`. CRCNS does not version its data sets, so there is one published version to choose. The MD5 sum of the file read is that of `crcns-pvc5.zip` in the data set's `checksums.md5`, printed below. The zip is opened in place over range requests.

Claims. `claims/chu-2014.yaml`, written from the publisher's article in press proof (4 February 2014) of the paper. The supplement (Figures S1 to S3) was not available.

What can be tested. The paper has two monkeys, M1 and M2, and a third for one control. The data set holds M1 only: pairwise tuning similarities, distances and correlogram measures of 2278 pairs, and the spikes of the spontaneous block. 40 claims are tested in M1 and 14 are blocked.

| Claim | Tested |
|---|---|
| `sample-units-pairs` | yes, in M1 |
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -c +48001 $TMPDIR/nb.txt; ls docs 2>&1
```

```
Exit code 2
len(g)}, {100 * g.mean():.1f}%; different channels {int(g[diff].sum())} of {int(diff.sum())}, {100 * g[diff].mean():.1f}%; kept by Tag {int(g[MASK['c'][at]].sum())}")
print("range over five seeds, window, one train, every third unit:", [int(pvc5.jitter_test(trains[::3], 0, False, int(rng_for("fig7-significant-fraction", o).integers(2**31)))[0].sum() / 2) for o in SEEDS])
print("paper, M1: 404 of 2278, 18% (tolerance 40.4: 364 to 444)")
--- OUT []
file's SigPairs, set (a): 441 of 2278, 19.4%
file's SigPairs, set (b): 428 of 2257, 19.0%
file's SigPairs, set (c): 425 of 2196, 19.4%
recomputed, window, one train    (67 units): all 510 of 2211, 23.1%; different channels 491 of 2190, 22.4%; kept by Tag 490
recomputed, window, both         (67 units): all 491 of 2211, 22.2%; different channels 471 of 2190, 21.5%; kept by Tag 468
recomputed, +-25 ms, one train   (67 units): all 463 of 2211, 20.9%; different channels 443 of 2190, 20.2%; kept by Tag 442
recomputed, +-25 ms, both        (67 units): all 489 of 2211, 22.1%; different channels 468 of 2190, 21.4%; kept by Tag 466

--- OUT []
range over five seeds, window, one train, every third unit: [62, 50, 57, 56, 56]
paper, M1: 404 of 2278, 18% (tolerance 40.4: 364 to 444)


##### [43] markdown
## Raw peak height and distance (Figure 6H)
[... 155 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "chu-2014.yaml",
 "allow_large": true
}
```

```
1	# Claims for Chu, Chien & Hung (2014), "Tuning dissimilarity explains short distance decline of
2	# spontaneous spike correlation in macaque V1", Vision Research 96, 113-132,
3	# doi:10.1016/j.visres.2014.01.008, on CRCNS data set pvc-5.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
5	# protocol as stated in docs/protocol.md.
6	#
7	# Text read: paper/10.1016-j.visres.2014.01.008.txt, main text, Methods, tables and legends. Its
8	# header calls it the version of record; its pages are the publisher's "article in press" proof
9	# (4 February 2014, 20 pages). The proof's line numbers fall inside the sentences and words broken
10	# at a line end have lost their hyphen, so quotes are cut with "..." at line ends.
11	# Not read: the supplementary material (Figs S1 to S3), which is cited but not supplied. The main
12	# text carries every number used here and the whole Methods; only figs1-temporal-cutoff,
13	# figs2-evoked-vs-spontaneous, od-third-monkey and part of fig8-layer4-od lean on it, and each says
14	# so. The first reader could not render the PDF and saw no figure. The check of 2026-12-22 rendered it
15	# (PyMuPDF) and read Figures 1 to 11; values read off a figure are approximate and are said to be so.
16	# The data description (paper/pvc-5.data-description.txt) was read only to know what the data set
17	# is meant to hold; no claim or criterion comes from it.
18	# Code: the paper links none. It names only the deposit at http://crcns.org/.
19	# p-values printed as powers of ten (10^-5, 10^-10, 10^-18, 10^-30, and 1.4*e-07 in Figure 6I) have
20	# a garbled or unusual form in the text, so the checker reports them; they were confirmed by reading.
[... 1365 more lines not kept]
```

**Agent calls Bash**

```bash
echo $TMPDIR; cp $TMPDIR/nb.txt .nb_dump.txt; wc .nb_dump.txt
```

```
/tmp/claude-1001
  1984  21137 132226 .nb_dump.txt
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "allow_large": true
}
```

```
1	
2	##### [0] markdown
3	# Tuning similarity, distance and spontaneous spike correlation in macaque V1 (Chu et al. 2014)
4	
5	Paper. Chu, Chien and Hung (2014), "Tuning dissimilarity explains short distance decline of spontaneous spike correlation in macaque V1", Vision Research 96, 113-132, [doi:10.1016/j.visres.2014.01.008](https://doi.org/10.1016/j.visres.2014.01.008).
6	
7	Data set. [CRCNS pvc-5](https://crcns.org/data-sets/vc/pvc-5), doi:10.6080/K0J1012K, version `unversioned`. CRCNS does not version its data sets, so there is one published version to choose. The MD5 sum of the file read is that of `crcns-pvc5.zip` in the data set's `checksums.md5`, printed below. The zip is opened in place over range requests.
8	
9	Claims. `claims/chu-2014.yaml`, written from the publisher's article in press proof (4 February 2014) of the paper. The supplement (Figures S1 to S3) was not available.
10	
11	What can be tested. The paper has two monkeys, M1 and M2, and a third for one control. The data set holds M1 only: pairwise tuning similarities, distances and correlogram measures of 2278 pairs, and the spikes of the spontaneous block. 40 claims are tested in M1 and 14 are blocked.
12	
13	| Claim | Tested |
14	|---|---|
15	| `sample-units-pairs` | yes, in M1 |
16	| `double-detections` | blocked, data missing |
17	| `figs1-temporal-cutoff` | blocked, data missing |
18	| `fig1de-od-depth` | yes, in M1 |
19	| `fig1f-od-similarity-skew` | yes, in M1 |
20	| `fig2g-3g-4h-unimodal-similarities` | yes, in M1 |
[... 1965 more lines not kept]
```

**Agent calls Bash**

```bash
cd  rm -f .nb_dump.txt; grep -n -E "^2\.4|2\.4\.[0-9]+\. |^2\.2" paper/10*.txt | head -40; awk '/2\.4\.3\. /{f=1} /2\.4\.4\. /{f=0} f' paper/10*.txt | head -90; echo =======; awk '/2\.4\.8\. /{f=1} /^3\. Results|3\.1\. /{f=0} f' paper/10*.txt | head -330
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  curl -s -m 60 https://crcnsarchive.s3-us-west-2.amazonaws.com/pvc-5/filelist.txt | head -90; curl -s -m 60 https://crcnsarchive.s3-us-west-2.amazonaws.com/pvc-5/checksums.md5; curl -s -m 60 'https://crcnsarchive.s3-us-west-2.amazonaws.com/?list-type=2&prefix=pvc-5/' | head -c 1500; curl -sI -m 60 https://crcnsarchive.s3-us-west-2.amazonaws.com/pvc-5/crcns-pvc5.zip | head; python3 -c "import numba,fsspec,scipy;print('ok')"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd  awk '/^=== page 7/{f=1} f' paper/10*.txt | grep -v -E '^[0-9]{1,4}$' | tr '\n' ' ' | grep -o -E '3\.3\. .{0,60}|.{700}Correlation probability declined.{1500}|3\.4\. .{4500}|.{300}404/2278.{900}|.{200}weakly correlated with distance.{600}' ; python3 -c "import fitz;print(fitz.__doc__)"; python3 -c "import numpy,scipy,yaml;print('np')"; which pdftoppm
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  awk '/2\.4\.3\. /{f=1} /2\.4\.4\. /{f=0} f' paper/10*.txt | grep -v -E '^[0-9]{1,4}$' | tr '\n' ' ' | tail -c 3000; echo; echo ==R; awk '/^3\.5\. |^3\.5\.1/{f=1} /^4\. /{f=0} f' paper/10*.txt | grep -v -E '^[0-9]{1,4}$' | tr '\n' ' ' | head -c 24000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > lsz.py <<'E'
import urllib.request,struct
u="https://crcnsarchive.s3-us-west-2.amazonaws.com/pvc-5/crcns-pvc5.zip"
b=urllib.request.urlopen(urllib.request.Request(u,headers={"Range":"bytes=-65536"})).read()
p=b.find(b"PK\x01\x02")
while p>=0 and b[p:p+4]==b"PK\x01\x02":
    cs,us,n,e,c=struct.unpack("<IIHHH",b[p+20:p+34]); nm=b[p+46:p+46+n].decode()
    if '__MACOSX' not in nm: print(us,nm)
    p+=46+n+e+c
E
python3 -I lsz.py; python3 - <<'E'
import re
t=open('chu-2014.yaml').read().split('\nchecks:')[0]
print(len(re.findall(r'^- id: ',t,re.M)))
E
```

```
0 crcns-pvc5/
34759 crcns-pvc5/M1_CCG.mat
17720 crcns-pvc5/M1_Colorsimi.mat
4416 crcns-pvc5/M1_distance.mat
11015 crcns-pvc5/M1_ODsimi.mat
17664 crcns-pvc5/M1_SF_phase_Ori_simi.mat
17700 crcns-pvc5/M1_STRFsimi.mat
0 crcns-pvc5/rawSpikeTime/
7159764 crcns-pvc5/rawSpikeTime/times_090425blk10_ch100.mat
5431278 crcns-pvc5/rawSpikeTime/times_090425blk10_ch101.mat
4874102 crcns-pvc5/rawSpikeTime/times_090425blk10_ch102.mat
2392538 crcns-pvc5/rawSpikeTime/times_090425blk10_ch103.mat
393599 crcns-pvc5/rawSpikeTime/times_090425blk10_ch106.mat
3018217 crcns-pvc5/rawSpikeTime/times_090425blk10_ch107.mat
2833234 crcns-pvc5/rawSpikeTime/times_090425blk10_ch108.mat
4890619 crcns-pvc5/rawSpikeTime/times_090425blk10_ch109.mat
2507085 crcns-pvc5/rawSpikeTime/times_090425blk10_ch110.mat
6119421 crcns-pvc5/rawSpikeTime/times_090425blk10_ch111.mat
508060 crcns-pvc5/rawSpikeTime/times_090425blk10_ch112.mat
5097368 crcns-pvc5/rawSpikeTime/times_090425blk10_ch114.mat
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python3 -m venv v && v/bin/pip -q install numpy scipy numba fsspec aiohttp pymupdf 2>&1 | tail -3; cat > r.py <<'E'
import fitz,sys
d=fitz.open('paper/10.1016-j.visres.2014.01.008.pdf')
for p in (8,12,13): d[p-1 if p<13 else p-1].get_pixmap(dpi=110).save(f'/tmp/claude-1001/p{p}.png')
for i,pg in enumerate(d):
    t=pg.get_text()
    for f in ('Fig. 1. ','Fig. 8. ','Fig. 5. ','Fig. 6. '): 
        if f in t: print(f,i+1)
E
v/bin/python r.py; sed -n '/^3\.4\. /,/^3\.5\. /p' paper/10*.txt | grep -v -E '^[0-9]{1,4}$' | tr '\n' ' ' | head -c 3500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > fig.py <<'E'
import pymupdf as f
d=f.open('paper/10.1016-j.visres.2014.01.008.pdf')
for p in (3,13):
    d[p-1].get_pixmap(dpi=130).save(f'/tmp/claude-1001/p{p}.png')
E
v/bin/python fig.py; ls *.png
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > syn.py <<'E'
import sys; sys.path.insert(0,'
import numpy as np, pvc5, time
from scipy import stats
from pvc5 import *
rng=np.random.default_rng(1); t0=time.time()
# cch vs brute
a=np.sort(rng.random(300)*20000); b=np.sort(rng.random(300)*20000)
D=(b[None]-a[:,None]).ravel(); print('cch ok',(cch(a,b)==np.histogram(D,np.arange(-50.5,51.5))[0]).all())
# jitter: independent trains -> FP; one synchronous pair
T=300e3; tr=[np.sort(rng.random(1500)*T) for _ in range(24)]
tr[1]=np.sort(np.r_[tr[0][:150]+rng.normal(0,1,150),tr[1][150:]])
tr[1]=tr[1][(tr[1]>0)&(tr[1]<T)]
for mode in (0,1):
  for both in (False,True):
    g,r,s=jitter_test(tr,mode,both,3); iu=np.triu_indices(24,1)
    print('jitter',mode,both,'synch pair sig',g[0,1],'strength',round(s[0,1],4),'raw',round(r[0,1],4),'FP',(g[iu].sum()-g[0,1])/275)
# GLM recovery
n=68;i,j=np.triu_indices(n,1);X=rng.normal(0,.3,(2278,5)); beta=np.array([0,1,2.5,2,-.5])
p=1/(1+np.exp(-(-1.6+X@beta)));Z=rng.random(2278)<p;Y=np.exp(-6.5+X@[0,.5,.3,.8,0]+rng.normal(0,.5,2278))
P=Pairs(X,Z,Y,i,j)
r=cross_validate(P,[0,1,2,3,4],rng); q=cross_validate(P,[0,1,2,3,4],rng,kind='pair')
print('indep pairs: EV CP cell/pair',r['cp'].mean(),q['cp'].mean(),'CS',r['cs'].mean(),q['cs'].mean(),'b',r['b_cp'].mean(0).round(2),r['b_cs'].mean(0).round(2),'HL median p',np.median(r['hl_p']))
tr_,te=P.split(rng); print('overlap cells',set(np.r_[i[tr_],j[tr_]])&set(np.r_[i[te],j[te]]),tr_.sum(),te.sum())
# unit effect -> cell-CV drop
u=rng.normal(0,.8,n); Z2=rng.random(2278)<1/(1+np.exp(-(-1.8+X@beta+u[i]+u[j]))); P2=Pairs(X,Z2,Y,i,j)
print('with unit effects EV cell/pair',cross_validate(P2,[0,1,2,3,4],rng)['cp'].mean(),cross_validate(P2,[0,1,2,3,4],rng,kind='pair')['cp'].mean())
# shuffle
pos=rng.integers(0,8,n);rate=rng.gamma(2,6,n);s,k=shuffled(P,pos,rate,rng);print('shuffle CP',s.Z.mean(),P.Z.mean(),'kept',k)
y=Z.astype(float);sc=X[:,2];print('auc',auc(y,sc),stats.mannwhitneyu(sc[y>0],sc[y==0])[0]/(y.sum()*(1-y).sum()))
# LR null calibration
lr=[2*(loglik_cp(X_,y_)-loglik_cp(X_[:,1:4],y_)) for X_,y_ in ((x:=rng.normal(size=(600,5)),(rng.random(600)<1/(1+np.exp(-x[:,1]))).astype(float)) for _ in range(300))]
print('LR FP',np.mean(stats.chi2.sf(lr,2)<.05),'time',time.time()-t0)
E
timeout 300 v/bin/python syn.py
```

```
Exit code 1
  File "/tmp/claude-1001/syn.py", line 31
    lr=[2*(loglik_cp(X_,y_)-loglik_cp(X_[:,1:4],y_)) for X_,y_ in ((x:=rng.normal(size=(600,5)),(rng.random(600)<1/(1+np.exp(-x[:,1]))).astype(float)) for _ in range(300))]
                                                                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^
SyntaxError: assignment expression cannot be used in a comprehension iterable expression
```

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python - <<'E'
t=open('syn.py').read().split('\n')
k=[n for n,l in enumerate(t) if l.startswith('lr=[')][0]
t[k]='''lr=[]
for _ in range(300):
    x=rng.normal(size=(600,5));y_=(rng.random(600)<1/(1+np.exp(-x[:,1]))).astype(float)
    lr.append(2*(loglik_cp(x,y_)-loglik_cp(x[:,1:4],y_)))'''
open('syn.py','w').write('\n'.join(t))
E
timeout 300 v/bin/python syn.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p3.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p13.png"
}
```

```
cch ok True
jitter 0 False synch pair sig True strength 0.0373 raw 0.044 FP 0.04727272727272727
jitter 0 True synch pair sig True strength 0.0367 raw 0.044 FP 0.05090909090909091
jitter 1 False synch pair sig True strength 0.0373 raw 0.044 FP 0.025454545454545455
jitter 1 True synch pair sig True strength 0.0373 raw 0.044 FP 0.04727272727272727
indep pairs: EV CP cell/pair 10.610005063109458 11.528286372198272 CS 10.512522459338186 14.862339199313064 b [ 0.1   1.01  2.39  2.14 -0.25] [0.   0.49 0.34 0.95 0.08] HL median p 0.18699565543157273
overlap cells set() 561 561
with unit effects EV cell/pair 9.48920035102997 11.595270758980691
shuffle CP 0.1922739244951712 0.20149253731343283 kept 1
auc 0.6661971611685417 0.6661971611685417
LR FP 0.043333333333333335 time 21.98453998565674
Shell cwd was reset to
```

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
cd  ls -d __pycache__ && ls __pycache__ && rm -f __pycache__/pvc5.*.pyc && rmdir __pycache__; ls
```

```
__pycache__
pvc5.cpython-313.pyc
bunfig.toml
chu-2014.yaml
node_modules
package-lock.json
package.json
paper
pnpm-lock.yaml
pvc5.py
reproduce_chu_2014.ipynb
scripts
yarn.lock
```

**Agent**

# Verifier report, round 1: Chu, Chien & Hung (2014) on CRCNS pvc-5

The claims file holds 54 claims; the notebook tests 40 in M1 and blocks 14. Every outcome for a tested claim below is for M1 only. "Set a/b/c" are the O1 readings. "[n]" is a notebook cell index.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| sample-units-pairs | partially_reproduced | 68 units and 2278 pairs match, but are read from the authors' own files. 90 clusters have ≥500 spikes, against 107 ± 10.7 [18]. Only channels carrying a final unit are deposited, so 90 is a lower bound. |
| double-detections | blocked (data_missing) | The paper gives only a two-monkey total. |
| figs1-temporal-cutoff | blocked (data_missing) | No temporal-frequency block is deposited. |
| fig1de-od-depth | reproduced | The lowest median is at 1.2 mm and the overall median is below 0 under all three offsets [32]. The sign is assumed (B4). The minimum falls at 1.2 mm in 63% of bootstraps. |
| fig1f-od-similarity-skew | reproduced | Skewness is −0.80, the 0.2-wide mode is in the last bin, and 10% of pairs are below 0 [20]. With 0.1 bins the mode is the second-last bin (289 against 278). |
| fig2g-3g-4h-unimodal-similarities | reproduced | Each has a single peak. The second STRF "maximum" is one pair in one bin [22]. |
| strf-sta-stc-counts | blocked (data_missing) | No checkerboard-block spikes. |
| color-tuned-cells | blocked (data_missing) | No color-block responses. |
| fig4fg-hue-luminance-preference | blocked (data_missing) | Same as above. |
| fig5-similarity-declines-with-distance | reproduced | Slopes are −0.072, −0.237 and −0.029 for the tunings and −0.023 for OD [24]. The OD against color margin is very thin in set a. |
| firing-rates | partially_reproduced | Reading (b) gives 10.30, inside 9.9 ± 0.99. Readings (a) and (c) give 12.49, outside [40]. Reading (b) uses an incomplete unit set. |
| figs2-evoked-vs-spontaneous | blocked (data_missing) | Only the spontaneous block (090425blk10) is deposited. |
| fig7-significant-fraction | reproduced | Deposited flags give 441, 428 and 425, inside 364–444 [42]. My recomputation caveat is in B2. |
| fig7-height-vs-significance | blocked (data_missing) | It compares two monkeys. |
| fig6hi-raw-peak-declines | partially_reproduced | Deposited flags give r = −0.058, p = 0.22 (set a). Recomputed ±25 ms jitter gives r = −0.115 and −0.123, p = 0.014 and 0.007. The fixed-window readings give p ≈ 0.07–0.08 [44]. |
| fig6jk-cp-declines | reproduced | R is −0.94 to −0.97, within −0.9 ± 0.09, in every set and reading [46]. |
| fig6lm-cs-weak-decline | partially_reproduced | Reading-dependent. Untransformed CS gives r = −0.147, p = 0.002; log CS gives p = 0.17. Recomputed strengths are significant either way [48]. |
| fig8-od-pair-types | not_reproduced | Contra-contra never has the most significant pairs under any offset, split or set. Contra-binocular exceeds binocular-binocular throughout [35]. See B5 on the criterion. |
| fig8-layer4-od | partially_reproduced | One or two of the three measures hold in every configuration, never all three [37]. Counts are tiny (6, 10 and 8 pairs). |
| fig8-color-pairs | blocked (data_missing) | No color-sensitivity ratios. |
| fig8-depth | partially_reproduced | In set a all three measures are higher at similar depths. The number at 1.0 and 1.2 mm (11, 13) is below the mean elsewhere (18.8) [50]. In sets b and c the same-depth count is not higher (15.0 against 15.4 and 15.2). |
| fig9ac-cp-explained-variance | not_reproduced | 6.2, 5.3 and 5.4% against 13.6 ± 1.36 [54]. Even the in-sample fit reaches only 12.8%. |
| cp-goodness-of-fit | not_reproduced | Held-out median p = 1e-4 and the all-pairs fit gives p = 1.3e-4 [58]. |
| fig9bd-auc-above-chance | reproduced | 0.698 across cells and 0.712 across pairs, z-test p ≤ 8e-8 across seeds [60]. Chance is 0.5 in both the paper and the notebook. |
| fig9bd-auc-above-shuffled | reproduced | 0.543–0.563 within penetration and 0.522–0.543 within row, all in tolerance, p < 1e-7 [63]. |
| cs-explained-variance | not_reproduced | −6.7, −9.8 and −9.6% against 14.2 ± 1.42 [56]. |
| cs-shuffled-near-chance | not_reproduced | Model against shuffled gives p = 0.12–0.54, and the shuffled EV is −12 to −23% [65]. |
| pair-cv-slightly-better | reproduced | AUC is 2.1–3.2% higher across pairs [67]. EV differs greatly, 6 against 12 for CP. |
| table1-od-non-significant | reproduced | p > 0.2 under all O4 readings, and OD has the lowest EV [71]. A single fit to all pairs gives p = 0.12–0.27. |
| od-third-monkey | blocked (data_missing) | No third monkey is deposited. |
| table1-cp-single-factor-variance | not_reproduced | No EV is in tolerance (−2.4, 4.2, 0.4, −2.1). The partial clause fails because SF/phase/ori does not explain more than distance [73]. |
| table1-cs-single-factor-variance | partially_reproduced | All EVs are negative. The three tunings have p = 0.017, 0.008 and 0.0006 under O4a. Under O4b, STRF is 0.056, and under O4c none passes [75]. |
| table1-best-predictors | partially_reproduced | First ranks hold and color is second for CP. STRF usually takes second place for CS (4 of 5 seeds) [77]. |
| color-strongest-predictor | reproduced | Under reading (b), color then STRF in all seeds and sets [79]. This ranks mostly negative EVs. |
| strf-sta-beats-energy | blocked (data_missing) | No STA/STC kernels or stimulus-block spikes. |
| orientation-sf-alone | blocked (data_missing) | Only the combined 256-condition similarity is deposited. |
| table1-single-factor-betas | not_reproduced | 1–3 of 10 values are in tolerance, and OD for CS has the wrong sign [84]. |
| table1-combined-betas | not_reproduced | 1–2 of 10 are in tolerance. OD for CS is −0.23 to −0.26, against +0.11 [87]. |
| cv-distance-single-factor | reproduced | CP is negative with p ≈ 0.004 and CS has p ≈ 0.25–0.5 under O4a and O4b [81]. O4c fails for CP. |
| fig11ef-distance-adds-nothing | reproduced | Leaving distance out never significantly lowers EV. Every significant change goes the other way [90]. The test is weak (B6). |
| fig11ef-tunings-add | not_reproduced | 1 of 6 at the base seed and 0–5 across seeds. Shared splits give 2–3 of 6 [92]. |
| fig11ad-order-of-factors | partially_reproduced | The distance part holds at the base seed. STRF raises EV in 15 of 15 subsets for CP but only 9–11 of 15 for CS [94]. |
| distance-equal-sampling | reproduced | All p > 0.05 under a, b and c. The closest is distance for CP, 0.058 [98]. Without cross-validation, distance for CP is p ≈ 0. |
| vertical-diagonal-distance | not_reproduced | Vertical distance for CP has p = 0.005 alone and 0.014 in five factors. Diagonal alone gives 8e-5 [100]. |
| fig10ab-factor-correlations | partially_reproduced | The signs hold. The largest OD correlation (0.064) exceeds the smallest tuning correlation (0.058) [28]. |
| fig10cd-reduced-additivity | not_reproduced | The combined EV is higher than the sum of singles under cell cross-validation [96]. Only the in-sample CP fit shows the 16% reduction. |
| model-selection-three-factors | partially_reproduced | CP ends with the three tunings under O4a and the full fit. CS drops STRF (O4a) or keeps OD (full fit). Distance is always dropped [102]. |
| table2-likelihood-ratio | partially_reproduced | CP p = 0.41 holds. CS p = 0.008 fails, driven by OD (p = 0.0025) and not distance (0.55) [104]. The criterion has no partial clause; read strictly this is not_reproduced. |
| table3-reduced-model-variance | not_reproduced | CP 8.7% against 12.9; CS −3.3% against 14.2 [106]. |
| table3-reduced-betas | not_reproduced | 2–3 of 6 values are in tolerance. "Only STRF for CP differs" holds in 1 of 5 seeds at 200 fits and 1 of 5 at 20 fits [108]. |
| table3-consistent-across-monkeys | blocked (data_missing) | It needs M2. M1's own order matches Table 3 for both CP and CS [108]. |
| table3-similarity-scores | partially_reproduced | STRF 0.200 is in tolerance. Color 0.079 is just outside 0.07 ± 0.007. SF/phase/ori 0.282 is far from 0.17 [26]. |
| hue-luminance-only-combined | blocked (data_missing) | Hue and luminance similarities are not deposited separately. |
| od-block-glm | blocked (data_missing) | No OD-block spikes. |

**Blocked claims, checked at the archive.** I read the S3 listing and the zip's central directory.
- It holds six `M1_*.mat` files, 46 `times_090425blk10_ch*.mat` files, and stimulus code and parameters. There are no M2 or third-monkey files and no second recording block.
- All 14 blocks are justified.
- Only three have a partial M1 side: `double-detections`, `fig7-height-vs-significance` and `table3-consistent-across-monkeys`. The notebook labels the first two in [109–110] but not the third.

## B. Problems

1. **[affects a conclusion]** *Log strength, [48].* The author adopts log CS for `fig6lm` and says this decides the outcome. The criterion leaves the transform open and asks for both. Untransformed CS and all recomputed strengths give a significant decline, as does Spearman (p = 0.013). The claim should not be settled on the log reading alone.

2. **[affects a conclusion]** *Deposited flags and strengths differ from the paper's stated method, [14, 15].*
   - Corrected peaks recomputed at 1 ms are about 4 times the deposited ones (r = 0.75). Significance agrees in 82% of pairs, against 67% by chance.
   - Recomputed counts exceed tolerance in three of four O6 readings.
   - Recomputed values raise EV to 10.2% (CP) and 7.8% (CS), against 6.2% and −6.7% [54, 56]. Both still miss tolerance.
   - The notebook makes this check for only those two model claims and one jitter reading. `cs-shuffled-near-chance`, `fig11ef-tunings-add`, `fig10cd`, `cp-goodness-of-fit` and `table2` could change.
   - In mitigation, Figure 7's M1 height axis matches the deposited scale, so using the deposited values as primary is reasonable.

3. **[affects a conclusion]** *Very small strengths in the log model, `Pairs.s`, [52].*
   - Four significant pairs with zero height are dropped, but near-zero ones stay. Log CS has skewness −1.77, and the two pairs at 1.6 mm average 10^−3.6. The paper says log CS is normally distributed.
   - The file has 441 significant pairs against 404 in the paper, so some may not be in the paper's set.
   - Cell-split EV has an SD of 33 points, and its mean (−6.7) sits far from its median (+2.8). No sensitivity check was run. All CS outcomes may depend on this.

4. **[does not affect a conclusion]** *OD sign, [29–32].* The sign is chosen so that most units are contralateral, so the "overall bias" half of `fig1de` is true by construction. The notebook misses independent support: the M1 medians in Figure 1D (near 0 at 0.4 and 0.6 mm, about −0.4 at 1.2 mm) match the assumed sign. The opposite sign would fail the claim.

5. **[affects a conclusion]** *Claims file, `fig8-od-pair-types`.* The paper says "many significant pairs are contra–contra". The criterion turns this into "the most". Under the literal wording, with contra-binocular above binocular-binocular in every configuration, M1 would support the claim. The class limits are also assumptions.

6. **[does not affect a conclusion]** *Power of the main claim, [90].* The unpaired test detects only changes of 5.7 points (CP) and 26.6 points (CS) with 80% power. The CS baseline EV is negative, so "adds nothing" is nearly uninformative for CS. The CP evidence is better: the distance coefficient has p = 0.21, and shared splits show a small loss when distance is included.

7. **[affects a conclusion]** *Seed dependence with n = 20, [92, 94, 108].* `fig11ef-tunings-add` ranges from 0 to 5 of 6 across seeds, and `table3-reduced-betas` changes pattern by seed. In [94], seed +3000 breaks the distance part. The notebook shows this openly, but any outcome from one seed is fragile.

8. **[does not affect a conclusion]** *O4a adopted, [4].* This is reasonable and stated. The argument against O4c is sound. `table1-cs-single-factor-variance` and `model-selection` do differ under O4b.

9. **[does not affect a conclusion]** *Set (c), [4, 9].* `Tag = 0` as the double-detection list is an assumption. The paper's rule flags none of the 59 such pairs with spikes [110]. Results barely differ from set (b).

10. **[does not affect a conclusion]** *Unit-to-cluster match, `match_units`.* The match is inferred. Raw-peak r = 0.97 supports it. It matters only for rates, recomputed jitter and shuffling. One matched unit has 340 spikes, below the paper's minimum.

11. **[does not affect a conclusion]** *One-train jitter, `jitter_test`.* It always jitters the train with fewer spikes. That choice is the author's and appears only in a docstring.

**Helper tests on synthetic data.** I found no code errors.
- `cch` matches brute force.
- `jitter_test` finds an injected synchronous pair, with 2.5–5.1% false positives.
- `cross_validate` recovers known coefficients and gives EV near 10–11% for CP.
- Cell splits share no units between training and test data.
- `auc` matches Mann-Whitney.
- The likelihood ratio test has a 4.3% false-positive rate.

The low EVs therefore come from the data, not a coding fault.

## C. Could not check

- **Whether recomputed CP and CS change the other model claims.** Needed: [58], [65], [92], [96] and [104] rerun on the recomputed pairs under all four O6 readings.
- **Whether tiny strengths drive the negative CS EVs.** Needed: a histogram of log CS for significant pairs, and CS EV after excluding heights below about 0.0002–0.0005.
- **Whether unit depths are right.** `geometry` puts the first unit on row 1 and says this is the only fit. [3] shows that channels match under row 1, but not that row 0 fails. Needed: the same printout for row 0. Figure 1D also shows a unit at 0.2 mm in M1, which the deposited set lacks.
- **Which reading of the STRF similarity gives the listed values.** Similarities come precomputed, so x1 to x4 cannot be checked against their definitions. This includes the SF/phase/ori mean of 0.28 against 0.17. No notebook output could fix this, since the tuning blocks are not deposited.
- **The supplement (Figures S1 to S3) and all M2 results.** Neither is available.
- **The numbers themselves.** I did not download the data or re-run the notebook, so I rely on its printed outputs.

## End of run

22 turns, 4 minutes, $2.02 at API prices, result: success.
