# giancardo-2016 · verifier-1 · run 46496230731

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls -la; ls paper docs 2>/dev/null
```

```
Exit code 2
total 228
drwxr-xr-x 6 runner runner    4096 Nov 30 20:04 .
drwxr-xr-x 8 runner runner    4096 Nov 30 20:04 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Nov 30 19:31 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Nov 30 19:31 .bashrc
drwxr-xr-x 5 runner runner    4096 Nov 30 20:04 .claude
-rw-r--r-- 1 runner runner       0 Nov 30 20:04 .env
-rw-r--r-- 1 runner runner       0 Nov 30 20:04 .env.development
-rw-r--r-- 1 runner runner       0 Nov 30 20:04 .env.development.local
-rw-r--r-- 1 runner runner       0 Nov 30 20:04 .env.local
-rw-r--r-- 1 runner runner       0 Nov 30 20:04 .env.production
-rw-r--r-- 1 runner runner       0 Nov 30 20:04 .env.production.local
-rw-r--r-- 1 runner runner       0 Nov 30 20:04 .env.test
-rw-r--r-- 1 runner runner       0 Nov 30 20:04 .env.test.local
drwx------ 2 runner runner    4096 Nov 30 20:04 .git
crw-rw-rw- 1 nobody nogroup   1, 3 Nov 30 19:31 .gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Nov 30 19:31 .github
-rw-r--r-- 1 runner runner       0 Nov 30 20:04 .gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Nov 30 19:31 .idea
[... 22 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "giancardo-2016.yaml"
}
```

```
1	# Claims for Giancardo, Sanchez-Ferro, Arroyo-Gallego et al. (2016), Sci. Rep. 6, 34468, on
2	# PhysioNet nqmitcsxpd (neuroQWERTY MIT-CSXPD).
3	# Written by an agent (model claude-opus-5-5, Claude Code, runner GitHub Actions), 2026-11-30,
4	# protocol pilot-20 (docs/protocol.md, Reader).
5	#
6	# Text read: the version of record as served by Europe PMC (PMC5050498, open access JATS,
7	# flattened to paper/10.1038-srep34468.txt), with main text, Results, Discussion, Experimental
8	# Procedures, Methods, figure legends and Tables 1 to 4. The Supplementary Information
9	# (Figs S.1 to S.5, cited for the logistic regression models and the window-level ROC) is not in
10	# the text, which holds its title only, and no PDF was available. The results the supplement is
11	# cited for are stated, with their covariates, in the main text, so the claims are written from
12	# it; the details the supplement would hold (the fitted logistic models) are named as open. The
13	# display equations of the Methods (the window, the feature vector, the regression model) were
14	# lost in extraction; their symbols are missing from the sentences around them, and what the
15	# surrounding text fixes is used.
16	#
17	# Code: the paper links no analysis code. It names https://www.neuroqwerty.com for the Windows
18	# and Macintosh versions of the key-logging software only. The archive lists Python and
19	# notebook files among the dataset's contents; they were not read (readers do not open the
20	# dataset's files).
[... 629 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "nqwerty.py"
}
```

```
1	"""Loading and nQi computation for PhysioNet nqmitcsxpd 1.0.0 (neuroQWERTY MIT-CSXPD).
2	
3	Giancardo et al. (2016), Sci. Rep. 6, 34468, doi:10.1038/srep34468.
4	
5	Sources of each parameter:
6	
7	- Files are read from https://physionet.org/files/nqmitcsxpd/1.0.0/ and checked against the
8	  version's SHA256SUMS.txt, whose own SHA-256 is the one in the registry's target list.
9	- Keystroke CSV columns (key, hold time, release time, press time) and the cleaning in
10	  `sanity_mask` follow nqDataLoader.py, the loader deposited with the dataset by the paper's
11	  authors (`dataTimeStart = data['f3']`, `dataTimeEnd = data['f2']`, and `sanityCheck`: drop
12	  press or release <= 0, hold time < 0 or >= 5 s, and presses earlier than a preceding press).
13	  The paper does not describe cleaning; this is the authors' deposited code.
14	- Kept keys: Methods, Signal Representation, "We consider only the keys for which we expect a
15	  short hold time, i.e. alphanumeric characters, symbols and space bar." The list of key names
16	  counted as symbols (`SYMBOL_KEYS`) is our reading of that sentence for the key names in the
17	  files (Spanish keyboard: ntilde, ccedilla and the dead accent keys are counted as characters).
18	  The loader's own filter (drop mouse, Shift/Alt/Control and BackSpace) is `LOADER_FILTER`, a
19	  variant.
20	- Windows of 90 s, at least N_w/3 = 30 key presses, 7 features (outlier fraction beyond 1.5 IQR,
[... 343 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 -c "
import json
nb=json.load(open('reproduce_giancardo_2016.ipynb'))
for i,c in enumerate(nb['cells']):
    print('='*20,i,c['cell_type'])
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: print('--OUT--');print(''.join(o['text'])[:6000])
        elif 'data' in o:
            d=o['data']
            if 'text/plain' in d: print('--OUT--');print(''.join(d['text/plain'])[:6000])
        elif o.get('output_type')=='error': print('ERR',o['ename'],o['evalue'])
"
```

```
<persisted-output>
Output too large (75KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/c9184913-7686-4d78-8c4c-628e6457300f/tool-results/b2wye1wxn.txt

Preview (first 2KB):
==================== 0 markdown
# Giancardo et al. (2016) on PhysioNet nqmitcsxpd 1.0.0

Tests the claims of Giancardo, Sanchez-Ferro, Arroyo-Gallego et al. (2016), "Computer keyboard
interaction as an indicator of early Parkinson's disease", Sci. Rep. 6, 34468
(doi:10.1038/srep34468), as written in `claims/giancardo-2016.yaml`, on the neuroQWERTY MIT-CSXPD
dataset, PhysioNet `nqmitcsxpd`, version 1.0.0 (DOI 10.13026/c2859q).

Version. 1.0.0 is the only published version of the project, published on 2016-12-20; the paper
names no version. The SHA-256 of every file read is printed by the first code cell, checked against
the version's `SHA256SUMS.txt`. The keystroke files are read from `neuroQWERTY.zip`, whose members
have the SHA-256 that `SHA256SUMS.txt` lists for the files at the same paths.

Text. The claims file was written from the version of record as served by Europe PMC
(PMC5050498), without the Supplementary Information. Method details the claims file does not give
are taken from the paper's Methods and from `nqDataLoader.py`, the loader the authors deposited with
[... 20 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/c9184913-7686-4d78-8c4c-628e6457300f/tool-results/b2wye1wxn.txt"
}
```

```
1	==================== 0 markdown
2	# Giancardo et al. (2016) on PhysioNet nqmitcsxpd 1.0.0
3	
4	Tests the claims of Giancardo, Sanchez-Ferro, Arroyo-Gallego et al. (2016), "Computer keyboard
5	interaction as an indicator of early Parkinson's disease", Sci. Rep. 6, 34468
6	(doi:10.1038/srep34468), as written in `claims/giancardo-2016.yaml`, on the neuroQWERTY MIT-CSXPD
7	dataset, PhysioNet `nqmitcsxpd`, version 1.0.0 (DOI 10.13026/c2859q).
8	
9	Version. 1.0.0 is the only published version of the project, published on 2016-12-20; the paper
10	names no version. The SHA-256 of every file read is printed by the first code cell, checked against
11	the version's `SHA256SUMS.txt`. The keystroke files are read from `neuroQWERTY.zip`, whose members
12	have the SHA-256 that `SHA256SUMS.txt` lists for the files at the same paths.
13	
14	Text. The claims file was written from the version of record as served by Europe PMC
15	(PMC5050498), without the Supplementary Information. Method details the claims file does not give
16	are taken from the paper's Methods and from `nqDataLoader.py`, the loader the authors deposited with
17	the dataset (cited in `nqwerty.py`). The paper links no analysis code.
18	
19	| Claim | Tested | Outcome |
20	|---|---|---|
[... 555 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/c9184913-7686-4d78-8c4c-628e6457300f/tool-results/b2wye1wxn.txt",
 "offset": 576,
 "limit": 520
}
```

```
576	13     mean      all  raw       z    pooled   all   0.0118  -0.417 0.000184 0.736      0.756       0.729       0.743          0.754      0.18    0.0973
577	14     mean      all  raw       z  sessions  kept   0.0314  -0.409  0.00019 0.735      0.756       0.728       0.744          0.754     0.178    0.0969
578	15     mean      all  raw       z  sessions   all    0.013  -0.417 0.000172 0.737      0.756       0.729       0.743          0.755     0.187    0.0937
579	16     mean      all  std  max108    pooled  kept    0.125  0.0783 3.85e-06 0.791      0.876       0.758       0.788          0.773     0.323    0.0123
580	17     mean      all  std  max108    pooled   all    0.124  0.0775 3.69e-06 0.792      0.876       0.757       0.786          0.766     0.297     0.013
581	18     mean      all  std  max108  sessions  kept    0.125  0.0783 3.25e-06 0.793      0.885       0.758       0.788          0.774      0.34     0.011
582	19     mean      all  std  max108  sessions   all    0.124  0.0775 3.12e-06 0.794      0.889       0.757       0.786          0.767     0.312    0.0118
583	20     mean      all  std  max132    pooled  kept    0.104  0.0687 7.22e-06 0.783      0.885        0.74       0.781          0.725     0.272    0.0177
584	21     mean      all  std  max132    pooled   all    0.103  0.0683 6.64e-06 0.784      0.889       0.742       0.778          0.725     0.255    0.0174
585	22     mean      all  std  max132  sessions  kept    0.104  0.0687 6.64e-06 0.784      0.889        0.74       0.781          0.726     0.278    0.0169
586	23     mean      all  std  max132  sessions   all    0.103  0.0683 5.63e-06 0.786      0.906       0.742       0.778          0.726     0.266    0.0154
587	24     mean      all  std  minmax    pooled  kept    0.335   0.176 7.52e-06 0.782      0.859       0.757       0.785          0.816     0.343    0.0136
588	25     mean      all  std  minmax    pooled   all    0.331   0.173  5.4e-06 0.787      0.863        0.76       0.785        
[... 502 more lines not kept]
```

**Agent**

Notebook and claims read. Next I'll check the helper statistics on synthetic data, the paper text on a few points, and the archive's file list.

**Agent calls Bash**

```bash
cd  python3 -c "
import numpy as np, nqwerty as nq
from sklearn.metrics import roc_auc_score
rng=np.random.default_rng(0)
pos=rng.normal(1,1,40); neg=rng.normal(0,1,45)
y=np.r_[np.ones(40),np.zeros(45)]
print(nq.roc_auc(pos,neg), roc_auc_score(y,np.r_[pos,neg]))
a,S=nq.delong([pos],[neg]); 
bs=[nq.roc_auc(rng.choice(pos,40),rng.choice(neg,45)) for _ in range(4000)]
print('delong se',np.sqrt(S[0,0]),'boot se',np.std(bs))
pos2=pos+rng.normal(0,1,40); neg2=neg+rng.normal(0,1,45)
print(nq.delong_test(pos,neg,pos2,neg2))
# identical scores
print(nq.youden_cutoff(np.array([1,2,3.]),np.array([0,0.5,1.5]),1,1))
print(nq.youden_cutoff(np.array([1,2,3.]),np.array([0,0.5,1.5]),2,1))
print(nq.youden_cutoff(np.array([1,2,3.]),np.array([0,0.5,1.5]),1,2))
import pandas as pd
# window features synthetic
t=np.arange(0,300,1.0); ht=np.full(len(t),0.1); 
df=pd.DataFrame(dict(key=['a']*len(t),ht=ht,release=t+0.1+1,press=t+1))
X,i=nq.window_features(df,df); print(X[:2],i)
df2=df.copy(); df2['release']=df2.press+1.5; df2['ht']=1.5
X,i=nq.window_features(df2,df2,vde='mean'); print(X[0])
"
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    import numpy as np, nqwerty as nq
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
cd  ls -d .venv venv 2>/dev/null; which -a python python3; ls ~/.local/bin 2>/dev/null | head; uv --version 2>&1 | head -1
```

```
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
/opt/hostedtoolcache/Python/3.13.18/x64/python
/usr/bin/python
/bin/python
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3
/usr/bin/python3
/bin/python3
uv 0.13.10 (x86_64-unknown-linux-gnu)
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q v && uv pip install -q -p v numpy pandas scipy scikit-learn fsspec 2>&1 | tail -2; ls v/bin/python
```

```
v/bin/python
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd  $TMPDIR/v/bin/python -c "
import numpy as np, nqwerty as nq
from sklearn.metrics import roc_auc_score
rng=np.random.default_rng(0)
pos=rng.normal(1,1,40); neg=rng.normal(0,1,45)
y=np.r_[np.ones(40),np.zeros(45)]
print(nq.roc_auc(pos,neg), roc_auc_score(y,np.r_[pos,neg]))
a,S=nq.delong([pos],[neg]); 
bs=[nq.roc_auc(rng.choice(pos,40),rng.choice(neg,45)) for _ in range(4000)]
print('delong se',np.sqrt(S[0,0]),'boot se',np.std(bs))
pos2=pos+rng.normal(0,1,40); neg2=neg+rng.normal(0,1,45)
print(nq.delong_test(pos,neg,pos2,neg2))
print(nq.youden_cutoff(np.array([1,2,3.]),np.array([0,0.5,1.5]),1,1))
print(nq.youden_cutoff(np.array([1,2,3.]),np.array([0,0.5,1.5]),2,1))
print(nq.youden_cutoff(np.array([1,2,3.]),np.array([0,0.5,1.5]),1,2))
import pandas as pd
t=np.arange(0,300,1.0)
df=pd.DataFrame(dict(key=['a']*len(t),ht=0.1,release=t+1.1,press=t+1.0))
X,i=nq.window_features(df,df); print(X[:2],i)
df2=df.copy(); df2['release']=df2.press+1.5; df2['ht']=1.5
print(nq.window_features(df2,df2,vde='mean')[0][0])
print(nq.window_features(df2,df2,hist='inrange')[0][0])
"
```

```
0.6977777777777778 0.6977777777777777
delong se 0.05752975699782241 boot se 0.05650896492827187
(np.float64(0.6977777777777778), np.float64(0.6205555555555555), 1.81446111883312, 0.06960676350519879)
{'cutoff': 0.75, 'J': 0.6666666666666665, 'sens': 1.0, 'spec': 0.6666666666666666, 'acc': 0.8333333333333334, 'TP': 3, 'FN': 0, 'TN': 2, 'FP': 1}
{'cutoff': 0.75, 'J': 0.33333333333333326, 'sens': 1.0, 'spec': 0.6666666666666666, 'acc': 0.8333333333333334, 'TP': 3, 'FN': 0, 'TN': 2, 'FP': 1}
{'cutoff': 1.75, 'J': 1.6666666666666665, 'sens': 0.6666666666666666, 'spec': 1.0, 'acc': 0.8333333333333334, 'TP': 2, 'FN': 1, 'TN': 3, 'FP': 0}
[[0. 0. 1. 0. 0. 0. 0.]
 [0. 0. 1. 0. 0. 0. 0.]] [0 1 2 3]
[0.  0.  0.  0.  0.  0.  0.5]
[0.  0.  0.  0.  0.  0.  0.5]
```

**Agent calls Bash**

```bash
cd  grep -n -i -E "window|108|youden|alternating finger|Table 2|best performance|85 subjects|impute|missing" paper/10.1038-srep34468.txt | cut -c1-400 | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 449,460p paper/10.1038-srep34468.txt | cut -c1-1500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -s -m 60 https://physionet.org/api/v1/project/published/nqmitcsxpd/ | head -c 300; echo; curl -s -m 60 "https://physionet.org/api/v1/project/published/nqmitcsxpd/1.0.0/" | python3 -c "import json,sys;d=json.load(sys.stdin);print(d.keys());[print(k,':',str(d[k])[:3000]) for k in ('abstract','background','methods','content_description','usage_notes') if k in d]"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -s -m 60 "https://physionet.org/api/v1/project/published/nqmitcsxpd/1.0.0/files/" | head -c 1500; echo; curl -s -m 60 https://physionet.org/content/nqmitcsxpd/1.0.0/ | python3 -c "import sys,re,html;t=sys.stdin.read();t=re.sub(r'<script.*?</script>|<style.*?</style>','',t,flags=re.S);t=html.unescape(re.sub(r'<[^>]+>',' ',t));t=re.sub(r'\s+',' ',t);i=t.find('Data Description');print(t[i:i+3500] if i>=0 else t[:3000])"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -s -m 60 https://physionet.org/content/nqmitcsxpd/1.0.0/ | python3 -c "import sys,re,html;t=sys.stdin.read();t=re.sub(r'<script.*?</script>|<style.*?</style>','',t,flags=re.S);t=html.unescape(re.sub(r'<[^>]+>',' ',t));t=re.sub(r'\s+',' ',t);i=t.find('Folder Navigation');j=t.find('Files');print(t[j-200:j+2500])"; curl -s -m 60 https://physionet.org/files/nqmitcsxpd/1.0.0/SHA256SUMS.txt | grep -v "/data_"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -s -m 60 https://physionet.org/api/v1/project/published/nqmitcsxpd/ | python3 -c "import json,sys;[print(x['version'],x['publish_datetime'],x['doi']) for x in json.load(sys.stdin)]"; curl -s -m 60 https://physionet.org/api/v1/project/published/ | python3 -c "import json,sys;d=json.load(sys.stdin);print([ (x['slug'],x['version']) for x in d if 'qwerty' in x['title'].lower() or 'parkinson' in x['title'].lower() or 'tappy' in x['slug']])"
```

Result: the fetched text is not kept.

**Agent**

**A. Outcomes**

| Claim | My outcome | Reason |
|---|---|---|
| fig2a-nqi-pd-vs-controls | blocked (data_missing) | Sex, age and education are in neither GT table (cell 9). PhysioNet's file list (SHA256SUMS) and project page list only the two GT csvs, the zip, nqDataLoader.py and readme.ipynb, so I confirmed this on the archive. A partial test is possible: medians are PD > control in 288/288 combinations, and a typing-speed-only model gives p = 3.6e-4 (cell 59). |
| table1-nqi-means | partially_reproduced | Mann-Whitney p < 0.001 in 288/288 combinations. No combination puts both means in tolerance: the control mean is never within 0.060 ± 0.006 (best is 0.067, with max132) (cell 32). |
| table1-nqi-covariates-not-significant | blocked (data_missing) | Three of the four covariates are not in the archive. Typing speed is, and its p in the nQi + typing speed model could have been printed, but cell 59 prints only the nQi term. |
| fig2b-denovo-vs-controls | blocked (data_missing) | Same reason as fig2a. Typing-speed-only variant: p = 0.003 (all controls) and 0.008 (De-novo controls), de-novo PD higher. |
| fig2b-early-pd-vs-controls | blocked (data_missing) | Same reason. Variant: p = 0.0017 (all controls) and 0.016 (Early-PD controls). |
| fig3-nqi-auc | reproduced | AUC is 0.735 to 0.802 across all 288 combinations and 5 seeds, all within 0.81 ± 0.08. CI of the first combination: DeLong 0.678 to 0.875 (cell 34). The claim's "best of the three measures" fails: alternating finger tapping (AFT) has AUC 0.833 against nQi in 0/288 combinations, and the deposited nqScore (0.807) loses too. The criterion does not test this part (see B1). |
| table4-early-pd-auc | reproduced | 198/288 combinations reach ≥ 0.828 (range 0.756 to 0.915), stable across seeds (cell 36). The plain reading (raw features, /108) gives 0.816, just outside. |
| table4-denovo-auc | reproduced | 288/288 within 0.77 ± 0.077 (0.728 to 0.771) (cell 38). |
| window-level-auc | reproduced | 132/144 within 0.79 ± 0.03. First combination: 0.783, CI 0.756 to 0.810, 1083 windows (cell 40). |
| fig3-aft-auc | partially_reproduced | AUC 0.833 on 37 PD and 39 controls, inside the 0.095 tolerance by 0.012 but above the paper's whole CI (0.64 to 0.83). The adjusted p cannot be computed (no demographics). The notebook calls the claim blocked, but its AUC half was tested. |
| fig3-skt-auc | reproduced | AUC 0.609 against 0.61 ± 0.10 (cell 20). The adjusted p cannot be computed, and the criterion does not require it. |
| fig3-nqi-vs-aft-delong | not_reproduced | nQi's AUC is lower than AFT's in all 288 combinations (z −1.35 to −0.71, p 0.18 to 0.48). Deposited nqScore: z = −0.66 (cell 51). The notebook marks this blocked through its dependency, but the test ran and needs no covariates. |
| fig3-nqi-vs-skt-delong | partially_reproduced | p is never below 0.001 (range 0.0089 to 0.099). 252/288 combinations have p < 0.05 with nQi higher. Deposited nqScore: p = 0.0059 (cell 49). |
| fig3-aft-vs-skt-delong | reproduced | AFT 0.833 vs single key tapping 0.605, DeLong p = 0.0020 (paper 0.008), which meets the criterion (cell 24). The notebook's "blocked" label is not justified. |
| table1-aft-means | reproduced | PD 95.37, controls 128.99, p = 6e-7 (cell 16). |
| table1-skt-means | reproduced | PD 162.88, controls 170.85, p = 0.085, so the difference is not significant, as claimed (cell 18). |
| table1-updrs-means | reproduced | Means 20.61 and 1.92, p = 1.9e-15, AUC 1.0 (cell 14). |
| table2-equal-cost-cutoff | reproduced | 64/288 combinations put all four values in tolerance, under every seed (45 to 66). Deposited nqScore gives exactly 0.078, 30/12/36/7 (cell 43). |
| table2-fn-cost-double-cutoff | reproduced | 29/288 combinations (20 to 36 across seeds). Deposited score matches the paper exactly (cell 45). |
| table2-fp-cost-double-cutoff | reproduced | 48/288 combinations (42 to 53 across seeds). Deposited score matches exactly (cell 47). |
| table3-combined-matched | blocked (data_missing) | Sex, age, education and disease duration are absent; I confirmed this on the archive. The testable part (typing speed) is within tolerance with Mann-Whitney p = 0.28 to 0.35 (cell 55). |
| table3-denovo-matched | blocked (data_missing) | As above. Typing speed is within tolerance, p = 0.48 to 0.54 (cell 56). |
| table3-early-pd-matched | blocked (data_missing) | As above. Typing speed is within tolerance, p = 0.33 to 0.48 (cell 57). |
| typing-duration | reproduced | 14.10 min (SD 2.91) per test, 14.33 per subject (cell 53). |

That is 24 claims: 13 reproduced, 3 partially reproduced, 1 not reproduced, 7 blocked.

**B. Problems**

1. [affects a conclusion] Claims file, fig3-nqi-auc. The statement includes "the best of the three motor measures", but the criterion tests only the AUC. The notebook's own output (cell 34) shows nQi below AFT in 0/288 combinations. I mark the claim reproduced because the criterion says so, but the comparative half fails, so this is a misreading of the paper by the claims file.
2. [affects a conclusion] Cells 22, 24 and 50 to 51. fig3-aft-auc, fig3-aft-vs-skt-delong and fig3-nqi-vs-aft-delong are labelled "run, blocked". Only the adjusted p of fig3-aft-auc needs missing data. Both DeLong tests ran on the deposited scores and their criteria are decidable: one reproduced, one not reproduced.
3. [affects a conclusion] fig3-aft-auc, cell 22. The AUC of 0.833 sits at the edge of tolerance and outside the paper's CI. The deposited AFT scores give a higher AUC than the paper reports, and even the variant that keeps all 85 subjects with mean imputation gives 0.811. This difference also drives problem 1 and the not_reproduced outcome of fig3-nqi-vs-aft-delong. The notebook reports the numbers but does not flag the discrepancy.
4. [does not affect a conclusion] Recomputed nQi is not the paper's nQi. Its Spearman correlation with the deposited nqScore is 0.68 to 0.85, and its spread is narrower (PD SD 0.049 against the paper's 0.085) (cells 28 and 32). The deposited nqScore reproduces Table 1 and Table 2 exactly, so the gap comes from unrecovered method details, not from the data. table1-nqi-means and the nQi DeLong tests are judged on the recomputed scores, as the claims file directs.
5. [does not affect a conclusion] `window_features`. v_de is computed between consecutive kept keys, so a pair separated by a dropped key such as Shift is treated as consecutive. Using the loader's key filter as a variant changed the AUC by less than 0.001 (cell 30).
6. [does not affect a conclusion] Outcomes are chosen as "any of 288 combinations" (or 144) and, for Table 2, also over two Youden readings. The criteria allow this, but the many comparisons make a near match likely. For example, the first matching 1/1 combination falls outside tolerance under 2 of the 5 seeds, although other combinations match under every seed. The two Youden readings give identical results throughout, since 43/42 ≈ 1.
7. [does not affect a conclusion] Data finding in cells 3 and 7: in 8 of 31 Early-PD subjects the two typing files are 5 to 50 days apart, against the Methods' 7 to 30.

On helpers: I tested `roc_auc`, `delong` (SE against a bootstrap), `delong_test`, `youden_cutoff` (cost direction) and `window_features` (histogram bins, v_de, the 30-press threshold) on synthetic inputs, and all behaved correctly. Training and test cohorts are disjoint, and feature and target scaling use only the training cohort, so there is no leakage. The paper states no chance level other than an AUC of 0.5.

**C. What I could not check, and the output that would have let me**

- table1-nqi-covariates-not-significant: the typing-speed coefficient and p from the nQi + typing speed model in cell 59 (the one covariate the archive holds).
- fig3-nqi-auc and fig3-aft-auc: DeLong and bootstrap CIs across all combinations, not only the first one.
- The AFT discrepancy (problem 3): AFT AUC under other handling of the 9 missing subjects, and per-cohort AFT means against Table 1's cohort values, if the paper's supplement gives them.
- Table 2: which O4 reading the matching combinations come from, as a count by reading for each row. Cells 43 to 47 print only the counts for the /108 target.
- The cell 27 output is cut off in the saved notebook beyond row 37. I relied on the summaries in cells 28 to 51.

## End of run

17 turns, 3 minutes, $1.26 at API prices, result: success.
