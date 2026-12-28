# maffei-2020 · verifier-1 · run 52111178446

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -not -path './.claude/*' | head -100 | xargs ls -la; find . -name '*.y*ml' -not -path './.claude/*' | xargs cat
```

```
<persisted-output>
Output too large (82.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/7e3e42ef-7b14-4f41-93cf-3bc647fbfaec/tool-results/b5surbxkx.txt

Preview (first 2KB):
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 27 12:49 ./.bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 27 12:49 ./.bashrc
-rw-r--r-- 1 runner runner       0 Dec 27 13:06 ./.env
-rw-r--r-- 1 runner runner       0 Dec 27 13:06 ./.env.development
-rw-r--r-- 1 runner runner       0 Dec 27 13:06 ./.env.development.local
-rw-r--r-- 1 runner runner       0 Dec 27 13:06 ./.env.local
-rw-r--r-- 1 runner runner       0 Dec 27 13:06 ./.env.production
-rw-r--r-- 1 runner runner       0 Dec 27 13:06 ./.env.production.local
-rw-r--r-- 1 runner runner       0 Dec 27 13:06 ./.env.test
-rw-r--r-- 1 runner runner       0 Dec 27 13:06 ./.env.test.local
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 27 12:49 ./.gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 27 12:49 ./.github
-rw-r--r-- 1 runner runner       0 Dec 27 13:06 ./.gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 27 12:49 ./.idea
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 27 12:49 ./.mcp.json
-rw-r--r-- 1 runner runner       0 Dec 27 13:06 ./.npmrc
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la; ls -R scripts paper docs 2>&1|head; find . -name '*.py' -o -name '*.md' | head; wc maffei-2020.yaml; head -c 28000 maffei-2020.yaml
```

**Agent calls Bash**

```bash
tail -c +28001 maffei-2020.yaml | head -c 28000
```

```
ods, fMRI
    analysis, last paragraph). The paper gives no coordinates and names no atlas for this map, so how
    a cluster is assigned to a region is open. The readings are labels from (a) the AAL atlas and (b)
    the Harvard-Oxford cortical atlas, two common MNI atlases. Reproduced when significant voxels fall
    in each of occipital, temporal, parietal, frontal, insular, cingulate, and precentral or premotor
    cortex; partially reproduced when in occipital cortex and at least three of the others.
- id: table1-language-left-fga
  statement: Italian and Arabic clips evoke different time courses in the left posterior fusiform gyrus
    (FGa), in a cluster that extends to the inferior occipital gyrus.
  source: Results, Main effect of actor’s language, paragraph 1 (Whole brain analysis); Table 1; Figure
    3
  quote: revealed significant activations (p-corr < 0.05, whole brain) bilaterally in the posterior
    fusiform gyrus (FG a , at coordinates almost coinciding with those of FFA), extending to the inferior
    occipital gyrus (IOG) and right occipito-temporal sulcus (OTS, at coordinates near to those of pITS,
    a biological motion sensitive area), and in the precuneus
  statistics:
  - test: F-contrast over 12 time bins, one-way ANOVA
    statistic: F = 6.44 at the peak, k = 265 voxels
    p: 0.05
    p_relation: <
[... 420 more lines not kept]
```

```
<persisted-output>
Output too large (29.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/7e3e42ef-7b14-4f41-93cf-3bc647fbfaec/tool-results/bvasi3udn.txt

Preview (first 2KB):
total 496
drwxr-xr-x 6 runner runner    4096 Dec 27 13:07 .
drwxr-xr-x 8 runner runner    4096 Dec 27 13:07 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 27 12:49 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 27 12:49 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec 27 13:06 .claude
-rw-r--r-- 1 runner runner       0 Dec 27 13:06 .env
-rw-r--r-- 1 runner runner       0 Dec 27 13:06 .env.development
-rw-r--r-- 1 runner runner       0 Dec 27 13:06 .env.development.local
-rw-r--r-- 1 runner runner       0 Dec 27 13:06 .env.local
-rw-r--r-- 1 runner runner       0 Dec 27 13:06 .env.production
-rw-r--r-- 1 runner runner       0 Dec 27 13:06 .env.production.local
-rw-r--r-- 1 runner runner       0 Dec 27 13:06 .env.test
-rw-r--r-- 1 runner runner       0 Dec 27 13:06 .env.test.local
drwx------ 2 runner runner    4096 Dec 27 13:07 .git
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 27 12:49 .gitconfig
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +56001 maffei-2020.yaml
```

```
with uncorrected p < 0.05 in bins
    2 and 3; partially reproduced when in one of them.
- id: fig3-fga-fgb-separate
  statement: Language and rendering mode modulate distinct parts of the left ventral occipito-temporal
    cortex; the clusters FGa and FGb share no voxel.
  source: Results, Main effect of rendering mode, paragraph 2; Figure 3
  quote: the image resulting from the intersections (logical AND) between the cluster image of the left
    FG a (reported above) and the cluster image of left FG b showed that these two clusters were sharply
    separated (no voxel in common)
  expected:
  - quantity: voxels common to the left FGa and left FGb clusters
    value: 0
    tolerance: 0
    unit: voxels
  criterion: The left FGa cluster of the language F-map (table1-language-left-fga) and the left FGb
    cluster of the rendering-mode F-map (table1-rendering-left-fgb), each thresholded as there, are
    intersected voxel by voxel (Results, same paragraph). Reproduced when both clusters exist and no
    voxel is common. The tolerance is 0 because the claim is that there is none.
  depends_on:
  - table1-language-left-fga
[... 343 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 paper/*.txt
```

**Agent calls Bash**

```bash
tail -c +29001 paper/*.txt | head -c 20000
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 -I - <<'E'
import json
nb=json.load(open('reproduce_maffei_2020.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source']); o=0
    for x in c.get('outputs',[]): o+=len(json.dumps(x)) 
    print(i,c['cell_type'],len(s),o,s[:80].replace('\n',' | '))
E
```

```
0 markdown 3075 0 # Reproducing Maffei et al. (2020) from Zenodo record 4575702 |  | Paper. Maffei V, 
1 code 461 109 import time |  | import matplotlib.pyplot as plt | import numpy as np | import pandas as
2 markdown 13 0 ## Data check
3 code 1357 2511 for name, m in maps.items(): |     M, C = m["mask"], m["contrasts"][2]["c"] |     pr
4 markdown 387 0 The degrees of freedom (11, 209), the design (12 bins, 20 participants), the F-c
5 code 653 1304 for name, m in maps.items(): |     V, r = m["V"], m["residual_correlation"] |     pr
6 markdown 778 0 Settings of the non-sphericity correction (open in the claims file, which asks f
7 markdown 59 0 ### Findings about the record |  | Each cell shows one problem.
8 code 414 820 import visspeech as vs | for name in vs.MD5: |     with vs.open_zip(name) as z: |     
9 code 210 230 import visspeech as vs | print("Files in the record:", [f["key"] for f in vs.recor
10 code 420 611 for name, m in maps.items(): |     print(name, "| input images listed:", len(m["in
11 code 241 690 for name, m in maps.items(): |     print(name, "| contrast names:", [c["name"] for
12 code 352 268 import visspeech as vs | a, b = ({f["key"]: f["checksum"] for f in vs.record(n)["f
13 markdown 276 0 ## Table 1: whole-brain clusters |  | Clusters are formed at p < 0.001 (18 neighbour
14 code 1441 2018 found = {n: vs.clusters(m) for n, m in maps.items()} | for n, cl in found.items():
15 markdown 188 0 ### table1-language-left-fga |  | > Italian and Arabic clips evoke different time co
16 code 80 357 fga = table_claim(lang, 265, [((-34, -66, -14), 6.44), ((-34, -80, -14), 3.50)])
17 markdown 222 0 ### table1-language-right-ots |  | > Italian and Arabic clips evoke different time c
18 code 100 451 ots = table_claim(lang, 353, [((38, -72, -4), 5.33), ((38, -74, -12), 4.95), ((4
19 markdown 104 0 ### table1-language-precuneus |  | > Italian and Arabic clips evoke different time c
[... 55 more lines not kept]
```

**Agent calls Bash**

```bash
find . -not -path './.git/*' \( -name '*visspeech*' -o -name '*.py' -o -name '*protocol*' -o -path '*docs*' \) | head; find node_modules .claude | head; head -c 28100 maffei-2020.yaml | head -c 15000
```

**Agent calls Bash**

```bash
head -c 28100 maffei-2020.yaml | tail -c +15001
```

```
participants
  - about: fMRI experiment
    test: one-sample t-test
    statistic: t(19) = 0.12
    p: 0.9
    n: 20 participants
  criterion: A claim of absence, judged on the paper's test. d' and c per participant as in Methods,
    Behavioural data analysis (d' = Z(hit) - Z(false alarm), c = -0.5 (Z(hit) + Z(false alarm))), with
    rates over the 40 clips of each stimulus class (see the opening comment). Here a hit is "Forward"
    to a Forward clip and a false alarm "Forward" to a Backward clip, per language. How rates of 0 or
    1 are treated is open; if any occur, the readings are (a) replacement by 1/(2N) and 1-1/(2N), (b)
    the log-linear correction, (c) leaving the participant out. A two-sided one-sample t-test of c against
    0 across participants. Reproduced when p >= 0.05 in both experiments; partially reproduced when
    in one only; not reproduced otherwise. The means (reported as 0.024 +/- 0.06 and -0.01 +/- 0.08)
    are given.
- id: fig1bc-experiments-similar
  statement: Sensitivity (d') and response bias (c) do not differ between the preliminary and the fMRI
    experiment, for Italian or Arabic clips.
  source: Results, Main task (Identification of the rendering mode), last paragraph; Figure 1b and 1c
  quote: The comparison of sensitivity (d’) and response bias (c) indexes between the fMRI and the preliminary
[... 188 more lines not kept]
```

```
./visspeech.py
node_modules
node_modules/.bin
.claude
.claude/agents
.claude/.cc-writes
.claude/commands
# Claims for Maffei et al. (2020), PLoS ONE, "Sensitivity of occipito-temporal cortex, premotor
# and Broca's areas to visible speech gestures in a familiar language",
# doi:10.1371/journal.pone.0234695, on Zenodo record 4575702.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
# protocol as stated in docs/protocol.md (Reader), version pilot-20.
#
# Text read: the version of record as served by Europe PMC (PMC7304574, open access JATS XML
# flattened to text), in paper/10.1371-journal.pone.0234695.txt, with its Methods, Results, figure
# legends and Table 1. The supporting information is four example video clips (AVI), one per
# condition; no result rests on them. No PDF was supplied, so no figure image was read; what the
# figures show is taken from the legends and the Results. The paper links no code. Software named:
# SPM12 in MATLAB R2013 (fMRI), Caret5 (display), Presentation (stimuli).
#
[... 223 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/d.py <<'E'
import json,sys
nb=json.load(open('reproduce_maffei_2020.ipynb'))
a,b=int(sys.argv[1]),int(sys.argv[2])
for i,c in enumerate(nb['cells'][a:b],a):
    print(f'\n#### {i} {c["cell_type"]}\n'+''.join(c['source']))
    for x in c.get('outputs',[]):
        if 'text' in x: print('>>',''.join(x['text']))
        elif 'data' in x:
            d=x['data']; print('>>',''.join(d.get('text/plain','')) , [k for k in d])
        else: print('>>ERR',json.dumps(x)[:1500])
print(nb['metadata']) if a==0 else None
E
python3 -I $TMPDIR/d.py 0 32
```

**Agent calls Bash**

```bash
python3 -I $TMPDIR/d.py 32 59
```

**Agent calls Bash**

```bash
python3 -I $TMPDIR/d.py 59 90
```

```
#### 0 markdown
# Reproducing Maffei et al. (2020) from Zenodo record 4575702

Paper. Maffei V, Indovina I, Mazzarella E, Giusti MA, Macaluso E, Lacquaniti F, Viviani P (2020). Sensitivity of
occipito-temporal cortex, premotor and Broca's areas to visible speech gestures in a familiar language. *PLoS ONE*.
[doi:10.1371/journal.pone.0234695](https://doi.org/10.1371/journal.pone.0234695). The claims file was written from the
version of record as Europe PMC serves it (PMC7304574), without figure images.

Dataset. [Zenodo record 4575702](https://zenodo.org/records/4575702), doi:10.5281/zenodo.4575702. A record id pins a
version, and this deposit has one version. The paper cites another record, 3881470; its three files have the same MD5
(shown below), so the choice between them changes nothing. Files read, whole and in memory, each checked against the
record's MD5:

| File | MD5 |
|---|---|
| Lang.zip | 63b7b2a9f43078d33901e41d633b60cc |
| TimeRev.zip | cfabda6a112ac567ae6e3dfcac50456d |
| LangxTimeRev.zip | 80a3bfdce7fd41238a173adfb272e631 |

What it holds. Three group-level SPM12 analyses (one-way ANOVA over 12 time bins, 20 participants): language, rendering
[... 372 more lines not kept]
```

```
#### 32 code
a, b = fga["where"], fgb["where"]
xyz = vs.coordinates(lang)
gap = np.linalg.norm(xyz[a][:, None] - xyz[b][None], axis=-1)
print(f"FGa {a.sum()} voxels, FGb {b.sum()} voxels, in common: {(a & b).sum()}")
print(f"smallest distance between voxel centres: {gap.min():.2f} mm (voxels are 2 mm); FGb voxels within 4 mm of FGa: {(gap.min(0) <= 4).sum()}")
for p in (0.005, 0.001, 0.0005):
    A = [c for c in vs.clusters(lang, p_form=p) if vs.near(c["maxima"], (-34, -66, -14))][0]["where"]
    B = [c for c in vs.clusters(mode, p_form=p) if vs.near(c["maxima"], (-30, -60, -4))][0]["where"]
    print(f"cluster-forming p < {p}: {A.sum()} and {B.sum()} voxels, {(A & B).sum()} in common")
>> FGa 265 voxels, FGb 137 voxels, in common: 0
smallest distance between voxel centres: 2.83 mm (voxels are 2 mm); FGb voxels within 4 mm of FGa: 5

>> cluster-forming p < 0.005: 601 and 527 voxels, 2 in common

>> cluster-forming p < 0.001: 265 and 137 voxels, 0 in common
cluster-forming p < 0.0005: 210 and 111 voxels, 0 in common


#### 33 code
[... 382 more lines not kept]
```

```
#### 59 code
b, a = course(lang, (0, -64, 44), "precuneus")
for name, r in (("pooled t", b), ("approx t(19)", a)):
    print(" ", name)
    phase(r, [3, 4], -1)
    phase(r, [7, 8], +1)
print("  pooled t, uncorrected p < 0.05")
phase(b, [7, 8], +1, "p")
>> 
precuneus (0, -64, 44), language
                   1       2        3        4        5       6        7        8        9       10       11       12
mean x1000   -14.5000 -6.0000 -45.1000 -67.0000 -18.5000  6.8000  29.5000  25.3000  11.3000 -9.0000 -12.1000  12.1000
t             -0.9800 -0.3900  -3.2500  -4.5200  -1.2700  0.5800   2.3900   1.9600   0.8500 -0.6900  -0.8200   0.8300
p              0.3288  0.6969   0.0013   0.0000   0.2045  0.5638   0.0179   0.0508   0.3982  0.4904   0.4139   0.4090
q              0.5519  0.6969   0.0080   0.0001   0.4907  0.6150   0.0715   0.1523   0.5519  0.5885   0.5519   0.5519
approx t(19)  -0.7500 -0.3000  -2.4100  -3.4400  -0.9600  0.3900   1.6700   1.4000   0.6200 -0.5000  -0.6200   0.6300
approx p       0.4646  0.7669   0.0265   0.0027   0.3480  0.6982   0.1111   0.1762   0.5451  0.6250   0.5409   0.5381
approx q       0.7268  0.7669   0.1589   0.0329   0.7268  0.7617   0.4443   0.5285   0.7268  0.7500   0.7268   0.7268
  pooled t
   (a) bin 1 = first FIR bin : bins [3, 4], expected sign -: right sign 2/2, phase mean x1000 -56.0, significant with that sign 2/2
[... 343 more lines not kept]
```

**Agent calls Bash**

```bash
cat -n visspeech.py; python3 -c "import numpy,scipy,pandas,sys;print(sys.version,scipy.__version__)"
```

```
Exit code 1
     1	"""Zenodo record 4575702 (version 4575702): three SPM12 group analyses of Maffei et al. (2020).
     2	
     3	Loading, SPM's random field inference for an F-map, clusters, regions of interest, and t-contrasts per
     4	time bin. Where each setting comes from:
     5	
     6	- design, F-contrast, non-sphericity, smoothness, search volume: the deposited SPM.mat, as the claims
     7	  file asks ("those of the deposited SPM analysis are used if it holds them").
     8	- cluster-forming p < 0.001 and cluster-level FWE p < 0.05: criteria (Methods, fMRI analysis).
     9	- region centres, 8 mm radius, p-FWE < 0.05/12: criteria (Methods, Regions of interest).
    10	- 8 mm search around a coordinate of Table 1: criteria.
    11	- 18-neighbour clusters and maxima, the three highest maxima per cluster more than 8 mm apart, the
    12	  formulas of `ec_density`, `p_rf` and `p_peak`: SPM12's own (spm_clusters, spm_max, spm_list,
    13	  spm_ECdensity, spm_P_RF, spm_P), written again here. SPM12 is the paper's software (Methods, fMRI
    14	  data preprocessing).
    15	- FDR: Benjamini-Hochberg over 12 bins (criteria).
    16	"""
    17	
    18	import functools
    19	import hashlib
[... 182 more lines not kept]
```

**Agent calls Bash**

```bash
for r in 4575702 3881470; do curl -sS -m 60 https://zenodo.org/api/records/$r | python3 -I -c "
import json,sys
r=json.load(sys.stdin); m=r['metadata']; print(r['id'],r['conceptrecid'],m['title'],m.get('version'),m['description']); print([(f['key'],f['size'],f['checksum']) for f in r['files']]); print(m.get('related_identifiers'))"; done
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "visspeech.py",
 "offset": 94,
 "limit": 128
}
```

```
94	def load_one(name):
95	    """One analysis: the maps, and what SPM.mat says of the design and the smoothness."""
96	    z = zipfile.ZipFile(io.BytesIO(read_zip(name)))
97	    spm = sio.loadmat(io.BytesIO(z.read(f"{name}/SPM.mat")), struct_as_record=False, squeeze_me=True)["SPM"]
98	    out = {"name": name, "files": [i.filename.split("/")[-1] for i in z.infolist() if not i.is_dir()]}
99	    out["mask"], out["affine"] = _nifti(z, f"{name}/mask.nii")
100	    out["mask"] = out["mask"] > 0
101	    out["beta"] = np.stack([_nifti(z, f"{name}/beta_{i:04d}.nii")[0] for i in range(1, 33)]).astype("f4")
102	    out["resms"] = _nifti(z, f"{name}/ResMS.nii")[0]
103	    out["F"] = {i: _nifti(z, f"{name}/spmF_{i:04d}.nii")[0] for i in (1, 2, 3)}
104	    out["contrasts"] = {i + 1: {"name": str(c.name), "c": np.asarray(c.c, float), "label": str(c.Vspm.descrip)}
105	                        for i, c in enumerate(np.atleast_1d(spm.xCon))}
106	    out["X"] = np.asarray(spm.xX.X, float)
107	    out["Bcov"] = np.asarray(spm.xX.Bcov, float)
108	    out["erdf"] = float(spm.xX.erdf)
109	    out["factors"] = np.asarray(spm.xX.I)
110	    out["column_names"] = [str(n) for n in spm.xX.name]
111	    out["inputs"] = [str(v.descrip) for v in spm.xY.VY]
112	    out["input_files"] = [str(v.fname) if np.size(v.fname) else "" for v in spm.xY.VY]
113	    out["h"] = np.asarray(spm.xVi.h, float)
[... 108 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 -m venv v && v/bin/pip -q install numpy scipy nibabel fsspec 2>&1 | tail -2; ls v/lib/*/site-packages | head -30
```

```
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
fsspec
fsspec-2026.9.0.dist-info
nibabel
nibabel-5.5.0.dist-info
numpy
numpy-2.5.5.dist-info
numpy.libs
packaging
packaging-26.4.dist-info
pip
pip-26.2.2.dist-info
scipy
scipy-1.18.1.dist-info
scipy.libs
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t.py <<'E'
import sys; sys.path.insert(0,'
import numpy as np, visspeech as vs
from scipy import stats
rng=np.random.default_rng(0)
p=rng.random(12)**2; print('BH ok',np.allclose(vs.bh(p),stats.false_discovery_control(p)))
print('thr',stats.f.isf(.001,11,209))
# ROI p from printed FWHM
for n,f,F,k,nv in (('Lang',[11.4,11.5,10.5],4.537,60,242),('Lang pITS R',[11.4,11.5,10.5],3.93,20,82),('TimeRev FFA L',[11.8,11.8,10.8],3.97,6,256),('TimeRev TVSA',[11.8,11.8,10.8],3.58,37,256),('TimeRev PMvi2',[11.8,11.8,10.8],4.086,49,280)):
    m={'fwhm':np.array(f)/2}; R=vs.sphere_resels(m); u=stats.f.isf(.001,11,209)
    print(n,'peak',vs.p_peak(F,(11,209),R,nv),'RFT only',vs.p_rf(0,F,(11,209),R),'cluster',vs.p_rf(k/np.prod(m['fwhm']),u,(11,209),R))
# EC density by derivative-free check: large v F(k) ~ chi2_k/k field EC densities (Worsley 1994)
from scipy.special import gammaln
k=11;t=33.; c=4*np.log(2)
r1=c**.5/(2*np.pi)**.5*t**((k-1)/2)*np.exp(-t/2)/(2**((k-2)/2)*np.exp(gammaln(k/2)))
r3=c**1.5/(2*np.pi)**1.5*t**((k-3)/2)*np.exp(-t/2)/(2**((k-2)/2)*np.exp(gammaln(k/2)))*(t**2-(2*k-1)*t+(k-1)*(k-2))
r2=c/(2*np.pi)*t**((k-2)/2)*np.exp(-t/2)/(2**((k-2)/2)*np.exp(gammaln(k/2)))*(t-(k-1))
print('EC vs chi2',vs.ec_density(t/k,(k,1e7)),r1,r2,r3)
# bins_at / across_participants simulation, 1 voxel each
S,B=20,12; X=np.hstack([np.tile(np.eye(B),(S,1)),np.repeat(np.eye(S),B,0)])
Vd=np.array([1.2,1.2,1.1,1,.8,.7,.8,1,1,1,1.1,1.1]);
W=np.diag(np.tile(Vd,S)**-.5); PX=np.linalg.pinv(W@X); Bcov=PX@PX.T
nsim=4000; ex=[];ap=[];po=[]
Y=rng.normal(0,.7,(nsim,S,1))+rng.normal(size=(nsim,S,B))*np.sqrt(Vd)
for y in Y:
    yy=W@y.ravel(); b=PX@yy; res=((yy-W@X@b)**2).sum()/209
    m={'beta':b[:,None,None,None],'resms':np.full((1,1,1),res),'V':np.diag(np.tile(Vd,S)),'Bcov':Bcov,'erdf':209.,'affine':np.eye(4)}
    r=vs.bins_at(m,(0,0,0)); a=vs.across_participants(m,(0,0,0)); t=stats.ttest_1samp(y,0).statistic
    assert np.allclose(r['mean'],y.mean(0)); ex.append(t);ap.append(a['t']);po.append(r['p'])
ex,ap,po=map(np.array,(ex,ap,po))
print('corr exact/approx t',np.corrcoef(ex.ravel(),ap.ravel())[0,1],'sd diff',(ex-ap).std(),'FPR pooled',(po<.05).mean(),'exact',(abs(ex)>2.093).mean(),'approx',(abs(ap)>2.093).mean())
# cluster on synthetic
mask=np.ones((30,30,30),bool);F=np.zeros((30,30,30));F[5:9,5:9,5:9]=5;F[6,6,6]=9;F[20,20,20]=4
A=np.diag([2.,2,2,1]);m={'mask':mask,'affine':A,'fwhm':np.array([5.5]*3),'resels':np.array([1,20,150,600.]),'erdf':209.,'F':{2:F}}
print([(c['k'],round(c['p'],4),c['maxima'][0]) for c in vs.clusters(m)]); print(vs.roi_test(m,(12,12,12)))
E
cd $TMPDIR && v/bin/python -I t.py
cat > $TMPDIR/z.py <<'E'
import fsspec,zipfile
for r in ('4575702',):
  for n in ('Lang','TimeRev','LangxTimeRev'):
    try:
      z=zipfile.ZipFile(fsspec.open(f'https://zenodo.org/api/records/{r}/files/{n}.zip/content',block_size=2**16).open())
      print(n,[(i.filename,i.file_size) for i in z.infolist() if 'beta' not in i.filename],sum('beta' in i.filename for i in z.infolist()))
    except Exception as e: print(n,repr(e))
E
v/bin/python -I z.py
v/bin/pip -q install pyyaml; cat > q.py <<'E'
import yaml,re,collections,glob
d=yaml.safe_load(open('maffei-2020.yaml')); c=d['claims']; print(len(c)); print([x['id'] for x in c])
t=re.sub(r'\s+','',open(glob.glob('paper/*.txt')[0]).read())
for x in c:
  for s in x['quote'].split(' ... '):
    if re.sub(r'\s+','',s) not in t: print('QUOTE?',x['id'],s[:120])
E
v/bin/python -I q.py
```

**Agent calls Bash**

```bash
tail -c +49001 paper/*.txt | grep -niE 'bin|IFG|PMvi|FG a|FG b|lingual|zenodo|supplement' | cut -c1-1800
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && v/bin/pip -q install aiohttp requests 2>&1 | grep -v notice; v/bin/python -I z.py
```

**Agent calls Bash**

```bash
cat > $TMPDIR/img.py <<'E'
import json,base64,os
nb=json.load(open('reproduce_maffei_2020.ipynb'))
for i in (33,72):
    for x in nb['cells'][i]['outputs']:
        if 'image/png' in x.get('data',{}): open(os.environ['TMPDIR']+f'/c{i}.png','wb').write(base64.b64decode(x['data']['image/png']))
E
python3 -I $TMPDIR/img.py; echo $TMPDIR
```

```
Lang [('Lang/', 0), ('Lang/ess_0001.nii', 2371932), ('Lang/ess_0002.nii', 2371932), ('Lang/ess_0003.nii', 2371932), ('Lang/mask.nii', 593247), ('Lang/ResMS.nii', 4743512), ('Lang/RPV.nii', 4743512), ('Lang/SPM.mat', 1037980), ('Lang/spmF_0001.nii', 2371932), ('Lang/spmF_0002.nii', 2371932), ('Lang/spmF_0003.nii', 2371932)] 32
TimeRev [('TimeRev/', 0), ('TimeRev/ess_0001.nii', 2371932), ('TimeRev/ess_0002.nii', 2371932), ('TimeRev/ess_0003.nii', 2371932), ('TimeRev/mask.nii', 593247), ('TimeRev/ResMS.nii', 4743512), ('TimeRev/RPV.nii', 4743512), ('TimeRev/SPM.mat', 3648416), ('TimeRev/spmF_0001.nii', 2371932), ('TimeRev/spmF_0002.nii', 2371932), ('TimeRev/spmF_0003.nii', 2371932)] 32
LangxTimeRev [('LangxTimeRev/', 0), ('LangxTimeRev/ess_0001.nii', 2371932), ('LangxTimeRev/ess_0002.nii', 2371932), ('LangxTimeRev/ess_0003.nii', 2371932), ('LangxTimeRev/mask.nii', 593247), ('LangxTimeRev/ResMS.nii', 4743512), ('LangxTimeRev/RPV.nii', 4743512), ('LangxTimeRev/SPM.mat', 3650336), ('LangxTimeRev/spmF_0001.nii', 2371932), ('LangxTimeRev/spmF_0002.nii', 2371932), ('LangxTimeRev/spmF_0003.nii', 2371932)] 32
Shell cwd was reset to
```

```
/tmp/claude-1001
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c33.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c72.png"
}
```

Result: no output.

**Agent**

**Verifier report, round 1: Maffei et al. 2020, Zenodo 4575702**

The claims file holds 42 claims. The notebook tests 26 and blocks 16. My outcomes are 18 reproduced, 4 partially reproduced, 4 not reproduced and 16 blocked.

"Pooled t" is the t-contrast in the group ANOVA (criterion reading b). "Numbering (a)" means bin 1 is the first FIR bin. I judged the time-course claims on these two unless stated.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| table1-language-left-fga | reproduced | Cell 16: k = 265, p-FWE = 0.00046, F = 6.435 and 3.497, at the exact coordinates. |
| table1-language-right-ots | reproduced | Cell 18: k = 353, p-FWE = 4.9e-5, all three peaks exact. |
| table1-language-precuneus | reproduced | Cell 20: k = 169, p-FWE = 0.0071, all three peaks exact. |
| table1-rendering-left-ips | reproduced | Cell 22: k = 376, p-FWE = 5.6e-5, all three peaks exact. |
| table1-rendering-left-fgb | reproduced | Cell 24: k = 137, p-FWE = 0.027, F = 4.977. |
| table1-rendering-right-ips | reproduced | Cell 26: k = 224, p-FWE = 0.0022, all three peaks exact. |
| table1-interaction-ifg-triang | reproduced | Cell 28: k = 193, p-FWE = 0.0045, F = 6.119 and 3.729. |
| table1-interaction-lingual | reproduced | Cell 30: k = 464, p-FWE = 6.3e-6, all three peaks exact. |
| fig3-fga-fgb-separate | reproduced | Cell 32: both clusters exist and share 0 voxels. They are only 2.83 mm apart, and share 2 voxels at a cluster-forming p < 0.005. |
| table1-language-pmvs-pmd | reproduced | Cell 37: sphere 1 has peak p = 0.00048 and cluster p = 0.0011, both below 0.0042. F = 4.537. k = 84 matches as the whole cluster (60 voxels inside the sphere). |
| table1-rendering-pmvi | reproduced | Cell 39: sphere 2 has peak p = 0.0020 and cluster p = 0.0021. F = 4.086 and whole-cluster k = 111. The listed peak is not the cluster's maximum, which is F = 4.30 at (-62, 4, 10). |
| roi-language-ffa-pits | reproduced (peak level) | Cell 41: left FFA p = 8.8e-7 and right pITS p = 0.0028. At the cluster level pITS fails (p = 0.0088), which would give partially reproduced. |
| roi-language-absent | reproduced | Cell 43: smallest peak p = 0.11, and no suprathreshold voxel in any of the five spheres. |
| roi-rendering-absent | not_reproduced | Cell 45: it fails under both readings. Left FFA is significant at the peak level (p = 0.0028) and TVSA at the cluster level (p = 0.0037). |
| roi-interaction-pmvi | not_reproduced | Cell 47: (a) peak p = 0.53 and 0.64; (b) F = 0.87, p = 0.57. The interaction F is at most 2.14 anywhere in the PMvi cluster. |
| roi-interaction-absent | reproduced | Cell 49: smallest peak p = 0.25, and no suprathreshold voxels. |
| minimum-effect-size | reproduced | Cell 51: lowest measured F = 3.256, giving 0.1463 (0.15 ± 0.015). |
| fig4-fga-early-italian-late-arabic | partially_reproduced | Cell 55: bins 1–3 are significant 3/3. Bins 6–8 have the right sign 3/3 but are significant 2/3 (bin 7, q = 0.0515). Numbering (b) is also partial. |
| fig4-iog-ots-like-fga | reproduced | Cell 57: phase means have the stated signs at all three peaks. The OTS has 2/3 early and 1/3 late bins significant. The late bin is marginal (q = 0.048) and is lost in the approximate t(19). |
| fig4c-precuneus-opposite | not_reproduced | Cell 59: directions are right and bins 3–4 are significant. Bins 7–8 are not (q = 0.07 and 0.15), and "partially" needs one significant bin in each phase. Every reading shown agrees. |
| fig5a-pmvs-pmd-late-italian | reproduced | Cell 61: bins 6–9 are significant 4/4 and bins 1–5 0/5. Bins 10–12 show no Italian excess. Numbering (b) or the approximate t(19) would give partial. |
| fig4ef-early-forward | partially_reproduced | Cell 63: right IPS 2/2. FGb has bin 1 significant and bin 2 not (q = 0.063). |
| fig4d-left-ips-trend | reproduced | Cell 65: uncorrected p = 0.013 and 0.035. Bin 2 also survives FDR (q = 0.022), so the statement's "uncorrected only" does not hold. The approximate t(19) gives 0/2 (p = 0.10 and 0.17). |
| fig4g-ifg-triang-shifted | partially_reproduced | Cell 67: under reading (ii), Arabic is 2/2 and Italian 3/3. The negative levels required for "reproduced" cannot be tested. |
| fig4h-lingual-deactivation | partially_reproduced | Cell 69: AB and IF are the two lowest in bins 3–4, and the interaction is significant 2/2. De-activation against rest cannot be tested. |
| fig5b-pmvi-italian-forward | not_reproduced | Cell 71: IF is highest in bins 8 and 9, but the interaction is not significant (q = 0.96 and 0.26; smallest q in any bin 0.114). |
| fig4g-ifg-triang-no-preference | blocked: data_missing | The IF against AF test needs the mean of all conditions. Both t(19) tests need participant values. Only the second test's point difference is available, 0.0008 in cell 74, which agrees with the paper but is not a test. |
| fig2-visual-speech-network | blocked: data_missing | No all-stimuli analysis is deposited, and the three contrasts cannot give it. |
| error-trials-weaken-effects | blocked: data_missing | The inputs are labelled "_Corr_" (correct trials), and no all-trials analysis is deposited. |
| motion-energy-similar | blocked: data_missing | No clips are in the record. |
| 12 behavioural claims: fig1a-rendering-above-chance, fig1b-dprime-languages-similar, fig1b-dprime-above-zero, fig1c-bias-forward-italian, fig1c-no-bias-arabic, fig1bc-experiments-similar, fig1a-language-above-chance, fig1d-dprime-rendering-similar, fig1d-dprime-above-zero, fig1d-bias-follows-rendering, language-task-more-sensitive, task-sensitivities-uncorrelated | blocked: data_missing | No responses are in the record. |

**Archive check for the blocked claims.**
- The API lists only Lang.zip, TimeRev.zip and LangxTimeRev.zip in both 4575702 and 3881470, with identical MD5s.
- I read the zip directories by range request. Each holds 32 betas, 3 ess maps, 3 spmF maps, mask, ResMS, RPV and SPM.mat, and nothing else.
- No blocked claim can be tested, even in part, beyond the point difference in cell 74.

## B. Problems

1. **[affects a conclusion]** Cells 0, 52–71, `across_participants`: the form of the post-hoc t-test decides some outcomes.
   - The criteria allow a t(19) across participants or the pooled t. Only the pooled t can be computed exactly, and the notebook says so.
   - Under the approximate t(19), fig4d becomes not reproduced, fig4-iog-ots-like-fga loses its late phase, and fig5a becomes partial (1/4 late bins).
   - In my simulation the approximation tracked the exact t closely (r = 0.99). With substantial between-participant variance, the pooled test had about 11% false positives at a nominal 5%.
   - These three conclusions should say that they depend on the pooled t.

2. **[affects a conclusion]** Cells 41 and 45: the level of the small-volume correction is open.
   - It decides roi-language-ffa-pits: reproduced at the peak level, partial at the cluster level.
   - For roi-rendering-absent it changes only which region fails. Any conclusion should state the level.

3. **[affects a conclusion]** Cell 61: the bin numbering decides fig5a. It is reproduced under (a) and partial under (b), with 3/4 late bins and one early bin significant. Choosing (a) is reasonable, since the Methods call the first bin "one TR at stimulus onset", but the dependence should be stated.

4. **[does not affect a conclusion]** Cell 6: the sign of each contrast is assumed, not shown by the files. It was checked at three peaks against the directions the paper reports, which is partly circular. The direction claims therefore test the pattern, given that sign. The notebook discloses this.

5. **[does not affect a conclusion]** Cells 5–6: SPM.mat models no covariance between bins, but adjacent bins correlate at 0.19 to 0.25 (−0.09 expected if independent). The text says the correlations "show whether that holds" and never says that it does not. The F and pooled-t p-values may be off as a result. Using the deposited settings is what the criterion asks.

6. **[does not affect a conclusion]** Cell 67, reading (i): the within-language error is not identifiable, so it is scanned over an assumed correlation r, held constant across bins. Arabic bins 3–4 fail at r = −1 and Italian bins fail at r = +1. The partial outcome should rest on reading (ii).

7. **[does not affect a conclusion]** Cell 71: the criterion asks for paired t-tests of Italian Forward against each other condition, and for other bins where it is *significantly* highest. Neither is given, and the notebook does not say they are impossible with this record.

8. **[does not affect a conclusion]** Cell 69: the criterion asks for correlations of the mean time courses. The values given (IB with AF 0.13, AB with IF 0.61) are on condition values with the common mean removed. They are not the paper's quantity and should not be used against its "very similar time-course". The label is honest.

9. **[does not affect a conclusion]** Cell 35: only 22 of about 257 voxels (left pITS) and 82 (right pITS) lie in the mask. The absence results for pITS are weak evidence. The peak test for right pITS uses the Bonferroni bound (0.0028); random field theory alone gives about 0.0035, also below 0.0042.

10. **[does not affect a conclusion]** Cell 55: "independently of rendering mode" is supported only by a non-significant interaction (smallest q = 0.156). The late Arabic excess comes almost entirely from Backward clips: −25, −17 and −25, against −5, −2 and −1 for Forward (x1000).

11. **[does not affect a conclusion]** Cells 14–30: the Table 1 matches are read from the authors' own deposited group maps. They confirm that the table matches the deposit and that the inference can be recomputed. They do not reproduce the analysis from participant data, and a summary should say so.

**Claims file.** I found no misreading of the paper that changes a test. Every quote matches the paper's text. One mismatch is internal: the fig4d statement says "at an uncorrected threshold only", while its criterion ignores the FDR result.

**Helper checks that passed.**
- `bh` equals SciPy's Benjamini-Hochberg.
- `ec_density` matches the chi-squared limit.
- `p_peak` and `p_rf` return the printed ROI p-values from the printed smoothness.
- `bins_at` returns the true bin means.
- `clusters` and `roi_test` behave correctly on a synthetic map.
- No model is trained, so leakage does not apply. The paper states no chance level for a selection in any tested claim.

## C. What I could not check

- **The loaded values themselves.** I did not download the data or re-run the notebook. The recomputed F (relative difference about 1e-7, cell 3) and the MD5 check in `read_zip` are the evidence for them.
- **Whole-brain cluster p-values.** The search-volume resels (`m["resels"]`) are not printed. Printing them would allow a hand check.
- **Contrast sign and weights (±1 or otherwise).** The deposit does not give them. Printing every descriptive field of SPM.mat would show whether any hint exists. The TimeRev and LangxTimeRev SPM.mat files are about 3.6 MB against 1.0 MB for Lang, and the notebook does not explain the difference.
- **The exact t(19), within-language tests and levels against rest.** These need participant images or the all-stimuli contrast, which are not deposited.
- **`docs/protocol.md` and `docs/archives/`.** They are not in the directory I was given, so I followed the instructions in the request. I found no attempt record either, so the counts come from the claims file and the notebook.

## End of run

23 turns, 3 minutes, $1.51 at API prices, result: success.
