# camp-2013 · verifier-1 · run 51928520154

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -size +0 | grep -v '^./\.' | head -100 | xargs ls -la; cat claims* */claims* 2>/dev/null
```

```
Exit code 2
-rw-r--r-- 1 runner runner   49606 Dec 26 09:38 ./camp-2013.yaml
-rw-r--r-- 1 runner runner 4184013 Dec 26 09:48 ./paper/10.12688-f1000research.2-127.v1.pdf
-rw-r--r-- 1 runner runner   61186 Dec 26 09:48 ./paper/10.12688-f1000research.2-127.v1.txt
-rw-r--r-- 1 runner runner   38016 Dec 26 09:38 ./pct.py
-rw-r--r-- 1 runner runner 1165873 Dec 26 09:38 ./reproduce_camp_2013.ipynb
```

**Agent calls Bash**

```bash
head -c 28000 camp-2013.yaml
```

```
# Claims for de Camp (2013), F1000Research 2:127, doi:10.12688/f1000research.2-127.v1.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md. The data were not looked at.
#
# Text read: the version of record, version 1 (PDF text, with pages 8, 9, 10, 12 and 13 viewed for
# Table 1 and Figures 5, 6, 7, 9, 10 and 11). The paper has no supplement and links no analysis code.
# It names two deposits: the Spike2 recordings (figshare 695021) and the confocal images (figshare
# 695020).
#
# Data the paper describes. Seven forager honeybees (Apis mellifera). Single-electrode intracellular
# recordings at the lateral margin of the alpha lobe, 20 000 Hz, Spike2 and CED Micro 1401, with
# Neurobiotin filling. Seven recordings of dye-coupled Protocerebro Calycal Tract (PCT) neurons are
# analysed, named by bee and hemisphere (ri right, le left). Units and total time from Figure 5:
#   A n90127ble 2 units, 238 s; B n90122bri 2 units, 381 s; C n90127le 2 units, 184 s;
#   D n90122ri 3 units, time not printed; E n90120ri 4 units, time not printed;
#   (rho and p of the 1 s bins in Table 1 imply about 450 bins for D and 212 for E);
#   F n90127ri 5 units, 136 s; G n80108 (N80108ri in Table 1) 5 units, 546 s.
# An eighth recording is of one singly stained PCT neuron without calycal arborizations (Figures 2
# and 11). Stimuli: odours and light for 4 s, touch and sugar water on the antennae; the order in each
# recording is in the legend of Figure 5.
[... 690 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 camp-2013.yaml
```

```
ment: Synchrony on both timescales is rare, found in two unit pairs.
  source: Results, paragraph 2; Table 1, first row
  quote: In two cases, synchronous unit pairs were observed on both the short and the longer
    timescale
  expected:
  - quantity: unit pairs synchronous on both timescales, of 32
    value: 2
    tolerance: 0.2
  criterion: Classes and counts as in table1-antisynchrony-both-most-frequent. Reproduced when the
    count matches. Run under readings s1 and s2; if they differ, s1 is adopted as an assumption.
  depends_on:
  - table1-long-timescale-rho
  - table1-short-timescale-rho
- id: fig6-7-11-spikelet-amplitude
  statement: Spikes in dye-coupled PCT neurons are small (about 10 mV, called spikelets), and much
    smaller than the spikes of the singly stained PCT neuron.
  source: Results, paragraph 1; Figures 6C, 7F and 11C and the legend of Figure 11
  quote: In comparison to the single stained PCT neuron, mentioned beforehand, the spike
    amplitudes of dye-coupled PCT neurons were ... low (about 10 mV, Figures 6, 7) and therefore
    called “spikelets”
[... 268 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29500 paper/*.txt
```

**Agent calls Bash**

```bash
tail -c +29501 paper/*.txt | head -c 22000
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 29000 pct.py
```

```
"""Loading and measures for the Spike2 recordings of de Camp (2013), figshare 695021, version 5.

Where each parameter comes from:

- SON format: the files are Spike2 32-bit `.smr` files. They are read into memory and parsed here (block
  chains, waveform, marker and text channels), as the common readers need a file on disk.
- Filter: "high pass 220 Hz, transition gap 150 Hz, in most cases" (Methods, Spike sorting and statistics);
  100 Hz and 50 for n90127le and n90127ri (legends of Figures 6 and 7). Spike2 left the author's own filtered
  channel in every file as a deleted channel; it is used for the other recordings.
- Threshold: "a continuous threshold" (Methods), with no value in the text. Figure 6C prints 1.32 (n90127le)
  and Figure 7F prints 2.14 (n90127ri) on the threshold line; these are used. ASSUMPTION for the others: the
  deepest valley of the histogram of peak heights, between the noise and the spikes.
- Waveform window: 1 ms before to 1 ms after the peak. The one stored sort (deleted channel nw-2 of n80117li)
  has 10 samples at 5000 Hz with 5 before the trigger, which is this window.
- Principal components: three (Methods; legend of Figure 4). Waveforms are shifted to their interpolated peak
  first, a standard step that removes sampling jitter.
- Clusters: the method is not given. ASSUMPTION: k-means on the three components, the nearest counterpart of
  template matching (each spike goes to the nearest mean shape). Variants: normal mixtures (Spike2's other
  clustering method) and k-means on the peak-to-trough height alone.
- "Only separated scatterplots in the 3D space have been used as different units" (Methods): `separation`.
[... 599 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 pct.py; python3 - <<'E'
import json
nb=json.load(open('reproduce_camp_2013.ipynb'))
s=''
for i,c in enumerate(nb['cells']):
    s+=f"\n=== [{i}] {c['cell_type']}\n"+''.join(c['source'])
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[])) or str(o.get('evalue',''))
        s+="\n--- OUT\n"+t+(' <IMG>' if 'image/png' in o.get('data',{}) else '')
import os
open(os.environ['TMPDIR']+'/nb.txt','w').write(s);print(len(s), os.environ['TMPDIR'])
E
```

```
03, -0.57, 0.057),
    "N90127ri u1u5": (0.36, 0.036, -0.25, 0.025),
    "N90120ri u1u4": (0.36, 0.036, -0.84, 0.084),
    "N80108ri u1u4": (0.42, 0.042, -0.27, 0.027),
    "N80108ri u2u5": (0.56, 0.056, -0.18, 0.018),
    "N80108ri u3u5": (0.28, 0.028, -0.54, 0.054),
    "N90127ri u1u2": (-0.44, 0.044, 0.56, 0.056),
    "N90127ri u2u5": (-0.71, 0.071, 0.19, 0.019),
    "N90127ri u3u5": (-0.16, 0.016, 0.23, 0.023),
    "N90120ri u3u4": (-0.56, 0.056, 0.31, 0.031),
    "N80108ri u1u3": (-0.5, 0.05, 0.18, 0.018),
    "N80108ri u4u5": (-0.47, 0.047, 0.56, 0.056),
    "N90127ble u1u2": (-0.53, 0.053, -0.61, 0.061),
    "N90127ri u2u4": (-0.58, 0.058, -0.42, 0.042),
    "N90122bri u1u2": (-0.59, 0.059, -0.23, 0.023),
    "N90120ri u2u3": (-0.59, 0.059, -0.72, 0.072),
    "N90120ri u1u3": (-0.75, 0.075, -0.42, 0.042),
    "N80108ri u1u5": (-0.36, 0.036, -0.45, 0.045),
    "N80108ri u2u4": (-0.65, 0.065, -0.45, 0.045),
    "N80108ri u3u4": (-0.75, 0.075, -0.66, 0.066),
[... 145 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 $TMPDIR/nb.txt
```

```
=== [0] markdown
# Reproducing de Camp (2013) from figshare 695021

**Paper.** de Camp NV (2013). Antisynchronous spike patterns in dye coupled GABAergic feedback neurons in the brain of the honeybee *Apis mellifera*.
*F1000Research* 2:127. [doi:10.12688/f1000research.2-127.v1](https://doi.org/10.12688/f1000research.2-127.v1). The claims file was written from the version of
record, version 1.

**Dataset.** [FIGSHARE:695021](https://doi.org/10.6084/m9.figshare.695021.v5), version 5: eight Spike2 recordings. The paper cites the item without a version. Version 5 is
the latest; the other version the archive lists, 4, has the same files. The MD5 of each file is printed below and checked as it is read.

**Outside input.** The paper's confocal images, [figshare 695020, version 3](https://doi.org/10.6084/m9.figshare.695020.v3), for the two claims on staining.

**What decides most outcomes.** The deposit has no sorted spikes and the paper gives no thresholds or templates, so the recordings are sorted again. Every claim on units
rests on that sort, and is run again with other sorts.

| Claim | Status |
|---|---|
| `fig3-dye-coupling` | blocked |
| `fig8-gaba-colocalization` | tested |
| `fig5-multiple-units` | tested |
[... 395 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/nb.txt | head -c 29000
```

```
kes, N90127ri=recs["N90127ri"].spikes(kind="stored"))
    elif scale != 1:
        s = {n: recs[n].spikes(scale) for n in COUPLED}
    return name, pct.evaluate(recs, s, method, SEEDS[k])


with ProcessPoolExecutor(4) as pool:
    variants = dict(pool.map(variant, VARIANTS.items()))
units, T, outcomes, outcomes_s2, off = variants["main"]
print("spikes per unit:", {n: [len(t) for t in u.values()] for n, u in units.items()})
print("\nRMS difference from the rows of Figure 5 (Hz), and the total spikes, by variant")
print(pd.DataFrame({k: {**v[4], "spikes": sum(len(t) for u in v[0].values() for t in u.values())} for k, v in variants.items()}).T.round(1).to_string())
--- OUT
spikes per unit: {'N90127ble': [3488, 2984], 'N90122bri': [2650, 12457], 'N90127le': [2481, 3734], 'N90122ri': [438, 444, 522], 'N90120ri': [1708, 1494, 4019, 3444], 'N90127ri': [1062, 851, 859, 127, 214], 'N80108ri': [3452, 2155, 2304, 2362, 2074]}

RMS difference from the rows of Figure 5 (Hz), and the total spikes, by variant
                 N90127ble  N90122bri  N90127le  N90122ri  N90120ri  N90127ri  N80108ri   spikes
main                   8.3        8.8      14.8       3.0       7.2       5.0       4.7  55323.0
seed 1                 8.3        8.7      14.6       3.0       7.2       5.0       4.7  55323.0
seed 2                 8.3        8.7      14.8       3.0       7.2       5.0       4.7  55323.0
[... 465 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58001 $TMPDIR/nb.txt
```

```
3: highest 0.1 s bin 22.0 Hz
unit 4: highest 0.1 s bin 6.0 Hz
unit 5: highest 0.1 s bin 6.0 Hz

--- OUT
<Figure size 1800x360 with 10 Axes> <IMG>
--- OUT
r1 change (Hz) by unit {1: 17.35, 2: 6.05, 3: -7.2, 4: -1.2, 5: -1.5} | unit 4 spikes per s during, summed 0.0 | units as stated 4 of 5
r2 change (Hz) by unit {1: 26.6, 2: 13.3, 3: -2.8, 4: -1.2, 5: -0.5} | unit 4 spikes per s during, summed 0.0 | units as stated 4 of 5
-> partially_reproduced
by variant: {'main': 'partially_reproduced', 'seed 1': 'partially_reproduced', 'seed 2': 'partially_reproduced', 'seed 3': 'partially_reproduced', 'seed 4': 'partially_reproduced', 'mixture': 'partially_reproduced', 'height only': 'partially_reproduced', 'threshold x0.85': 'reproduced', 'threshold x1.15': 'partially_reproduced', 'height, x0.85': 'reproduced', 'height, x1.15': 'partially_reproduced', '220 Hz n90127ri': 'not_reproduced'}

=== [49] markdown
## Trends over the five trials (Figure 7A, 7B, 7E)

Claim `fig7-response-trends-over-trials`.

> The unit1 response, with a phasic and a tonic component, decreases from trial 1–5 (Figure 7A). Unit2 also had a phasic and tonic component but the response strength was more or less constant along trials ... Unit5’s response increased in strength from trial 1-5 and is purely phasic
=== [50] code
o, d = outcomes["fig7-response-trends-over-trials"]
[... 310 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,base64,os
nb=json.load(open('reproduce_camp_2013.ipynb'))
for i,c in enumerate(nb['cells']):
    for k,o in enumerate(c.get('outputs',[])):
        p=o.get('data',{}).get('image/png')
        if p:
            f=f"{os.environ['TMPDIR']}/c{i}_{k}.png";open(f,'wb').write(base64.b64decode(p));print(f)
E
curl -s https://api.figshare.com/v2/articles/695021/versions/5 | python3 -c "
import json,sys;d=json.load(sys.stdin);print(d['title'],d['description'][:1500]);[print(f['id'],f['name'],f['size']) for f in d['files']]"
curl -s https://api.figshare.com/v2/articles/695020 | python3 -c "
import json,sys;d=json.load(sys.stdin);print(d['title'],d['version'],d['description'][:1500]);[print(f['id'],f['name'],f['size']) for f in d['files']]"; ls docs 2>&1
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
python3 -c "import fsspec,sklearn,scipy,yaml,numpy" 2>&1 || (python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip -q install fsspec scikit-learn scipy pyyaml numpy aiohttp 2>&1 | tail -3)
PY=python3; [ -x $TMPDIR/v/bin/python ] && PY=$TMPDIR/v/bin/python
cat > $TMPDIR/t.py <<'E'
import sys;sys.path.insert(0,'.')
import numpy as np,yaml,pct
y=yaml.safe_load(open('camp-2013.yaml'))
print(len(y['claims']))
for c in y['claims']:
    if c['id'] in('table1-long-timescale-rho','table1-short-timescale-rho'):
        E=pct.EXPECTED['l' if 'long' in c['id'] else 's']
        print(c['id'],len(c['expected']),[e['quantity'] for e in c['expected'] if E[e['quantity'].split(',')[0]]!=(e['value'],e['tolerance'])])
print(pct.classes({k:(v[0],) for k,v in pct.TABLE1.items()},{k:(v[2],) for k,v in pct.TABLE1.items()}))
r=np.random.default_rng(0)
def test(cs,ns,sd=1):
    pc=np.vstack([r.normal(c,sd,(n,3)) for c,n in zip(cs,ns)])
    s=dict(pc=pc,height=pc[:,0])
    return {m:pct.separated_units(s,m,1,most=5) for m in('kmeans','mixture')}
for d in (0,2,3,4,5,6,8):
    a=test([(0,0,0),(d,0,0)],[3000,3000]);b=test([(0,0,0),(d,0,0)],[5000,300]);c=test([(0,0,0),(d,0,0),(0,d,0)],[2000,2000,500])
    print('d',d,'equal',{m:v[0] for m,v in a.items()},'unequal',{m:v[0] for m,v in b.items()},'3cl',{m:v[0] for m,v in c.items()})
# s1 with counts
n={1:100,2:60,3:30}
u={k:np.sort(r.uniform(1,100,v)) for k,v in n.items()}
print(pct.rho(u,100,'s1'))
# joint-zero mask effect on long rho
for frac,D in ((9.6,184),(8.6,458)):
    out=[]
    for _ in range(200):
        a,b=r.poisson(13*r.gamma(2,.5,D)),r.poisson(20*r.gamma(2,.5,D))
        from scipy.stats import spearmanr
        k=r.choice(D,round(frac)+4,replace=False);a2,b2=a.copy(),b.copy();a2[k]=a2[k]*.3//1;b2[k]=b2[k]*.3//1
        out.append(spearmanr(a2,b2)[0]-spearmanr(a,b)[0])
    print('mask shift',np.mean(out))
# best common longest counts implied by table
from scipy.optimize import differential_evolution
def s1c(cn):
    L=max(cn); return {(i+1,j+1):None for i in range(len(cn)) for j in range(i+1,len(cn))}
def rh(cn):
    cn=[int(round(x)) for x in cn];L=max(cn)
    from scipy.stats import spearmanr
    X=np.array([np.r_[np.arange(1,c+1),np.zeros(L-c)] for c in cn]).T
    R=spearmanr(X)[0]; return R if np.ndim(R) else np.array([[1,R],[R,1]])
for name,k,mine in (('N90120ri',4,[1708,1494,4019,3444]),('N90127ri',5,[1062,851,859,127,214]),('N80108ri',5,[3452,2155,2304,2362,2074]),('N90122ri',3,[438,444,522])):
    T={(int(p[-3])-1,int(p[-1])-1):v[0] for p,v in pct.TABLE1.items() if p.startswith(name)}
    f=lambda c:max(abs(rh(np.array(c)*400)[a,b]-v) for (a,b),v in T.items())
    q=differential_evolution(f,[(.03,1)]*k,seed=1,maxiter=60,popsize=12)
    print(name,'maxerr',round(q.fun,3),'paper-implied fraction of longest',np.round(q.x/max(q.x),2),'notebook',np.round(np.array(mine)/max(mine),2))
E
$PY $TMPDIR/t.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c17_1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c20_1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c64_1.png"
}
```

**Agent calls Bash**

```bash
python3 -c "
import fitz,os
d=fitz.open('paper/10.12688-f1000research.2-127.v1.pdf')
for p in (8,9,10,12): d[p-1].get_pixmap(dpi=130).save(os.environ['TMPDIR']+f'/p{p}.png')
" || (which pdftoppm && pdftoppm -r 130 -f 8 -l 12 -png paper/*.pdf $TMPDIR/p); ls $TMPDIR
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import fsspec,sklearn,scipy,yaml,numpy
ModuleNotFoundError: No module named 'fsspec'

[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
27
table1-long-timescale-rho 32 []
table1-short-timescale-rho 32 []
{('syn', 'syn'): 2, ('syn', 'anti'): 7, ('anti', 'syn'): 6, ('anti', 'anti'): 8, ('none', 'anti'): 4, ('anti', 'none'): 4, ('none', 'syn'): 1}
d 0 equal {'kmeans': 1, 'mixture': 1} unequal {'kmeans': 1, 'mixture': 1} 3cl {'kmeans': 1, 'mixture': 1}
d 2 equal {'kmeans': 1, 'mixture': 1} unequal {'kmeans': 1, 'mixture': 1} 3cl {'kmeans': 1, 'mixture': 1}
d 3 equal {'kmeans': 1, 'mixture': 1} unequal {'kmeans': 1, 'mixture': 1} 3cl {'kmeans': 1, 'mixture': 1}
d 4 equal {'kmeans': 2, 'mixture': 2} unequal {'kmeans': 1, 'mixture': 1} 3cl {'kmeans': 2, 'mixture': 2}
d 5 equal {'kmeans': 2, 'mixture': 2} unequal {'kmeans': 2, 'mixture': 2} 3cl {'kmeans': 3, 'mixture': 3}
d 6 equal {'kmeans': 2, 'mixture': 2} unequal {'kmeans': 2, 'mixture': 2} 3cl {'kmeans': 3, 'mixture': 3}
d 8 equal {'kmeans': 2, 'mixture': 2} unequal {'kmeans': 2, 'mixture': 2} 3cl {'kmeans': 3, 'mixture': 3}
{'u1u2': (-0.5210506556002126, 2.732727616311612e-08), 'u1u3': (-0.7440255763478472, 7.377634762483658e-19), 'u2u3': (0.14916870399857457, 0.13854431773828552)}
mask shift 0.10733269990175413
[... 5 more lines not kept]
```

Result: no output.

Result: no output.

Result: no output.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
$TMPDIR/v/bin/pip -q install pymupdf 2>&1 | grep -v notice; $TMPDIR/v/bin/python -c "
import fitz,os
d=fitz.open('paper/10.12688-f1000research.2-127.v1.pdf')
for p in (8,12): d[p-1].get_pixmap(dpi=120).save(os.environ['TMPDIR']+f'/p{p}.png')
"
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p8.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p12.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c48_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c58_1.png"
}
```

Result: no output.

**Agent**

**Verifier report, round 1: de Camp (2013), camp-2013**

The claims file has 27 claims. The notebook tests 25 and blocks 2.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| fig3-dye-coupling | blocked (data_missing) | The image deposit has 5 cases (cell 74). It has no list of injections and no folder for the singly stained neuron. See B12 for the part that could be tested. |
| fig8-gaba-colocalization | reproduced (rests on an assumption) | 4 of 5 cases at ratio limits 1.2 to 1.5, but 3 of 5 at 1.75 and 2 (cell 72). |
| fig5-multiple-units | not_reproduced (rests on an assumption) | Separated units are 1, 2, 1, 1, 1, 3, 1, total 10 against 23. Only N90122bri matches, and five recordings have fewer than two (cell 16). |
| fig5-antisynchrony-every-recording | partially_reproduced | 6 of 7 recordings under s1 and 5 of 7 under s2. N90122ri has none (cell 26). |
| table1-long-timescale-rho | not_reproduced | 5 of 32 within tolerance, 25 of 32 with the same sign. No variant exceeds 7 (cell 22). |
| table1-short-timescale-rho | not_reproduced | 3 of 32 under s1, 1 of 32 under s2 (cell 24). |
| table1-short-antisynchrony-rule | not_reproduced | s1 gives 16 antisynchronous, 14 synchronous and 16 negative. Partial needs more than 16 negative, so it misses by one pair (cell 28). s2 alone would give partial. |
| table1-antisynchrony-both-most-frequent | partially_reproduced | Most frequent, with 10 pairs instead of 8; the next combination has 8 (cell 30, s1). |
| table1-opposite-signs | not_reproduced | 1 and 1 against 7 and 6 (cell 32). |
| table1-one-timescale-only | partially_reproduced | 1, 5, 1 against 4, 4, 1. Only the single-pair count matches (cell 34). |
| table1-synchrony-both-rare | not_reproduced | 5 pairs against 2 (cell 36). |
| fig6-7-11-spikelet-amplitude | partially_reproduced | All units are below the single neuron. On peak minus baseline, (a) fails (median 7.0, mean 8.0 mV) and (b) fails (n80108 at 43 mV) (cell 38). See B5. |
| fig11-single-neuron-one-unit | reproduced | One unit fires throughout; the 50 set-aside events lie at 24.8 to 58.5 s, inside the 150 s limit (cell 40). See B6. |
| fig6-no-odour-response | reproduced | Both units are inside the pre-stimulus range under r1 and r2 (cell 44). The test is weak: unit 2's range is 0.5 to 31 Hz. |
| fig6-unit2-rate-increases | partially_reproduced | 2.5, 0.5, 2, 15.5, 31 Hz: trial 5 exceeds trial 1, but the rate drops from trial 1 to 2 (cell 46). |
| fig7-units-respond-differently | partially_reproduced | 4 of 5 units behave as stated; unit 5 does not increase (-1.5 and -0.5 Hz) (cell 48). |
| fig7-response-trends-over-trials | reproduced (fragile) | Both r2 readings meet the criterion; r1 gives partial and not reproduced (cell 50). See B7. |
| fig7c-unit3-suppression | reproduced (fragile) | The outside rate grows from 3 to 18.5 Hz. Silence holds only under reading (b): 0.93 Hz against a limit of 1.0 Hz (cell 52). |
| fig7-phasic-tonic | partially_reproduced | Conditions 1 and 3 hold; unit 5 has no positive phasic part (cell 54). |
| fig7d-unit4-when-others-quiet | partially_reproduced | Mean 8.8 against 24.0 Hz, but 2 of 19 bins lie above the mean (cell 56). |
| fig9-antagonistic-linalool | not_reproduced | Both units increase under r1 and r2, in every trial (cell 58). Swapping the unit order cannot change this. The paper's own Figure 9B also shows unit 2 rising. |
| fig9-other-odours | not_reproduced | Heptanal: unit 2 rises (+14.75, +31 Hz). Hexanol: opposite signs (cell 60). |
| fig9-unit2-lower-baseline-higher-peak | partially_reproduced | The baseline is lower (11.4 against 14.8 Hz), but the peaks tie exactly at 35.56 Hz (cell 62). |
| fig10-unit2-multisensory | partially_reproduced | By the file's markers only odour and light can be tested, and both rise. The criterion's literal wording (legend order) gives reproduced (cell 64). See B1. |
| fig10-unit1-first-sugar-only | partially_reproduced | The first trial has the most spikes (256, then 188). The file labels that stimulus linalool, so a sugar response is not shown (cell 66). In legend order it is reproduced. See B1. |
| fig10-opposite-rate-trends | reproduced | Reading (b): unit 2 rises (+1.38, +1.32) and unit 1 falls (-0.94, -0.65) (cell 68). |
| fig9-10-oscillatory-activity | blocked (methods_underspecified) | The paper gives no measure or test. The notebook draws the rasters but states no defensible measure. |

The paper states no chance level for any selection.

## B. Problems

1. **[affects a conclusion]** Stimulus identity in n90122b is handled inconsistently (cells 63 to 66; `by_marker`, `valve`, `fig10_first`).
   - The multisensory criterion says "Traces 1 to 18 in the order of the legend". The notebook uses the file's markers instead, which changes reproduced to partially reproduced.
   - For `fig10-unit1-first-sugar-only` it keeps the legend order, although it prints that the "first sugar" pulse is labelled LinOl.
   - One rule should apply to both claims, with the other shown as a reading. I applied the markers to both.
   - Labels are carried forward from the last typed text (14 texts for 21 pulses), so some may be stale. The notebook does not discuss this.

2. **[affects a conclusion]** The separation rule is the author's own, and it decides `fig5-multiple-units` (`separation`, `separated_units`, cell 16).
   - On my synthetic Gaussian clusters it finds two equal clusters only from about 4 SD apart, and a 5000:300 pair only from about 5 SD.
   - It is stricter than the paper's practice. The author's stored sort of the single neuron has two large codes, 3 and 6, with a dip of 1 (cell 40), so that sort divided a cloud with no gap.
   - "Not reproduced" therefore means "no gap by this measure". The dip limits 0.3 to 0.9 do not rescue the claim (total 10 to 12).

3. **[affects a conclusion]** The main sort is not the one closest to the paper (`sort`, cell 19).
   - k-means on height alone is nearer to Figure 5 in six of seven recordings.
   - That variant changes five outcomes (cell 76): antisynchrony in every recording to R, the short-timescale rule to P, unit 3 suppression to P, unit 4 to R, and the Figure 9 baseline and peak to R.
   - These outcomes depend on the sort and should be described that way.

4. **[affects a conclusion]** The imposed units are often not the paper's units, so most unit-level failures cannot be separated from sorting differences.
   - Table 1 under s1 implies a longest unit of about 4800, 5500 and 800 spikes for N90120ri, N80108ri and N90122ri. The notebook has 4019, 3452 and 522 (cell 19).
   - For N90127ri, fitting the printed s values gives relative counts of about 0.64, 1, 0.81, 0.13, 0.45. The notebook has 1, 0.80, 0.81, 0.12, 0.20.
   - Some pairs look like one unit split in two: N90127ri u3u5 has l = 0.82 (paper 0.23), and N90122ri u1u2 has 0.66 (paper 0.26).
   - Spike height drifts strongly within recordings (cell 17), so k-means may partly divide by time. The notebook never compares its counts with those Table 1 implies.

5. **[affects a conclusion]** The amplitude claim depends on file scales that cannot be right (cells 9 and 38).
   - The two 5000 Hz files have baselines of +124 and -297 mV.
   - If their scale is ten times too large, the single neuron is 8.9 mV. That is below both N90122bri units and two N90127ri units, so "all units smaller" would fail.
   - Only n80108 against the single neuron is a like-for-like comparison, and that ordering holds.
   - Peak-to-trough with a mean gives 9.5 mV and would meet (a), so the choice of median or mean matters.
   - Cell 38 prints no outcome or rule for combining the readings.

6. **[does not affect a conclusion]** The one-unit result for the single neuron is not specific (cells 16 and 40).
   - The same rule also gives one unit in five of the seven dye-coupled recordings, so it does not separate this neuron from them.
   - At thresholds of 6.7 and 8.0 mV, a second separated cluster of small events (about 10 mV) appears through the whole recording.

7. **[affects a conclusion]** `fig7-response-trends-over-trials` rests on very few spikes (`fig7_trends`, cell 50).
   - Unit 5's r2 rates of 0, 0, 2, 2, 4 Hz are 0, 0, 1, 1 and 2 spikes.
   - Its mean r2 change is negative, so a response that is absent on average is scored as "growing". The code divides by the absolute mean, which hides this.
   - The outcome is N under mixture and 220 Hz, and P under height x0.85.

8. **[does not affect a conclusion]** Unit numbering uses hand-read rows of Figure 5 that include stimulus-locked activity (`FIG5`, `numbered`). The claims file allows this, but it favours the claimed response pattern for the Figure 7 units. The margin over the next-best numbering is not shown.

9. **[does not affect a conclusion]** Masked artefact time counts as zero spikes for all units in the 1 s bins (`counts`, `Recording.bad`; 9.6 s in N90127le, 8.6 s in N90122ri). This pushes rho upward. My rough simulation gives about +0.1 and +0.04, too little to change any outcome.

10. **[does not affect a conclusion]** s1 is a function of spike counts only. The notebook demonstrates this (change of 0.0 with random times, cell 24). Outcomes under s1 therefore say nothing about millisecond synchrony, and any conclusion should say so.

11. **[affects a conclusion]** The colocalization count is fragile (`colocalized`, cell 72).
    - A case passes on its best profile. n80108 has 54 profiles and no soma image, so it has many chances.
    - n90122ri passes at 1.56 against a limit of 1.5.
    - There is no control, such as shifted or rotated dye masks, to show how often a case passes by chance.

12. **[does not affect a conclusion]** The dye-coupling block is right for "every injection" and for the exception, but part could be tested. The criterion accepts more than one stained soma or neurite in each of the five deposited brains. Cell 74 counts somata only, on single images with a half-maximum threshold, and finds one in most.

13. **[does not affect a conclusion]** Smaller points:
    - The docstring of `separation` says "all spikes", but the code uses only the pair's spikes.
    - The three DigMark 1 light pulses of n90122b are left out of the "any later trial" and slope tests without a check.
    - A 220 Hz variant was run for n90127ri but not for n90127le.

**Claims file against the paper.** I found no misreading that changes an outcome. All 64 expected values and tolerances in `pct.py` match the claims file, and the paper's class counts are recovered (2, 7, 6, 8, 4, 4, 1).

**Archive.** The Figshare API confirms version 5 with 8 `.smr` and 8 `.S2R` files, and no sorted-spike or other data files. The image deposit is version 3, a single zip.

## C. What I could not check

- **The parsing of the `.smr` files, and the claim that no usable sort survives in deleted channels.** I did not open the data. A dump of each deleted channel's type, item count and codes would help, especially "Memory" and "nw-2".
- **Whether the n90122b labels are stale.** Printing the times of the 14 operator texts and the 28 keyboard events beside the pulses would show it.
- **How secure the unit numbering is.** The RMS of the best and second-best numbering per recording would show it.
- **Whether a sort matching the paper's spike counts would reproduce Table 1.** A table of sorted counts against the counts implied by the s values, plus a run tuned to them, would show it.
- **Whether the drift in spike height creates the units.** Spike height over time coloured by unit would show it.
- **The amplitude scale of the 2008 files.** The Figure 11C trace redrawn against any scale the figure prints would help.
- **The image zip's full file list, and the channel assignment for n80108 and n90127.** I did not download the zip. The file list, dye and antibody overlays with the detected profiles, and a shifted-mask control would allow a check.
- **The protocol and archive pages under `docs/`.** They are not in my materials, so I could not verify the notebook's appeal to "protocol, step 2: trust the data".

## End of run

22 turns, 4 minutes, $1.48 at API prices, result: success.
