# uhlmann-2020 · verifier-1 · run 52035906428

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -size +0 | grep -v '^./\.' | head -50; wc -c $(find . -type f -name '*.y*ml' -o -name '*.py' -o -name '*.ipynb' -o -name '*.md' | grep -v '^./\.')
```

```
./paper/10.1002-hbm.24958.txt
./paper/10.1002-hbm.24958.supp-HBM-41-2474-s001.docx
./uhlmann-2020.yaml
./uhlmann.py
./reproduce_uhlmann_2020.ipynb
 44439 ./uhlmann-2020.yaml
 16300 ./uhlmann.py
     0 ./pnpm-lock.yaml
272628 ./reproduce_uhlmann_2020.ipynb
333367 total
```

**Agent calls Bash**

```bash
cat uhlmann-2020.yaml
```

```
<persisted-output>
Output too large (43.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/8ad4fcf0-e4a5-4ad4-889e-3a89744f971f/tool-results/bblv1fiwm.txt

Preview (first 2KB):
# Claims for Uhlmann et al. (2020), "Seeing your own or someone else's hand moving in accordance
# with your action: The neural interaction of agency and hand identity", Human Brain Mapping,
# doi:10.1002/hbm.24958. The paper names one dataset, Zenodo 2621302.
#
# Provenance. Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-26, protocol as stated in docs/protocol.md. No data or file of the dataset was seen, only
# its title and description on the archive ("Data supporting the findings of the publication", with
# details said to be in a readme file).
#
# Text read. The published open-access article as served by Europe PMC (PMC7268012, JATS XML
# flattened), in paper/10.1002-hbm.24958.txt, with the text of the supplement (Appendix S1,
# HBM-41-2474-s001.docx) at the end of that file. No PDF was supplied, so the plots of the main
# figures were not seen, only their legends. Video S1 is a demonstration of the task and was not
# seen. No claim rests on a value read from a plot.
#
# Code. The paper links no analysis code. It names SPM12, Psignifit4 and SPSS24. Where a criterion
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cat uhlmann.py
```

```
"""Loading and measures for Zenodo record 2621302 (Uhlmann et al. 2020, doi:10.1002/hbm.24958).

Where the parameters come from:

- Column codes: the record's readme.pdf (agency 0 active, 1 passive; hand identity 0 own, 1 other).
- Psychometric fit, ANOVA, voxel threshold (u = 3.185 in the files, 3.19 in the paper), 83 voxels,
  18-neighbour clusters, the 8 mm rule for finding a reported cluster: the claims file
  (claims/uhlmann-2020.yaml, opening comment), which cites the paper's Methods.
- Local maxima: a voxel at least as high as its 18 neighbours. `spaced_maxima` keeps the highest
  three more than 8 mm apart, SPM's default table, which is the layout of the paper's tables
  (standard choice).
- AAL atlas: Tzourio-Mazoyer et al. 2002, as the paper cites, in the "AAL for SPM12" release
  (ROI_MNI_V4). The paper does not state the release. AAL2 (ROI_MNI_V5) is run as a variant
  where the outcome could depend on it, and gives the same counts.
"""

import gzip
import hashlib
import io
import os
[... 312 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
n=json.load(open('reproduce_uhlmann_2020.ipynb'))
for i,c in enumerate(n['cells']):
    print(f"\n=== [{i}] {c['cell_type']}\n"+''.join(c['source']))
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[])) or str(o.get('evalue',''))
        print('--- out',list(o.get('data',{}).keys()));print(t[:9000])
E
```

```
<persisted-output>
Output too large (71.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/8ad4fcf0-e4a5-4ad4-889e-3a89744f971f/tool-results/b028hsnp5.txt

Preview (first 2KB):
=== [0] markdown
# Reproducing Uhlmann et al. (2020) from Zenodo record 2621302

**Paper.** Uhlmann L, Pazen M, van Kemenade BM, Steinsträter O, Harris LR, Kircher T, Straube B (2020).
Seeing your own or someone else's hand moving in accordance with your action: The neural interaction of
agency and hand identity. *Human Brain Mapping*. [doi:10.1002/hbm.24958](https://doi.org/10.1002/hbm.24958).
The claims file was written from the published open-access article (PMC7268012) and its supplement.

**Dataset.** [Zenodo 2621302](https://zenodo.org/records/2621302), DOI 10.5281/zenodo.2621302. This is the
record the paper cites, and the only version of the deposit. Files read, with the MD5 the record gives:

| File | MD5 |
|---|---|
| 1_preparatory_session.zip | 0482fe6b41e7742b23eff8904ebf9874 |
| 2_fMRI_session.zip | 868822ab798fa0b04e87fa42b853f827 |
| 3_questionnaire_data.zip | f11f42bee37d29fd25fbeeb9bbb3adf3 |
[... 25 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "uhlmann-2020.yaml"
}
```

```
1	# Claims for Uhlmann et al. (2020), "Seeing your own or someone else's hand moving in accordance
2	# with your action: The neural interaction of agency and hand identity", Human Brain Mapping,
3	# doi:10.1002/hbm.24958. The paper names one dataset, Zenodo 2621302.
4	#
5	# Provenance. Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
6	# 2026-12-26, protocol as stated in docs/protocol.md. No data or file of the dataset was seen, only
7	# its title and description on the archive ("Data supporting the findings of the publication", with
8	# details said to be in a readme file).
9	#
10	# Text read. The published open-access article as served by Europe PMC (PMC7268012, JATS XML
11	# flattened), in paper/10.1002-hbm.24958.txt, with the text of the supplement (Appendix S1,
12	# HBM-41-2474-s001.docx) at the end of that file. No PDF was supplied, so the plots of the main
13	# figures were not seen, only their legends. Video S1 is a demonstration of the task and was not
14	# seen. No claim rests on a value read from a plot.
15	#
16	# Code. The paper links no analysis code. It names SPM12, Psignifit4 and SPSS24. Where a criterion
17	# below refers to the defaults of Psignifit4, they were read in that toolbox's own repository
18	# (https://github.com/wichmann-lab/psignifit, commit 5f7241f6288c7dd3e1b34353118ca919ad28e51b,
19	# psignifit.m and getThreshold.m). That is third-party software, not the paper's code, and the
20	# paper does not state its version or options.
[... 775 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work--temp-work/8ad4fcf0-e4a5-4ad4-889e-3a89744f971f/tool-results/b028hsnp5.txt; head -c 29000 $F
```

```
=== [0] markdown
# Reproducing Uhlmann et al. (2020) from Zenodo record 2621302

**Paper.** Uhlmann L, Pazen M, van Kemenade BM, Steinsträter O, Harris LR, Kircher T, Straube B (2020).
Seeing your own or someone else's hand moving in accordance with your action: The neural interaction of
agency and hand identity. *Human Brain Mapping*. [doi:10.1002/hbm.24958](https://doi.org/10.1002/hbm.24958).
The claims file was written from the published open-access article (PMC7268012) and its supplement.

**Dataset.** [Zenodo 2621302](https://zenodo.org/records/2621302), DOI 10.5281/zenodo.2621302. This is the
record the paper cites, and the only version of the deposit. Files read, with the MD5 the record gives:

| File | MD5 |
|---|---|
| 1_preparatory_session.zip | 0482fe6b41e7742b23eff8904ebf9874 |
| 2_fMRI_session.zip | 868822ab798fa0b04e87fa42b853f827 |
| 3_questionnaire_data.zip | f11f42bee37d29fd25fbeeb9bbb3adf3 |

`readme.pdf` (MD5 e8ce4d2e33df792ff3960dac701a51fe) was read for the column definitions. The video,
`4_video_demonstration.zip`, is not used.

[... 367 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work--temp-work/8ad4fcf0-e4a5-4ad4-889e-3a89744f971f/tool-results/b028hsnp5.txt; tail -c +29001 $F | head -c 29000
```

```
s with one reading or the other,
and where the two part, the yes answers do not rise steadily from none at the shortest delay to all at the longest. The options the authors used cannot be told from this.

=== [17] markdown
### One deposited preparatory fit counts a trial that is marked as excluded

=== [18] code
raw = data["raw_prep"]
print(raw[(raw.subjectID != 24) & (raw.excludedTrials == 1)].to_string(index=False))
with_excluded = u.counts(raw, keep_excluded=True)
key = (4, "pasOther")
for name, t in (("without the excluded trial", tables["prep"][key]), ("with it, as a no answer", with_excluded[key])):
    f = {r: u.fit_one(t, r) for r in "ab"}
    print(f"{name}: yes {[k for _, k, _ in t]} of {[n for _, _, n in t]}; threshold (a) {f['a']['threshold']:.2f}, (b) {f['b']['threshold']:.2f}")
print("deposited:", round(data["fits_prep"].loc[4, "pasOtherTh"], 2))
--- out []
 subjectID  trialNr  delay  agency  handIdentity  delayResponse  excludedTrials
         4        1    167       1             1              0               1

--- out []
[... 517 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work--temp-work/8ad4fcf0-e4a5-4ad4-889e-3a89744f971f/tool-results/b028hsnp5.txt; tail -c +58001 $F
```

**Agent calls Bash**

```bash
wc paper/*.txt; head -c 29500 paper/*.txt
```

```
ampus_L", "Amygdala_L", "ParaHippocampal_L"]).to_string(index=False))
print("voxels of the cluster without an AAL label:", int((hippocampal["mask"] & (label == "unlabelled")).sum()), "of", hippocampal["size"])
--- out []
clusters in the map: 3
                 region         printed nearest maximum  distance mm  cluster  T printed    T  T ok  voxels printed  voxels  size ok
          Hippocampus L  (-14, -6, -18)  (-14, -6, -18)          0.0        1       4.40 4.40  True           140.0     140     True
Middle temporal gyrus R   (64, -42, -2)   (64, -42, -2)          0.0        0       3.98 3.98  True           179.0     179     True
Middle temporal gyrus L (-56, -46, -10) (-56, -46, -10)          0.0        2       3.73 3.73  True            87.0      87     True
           region  voxels  of  % of region
    Hippocampus_L      52 932          5.6
       Amygdala_L      12 220          5.5
ParaHippocampal_L       7 978          0.7
voxels of the cluster without an AAL label: 69 of 140


=== [47] markdown
## Maps: interaction

=== [48] markdown
### table2-interaction-parietal
[... 230 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +29501 paper/*.txt | head -c 29500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -s https://zenodo.org/api/records/2621302 | head -c 6000
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
grep -n -i "supplement\|Appendix S1" paper/*.txt | tail -20; L=$(grep -n "^## .*[Ss]upp\|s001" paper/*.txt | tail -1 | cut -d: -f1); tail -c 9500 paper/*.txt | grep -v '^$'
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import json
n=json.load(open('reproduce_uhlmann_2020.ipynb'))
t=''.join(''.join(o.get('text',[])) for o in n['cells'][6]['outputs']); print(t[-3800:])
import base64,os
for i in (22,54):
    for o in n['cells'][i]['outputs']:
        if 'image/png' in o.get('data',{}): open(os.environ['TMPDIR']+f'/c{i}.png','wb').write(base64.b64decode(o['data']['image/png']))
print([c.get('execution_count') for c in n['cells'] if c['cell_type']=='code'], os.environ['TMPDIR'])
E
curl -s https://zenodo.org/api/records/2621302/files/2_fMRI_session.zip/container | head -c 6000; echo; curl -s https://zenodo.org/api/records/2621302/files/1_preparatory_session.zip/container | head -c 1500
curl -s "https://zenodo.org/api/records/2621302" | python3 -c "import json,sys;[print(f['key'],f['size'],f['checksum']) for f in json.load(sys.stdin)['files']]"
curl -s "https://zenodo.org/api/records/2621302/versions" | python3 -c "import json,sys;print(json.load(sys.stdin)['hits']['total'])"
pip list 2>/dev/null | grep -i "psignifit\|nibabel\|scipy\|statsmodels\|fsspec"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > $TMPDIR/t.py <<'E'
import sys,re,types
sys.path.insert(0,'.')
import importlib
for m in ('fsspec','nibabel'):
    try: importlib.import_module(m)
    except Exception: print('stub',m); sys.modules[m]=types.ModuleType(m)
import numpy as np, pandas as pd, uhlmann as u
from scipy import stats
rng=np.random.default_rng(0)
Y=rng.normal(size=(23,4))+rng.normal(size=(23,1)); t=pd.DataFrame(Y,columns=u.CONDITIONS)
A=np.array([0,1,0,1]);H=np.array([0,0,1,1]); y=Y.reshape(23,2,2) # [s,hand,agency]
gm=y.mean()
def F(d): # classic SS
    n=23
    if d=='a': m=y.mean(1); eff=2*n*((m.mean(0)-gm)**2).sum(); r=m-m.mean(0)-m.mean(1,keepdims=True)+gm; er=2*(r**2).sum()
    if d=='h': m=y.mean(2); eff=2*n*((m.mean(0)-gm)**2).sum(); r=m-m.mean(0)-m.mean(1,keepdims=True)+gm; er=2*(r**2).sum()
    if d=='i':
        c=y[:,0,0]-y[:,0,1]-y[:,1,0]+y[:,1,1]; eff=n*c.mean()**2/4; er=((c-c.mean())**2).sum()/4
    return eff/(er/22)
print(u.anova(t).F.tolist(),[F(k) for k in 'ahi'])
# claims eta check
# clusters/find
v=np.zeros((40,40,40)); v[5:9,5:9,5:9]=4; v[6,6,6]=6; v[20:23,20:23,20:23]=5; v[21,21,21]=7; v[23,23,22]=3.5
aff=np.diag([2.,2,2,1]);aff[:3,3]=-40
m={'t':np.where(v>0,v,np.nan),'affine':aff}
c=u.clusters(m); print([(k['size'],k['maxima'][0]) for k in c]); print(u.find(m,c,(2,2,2)),u.find(m,c,(30,30,30)))
# REPORTED vs paper
txt=open('paper/10.1002-hbm.24958.txt').read().replace('−','-').replace(',','')
L=[l.strip() for l in txt.splitlines() if l.strip()]; s='|'.join(L)
R=u.reported();bad=[]
for r in R.itertuples():
    q='|'.join([r.region,{'L':'Left','R':'Right'}[r.side],*map(str,r.xyz),f'{r.T:.2f}']+([str(int(r.voxels))] if pd.notna(r.voxels) else []))
    if q not in s: bad.append(q)
print(len(R),'not in paper:',bad)
for d in (88,66): print(d,stats.t.isf(.001,d))
try:
    import psignifit
    print('psignifit',psignifit.__version__)
    x=[0,83,167,250,334,417]; p=stats.norm.cdf(x,200,80)
    rows=tuple((float(a),int(round(b*4000)),4000) for a,b in zip(x,p))
    print(u.fit_one(rows,'a'),u.fit_one(rows,'b'))
except Exception as e: print('no psignifit',repr(e))
E
python3 $TMPDIR/t.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c22.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c54.png"
}
```

Result: no output.

**Agent**

The first pass through the outputs is done. Python here has no numpy, so I'm building a temporary environment to test the helper functions on synthetic inputs.

**Agent calls Bash**

```bash
which -a python3 uv; python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip install -q numpy scipy pandas nibabel fsspec psignifit joblib 2>&1 | tail -3; $TMPDIR/v/bin/python $TMPDIR/t.py
```

```
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3
/usr/bin/python3
/bin/python3
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv

[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
[0.8397148827042552, 1.8991061140605197, 0.42813914814139153] [np.float64(0.8397148827042559), np.float64(1.8991061140605197), np.float64(0.4281391481413914)]
[(64, ((-28, -28, -28), 6.0)), (28, ((2, 2, 2), 7.0))]
{'cluster': 1, 'size': 28, 'peak': (2, 2, 2), 'peak T': 7.0, 'nearest maximum': (2, 2, 2), 'T': 7.0, 'distance': np.float64(0.0)} None
73 not in paper: []
88 3.18544422067025
66 3.218368245026675
no psignifit AttributeError("module 'psignifit' has no attribute '__version__'")
```

**Agent calls Bash**

```bash
cat > $TMPDIR/p.py <<'E'
import sys; sys.path.insert(0,'.')
import numpy as np, uhlmann as u
from scipy import stats
r=sys.argv[1]
x=[0,83,167,250,334,417]
big=tuple((float(a),int(round(b*400)),400) for a,b in zip(x,stats.norm.cdf(x,200,80)))
print(r,'true 200/80, slope',stats.norm.pdf(0)/80,u.fit_one(big,r))
for name,k in (('p4 pasOther dep 226.1',[1,0,1,2,3,4]),('p5 dep 138.3',[1,1,1,4,4,4])):
    print(r,name,u.fit_one(tuple((float(a),b,4) for a,b in zip(x,k)),r))
E
export OMP_NUM_THREADS=1
timeout 300 $TMPDIR/v/bin/python $TMPDIR/p.py a & timeout 300 $TMPDIR/v/bin/python $TMPDIR/p.py b & wait
```

```
b true 200/80, slope 0.0049867785050179084 {'threshold': np.float64(199.9529278332197), 'midpoint': 199.9529278332197, 'sd': np.float64(79.51313448774418), 'slope': np.float64(0.005017312963091953), 'gamma': 0.0, 'lambda': 0.0}
b p4 pasOther dep 226.1 {'threshold': np.float64(226.0785726254913), 'midpoint': 226.0785726254913, 'sd': np.float64(146.5680613229077), 'slope': np.float64(0.002721890954964009), 'gamma': 0.0, 'lambda': 0.0}
b p5 dep 138.3 {'threshold': np.float64(138.26151148093777), 'midpoint': 138.26151148093777, 'sd': np.float64(108.71499812523129), 'slope': np.float64(0.003669615851364703), 'gamma': 0.0, 'lambda': 0.0}
a true 200/80, slope 0.0049867785050179084 {'threshold': np.float64(199.95724323131313), 'midpoint': 199.9572433411741, 'sd': np.float64(79.51911625286144), 'slope': np.float64(0.005016935524080355), 'gamma': 2.0914591727150892e-09, 'lambda': 9.891283849779102e-10}
a p4 pasOther dep 226.1 {'threshold': np.float64(252.35450910865237), 'midpoint': 259.4772688821921, 'sd': np.float64(85.39678237537088), 'slope': np.float64(0.004365240124670294), 'gamma': 0.062329518846976226, 'lambda': 2.6052930642628974e-13}
a p5 dep 138.3 {'threshold': np.float64(180.11028627188097), 'midpoint': 187.10770149338157, 'sd': np.float64(48.209243057303745), 'slope': np.float64(0.007341290000776854), 'gamma': 0.10346467664142317, 'lambda': 2.34684239370983e-08}
```

**Agent**

**Verification report, round 1: Uhlmann et al. 2020 (doi:10.1002/hbm.24958), Zenodo 2621302**

The claims file has 25 claims. I judge 23 reproduced and 2 blocked.

The map and eigenvariate claims rest on the authors' own processed outputs. For those, "reproduced" means the deposit agrees with the paper, not that the images were reanalysed.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| fig3b-threshold-agency | reproduced | Cell 20: active 228.8 ms, passive 183.1 ms, F = 20.7625, p = .0002, all within tolerance. The direction and p < .05 also hold in both refits (cell 21). |
| fig3b-threshold-agency-self | reproduced | Cell 20: 222.9 and 184.6 ms, F = 7.524, p = .0119. Both refits stay within tolerance (F = 7.10 and 8.25). |
| fig3b-threshold-agency-other | reproduced | Cell 20: 234.7 and 181.6 ms, F = 23.599, p = .0001. |
| threshold-no-hand-identity-effect | reproduced | Cell 20: F = 0.185, p = .671. The refits give p = .62 and .60. |
| threshold-no-interaction | reproduced | Cell 20: F = 0.986, p = .332, interaction −14.9 ms. The refits give p = .32 and .21. |
| slope-no-effects | reproduced, with a caveat | Cell 29, deposited slopes: p = .398, .125 and .320, matching the paper. One refit check, the standard deviation under reading (b), gives hand identity p = .048 (problem 1). |
| movement-duration-no-difference | reproduced | Cell 31, all logged durations: 1,228 and 1,239 ms, \|t\| = 0.214, p = .833. Valid trials only give p = .820. Only the fMRI session has durations. |
| ownership-rating-self-higher | reproduced | Cell 34: 7.61 and 4.83, t(22) = 3.959, p = .0007, d = 0.83. |
| tables1-hands-distinguishable | reproduced | Cell 34: 2.739 and 1.696, within tolerance. |
| prep-threshold-no-effects | reproduced | Cell 37: p = .201, .390 and .177. Both refits are also nonsignificant. |
| prep-slope-no-effects | reproduced | Cell 38: p = .362, .157 and .184. All variants are nonsignificant. |
| figs1-prep-threshold-direction | reproduced | Cell 37: 201.3 and 184.1 ms, active higher, both within tolerance. |
| table1-passive-over-active | reproduced | Cell 40: all four clusters and both extra maxima are at 0 mm distance, with identical T and size. |
| passive-over-active-visual-areas | reproduced, at the margin | Cell 43: 14 of 14 regions have voxels, but left cuneus has 1 (problem 3). |
| table1-active-over-passive-none | blocked: data_missing | The only agency map is one-sided and thresholded (cell 10). A partial test is possible (problem 2). |
| table1-other-over-self | reproduced | Cell 46: three clusters with exact T and size. The first has 52 hippocampal, 12 amygdala and 7 parahippocampal voxels. |
| table1-self-over-other | blocked: data_missing | No self over other map is deposited. The other over self map is blank below threshold. |
| table2-interaction-parietal | reproduced | Cell 49: three clusters, exact T and size. |
| table2-interaction-frontal | reproduced | Cell 49: four clusters, exact T and size. |
| table2-interaction-temporal | reproduced | Cell 49: T = 4.17, 89 voxels, exact. |
| interaction-not-in-sensory-areas | reproduced | Cell 51: none of 39 local maxima lies in a listed region. Two voxels reach the right middle occipital region (T up to 3.298). The right superior temporal maximum (T = 3.34) is shown, as the criterion asks. |
| fig5b-interaction-pattern | reproduced | Cell 53: passive minus active is positive for self and larger than for other in 8 of 8 clusters. |
| figs2-overlap-with-agency | reproduced | Cell 56: 89.96, 86.45, 66.76, 35.71, 28.90, 8.64 and 2.83%, all seven within tolerance. |
| figs2-no-overlap-with-other-over-self | reproduced | Cell 58: 0 shared voxels. |
| tables2-precentral-over-baseline | reproduced | Cell 61: left precentral maxima at the printed coordinates, T = 12.77 and 12.95. |

No claim involves a selection with a chance level.

**Archive check for the blocked claims.** The Zenodo API lists five files and one version:
- three small zips (442,679, 5,460 and 344 bytes)
- `readme.pdf`
- a video zip

A 443 kB fMRI zip cannot hold participant-level images for 23 people, which supports the notebook's statement.

## B. Problems

1. **[affects a conclusion: caveat on slope-no-effects, outcome unchanged]** Cells 16 and 29.
   - The paper defines the slope as a standard deviation. The deposited slopes, which reproduce its F values, are derivatives at the threshold.
   - Under reading (b), the standard deviation gives hand identity F = 4.391, p = .048. Under reading (a) it gives p = .086.
   - The claims file makes the deposited fits decisive and refits a check, so "reproduced" stands. The conclusion must report the p = .048 result and the mismatch in definition.

2. **[affects a conclusion: scope of the block on table1-active-over-passive-none]** Cells 9, 10 and 44.
   - The notebook says the reverse contrast cannot be read from the maps, but it does not try the two baseline maps.
   - Under reading (a), with equal and independent errors, active over passive is about (T_active − T_passive)/√2 wherever both maps have values.
   - This approximation can be calibrated on the passive over active map. It could contradict the claim, but it could not confirm absence across the brain, so the claim stays blocked.

3. **[affects a conclusion: strength of passive-over-active-visual-areas]** Cell 43.
   - The outcome depends on one voxel in left cuneus (0.1% of the region). Left superior occipital has 7 voxels and left inferior occipital has 9.
   - With a minimum of 5 voxels the count is 13 of 14, which would be partial.
   - The criterion allows any voxel, so the outcome holds, but the counts should be stated with it.

4. **[does not affect a conclusion]** Cells 15 and 21. Under refit (b), F for agency (24.06) and for agency in other trials (28.17) falls outside the 10% tolerance. No single reading matches all the deposited fits. Each fMRI-session fit is within 1.4 ms of one reading or the other, so the authors' fitting options remain unknown.

5. **[does not affect a conclusion]** Cell 53. The pattern holds, but in five of eight clusters passive minus active is negative for the other hand. In the right middle temporal cluster this reversal has p = .026. "Suppression" is therefore not present for the other hand there. The self over other direction follows from how the clusters were selected, as the claims file says.

6. **[does not affect a conclusion]** Cell 53. The claims file requires two stated assumptions: which images the eigenvariates came from, and that they are unadjusted. Neither appears in the cells I was given. The deposited eigenvariates are the authors' own, so the notebook did not make these choices.

7. **[does not affect a conclusion]** Cell 31. Of 2,208 trials, 120 have no logged duration, although only 18 are marked as excluded. The paper describes the durations within the preparatory session, but the exact match comes from the fMRI session.

8. **[does not affect a conclusion]** Cell 18. One deposited preparatory fit (participant 4, passive other) includes a trial marked as excluded. The refits without it give the same outcomes.

9. **[does not affect a conclusion]** Cell 37. The deposited preparatory active mean is 201.3 ms, while the supplement prints 200 ms. This is within tolerance but is not a rounding match.

10. **[does not affect a conclusion]** `uhlmann.py` docstring. It says AAL2 is run wherever the outcome could depend on it. The notebook shows it only for the visual areas, not for the hippocampal, sensory or precentral checks.

11. **[does not affect a conclusion]** Cell 15. The refits use the Python port of Psignifit 4, not the MATLAB toolbox the paper used, and no package version is printed.

12. **[does not affect a conclusion]** Claims file.
    - `tables1-hands-distinguishable` has no criterion, so I applied its expected values and tolerances.
    - GROUP MAPS says reading (b) "is run and shown", which the deposit does not allow. Cell 5 says so.
    - I found no misreading of the paper in the passages I checked.

**Code checks that passed**
- `anova` matches a classical sum-of-squares ANOVA on synthetic data.
- `clusters` and `find` behave correctly on a synthetic map.
- `fit_one` recovers a known threshold of 200 ms and standard deviation of 80 ms under both readings. It also reproduces the notebook's values for two real count patterns.
- All 73 rows of `REPORTED` match the paper's text.
- T for p = .001 is 3.185 at 88 degrees of freedom and 3.218 at 66.
- Units are consistent. There is no training and test split, so leakage does not arise.

## C. What I could not check

- **Preprocessing, group model, cluster-extent simulation and eigenvariate extraction.** These need participant-level images, which are not deposited.
- **Contents of the zips.** The archive's listing endpoint for zip contents returned 403. Cell 10 prints only `.nii` names. Printing all of `data["files"]` would show whether an image in another format was missed.
- **Column codes and the slope definition.** They are cited from `readme.pdf`, which I did not download. Printing the relevant passage would settle this. The exact match of the condition means supports the codes.
- **Active over passive from the baseline maps.** To run the partial test in problem 2, the notebook would need to show:
  - the number of voxels where both baseline maps have values
  - the calibration against the passive over active map
  - the largest T and largest cluster of (T_active − T_passive)/√2
- **`docs/protocol.md` and `docs/archives/`.** Neither was in my directory, so I followed the instructions as given in the task.
- **The author's stated outcomes.** They were removed, so I cannot say whether the caveats in problems 1 to 3 are already disclosed.

## End of run

19 turns, 2 minutes, $1.21 at API prices, result: success.
