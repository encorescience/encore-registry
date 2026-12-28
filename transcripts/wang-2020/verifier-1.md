# wang-2020 · verifier-1 · run 51844578507

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -size +0 | grep -v '^./\.' | head -100 | xargs ls -la; cat docs/protocol.md 2>/dev/null | head -400
```

```
-rw-r--r-- 1 runner runner  40069 Dec 25 21:01 ./flexcat.py
-rw-r--r-- 1 runner runner 139497 Dec 25 21:09 ./paper/10.7554-elife.54474.txt
-rw-r--r-- 1 runner runner 218282 Dec 25 21:01 ./reproduce_wang_2020.ipynb
-rw-r--r-- 1 runner runner  73268 Dec 25 21:01 ./wang-2020.yaml
```

**Agent calls Bash**

```bash
cat wang-2020.yaml
```

```
<persisted-output>
Output too large (71.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/84b02129-ca03-44f5-8c0e-9e9809f6c890/tool-results/bs82x2eao.txt

Preview (first 2KB):
# Claims for Wang, Liu & Yao (2020), "Control of adaptive action selection by secondary motor
# cortex during flexible visual categorization", eLife, doi:10.7554/elife.54474, on
# DRYAD:1c59zw3rs.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-25, protocol pilot-20 as stated in docs/protocol.md, reader role.
#
# Text read: the version of record in PubMed Central (PMC7343391, JATS XML flattened), with
# Results, Methods, and the legends of all figures and figure supplements. No PDF was supplied,
# so no figure was seen. The source data files (Figure 1 source data 1 to Figure 6 source data
# 1), which hold the "complete statistics", are named in the text but not supplied. Claims rest
# on the text and legends; a p-value printed only there or as an asterisk whose comparison the
# text does not name is not recorded.
#
# Code: the paper links none. It names psignifit (Wichmann and Hill 2001), Matlab 2017b fmincon
# with the sqp option, fitcsvm, and GraphPad Prism. Every method below is from the text.
#
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cat flexcat.py
```

```
<persisted-output>
Output too large (39.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/84b02129-ca03-44f5-8c0e-9e9809f6c890/tool-results/b0w7qd3fa.txt

Preview (first 2KB):
"""Data access and measures for DRYAD:1c59zw3rs (Wang, Liu & Yao 2020, eLife 9:e54474).

Every parameter comes from the claims file (claims/wang-2020.yaml, shared methods S1 to S10, which
cite the paper), from the passage of the paper named beside it, or is marked here as an
ASSUMPTION (with the reason) or a STANDARD CHOICE (a detail that cannot change a result, or that
the paper leaves to its software).

Contents: loading (the zip is read in place), periods, reversal and psychometric fits, the
dynamic-DC and RL models with their cross-validated fits, simulation, ROC preferences, the linear
SVM decoder, and repeated-measures ANOVA.
"""
import io
import re
import zipfile
import zlib
from concurrent.futures import ThreadPoolExecutor
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/o; python3 -I - <<'E'
import json,os
nb=json.load(open('reproduce_wang_2020.ipynb'))
o=open(os.environ['TMPDIR']+'/o/nb.txt','w')
for i,c in enumerate(nb['cells']):
    o.write(f"\n=== [{i}] {c['cell_type']}\n"+''.join(c['source'])+'\n')
    for x in c.get('outputs',[]):
        t=''.join(x.get('text',[])) or ''.join(x.get('data',{}).get('text/plain',[]))or str(x.get('evalue',''))
        o.write('--- out '+str(list(x.get('data',{}).keys()))+'\n'+t+'\n')
o.close()
E
wc $TMPDIR/o/nb.txt; echo $TMPDIR; wc wang-2020.yaml flexcat.py
```

```
2162  23036 150288 /tmp/claude-1001/o/nb.txt
/tmp/claude-1001
  1128  11468  73268 wang-2020.yaml
   856   6046  40069 flexcat.py
  1984  17514 113337 total
```

**Agent calls Read**

```json
{
 "file_path": "wang-2020.yaml",
 "allow_large": true
}
```

```
1	# Claims for Wang, Liu & Yao (2020), "Control of adaptive action selection by secondary motor
2	# cortex during flexible visual categorization", eLife, doi:10.7554/elife.54474, on
3	# DRYAD:1c59zw3rs.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2026-12-25, protocol pilot-20 as stated in docs/protocol.md, reader role.
6	#
7	# Text read: the version of record in PubMed Central (PMC7343391, JATS XML flattened), with
8	# Results, Methods, and the legends of all figures and figure supplements. No PDF was supplied,
9	# so no figure was seen. The source data files (Figure 1 source data 1 to Figure 6 source data
10	# 1), which hold the "complete statistics", are named in the text but not supplied. Claims rest
11	# on the text and legends; a p-value printed only there or as an asterisk whose comparison the
12	# text does not name is not recorded.
13	#
14	# Code: the paper links none. It names psignifit (Wichmann and Hill 2001), Matlab 2017b fmincon
15	# with the sqp option, fitcsvm, and GraphPad Prism. Every method below is from the text.
16	#
17	# The archive's description (title, abstract, usage notes; no file opened) lists two parts.
18	# "Behavior": one file per session, with outcome, block type and stimulus per trial, and response
19	# latency per trial. "Recording": one file per mouse, tracked units after duplicate screening,
20	# spikes aligned to the Go signal, with the trial information of each unit.
[... 1109 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "flexcat.py",
 "allow_large": true
}
```

```
1	"""Data access and measures for DRYAD:1c59zw3rs (Wang, Liu & Yao 2020, eLife 9:e54474).
2	
3	Every parameter comes from the claims file (claims/wang-2020.yaml, shared methods S1 to S10, which
4	cite the paper), from the passage of the paper named beside it, or is marked here as an
5	ASSUMPTION (with the reason) or a STANDARD CHOICE (a detail that cannot change a result, or that
6	the paper leaves to its software).
7	
8	Contents: loading (the zip is read in place), periods, reversal and psychometric fits, the
9	dynamic-DC and RL models with their cross-validated fits, simulation, ROC preferences, the linear
10	SVM decoder, and repeated-measures ANOVA.
11	"""
12	import io
13	import re
14	import zipfile
15	import zlib
16	from concurrent.futures import ThreadPoolExecutor
17	from pathlib import Path
18	
19	import numba as nb
20	import numpy as np
[... 837 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/o/nb.txt",
 "allow_large": true
}
```

```
1	
2	=== [0] markdown
3	# Wang, Liu & Yao (2020) on DRYAD:1c59zw3rs
4	
5	**Paper.** Wang TY, Liu J, Yao H. Control of adaptive action selection by secondary motor cortex during flexible visual categorization. eLife 9:e54474, [doi:10.7554/elife.54474](https://doi.org/10.7554/elife.54474).
6	
7	**Dataset.** DRYAD:1c59zw3rs, [doi:10.5061/dryad.1c59zw3rs](https://doi.org/10.5061/dryad.1c59zw3rs), version id 74099. The paper cites the DOI without a version, and 74099 is the only published version the archive lists. The one file, `Shared_data.zip`, is read in place where the registry stages it, and its SHA-256 is compared below with the archive's.
8	
9	**Claims.** From `claims/wang-2020.yaml`, written from the version of record in PubMed Central (PMC7343391, main text, Methods and legends). The shared methods S1 to S10 named below are in that file's opening comment.
10	
11	**Seeds.** Each claim's generator is seeded with the crc32 of its id, and results that depend on random draws are repeated under that seed plus 1000, 2000, 3000 and 4000. The first decides the outcome. Model fits and decodings used by several claims are made once per seed, seeded from the first claim that uses them.
12	
13	| Claim | Finding | Here |
14	|---|---|---|
15	| `fig1e-trials-per-block` | Trials per block, 61.9 | tested |
16	| `fig1f-switches-per-session` | Switches per session, 6.91 | tested |
17	| `fig1g-both-stimuli-influenced` | The boundary switch influences both stimulus types | tested |
18	| `fig1h-decision-boundary-shifts` | The subjective boundary is lower in low-boundary blocks | tested |
19	| `fig1j-trials-to-reverse` | Trials to reverse choice, 6.41 | tested |
20	| `fig2bc-gamma1-positive` | gamma1 above zero in both periods | tested |
[... 2143 more lines not kept]
```

**Agent calls Bash**

```bash
wc paper/*; awk 'length>0' paper/10.7554-elife.54474.txt | grep -n -i "methods\|^Results\|^Discussion\|^References" | cut -c1-150 | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 8,200p paper/10.7554-elife.54474.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 204,285p paper/10.7554-elife.54474.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls docs docs/archives 2>&1; for u in "https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.1c59zw3rs" "https://datadryad.org/api/v2/versions/74099/files"; do curl -sS -m 60 "$u" | head -c 9000; echo; done; python3 -c "import numba,scipy,numpy;print(numba.__version__,scipy.__version__)"; python3 -c "import sklearn"
```

```
Exit code 1
ls: cannot access 'docs': No such file or directory
ls: cannot access 'docs/archives': No such file or directory
{"_links":{"self":{"href":"/api/v2/datasets/doi%3A10.5061%2Fdryad.1c59zw3rs"},"stash:versions":{"href":"/api/v2/datasets/doi%3A10.5061%2Fdryad.1c59zw3rs/versions"},"stash:version":{"href":"/api/v2/versions/74099"},"stash:download":{"href":"/api/v2/datasets/doi%3A10.5061%2Fdryad.1c59zw3rs/download"},"curies":[{"name":"stash","href":"https://github.com/datadryad/dryad-app/blob/main/documentation/apis/link_relations.md#{rel}","templated":"true"}]},"identifier":"doi:10.5061/dryad.1c59zw3rs","id":39908,"storageSize":51492734,"relatedPublicationISSN":"2050-084X","title":"Data from: Control of adaptive action selection by secondary motor cortex during flexible visual categorization","authors":[{"firstName":"Tian-Yi","lastName":"Wang","email":"[removed: an e-mail address]","affiliation":"Chinese Academy of Sciences","affiliationROR":"https://ror.org/034t30j35","affiliations":[{"organization":"Chinese Academy of Sciences","identifier":"https://ror.org/034t30j35"}]},{"firstName":"Jing","lastName":"Liu","email":"[removed: an e-mail address]","affiliation":"Chinese Academy of Sciences","affiliationROR":"https://ror.org/034t30j35","affiliations":[{"organization":"Chinese Academy of Sciences","identifier":"https://ror.org/034t30j35"}]},{"firstName":"Haishan","lastName":"Yao","email":"[removed: an e-mail address]","affiliation":"Chinese Academy of Sciences","affiliationROR":"https://ror.org/034t30j35","affiliations":[{"organization":"Chinese Academy of Sciences","identifier":"https://ror.org/034t30j35"}],"orcid":"0000-0003-4974-9197"}],"abstract":"\u003cp\u003eAdaptive action selection during stimulus categorization is an important feature of flexible behavior. To examine neural mechanism underlying this process, we trained mice to categorize the spatial frequencies of visual stimuli according to a boundary that changed between blocks of trials in a session. Using a model with a dynamic deci
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
P=paper/10.7554-elife.54474.txt; awk 'length>0' $P | awk '!s[$0]++' | sed -n '/^## Materials and methods/,$p' | head -c 30000 | head -c 24000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
P=paper/10.7554-elife.54474.txt; awk 'length>0' $P | awk '!s[$0]++' > $TMPDIR/p.txt; grep -n "^## Results" $TMPDIR/p.txt; sed -n '/^## Results/,/^## Information about/p' $TMPDIR/p.txt | grep -v "^( A\|^Figure.*supplement\|source data" | head -c 24000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '/^For each M2 neuron/,/^## Discussion/p;/ROC preference/p' $TMPDIR/p.txt | head -c 100; grep -n "sliding window of 50\|diminished\|support vector\|hemisphere" $TMPDIR/p.txt | cut -c1-3500 | head -c 22000; python3 --version; pip --version; pip download numba 2>&1 | tail -1
```

```
As M2 inactivation-induced impairment in performance for the reversing stimulus during the switching146:Correlation between choice preference and previous-stimulus preference for M2 neurons. ( A ) Spike raters of an example M2 neuron in 20 reversing-stimulus trials, grouped by left or right choice. The two vertical dashed lines indicate the time of stimulus onset and ‘Go’ signal onset, respectively. ( B ) Spike raters of another example M2 neuron in 20 reversing-stimulus trials, grouped by previous stimulus (previous low or previous high SF). ( C ) PSTHs of the M2 neuron in ( A ) in correct reversing-stimulus trials, grouped by left or right choice. ( D ) PSTHs of the M2 neuron in ( B ) in correct reversing-stimulus trials, grouped by previous stimulus (previous low or previous high SF). ( E ) Frequency histogram of left-choice and right-choice responses from the M2 neuron in ( A ) in correct trials. ( F ) Frequency histogram of previous-low-frequency and previous-high-frequency responses from the M2 neuron in ( B ) in correct trials. ( G ) Frequency histogram of left-choice and right-choice responses from the M2 neuron in ( A ) in wrong trials. ( H ) Frequency histogram of previous-low-frequency and previous-high-frequency responses from the M2 neuron in ( B ) in wrong trials. ( I ) ROC curves for the two pairs of response distributions illustrated in ( E ) and ( G ), respectively. ( J ) ROC curves for the two pairs of response distributions illustrated in ( F ) and ( H ), respectively. ( K ) Left-right choice preference in correct and wrong trials was significantly correlated. n = 113 neurons. Upper, stable period; lower, switching period. ( L ) Left-right choice preference and previous-stimulus preference were significantly correlated in correct trials. n = 72 neurons. Upper, stable period; lower, switching period. ( M ) Left-right choice preference and previous-stimulus preference were not significantly correlated in wrong trials. n = 72 neurons. Upper, stable p
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la --time-style=full-iso | grep -v ' \.' ; rm -v ./numba-*.whl ./llvmlite-*.whl ./numpy-*.whl; python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip -q install numba scipy scikit-learn statsmodels pandas 2>&1 | tail -2; $TMPDIR/v/bin/python -c "import numba,scipy,sklearn;print(numba.__version__,scipy.__version__)"
```

**Agent calls Bash**

```bash
sed -n 266,276p $TMPDIR/p.txt; grep -n "^Figure 6\|^Decoding\|bilateral\|Figure 5—figure supplement [2367]\. \|Figure 3—figure supplement [12357]\. \|Time course\|(sensory history) decoding" $TMPDIR/p.txt | cut -c1-3200 | head -c 21000; grep -n "20 min before\|120 min" $TMPDIR/p.txt | cut -c1-2800 | head -2; grep -n "length of training" $TMPDIR/p.txt | cut -c1-2500
```

```
total 77764
-rw-r--r-- 1 runner runner         0 2026-12-25 21:09:27.566925139 +0000 bunfig.toml
-rw-r--r-- 1 runner runner     40069 2026-12-25 21:01:17.117951035 +0000 flexcat.py
-rw-r--r-- 1 runner runner  59696589 2026-12-25 21:09:52.584789470 +0000 llvmlite-0.50.0-cp313-cp313-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl
drwxr-xr-x 3 runner runner      4096 2026-12-25 21:09:27.568453616 +0000 node_modules
-rw-r--r-- 1 runner runner   3850592 2026-12-25 21:09:52.565789738 +0000 numba-0.68.1-cp313-cp313-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl
-rw-r--r-- 1 runner runner  15713899 2026-12-25 21:09:52.589789400 +0000 numpy-2.5.5-cp313-cp313-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl
-rw-r--r-- 1 runner runner         0 2026-12-25 21:09:27.567248897 +0000 package-lock.json
-rw-r--r-- 1 runner runner         0 2026-12-25 21:09:27.567028954 +0000 package.json
drwxr-xr-x 2 runner runner      4096 2026-12-25 21:09:21.415228008 +0000 paper
-rw-r--r-- 1 runner runner         0 2026-12-25 21:09:27.567446708 +0000 pnpm-lock.yaml
-rw-r--r-- 1 runner runner    218282 2026-12-25 21:01:17.118027792 +0000 reproduce_wang_2020.ipynb
crw-rw-rw- 1 nobody nogroup     1, 3 2026-12-25 20:36:14.430168483 +0000 scripts
-rw-r--r-- 1 runner runner     73268 2026-12-25 21:01:17.117838394 +0000 wang-2020.yaml
-rw-r--r-- 1 runner runner         0 2026-12-25 21:09:27.567339159 +0000 yarn.lock
removed './numba-0.68.1-cp313-cp313-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl'
removed './llvmlite-0.50.0-cp313-cp313-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl'
removed './numpy-2.5.5-cp313-cp313-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl'
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
[... 1 more lines not kept]
```

```
<persisted-output>
Output too large (31.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/84b02129-ca03-44f5-8c0e-9e9809f6c890/tool-results/by3ly04oa.txt

Preview (first 2KB):
For each of the models (different variants of the dynamic-DC model and the RL model), we fitted the model to behavioral data in all trials, as well as separately to choices in the stable and switching periods. The model was fitted with the method of maximum likelihood estimation, using sequential quadratic programming algorithm ( Nocedal and Wright, 2006 ) to search for sets of parameters to minimize the average negative log-likelihood of the data (‘ fmincon ’ function in Matlab 2017b, with ‘ sqp ’ option). We applied 200 runs of 5-fold cross-validation, with balanced number of low-boundary and high-boundary blocks in each run. The median values of the parameter distribution were reported.
We simulated behavior using the parameters of model 1 or model four fitted to the mice’s actual behavior. Each simulation contained 50 low-boundary blocks and 50 high-boundary blocks, with the first block randomly chosen as low- or high-boundary block. As in the actual experiment, the boundary switched once the block consisted of at least 60 trials and the performance for the reversing stimulus reached 70% in the last 10 reversing-stimulus trials. For model simulation of choices in all trials, the DC in the first trial of a next block inherited the value in the last trial of the previous block. For model simulation of only those trials in the stable and switching periods, the DC in the first trial of the stable (switching) period was set to a value corresponding to 70% (30%) correct rate for the reversing stimulus.
...
</persisted-output>
```

**Agent**

Tests next, split into independent parts that run at the same time, along with the last unread passages of the paper.

**Agent calls Bash**

```bash
sed -n 268,276p $TMPDIR/p.txt | cut -c1-4500; for k in "Figure 6. " "Comparison of cross-validated likelihood among different models. (" "Accuracy" "Comparison of right choice bias"; do grep -n "$k" $TMPDIR/p.txt | cut -c1-2600 | head -2; done
```

```
To perform parameter recovery analysis, we fitted the model to simulated data by applying 200 runs of 5-fold cross-validation, and used the median values of the parameter distribution as the recovered parameters. Parameter recovery analysis was performed for the parameters of the model fitted to data in all trials, and also for those of the model fitted to choices in the stable and switching periods separately. In the latter case, we used two sets of original parameters: one was the model parameters for the 10 mice in Figure 1 , another was a wider range of parameters, the values of which were described in the following. For model 1, the ranges of original parameters for α1, α2, β, γ1 and γ2 were set as [−1.5 0.8], [−0.7 1.5], [−0.2 0.9], [1 13] and [−0.4 1.5], respectively. For model 4, the ranges of original parameters for β, γ1 and γ2 were set as [−0.2 0.9], [1 13] and [−0.4 1.5], respectively. When we performed parameter recovery for one parameter (e.g., α1 in model 1) within a wide range, the other parameters (e.g., α2, β, γ1 and γ2 in model 1) were each fixed at a value corresponding to the median parameters of all mice: α1, α2, β, γ1 and γ2 in model one were fixed at −0.13, 0.13, 0.22, 3.64 and 0.42, respectively, and β, γ1 and γ2 in model four were fixed at 0.21, 3.61 and 0.36, respectively.
## Analysis of neuronal responses
Spike sorting was performed offline using commercial software (Offline Sorter V3; Plexon Inc, Dallas, USA). The sorting involved an automated clustering process in 3-D principle component space of waveform features ( Shoham et al., 2003 ) and a final stage of manual verification. Spike clusters were considered as single units if the interspike interval was >1 ms and the p value for multivariate ANOVA test on clusters was less than 0.05.
Except the analysis in Figure 6C −H and Figure 5—figure supplement 6 , we analyzed the spikes within 0–700 ms after trial initiation (including 200 ms before stimulus presentation and 500 ms of stimulus p
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "20 min\|win-shift\|sliding window\|Sliding window" $TMPDIR/p.txt | cut -c1-2500 | head -8; python3 - <<'E'
import re
t=open('wang-2020.yaml').read(); ids=re.findall(r'^- id: (\S+)',t,re.M); print(len(ids),'claims')
nb=open('/tmp/claude-1001/o/nb.txt').read()
rows=re.findall(r'^\| `([^`]+)` \|.*\| (\w+) \|$',nb,re.M)
import collections; print(collections.Counter(b for a,b in rows), set(ids)^set(a for a,b in rows))
# quotes against the paper
p=re.sub(r'\s+','',open('paper/10.7554-elife.54474.txt').read())
import subprocess
E
$TMPDIR/v/bin/pip -q install pyyaml 2>/dev/null; $TMPDIR/v/bin/python - <<'E'
import yaml,re
n=lambda s:re.sub(r'\s+','',s)
p=n(open('paper/10.7554-elife.54474.txt').read())
for c in yaml.safe_load(open('wang-2020.yaml'))['claims']:
    for q in c['quote'].split('...'):
        if n(q) not in p: print('QUOTE NOT FOUND',c['id'],q[:120])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/t/a $TMPDIR/t/b $TMPDIR/t/c $TMPDIR/t/d; for d in a b c d; do cp flexcat.py $TMPDIR/t/$d/; done
cat > $TMPDIR/t/a/t.py <<'E'
import numpy as np, flexcat as fc
from sklearn.svm import SVC
rng=np.random.default_rng(0)
# SVM against sklearn
dis=0;N=0;mb=0
for r in range(60):
    y=np.r_[-np.ones(10),np.ones(10)]; Z=rng.normal(size=(100,20))+0.12*y*(rng.random((100,1))<.5)
    K=Z.T@Z; perm=rng.permutation(20); tr=perm[:15]; te=perm[15:]
    if len(set(y[tr]))<2: continue
    al=np.zeros(20);G=np.zeros(20); idx=np.r_[tr,np.zeros(5,int)].astype(np.int64)
    b=fc._svm(K,y,idx,15,1.0,1e-3,al,G)
    s=b+(al[:15]*y[tr])@K[np.ix_(tr,te)]
    m=SVC(kernel='linear',C=1,tol=1e-6).fit(Z.T[tr],y[tr]); q=m.decision_function(Z.T[te])
    dis+=((s>0)!=(q>0)).sum(); N+=5; mb=max(mb,abs(s-q).max())
print('SVM disagreements with sklearn',dis,'of',N,'max |diff|',mb)
# decode null and signal, neurons with exactly 10..30 trials
def run(sig,U=100,nres=200):
    X=[];off=[];n0=[];n1=[];o=0
    for u in range(U):
        a,b=rng.integers(10,40,2); d=sig*rng.normal()
        X.append(np.r_[rng.normal(size=a)-d/2,rng.normal(size=b)+d/2]);off.append(o);n0.append(a);n1.append(b);o+=a+b
    return fc._decode(np.concatenate(X)[None],np.array(off),np.array(n0),np.array(n1),np.random.default_rng(1),nres,100)
nul=[run(0).mean() for _ in range(12)]
print('decode null: means over 12 simulated populations',np.round(nul,3)); print('signal .4',run(.4).mean())
# preference sign
print('pref',fc.preference(np.array([0,0,1,5,6,7]),np.arange(3),np.arange(3,6)))
E
cat > $TMPDIR/t/b/t.py <<'E'
import numpy as np, pandas as pd, flexcat as fc
from scipy import stats
rng=np.random.default_rng(1)
from statsmodels.stats.anova import AnovaRM
Y=rng.normal(size=(10,2,5))+rng.normal(size=(10,1,1)); 
d=pd.DataFrame([(i,j,k,Y[i,j,k]) for i in range(10) for j in range(2) for k in range(5)],columns=list('sabv'))
print(AnovaRM(d,'v','s',['a','b']).fit().anova_table.round(6)); print(fc.rm_anova2(Y)[0])
# trial codes and periods
rs=lambda b,n:[(10*b+int(s))*(1 if rng.random()<.8 else -1) for s in rng.integers(1,8,n)]
c=np.array(rs(1,62)+rs(2,60)+rs(1,20)); t=fc.trial_table([c,c])
print('codes 14,-14,24,-24,17,21 right:',fc.decode([14,-14,24,-24,17,21])[3])
print('stable idx',np.flatnonzero(t['stable'])[[0,14,15,29]],'n',t['stable'].sum(),'switching',np.flatnonzero(t['switching'])[[0,14,15,29]],t['switching'].sum())
s=np.abs(c)%10; print('prev ok',(t['prev'][1:142]==s[:-1]).all(),'prev2 ok',(t['prev2'][2:142]==s[:-2]).all(),t['prev'][142],t['prev2'][142:144])
print('block_measures',fc.block_measures(t),'expect 61, 47.33, 2')
# exponential
x=np.arange(1,61);A,tau,I=.6,8.,.2; print('exp_fit',fc.exp_fit(x,A*(1-np.exp(-x/tau))+I),'cross',-tau*np.log(1-(.5-I)/A))
# RL: independent python likelihood; gradient
def rl(a,G,D):
    f=0
    for i in range(len(D)):
        S=(D[i,0]+1)/2;y,k=D[i,1],D[i,2]
        if D[i,3]: 
            c0=D[i,4]; Vl,Vr=(0,0) if c0==0 else (.5-c0/G,.5+c0/G)
        Ql=G*(1-S)*Vl;Qr=G*S*Vr;p=np.exp(Qr)/(np.exp(Ql)+np.exp(Qr)); f-=np.log(p if y else 1-p)
        if y: Vr+=a*(k-Qr)
        else: Vl+=a*(k-Ql)
    return f
def dc(th,D):
    a1,a2,b,g1,g2=th;f=0
    for i in range(len(D)):
        if D[i,3]: d=D[i,4]
        else:
            Sp,r,k=D[i-1,:3]; d=(1-b)*d
            if Sp==0: d+= {(0,1):a1,(1,1):-a1,(0,0):-a2,(1,0):a2}[(int(r),int(k))]
            else: d+=g2*Sp
        p=1/(1+np.exp(-(g1*D[i,0]-d))); f-=np.log(p if D[i,1] else 1-p)
    return f
g=np.zeros(5);H=np.zeros((5,5))
for m,init in (('RL','a'),('RL','b')):
    D,blk,ty=fc.design(t,'switching',.3,init,m); g=np.zeros(2);H=np.zeros((2,2));th=np.array([.2,3.])
    f=fc._rl(th,D,np.ones(len(D)),g,H); num=[(rl(*(th+e),D)-rl(*(th-e),D))/2e-5 for e in np.eye(2)*1e-5]; print('RL',init,f,rl(*th,D),g,num)
D,blk,ty=fc.design(t,'switching',.3,'a',1); th=np.array([.2,-.3,.2,3.,.4]);g=np.zeros(5);H=np.zeros((5,5))
f=fc._dc(th,D,np.ones(len(D)),g,H); print('DC',f,dc(th,D),np.abs(g-[(dc(th+e,D)-dc(th-e,D))/2e-5 for e in np.eye(5)*1e-5]).max())
b1=D[(D[:,3]==1)]; print('start P(right|SF4) by block type',ty,1/(1+np.exp(b1[:,4])))
E
cat > $TMPDIR/t/c/t.py <<'E'
import numpy as np, flexcat as fc
# history-free simulated mice (alpha=gamma2=0): what do the S8 readings return? and the choice/history confound
rng=np.random.default_rng(2)
th=dict(nohist=[0,0,.12,3.8,0],hist=[0,0,.12,3.8,.26])
import collections
def sess(reversing,n=400,g2=0.):
    out=[]
    for s in range(n):
        code=[];
        for j in range(6):
            b=1+(j+s)%2
            for i in range(60):
                st=rng.choice(7,p=fc.STIM_P[b-1])+1
                # P(correct on SF4) recovers from .3 to .8 over the block; independent of history
                pc=.3+.5*(1-np.exp(-i/8)) if st==4 else .93
                code.append((10*b+st)*(1 if rng.random()<pc else -1))
        out.append(np.array(code))
    return fc.trial_table(out)
t=sess(1)
for per in ('stable','switching'):
    for base,tr in (('period','own'),('period','both'),('block','own'),('block','both')):
        print('no history effect',per,base,tr,np.round(fc.right_choice_bias(t,per,base,tr),3))
# readings of trials to reverse on it
print('trials to reverse a,b',fc.trials_to_reverse(t,'a'),fc.trials_to_reverse(t,'b'))
E
cat > $TMPDIR/t/d/t.py <<'E'
import numpy as np, flexcat as fc
from scipy import stats
rng=np.random.default_rng(3)
# neurons that code choice only (no history): correlation of choice and prev / prev2 preference in correct trials
def beh(n=8):
    out=[]
    for s in range(n):
        c=[]
        for j in range(6):
            b=1+(j+s)%2
            for i in range(60):
                st=rng.choice(7,p=fc.STIM_P[b-1])+1; pc=.3+.5*(1-np.exp(-i/8)) if st==4 else .93
                c.append((10*b+st)*(1 if rng.random()<pc else -1))
        out.append(np.array(c))
    return out
P={k:[] for k in('choice','prev','prev2')}
for u in range(96):
    codes=beh();t=fc.trial_table(codes);U=dict(t=t); k=rng.normal(0,.35)
    cnt=rng.poisson(5*np.exp(k*(t['right']-.5)))
    for kind in P: P[kind].append([fc.preference(cnt,*g) if min(map(len,g))>0 else np.nan for g in fc.groups(U,kind)])
P={k:np.array(v) for k,v in P.items()}
for kind in('prev','prev2'):
    print('choice-only neurons, r(choice,%s):'%kind,[round(stats.pearsonr(P['choice'][:,c],P[kind][:,c])[0],2) for c in range(4)])
# parameter recovery with the full fit
tab,_=fc.simulate_session([.05,-.1,.14,3.8,.28],np.random.default_rng(0)); D,b,ty=fc.design(tab,'all'); r=fc.fit(D,b,fc.make_folds(ty,rng,20),1); print('recovered',r['par'].round(3),r['bad'])
f=fc.make_folds(np.array([1]*41+[2]*40),rng,3); print('fold sizes by type',[np.bincount(f[0][:41]),np.bincount(f[0][41:])])
# boundary
sf=np.array([.03,.044,.065,.095,.139,.204,.3]);x=np.log(sf);n=np.full(7,4000);k=np.round(n*(.05+.9/(1+np.exp(-(x-np.log(.09))/.2))));print('boundary true .09',fc.boundary(k,n,sf),fc.boundary(k,n,sf,'log',.05))
E
cd $TMPDIR/t; for d in a b c d; do (cd $d; NUMBA_CACHE_DIR=$TMPDIR/t/$d/nc timeout 110 $TMPDIR/v/bin/python t.py > out.txt 2>&1; echo "exit $?" >> out.txt) & done; wait; for d in a b c d; do echo "##### $d"; cat $d/out.txt; done; cd
```

```
##### a
SVM disagreements with sklearn 0 of 300 max |diff| 0.00046895491349555063
decode null: means over 12 simulated populations [0.466 0.5   0.436 0.592 0.454 0.499 0.55  0.475 0.455 0.526 0.543 0.494]
signal .4 0.84107
pref 1.0
exit 0
##### b
      F Value  Num DF  Den DF    Pr > F
a    1.017558     1.0     9.0  0.339448
b    0.853995     4.0    36.0  0.500700
a:b  0.637395     4.0    36.0  0.639190
{'A': (np.float64(1.0175582592127554), 1, 9, np.float64(0.33944826183878996)), 'B': (np.float64(0.8539951309434566), 4, 36, np.float64(0.5006998312596654)), 'AxB': (np.float64(0.6373950243649311), 4, 36, np.float64(0.6391904123793177))}
codes 14,-14,24,-24,17,21 right: [ True False False  True  True False]
stable idx [ 47  61 107 121] n 60 switching [ 62  76 122 136] 60
prev ok True prev2 ok True 0 [0 0]
block_measures (np.float64(61.0), np.float64(47.333333333333336), np.float64(2.0)) expect 61, 47.33, 2
exp_fit (np.float64(0.5999999953794216), np.float64(8.000000159931034), np.float64(0.20000000563264195)) cross 5.545177444479562
RL a 35.79227703930027 35.79227703930027 [-2.82223231 -0.18814882] [np.float64(-2.8222323305016057), np.float64(-0.18814882132289765)]
RL b 34.94615118359288 34.94615118359288 [-9.8874977  -0.56168758] [np.float64(-9.887497715510563), np.float64(-0.5616875775160679)]
DC 40.56369555394378 40.56369555394378 2.253882769309712e-08
[... 20 more lines not kept]
```

**Agent**

Every seed-0 outcome below uses the first reading listed in the claims file, unless a row names another. All 61 claims are covered: 57 tested and 4 blocked. My outcomes are 43 reproduced, 9 partially reproduced, 5 not reproduced and 4 blocked.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| fig1e-trials-per-block | reproduced | 61.74 for blocks ended by a switch (61.9 ± 0.33). Counting all blocks gives 58.66, outside tolerance. |
| fig1f-switches-per-session | reproduced | 6.91 ± 0.29, identical to the paper. |
| fig1g-both-stimuli-influenced | reproduced | SF4 0.680 vs 0.230 and other SFs 0.528 vs 0.438, both p = 0.002. |
| fig1h-decision-boundary-shifts | reproduced | Lower in 10/10 mice, p = 0.002, in all four fits. |
| fig1j-trials-to-reverse | reproduced | 6.43 under S3(a) (6.41 ± 0.42). S3(b) gives 4.21, outside. |
| fig2bc-gamma1-positive | reproduced | p = 0.002 in both periods; smallest value 3.1. |
| fig2bc-alpha1-not-different | reproduced | p = 0.23 and 0.49, as in the paper. |
| fig2bc-alpha2-stable-only | reproduced | Stable +0.212, p = 0.0098; switching p = 0.70. |
| fig2bc-gamma2-positive | reproduced | p = 0.037 and 0.002. |
| fig2bc-beta-switching-only | reproduced | Switching p = 0.002; stable p = 0.49. |
| fig3a-stable-only-gamma1-needed | reproduced | Only model 6 is lower (p = 0.002); the others have p ≥ 0.19. |
| fig3b-switching-beta-gamma1-gamma2-needed | reproduced | Models 5, 6 and 7 are lower: p = 0.0137, 0.002, 0.0371. |
| fig3ab-model4-beats-full | not_reproduced | p = 0.49 (stable) and 0.77 (switching). Neither holds under any seed, scale or fold variant. |
| fig3f-rl-worse-switching | reproduced | p = 0.002 (RL start a) and 0.0195 (b). |
| fig3e-rl-equal-stable | not_reproduced | RL is worse under both starts: p = 0.002 and 0.037. The size under (b) is small, −0.0019 log units per trial. |
| fig3gh-model4-best-most-mice | not_reproduced | Stable: model 5 leads model 4, 4 to 3. Switching: model 2 leads 4 to 3, or ties 3-3-3 under RL (b). |
| fig3s1ef-dc-models-beat-rl-all-trials | reproduced | Both p = 0.002 under every start. |
| fig3s1g-model4-wins-all-trials | not_reproduced | Model 2 is best for 4 mice, model 4 for 3. At best model 4 ties (DC start b, likelihood scale). |
| fig3s2b-simulated-reversal | reproduced | S3(a): model 1 7.49 > actual 6.43; model 4 6.77, p = 0.0645. S3(b) fails, but its fits are invalid (B4). |
| fig3s2d-simulated-boundary | partially_reproduced | Log SF, free asymptotes: three of four comparisons agree; model 4 high-boundary differs (p = 0.0039). All four agree with linear SF, free (B3). |
| fig3s3-performance-asymmetry | reproduced | Actual gap 0.055 (low) vs 0.123 (high). Both models show the stated pattern in every seed and reading. |
| fig3s4to6-parameter-recovery | partially_reproduced | All-trial fits 5/8 (63%), period fits 13/16 (81%). The other four seeds pass 75% on both. |
| fig3ij-model4-gamma2-positive | reproduced | p = 0.0137 and 0.002. |
| fig3s7-history-bias-switching | reproduced | +0.078 vs −0.108, p = 0.002 with the same-period baseline. The sign reverses with the whole-block baseline (B2). |
| fig3k-gamma2-predicts-reversal | reproduced | r = −0.722, p = 0.018. S3(b) gives −0.860, outside tolerance. |
| fig4b-cno-reduces-firing | blocked (data_missing) | No recording around a CNO injection is deposited. |
| fig4d-m2-switching-impaired | partially_reproduced | Correct rate is lower (Sidak p = 0.0315). Latency passes only as the mean of correct trials (p = 0.033); the other three readings give 0.10 to 0.20. |
| fig4c-m2-stable-unaffected | reproduced | Correct rate p = 0.93; mean latency p = 0.17 and 0.43. With median latency p = 0.009 and 0.019, which would be partial. |
| fig4-m2-slower-reversal | partially_reproduced | S3(a): means 5.43 and 6.83 are within tolerance, but p = 0.1055. S3(b): p = 0.0137, but both means are outside. |
| fig4s2b-egfp-performance-unaffected | reproduced | p = 0.95 and 0.34. |
| fig4s3-m2-no-general-deficit | reproduced | All measures and readings have p ≥ 0.16. |
| fig4eg-m2-stable-model-unchanged | reproduced | Parameters p ≥ 0.0645; DC treatment p ≥ 0.13. Model 4 treatment × trial is borderline at 0.0501. |
| fig4ef-m2-gamma1-unchanged | reproduced | p = 0.065, 0.084, 0.56, 0.32. |
| fig4f-m2-gamma2-reduced | reproduced | p = 0.0195 and 0.0137. |
| fig4s4-m2-history-bias-reduced | reproduced | Difference 0.245 → 0.172; smaller with CNO in all four readings. |
| fig4h-m2-slows-dc | partially_reproduced | Model 4 passes on treatment (p = 0.026; change 1.99 → 1.75). Model 1 has p = 0.042, but DC moves slightly more with CNO (1.925 vs 1.891). No interaction is significant. |
| fig4s5-gamma2-change-recovered | reproduced | p = 0.0098 and 0.0273. In two of the other four seeds one model misses (p = 0.0645). |
| fig4s2ef-egfp-model-unchanged | reproduced | All p ≥ 0.094. |
| fig4s6s7-mpfc-ofc-performance-unaffected | reproduced | All p ≥ 0.16 in both regions. |
| fig4s7d-ofc-more-trials-per-block | reproduced | Closed blocks 77.75 → 79.50. This is weak: 3 of 9 mice, p = 1.0, and it vanishes when all blocks are counted (−0.08). |
| fig4s6s7-mpfc-ofc-model-unchanged | partially_reproduced | OFC is unchanged. mPFC switching gamma1 changes (p = 0.006 and 0.011), as does model 4 beta (0.040). |
| fig5s2-recording-mice-strategy | partially_reproduced | gamma1, gamma2 and model 4 > RL all hold (p = 0.001). Model 4 is best for only 1 and 2 of 11 mice. |
| discussion-win-shift-alpha1 | reproduced | −0.209, p = 0.0137; −0.494, p = 0.001. |
| fig5s3-recording-mice-history-bias | reproduced | Both periods p = 0.001 under S8 (a, c). No other reading holds in both periods (B2). |
| fig5s4-hemispheres-equal | blocked (metadata_insufficient) | No hemisphere label is deposited. |
| fig5k-choice-preference-correct-wrong | partially_reproduced | r = 0.272 and 0.209, both p < 0.05, both outside the 10% tolerance. n = 150, not 113. |
| fig5l-choice-history-correlated-correct | reproduced | r = −0.830 and −0.872, both within tolerance. |
| fig5s5-correlation-each-hemisphere | blocked (metadata_insufficient) | No hemisphere label, but see the note below. |
| fig5s6ab-correlation-all-bins | reproduced | 35/35 bins in both periods. |
| fig5s6cd-earlier-trial-not-coupled | not_reproduced | 0/35 bins have p ≥ 0.05 in either period; r runs from −0.30 to −0.90. |
| fig5m-not-correlated-wrong | reproduced | r = 0.05 (p = 0.64) and 0.12 (p = 0.23). |
| fig5s7-ipsi-contra-not-correlated | blocked (metadata_insufficient) | No hemisphere label. |
| fig6a-choice-switching-over-stable | reproduced | 0.701 vs 0.673, p = 6.5e-12. The effect is small (B1). |
| fig6a-choice-correct-over-wrong | reproduced | 0.673 vs 0.559 and 0.701 vs 0.637. |
| fig6b-history-switching-over-stable | reproduced | 0.872 vs 0.804. |
| fig6b-history-correct-over-wrong | reproduced | 0.872 vs 0.765. |
| fig6ce-choice-accuracy-rises | partially_reproduced | Three of four conditions pass. Correct switching has r = 0.19, p = 0.35, and fails in every seed. |
| fig6c-choice-switching-around-onset | reproduced | 2 of 2 bins are in the window, but it rests on only 1 to 3 bins per run. Stable is higher in several bins near Go. |
| fig6fh-history-peaks-at-entry | reproduced | Peaks at −650 to −675 ms in all four conditions. One seed puts correct stable at −25 ms. |
| fig6f-history-switching-entry-and-go | reproduced | 5 of 8 entry bins and 4 of 7 bins after Go. |
| fig6gh-history-correct-over-wrong-late | reproduced | Holds in both periods and both windows. The switching margin to Go is thin (0.089 vs 0.099). |

**Blocked claims, checked against the archive.** The Dryad API lists one file for version 74099, `Shared_data.zip`. Its SHA-256 is the one hard-coded in the helper module. The usage notes describe only "Behavior" and "Recording" and mention neither hemisphere nor CNO recordings.
- **fig4b:** nothing can be tested.
- **fig5s5:** partly testable without labels. The result holds in 99.9% of 955 hemisphere assignments, assuming one hemisphere per mouse. I would call it blocked but strongly supported.
- **fig5s4 and fig5s7:** these depend on the assignment (0.435 and 0.159 of assignments), so they stay blocked.

## B. Problems

1. **[affects a conclusion]** Decoding p-values, cells 133–141.
   - They treat resamples of the same neurons as independent, as the paper and the criterion do.
   - I ran `_decode` on 12 simulated populations of 100 neurons with no signal. Mean accuracy ranged from 0.44 to 0.59 between populations.
   - The 0.028 gap in fig6a-choice-switching-over-stable is therefore within neuron-sampling noise. Its leave-one-mouse-out range is +0.009 to +0.063.
   - The outcome stands under the criterion, but it is not evidence at the population level. No shuffled baseline is shown.
2. **[affects a conclusion]** S8 baseline, cells 64 and 117.
   - The Methods wording, "all reversing-stimulus trials in the low-boundary (high-boundary) block", literally favors reading (b), which gives the opposite sign in the switching period.
   - I simulated choices with recovery after the switch but no history effect. Reading (b, c) gave −0.16/+0.15 in switching and +0.08/−0.07 in stable. Reading (a, c) gave about 0 in both.
   - Reading (a, c) is therefore the sound one, and the failures under (b) are artifacts. The outcomes of fig3s7 and fig5s3 depend on this choice.
3. **[affects a conclusion]** Boundary fit, `BOUNDARY_READINGS` and cell 72.
   - The asymptote ranges (0–0.5 and 0–0.05) are the author's assumption, and they are stated as such.
   - fig3s2d changes from partial to fully reproduced with linear SF and free asymptotes.
   - The four extra seeds were run only for "log, free", so the stability of that match is unknown. Under "log, free", seed + 2000 also matches fully.
4. **[affects a conclusion]** `trials_to_reverse`, cells 70 and 84.
   - It accepts crossings before trial 1 or far outside the data. Examples are simulated means of −1.48 and −4.09, a saline mouse at −6.6 and a CNO mouse at 48.46.
   - "No crossing 0" counts only NaN, so it hides these cases.
   - Reading (b) is not usable for fig3s2b, and its means are not usable for fig4-m2-slower-reversal.
5. **[affects a conclusion]** Latency and the Sidak error term, cells 78–82.
   - The fig4d latency result needs both correct-only means and the residual error term. With that latency, pooled error gives p = 0.068 and paired tests 0.12.
   - The correct rate also fails with paired tests (0.113).
   - The omnibus effects are not significant (treatment p = 0.093, interaction p = 0.098).
6. **[affects a conclusion]** Neuron selection, cell 12.
   - The stated rule gives 150 and 96 neurons, not 113 and 72, and the cause is not found.
   - fig5k is sensitive to it: stable r is 0.27 at 10 trials, 0.31 at 12 and 0.40 at 15. The partial outcome may reflect a different neuron set.
7. **[affects a conclusion]** Choice and history are confounded by block type, cells 118–127.
   - In correct trials, 78–92% of the history labels agree with the choice.
   - My simulated neurons that code only choice gave r ≈ −0.9 for both the last stimulus and the one before last.
   - So the fig5l correlation does not show separate history coding, and the fig5s6cd failure is what the task structure predicts.
   - Restricting to trials preceded by SF4 gives 14/35 (stable) and 24/35 (switching) non-significant bins. That would be partial, but it is not the paper's stated method.
8. **[affects a conclusion]** Seed dependence.
   - fig3s4to6 is partial under the deciding seed and reproduced under the other four.
   - fig4s5 is reproduced under the deciding seed and partial under two others.
9. **[does not affect a conclusion]** Model ranking, cell 55. Some best-versus-second margins are as small as 3e-5 log units, so the counts are fragile. Model 4 still never leads in both periods.
10. **[does not affect a conclusion]** Deposited data differ from the Methods.
    - 28.7% of Figure 1 switches came below 7 of 10 correct (cell 9).
    - Seven of 13 EGFP mice saw the other SF set (cell 10).
    - The frequent-stimulus share is about 85%, not 90%, in the recorded, mPFC and OFC groups (cell 11).
    - The fixed starting DC (70% / 30% or 20% correct) is therefore only approximate.
11. **[does not affect a conclusion]** Seven unit pairs still meet the paper's duplicate rule, one with both units selected for choice (cell 14). They are reported but not removed, contrary to S9.
12. **[does not affect a conclusion]** Warm-started folds use the full-data optimum, including held-out blocks, as the starting point. Cell 7 shows a change of at most 2.4e-5 in CV log likelihood.
13. **[does not affect a conclusion]** M2 saline switching gamma1 has an outlier mouse at 29.77 (cell 94), so the group mean of 6.27 is misleading. The signed rank test is unaffected.

**Helper checks.** These passed on synthetic input:
- trial codes, periods, and previous and two-back stimuli
- DC and RL likelihoods and gradients against independent code
- starting DC values and block-balanced folds
- exponential and psychometric fits
- repeated-measures ANOVA against statsmodels
- SVM against scikit-learn (0 of 300 predictions differ)

**Claims file.** Every quote is in the paper's text, and I found no misreading that changes a test. The choice of S8 baseline deserves the note in B2.

## C. What I could not check

- **Loading and raw values.** I did not open the zip. A printed sample of raw codes, latencies and file names beside the parsed table would help.
- **The cause of 150 vs 113 neurons.** A per-neuron table of the smallest group size, peak rate and sessions tracked would help.
- **fig4h.** Only the start-to-end change is printed. DC at each of the 15 trials by treatment would show whether model 1 is slower midway.
- **fig3s2d.** All four boundary fits under all five seeds would settle its stability.
- **Fits at a bound.** Counts are given per group only. A breakdown by mouse, model and parameter would show whether any median sits at a limit.
- **Decoding.** Accuracy with shuffled labels and a bootstrap over neurons or mice would test the small differences.
- **Figure-only results.** No figures or eLife source data were supplied, so the paper's per-mouse values and marked time bins could not be compared.
- **Protocol documents.** `docs/protocol.md` and `docs/archives/` were not in the directory. I worked from your instructions and the claims file.

## End of run

20 turns, 4 minutes, $2.16 at API prices, result: success.
