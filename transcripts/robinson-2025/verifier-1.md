# robinson-2025 · verifier-1 · run 52606597033

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -not -path './.claude/*' | head -100; wc -c paper/* docs/* 2>/dev/null; cat *claims*.y* *claims*.json claims/* 2>/dev/null
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat robinson-2025.yaml; cat hemifield.py
```

```
<persisted-output>
Output too large (103.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/8439d331-2f88-40c1-9b27-30696bc2add0/tool-results/bf5vzlmrr.txt

Preview (first 2KB):
# Claims for Robinson, Grootswagers, Shatek, Behrmann & Carlson (2025), "Dynamics of visual object coding
# within and across the hemispheres: Objects in the periphery", Science Advances 11, eadq0889.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record, full text with Methods, as served by PubMed Central (PMC11691691), and
# its supplement (PDF: Supplementary Text, Figs. S1 to S14, Table S1). The supplement is a PDF only, so
# claims that rest on it alone carry `inferred` and name the passage. The images of the main figures are
# not under paper/. Figures 2 to 6 and 8 were seen in the preprint PDF on the paper's OSF page (9us3y),
# which differs from the final paper in Figure 5D and has no Figure 8C, so the final 5D and 8C are known
# from their legends and the Results only.
#
# Code read: https://github.com/amandakrobinson/hemifield-eeg, commit
# bf4b5d6c71af2fc26306ce53baacc595896ba971 (2024-04-19), reached from the wiki of OSF 9us3y, which the data
# statement links. It holds the presentation script (runexperiment_hemiraptor.py), preprocessing, decoding,
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -I - <<'E'
import json
nb=json.load(open('reproduce_robinson_2025.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f'\n=== {i} {c["cell_type"]}'); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[])) or str(o.get('evalue',''))
        print('--- OUT',list(o.get('data',{}).keys())); print(t[:9000])
E
```

```
<persisted-output>
Output too large (255.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/8439d331-2f88-40c1-9b27-30696bc2add0/tool-results/biaiv4lb9.txt

Preview (first 2KB):
=== 0 markdown
# Reproducing Robinson et al. (2025) from OpenNeuro ds005087

Paper. Robinson AK, Grootswagers T, Shatek SM, Behrmann M, Carlson TA (2025). Dynamics of visual object coding within and across the hemispheres: Objects in the periphery. Science Advances 11, eadq0889. [doi:10.1126/sciadv.adq0889](https://doi.org/10.1126/sciadv.adq0889). The claims were written from the version of record (PMC11691691) and its supplement.

Dataset. [OpenNeuro ds005087](https://openneuro.org/datasets/ds005087/versions/1.0.1), snapshot 1.0.1, [doi:10.18112/openneuro.ds005087.v1.0.1](https://doi.org/10.18112/openneuro.ds005087.v1.0.1). The paper cites the dataset without a version. Snapshot 1.0.1 (2025-01-23) is the most recent one, and its change log gives only updated publication details over 1.0.0. The next cell prints the checksum of each file read.

What is used. The raw recordings are 63 channels against Cz at 1000 Hz. The dataset also holds the authors' continuous data after interpolation, average reference and filtering (`derivatives/eeglab`), and the matrices of their current source density transform (`derivatives/CSD_montage.mat`). The authors' script starts from these files when they exist, and so does this notebook; it compares each with its raw recording. The triplet judgments of Figures 7 and 8 are not in the dataset and come from the paper's repository, [amandakrobinson/hemifield-eeg](https://github.com/amandakrobinson/hemifield-eeg) at commit `bf4b5d6`. Its derived EEG results were not opened.

Random draws. Every result with a random part is computed under the claim's seed (draw 0) and that seed plus 1000, 2000, 3000 and 4000 (draws 1 to 4). Draw 0 decides the outcome.

Claims. All 49 are tested and none is blocked.

| Claim | Tested | Uses |
|---|--
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/8439d331-2f88-40c1-9b27-30696bc2add0/tool-results/bf5vzlmrr.txt",
 "allow_large": true
}
```

```
1	# Claims for Robinson, Grootswagers, Shatek, Behrmann & Carlson (2025), "Dynamics of visual object coding
2	# within and across the hemispheres: Objects in the periphery", Science Advances 11, eadq0889.
3	#
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
5	# protocol as stated in docs/protocol.md.
6	#
7	# Text read: the version of record, full text with Methods, as served by PubMed Central (PMC11691691), and
8	# its supplement (PDF: Supplementary Text, Figs. S1 to S14, Table S1). The supplement is a PDF only, so
9	# claims that rest on it alone carry `inferred` and name the passage. The images of the main figures are
10	# not under paper/. Figures 2 to 6 and 8 were seen in the preprint PDF on the paper's OSF page (9us3y),
11	# which differs from the final paper in Figure 5D and has no Figure 8C, so the final 5D and 8C are known
12	# from their legends and the Results only.
13	#
14	# Code read: https://github.com/amandakrobinson/hemifield-eeg, commit
15	# bf4b5d6c71af2fc26306ce53baacc595896ba971 (2024-04-19), reached from the wiki of OSF 9us3y, which the data
16	# statement links. It holds the presentation script (runexperiment_hemiraptor.py), preprocessing, decoding,
17	# split-half decoding, statistics, RSA and plotting code in MATLAB, the behavioral triplet data and derived
18	# results. The files under results/ come from the dataset and were NOT opened. The code predates the
19	# published revision. It has nothing for the delay analysis of the final Figure 5D, for the commonality
20	# analysis of Figure 8C, for the larger and frontal clusters of Figures S3 to S5, or for the comparison of
[... 1611 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/8439d331-2f88-40c1-9b27-30696bc2add0/tool-results/bwpm95jms.txt",
 "allow_large": true
}
```

```
1	DOI: 10.1126/sciadv.adq0889
2	Version: as served by PubMed Central
3	Source: PubMed Central (PMC11691691, open access JATS)
4	Stored: 2026-12-27
5	Extracted: JATS XML flattened
6	------------------------------------------------------------------------
7	Dynamics of visual object coding within and across the hemispheres: Objects in the periphery
8	
9	The human brain continuously integrates information across its two hemispheres to construct a coherent representation of the perceptual world. Characterizing how visual information is represented in each hemisphere over time is crucial for understanding how hemispheric transfer contributes to perception. Here, we investigated information processing within each hemisphere over time and the degree to which it is distinct or duplicated across hemispheres. We presented participants with object images lateralized to the left or right visual fields while measuring their brain activity with electroencephalography. Stimulus coding was more robust and emerged earlier in the contralateral than the ipsilateral hemisphere. Presentation of two stimuli, one to each hemifield, reduced the fidelity of representations in both hemispheres relative to one stimulus alone, signifying hemispheric interference. Last, we found that processing within the contralateral, but not ipsilateral, hemisphere was biased to image-related over concept-related information. Together, these results suggest that hemispheric transfer operates to filter irrelevant information and efficiently prioritize processing of meaning.
10	
11	## INTRODUCTION
12	
13	The human brain has two distinct but connected hemispheres that must communicate and coordinate to yield unitary visual perception. Because of the contralateral arrangement of the visual system, stimuli presented to one hemifield are initially processed in the opposite hemisphere. Yet, from this hemisphere-distinct processing, a single coherent percept of the visual world emerges, highlighting the importance o
[... 274 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/8439d331-2f88-40c1-9b27-30696bc2add0/tool-results/biaiv4lb9.txt",
 "allow_large": true
}
```

```
1	
2	=== 0 markdown
3	# Reproducing Robinson et al. (2025) from OpenNeuro ds005087
4	
5	Paper. Robinson AK, Grootswagers T, Shatek SM, Behrmann M, Carlson TA (2025). Dynamics of visual object coding within and across the hemispheres: Objects in the periphery. Science Advances 11, eadq0889. [doi:10.1126/sciadv.adq0889](https://doi.org/10.1126/sciadv.adq0889). The claims were written from the version of record (PMC11691691) and its supplement.
6	
7	Dataset. [OpenNeuro ds005087](https://openneuro.org/datasets/ds005087/versions/1.0.1), snapshot 1.0.1, [doi:10.18112/openneuro.ds005087.v1.0.1](https://doi.org/10.18112/openneuro.ds005087.v1.0.1). The paper cites the dataset without a version. Snapshot 1.0.1 (2025-01-23) is the most recent one, and its change log gives only updated publication details over 1.0.0. The next cell prints the checksum of each file read.
8	
9	What is used. The raw recordings are 63 channels against Cz at 1000 Hz. The dataset also holds the authors' continuous data after interpolation, average reference and filtering (`derivatives/eeglab`), and the matrices of their current source density transform (`derivatives/CSD_montage.mat`). The authors' script starts from these files when they exist, and so does this notebook; it compares each with its raw recording. The triplet judgments of Figures 7 and 8 are not in the dataset and come from the paper's repository, [amandakrobinson/hemifield-eeg](https://github.com/amandakrobinson/hemifield-eeg) at commit `bf4b5d6`. Its derived EEG results were not opened.
10	
11	Random draws. Every result with a random part is computed under the claim's seed (draw 0) and that seed plus 1000, 2000, 3000 and 4000 (draws 1 to 4). Draw 0 decides the outcome.
12	
13	Claims. All 49 are tested and none is blocked.
14	
15	| Claim | Tested | Uses |
16	|---|---|---|
17	| `fig2a-single-left-hemisphere` | yes | dataset |
18	| `fig2b-single-right-hemisphere` | yes | dataset |
19	| `table1-single-peak-times` | yes | dataset |
20	| `fi
[... 2761 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/s; which pdftotext; pdftotext -layout paper/*.pdf $TMPDIR/s/s.txt 2>/dev/null || python3 -c "
import glob
try:
    import pypdf
    r=pypdf.PdfReader(glob.glob('paper/*.pdf')[0]); open('$TMPDIR/s/s.txt','w').write('\n'.join(p.extract_text() for p in r.pages))
except Exception as e: print(e)"; cat $TMPDIR/s/s.txt | head -400; python3 -c "import numba,scipy,pandas,numpy;print(numba.__version__)"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/s/q.py <<'E'
import urllib.request,json
q='{ snapshot(datasetId: "ds005087", tag: "1.0.1") { files(recursive: true) { filename size urls } } }'
r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),{"Content-Type":"application/json"})
f=json.load(urllib.request.urlopen(r,timeout=120))["data"]["snapshot"]["files"]
print(len(f))
for x in f:
    n=x["filename"]
    if "sub-" not in n or "sub-01" in n: print(n,x["size"])
for x in f:
    if x["filename"] in("participants.tsv","CHANGES","dataset_description.json"):
        print(urllib.request.urlopen(x["urls"][0],timeout=60).read().decode())
E
python3 -I $TMPDIR/s/q.py
```

```
271
CHANGES 74
README 418
dataset_description.json 664
.bidsignore 12
.gitattributes 427
participants.json 556
participants.tsv 789
task-rsvp_eeg.json 213
task-rsvp_events.json 1454
sub-01/eeg/sub-01_task-restclosed_eeg.eeg 38223360
sub-01/eeg/sub-01_task-restclosed_eeg.vhdr 10891
sub-01/eeg/sub-01_task-restclosed_eeg.vmrk 473
sub-01/eeg/sub-01_task-restopen_eeg.eeg 38329200
sub-01/eeg/sub-01_task-restopen_eeg.vhdr 10887
sub-01/eeg/sub-01_task-restopen_eeg.vmrk 471
sub-01/eeg/sub-01_task-rsvp_eeg.eeg 578556720
sub-01/eeg/sub-01_task-rsvp_eeg.vhdr 11197
sub-01/eeg/sub-01_task-rsvp_eeg.vmrk 571852
sub-01/eeg/sub-01_task-rsvp_events.csv 1240639
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/s/t.py <<'E'
import sys; sys.path.insert(0,'
import numpy as np, hemifield as H
from scipy import stats
rng=np.random.default_rng(1)
# decode vs naive LDA, balanced data so no random subsampling
y=np.tile(np.repeat(np.arange(36),2),12); fold=np.repeat(np.arange(12),72)
mu=rng.normal(size=(36,6,8))*.4; X=mu[y]+rng.normal(size=(len(y),6,8))
X=np.einsum('ab,nbt->nat',rng.normal(size=(6,6)),X)
c,n=H.decode(X,y,fold,0)
def naive(X,y,f,a,b,t):
    k=0
    for g in range(12):
        tr=f!=g;te=~tr
        A,B=X[tr&(y==a)][:,:,t],X[tr&(y==b)][:,:,t]
        ma,mb=A.mean(0),B.mean(0);S=((A-ma).T@(A-ma)+(B-mb).T@(B-mb))
        S+=np.eye(6)*np.trace(S)/6*.01
        w=np.linalg.solve(S,ma-mb);th=w@(ma+mb)/2
        k+=(X[te&(y==a)][:,:,t]@w>th).sum()+(X[te&(y==b)][:,:,t]@w<=th).sum()
    return k
idx=rng.choice(630,40,replace=False)
print("max count diff vs naive",max(abs(c[q,t]-naive(X,y,fold,*H.PAIRS[q],t)) for q in idx for t in range(8)), "acc",(c/n[:,None]).mean())
# null, unbalanced
y2=rng.permutation(np.r_[np.repeat(np.arange(24),48),np.repeat(np.arange(24,36),96)]); f2=rng.integers(0,12,len(y2))
c,n=H.decode(rng.normal(size=(len(y2),6,40)),y2,f2,3); print("null acc unbalanced",(c/n[:,None]).mean())
# BF 'outside'
from scipy.integrate import trapezoid as tz
def direct(t,n):
    s=0
    for lo,hi in((.5,8),(-8,-.5)):
        k=np.linspace(lo,hi,20001); s+=tz(stats.cauchy.pdf(k,scale=.707)*stats.nct.pdf(t,n-1,k*np.sqrt(n)),k)
    return s/(2*stats.cauchy.sf(.5,scale=.707))/stats.t.pdf(t,n-1)
for t in(.5,2,3,4,-3):
    x=rng.normal(size=20);x=(x-x.mean())/x.std(ddof=1)+t/np.sqrt(20)
    print(t,H.bayes(x[:,None],'outside')[0],direct(t,20))
# spearman
a,b=rng.integers(0,20,(630,3)),rng.integers(0,20,(630,3)); print(np.abs((H.rank_z(a).T@H.rank_z(b))[0,1]-stats.spearmanr(a[:,0],b[:,1])[0]))
# delay direction: ipsi = contra shifted by 20
base=rng.normal(size=(630,960)); base=np.apply_along_axis(lambda v:np.convolve(v,np.ones(15)/15,'same'),1,base)
con=base[:,30:930]; ip=base[:,10:910]
cr=(H.rank_z(con).T@H.rank_z(ip))[None]
for s in 'ab':
    d=H.delay_difference(cr,s)[0]; print(s,'peak delay',d.argmax()+1,d.max())
# commonality vs regression, noise floor in participant reading
B1,B2=rng.normal(size=630),rng.normal(size=630);B2=B2+.8*B1
Y=rng.normal(size=(630,900));Y[:,0]+=B1
o,m=H.commonality(Y,B1,B2,'cells',50,rng)
R=lambda Xs,y:1-np.var(y-np.c_[np.ones(630),Xs]@np.linalg.lstsq(np.c_[np.ones(630),Xs],y,rcond=None)[0])/np.var(y)
r12,r1,r2=R(np.c_[B1,B2],Y[:,0]),R(B1,Y[:,0]),R(B2,Y[:,0]);print(o[:,0],[r12-r2,r12-r1,r1+r2-r12])
print("noise-only mean estimates",o[:,1:].mean(1))
yy=np.repeat(np.arange(36),24);sq=np.tile(np.arange(12),72)
xyz=rng.normal(size=(10,3));nbi,_=H.nearest(xyz)
print("searchlight null",H.searchlight(rng.normal(size=(864,10,5)),yy,sq,nbi,rng).mean(),1/36)
E
python3 $TMPDIR/s/t.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/s/t.py", line 2, in <module>
    import numpy as np, hemifield as H
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
cd $TMPDIR/s && python3 -m venv v && v/bin/pip -q install numpy scipy pandas numba pypdf 2>&1 | tail -3; cd - >/dev/null
$TMPDIR/s/v/bin/python $TMPDIR/s/t.py
$TMPDIR/s/v/bin/python -I -c "
import pypdf,glob
r=pypdf.PdfReader(glob.glob('paper/*.pdf')[0]); print('\n'.join(p.extract_text() for p in r.pages))"
```

**Agent calls Bash**

```bash
python3 -I - <<'E'
import json
nb=json.load(open('reproduce_robinson_2025.ipynb'))
for i in(72,82,108):
    t=''.join(''.join(o.get('text',[])) for o in nb['cells'][i]['outputs'])
    L=t.splitlines()
    print(i,len(L)); 
    print('\n'.join(l for l in (L[42:] if i==72 else L[36:]) if i!=72 or 'single' in l or 'outcomes' in l))
import base64,os
n=0
for i,c in enumerate(nb['cells']):
    for o in c.get('outputs',[]):
        d=o.get('data',{}).get('image/png')
        if d: open(os.environ['TMPDIR']+f'/s/f{i}.png','wb').write(base64.b64decode(d)); print('png',i)
E
```

Result: not kept, because it reads the paper's text.

```
72 86
halves a, draw 0, 20 nonface, single, scope a: BF>10 at 0 delays, runs []; BF>3 at 0; largest difference 0.0016 at 29 ms, largest BF 0.0633; participants positive at 14 to 38 ms 10 of 20
halves a, draw 0, 20 nonface, single, scope b: BF>10 at 0 delays, runs []; BF>3 at 0; largest difference 0.0018 at 29 ms, largest BF 0.0975; participants positive at 14 to 38 ms 13 of 20
halves a, draw 1, 20 nonface, single, scope a: BF>10 at 0 delays, runs []; BF>3 at 0; largest difference 0.0016 at 29 ms, largest BF 0.0634; participants positive at 14 to 38 ms 10 of 20
halves a, draw 1, 20 nonface, single, scope b: BF>10 at 0 delays, runs []; BF>3 at 0; largest difference 0.0018 at 29 ms, largest BF 0.0976; participants positive at 14 to 38 ms 13 of 20
halves a, draw 2, 20 nonface, single, scope a: BF>10 at 0 delays, runs []; BF>3 at 0; largest difference 0.0016 at 29 ms, largest BF 0.0633; participants positive at 14 to 38 ms 10 of 20
halves a, draw 2, 20 nonface, single, scope b: BF>10 at 0 delays, runs []; BF>3 at 0; largest difference 0.0018 at 29 ms, largest BF 0.0975; participants positive at 14 to 38 ms 13 of 20
halves a, draw 3, 20 nonface, single, scope a: BF>10 at 0 delays, runs []; BF>3 at 0; largest difference 0.0016 at 29 ms, largest BF 0.0633; participants positive at 14 to 38 ms 10 of 20
halves a, draw 3, 20 nonface, single, scope b: BF>10 at 0 delays, runs []; BF>3 at 0; largest difference 0.0018 at 29 ms, largest BF 0.0975; participants positive at 14 to 38 ms 13 of 20
halves a, draw 4, 20 nonface, single, scope a: BF>10 at 0 delays, runs []; BF>3 at 0; largest difference 0.0016 at 29 ms, largest BF 0.0633; participants positive at 14 to 38 ms 10 of 20
halves a, draw 4, 20 nonface, single, scope b: BF>10 at 0 delays, runs []; BF>3 at 0; largest difference 0.0018 at 29 ms, largest BF 0.0975; participants positive at 14 to 38 ms 13 of 20
halves b, draw 0, 20 nonface, single, scope a: BF>10 at 2 delays, runs [(34, 2)]; BF>3 at 10; largest difference 0.0037 at 3
[... 68 more lines not kept]
```

**Agent calls Bash**

```bash
grep -c '^- id:' robinson-2025.yaml; grep '^- id:' robinson-2025.yaml | cut -c7- > $TMPDIR/s/ids; python3 -I - <<'E'
import json,os
t=''.join(json.load(open('reproduce_robinson_2025.ipynb'))['cells'][0]['source'])
ids=open(os.environ['TMPDIR']+'/s/ids').read().split()
print([i for i in ids if '`'+i+'`' not in t], ls:=len(ids))
E
ls docs 2>&1; rm -rf $TMPDIR/s/v
```

```
49
[] 49
ls: cannot access 'docs': No such file or directory
```

**Agent**

## A. Outcomes

I count 49 claims in the claims file: 39 reproduced, 10 partially reproduced, 0 not reproduced and 0 blocked. "Draw 0" is the draw the notebook says decides. "Halves a/b" are the two split-half readings in M6. Where readings of equal standing disagree at draw 0, I give "partially_reproduced" unless I say otherwise.

| Claim | Outcome | Reason |
|---|---|---|
| fig2a-single-left-hemisphere | reproduced | Cell 16: 53.48% at 78 ms against 51.81% at 99 ms, all within limits. All 5 draws agree. |
| fig2b-single-right-hemisphere | reproduced | Cell 18: 55.11% at 78 ms against 52.55% at 104 ms. The 104 ms onset sits exactly on the limit; draw 3 is partial. |
| table1-single-peak-times | reproduced | Cell 20: 212 against 244 ms, and 154 against 249 ms, all within limits. Draw 1 is partial. |
| fig2-fig3-ipsilateral-above-chance | reproduced | Cell 22: all four combinations have sustained BF>10 in every draw. |
| fig2c-single-right-stronger-contra | reproduced | Cell 24: runs of 22 and 29 ms. Both rules hold in all draws. |
| fig2c-single-right-stronger-ipsi | reproduced (fragile) | Cell 26: rule a fails. Rule b, which the criterion adopts, passes with 31 points at BF>3. Draw 2 has none. |
| figs6-nonface-objects-right-stronger | reproduced | Cell 28: peaks 53.98 against 52.65%, and 51.99 against 51.43%. |
| figs7s8-faces-words-right-numerically-stronger | partially_reproduced | Cell 30: no sustained difference, but contralateral words peak lower on the right at draw 0 (51.39 against 51.56%). Three of 5 draws reproduce. |
| fig3a-dual-left-hemisphere | partially_reproduced | Cell 33: both orders hold. The ipsilateral onset (117 ms) and peak (51.03%) are outside limits. It is reproduced with all 96 word repeats (see B1). |
| fig3b-dual-right-hemisphere | reproduced | Cell 35: 54.62% at 77 ms against 51.26% at 87 ms. Draw 2 is partial. |
| table1-dual-peak-times | reproduced (fragile) | Cell 37: 115/251 and 209/257 ms, with all four orders and limits met. Draws 2 to 4 fail the left-hemisphere order. |
| fig3c-dual-right-stronger-contra | reproduced | Cell 39: longest run 48 ms. Both rules hold in all draws. |
| fig3c-dual-right-not-stronger-ipsi | reproduced | Cell 41: no run of 10 in any draw. BF>10 at 0 points and BF>3 at 1 point. |
| table1-onsets-contra-before-ipsi | reproduced (fragile) | Cell 43: contralateral 77 to 78 ms; ipsilateral 99, 104, 117 and 87 ms. Draws 1, 3 and 4 and the all-96 variant are partial. |
| fig4-dual-weaker-contra | reproduced | Cell 47: runs of 20 and 11 ms. All draws agree. |
| fig4-dual-weaker-ipsi | reproduced | Cell 49: longest run 33 ms. All draws agree. |
| fig4-interference-after-150ms | reproduced (fragile) | Cell 51: onsets 230 and 225 ms. Draws 1 to 4 put the contralateral onset at 141 to 148 ms, which is partial. The first long runs in cells 47 and 49 are after 150 ms for both the even draw and all 96 repeats. |
| fig4-interference-more-robust-ipsi | reproduced | Cell 53: ipsilateral is larger on all three readings in all draws. The largest BF at draw 0 is contralateral. |
| figs9-interference-each-hemisphere | reproduced | Cell 55: four of four sustained in all draws. Two runs are exactly 10 points at draw 0. |
| fig5b-shared-representations | reproduced | Cell 59: 9.4% of pairs inside the window against 1.1% elsewhere. Halves b agree. |
| fig5b-single-more-reliable-than-dual | reproduced | Cell 61: 7611 against 2267 pairs. Nine of 10 half-by-draw combinations agree. |
| fig5b-highest-correlations-contra-earlier | partially_reproduced | Cell 63: the top 1% favors contralateral-earlier in both conditions (70% and 67%). The single highest value does not (contralateral 177, ipsilateral 167 ms). |
| fig5c-contra-times-earlier | partially_reproduced | Cell 65: halves a reproduce at draw 0. Under halves b the median order fails for dual in all 5 draws. |
| fig5d-single-delay-asymmetry | partially_reproduced | Cell 68: nothing at BF>10 under halves a. Halves b, scope a, give 22 to 34 ms at draw 0, inside 14 to 38 ms but with different ends. Draws 2 to 4 give none. |
| fig5d-dual-no-asymmetry | reproduced | Cell 70: no delay with BF>3 in any reading or draw. |
| figs10-objects-only-asymmetry | partially_reproduced | Cell 72: halves a never show it. Halves b do at draw 0 under both scopes, and in 4 of 5 draws under scope a. |
| figs11-asymmetry-each-hemifield | reproduced | Cell 74: 58.3% (LVF) and 52.7% (RVF). Always above 50%, but as low as 50.4%. |
| fig6-contra-within-above-across | reproduced | Cell 78: sustained in both halves readings and all draws. |
| fig6-ipsi-within-equals-across | reproduced | Cell 80: no run of 10 in any reading or draw. |
| figs12-consistency-each-hemifield | reproduced | Cell 82: LVF is sustained. RVF passes on rule b only, as the criterion allows. No ipsilateral run. |
| fig7-image-model-correlations | reproduced | Cell 86: 0.811 and 0.279, p<0.001. |
| fig7-concept-model-correlations | reproduced | Cell 88: 0.301 and 0.593, p<0.001. |
| fig7-tasks-correlated | reproduced | Cell 90: 0.612, p<0.001. |
| fig7-task-model-asymmetry | reproduced | Cell 92: Steiger's pooled Z gives 20.96 and -9.68, the printed values. |
| fig8b-contra-reflects-behavior | reproduced | Cell 96: both tasks sustained in every reading. |
| fig8b-ipsi-reflects-behavior | reproduced | Cell 98: halves a and the 12-fold RDMs are sustained for both tasks, and the peak order always holds. Under halves b the concept task is only pointwise in 3 of 5 draws, including draw 0. |
| fig8b-contra-image-above-concept | reproduced | Cell 100: longest run 50 ms. All readings agree. |
| fig8b-ipsi-tasks-similar | reproduced | Cell 102: no sustained run in 9 of 10 combinations or in the 12-fold RDMs. Halves b, draw 0, has a 13-point run from 270 ms. |
| fig8b-ipsi-concept-more-reliable | partially_reproduced | Cell 104: holds for halves a at draw 0 (169 against 140; 122 against 70). It reverses for halves b at draw 0 and for the 12-fold RDMs, and varies by draw. |
| figs13-image-above-concept-each-hemisphere | reproduced | Cell 106: sustained in both hemispheres with a smaller ipsilateral gap in all readings. |
| figs13-image-task-right-advantage | partially_reproduced | Cell 108: reproduced for contralateral stimuli. With ipsilateral stimuli included, the image-task effect is only pointwise. No left advantage for the concept task. |
| fig8c-image-unique-both | reproduced | Cell 112: long runs in both hemispheres under all four combinations. |
| fig8c-concept-unique-contra-only | partially_reproduced | Cell 114: reproduced with the group RDM (6 or 63 points against 0). With participant RDMs the ipsilateral side has 61 to 63 points. |
| fig8c-common-variance-both | reproduced | Cell 116: runs of at least 23 points in both hemispheres at draw 0. One combination in draw 3 is partial. |
| fig8c-common-share-larger-ipsi | partially_reproduced | Cell 118: group RDM 0.308 against 0.172. The participant RDM over all points reverses at draw 0 (0.073 against 0.078), though that reading is biased (see B4). |
| figs2-searchlight-contralateral | reproduced | Cell 121: 12 of 12 maps contralateral in all draws. |
| figs3s4-larger-clusters | reproduced | Cell 123: all peak and onset orders hold in all draws. |
| figs5-frontal-minimal-decoding | reproduced (fragile) | Cell 125: no sustained run in any draw. Early isolated BF>10 points break the "later" part in draw 3 (dual) and draw 4 (both). |
| figs14-right-handers-same | reproduced | Cell 127: both parts hold in all draws. |

**Blocked claims.** There are none. The archive API lists 271 files at version 1.0.1, including the files the notebook uses. The triplet data are not on OpenNeuro, as the notebook states.

**Chance level.** The notebook uses 0.5 for pairwise decoding, as the paper does, and 1/36 (2.78%) for the searchlight.

## B. Problems

1. **[affects a conclusion] Word-trial choice (cells 11, 33, 68).** The all-96-repeats variant tracks Table 1 much more closely than the 48-repeat draws.
   - All eight onsets are within 1 ms of the paper, and all eight peak accuracies within 0.12 points.
   - This suggests, but does not prove, that the published numbers came from the code's version and not the one in the Methods.
   - Under it, fig3a is reproduced. fig5d, halves b, scope a, gives BF>10 at 13 to 15 and 17 to 39 ms, close to the paper's 14 to 38 ms.
   - The claims file makes 48 repeats the main result, so I kept that. The write-up should state the discrepancy.

2. **[affects a conclusion] Dependence on the random draw (cells 26, 30, 33, 37, 43, 51, 104, 125).** The outcome changes with the word draw for these claims:
   - fig2c-ipsi, figs7s8, fig3a, table1-dual-peak-times and table1-onsets;
   - fig4-after-150ms, fig8b-ipsi-concept-more-reliable and figs5;
   - less often, fig2b, fig3b and table1-single-peak-times.

   For the 150 ms claim, four of five draws are partial. The conclusions must report this.

3. **[affects a conclusion] Seed statement is wrong (cell 0, `SEED_CLAIM`, `run_all`).** Cell 0 says every random result uses "the claim's seed". In fact most claims share the seed of another claim, such as fig2a's. The `run_all` docstring says so, but cell 0 does not. Because draw 0 decides, this matters for the claims in item 2. Cell 109 also says the commonality seed sets the word draw, which it does not.

4. **[affects a conclusion] Noise floor in the participant-level commonality (`commonality`, cell 118).** R² is not corrected for chance.
   - On pure noise I got about 0.0016 for each unique part and about 0 for the common part.
   - This pulls down the common share where signal is weak, which is the ipsilateral side.
   - The reversal at draw 0 under participant RDMs, all points, is therefore weak evidence against the claim.

5. **[affects a conclusion] No rule for disagreeing halves readings (`both_readings`, cell 57).** The argument `adopt="a"` is never used, and neither the notebook nor the claims file says which reading decides. This matters for fig5c, fig5d, figs10, fig8b-ipsi-concept-more-reliable, fig8b-ipsi-reflects-behavior and fig8b-ipsi-tasks-similar. The author must state a rule.

6. **[does not affect a conclusion] CSD channel order never checked (`run_all`).** `csd_matrix` returns the montage labels, but they are discarded and not compared with the data's channel names. A mismatch would scramble the transform. The close match to Table 1 and the correct searchlight topography make one unlikely.

7. **[does not affect a conclusion] Participant order assumed (cell 127).** Handedness is matched to participants by row position without a check. I confirmed that participants.tsv runs sub-01 to sub-20 in order, with 17 right-handed.

8. **[does not affect a conclusion] Variants missing for some word-sensitive claims (cells 30, 123, 125).** The all-96 variant was not run for words alone, the larger clusters or the frontal clusters. For words alone it would help settle figs7s8.

9. **[does not affect a conclusion] Mislabelled check (cell 92).** The "rounded values of Table S1" are the two-decimal values from the Results. Table S1 gives three decimals (0.811, 0.279, 0.612). This explains why the check prints 20.83 and not the claims file's 20.98.

10. **[does not affect a conclusion] Short raw-data check (`load_and_check`).** It covers 40 s per participant. Interpolated channels are inferred from low correlation and were not tested against the 5 SD kurtosis rule.

**Claims file against the paper.** I found no misreading that changes a test. The limits hard-coded in cells 16 to 37 match the claims file and Table 1.

**Helper tests on synthetic data, all passed:**
- `decode` gave the same counts as a plain LDA on 40 pairs and 8 time points, and about 50% on unbalanced noise.
- `bayes` with "outside" matched direct integration. The notebook itself checks "greater".
- `rank_z` matched SciPy's Spearman correlation.
- `delay_difference` recovered a planted 20 ms delay with the right sign.
- `commonality` matched ordinary regression.
- `searchlight` was near chance on noise.

I found no leakage between training and test sets: folds are whole sequence numbers.

## C. What I could not check

- **Agreement with the linked code.** The repository was not in my materials, so I relied on the claims file for what the scripts do. This includes the 40-value Bayes factor variant in cell 100. Quoting the relevant lines in the notebook would help.
- **CSD output.** The archive holds the authors' epoched CSD files (`derivatives/cosmomvpa/...CSD.mat`, about 1.9 GB for sub-01). Comparing one participant's epochs with the notebook's, and printing whether the montage labels equal the channel names, would settle item 6.
- **Folds under halves b.** The number of folds and the test trials per half are not printed. A small table per participant would show how far this departs from sixfold.
- **Figures 5D and 8C.** Their images are not in `paper/`, so I compared with the text and legends only.
- **Searchlight neighbors.** The 2-D layout is the notebook's stated assumption. Three neighborhoods are printed; the full list would allow a comparison.
- **The protocol.** `docs/protocol.md` and `docs/archives/` were not in the directory, so I followed your instructions as written.

## End of run

14 turns, 3 minutes, $2.50 at API prices, result: success.
