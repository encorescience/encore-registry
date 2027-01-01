# mascalchi-2018 · verifier-1 · run 52910793354

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -size +0 | grep -v '^./.claude' | head -100; wc -c $(find . -name '*.py' -o -name '*.ipynb' -o -name '*.y*ml' -o -name '*.md'); ls docs
```

```
Exit code 2
./mascalchi-2018.yaml
./paper/10.1371-journal.pone.0200258.txt
./paper/10.1371-journal.pone.0200258.supp-pone.0200258.s002.doc
./reproduce_mascalchi_2018.ipynb
./sca2.py
 32447 ./mascalchi-2018.yaml
     0 ./.yarnrc.yml
     0 ./pnpm-lock.yaml
703571 ./reproduce_mascalchi_2018.ipynb
 26501 ./sca2.py
762519 total
ls: cannot access 'docs': No such file or directory
```

**Agent calls Bash**

```bash
cat mascalchi-2018.yaml
```

```
<persisted-output>
Output too large (31.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/4848e7ad-937a-419b-a8a2-c6ce7c962418/tool-results/bolimjbtf.txt

Preview (first 2KB):
# Claims for Mascalchi et al. (2018), "Histogram analysis of DTI-derived indices reveals
# pontocerebellar degeneration and its progression in SCA2", PLOS ONE, doi:10.1371/journal.pone.0200258.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md.
#
# Text read: the full text as served by PubMed Central (PMC6042729, JATS flattened to text), with
# the Methods, Table 1 and the legends, and the supplement S1 Appendix (gray and white matter
# segmentation). No PDF was supplied, so Figures 1, 2 and 3 were read as images on the publisher's
# site. S1 Fig (an example segmentation in one patient) was not supplied and not seen; no claim
# rests on it. The dataset was not looked at beyond its title and description on OpenNeuro
# ("SCA2 Diffusion Tensor Imaging", which repeats the subjects and the MRI protocol).
#
# Code: the paper links no code. It names FreeSurfer 5.3, FSL 5.0.8, CAMINO, DTI-TK 2.3.1 and
# "in-house Bash shell scripts", which are not shared. Nothing below is settled by code.
#
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cat sca2.py
```

```
"""Loading and measures for OpenNeuro ds001378, snapshot 00003 (Mascalchi et al. 2018, SCA2 and controls).

Where each choice comes from. M1 to M7 are the shared methods in the opening comment of
claims/mascalchi-2018.yaml, which cite the paper; "assumption" and "standard choice" are the author's.

- Regions (M1). The paper used FreeSurfer 5.3 and edited brainstem and cerebellum by hand. Neither can be run
  here, so the labels come from SynthSeg 2.0 robust (Billot et al. 2023), the network FreeSurfer ships as
  `mri_synthseg --robust`, which gives FreeSurfer's label numbers. Its weights are read from FreeSurfer's own
  server by their SHA-256. ASSUMPTION: these labels stand in for the edited FreeSurfer ones.
- Head motion and eddy currents (M2). Affine, 12 degrees of freedom, each volume to the b0 image, as FDT's
  eddy_correct does, with SimpleITK and mutual information in place of FLIRT. Linear interpolation
  (eddy_correct's default). Gradient directions are rotated by the rotational part (Methods, DTI processing).
- Brain mask (M2). BET at its default threshold 0.5, in the Python version `brainextractor`, on the b0 image
  resampled to 2 mm cubes, which that version needs.
- Tensor (M2). RESTORE (Chang et al. 2005): nonlinear least squares, Geman-McClure reweighting where a residual
  passes 3 noise SDs, exclusion of those measurements, refit. Written here for all voxels at once.
- Noise level (M2, open). Main: from the residuals of a linear fit in the brain. Second: from the air around the
  head in the b0 image. Both are the subject's own images, as M2 asks. ASSUMPTION: the first is the main one,
  because with the second RESTORE leaves out a measurement in most voxels, while its premise is that outliers are
  rare; air is also a poor guide to the noise in the brain with a phased-array coil. Fixed before any group result.
[... 536 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/*.txt | cut -c1-6000 | head -c 60000; file paper/*
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/r.py <<'E'
import json
nb=json.load(open('reproduce_mascalchi_2018.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n##### [{i}] {c['cell_type']}"); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain') or o.get('traceback','')
        t=''.join(t); print('--- OUT',o['output_type'],list(o.get('data',{}))); print(t[:9000])
E
python3 $TMPDIR/r.py > $TMPDIR/nb.txt; wc $TMPDIR/nb.txt; head -c 45000 $TMPDIR/nb.txt
```

```
<persisted-output>
Output too large (44KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/4848e7ad-937a-419b-a8a2-c6ce7c962418/tool-results/bgb6ru5c5.txt

Preview (first 2KB):
 1045  9095 80148 /tmp/claude-1001/nb.txt

##### [0] markdown
# Histograms of diffusion tensor indices in SCA2: Mascalchi et al. (2018) from OpenNeuro ds001378

Paper. Mascalchi M et al. (2018), "Histogram analysis of DTI-derived indices reveals pontocerebellar degeneration and
its progression in SCA2", PLOS ONE, [doi:10.1371/journal.pone.0200258](https://doi.org/10.1371/journal.pone.0200258).

Dataset. [OPENNEURO:ds001378](https://openneuro.org/datasets/ds001378), snapshot 00003, doi:10.18112/openneuro.ds001378.v00003.
The paper cites no version. 00003 is the only snapshot the archive lists, so it is the most recent one. Files are read from
the addresses pinned to it, into memory. The cell after the setup prints the archive's checksum (`id`) of every image read.

Claims. `claims/mascalchi-2018.yaml`, written from the full text served by PubMed Central (PMC6042729) and the supplement
S1 Appendix. M1 to M7 below are the shared methods in its opening comment.

| Claim | Here |
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 mascalchi-2018.yaml | tail -c +1900
```

```
he rates of change need each subject's own time between the two examinations.
# All of these are the paper's own recordings; the paper uses no outside data.
#
# Shared methods, cited by the criteria as M1 to M7. A detail marked "open" is fixed by neither the
# text, the legends, the figures nor the supplement. For each, the first reading is the main one;
# the others are run one at a time, with everything else at its main reading.
#
# M1 Regions (Methods, Gray and white matter segmentation; S1 Appendix; Figure 1). FreeSurfer 5.3 on
#    the T1 image. Cerebrum is the union of the cerebral GM and WM masks; brainstem-cerebellum is the
#    union of the GM and WM masks of brainstem and cerebellum. Surfaces were inspected and corrected
#    by hand, and brainstem and cerebellum were edited by hand (S1 Appendix); the edits are not
#    described well enough to repeat, so an automatic segmentation is a deviation to record.
#    Open: which labels make up cerebral GM. Readings: (a) cortex, cerebral WM and the deep gray
#    nuclei, as S1 Appendix speaks of "subcortical WM and deep GM volumetric structures"; (b) cortex
#    and cerebral WM only. The paper names no labels, so hippocampus, amygdala and the ventral
#    diencephalon are not placed by it; they go with the deep gray nuclei in (a) and are left out in
#    (b), a choice to record. Ventricles are neither GM nor WM and are left out.
# M2 Diffusion processing (Methods, DTI processing). Head motion and eddy current correction with
#    FSL FDT by an affine transformation (the paper does not name the reference image; the b0 image
#    is a standard choice); BET; b-matrix rotated by the rotational part of that transformation;
[... 362 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28900 mascalchi-2018.yaml; echo; echo =====PAPER; tail -c +1500 paper/*.txt | head -c 25000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +26000 paper/*.txt | head -c 6000; echo ====NB; tail -c +1900 $TMPDIR/nb.txt | head -c 22000
```

**Agent calls Bash**

```bash
tail -c +23900 $TMPDIR/nb.txt | head -c 28000
```

Result: not kept, because it reads the paper's text.

```
f the brainstem-cerebellum of the T1 image that lies inside the diffusion image
               ses-01  ses-02
sub-control03   0.990   0.949
sub-control07   0.998   0.886
sub-control16   0.995   0.964
all other subjects: at least 0.983


##### [18] markdown
## Measures and tests under every reading

The claims file lists what the paper leaves open and the readings to run. Each is changed alone, with everything else
at its main reading. Every reading is judged with the three families of the Holm-Bonferroni correction (M6): (a) the 30
comparisons of one analysis, (b) the 15 of one region in one analysis, (c) all 60. The last two rows of the readings,
an ordinary linear fit and the masks without CSF-like voxels, are variants and decide nothing.

##### [19] code
warnings.filterwarnings("ignore", category=pd.errors.PerformanceWarning)
res = {}
for name, how in READINGS.items():
[... 311 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +51900 $TMPDIR/nb.txt | head -c 29000
```

```
+/- 0.01  0.0  0.00009  0.00003  0.00020
MO    peak height   0.09185  0.09 +/- 0.02  0.07031  0.07 +/- 0.01  0.0  0.00005  0.00002  0.00011

                                                               a                                 b                                 c values within        medians, controls            medians, SCA2
reading                                                                                                                                                                                             
main                            partially_reproduced (4/4 tests)  partially_reproduced (4/4 tests)  partially_reproduced (4/4 tests)           2/8  0.100 0.072 0.087 0.092  0.048 0.041 0.045 0.070
M1 b, cerebrum without deep GM  partially_reproduced (4/4 tests)  partially_reproduced (4/4 tests)  partially_reproduced (4/4 tests)           2/8  0.100 0.072 0.087 0.092  0.048 0.041 0.045 0.070
M2, noise level from air        partially_reproduced (4/4 tests)  partially_reproduced (4/4 tests)  partially_reproduced (4/4 tests)           2/8  0.099 0.071 0.088 0.086  0.048 0.040 0.044 0.069
M4 b, trilinear masks           partially_reproduced (4/4 tests)  partially_reproduced (4/4 tests)  partially_reproduced (4/4 tests)           2/8  0.101 0.072 0.087 0.093  0.048 0.041 0.045 0.070
M5 b, voxels with a tensor      partially_reproduced (4/4 tests)  partially_reproduced (4/4 tests)  partially_reproduced (4/4 tests)           2/8  0.103 0.074 0.089 0.095  0.048 0.042 0.046 0.072
M5 c, MD AD RD above zero       partially_reproduced (4/4 tests)  partially_reproduced (4/4 tests)  partially_reproduced (4/4 tests)           2/8  0.104 0.074 0.090 0.092  0.049 0.042 0.046 0.070
variant, linear fit             partially_reproduced (4/4 tests)  partially_reproduced (4/4 tests)  partially_reproduced (4/4 tests)           2/8  0.099 0.071 0.087 0.095  0.048 0.040 0.045 0.072
variant, without CSF            partially_reproduced (4/4 tests)  partially_reproduced
[... 321 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +80900 $TMPDIR/nb.txt; tail -c 3000 $TMPDIR/nb.txt; cat > $TMPDIR/img.py <<'E'
import json,base64,os
nb=json.load(open('reproduce_mascalchi_2018.ipynb'))
print(nb['metadata'])
for i,c in enumerate(nb['cells']):
    print(i,c.get('execution_count'),c.get('metadata')) if c['cell_type']=='code' else None
    for o in c.get('outputs',[]):
        if 'image/png' in o.get('data',{}): open(f"{os.environ['TMPDIR']}/c{i}.png",'wb').write(base64.b64decode(o['data']['image/png']))
E
python3 $TMPDIR/img.py; echo $TMPDIR
python3 -c "import scipy,numpy,pandas,requests;print(scipy.__version__)"
strings -n 6 paper/*.doc | head -60
curl -s https://openneuro.org/crn/graphql -H 'content-type: application/json' -d '{"query":"{ dataset(id:\"ds001378\"){ snapshots{tag created} } snapshot(datasetId:\"ds001378\",tag:\"00003\"){ readme description{Name} files(recursive:true){filename size urls} } }"}' > $TMPDIR/api.json; python3 - <<'E'
import json,os,re,collections
d=json.load(open(os.environ['TMPDIR']+'/api.json'));d=d['data']
print(d['dataset']);s=d['snapshot'];print(s['readme'][:3000]);
f=s['files'];print(len(f),collections.Counter(re.sub(r'.*_','',x['filename']) for x in f))
for x in f:
  if '/' not in x['filename']: print(x)
E
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c10.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c39.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
curl -s "https://openneuro.org/crn/datasets/ds001378/objects/db83feae9d46102f457cd5f829332dff7ed1888f?filename=participants.tsv"
python3 - <<'E'
import json,os,urllib.request,zlib,struct
d=json.load(open(os.environ['TMPDIR']+'/api.json'))['data']['snapshot']['files']
F={x['filename']:x['urls'][0] for x in d}
for n in ["sub-control01/ses-01/anat/sub-control01_ses-01_T1w.nii.gz","sub-SCA206/ses-01/anat/sub-SCA206_ses-01_T1w.nii.gz","sub-SCA206/ses-02/dwi/sub-SCA206_ses-02_dwi.nii.gz","sub-control01/ses-01/dwi/sub-control01_ses-01_dwi.nii.gz"]:
  r=urllib.request.Request(F[n],headers={'Range':'bytes=0-4000'})
  try:
    b=urllib.request.urlopen(r).read(4000);h=zlib.decompressobj(31).decompress(b)
    print(n,struct.unpack('<8h',h[40:56]),struct.unpack('<4f',h[76:92]),[tuple(round(v,2) for v in struct.unpack('<4f',h[280+16*i:296+16*i])) for i in range(3)])
  except Exception as e: print(n,e)
for n in F:
  if n.startswith('sub-SCA206') and n.endswith('bval'): print(n,urllib.request.urlopen(F[n]).read())
E
python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip -q install numpy scipy pandas requests 2>&1 | tail -3
```

Result: the fetched text is not kept.

**Agent**

Both blocked claims hold up so far: the archive has no clinical columns or files. Next I'm testing the helper functions on synthetic inputs.

**Agent calls Bash**

```bash
cat > $TMPDIR/t.py <<'E'
import sys,os; sys.path.insert(0,'
import numpy as np, sca2
rng=np.random.default_rng(0)
print('holm',sca2.holm([.01,.04,.03,.005]),'expect .03 .06 .06 .02')
a=rng.normal(size=9);b=rng.normal(size=16)
from scipy.stats import mannwhitneyu
print('mw',sca2.mann_whitney(a,b),mannwhitneyu(a,b,method='exact').pvalue, 'min p',sca2.mann_whitney(np.arange(9)+100,np.arange(16)))
for i in ('MD','FA','MO'):
  c=sca2.CENTERS[i];print(i,'width',c[1]-c[0],c[[0,-1]])
print('metrics',sca2.metrics(np.array([.7,.71,.72,1.5,9,-1]),'MD')[:3])
# indices: linear and planar tensors, unit check
def P(ev): return np.array([[6,ev[0],ev[1],ev[2],0,0,0]],float)
for ev in ((1.7,.3,.3),(1,1,.3),(1,1,1.0001)): print(ev,{k:round(float(v[0]),3) for k,v in sca2.indices_of(P(ev)).items()})
# fit with own 15 directions
g=rng.normal(size=(15,3));g/=np.linalg.norm(g,axis=1)[:,None];g=np.vstack([[0,0,0],g]);bv=np.r_[0,np.full(15,1000.)]
X=sca2.design(bv,g);n=2000
Q=np.linalg.qr(rng.normal(size=(n,3,3)))[0];ev=np.sort(rng.uniform(.3,1.8,(n,3)),1)[:,::-1]
T=np.einsum('nij,nj,nkj->nik',Q,ev,Q)
t=np.c_[np.full(n,np.log(300.)),T[:,0,0],T[:,1,1],T[:,2,2],T[:,0,1],T[:,0,2],T[:,1,2]]
S=np.exp(t@X.T);w=sca2.indices_of(t)
p,o=sca2.restore(X,S,5.);print('noiseless err',{k:float(np.abs(v-w[k]).max().round(5)) for k,v in sca2.indices_of(p).items()},o.sum())
y=S+rng.normal(0,11,S.shape);p,o=sca2.restore(X,y,11.);f=sca2.indices_of(p)
print('noisy MD/FA bias',np.median(f['MD']-w['MD']),np.median(f['FA']-w['FA']),'dropped frac',(o>0).mean())
bad=y.copy();bad[:,5]*=.4;p,o=sca2.restore(X,bad,11.);print('outlier MD bias',np.median(sca2.indices_of(p)['MD']-w['MD']),'lin',np.median(sca2.indices_of(sca2.linear_fit(X,bad))['MD']-w['MD']),(o>0).mean())
# zero in DWI (as ses-01 CSF): isotropic D=3
S=np.tile(np.exp(np.log(1500)+X[:,1:4].sum(1)*3),(500,1));y=np.abs(S+rng.normal(0,11,S.shape));y[:,[3,8]]=0
p,o=sca2.restore(X,y,11.);print('CSF w/2 zeros MD',np.median(sca2.indices_of(p)['MD']))
# empty-voxel effect on median
v=np.r_[rng.normal(.85,.15,9900)];print('median +2.6% zeros',np.median(v),np.median(np.r_[v,np.zeros(264)]))
# SRM from printed per-patient changes
d=np.array([.062,.014,.161,.273,.094,.098,.201,.048,.057]);yr=np.array([1463,1169,1372,1372,1372,1225,1169,770,1267])/365.25
s=lambda x:x.mean()/x.std(ddof=1);print('srm',s(d),s(d/yr))
# without-CSF rate, SCA2 values printed; controls not printed
r=np.array([1,4]);
boot=[s(rng.choice(d,9)) for _ in range(5000)];print('boot 95% of SRM',np.percentile(boot,[2.5,97.5]))
E
$TMPDIR/v/bin/python $TMPDIR/t.py
python3 - <<'E'
import json
for i in (6,7,8,18): print(i, json.load(open('reproduce_mascalchi_2018.ipynb'))['cells'][i].get('outputs',[{}])[0].get('name') if i!=18 else '')
E
grep -n -i "adopt\|assumption" $TMPDIR/nb.txt sca2.py
```

```
holm [0.03 0.06 0.06 0.02] expect .03 .06 .06 .02
mw 0.18722500275333764 0.18722500275333764 min p 9.789645002998078e-07
MD width 0.050505050505050504 [0. 5.]
FA width 0.030303030303030304 [0. 1.]
MO width 0.08333333333333337 [-1.  1.]
metrics (0.715, 0.7070707070707071, 0.5)
(1.7, 0.3, 0.3) {'MD': 0.767, 'FA': 0.799, 'AD': 1.7, 'RD': 0.3, 'MO': 1.0}
(1, 1, 0.3) {'MD': 0.767, 'FA': 0.484, 'AD': 1.0, 'RD': 0.65, 'MO': -1.0}
(1, 1, 1.0001) {'MD': 1.0, 'FA': 0.0, 'AD': 1.0, 'RD': 1.0, 'MO': 1.0}
noiseless err {'MD': 0.0, 'FA': 0.0, 'AD': 0.0, 'RD': 0.0, 'MO': 0.0} 0
noisy MD/FA bias 0.005014853183337109 0.028792418809063733 dropped frac 0.0055
outlier MD bias 0.007449110968767991 lin 0.02359749241879866 0.799
CSF w/2 zeros MD 3.0037068728844307
median +2.6% zeros 0.8487017383511467 0.8437629795539752
srm 1.3387994929425953 1.424452358330044
boot 95% of SRM [0.99056878 2.40702657]
6 stdout
7 stdout
8 stdout
18 
[... 8 more lines not kept]
```

**Agent**

**Verifier report, round 1: mascalchi-2018**

I read the notebook, `sca2.py`, the claims file, the paper and S1 Appendix. I ran the helper functions on synthetic inputs and queried the OpenNeuro API. I did not re-run the pipeline.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| `baseline-bc-diffusivity-medians` | partially_reproduced | All 3 tests hold under every reading and family (corrected p ≤ 0.0001 in the main reading). 0 of 6 values are within tolerance: SCA2 MD 1.34, AD 1.55, RD 1.24 against 1.11, 1.30, 1.03 (cell 21). |
| `baseline-bc-fa-median` | reproduced | 0.192 against 0.141, corrected p < 0.0001, both values in tolerance under every reading (cell 23). |
| `baseline-bc-mo-median` | reproduced | 0.380 against 0.212, both in tolerance. Corrected p is 0.007, 0.002 and 0.017 for families a, b and c, so the paper's p < 0.001 is not met (cell 25). |
| `baseline-bc-diffusivity-peak-locations` | reproduced, dependent on the M5 reading | All 6 values are in tolerance under every reading except possibly rounding-free checks, which also pass. All tests hold under M5 b and c in all families. Under the claims file's main reading (M5 a) it is reproduced only with family b and partial with a (2/3 tests) and c (1/3) (cell 27). See B1. |
| `baseline-bc-fa-peak-location` | reproduced | 0.152 against 0.121, corrected p ≤ 0.0008. The control value is one bin below the printed 0.18, just inside tolerance (cell 29). |
| `baseline-bc-fa-peak-height` | reproduced | 0.143 against 0.185, corrected p < 0.0001, both in tolerance (cell 31). |
| `baseline-bc-diffusivity-mo-peak-heights` | partially_reproduced | All 4 tests hold everywhere, but only the two MO values are in tolerance (2 of 8). MD controls are 0.100 against 0.14 (cell 33). |
| `baseline-bc-mo-peak-location-same` | reproduced | 0.917 in both groups, uncorrected p = 0.29 in the main reading, never significant after correction (cell 35). |
| `baseline-cerebrum-no-difference` | reproduced | 0 of 15 significant under every reading and family; smallest corrected p is 0.161 across all rows. Five of 15 are below 0.05 uncorrected in the main reading (cell 37). |
| `fig3b-mo-negative-values` | reproduced | SCA2 is higher in 12 of 12 bins below 0, at both visits and under every reading (cell 39). |
| `followup-same-pattern` | reproduced | 14 of 14 in the expected direction under every reading (cell 41). |
| `rate-bc-md-median` | partially_reproduced | The test holds under all deciding readings and families (main corrected p 0.001 to 0.003, so not p < 0.001). The SCA2 rate of 0.025 is outside 0.010 ± 0.014 in the main reading; at most 1 of 2 values is in tolerance (cell 43). See B2. |
| `rate-other-metrics-no-difference` | not_reproduced | The RD median is significant under every deciding reading and family, and the AD median under most (cell 45). See B2. |
| `srm-bc-md-median` | reproduced, dependent on the M5 reading | Reading M5 c gives 1.19 (change) and 1.27 (rate), and M5 b gives 1.24. The main reading gives 1.34 and 1.43, which is not reproduced; M4 b (1.312) passes narrowly (cell 47). See B1 and B3. |
| `rate-clinical-no-correlation` | blocked: data_missing | The snapshot has no triplets, disease duration, IACRS or ICARS. |
| `srm-md-between-clinical-scales` | blocked: data_missing | The snapshot has no IACRS or ICARS scores. |

**Archive check for the blocked claims.** 00003 is the only snapshot, with 257 files. `participants.tsv` has only ID, group, age, gender and the interval between visits. There is no phenotype folder, and the README and file list contain no clinical scores.
- No part of the correlation claim can be tested.
- For the second claim, only the MD half can be computed. Comparing it with the paper's printed 1.0 and 1.3 would not meet the criterion. That comparison would give "between" under M5 c (1.19) but not under the main reading (1.34).

## B. Problems

1. **[affects a conclusion] The outcome depends on the M5 reading, and the notebook departs from the claims file's main one (cells 19, 27, 47).** Cell 27 calls M5 c "the adopted reading", but the claims file makes M5 a the main one. The visible notebook gives no rule for the switch or for when it was made.
   - The switch changes two claims: peak locations and SRM.
   - It is defensible. The claims file says Figure 3b has MD and RD empty at 0, while M5 a puts 2.6% of control voxels there. One patient's MD, AD and RD "peak" also sits at 0, which is an artifact of voxels with no value.
   - It must be stated as a post-hoc choice, applied to every claim, with the M5 a outcomes shown beside it.

2. **[affects a conclusion] The segmentation substitute drives the longitudinal results (`Segmenter`, `region_masks`; cells 10, 21, 43, 45).** The paper edited brainstem and cerebellum by hand. The SynthSeg labels are unedited, and cell 10 shows them enclosing the bright fluid between the folia in patients.
   - With the "without CSF" masks, 5 of 6 diffusivity medians fall in tolerance.
   - With those masks the MD rate test fails in all three families, although both rate values are then in tolerance (0.001 and 0.011).
   - With those masks the "no other rate differs" claim is reproduced in families a and c.
   - The assumption is stated and the variant is shown. Even so, the excess AD and RD rates cannot be read as evidence against the paper, and the MD rate result is not robust. The conclusions must say so.

3. **[affects a conclusion] The SRM match is weak evidence (cell 47).** The patients' median MD rate is about 2.5 times the paper's, so a matching ratio does not mean a matching change. Resampling the nine printed changes gives a rough 95% range of 1.0 to 2.4, and leaving out one patient gives 1.22 to 1.55.

4. **[affects a conclusion] The two visits differ technically (cells 8, 16).** At baseline, 0.7 to 0.9% of region voxels have b0 = 0, against none at follow-up. CSF MD falls in 24 of 25 subjects.
   - Under M5 a those voxels count as zero, which lowers the baseline median and inflates the change. This fits the control rate dropping from 0.004 to 0.002, and the SRM from 1.34 to about 1.2, under M5 b and c.
   - Both groups are affected, so it does not by itself explain the group difference.

5. **[does not affect a conclusion] Sensitivity checks cover only some claims (cells 43, 47).** sub-SCA206 has 11 directions at follow-up, and three controls have the region cut at follow-up. The notebook tests their exclusion for the MD rate (uncorrected p only), and SCA206 for the SRM. It does not test exclusion for the AD and RD rates, which decide `rate-other-metrics-no-difference`.

6. **[does not affect a conclusion] Intervals differ from the paper (cell 14).** SCA2 is 3.40 ± 0.56 years against 3.6 ± 0.7, and the control minimum is 1.64 against 1.9. Three patients share exactly 1372 days. This changes rates per year slightly, not the raw change.

7. **[does not affect a conclusion] The SynthSeg port is not validated (`Segmenter`).** It is a re-implementation with its own cropping and simplified postprocessing, and no comparison with the official tool is shown. Volumes, between-visit correlations and the outlines look plausible.

8. **[does not affect a conclusion] p < 0.001 is not reported explicitly.** M6 asks whether it is also met. The corrected p-values are printed, but no cell says so. It fails for the MO median, for the MD rate, and for the diffusivity peak locations in the main reading.

9. **[does not affect a conclusion] The tolerances are generous (claims file).** The full interquartile range is used as a plus-or-minus margin. This follows the claims file's stated rule and is not a misreading.

**Checks that passed**
- All results derive from files loaded from the pinned snapshot. The expected values in the code match the claims file and Table 1.
- Holm correction, exact Mann-Whitney, bin widths and centers, the MD, FA, AD, RD and MO formulas, and units are correct on synthetic inputs.
- RESTORE recovers noiseless tensors exactly and resists a planted outlier better than the linear fit.
- The SRM recomputed from the printed changes matches: 1.34 and 1.42, against 1.343 and 1.430 (rounding).
- There is no train/test step, so leakage does not apply, and the paper states no chance level.
- I found no misreading of the paper's text or Table 1 in the claims file.

## C. What I could not check

- **Figures 1 to 3 of the paper.** They are not in my materials, so I rely on the claims file for "MD and RD are empty at 0", which supports M5 c.
- **When choices were made.** I cannot confirm that the main noise level was "fixed before any group result", or when M5 c was adopted. A dated note would help.
- **How close the "without CSF" rate tests are to significance.** Cells 43 and 45 print only pass or fail for that variant. Printing its raw and corrected p-values for the MD, AD and RD rates would settle it.
- **Whether the AD and RD rate findings survive the exclusions in B5.** Corrected p-values without sub-SCA206 and without controls 03, 07 and 16 would show this.
- **Segmentation and registration quality in all 50 sessions.** Only three baseline sessions are pictured. Outlines for every patient at both visits, and a comparison with official `mri_synthseg` output on a few scans, would allow it.
- **Which patient has its peak at 0, and why.** Per-subject peak values with IDs and the share of no-value voxels would show it.

## End of run

16 turns, 2 minutes, $1.14 at API prices, result: success.
