# freedberg-2020 · verifier-1 · run 52923731946

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -laR . | head -60; wc -c paper/* ; cat *claims*
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat freedberg-2020.yaml
```

```
<persisted-output>
Output too large (32.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/95e2c5c8-fc3d-4454-af2b-03100c90ab13/tool-results/b911r4n8d.txt

Preview (first 2KB):
# Claims for Freedberg et al. (2020), PLoS ONE, "Identifying site- and stimulation-specific
# TMS-evoked EEG potentials using a quantitative cosine similarity metric",
# doi:10.1371/journal.pone.0216185. Dataset OPENNEURO:ds001849.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-31, protocol as stated in docs/protocol.md.
#
# Text read. The version of record from PubMed Central (PMC6957143, JATS), in
# paper/10.1371-journal.pone.0216185.txt, main text, Methods and figure legends. The publisher's
# JATS file was searched for a supplement, a code link and a correction notice, and has none. No
# PDF was supplied. Figures 1, 4, 5 and 6 were viewed as images from the publisher's site. Values
# read off a figure are marked as such. The shaded bands of Figures 5 and 6 were measured in
# pixels, good to about 2 ms in Figure 6 and 3 ms in Figure 5.
#
# Code read. None. The paper links no code of its own. It names the TESA extension for EEGLAB.
#
# Data the paper used. Twenty healthy volunteers (11 F, mean age 24.3 +/- 3.1 years). Monophasic
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/*.txt
```

**Agent calls Bash**

```bash
cat tep.py
```

Result: not kept, because it reads the paper's text.

```
<persisted-output>
Output too large (29.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/95e2c5c8-fc3d-4454-af2b-03100c90ab13/tool-results/bm7uy550h.txt

Preview (first 2KB):
"""TMS-evoked EEG potentials from OpenNeuro ds001849, and the cosine similarity of Freedberg et al. (2020).

Everything is streamed from the pinned snapshot into memory; nothing is written to disk.

Where the parameters come from. M1 to M6 and O1 to O6 are the labels of the opening comment of
claims/freedberg-2020.yaml, which cites the paper's Methods.

From the claims file (the paper's Methods)
  EPOCH, CUT, 1000 Hz, kurtosis 5, FastICA (symmetric, tanh), 1-100 Hz and 58-62 Hz filters,
  baseline -100 to -10 ms, average reference (M1); 50 trials, 1000 draws (M3); BASE and RESP (M4);
  p < 0.05, 1000 permutations, 95% (M5); response above baseline (M6).
From the software the paper names (TESA for EEGLAB, reference 12), read at commit d9d088ee0c6a of
github.com/nigelrogasch/TESA, the newest one before the dataset's files were written (9 April 2019)
  the cubic fitted to 20 ms on each side of the gap (tesa_interpdata); the rules and default
  thresholds of tesa_compselect. TESA changed its muscle rule on 11 April 2019, after the files were
  written, so the earlier rule is used.
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cat judge.py; python3 -c "
import json
n=json.load(open('reproduce_freedberg_2020.ipynb'))
for i,c in enumerate(n['cells']):
    s=''.join(c['source']);print(f'=== [{i}] {c[\"cell_type\"]}');print(s)
    t=''
    for o in c.get('outputs',[]):
        if 'text' in o: t+=''.join(o['text'])
        elif 'data' in o: t+='<'+','.join(o['data'])+'>'+''.join(o['data'].get('text/plain',''))
        else: t+=str(o)
    if t: print('--- OUT');print(t)
" > \$TMPDIR/nb.txt 2>/dev/null || true; echo $TMPDIR
```

```
"""Applies the criteria of claims/freedberg-2020.yaml to the similarity curves made by tep.py.

A combination is (O1 test, O2 baseline, O3 transform, O4 channels, O5 rejection). Every function
takes the kept clusters of one combination as {curve: [(start, end), ...]} in ms after the pulse,
curves 0 to 2 being repeatability (M1, PPC, DLPFC) and 3 to 8 the comparisons of tep.BETWEEN, and
returns (outcome, values). Tolerances are the claims file's.
"""
import itertools
import multiprocessing as mp
from concurrent.futures import ProcessPoolExecutor

import numpy as np

import tep

RANK = {"reproduced": 2, "partially_reproduced": 1, "not_reproduced": 0}
MAIN = ("t", "same index") + tep.MAIN
COMBOS = [MAIN] + [c for c in itertools.product(tep.TESTS, tep.BASELINES, tep.TRANSFORMS[:2], tep.CHANNELS,
                                              ["rules", "eye"]) if c != MAIN]
OUTSIDE = [c[:4] + ("pulse",) for c in COMBOS if c[4] == "rules"]     # round 1 with the pulse rule only
[... 233 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 26000 freedberg-2020.yaml | tail -c +1800
```

```
s -1.5 to +3 s around each pulse; -1 to +15 ms
#    removed and filled by cubic interpolation; down-sampled to 1000 Hz; channels with full-epoch
#    kurtosis above 5 removed (on average one per participant and condition, 0 to 3); whole-epoch
#    de-meaning; FastICA (symmetric, tanh) with automated rejection by tesa_compselect; 1-100 Hz
#    zero-phase Butterworth band-pass and 58-62 Hz band-stop; a second FastICA with components
#    rejected by hand by one author; baseline correction from -100 to -10 ms; average reference.
# M2 Hjorth transform of the data before the similarity analysis (Methods, Similarity analysis).
# M3 Similarity (Methods, Similarity analysis, equation 1). For each participant, an average of
#    50 randomly selected trials per condition; the point-to-point difference in each channel set to
#    +1 (increase) or -1 (decrease); at each ms the cosine between the two vectors of channels;
#    1000 random draws of trials, averaged. Within-condition repeatability uses two
#    non-overlapping sets of 50 active trials of one site. The six between-condition comparisons are
#    active M1-PPC, M1-DLPFC and PPC-DLPFC, and active-sham at M1, PPC and DLPFC.
# M4 Epochs compared (Methods, Statistical analyses). Baseline 1500 to 500 ms before the pulse,
#    response 15 to 1015 ms after it, one curve per participant.
# M5 Cluster test (Methods, Statistical analyses). A p-value at each time point; contiguous points
#    with p < 0.05 form a cluster, its size the summed p-values; 1000 permutations, each comparing two
#    random samples of twenty epochs drawn from the pooled baseline and response epochs and keeping
#    the largest cluster; clusters larger than 95% of these are kept. The Methods say twice that the
#    summed quantity is the p-value, so that is the test. A sum of p-values is small when the effect
[... 346 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +26000 freedberg-2020.yaml
```

```
d of
    about 17 to 19 ms, so this is how the number was taken. Open detail O6 applies. Reproduced when
    the mean is within tolerance under one combination of O1 to O6.
- id: fig6-m1-ppc-early-similarity
  statement: Responses to active M1 and active PPC stimulation are similar from 30 to 54 ms.
  source: Discussion, paragraph 1; Figure 6, Active M1-PPC
  quote: TEPs from active M1 TMS were similar to active PPC TEPs from 30–54 ms
  expected:
  - quantity: start of the first significant epoch, active M1-PPC
    value: 30
    tolerance: 3
    unit: ms
  - quantity: end of the first significant epoch, active M1-PPC
    value: 54
    tolerance: 5.4
    unit: ms
  criterion: Clusters as in fig6-common-epochs, for active M1-PPC. Reproduced when, under one
    combination of O1 to O5, the first significant cluster has both bounds within tolerance;
    partially reproduced when a significant cluster overlaps 30 to 54 ms with a bound
    outside its tolerance.
[... 92 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 28500 tep.py | tail -c +1900
```

```
of
  exactly 0 counts as a decrease, and the notebook reports how rare they are; the difference between samples t and t + 1 placed at t.
"""
import io
import json
import os
import time
import urllib.request

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")     # one thread per worker process

import numpy as np
import scipy.io
import scipy.linalg
import scipy.signal
import scipy.special
import scipy.stats

DATASET, TAG = "ds001849", "1.0.2"
CH = ("FP1 FP2 F3 F4 C3 C4 P3 P4 O1 O2 F7 F8 T7 T8 P7 P8 FZ CZ PZ IZ FC1 FC2 CP1 CP2 FC5 FC6 CP5 CP6 "
[... 613 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28400 tep.py; mkdir -p $TMPDIR; cat > $TMPDIR/dump.py <<'E'
import json
n=json.load(open('reproduce_freedberg_2020.ipynb'))
for i,c in enumerate(n['cells']):
    s=''.join(c['source']);print(f'=== [{i}] {c["cell_type"]}');print(s)
    t=''
    for o in c.get('outputs',[]):
        if 'text' in o: t+=''.join(o['text'])
        elif 'data' in o: t+='<'+','.join(o['data'])+'>'+''.join(o['data'].get('text/plain',''))
        else: t+=str(o)[:3000]
    if t: print('--- OUT');print(t)
E
python3 $TMPDIR/dump.py > $TMPDIR/nb.txt; wc $TMPDIR/nb.txt
```

```
ast, sum of p, sum of |statistic|, sign.
    """
    lab = np.where(p < alpha, np.sign(s), 0)
    edge = np.ones(lab.shape, bool)
    edge[:, 1:] = lab[:, 1:] != lab[:, :-1]
    i = np.flatnonzero(edge)
    sp, st = np.add.reduceat(p.ravel(), i), np.add.reduceat(np.abs(s).ravel(), i)
    j = np.r_[i[1:], lab.size] - 1
    ok = lab.ravel()[i] != 0
    n = lab.shape[1]
    return i[ok] // n, i[ok] % n, j[ok] % n, sp[ok], st[ok], lab.ravel()[i][ok]


def cluster_test(curve, test, baseline, rng, n_perm=1000):
    """The paper's cluster test on one comparison. curve: participants x 2000 (baseline, response).

    Every cluster of the response above baseline, with its size by both sums and whether each
    exceeds the 95th percentile of the largest cluster of 1000 random splits of the pooled epochs.
    """
    b, r = curve[:, :1000], curve[:, 1000:]
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 30000 paper/*.txt | tail -c +1900
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 29000 $TMPDIR/nb.txt
```

```
=== [0] markdown
# Reproducing Freedberg et al. (2020) from OpenNeuro ds001849

**Paper.** Freedberg M, Reeves JA, Hussain SJ, Zaghloul KA, Wassermann EM (2020). Identifying site- and
stimulation-specific TMS-evoked EEG potentials using a quantitative cosine similarity metric. *PLoS ONE* 15(1): e0216185.
[doi:10.1371/journal.pone.0216185](https://doi.org/10.1371/journal.pone.0216185). The claims file was written from the
version of record in PubMed Central (PMC6957143). The paper links no code.

**Dataset.** [OPENNEURO:ds001849](https://openneuro.org/datasets/ds001849/versions/1.0.2), snapshot 1.0.2,
doi:10.18112/openneuro.ds001849.v1.0.2. The paper names the accession number and no version. 1.0.2 is the most recent
snapshot, and its CHANGES file says that 1.0.1 and 1.0.2 only added the citation. Files are read at the addresses pinned
to the snapshot, into memory.

**What it holds.** Continuous 30-channel EEG at 5000 Hz of 20 participants in six recordings each: active and sham TMS over
left M1, left posterior parietal cortex (PPC) and right dorsolateral prefrontal cortex (DLPFC). This is all the paper's EEG,
so all 16 claims are tested and none is blocked.

**Method.** The labels M1 to M6 (methods) and O1 to O6 (details the paper leaves open, with the readings it allows) are those
of the opening comment of the claims file. The first reading of each open detail is the main one. Where a criterion says
"under one combination of O1 to O5", the outcome is the best of the 64 combinations; elsewhere it is that of the main one.
[... 392 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 57000 $TMPDIR/nb.txt | tail -c 28000
```

```
percentile of the largest cluster of 1000 permutations.")
for j, r in enumerate(RES[0][J.MAIN]):
    print(f"\n{NAMES[j]}: baseline mean {r['base_mean']:.3f}, crit sum of p {r['crit'][0]:.2f}, crit sum of |t| {r['crit'][1]:.1f}")
    big = sorted(r["clusters"], key=lambda c: -c["sum_stat"])[:5]
    for c in sorted(big, key=lambda c: c["start"]):
        print(f"   {c['start']:4d} to {c['end']:4d} ms  sum of p {c['sum_p']:.3f} {'KEPT' if c['by_p'] else '    '}   "
              f"sum of |t| {c['sum_stat']:7.1f} {'kept' if c['by_stat'] else ''}")
--- OUT
cluster tests in 5.0 min; 64 combinations of O1 to O5, main one ('t', 'same index', 'hjorth4', 'interp', 'rules')

Main combination. crit is the 95th percentile of the largest cluster of 1000 permutations.

M1: baseline mean -0.004, crit sum of p 0.32, crit sum of |t| 46.6
     15 to  277 ms  sum of p 0.097        sum of |t|  2198.7 kept
    281 to  290 ms  sum of p 0.046        sum of |t|    37.2 
    293 to  316 ms  sum of p 0.134        sum of |t|    81.0 kept
    319 to  334 ms  sum of p 0.088        sum of |t|    52.0 kept
    355 to  362 ms  sum of p 0.089        sum of |t|    22.9 

PPC: baseline mean 0.002, crit sum of p 0.25, crit sum of |t| 30.0
[... 371 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 85000 $TMPDIR/nb.txt | tail -c 28000
```

```
h other smoothing:", end=" ")
for n in (1, 3, 9, 15):
    s = np.stack([np.convolve(x, np.ones(n) / n, "same") for x in m])
    print(f"{n} ms", J.drop(s, ends)["a"][1:], end="; ")
print()
for lo, hi in ((60, 250), (100, 250), (80, 200), (80, 300)):
    o = []
    for x in m:
        y = np.convolve(x, np.ones(5) / 5, "same")
        i = np.arange(lo - 15, hi - 14)
        o.append(int(tep.RESP[i[np.argmin([x[q + 10] - x[q - 10] for q in i])]]))
    print(f"steepest fall searched from {lo} to {hi} ms: {o}, mean {np.mean(o):.0f}")
d = J.drop(m, ends)["a"][1]
print("Mean repeatability from 15 ms to the drop, and from there to the end:",
      [(round(float(x[:q - 15].mean()), 2), round(float(x[q - 15:e - 14].mean()), 2)) for x, q, e in zip(m, d, ends)])
own = CU[0][tep.MAIN][:, :3, 1000:]
print("Participants with lower repeatability at 170 to 200 ms than at 110 to 140 ms:", [int((own[:, j, 155:186].mean(1) < own[:, j, 95:126].mean(1)).sum()) for j in range(3)], "of", len(own))
--- OUT
End of significance used for the second part: summed statistic [334, 289, 425] ms; the paper's own ends 381, 318, 339 are also run.
(The test as written keeps no cluster for M1 and DLPFC, so it gives no end there.)
[... 324 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +85001 $TMPDIR/nb.txt
```

```
decide)
  main combination: partially_reproduced {'first': (29, 42)}
  64 combinations: {'partially_reproduced': 40, 'not_reproduced': 24}; variant outside the claims file, 32 combinations with the pulse rule only in round 1: {'partially_reproduced': 32}
  outcome under the five seeds: ['partially_reproduced', 'partially_reproduced', 'partially_reproduced', 'partially_reproduced', 'partially_reproduced']
  combinations of the 64 that give that outcome, by seed: [40, 50, 46, 35, 43]
  values under the five seeds, ('t', 'same index', 'hjorth4', 'interp', 'rules')
       partially_reproduced {'first': (29, 42)}
       partially_reproduced {'first': (29, 42)}
       partially_reproduced {'first': (29, 42)}
       partially_reproduced {'first': (29, 42)}
       partially_reproduced {'first': (29, 42)}

OUTCOME by the criterion (best of the 64 combinations): partially_reproduced

Pointwise p < 0.05 above baseline from 15 to 80 ms, main: [(16, 16), (29, 42), (49, 54), (59, 67), (69, 253)]

=== [39] markdown
## M1 and DLPFC differ until 112 ms

`fig6-m1-dlpfc-dissimilar-until-112`
[... 334 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t.py <<'E'
import sys; sys.path.insert(0,'.')
import numpy as np, scipy.stats as ss
import tep, judge as J
rng=np.random.default_rng(0)
A,B=rng.normal(.3,1,(20,1000)),rng.normal(0,1,(20,1000))
for t,f in (("t",lambda:ss.ttest_ind(A,B)),("paired t",lambda:ss.ttest_rel(A,B)),("rank-sum",lambda:ss.ranksums(A,B)),("signed-rank",lambda:ss.wilcoxon(A,B,mode="approx",axis=0))):
    s,p=tep.pointwise(A,B,t); r=f(); k=r.pvalue<.05
    print(t,"p agree",np.abs(p[k]-r.pvalue[k]).max(),(p<.05).sum()==k.sum())
# cluster test: strong + weak effect, smooth noise
def sm(x,n=15): return np.apply_along_axis(lambda v:np.convolve(v,np.ones(n)/n**.5,"same"),1,x)
c=sm(rng.normal(0,1,(20,2000))); c[:,1000:1200]+=5; c[:,1500:1520]+=.9
r=tep.cluster_test(c,"t","same index",np.random.default_rng(1)); print(r["crit"],[(x["start"],x["end"],round(x["sum_p"],3),x["by_p"],x["by_stat"]) for x in r["clusters"]])
fp=np.zeros(2)
for i in range(60):
    q=tep.cluster_test(sm(rng.normal(0,1,(20,2000))),"t","same index",np.random.default_rng(i),300)
    fp+=[any(x[z] for x in q["clusters"]) for z in J.SIZES]
print("null positive-only FWER by_p,by_stat",fp/60)
# ICA
S=rng.laplace(size=(6,60000)); M=rng.normal(size=(6,6)); a,u,it=tep.fastica(M@S); print("ICA",np.round(np.sort(np.abs(np.corrcoef(u@M@S,S)[:6,6:]).max(1)),3),it)
# draws
a,b=tep.draw(rng,101,True); print("overlap",(a*b).sum(),a.sum(1)[:2],(a>0).sum(1).max())
x=rng.normal(size=(5,30,8));y=rng.normal(size=(5,30,8));P=np.eye(30)
d=tep._cos(tep._signs(x,P),tep._signs(y,P)); e=(np.sign(x)*np.sign(y)).mean(1).sum(0); print("cos",np.abs(d-e).max())
try:
    pos=tep.positions(); P,i=tep.operator(np.setdiff1d(np.arange(30),[4]),"none","interp",pos); v=pos@[1,2,3.]; w=P@v[np.setdiff1d(np.arange(30),[4])]; print("interp C3",w[4],v[4]-v.mean())
    H,_=tep.operator(np.arange(30),"hjorth4","interp",pos); print("hjorth rowsum",np.abs(H.sum(1)).max())
except Exception as ex: print("pos",repr(ex))
# judge on paper's own Fig 6 epochs
k={3:[(33,54),(89,98),(116,158),(208,221),(230,262)],4:[(123,152),(228,246)],5:[(113,122),(127,136),(139,163),(215,234),(255,262)],6:[(54,67),(89,103),(108,157),(198,217),(230,262),(276,286)],7:[(19,31),(36,73),(78,92),(107,162),(191,200),(203,218),(223,243),(251,264),(266,287)],8:[(16,27),(44,75),(91,112),(116,157),(184,244)]}
for n in ("common_epochs","early","overlap","onsets","decay","m1_ppc","m1_dlpfc","conclusion"): print(n,getattr(J,n)(k))
print(J.duration({0:[(15,350),(359,381)],1:[(15,318)],2:[(15,290),(311,339)]}))
print(J.m1_dlpfc({4:[],5:[]}))
E
python3 $TMPDIR/t.py
cat > $TMPDIR/api.py <<'E'
import json,urllib.request
q='{snapshot(datasetId:"ds001849",tag:"1.0.2"){files(recursive:true){filename size directory id}} dataset(id:"ds001849"){snapshots{tag created}}}'
r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),{"content-type":"application/json","User-Agent":"python-client"})
d=json.load(urllib.request.urlopen(r,timeout=100))["data"];f=[x for x in d["snapshot"]["files"] if not x["directory"]]
print(len(f),sum(x["size"] for x in f)/1e9,d["dataset"]);print([x["filename"] for x in f if "/" not in x["filename"] or "sub-01" in x["filename"]])
import collections;print(collections.Counter(x["filename"].split(".")[-1] for x in f))
nb=open("/tmp/claude-1001/nb.txt").read();m=[x["id"].split("--")[-1].split(".")[0] for x in f if x["filename"].endswith((".set",".fdt"))];print("md5 in notebook",sum(k in nb for k in m),len(m))
E
python3 $TMPDIR/api.py
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/t.py", line 2, in <module>
    import numpy as np, scipy.stats as ss
ModuleNotFoundError: No module named 'numpy'
366 47.790431049 {'snapshots': [{'tag': '1.0.0', 'created': '2019-04-11T22:58:38.000Z'}, {'tag': '1.0.1', 'created': '2020-07-22T14:16:39.000Z'}, {'tag': '1.0.2', 'created': '2020-07-22T14:19:57.000Z'}]}
['CHANGES', 'dataset_description.json', '.gitattributes', 'task-tmseegrest_eeg.json', 'sub-01/eeg/sub-01_task-tmseegrest_acq-dlpfcactive_channels.tsv', 'sub-01/eeg/sub-01_task-tmseegrest_acq-dlpfcactive_eeg.fdt', 'sub-01/eeg/sub-01_task-tmseegrest_acq-dlpfcactive_eeg.set', 'sub-01/eeg/sub-01_task-tmseegrest_acq-dlpfcsham_channels.tsv', 'sub-01/eeg/sub-01_task-tmseegrest_acq-dlpfcsham_eeg.fdt', 'sub-01/eeg/sub-01_task-tmseegrest_acq-dlpfcsham_eeg.set', 'sub-01/eeg/sub-01_task-tmseegrest_acq-m1active_channels.tsv', 'sub-01/eeg/sub-01_task-tmseegrest_acq-m1active_eeg.fdt', 'sub-01/eeg/sub-01_task-tmseegrest_acq-m1active_eeg.set', 'sub-01/eeg/sub-01_task-tmseegrest_acq-m1sham_channels.tsv', 'sub-01/eeg/sub-01_task-tmseegrest_acq-m1sham_eeg.fdt', 'sub-01/eeg/sub-01_task-tmseegrest_acq-m1sham_eeg.set', 'sub-01/eeg/sub-01_task-tmseegrest_acq-ppcactive_channels.tsv', 'sub-01/eeg/sub-01_task-tmseegrest_acq-ppcactive_eeg.fdt', 'sub-01/eeg/sub-01_task-tmseegrest_acq-ppcactive_eeg.set', 'sub-01/eeg/sub-01_task-tmseegrest_acq-ppcsham_channels.tsv', 'sub-01/eeg/sub-01_task-tmseegrest_acq-ppcsham_eeg.fdt', 'sub-01/eeg/sub-01_task-tmseegrest_acq-ppcsham_eeg.set']
Counter({'tsv': 120, 'fdt': 120, 'set': 120, 'json': 2, 'gitattributes': 2, 'CHANGES': 1, 'datalad/config': 1})
md5 in notebook 240 240
```

**Agent calls Bash**

```bash
cd $TMPDIR && for f in tesa_compselect.m example_script_from_manual.m tesa_filtbutter.m tesa_interpdata.m; do curl -sSfL -m 60 -o ref_$f https://raw.githubusercontent.com/nigelrogasch/TESA/d9d088ee0c6a4cbec1013b374321350a6a3885c1/$f || echo fail $f; done; grep -n "tesa_compselect\|tesa_fastica\|filtbutter\|interpdata" ref_example*; grep -n -i "thresh\|tmsMuscleWin\|FreqIn\|zscore\|nextpow2" ref_tesa_compselect.m | head -120; grep -n "butter(" ref_tesa_filt*
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
sed -n 365,402p $TMPDIR/ref_tesa_compselect.m; sed -n 420,436p $TMPDIR/ref_tesa_compselect.m; sed -n 470,512p $TMPDIR/ref_tesa_compselect.m; sed -n 66,90p $TMPDIR/ref_tesa_filtbutter.m; python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip -q install --cache-dir $TMPDIR/pc numpy scipy mne 2>&1 | tail -3; $TMPDIR/v/bin/python $TMPDIR/t.py
```

```
%Number of components to consider
        if isempty(options.comps)
            comps = size(EEG.icaweights,1);
        else
            comps = options.comps;
        end

    for compNum =1:comps

        %##########
        %Output the data

        %Calculates time course
        temp = compTimeCourse{1,compNum};
        temp = squeeze(temp(1,:,:));

        %Calculates FFT (uV/Hz)
        T = 1/EEG.srate;             % Sample time
        L = size(EEG.times,2);       % Length of signal
        NFFT = 2^nextpow2(L);        % Next power of 2 from length of y
[... 127 more lines not kept]
```

**Agent**

**Round 1 verification: Freedberg et al. (2020), ds001849 v1.0.2**

## A. Outcomes

All 16 claims were tested. My count is 5 reproduced, 8 partially reproduced and 3 not reproduced. Outcomes use the test as written (M5, summed p) and the claims file's rule on which combinations count.

| Claim | Outcome | Reason |
|---|---|---|
| fig1-active-amplitude | partially_reproduced | Main reading (a) gives 13.0, 12.4 and 25.9 uV against 13.9, 12.9 and 23.0. M1 and PPC are within 10%; DLPFC is too high. No O4/O5 reading gets all three (cell 14). |
| fig1-sham-lower-amplitude | partially_reproduced | Sham is below active at every site in every reading. The main values, 9.4, 10.7 and 15.9 uV, are all below tolerance (cell 16). All three fit only under the pulse-only ICA reading, which does not decide. |
| fig4-topographies-converge | reproduced | Mean map correlation is 0.06, 0.00 and 0.04 at 20, 40 and 60 ms, 0.87 at 80 ms, and 0.92 to 0.93 at 100 to 200 ms. All readings agree (cell 18). The measure is the claims file's assumption. |
| fig5-repeatability-peaks-early | reproduced | Maxima are at 22, 20 and 19 ms. All 8 O3 to O5 readings and all five seeds agree (cell 20). |
| fig5-repeatability-duration | not_reproduced | As written, M1 and DLPFC keep no cluster and PPC starts at 244 ms; 64 of 64 combinations fail (cell 22). The summed-statistic variant starts at 15 ms at all sites, ending at 334, 289 and 425 ms, which would be partial. |
| fig5-repeatability-drop | reproduced | Reading (a) gives 129, 146 and 135 ms, mean 136.7, and holds in all 8 O3 to O5 readings (cell 24). It rests on the claims file's own search window. |
| fig6-common-epochs | partially_reproduced (very weak) | The main combination has no common epoch. One of 64 has one, at 97 to 138 ms, overlapping 126 to 152 (cell 26). |
| fig6-rise-onsets | partially_reproduced (very weak) | The same single combination gives a first onset of 85.3 ms, within 90 ± 14. There is no second epoch (cell 28). |
| fig6-early-similarity-by-comparison | not_reproduced | Significant ms in the main combination are 12, 0, 0, 0, 17, 0. The two named comparisons are absent, but so are two of the other four (cell 30). All five seeds agree on the outcome. |
| fig6-no-common-early-epoch | partially_reproduced | No time point has all six. The maximum is 1 and the mean 0.44 (or 1.0), against 4 and 2 (cell 32). |
| fig6-first-onset-by-comparison-type | partially_reproduced (weak) | 13 of 64 combinations have active-sham earlier than active-active; none has both means in tolerance. The main combination has no onset for two comparisons (cell 34). |
| fig6-similarity-decay | reproduced (weak) | Means are 264 and 266 ms in 2 of 64 combinations (cell 36). The combination shown passes under only one of five seeds, and its ends run from 205 to 324 ms. |
| fig6-m1-ppc-early-similarity | partially_reproduced (weak) | 8 of 64 combinations have a first cluster overlapping 30 to 54 ms, e.g. 48 to 232. The main combination starts at 69 ms (cell 38). |
| fig6-m1-dlpfc-dissimilar-until-112 | reproduced (weak) | 6 of 64 combinations start at 101 to 108 ms, against a lower limit of 100.8 (cell 40). The main combination keeps no cluster. Its pointwise effect starts at 59 ms, and the summed statistic keeps that cluster. |
| hjorth-does-not-change-results | partially_reproduced | 2 of 4 outcomes match with and without the transform, for both O3 readings (cell 42). |
| early-components-site-specific | not_reproduced | The main combination has no point common to all six, early or late (cell 44). The summed-statistic variant would give reproduced (43 late ms, 0 early). |

**Blocked claims:** the notebook treats none as blocked, and I agree. The archive's API lists 366 files (47.8 GB), including 120 `.set` and 120 `.fdt` files. All 240 of their checksums match those printed in cell 5.

**Chance level:** the paper states none for a selection. The notebook's similarity baselines are about 0, as expected.

## B. Problems

1. **[affects a conclusion] The review by eye was only partly applied (`by_eye`, cell 3).**
   - 44 of its 185 entries (24%) were "not found again", so those components kept their rule label. The prose in cell 4 does not mention this.
   - At the first seed, every combination giving "partial" for fig6-common-epochs, fig6-rise-onsets and fig6-m1-ppc-early-similarity uses this reading. Without it, all three would be not_reproduced.

2. **[affects a conclusion] The summed-p test cannot keep strong clusters (`cluster_test`, M5).**
   - M1 repeatability from 15 to 277 ms has a smallest p of 7e-22 and is dropped. My synthetic strong effect was also dropped by summed p and kept by the summed statistic.
   - The notebook follows the claims file and discloses this. The "not reproduced" results for fig5-repeatability-duration and early-components-site-specific therefore reflect the wording of the Methods, not absent effects.

3. **[affects a conclusion] The claims file's O5 omits a reading the paper supports.**
   - The Methods say round 1 removed "large pulse-related artifacts" and round 2 the small ones left. I checked TESA's example script at the cited commit: only the TMS-muscle rule is on in round 1, and all rules are on in round 2.
   - The main reading instead rejects 1650 of 3466 round-1 components, against 122 by the pulse rule alone.
   - Cell 46 shows that 5 claims change. Sham amplitude, early similarity and no common early epoch become reproduced. The drop and M1-DLPFC become partial.
   - Not letting it decide is defensible, because it was proposed after the sham amplitudes were known. The write-up should say these five outcomes depend on it.
   - It does not uniformly help the paper. With the summed statistic, 30 of 32 combinations then have a point before 80 ms common to all six.

4. **[affects a conclusion] Best-of-64 selection has no allowance for multiplicity (`show`, "any").**
   - The criteria call for it, so the outcomes stand. However, similarity-decay (2 of 64), M1-DLPFC (6), common-epochs (1) and rise-onsets (1) rest on a few combinations.
   - Which combination passes also changes with the seed. These outcomes need the counts beside them.

5. **[does not affect a conclusion] `judge.m1_dlpfc` gives "partial" when there is no cluster at all.** The criterion's partial case presumes a start outside tolerance. This inflates the 45 "partial" combinations and labels the main one partial.

6. **[does not affect a conclusion] `drop` takes its "end of significance" from the non-deciding summed statistic (cell 24).** This is disclosed, and the paper's own ends give the same outcomes.

7. **[does not affect a conclusion] Cell 11's text is stale.** It says 0.091 against 0.35 needed; cells 10 and 22 print 0.097 against 0.32.

8. **[does not affect a conclusion] The kurtosis rule is an assumption.** The z score removes 1.12 channels on average, 0 to 4, against the paper's 1, 0 to 3. It is stated and reasonable, since raw kurtosis removes up to 22. Similarity was not run under raw kurtosis.

9. **[does not affect a conclusion] The `tep.py` docstring says a zero difference counts as a decrease, while the claims file says 0.** None occurred in the draws checked.

**Checks that passed**
- The four pointwise tests match SciPy, and the cosine matches direct calculation.
- FastICA recovers known sources, and the split-half draws do not overlap.
- Spline interpolation recovers a smooth field.
- On null data, the summed-p test kept an above-baseline cluster in 2 of 60 runs.
- The `judge.py` functions I ran on the epochs read off Figures 5 and 6 return "reproduced". I did not run `rises`, `drop`, `peak` or the Figure 1 and 4 functions this way.
- The TESA thresholds, component rules and filter order match the cited commit.
- I found no train/test leakage issue, and the units are consistent.

## C. What I could not check

- **Whether the review by eye was done before any similarity was computed**, and whether its choices are sound. Maps, time courses and spectra of the reviewed components, plus a list of the 44 lost entries by recording, would allow this.
- **How far the lost entries matter.** Rerunning the "eye" combinations with all 185 applied would settle problem 1.
- **Whether the saturated electrodes were removed** (sub-05, sub-10, sub-18, sub-19). The notebook does not print the removed channel names per recording.
- **Whether M1 and PPC, or active and sham, are correctly labelled.** The artifact check supports only the hemisphere. Artifact size per electrode and condition would help.
- **Cleaning quality for single participants.** Per-participant average waveforms before and after each ICA round would show it.
- **The authors' choices.** Their rejected components, pointwise test, Hjorth neighbours and true cluster statistic are not in the paper or the archive, so no notebook output could supply them.

I did not download the dataset or re-run the notebook, and I judged the figures from their printed values, not the images.

## End of run

18 turns, 2 minutes, $1.34 at API prices, result: success.
