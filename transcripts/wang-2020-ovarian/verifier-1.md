# wang-2020-ovarian · verifier-1 · run 52989071686

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  find . -type f -size +0 | head -50; wc -c $(find . -type f -size +0 | head -50); cat *claims* | head -c 30000
```

```
./midbrain_fc.py
./reproduce_wang_2020_ovarian.ipynb
./paper/10.1371-journal.pone.0237032.supp-pone.0237032.s006.docx
./paper/10.1371-journal.pone.0237032.txt
./paper/10.1371-journal.pone.0237032.supp-pone.0237032.s007.docx
./paper/10.1371-journal.pone.0237032.supp-pone.0237032.s005.docx
./paper/10.1371-journal.pone.0237032.supp-pone.0237032.s004.docx
./group_stats.py
./wang-2020-ovarian.yaml
 25995 ./midbrain_fc.py
445651 ./reproduce_wang_2020_ovarian.ipynb
 15929 ./paper/10.1371-journal.pone.0237032.supp-pone.0237032.s006.docx
 43548 ./paper/10.1371-journal.pone.0237032.txt
 16378 ./paper/10.1371-journal.pone.0237032.supp-pone.0237032.s007.docx
 16237 ./paper/10.1371-journal.pone.0237032.supp-pone.0237032.s005.docx
 15857 ./paper/10.1371-journal.pone.0237032.supp-pone.0237032.s004.docx
  9965 ./group_stats.py
 45603 ./wang-2020-ovarian.yaml
635163 total
cat: '*claims*': No such file or directory
```

**Agent calls Bash**

```bash
cd  head -c 24000 *.yaml
```

```
==> pnpm-lock.yaml <==

==> wang-2020-ovarian.yaml <==
# Claims for Wang, Zhuang, Fu, Lei, Fan & Zhang (2020), "How ovarian hormones influence the
# behavioral activation and inhibition system through the dopamine pathway", PLoS ONE 15(8),
# e0237032, doi:10.1371/journal.pone.0237032, on OPENNEURO:ds003114.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md (version pilot-20).
#
# Text read: the full text of the published article as served by PubMed Central (PMC7425921, JATS),
# in paper/10.1371-journal.pone.0237032.txt, with Tables 1 to 5 and all legends; and the four
# supplementary tables S1 to S4 (docx). No PDF and no images were supplied, so Figs 1 to 4 and
# S1 to S3 Figs were not seen; only their legends were read. Every number below is printed in the
# text, a table or a supplementary table.
# Code read: none. The paper links no analysis code. It names DPABI V3.2, SPM8, SPSS 19.0 and
# PROCESS (Model 1).
# The dataset's title and README were read (they cite this paper); its files were not looked at.
#
# DATA THE PAPER USED. 53 healthy right-handed women, 19 to 28 years; two excluded for head motion
# (2.5 mm or more, or 2.5 degrees or more) and two for a cycle longer than 30 days. 49 analysed, each
[... 418 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -c +24001 *.yaml
```

```
==> pnpm-lock.yaml <==

==> wang-2020-ovarian.yaml <==
ferent activation of brain regions were found between late FP and mid-LP
    groups after FWE correction in the RSFC analyses of VTA or bilateral SN.
  criterion: A claim of absence, judged on the paper's test, an independent t-test of the two groups
    on the RSFC maps of each seed (Methods, Whole brain resting-state functional connectivity
    analysis), both directions, cluster-level FWE p < 0.05, with the shared imaging method. The
    left and right SN are separate seeds (S1 Fig legend). The cluster-forming threshold is open
    (O1), and the best supported reading, voxel p < 0.001, is adopted for the judgement as an
    assumption, with p < 0.005 shown. Normalisation is open (O2). Whether age was a covariate is
    open, as "these analyses" in the Methods can cover the t-test or only the regressions; both are
    run, and the test without age decides, as an assumption, because the Methods name a plain
    independent t-test and mention age only after the regressions. Reproduced when no cluster is
    significant for any seed, not reproduced when one is, and resting on an assumption when the
    readings differ. The largest cluster and its corrected p are given per seed.
- id: tab4-prog-rsn-parietal-positive
  statement: Higher progesterone goes with stronger connectivity between the right SN and a right
    parietal cluster (postcentral gyrus and inferior parietal lobe).
  source: Results, Ovarian hormones, paragraph 1; Table 4; S2 Fig, panel C
[... 336 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat midbrain_fc.py
```

```
"""Loading, preprocessing, seed connectivity and SPM-style cluster inference for OPENNEURO:ds003114, snapshot 1.0.1
(Wang et al. 2020, PLoS ONE 15(8), e0237032, doi:10.1371/journal.pone.0237032).

Everything is read into memory from openneuro:ds003114/1.0.1; the only files written are the registration
transforms ANTs makes, in a temporary directory that is removed.

Where the parameters come from
- Claims file, "SHARED IMAGING METHOD" (citing Methods, Preprocessing): order of steps, Friston 24 regressors, white
  matter and CSF signals, linear and quadratic trends, 4 mm FWHM smoothing, 0.001 to 0.08 Hz, seeds of 6 mm radius.
- Methods, Image acquisition: the first ten volumes are discarded.
- Claims file, O1 to O4: the readings that are run (cluster-forming threshold, normalisation, covariates, ROI pairs).
- Substitution (a deviation): SPM8 and DPABI need MATLAB, which a locked Python environment cannot hold. Slice timing,
  realignment, coregistration, regression, smoothing, filtering, the regressions and the cluster inference are written here after SPM's
  algorithms; the nonlinear registrations and the segmentation are made with ANTs in place of SPM's.
- Standard choices the paper does not state (claims file, O7): slice timing to the slice acquired in the middle of the
  TR; 3 mm grid of 61 x 73 x 61 voxels (all printed peaks are multiples of 3 mm); white matter and CSF masks from
  SPM8's tissue priors at 0.9 and 0.7, and analysis mask from SPM's brain prior at 0.5 (these are DPABI's own
  masks); Fisher Z maps; no global signal regression.
"""
import functools
[... 501 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat group_stats.py; head -c 18000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  tail -c +18001 paper/*.txt | head -c 26000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/r.py <<'E'
import json
nb=json.load(open('reproduce_wang_2020_ovarian.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f'\n##### {i} {c["cell_type"]}'); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[])) or str(o.get('traceback',''))
        print('--- OUT', list(o.get('data',{}))); print(t)
E
python3 $TMPDIR/r.py > $TMPDIR/nb.txt; wc $TMPDIR/nb.txt; head -c 28000 $TMPDIR/nb.txt
```

```
1222 10935 84625 /tmp/claude-1001/nb.txt

##### 0 markdown
# Reproducing Wang et al. (2020) from OpenNeuro ds003114

Paper: Wang J-X, Zhuang J-Y, Fu L, Lei Q, Fan M, Zhang W (2020). How ovarian hormones influence the behavioral activation
and inhibition system through the dopamine pathway. *PLoS ONE* 15(8), e0237032.
[doi:10.1371/journal.pone.0237032](https://doi.org/10.1371/journal.pone.0237032). The claims file was written from the full text in
PubMed Central (PMC7425921) and the supplementary tables S1 to S4.

Dataset: [OPENNEURO:ds003114](https://openneuro.org/datasets/ds003114/versions/1.0.1), snapshot 1.0.1,
[doi:10.18112/openneuro.ds003114.v1.0.1](https://doi.org/10.18112/openneuro.ds003114.v1.0.1). The paper cites no version. This is the
most recent snapshot; the only other one, 1.0.0, differs in `CHANGES` and `dataset_description.json` alone (shown below). Each file's `id` is
its checksum: `participants.tsv` is git blob 07b4c075fb6e796712dc0a260f8f6a4a382172b2, and `midbrain_fc.files()` lists the `id` of every image read.

Outside inputs: SPM's tissue priors, brain prior and EPI template (github.com/spm/spm12 at commit 03ac9473), the MNI152NLin6Asym T1
template (TemplateFlow), and the AAL atlas. They stand in for the parts of SPM8 and DPABI the paper used.

| Claim | Tested here |
|---|---|
[... 462 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 $TMPDIR/nb.txt | head -c 29000
```

```
in()}, mean {d.PROG.mean():.3f}, mean + 1 SD {d.PROG.mean() + d.PROG.std():.3f}, mean + 2 SD "
      f"{d.PROG.mean() + 2 * d.PROG.std():.3f}, mean - 1 SD {d.PROG.mean() - d.PROG.std():.3f}; women above 339.244: {(d.PROG > 339.244).sum()}")
--- OUT []
   PROG  effect      t     p
  7.210  -0.232 -1.394 0.170
100.965  -0.068 -0.565 0.575
220.105   0.140  1.132 0.264
339.244   0.348  1.856 0.070
paper, S2 Table: -0.232 (t -1.384, p 0.170); -0.068 (-0.565, 0.575); 0.139 (1.132, 0.264); 0.365 (1.882, 0.066)
PROG: minimum 7.21, mean 100.965, mean + 1 SD 220.105, mean + 2 SD 339.244, mean - 1 SD -18.174; women above 339.244: 4


##### 32 markdown
### no-other-bisbas-moderation

> Progesterone does not moderate the relation between estradiol and any BAS subscale.

##### 33 code
for v in ("BASr", "BASd", "BASf"):
    m = gs.moderation(d, d[v])
[... 343 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +57001 $TMPDIR/nb.txt
```

```
0.001        age 0.01-0.08            0          - not_reproduced

--- OUT []

distance from the significant cluster(s) of the deciding reading to the nearest printed medial frontal peak (mm): no cluster


##### 48 markdown
### tab5-bas-reward-rsn-negative

> Higher BAS-reward responsiveness goes with weaker connectivity between the right SN and the dlPFC, for which the table lists three left frontal clusters (superior, medial superior and inferior frontal gyri), and with a right cerebellar cluster.

##### 49 code
frontal = ("left superior frontal", "left IFG", "left BA 10")
w_rew = location_claim("R SN", "BASr", -1, {"left superior frontal": [(-6, 42, 54), (-21, 36, 51)], "right cerebellum": [(6, -51, -48)],
                       "left IFG": [(-54, 33, 6)], "left BA 10": [(-12, 57, 24), (-15, 60, 0)]},
                       lambda f, region: "reproduced" if all(f.values()) else "partially_reproduced" if any(f[k] for k in frontal) else "not_reproduced")
--- OUT []
DECIDING READING: R SN on BASr, sign -, n = 44, df = 41, voxel T > 3.30, smoothness [7.6 7.9 8.2] mm FWHM
  significant clusters: none
[... 359 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import zipfile,re,glob
for f in sorted(glob.glob('paper/*.docx')):
    x=zipfile.ZipFile(f).read('word/document.xml').decode()
    print(f); print(re.sub(r'\s*\|\s*(\|\s*)+',' | ',re.sub(r'<[^>]+>','|',x))[:2500])
E
python3 -c "import nibabel,scipy,statsmodels,pandas,numpy;print('ok')"
curl -s -X POST https://openneuro.org/crn/graphql -H 'Content-Type: application/json' -d '{"query":"{ snapshot(datasetId: \"ds003114\", tag: \"1.0.1\") { readme files(recursive: true) { filename size directory id } } }"}' > $TMPDIR/s.json; head -c 300 $TMPDIR/s.json
python3 - <<'E'
import json,os
s=json.load(open(os.environ['TMPDIR']+'/s.json'))['data']['snapshot']
print(s['readme']); F=[f for f in s['files'] if not f['directory']]
print(len(F)); print([ (f['filename'],f['size']) for f in F if not f['filename'].startswith('sub-')])
import collections; print(collections.Counter(f['filename'].split('_')[-1] for f in F if f['filename'].startswith('sub-')))
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd  python3 -c "
import importlib
for m in 'numpy scipy pandas statsmodels nibabel requests'.split():
    try: importlib.import_module(m); print(m,'ok')
    except Exception as e: print(m,e)"
which uv pip; python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip -q install numpy scipy pandas statsmodels nibabel requests 2>&1 | tail -3
python3 - <<'E'
import json,os
s=json.load(open(os.environ['TMPDIR']+'/s.json'))['data']['snapshot']
print({f['filename']:f['id'] for f in s['files'] if f['filename'].startswith('participants')})
E
for f in participants.json dataset_description.json; do echo "== $f"; curl -sL "https://s3.amazonaws.com/openneuro.org/ds003114/$f"; done
echo "== tsv header"; curl -sL -r 0-160 "https://s3.amazonaws.com/openneuro.org/ds003114/participants.tsv"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd  nproc; export PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=$PWD; P=$TMPDIR/v/bin/python
cat > $TMPDIR/fwe.py <<'E'
import sys,time,numpy as np
from scipy import ndimage as ndi
import group_stats as gs
from midbrain_fc import SHAPE
rng=np.random.default_rng(int(sys.argv[1])); pv=float(sys.argv[2])
g=np.indices(SHAPE); c=np.array(SHAPE)/2
m=(((g-c[:,None,None,None])/np.array([23,29,23])[:,None,None,None])**2).sum(0)<1
n=44;t0=time.time();hit=[];fw=[]
while time.time()-t0<45:
    Y=np.stack([ndi.gaussian_filter(rng.standard_normal(SHAPE).astype('f4'),7.8/3/2.3548)[m] for _ in range(n)])
    X=np.column_stack([rng.standard_normal((n,3)),np.ones(n)])
    t,e,df=gs.glm(Y,X,np.eye(4)[0]); T,_,i=gs.cluster_table(t,e,df,m,pv)
    hit+= [(T[T.sign==s].sig).any() for s in (1,-1)]; fw.append(i['fwhm_mm'].mean())
print('voxels',m.sum(),'p',pv,'one-sided maps',len(hit),'FWE',np.mean(hit),'fwhm est (applied 7.8)',np.mean(fw))
E
cat > $TMPDIR/small.py <<'E'
import numpy as np, pandas as pd
from scipy import stats, ndimage as ndi
import group_stats as gs, midbrain_fc as fc, statsmodels.api as sm
rng=np.random.default_rng(1)
# rigid roundtrip
q=np.array([1.2,-.7,2,.02,-.03,.01]); print('rigid roundtrip',np.allclose(fc.rigid_params(fc.rigid(q)),q))
# slice timing
f=.03; tt=np.arange(230)*2.; times=np.linspace(0,1.94,33); ref=times[16]
y=np.stack([np.sin(2*np.pi*f*(tt+s)) for s in times])[None,None]
o=fc.slice_timing(y,times,ref)[0,0]; tr=np.sin(2*np.pi*f*(tt+ref))
print('slice timing max err interior after',np.abs(o-tr)[:,10:-10].max(),'before',np.abs(y[0,0]-tr).max())
# friston, bandpass
print('friston',fc.friston24(rng.normal(size=(5,6))).shape)
for fr in (.0005,.02,.07,.1): 
    s=np.sin(2*np.pi*fr*tt)[:,None]; print('bandpass',fr,round(float(fc.bandpass(s,.001,.08).std()/s.std()),2))
# partial corr, moderation
n=49; d=pd.DataFrame(dict(E2=rng.gamma(3,2,n),PROG=rng.gamma(1,100,n))); y=rng.normal(size=n)+.01*d.E2*d.PROG/50
r,p=gs.correlation(y,d.PROG,d.E2); m=sm.OLS(y,sm.add_constant(d[['PROG','E2']])).fit(); print('partial p matches OLS',np.isclose(p,m.pvalues['PROG']))
r,p=gs.correlation(y,d.PROG); print('zero-order',np.allclose((r,p),stats.pearsonr(y,d.PROG)))
M=gs.moderation(d,y); X=d.assign(i=d.E2*d.PROG,c=1.); b=np.linalg.lstsq(X.values,y,rcond=None)[0]
print('moderation',np.isclose(M['b_int'],b[2]),np.isclose(M['b_E2'],b[0]),M['df'])
# resels of a box
box=np.zeros(fc.SHAPE,bool); box[10:30,10:35,10:28]=1; a,b_,c=19/2,24/2,17/2
print('resels',gs.resels(box,[2,2,2]),'expected',[1,a+b_+c,a*b_+a*c+b_*c,a*b_*c])
print('sphere',fc.sphere((0,-15,-12)).sum(),fc.sphere((12,-12,-12)).sum())
# location rule and sign
v=np.zeros(fc.SHAPE); 
# realign on a synthetic blob phantom
aff=np.diag([3.438,3.438,4.2,1]); aff[:3,3]=[-110,-110,-70]
base=ndi.gaussian_filter(rng.random((64,64,33)),2.); base=(base-base.min())/np.ptp(base)
g=np.indices(base.shape); base*=ndi.gaussian_filter(((((g-np.array([32,32,16])[:,None,None,None])/np.array([22,24,12])[:,None,None,None])**2).sum(0)<1).astype(float),1)*1000
qs=[np.zeros(6),np.array([.5,-.3,.6,.01,-.008,.005]),np.array([-1,.8,-.5,-.02,.01,.015])]
vols=[ndi.affine_transform(base,np.linalg.inv(np.linalg.inv(aff)@fc.rigid(k)@aff),order=3) for k in qs]
R=fc.realign(np.stack(vols,-1).astype('f4'),aff)
for k,Mx in zip(qs,R): print('realign true',k,'est',fc.rigid_params(Mx@np.linalg.inv(R[0])).round(3))
E
for a in "1 .001" "2 .001" "3 .005"; do OMP_NUM_THREADS=1 timeout 100 $P $TMPDIR/fwe.py $a & done
timeout 100 $P $TMPDIR/small.py & wait
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/img.py <<'E'
import json,base64,os
nb=json.load(open('reproduce_wang_2020_ovarian.ipynb'))
for i,c in enumerate(nb['cells']):
    for j,o in enumerate(c.get('outputs',[])):
        p=o.get('data',{}).get('image/png')
        if p:
            f=f"{os.environ['TMPDIR']}/c{i}_{j}.png"; open(f,'wb').write(base64.b64decode(''.join(p))); print(f)
E
python3 $TMPDIR/img.py
```

```
4
rigid roundtrip True
slice timing max err interior after 0.00029897325191996504 before 0.18253809793403203
friston (5, 24)
bandpass 0.0005 0.99
bandpass 0.02 1.0
bandpass 0.07 0.99
bandpass 0.1 0.05
partial p matches OLS True
zero-order True
moderation True True 45
resels [  1.    30.   296.75 969.  ] expected [1, 30.0, 296.75, 969.0]
sphere 33 33
realign true [0. 0. 0. 0. 0. 0.] est [ 0. -0.  0.  0.  0.  0.]
realign true [ 0.5   -0.3    0.6    0.01  -0.008  0.005] est [ 0.499 -0.299  0.6    0.01  -0.008  0.005]
realign true [-1.     0.8   -0.5   -0.02   0.01   0.015] est [-1.     0.801 -0.5   -0.02   0.01   0.015]
voxels 64144 p 0.001 one-sided maps 144 FWE 0.006944444444444444 fwhm est (applied 7.8) 8.288346357728816
voxels 64144 p 0.001 one-sided maps 218 FWE 0.01834862385321101 fwhm est (applied 7.8) 8.289043020692569
voxels 64144 p 0.005 one-sided maps 118 FWE 0.0 fwhm est (applied 7.8) 8.288177895504163
```

```
/tmp/claude-1001/c9_4.png
/tmp/claude-1001/c29_1.png
/tmp/claude-1001/c41_2.png
```

**Agent calls Bash**

```bash
cd $TMPDIR; for s in sub-117 sub-223 sub-232; do (echo "== $s $(curl -sL --max-time 30 https://s3.amazonaws.com/openneuro.org/ds003114/$s/func/${s}_task-rest_bold.json | tr -d '\n\t ' | grep -oE '"(SliceTiming":\[[^]]*|RepetitionTime":[^,]*|AcquisitionTime":[^,]*|SeriesDescription":[^,]*|TotalReadoutTime":[^,]*)' | cut -c1-260 | tr '\n' ' ')") & done; wait
python3 - <<'E'
import json,os
s=json.load(open(os.environ['TMPDIR']+'/s.json'))['data']['snapshot']
for f in s['files']:
    if 'sub-223' in f['filename'] or 'sub-232' in f['filename']: print(f['filename'],f['size'],f['id'])
E
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c41_2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c9_4.png"
}
```

Result: no output.

**Agent**

## A. Outcomes

My outcomes use the claims file's deciding reading (D1): voxel p < 0.001, normalisation (a), age plus the other hormone as covariates, and O4 (a). "n = 44" is the notebook's deciding sample.

| Claim | My outcome | Reason |
|---|---|---|
| demographics-age-no-difference | reproduced | Cell 15: t(47) = -1.052, p = 0.298. Group sizes, means and d match. |
| fig1-prog-higher-in-lp | reproduced | Cell 17: means 68.172 and 135.125, p = 0.048. It is borderline, with Welch p = 0.050. |
| fig1-e2-similar | reproduced | Cell 18: p = 0.233, and the means match. |
| tab3-e2-prog-correlated | reproduced | Cell 20: r = 0.336, p = 0.018. The correlation comes from the FP group (r = 0.737); in LP it is 0.059. |
| panas-no-difference | blocked (data_missing) | No PANAS data in the archive (see below). |
| tab2-bisbas-no-group-difference | reproduced | Cell 22: p = 0.648, 0.675, 0.700 and 0.744. |
| tab3-subscale-intercorrelations | reproduced | Cell 24: all six r values match the printed ones, with the same significance pattern. |
| tab3-prog-bas-drive-trend | reproduced | Cell 26: partial r = -0.267 (p = 0.067) and zero-order r = -0.269 (p = 0.061). Both are within tolerance and neither is below 0.05. |
| tab3-no-other-hormone-correlations | reproduced | Cell 27: the smallest partial p is 0.229, and all seven r values match. |
| fig2-prog-moderates-e2-bis | reproduced | Cell 29: F(1,45) = 4.494, p = 0.0396, E2 coefficient -0.245. Fragile: p reaches 0.05 or more when any one of six women is left out, one of them sub-223. |
| fig2-conditional-e2-bis-tendencies | reproduced | Cell 31: 0.348 (p = 0.070) and -0.232 (p = 0.170). Both are within tolerance. |
| no-other-bisbas-moderation | reproduced | Cell 33: p = 0.538, 0.806 and 0.390. |
| rsfc-no-group-difference | reproduced, resting on an assumption | Cell 37: no cluster in the deciding reading (smallest corrected p = 0.916). Four of 60 readings have one, all for the left SN at p < 0.005 under normalisation (b) or (c). |
| tab4-prog-rsn-parietal-positive | not_reproduced, resting on an assumption | Cell 39: no significant cluster, T = 1.06 and 0.94 at the peaks. Four of 60 readings reproduce it, all under normalisation (c). |
| tab4-e2-vta-ifg-negative | reproduced, resting on an assumption | Cell 41: k = 127, corrected p < 0.001, T = -5.20 at (51, 12, 15). 52 of 60 readings reproduce it and 8 are partial, all under (c). The effect is not specific to the IFG (B3). |
| tab4-e2-rsn-negative | partially_reproduced, resting on the sample choice | Cell 43: the deciding settings find the left occipital cluster with all 49 files and with 47. They find nothing with n = 44, where the outcome would be not_reproduced (B1). |
| tab4-opposite-hormone-parietal | not_reproduced, resting on an assumption | Cell 45: T = 0.94 and -2.90, with no cluster for either hormone. No reading reproduces it; 9 of 60 are partial. |
| tab5-bas-drive-vta-reward | not_reproduced | Cell 47: 0 of 30 readings. T at the peaks runs from -1.92 to 2.61. |
| tab5-bas-reward-rsn-negative | not_reproduced | Cell 49: 0 of 30 readings. |
| tab5-bis-rsn-dlpfc-positive | not_reproduced | Cell 51: 0 of 30 readings. T = 0.15 and 0.09 at the peaks. |
| tab5-bis-rsn-thalamus-putamen | not_reproduced | Cell 53: 0 of 30 readings. T is negative at both peaks. |
| bas-vta-bis-sn-dissociation | not_reproduced | Cell 55: both claims it depends on fail. BIS also has a cluster for the VTA, the reverse of the claimed pattern. |
| fig3-prog-vta-ofc-negative | not_reproduced, resting on an assumption | Cell 61: partial r = 0.000, zero-order r = -0.069 (p = 0.655). One non-deciding reading of 30 reproduces it (47 women, (c), O4 (b)). The interval, -0.359 to 0.232, still includes the printed r. |
| fig4-prog-moderates-e2-sn-dlpfc | not_reproduced | Cell 63: F = 0.071, p = 0.79. No reading reaches p < 0.05; the smallest p is 0.089. See B2 on how little n = 44 can show. |
| fig4-conditional-e2-sn-dlpfc | not_reproduced, resting on an assumption | Cell 65: -0.0139 (p = 0.508) and 0.0014 (p = 0.972). Four readings are partial, all under (c). |

**Blocked claim, checked in the archive.** The snapshot has 155 files:
- 49 T1 images, 49 BOLD images and 49 BOLD sidecars.
- Eight top-level files. The only table is `participants.tsv`.

The table's header has no affect column, and `participants.json`, the README and `dataset_description.json` do not mention PANAS. No part of the claim can be tested.

## B. Problems

1. **[affects a conclusion] The sample decides tab4-e2-rsn-negative** (`group_stats.subsets`, `LEAD`; cells 34 and 43).
   - The claims file specifies all 49 participants. The n = 44 sample is the author's own choice, stated as such.
   - Dropping the duplicated pair is well justified: the images are byte-identical and the sidecars have the same id.
   - Dropping the three cut runs is reasonable for frontal regions. However, cell 34 says they were found after a first look at the results.
   - The cuts are at the front, so they do not remove the left occipital cluster, which is significant at the deciding settings with 47 and with 49.
   - The conclusion must state this dependence and not give a flat "not reproduced".

2. **[affects a conclusion: its strength, not the outcome] The n = 44 sample is nearly uninformative for the fig4 interaction** (cells 63 and 65).
   - sub-223 ranks second on both PROG and E2, so it carries much of the leverage.
   - From b and F, the interaction's standard error is about 0.00017 without this woman and about 0.00006 with her.
   - The paper's conditional effects imply b of about 0.00018, roughly one standard error at n = 44.
   - The conclusion should rest on the 49-file and "pair as 223" rows (b about 0.00009, p = 0.13), not on F = 0.071. Whether that recording belongs to sub-223 is unknown.

3. **[affects a conclusion: its wording] The E2 effect on VTA connectivity is widespread** (cell 41).
   - There are 20 significant negative clusters, including k = 519 and k = 470 in Rolandic and precentral cortex. The figure shows negative T over much of the cortex.
   - The criterion is met, but this could be a global or physiological effect. It should not be described as a specific VTA-IFG finding.
   - Cell 58 uses the E2 results to show the pipeline can find effects. A diffuse effect is weak evidence for that.

4. **[affects a conclusion: robustness counts only] Normalisations (b) and (c) are poorly aligned** (cells 5 and 6).
   - Reading (b) is off by 6 mm or more in z for 11 of 48 recordings, and (c) for 13 of 48. Cell 6 calls this "a few".
   - With 6 mm midbrain seeds, many of those seeds miss their target. "0 of 30" or "55 of 60 readings" therefore overstates the independent support.
   - Reading (b) is also an ANTs stand-in for DARTEL, which the notebook declares.

5. **[does not affect a conclusion] The analysis mask ignores the cut runs in the 47 and 49 samples** (cell 5, `mask`). It is built without them, so voxels where they have no signal enter those regressions with meaningless values. This weakens the frontal results in those rows only.

6. **[does not affect a conclusion] Some ROI rows have the wrong n** (cells 61 and 63). Women without signal in a sphere are dropped, so "47" has 42 df (n = 46) and "49" has 44 df (n = 48) in several fig4 rows. The actual n is not printed.

7. **[does not affect a conclusion] The cluster correction is conservative** (`cluster_table`).
   - On synthetic null data at about 7.8 mm smoothness, one-sided family-wise error was 5 of 362 maps at voxel p < 0.001 and 0 of 118 at p < 0.005. The nominal rate is 5%.
   - The formulas match SPM's random field theory as I know it. The failed Table 5 claims are nowhere near threshold.

8. **[does not affect a conclusion] The 28-voxel seed was not run** (`sphere`). The paper prints 28 voxels and the notebook uses 33. It reports the mismatch but does not test a smaller sphere.

9. **[does not affect a conclusion] One statement has no output behind it** (cell 58). It says two earlier unseeded runs gave the same outcomes for all claims.

10. **[does not affect a conclusion] Region matching is lenient** (`in_regions`). One voxel of overlap counts, so an insula-peaked cluster is listed as IFG in cell 41. No deciding outcome uses this.

11. **[does not affect a conclusion] Claims file, for its author.** It says PROG with BAS drive fits neither O3 form and gives a zero-order p of about 0.064. The data give zero-order p = 0.061, so the paper prints the partial r with the zero-order p. I found no misreading that changes a criterion.

**Checks that passed.** These functions were correct on synthetic inputs:
- slice timing, realignment and rigid parameters
- band-pass filter
- zero-order and partial correlation, and moderation
- resel counts

The sidecar slice times I read (three runs) are in seconds, as the code assumes. I found no hard-coded results. There is no train/test split, so leakage does not arise, and the paper states no chance level.

## C. What I could not check

- **Registration and seed placement per participant.** Only summary statistics are shown. Overlays of the seeds and the T1 outline on each normalised mean image would settle this.
- **Whether the E2 effect is global.** Needed: the E2 regressions repeated with mean grey-matter connectivity or global signal as a covariate, plus the correlation of E2 with motion.
- **Why the left occipital cluster disappears at n = 44.** Needed: its k, T and corrected p for all five samples, and with each cut run left out singly.
- **The effect of keeping sub-224** (2.55 degrees, over the paper's limit). Needed: the deciding readings without her.
- **Fig. 4 leverage.** Needed: standard errors, leave-one-out results, and the behavioural interaction recomputed at n = 44.
- **The two earlier unseeded runs.** Needed: their outcome tables.
- **Equivalence to SPM8 and DPABI.** I did not re-run the imaging pipeline. A comparison on one participant would be needed.
- **The attempt record.** It was not among my materials, so I took the claims from the claims file only.

## End of run

17 turns, 3 minutes, $1.31 at API prices, result: success.
