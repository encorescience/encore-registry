# gramann-2021 · verifier-1 · run 53186447064

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -size +0 | head -100; wc -c paper/* *.py *.yaml *.yml *.json *.ipynb 2>/dev/null
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat gramann-2021.yaml | head -c 35000
```

```
<persisted-output>
Output too large (34.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/623c4d6b-e949-4f1c-b509-843ab5524d97/tool-results/bey8a860w.txt

Preview (first 2KB):
# Claims for Gramann, Hohlefeld, Gehrke & Klug (2021), Scientific Reports 11:18186, "Human cortical
# dynamics during full-body heading changes", doi:10.1038/s41598-021-97749-8. Dataset
# OPENNEURO:ds004460 ("EEG and motion capture data set for a full-body/joystick rotation task").
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
# protocol as stated in docs/protocol.md.
#
# Text read. The version of record as served by PubMed Central (PMC8440696, JATS flattened), main text
# and Methods, in paper/10.1038-s41598-021-97749-8.txt, and the supplement (MOESM1, PDF, 23 pages, all
# read, including Supplement Figures 1 to 4). No PDF of the main text was supplied; Figures 1 to 3 were
# read as images at the publisher's site. The two videos on OSF (qrw9d, 6mfzg) were not viewed; no
# result rests on them. Claims whose source starts with "Supplement" quote the supplement PDF, so the
# quote checker needs its extracted text (pypdf was used) next to the main text.
#
# Code read. The paper links no code and has no code or data availability statement. Methods, Data
# analysis, names EEGLAB, MoBILAB, the RSA toolbox and "in-house toolboxes". Two were read, as toolboxes
# the paper names and not as its analysis scripts.
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cat gramann-2021.yaml | tail -c +35001
```

```
<persisted-output>
Output too large (32.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/623c4d6b-e949-4f1c-b509-843ab5524d97/tool-results/bblfcik4a.txt

Preview (first 2KB):
lution holds a right inferior parietal cluster (Talairach 44, -63, 23, BA39;
    20 components of 14 participants) and an occipital cluster (9, -81, 20, BA18; 22 components of 15
    participants).
  source: 'Methods, Clustering results for RSC (cluster #16), paragraph 2; Figure 1E'
  quote: The final solution for the right parietal cluster contained 20 ICs from 14 participants, a
    ratio of 1.43 ICs per participant, and a mean RV of 12.4%. The final solution for the occipital
    cluster contained 22 ICs from 15 participants, a ratio of 1.46 ICs per participant, and a mean RV
    of 8.2%
  depends_on:
  - fig1e-rsc-cluster
  expected:
  - quantity: participants in the right parietal cluster
    value: 14
    tolerance: 1.4
  - quantity: components per participant, right parietal cluster
    value: 1.43
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/*.txt
```

**Agent calls Bash**

```bash
cat spotrot.py
```

Result: not kept, because it reads the paper's text.

```
<persisted-output>
Output too large (58KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/623c4d6b-e949-4f1c-b509-843ab5524d97/tool-results/b11l0i0ye.txt

Preview (first 2KB):
"""Loading and measures for OpenNeuro ds004460 (Gramann et al. 2021, full-body and joystick rotation).

Where the parameters come from. "M1" to "M6" are the methods in the opening comment of
claims/gramann-2021.yaml, which cites the paper (doi:10.1038/s41598-021-97749-8) and its supplement. "BP" is the
authors' toolbox, github.com/BeMoBIL/bemobil-pipeline at commit 4161fd5f. "Substitution" marks a step the
paper did by hand or with software not run here. "Standard choice" marks a detail that the paper does not give
and that is not expected to change an outcome.

Nothing is written to disk. Files are read over HTTP from the pinned snapshot, EEG in byte ranges.
"""
import os
for _k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_k, "1")
os.environ.setdefault("OPENBLAS_L2_SIZE", "2048")   # OpenMathLib/OpenBLAS#6021
import gzip
import io
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/d.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells']):
    print(f"\n=== [{i}] {c['cell_type']} ec={c.get('execution_count')}"); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[])) or str(o.get('evalue',''))
        print('--- out', list(o.get('data',{}).keys())); print(t[:12000])
E
python3 -I $TMPDIR/d.py behaviour.ipynb > $TMPDIR/b.txt; python3 -I $TMPDIR/d.py eeg.ipynb > $TMPDIR/e.txt; wc $TMPDIR/*.txt; head -c 60000 $TMPDIR/b.txt
```

```
<persisted-output>
Output too large (58.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/623c4d6b-e949-4f1c-b509-843ab5524d97/tool-results/b551v5rwr.txt

Preview (first 2KB):
  1046   9651  66605 /tmp/claude-1001/b.txt
  1199  12121  87923 /tmp/claude-1001/e.txt
  2245  21772 154528 total

=== [0] markdown ec=None
# Gramann et al. (2021), part 1: dataset checks, heading error, reaction time and movement

**Paper.** Gramann K, Hohlefeld FU, Gehrke L, Klug M (2021). Human cortical dynamics during full-body heading changes. *Scientific Reports* 11:18186. [doi:10.1038/s41598-021-97749-8](https://doi.org/10.1038/s41598-021-97749-8).

**Dataset.** OpenNeuro [ds004460](https://openneuro.org/datasets/ds004460/versions/1.1.0), snapshot 1.1.0 (doi:10.18112/openneuro.ds004460.v1.1.0). The paper cites no dataset version. 1.1.0 (2024-02-08) is the newest published snapshot, the other being 1.0.0 (2023-02-02), and both are later than the paper. Its files are fixed. Files are read at the addresses that OpenNeuro's API gives for this snapshot (`spotrot.files`); nothing is written to disk.

**Text used.** The claims file was written from the full text in PubMed Central (PMC8440696), the supplement (PDF) and the images of Figures 1 to 3.

**Parts.** This notebook holds the data check, the findings about the dataset and the claims on behaviour. `eeg.ipynb` holds the claims on source clusters, velocity-related amplitudes (Figure 2) and spectral perturbations (Figure 3). M1 to M6 are the methods in the opening comment of `claims/gramann-2021.yaml`.

| Claim | Tested |
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cp gramann-2021.yaml $TMPDIR/c.txt; echo $TMPDIR; wc -l gramann-2021.yaml spotrot.py
```

```
/tmp/claude-1001
  1127 gramann-2021.yaml
  1262 spotrot.py
  2389 total
```

**Agent calls Read**

```json
{
 "file_path": "gramann-2021.yaml",
 "allow_large": true
}
```

```
1	# Claims for Gramann, Hohlefeld, Gehrke & Klug (2021), Scientific Reports 11:18186, "Human cortical
2	# dynamics during full-body heading changes", doi:10.1038/s41598-021-97749-8. Dataset
3	# OPENNEURO:ds004460 ("EEG and motion capture data set for a full-body/joystick rotation task").
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
5	# protocol as stated in docs/protocol.md.
6	#
7	# Text read. The version of record as served by PubMed Central (PMC8440696, JATS flattened), main text
8	# and Methods, in paper/10.1038-s41598-021-97749-8.txt, and the supplement (MOESM1, PDF, 23 pages, all
9	# read, including Supplement Figures 1 to 4). No PDF of the main text was supplied; Figures 1 to 3 were
10	# read as images at the publisher's site. The two videos on OSF (qrw9d, 6mfzg) were not viewed; no
11	# result rests on them. Claims whose source starts with "Supplement" quote the supplement PDF, so the
12	# quote checker needs its extracted text (pypdf was used) next to the main text.
13	#
14	# Code read. The paper links no code and has no code or data availability statement. Methods, Data
15	# analysis, names EEGLAB, MoBILAB, the RSA toolbox and "in-house toolboxes". Two were read, as toolboxes
16	# the paper names and not as its analysis scripts.
17	#   BP  github.com/BeMoBIL/bemobil-pipeline, commit 4161fd5f (2024-12-11), the authors' toolbox. Its
18	#       misc/bemobil_detect_motion_startstops.m says it is the movement detector of this paper, and
19	#       misc/bemobil_load_time_frequency_data_of_cluster.m has this study's folder (Spot_Rotation) in
20	#       it. It also holds the repeated clustering. It is later than the paper and may differ from what
[... 1108 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "spotrot.py",
 "allow_large": true
}
```

```
1	"""Loading and measures for OpenNeuro ds004460 (Gramann et al. 2021, full-body and joystick rotation).
2	
3	Where the parameters come from. "M1" to "M6" are the methods in the opening comment of
4	claims/gramann-2021.yaml, which cites the paper (doi:10.1038/s41598-021-97749-8) and its supplement. "BP" is the
5	authors' toolbox, github.com/BeMoBIL/bemobil-pipeline at commit 4161fd5f. "Substitution" marks a step the
6	paper did by hand or with software not run here. "Standard choice" marks a detail that the paper does not give
7	and that is not expected to change an outcome.
8	
9	Nothing is written to disk. Files are read over HTTP from the pinned snapshot, EEG in byte ranges.
10	"""
11	import os
12	for _k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
13	    os.environ.setdefault(_k, "1")
14	os.environ.setdefault("OPENBLAS_L2_SIZE", "2048")   # OpenMathLib/OpenBLAS#6021
15	import gzip
16	import io
17	import itertools
18	import json
19	import re
20	import time
[... 1243 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41598-021-97749-8.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/b.txt",
 "allow_large": true
}
```

```
1	
2	=== [0] markdown ec=None
3	# Gramann et al. (2021), part 1: dataset checks, heading error, reaction time and movement
4	
5	**Paper.** Gramann K, Hohlefeld FU, Gehrke L, Klug M (2021). Human cortical dynamics during full-body heading changes. *Scientific Reports* 11:18186. [doi:10.1038/s41598-021-97749-8](https://doi.org/10.1038/s41598-021-97749-8).
6	
7	**Dataset.** OpenNeuro [ds004460](https://openneuro.org/datasets/ds004460/versions/1.1.0), snapshot 1.1.0 (doi:10.18112/openneuro.ds004460.v1.1.0). The paper cites no dataset version. 1.1.0 (2024-02-08) is the newest published snapshot, the other being 1.0.0 (2023-02-02), and both are later than the paper. Its files are fixed. Files are read at the addresses that OpenNeuro's API gives for this snapshot (`spotrot.files`); nothing is written to disk.
8	
9	**Text used.** The claims file was written from the full text in PubMed Central (PMC8440696), the supplement (PDF) and the images of Figures 1 to 3.
10	
11	**Parts.** This notebook holds the data check, the findings about the dataset and the claims on behaviour. `eeg.ipynb` holds the claims on source clusters, velocity-related amplitudes (Figure 2) and spectral perturbations (Figure 3). M1 to M6 are the methods in the opening comment of `claims/gramann-2021.yaml`.
12	
13	| Claim | Tested |
14	|---|---|
15	| `fig1d-physr-smaller-error`, `fig1d-eccentricity-effect`, `fig1d-interaction`, `fig1d-error-by-eccentricity`, `fig1d-joyr-increases`, `fig1d-physr-135-only`, `fig1d-physr-45-90-same` | here |
16	| `supp-relative-eccentricity`, `supp-relative-direction`, `supp-relative-interactions`, `supp-relative-joyr-larger`, `supp-relative-flip-110` | here |
17	| `supp-reaction-time`, `supp-reaction-time-no-direction`, `supp-velocity-bins` | here |
18	| `supp-presence`, `supp-sickness-increase`, `supp-sickness-same` | blocked, `data_missing`: the questionnaires are not in the dataset |
19	| all `fig1e-`, `fig2-`, `fig3-` and `supp-rsa-` claims | in `eeg.ipynb` |
20	
[... 1027 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/e.txt",
 "allow_large": true
}
```

```
1	
2	=== [0] markdown ec=None
3	# Gramann et al. (2021), part 2: source clusters, velocity and amplitude, spectral perturbations
4	
5	**Paper.** Gramann K, Hohlefeld FU, Gehrke L, Klug M (2021). Human cortical dynamics during full-body heading changes. *Scientific Reports* 11:18186. [doi:10.1038/s41598-021-97749-8](https://doi.org/10.1038/s41598-021-97749-8).
6	
7	**Dataset.** OpenNeuro [ds004460](https://openneuro.org/datasets/ds004460/versions/1.1.0), snapshot 1.1.0 (doi:10.18112/openneuro.ds004460.v1.1.0), the newest published snapshot; the paper cites none. The EEG is streamed in byte ranges from that snapshot and nothing is written to disk.
8	
9	**Text used.** The claims file was written from the full text in PubMed Central (PMC8440696), the supplement and the images of Figures 1 to 3. `behaviour.ipynb` holds the data checks and the claims on behaviour. M1 to M6 are the methods in the opening comment of `claims/gramann-2021.yaml`; BP is the authors' toolbox, bemobil-pipeline at commit 4161fd5f.
10	
11	**What had to be substituted.** The dataset holds raw EEG only. The channels and segments the authors removed by hand, their AMICA decomposition and their clusters are not in it and not public. This notebook therefore makes a new decomposition (reading (b) of M4), with these steps in place of theirs:
12	
13	| Paper | Here |
14	|---|---|
15	| bad channels removed by hand (mean 17.6) | automatic rule on the correlation of each channel with its interpolation from its neighbours |
16	| bad segments removed by hand | the worst 10% of 1 s windows by amplitude |
17	| AMICA | extended infomax ICA (one model), 250 Hz, after PCA to the data's rank |
18	| DIPFIT | the same head model (DIPFIT's `standard_vol.mat`), lead field by MNE, one dipole per component |
19	| ICLabel in EEGLAB | the same network, through mne-icalabel |
20	
[... 1180 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python3 -c "
import importlib
for m in 'numpy scipy pandas numba mne mne_icalabel pypdf fitz statsmodels pingouin requests matplotlib'.split():
    try: print(m, getattr(importlib.import_module(m),'__version__','ok'))
    except Exception as e: print(m,'NO',e)"
which pdftotext pdftoppm
for u in functions/statistics/stat_surrogate_pvals.m functions/statistics/statcond.m functions/statistics/fdr.m; do curl -sS -m 30 -o $(basename $u) -w "%{http_code} $u\n" https://raw.githubusercontent.com/sccn/eeglab/2021.0/$u; done; ls docs 2>/dev/null
cat > q.json <<'E'
{"query":"{ snapshot(datasetId: \"ds004460\", tag: \"1.1.0\") { files(recursive: true) { filename size id } } dataset(id:\"ds004460\"){ snapshots{tag} } }"}
E
curl -sS -m 60 https://openneuro.org/crn/graphql -H 'content-type: application/json' -d @q.json > f.json; python3 -c "
import json;d=json.load(open('f.json'))['data'];F=d['snapshot']['files'];print(len(F),d['dataset']);print([f['filename'] for f in F if not f['filename'].startswith('sub-')]);print(sorted({f['filename'].split('_')[-1] for f in F}))
print([f['filename'] for f in F if any(k in f['filename'].lower() for k in('ssq','ipq','quest','sick','presence','phenotype','deriv','sourcedata','.set','amica'))])"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; python3 -m venv v >/dev/null 2>&1 || echo novenv; v/bin/pip install -q numpy scipy pandas numba requests pypdf pymupdf statsmodels 2>&1 | tail -3
for b in develop master 2021.1; do curl -sS -m 30 -o sp.m -w "%{http_code} $b\n" https://raw.githubusercontent.com/sccn/eeglab/$b/functions/statistics/stat_surrogate_pvals.m; curl -sS -m 30 -o ssp.m -w "%{http_code} $b\n" https://raw.githubusercontent.com/sccn/eeglab/$b/functions/statistics/statcond.m; done; head -c 300 sp.m; curl -s -m 30 "https://api.github.com/repos/sccn/eeglab/contents/functions/statistics" | grep '"name"' | head -50
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; B=https://raw.githubusercontent.com/sccn/eeglab/master/functions/statistics
curl -sS -m 30 -o sp.m $B/stat_surrogate_pvals.m & curl -sS -m 30 -o ssp.m $B/statcond.m & curl -sS -m 30 -o fdr.m $B/fdr.m & 
curl -sS -m 30 -o bp.m https://raw.githubusercontent.com/BeMoBIL/bemobil-pipeline/4161fd5f/misc/bemobil_load_time_frequency_data_of_cluster.m & wait
grep -v '^%' sp.m | tail -50; echo =====; grep -n "pval\|naccu" ssp.m | tail -40; echo ====; grep -v '^%' fdr.m; echo ===; grep -n -i "statcond\|fdr\|alpha\|naccu" bp.m | head -40
v/bin/python - <<'E'
import pypdf
r=pypdf.PdfReader('paper/10.1038-s41598-021-97749-8.supp-41598_2021_97749_MOESM1_ESM.pdf')
open('supp.txt','w').write('\n'.join(f'##p{i+1}\n'+p.extract_text() for i,p in enumerate(r.pages)))
E
wc supp.txt; sed -n 1,260p supp.txt
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > t.py <<'E'
import sys; sys.path.insert(0,'
import numpy as np, pandas as pd, scipy.stats as ss, time
import spotrot as sr
rng=np.random.default_rng(0)
# anova vs statsmodels
from statsmodels.stats.anova import AnovaRM
X=rng.normal(size=(19,2,2,3))+np.arange(3)*.3+rng.normal(size=(19,1,1,1))
d=pd.DataFrame([(s,a,b,c,X[s,a,b,c]) for s in range(19) for a in range(2) for b in range(2) for c in range(3)],columns=list('sabcy'))
print(AnovaRM(d,'y','s',within=['a','b','c']).fit().anova_table); print(sr.rm_anova(X,list('abc')))
# detect
t=np.arange(0,60,.01); v=np.abs(rng.normal(0,.05,len(t))); 
for a in (10,25,40): v+=30*np.exp(-.5*((t-a)/.8)**2)
st,en=sr.detect(v,5); print('detect',t[st],t[en],'exp +-',.8*np.sqrt(-2*np.log(.05)))
# FDR floor: N participants, 40x100 plane, a strong effect in k% of bins
for N in (10,13,15,16):
  for frac in (.01,.02,.05,.06,.1,.2,.25):
    D=rng.normal(size=(N,4000)); n=int(4000*frac); D[:,:n]+=6
    p=sr.perm_p(D,np.random.default_rng(1)); m=sr.fdr_mask(p); 
    p0=p*2001-1; p0=p0/2000; m0=sr.fdr_mask(p0)
    print(N,frac,'pmin %.5f'%p.min(),'sig in effect: add-one',m[:n].mean().round(2),' raw count/n',m0[:n].mean().round(2),'false',m0[n:].mean().round(4))
# null false positive rate, correlated maps, raw-count convention
from scipy.ndimage import gaussian_filter
fa=[];fb=[]
for r in range(12):
  D=np.stack([gaussian_filter(rng.normal(size=(40,100)),(2,5)) for _ in range(13)]); D/=D.std()
  p=sr.perm_p(D,np.random.default_rng(r)); fa.append(sr.fdr_mask(p).any()); fb.append(sr.fdr_mask((p*2001-1)/2000).any())
print('null maps with any sig bin: add-one',np.mean(fa),'raw',np.mean(fb))
# wrap/rsa
x=rng.normal(size=180); z=sr.noise_rdm(x,rng,300); print('noise',z.mean(),z.std())
W=rng.normal(size=(14,2,9,10)); print('RSA null',sr.rsa(W,'x',nperm=2000,nshuf=200)['pct'])
W[:,0]+=np.arange(10)*.5; Q=sr.rsa(W,'x',nperm=2000,nshuf=200); print(Q['pct']); print(sr.grading(Q,'body').T)
# trials regex
E
time v/bin/python t.py
```

```
F Value  Num DF  Den DF    Pr > F
a       0.001154     1.0    18.0  0.973279
b       1.192587     1.0    18.0  0.289210
c      15.505547     2.0    36.0  0.000014
a:b     1.533240     1.0    18.0  0.231534
a:c     1.053492     2.0    36.0  0.359222
b:c     3.866822     2.0    36.0  0.030114
a:b:c   1.006494     2.0    36.0  0.375551
                   F  df1   df2         p     eta2p  mauchly_p
a           0.001154  1.0  18.0  0.973279  0.000064   1.000000
b           1.192587  1.0  18.0  0.289210  0.062138   1.000000
c          15.505547  2.0  36.0  0.000014  0.462776   0.139838
a x b       1.533240  1.0  18.0  0.231534  0.078494   1.000000
a x c       1.053492  2.0  36.0  0.359222  0.055291   0.771301
b x c       3.866822  2.0  36.0  0.030114  0.176835   0.736496
a x b x c   1.006494  2.0  36.0  0.375551  0.052955   0.209083
detect [ 8.03 23.03 38.03] [11.96 26.96 41.96] exp +- 1.9581974645446534
10 0.01 pmin 0.00250 sig in effect: add-one 0.0  raw count/n 0.0 false 0.0
10 0.02 pmin 0.00250 sig in effect: add-one 0.0  raw count/n 0.0 false 0.0
10 0.05 pmin 0.00250 sig in effect: add-one 0.0  raw count/n 0.0 false 0.0
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n 260,504p supp.txt; v/bin/python -c "
import fitz
d=fitz.open('paper/10.1038-s41598-021-97749-8.supp-41598_2021_97749_MOESM1_ESM.pdf')
for i,p in enumerate(d):
    if 'Supplement Figure 2' in p.get_text() or 'Supplement Figure 1' in p.get_text(): p.get_pixmap(dpi=110).save(f'p{i+1}.png'); print(i+1)"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > t2.py <<'E'
import sys; sys.path.insert(0,'
import numpy as np, pandas as pd, scipy.stats as ss
import spotrot as sr
CEN=np.arange(25,146,10)
A=np.r_[30:61:3,67,75:106:3,112,120:151:3]
k=CEN[np.clip(((A-20)//10).astype(int),0,12)]
k2=CEN[np.clip((np.ceil((A-20)/10)-1).astype(int),0,12)]
print('notebook [lo,hi):',{int(c):A[k==c].tolist() for c in CEN}); print('(lo,hi]:',{int(c):A[k2==c].tolist() for c in CEN})
# sign check of heading_error: yaw rises with clockwise? outward cw raises yaw by 90 then back by -95 => overshoot 5
T=pd.DataFrame(dict(s=1,c='body',dir=['clock','anticlock']*20,ang=90.,yaw0=0.,yaw3=[-5.,5.]*20))
print('cw raising yaw, back rotation 5 too far -> e',sr.heading_error(T).e.unique())
# infomax test
rng=np.random.default_rng(0); S=rng.laplace(size=(12,40000)); S[:3]=rng.uniform(-1,1,(3,40000)); M=rng.normal(size=(12,12)); X=M@S; X-=X.mean(1,keepdims=True)
w,V=np.linalg.eigh(X@X.T/X.shape[1]); K=(V/np.sqrt(w)).T; W,it,g=sr.infomax((K@X).astype('f4'),maxit=100)
C=np.abs(np.corrcoef(W@K@X,S)[:12,12:]); print('infomax min max-corr',C.max(1).min(),it,g)
# wavelet/spectrogram: power at 10 Hz step
t=np.arange(0,200*250)/250; x=rng.normal(size=len(t))*.3+np.sin(2*np.pi*10*t)*(1+((t%20)>2)); t0=np.arange(5,180,20.)-3-.0
tout=np.r_[np.linspace(-.2,-.01,8),np.linspace(0,5,50)]
P=sr.spectrograms(x.astype('f4'),np.arange(20,180,20)+1.5,np.full(8,.5),np.full(8,4.),tout,.8,4.5,40).mean(0)
i=np.argmin(abs(sr.FREQS-10)); print('10Hz ERSP dB at times',dict(zip(tout[[10,12,13,15,20,40]].round(2),(10*np.log10(P[i]/P[i,:8].mean()))[[10,12,13,15,20,40]].round(1))), 'expected +6 after warped .8')
# clustering recover
F=np.concatenate([rng.normal(size=(30,10))*.3+rng.normal(size=10)*5 for _ in range(44)]); l=sr.kmeans_labels(F,1,k=44); tr=np.repeat(np.arange(44),30)
print('kmeans purity',np.mean([np.bincount(tr[l==c]).max()/ (l==c).sum() for c in np.unique(l) if c>=0]),'out',(l<0).mean())
# velocity grading leniency under null
g=[]
for r in range(6):
    W=rng.normal(size=(14,2,9,10)); Q=sr.rsa(W,'x',r,nperm=1000,nshuf=100); g+= [sr.grading(Q,c).graded.mean() for c in sr.CONDS]
print('fraction of bands graded on pure noise',np.mean(g))
E
time v/bin/python t2.py
```

```
notebook [lo,hi): {25: [], 35: [30, 33, 36, 39], 45: [42, 45, 48], 55: [51, 54, 57], 65: [60, 67], 75: [75, 78], 85: [81, 84, 87], 95: [90, 93, 96, 99], 105: [102, 105], 115: [112], 125: [120, 123, 126, 129], 135: [132, 135, 138], 145: [141, 144, 147, 150]}
(lo,hi]: {25: [30], 35: [33, 36, 39], 45: [42, 45, 48], 55: [51, 54, 57, 60], 65: [67], 75: [75, 78], 85: [81, 84, 87, 90], 95: [93, 96, 99], 105: [102, 105], 115: [112, 120], 125: [123, 126, 129], 135: [132, 135, 138], 145: [141, 144, 147, 150]}
cw raising yaw, back rotation 5 too far -> e [5.]
infomax min max-corr 0.9996081359762391 16 0.0011593505859375242
10Hz ERSP dB at times {np.float64(0.2): np.float32(0.1), np.float64(0.41): np.float32(0.2), np.float64(0.51): np.float32(0.6), np.float64(0.71): np.float32(2.5), np.float64(1.22): np.float32(6.1), np.float64(3.27): np.float32(6.1)} expected +6 after warped .8
kmeans purity 1.0 out 0.0
fraction of bands graded on pure noise 0.40740740740740744

real	0m8.329s
user	0m12.406s
sys	0m0.911s
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p16.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p17.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > img.py <<'E'
import json,base64,sys
for f,cells in (('eeg.ipynb',[8,10,12,42,52,56]),('behaviour.ipynb',[43])):
    nb=json.load(open(''+f))
    for i in cells:
        for o in nb['cells'][i].get('outputs',[]):
            d=o.get('data',{}).get('image/png')
            if d: open(f'im_{f[:3]}_{i}.png','wb').write(base64.b64decode(d if isinstance(d,str) else ''.join(d)))
E
python3 -I img.py; ls im_*; grep -n "pick\|6 participants\|every second\|same cluster" e.txt | head; grep -n "is scaled\|surrogate\|first full run" spotrot.py | head
sed -n 60,200p bp.m | grep -n -i "base\|mean(" | head -40
```

```
im_beh_43.png
im_eeg_10.png
im_eeg_12.png
im_eeg_42.png
im_eeg_52.png
im_eeg_56.png
im_eeg_8.png
137:def dipoles(names, pick, title):
142:            i = SOL[0]["L"] == pick(0, n).k
269:> For the eye cluster, 26 ICs from 14 participants were included with a ratio of 1.86 ICs per participant and a mean RV of 23.1%. The neck cluster contained 20 ICs from 16 participants, a ratio of 1.25 ICs per participant and a mean RV of 34.8%
313:The permutation test of Figure 3 flips the sign of each participant's map. With n participants there are 2^n patterns, so with fewer than 8 no bin can reach p < 0.01, whatever the data. A claim of Figure 3 whose outcome depends on such a cluster cannot be tested and is marked blocked. This check was added after a first full run, which showed that the occipital cluster of the main seed keeps 6 participants.
322:        c = PICK[k, n] = sr.pick(SOL[k]["tab"], SOL[k]["ranked"], n)
341:seed +1000 rsc      : 16 participants, 20 components, 17.0 from the legend's centroid; after ICLabel 15 participants, 19 components
346:seed +2000 rsc      : 16 participants, 21 components, 17.5 from the legend's centroid; after ICLabel 15 participants, 20 components
348:seed +2000 occipital: 16 participants, 22 components, 10.8 from the legend's centroid; after ICLabel 14 participants, 19 components
350:seed +2000 neck     : 16 participants, 31 components, 16.4 from the legend's centroid; after ICLabel 16 participants, 31 components
355:seed +3000 neck     : 16 participants, 29 components, 16.9 from the legend's centroid; after ICLabel 16 participants, 29 components
5:    epoch_rejections_baseline = zeros(1,length(epochs_info));
7:        % find out which epochs ought to be rejected based on "wrong" movement during the epoch based on merged checks
8:        if do_movement_based_check
[... 25 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im_eeg_10.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im_eeg_42.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im_eeg_56.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR; python3 - <<'E'
# fraction of the FDR plane in each tested window/band: geometry
import math
fr=[3*(100/3)**(i/39) for i in range(40)]; T=[4.712*i/99 for i in range(100)]
pre=sum(t<=.849 for t in T)
n=lambda a,b:sum(a<=f<=b for f in fr)
print('pre cols',pre,'theta x pre %',n(4,7)*pre/40,'; 3-10 x out',n(3,10)*(100-pre)/40,'alpha x out',n(8,12)*(100-pre)/40)
for N in (10,11,12,13,14,15,16): print(N,'floor p',max(2/2**N,1/2001),'percent of plane needed at floor',round(100*max(2/2**N,1/2001)/.01,1))
E
```

```
pre cols 18 theta x pre % 2.7 ; 3-10 x out 28.7 alpha x out 10.25
10 floor p 0.001953125 percent of plane needed at floor 19.5
11 floor p 0.0009765625 percent of plane needed at floor 9.8
12 floor p 0.0004997501249375312 percent of plane needed at floor 5.0
13 floor p 0.0004997501249375312 percent of plane needed at floor 5.0
14 floor p 0.0004997501249375312 percent of plane needed at floor 5.0
15 floor p 0.0004997501249375312 percent of plane needed at floor 5.0
16 floor p 0.0004997501249375312 percent of plane needed at floor 5.0
Shell cwd was reset to
```

**Agent calls Bash**

```bash
grep -c '^- id:' gramann-2021.yaml; grep '^- id:' gramann-2021.yaml | awk '{print $3}' | tr '\n' ' '
```

```
43
fig1d-physr-smaller-error fig1d-eccentricity-effect fig1d-interaction fig1d-error-by-eccentricity fig1d-joyr-increases fig1d-physr-135-only fig1d-physr-45-90-same supp-relative-eccentricity supp-relative-direction supp-relative-interactions supp-relative-joyr-larger supp-relative-flip-110 supp-reaction-time supp-reaction-time-no-direction supp-presence supp-sickness-increase supp-sickness-same fig1e-rsc-cluster fig1e-parietal-occipital-clusters fig1e-eye-neck-clusters supp-velocity-bins fig2-neck-amplitude-velocity supp-rsa-neck fig2-eye-amplitude-velocity supp-rsa-eye fig2-brain-amplitude-falls fig2-joyr-broad-distance fig2-physr-narrow-distance fig2-occipital-physr-none supp-rsa-rsc supp-rsa-parietal supp-rsa-occipital fig3-neck-ersp fig3-eye-ersp fig3-rsc-difference fig3-parietal-occipital-difference fig3-rsc-physr-synchronization fig3-parietal-joyr fig3-parietal-physr fig3-occipital-joyr fig3-occipital-physr fig3-alpha-desync-joyr fig3-no-alpha-desync-physr
```

**Agent**

## A. Outcomes

The claims file has 43 claims. My count is 15 reproduced, 9 partially reproduced, 16 not reproduced and 3 blocked. For EEG claims I judge the main seed (10,000 clusterings, as in the paper) and give the other four seeds where they differ. All EEG outcomes rest on the substituted decomposition, M4 reading (b).

| Claim | Outcome | Reason |
|---|---|---|
| fig1d-physr-smaller-error | reproduced | F(1,18) = 25.9 to 32.5, p < 1e-4 in all 8 readings. physR is lower in 19 of 19 (cell 22). |
| fig1d-eccentricity-effect | reproduced | F about 26, p about 1e-5, largest error at 135° (cell 24). |
| fig1d-interaction | reproduced | p = 0.012 to 0.034 in all readings (cell 26). |
| fig1d-error-by-eccentricity | reproduced | 6/6 means within tolerance, all Wilcoxon p < 1e-5. SDs also match (cell 28). |
| fig1d-joyr-increases | reproduced | Means rise. All three tests pass 0.05/3 in every reading. At 0.05/9, 90 vs 135 fails narrowly (0.0062) with the wrapped absolute 3 SD rule and passes with the signed rule (0.0053) (cell 30). |
| fig1d-physr-135-only | reproduced | Both p < 3e-5 (cell 32). |
| fig1d-physr-45-90-same | reproduced | p = 0.066 to 0.16, mean difference about 1° (cell 32). |
| supp-relative-eccentricity | reproduced | +6.50 and −6.53 (tolerance 0.67), p about 4e-6. This needs the wrapped error; unwrapped gives +7.74 at 45° (cell 35). |
| supp-relative-direction | reproduced | p = 0.0096 to 0.016, clockwise more positive (cell 37). |
| supp-relative-interactions | reproduced | Both p < 0.05 in all wrapped readings. The 3-way effect fails in the two unwrapped signed-rule readings (0.08) (cell 39). |
| supp-relative-joyr-larger | reproduced | Only under reading (b)(i): cw 45 p = 0.0056, acw 135 p = 0.0019, threshold 0.0083. The cells named in the text show nothing (p = 0.24, 0.54) (cell 41). |
| supp-relative-flip-110 | partially_reproduced | 2/4 or 3/4 crossings within 110 ± 11 (cell 43). See B3. |
| supp-reaction-time | reproduced | 0.479 and 1.134 s, F = 71.2 (cell 47). |
| supp-reaction-time-no-direction | reproduced | Direction p = 0.79, interaction p = 0.077. The toolbox-threshold variant gives an interaction (p = 0.007), but its trial counts do not fit the paper (cell 49). |
| supp-velocity-bins | not_reproduced | Durations match (3.80, 3.98 s), but 0/10 edges do in the main reading. The toolbox threshold gives 5/10 with durations of about 1.6 s (cell 51). |
| supp-presence | blocked (data_missing) | No questionnaire data in the archive. |
| supp-sickness-increase | blocked (data_missing) | As above. |
| supp-sickness-same | blocked (data_missing) | As above. |
| fig1e-rsc-cluster | partially_reproduced | 14 participants, centroid 9.3 units away. Ratio 1.43, RV 7.5% and spread 609 are out. Three of four other seeds fail (cell 8). |
| fig1e-parietal-occipital-clusters | not_reproduced | Qualifying clusters are 20.4 and 33.8 units away (limit 17.2). Seeds +2000 and +4000 are partial (cell 10). |
| fig1e-eye-neck-clusters | not_reproduced | Eye is 9.8 away, neck 23.0. All seeds fail (cell 12). |
| fig2-neck-amplitude-velocity | partially_reproduced | The amplitude part holds (5 bands rise), but two joyR bands are graded. Seeds +2000 to +4000 give reproduced (cell 18). |
| supp-rsa-neck | not_reproduced | 6.1 / 0.8 / 23.2% against 39 / 0 / 30%. The order is wrong in every seed (cell 20). |
| fig2-eye-amplitude-velocity | partially_reproduced | Theta amplitude falls (rho −1.00, −0.43). Distance is graded in joyR only (cell 22). |
| supp-rsa-eye | partially_reproduced | 20.5 / 21.8 / 25.7%: right order, two values out (cell 24). |
| fig2-brain-amplitude-falls | reproduced | 6/6 combinations in every seed (cell 26). |
| fig2-joyr-broad-distance | partially_reproduced | Alpha is graded in all three clusters. RSC theta is not, in any seed (cell 28). |
| fig2-physr-narrow-distance | not_reproduced | Top bands are 28–30.5 Hz (RSC) and 4–6.5 Hz (parietal) (cell 30). |
| fig2-occipital-physr-none | not_reproduced | 1.05% of fields against a limit of 0.5%; 0.65 to 6.9% over seeds. A near miss (cell 32). |
| supp-rsa-rsc | partially_reproduced | 2.0 / 10.9 / 22.2%: order right, values out (cell 34). |
| supp-rsa-parietal | not_reproduced | 3.9 / 2.6 / 20.5%, wrong order. The other four seeds are partial (cell 36). |
| supp-rsa-occipital | partially_reproduced | 1.0 / 29.7 / 37.5%, order right (cell 38). |
| fig3-neck-ersp | not_reproduced | No FDR-significant bins in the main seed. Seed +2000 is partial and +3000 reproduced (cell 42). See B1. |
| fig3-eye-ersp | not_reproduced | joyR has no significant bins. physR high beta has none (cell 44). |
| fig3-rsc-difference | not_reproduced | Right sign (−0.99 dB, 8–30 Hz), no significant bins, smallest q 0.037 (cell 46). |
| fig3-parietal-occipital-difference | not_reproduced | Right sign (−1.02, −1.47 dB), no significant bins. Two seeds are partial through occipital (cell 48). |
| fig3-rsc-physr-synchronization | not_reproduced | Positive means, smallest q 0.20 (cell 50). |
| fig3-parietal-joyr | not_reproduced | No significant bins (cell 52). |
| fig3-parietal-physr | not_reproduced | Positive means (+1.25 dB alpha), none significant (cell 54). |
| fig3-occipital-joyr | partially_reproduced | Broad desynchronization (82 / 71 / 41% of bins). The early theta rise is not significant (cell 56). |
| fig3-occipital-physr | not_reproduced | Theta is −0.45 dB mid-rotation, no significant bins (cell 58). |
| fig3-alpha-desync-joyr | not_reproduced | Occipital only. Parietal is −0.05 dB and not significant (cell 60). |
| fig3-no-alpha-desync-physr | reproduced | No negative significant bins in any seed or variant. RSC and parietal means are positive. Occipital (−0.13 dB) is only a non-detection (cell 62). |

**Blocked claims, archive check.** I queried the OpenNeuro API for 1.1.0. It lists 602 files with no questionnaire, phenotype, derivative or `sourcedata` file. No part of the three claims can be tested. It also holds no cleaned EEG, ICA or rejection lists under those names, so M4 reading (a) is unavailable.

## B. Problems

1. **[affects a conclusion]** In the main seed, "parietal" and "neck" are the same cluster (cells 10, 12, 14; `pick`).
   - Both have 37 components, 14 participants, RV 27.1% and centroid 54, −77, 12. Parietal is that cluster after ICLabel removes 23 of 37 components.
   - It lies 20.4 and 23.0 units from the two targets. Cell 13 itself says a cluster beyond 17.2 "is another source", yet `pick` falls back to it, and the notebook never says the two coincide.
   - This touches every main-seed neck and parietal claim. The neck cluster is within 17.2 units only in seeds +2000 and +3000, where fig3-neck-ersp comes out partial and reproduced. Those "not reproduced" outcomes are weak evidence against the paper.

2. **[affects a conclusion]** The testability check ignores FDR (cell 13, `untestable`, `decided`).
   - It treats 8 participants as enough because 2/2^n < 0.01. With Benjamini-Hochberg over the whole plane, the share of bins that must sit at the smallest possible p is that p divided by 0.01.
   - That share is 5% of the plane for 12 or more participants, 9.8% for 11, and 19.5% for 10 (main-seed parietal).
   - In my synthetic test, a very strong effect covering 10% of the plane was never detected with n = 10. With n = 13 to 16, effects covering 1 to 2% were missed.
   - The pre-movement theta window is only 2.7% of the plane, so an isolated early burst cannot pass.
   - The p-value floor itself is fair: EEGLAB's `stat_surrogate_pvals` has the same one. The printed "smallest p the test can reach" is misleading, and the fig3 null results, parietal above all, should be described as low power.

3. **[affects a conclusion]** Decade categories use an unstated bin edge that contradicts the paper's figure (behaviour cell 43, `decades`).
   - Bins are [20,30), [30,40) and so on, so the 25° category is empty and 150° is clipped into 145.
   - Supplement Figure 2 shows data at 25°, which requires 30° to fall there, i.e. (20,30].
   - That change also moves 60, 90 and 120. 120° would move from the 125 to the 115 category, right at the crossing. The count of 2 to 3 of 4 could change either way.

4. **[affects a conclusion]** The occipital cluster used downstream does not meet M4 (cell 14, `pick`). It has 13 participants, below the 14 required. The qualifying one is 33.8 units away. The fallback to at least 10 participants is the author's own rule. It is stated and sensible, but all main-seed occipital results depend on it.

5. **[affects a conclusion]** Clustering is unstable (cells 8 to 14). Outcomes change with the seed for 12 of the 25 EEG claims. The check seeds use 1,000 solutions, not 10,000, so part of the spread may come from that.

6. **[affects a conclusion]** ICLabel cleaning was run under one reading only (`members`). "Brain and other, threshold 0.7" is read as dropping components with an artefact class above 0.7. Keeping only components with brain or other above 0.7 is at least as literal, and would change cluster membership and n.

7. **[does not affect a conclusion]** Cell 13's text is out of date and inconsistent.
   - It says the main-seed occipital cluster keeps 6 participants; the output says 13.
   - It says the selection rule was fixed before results were seen, while describing a check added after a first full run.
   - No claim is marked blocked by that check in this run.

8. **[does not affect a conclusion]** Epoch ranking departs from Supplement Methods III (`cluster_ersp`, `epoch_sets`). The supplement averages each epoch over time per component, then takes the SD and Mahalanobis distance across components. The code averages components first and uses 13 one-second bins for everyone. The code comment and docstring describe something else. It only changes which 10% of epochs go.

9. **[does not affect a conclusion]** The velocity grading rule in the claims file (M6) is very permissive. On pure noise, `grading` marked about 40% of bands as graded in my simulation. "Graded" bands with rho 0.03 to 0.15 (cells 18, 28, 30) carry little evidence. This is a limit of the criterion, not a coding error.

10. **[does not affect a conclusion]** The "joyR times 1.5" explanation of the velocity edges (cell 51) is post hoc. It reaches 10/10, but nothing in the paper supports it. It must stay a conjecture.

11. **[does not affect a conclusion]** Some open points were not run for the EEG claims. The quantile over both conditions (M1) was not run at all. The M5 variants were run on the main seed only. In behaviour the two quantile readings are almost identical.

12. **[does not affect a conclusion]** Smaller undisclosed or loosely worded steps:
    - Clustering ERSPs use every second trial (`eeg_subject`).
    - The dipole RV includes the out-of-head penalty (`fit_dipoles`).
    - Cell 4 calls the interpolated-channel count "near the paper's" at 22.5 ± 14.7 against 17.6 ± 9.5, with sub-18 at 68 channels.

**Checks that passed**
- `rm_anova` matches statsmodels. I did not check its Greenhouse-Geisser branch against a reference.
- `detect`, `infomax`, `kmeans_labels`, `spectrograms` with its warp, `noise_rdm` and `rsa` behave correctly on synthetic data.
- Clustering weights are applied to the right columns.
- All numbers derive from loaded data. There is no train/test split, so no leakage.
- I found no place where the claims file misreads the paper.

## C. What I could not check

- **Flip at 110° with the other bin edge.** Needs the per-category means and medians, or the crossings recomputed with (20,30] bins.
- **Direction of positive yaw.** `heading_error` assumes yaw rises for clockwise rotation, and cell 3 prints only absolute turns. The match to the paper's signed means makes it very likely right. Printing the signed outward turn by direction would settle it.
- **ICA convergence.** `it1`, `it2` and `grad` are logged but not printed. With about 15 samples per squared channel and a median RV of 0.18 to 0.34, this matters.
- **Dipole accuracy.** I did not run `head_model`, `coregister`, `fit_dipoles` or `iclabel`. A simulated-dipole recovery test in the notebook would help, since every cluster claim depends on location.
- **Parietal and neck claims on properly located clusters.** Needs RSA and ERSP outcomes listed only for seeds whose clusters lie within 17.2 units, and component overlap between clusters.
- **ICLabel reading.** Needs participant counts and outcomes under "brain or other above 0.7".
- **Near-threshold ERSP results.** Needs the number of bins at the smallest possible p for each map, or a cluster-based test alongside FDR.

## End of run

27 turns, 4 minutes, $2.58 at API prices, result: success.
