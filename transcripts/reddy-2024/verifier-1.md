# reddy-2024 · verifier-1 · run 53262957938

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  find . -type f -size +0 | grep -v '^./\.' | head -100 | xargs ls -la; cat *.py; cat *claims*.y* *claims*.json claims/* 2>/dev/null
```

```
Exit code 3
-rw-r--r-- 1 runner runner 2952314 Jan  2 08:20 ./paper/10.1093-cercor-bhae273.supp-reddy_brainstemsensory_cerebralcortex_supplementary_revisioncercor_bhae273.pdf
-rw-r--r-- 1 runner runner   58502 Jan  2 08:20 ./paper/10.1093-cercor-bhae273.txt
-rw-r--r-- 1 runner runner   48762 Jan  2 08:02 ./reddy-2024.yaml
-rw-r--r-- 1 runner runner 4183509 Jan  2 08:02 ./reproduce_reddy_2024.ipynb
-rw-r--r-- 1 runner runner   54304 Jan  2 08:02 ./sensory.py
"""Loading and analysis of OPENNEURO:ds005009 (Reddy et al. 2024, doi:10.1093/cercor/bhae273).

The paper's tools (AFNI 23.2.12, FSL 6.0.7.2) cannot be installed from a Python lock file, so their
methods are written here. Where each part comes from:

- realign: rigid realignment of echo 1 to the scan's Single Band reference (Methods, Functional MRI
  preprocessing; AFNI 3dvolreg). Least squares, cubic interpolation.
- shift_map, unwarp: distortion correction from the field map (Methods; fsl_prepare_fieldmap and
  fugue). Used only for what the dataset does not hold already corrected (echo images).
- gls: 3dREMLfit, that is, restricted maximum likelihood of an ARMA(1,1) noise model per voxel on
  AFNI's default grid (a from 0 to 0.8, b from -0.8 to 0.8, step 0.1, lag-1 correlation not
  negative), noise independent between runs (Methods, Subject-level model; x.GLM_REML_ICA.sh).
- design: x.GLM_REML_ICA.sh, run by run Legendre polynomials to order 4, motion, rejected components
  padded with zeros, and the task.
[... 198 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json,glob
for f in glob.glob('**/*.ipynb',recursive=True):
    n=json.load(open(f)); print(f)
    for i,c in enumerate(n['cells']):
        print(f"\n=== [{i}] {c['cell_type']}"); print(''.join(c['source']))
        for o in c.get('outputs',[]):
            d=o.get('data',{})
            print('--- out:', ''.join(o.get('text',[])) or ''.join(d.get('text/plain',[])) or o.get('evalue',''), [k for k in d])
E
```

```
<persisted-output>
Output too large (109.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/0d4e2408-a0eb-4d3c-9c2a-8b3b2c062c32/tool-results/bw804lcqg.txt

Preview (first 2KB):
reproduce_reddy_2024.ipynb

=== [0] markdown
# Simultaneous cortical, subcortical and brainstem mapping of sensory activation (Reddy et al. 2024)

Tests the claims of Reddy NA, Clements RG, Brooks JCW, Bright MG (2024), *Cerebral Cortex*,
[doi:10.1093/cercor/bhae273](https://doi.org/10.1093/cercor/bhae273), on
[OPENNEURO:ds005009](https://openneuro.org/datasets/ds005009/versions/1.0.0), snapshot 1.0.0
(doi:10.18112/openneuro.ds005009.v1.0.0). The claims and their criteria are in `claims/reddy-2024.yaml`.

**Version.** The paper cites snapshot 1.0.0, and it is the only snapshot. Files are read into memory at the
versioned address (`urls[0]`) that the snapshot query of OpenNeuro's API returns. The last cell lists every file
read with its id.

**What the dataset holds.** Raw multi-echo functional scans, T1 images and field maps of 15 subjects, and
derivatives: for each of the 60 scans the optimally combined series (225 volumes), the ICA components with the
[... 16 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "reddy-2024.yaml",
 "allow_large": true
}
```

```
1	# Claims for Reddy, Clements, Brooks & Bright (2024), Cerebral Cortex, "Simultaneous cortical,
2	# subcortical, and brainstem mapping of sensory activation", doi:10.1093/cercor/bhae273, with data
3	# in OPENNEURO:ds005009.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-02,
5	# protocol as stated in docs/protocol.md (Reader), version pilot-21.
6	#
7	# Text read: the article as served by PubMed Central (PMC11212354, JATS XML flattened to text), in
8	# paper/10.1093-cercor-bhae273.txt (main text, Methods, figure legends), and the supplement as a PDF
9	# (Supplementary Table 1, Figures 1 to 5, the tSNR methods), read in full. The main figures were not
10	# supplied. Figures 2 and 3 were read as images from the same PMC deposit, through Europe PMC.
11	# Figure 4 was seen only as a thumbnail, so the claims on it rest on its legend and the Results. The
12	# second reader saw Figures 2 to 4 at 800 pixels wide (PMC), and Figure 4 agrees with those claims.
13	#
14	# Code read.
15	# - BrightLab-ANVIL/Reddy_SensoryWholeBrain at b4f5aac35459b076f20a72baab2b8d0aebf1c84a (2024-04-15):
16	#   the subject-level model (x.GLM_REML_ICA.sh), 3dMEMA (x.GLM_Group_WholeBrain.sh) and randomise
17	#   (x.GLM_Group_Brainstem.sh). It has no script for clustering, the paired tests, tSNR, the
18	#   regressor or the medulla mask, and no component labels.
19	# - BrightLab-ANVIL/PreProc_BRAIN at 4cbe1dc3b704b6532ba6435cc17a8406333581f0 (2025-10-08): a shared
20	#   preprocessing library. It holds no script for the tedana call or the percent signal change. Its
[... 644 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/0d4e2408-a0eb-4d3c-9c2a-8b3b2c062c32/tool-results/bw804lcqg.txt",
 "allow_large": true
}
```

```
1	reproduce_reddy_2024.ipynb
2	
3	=== [0] markdown
4	# Simultaneous cortical, subcortical and brainstem mapping of sensory activation (Reddy et al. 2024)
5	
6	Tests the claims of Reddy NA, Clements RG, Brooks JCW, Bright MG (2024), *Cerebral Cortex*,
7	[doi:10.1093/cercor/bhae273](https://doi.org/10.1093/cercor/bhae273), on
8	[OPENNEURO:ds005009](https://openneuro.org/datasets/ds005009/versions/1.0.0), snapshot 1.0.0
9	(doi:10.18112/openneuro.ds005009.v1.0.0). The claims and their criteria are in `claims/reddy-2024.yaml`.
10	
11	**Version.** The paper cites snapshot 1.0.0, and it is the only snapshot. Files are read into memory at the
12	versioned address (`urls[0]`) that the snapshot query of OpenNeuro's API returns. The last cell lists every file
13	read with its id.
14	
15	**What the dataset holds.** Raw multi-echo functional scans, T1 images and field maps of 15 subjects, and
16	derivatives: for each of the 60 scans the optimally combined series (225 volumes), the ICA components with the
17	authors' manual accept and reject labels, and the hand-cut medulla mask. This notebook starts from the combined
18	series, the components and the labels, and makes the rest: motion parameters, registration to the standard brain,
19	subject models, group tests, tSNR and T2*.
20	
[... 1382 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "sensory.py",
 "allow_large": true
}
```

```
1	"""Loading and analysis of OPENNEURO:ds005009 (Reddy et al. 2024, doi:10.1093/cercor/bhae273).
2	
3	The paper's tools (AFNI 23.2.12, FSL 6.0.7.2) cannot be installed from a Python lock file, so their
4	methods are written here. Where each part comes from:
5	
6	- realign: rigid realignment of echo 1 to the scan's Single Band reference (Methods, Functional MRI
7	  preprocessing; AFNI 3dvolreg). Least squares, cubic interpolation.
8	- shift_map, unwarp: distortion correction from the field map (Methods; fsl_prepare_fieldmap and
9	  fugue). Used only for what the dataset does not hold already corrected (echo images).
10	- gls: 3dREMLfit, that is, restricted maximum likelihood of an ARMA(1,1) noise model per voxel on
11	  AFNI's default grid (a from 0 to 0.8, b from -0.8 to 0.8, step 0.1, lag-1 correlation not
12	  negative), noise independent between runs (Methods, Subject-level model; x.GLM_REML_ICA.sh).
13	- design: x.GLM_REML_ICA.sh, run by run Legendre polynomials to order 4, motion, rejected components
14	  padded with zeros, and the task.
15	- bbr: boundary-based registration, the method of FSL's epi_reg (Methods, Whole-brain analysis).
16	- anat_to_mni: ANTs affine and SyN in place of flirt and fnirt (a deviation: fnirt is not in Python).
17	- mema: port of the one-sample path of AFNI's 3dMEMA.R (rmaB, AFNI_23.2.12) with the options of
18	  x.GLM_Group_WholeBrain.sh (-max_zeros 0.25 -model_outliers, Knapp-Hartung on by default).
19	- tfce, randomise: FSL randomise -1 -T -n 1024 (x.GLM_Group_Brainstem.sh): H = 2, E = 0.5,
20	  neighbours by faces (randomise's default), steps of a hundredth of the observed maximum, all 1024
[... 1127 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1093-cercor-bhae273.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  mkdir -p $TMPDIR/t; cat > $TMPDIR/t/q.py <<'E'
import json,urllib.request,collections
q='{ snapshot(datasetId: "ds005009", tag: "1.0.0") { files(recursive: true) { filename size directory } } }'
r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),{"content-type":"application/json","User-Agent":"python"})
F=[f for f in json.load(urllib.request.urlopen(r,timeout=120))["data"]["snapshot"]["files"] if not f["directory"]]
print(len(F)); c=collections.Counter("/".join(f["filename"].split("/")[:2]) for f in F if f["filename"].startswith("deriv")); print(c)
print([(f["filename"],f["size"]) for f in F if "mask" in f["filename"].lower() or "/" not in f["filename"]])
print([f["filename"] for f in F if "sub-06" in f["filename"]][:60])
import re; print([f["filename"] for f in F if re.search("t2|nucle|cuneat|gracil|atlas|mni",f["filename"],re.I)])
E
python3 $TMPDIR/t/q.py
python3 -c "import numba,nibabel,scipy,skimage,ants;print('ok')"; pip list 2>/dev/null | grep -i -E "numba|nibabel|scipy|ants|scikit|statsm|numpy|pandas"
```

```
1121
Counter({'derivatives/optimally_combined': 60, 'derivatives/manual_ica': 60, 'derivatives/ica_components': 60, 'derivatives/medulla_mask': 1})
[('CHANGES', 36), ('dataset_description.json', 833), ('.gitattributes', 427), ('README.md', 341), ('participants.json', 247), ('participants.tsv', 217), ('task-lefthand_events.tsv', 191), ('task-rightfoot_events.tsv', 191), ('task-righthand_events.tsv', 191), ('derivatives/medulla_mask/space-MNI152NLin6ASym_desc-lowermedulla_mask.gz', 128449)]
['sub-06/func/sub-06_task-lefthand_run-1_echo-1_bold.json', 'sub-06/func/sub-06_task-lefthand_run-1_echo-1_bold.nii.gz', 'sub-06/func/sub-06_task-lefthand_run-1_echo-1_sbref.json', 'sub-06/func/sub-06_task-lefthand_run-1_echo-1_sbref.nii.gz', 'sub-06/func/sub-06_task-lefthand_run-1_echo-2_bold.json', 'sub-06/func/sub-06_task-lefthand_run-1_echo-2_bold.nii.gz', 'sub-06/func/sub-06_task-lefthand_run-1_echo-2_sbref.json', 'sub-06/func/sub-06_task-lefthand_run-1_echo-2_sbref.nii.gz', 'sub-06/func/sub-06_task-lefthand_run-1_echo-3_bold.json', 'sub-06/func/sub-06_task-lefthand_run-1_echo-3_bold.nii.gz', 'sub-06/func/sub-06_task-lefthand_run-1_echo-3_sbref.json', 'sub-06/func/sub-06_task-lefthand_run-1_echo-3_sbref.nii.gz', 'sub-06/func/sub-06_task-lefthand_run-2_echo-1_bold.json', 'sub-06/func/sub-06_task-lefthand_run-2_echo-1_bold.nii.gz', 'sub-06/func/sub-06_task-lefthand_run-2_echo-1_sbref.json', 'sub-06/func/sub-06_task-lefthand_run-2_echo-1_sbref.nii.gz', 'sub-06/func/sub-06_task-lefthand_run-2_echo-2_bold.json', 'sub-06/func/sub-06_task-lefthand_run-2_echo-2_bold.nii.gz', 'sub-06/func/sub-06_task-lefthand_run-2_echo-2_sbref.json', 'sub-06/func/sub-06_task-lefthand_run-2_echo-2_sbref.nii.gz', 'sub-06/func/sub-06_task-lefthand_run-2_echo-3_bold.json', 'sub-06/func/sub-06_task-lefthand_run-2_echo-3_bold.nii.gz', 'sub-06/func/sub-06_task-lefthand_run-2_echo-3_sbref.json', 'sub-06/func/sub-06_task-lefthand_run-2_echo-3_sbref.nii.gz', 'sub-06/func/sub-06_task-rightfoot_run-1_echo-1_bold.
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd  mkdir -p $TMPDIR/fsl; curl -sS -m 900 -A generic -o $TMPDIR/fsl/a.tar.bz2 https://fsl.fmrib.ox.ac.uk/fsldownloads/fslconda/public/noarch/fsl-data_atlases-2103.0-0.tar.bz2; ls -la $TMPDIR/fsl; cd $TMPDIR/fsl && tar xjf a.tar.bz2 --wildcards 'data/atlases/*.xml' 'data/atlases/HarvardOxford/HarvardOxford-sub-prob-1mm.nii.gz' 'data/atlases/HarvardOxford/HarvardOxford-cort-prob-1mm.nii.gz' 'data/atlases/Juelich/Juelich-prob-1mm.nii.gz' 'data/atlases/Cerebellum/Cerebellum-MNIfnirt-maxprob-thr0-1mm.nii.gz'; grep -n -i "operc" data/atlases/Juelich.xml
python3 - <<'E'
import json
n=json.load(open('reproduce_reddy_2024.ipynb'))
import base64,os
for i in (5,44,48,26,46):
    for o in n['cells'][i].get('outputs',[]):
        d=o.get('data',{})
        if 'image/png' in d: open(f"{os.environ['TMPDIR']}/t/c{i}.png",'wb').write(base64.b64decode(d['image/png']))
E
ls $TMPDIR/t; echo $TMPDIR
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd  python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip -q install numba nibabel scipy pandas requests 2>&1 | tail -3; cat > $TMPDIR/t/test.py <<'E'
import sys,os,types
sys.path.insert(0,'
import numpy as np, nibabel as nib
import sensory as S
from scipy import stats, ndimage
rng=np.random.default_rng(0)
# MEMA null FPR
n=10;N=40000
dof=380; se=.1*np.exp(rng.normal(0,.4,(n,N)))
for tau in (0,.1,.3):
    b=rng.normal(0,1,(n,N))*np.sqrt(se**2+tau**2)
    sh=se*np.sqrt(rng.chisquare(dof,(n,N))/dof)
    m=np.ones((N,1,1),bool)
    o=S.mema([x[:,None,None] for x in b],[(x/s)[:,None,None] for x,s in zip(b,sh)],m)
    t=o[1].ravel(); print('mema tau',tau,'FPR .001:',(t>stats.t.isf(.001,9)).mean(),' .01:',(t>stats.t.isf(.01,9)).mean())
# GLS null
X=S.design([rng.normal(size=225)]*1,[rng.normal(size=(225,6))],None)
e=rng.normal(size=(425,4000)); y=np.zeros_like(e)
for t in range(1,425): y[t]=.5*y[t-1]+e[t]
task=S.task(__import__('pandas').DataFrame(dict(onset=np.arange(30,480,40),duration=20)))
X=S.design([task],[rng.normal(size=(225,6))],None)
g=S.gls(y[200:].astype(np.float32)+100,X); print('gls dof',g['dof'],'t sd',g['t'].std(),'ab med',np.median(g['ab'],0))
# randomise FPR
mk=np.ones((8,8,8),bool); k=0
for i in range(100):
    mp=[ndimage.gaussian_filter(rng.normal(size=mk.shape),1) for _ in range(10)]
    k+=S.randomise(mp,mk)[1].min()<.05
print('randomise FWE',k/100)
d=os.environ['TMPDIR']+'/fsl/data/atlases/'
def L(p,i=None):
    im=nib.as_closest_canonical(nib.load(d+p)); return (np.asarray(im.dataobj) if i is None else np.asarray(im.dataobj[...,i])),im.affine
bs,aff=L('HarvardOxford/HarvardOxford-sub-prob-1mm.nii.gz',7); cm,_=L('Cerebellum/Cerebellum-MNIfnirt-maxprob-thr0-1mm.nii.gz')
B=bs>=50; cb=np.isin(cm,(1,2,3,4,5,7,17,19,20,22)); z=np.arange(182)-72
print('HO brainstem voxels',B.sum(),'also SUIT lobule',(B&cb).sum(),'I-IV',(B&np.isin(cm,(1,2))).sum())
q=(z>=-34)&(z<=-20); print('z -34..-20 right, brainstem',(B&(np.arange(182)>91)[:,None,None]*1>0)[:,:,q].sum(),'in lobules',(B&cb&(np.arange(182)>91)[:,None,None])[:,:,q].sum())
ins,_=L('HarvardOxford/HarvardOxford-cort-prob-1mm.nii.gz',1)
j=np.any([L('Juelich/Juelich-prob-1mm.nii.gz',i)[0]>=50 for i in range(58,66)],0)
I=ins>=50; l=(np.arange(182)<90)[:,None,None]
print('insula L',(I&l).sum(),'S2 L',(j&l).sum(),'both',(I&j&l).sum())
E
$TMPDIR/v/bin/python $TMPDIR/t/test.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/t/c48.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/t/c46.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/t/c44.png"
}
```

**Agent calls Bash**

```bash
cd  (pdftotext -layout paper/*.pdf - || $TMPDIR/v/bin/pip -q install pypdf && $TMPDIR/v/bin/python -c "
import pypdf,glob
for p in pypdf.PdfReader(glob.glob('paper/*.pdf')[0]).pages: print(p.extract_text())") 2>&1 | head -150; for f in sub-06/func/sub-06_task-righthand_run-1_echo-1_bold.json README.md; do echo; curl -sSL -A generic https://s3.amazonaws.com/openneuro.org/ds005009/$f | head -c 3000; done; curl -sSL -A generic https://raw.githubusercontent.com/netstim/leaddbs/8f6c40057a9c5094ef5ef2a9333c4eda7d7e2e69/ext_libs/dsi_studio/atlas/human/THOMAS.txt
```

```
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
mema tau 0 FPR .001: 0.00125  .01: 0.0106
mema tau 0.1 FPR .001: 0.00215  .01: 0.01625
mema tau 0.3 FPR .001: 0.00215  .01: 0.0169
gls dof 213 t sd 1.0296423 ab med [5. 0.]
randomise FWE 0.06
HO brainstem voxels 30721 also SUIT lobule 2715 I-IV 2284
z -34..-20 right, brainstem 5885 in lobules 862
insula L 6971 S2 L 6194 both 266
```

Result: no output.

Result: no output.

Result: no output.

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd  $TMPDIR/v/bin/python -c "
import pypdf,glob
t='\n'.join(p.extract_text() for p in pypdf.PdfReader(glob.glob('paper/*.pdf')[0]).pages); print(t[t.index('Supplementary Figure 4. Deg'):])" 2>/dev/null
python3 - <<'E'
import json
n=json.load(open('reproduce_reddy_2024.ipynb')); s='\n'.join(''.join(c['source']) for c in n['cells'])
for k in ('t1_corr','t1_mni','epi_reg','Adil','Paxinos','field map','fieldmap'): print(k,s.count(k))
E
```

**Agent calls ToolSearch**

```json
{
 "query": "select:WebSearch"
}
```

Result: not kept, because it reads the paper's text.

Result: no output.

**Agent**

The code checks are done. One lookup is left: whether a public atlas of the cuneate and gracile nuclei exists, which decides if `brainstem-nuclei` is really blocked.

**Agent calls WebSearch**

```json
{
 "query": "human brainstem atlas MNI space cuneate nucleus gracile nucleus NIfTI download Adil 2021 high-resolution interactive atlas brainstem"
}
```

Result: the fetched text is not kept.

**Agent**

## A. Outcomes

30 claims are in the claims file: 29 tested, 1 blocked. My outcomes are 21 reproduced, 6 partially reproduced, 2 not reproduced and 1 blocked. "Six readings" means the O4 cluster readings on functional-space residuals.

| Claim | My outcome | Reason |
|---|---|---|
| s1-contralateral | reproduced | Contralateral S1 voxels: RH 1580, LH 2910, RF 1163, under all readings (cell 12). |
| s1-somatotopy | reproduced | Distance from the midline: foot 7.4 / 1.0 mm, hand 44.8 / 56.0 mm (center / peak, cell 14). |
| s2-activation | reproduced, fragile | RH 522/62, LH 102/293, RF 59/0 (left/right). Fails with MNI-space ACF smoothness (B1). |
| s2-somatotopy | reproduced, fragile | Foot \|x\| 33, hand 48–49. Same dependence (B1). |
| right-hand-fissure-cluster | reproduced, fragile | A separate 140-voxel cluster has 95 voxels within 10 mm of the midline. Lost at k = 170–177 (B1). |
| m1-contralateral | reproduced | RH 197, LH 1285, RF 1045 (cell 22). |
| m1-somatotopy | partially_reproduced | Foot is medial to hand. The RH M1 peak (y = -23) is behind the S1 peak (y = -14), so the anterior part fails. |
| thalamus-hands | reproduced | Pulvinar against VPL: RH 358 > 159, LH 247 > 204. See B8. |
| thalamus-foot-subthreshold | partially_reproduced | 113 of 401 left VPL voxels pass p < 0.005, but 80 thalamic voxels lie in a significant cluster. |
| thalamus-hand-medial-to-foot | reproduced | Hand \|x\| 14.5 / 14, foot 16.4 / 23. The center differs by only 2 mm. |
| cerebellum-hands | reproduced | All four hand and lobule combinations are active under both O6 readings. |
| cerebellum-foot | reproduced | Right I–IV 1725/845, VIIIb 390/300 (O6 a/b). |
| cerebellum-right-hand-contralateral | not_reproduced | 0 significant voxels under every reading. 54 pass p < 0.001 before clustering. |
| putamen-contralateral | reproduced, fragile | 128, 526 and 87 voxels. Partial with MNI-space ACF (B1). |
| putamen-somatotopy | reproduced, fragile | Foot z 9.5 / 11, hand z -1.9 / -2. Fails with MNI-space ACF (B1). |
| insula-foot-only | partially_reproduced | Foot has 53 posterior voxels, but RH has 52. The foot cluster is the same one as in S2. |
| whole-brain-medulla-hands | reproduced, weak | Ipsilateral 234 and 68 voxels. "Outside the cuneate nuclei" rests on 12 and 4 voxels of a proxy region (B5). |
| whole-brain-no-foot-brainstem | not_reproduced | 449 significant brainstem voxels; the criterion says any voxel fails. See B4. |
| brainstem-ipsilateral-clusters | partially_reproduced | RH 98% and LH 95% ipsilateral. Foot has 5 of 24 voxels ipsilateral, with center and peak on the left. |
| brainstem-nuclei | blocked (data_missing) | No nuclei labels in the archive. See B6. |
| brainstem-clusters-distinct | reproduced | RH and RF share 2 voxels (tolerance 0–2); the other pairs share 0. |
| brainstem-hand-foot-position | reproduced | Hand is lateral and inferior under both O7 readings. The foot cluster is on the wrong side, so this does not support the gracile interpretation. |
| paired-hands-whole-brain | reproduced, fragile | All seven regions in both directions. Partial with MNI-space ACF (B1). |
| paired-hands-brainstem | partially_reproduced | R-L: 113 voxels, all on the right. L-R also has 8 (lowest p 0.0029), so the absence fails. |
| tsnr-improvement | reproduced | All six differences are positive in 60 of 60 scans, corrected p ≤ 1e-96. |
| me-ica-degrees-of-freedom | reproduced | 213; 181, 170.75 and 190.5; median 32 rejected components. |
| optimal-echo-time | partially_reproduced | 5 of 6 regions in 45–66 ms; putamen is 39.7. Thalamus (45.4) and medulla (65.2) are close to the bounds. |
| subject-level-hand-lateralization | reproduced | sub-06 7/0 and 5/0, sub-10 5/0 and 5/4 (ipsi/contra, FDR a). FDR b agrees. sub-10 LH is marginal. |
| subject-level-no-foot-brainstem | reproduced, subject to B7 | Only one significant voxel in the right half of the mask, in sub-10. |
| subject-level-overlap | reproduced | Median shares 0.04 and 0.21, against 0 and 0 in the group. sub-10 has no overlap. |

## B. Problems

1. **[affects a conclusion] Smoothness space, cell 10 and `judge`.**
   - Neither the paper nor O4 says in which space the residuals were measured. The notebook runs both spaces but declares that MNI space "does not decide".
   - The cluster simulation runs on the 1 mm MNI grid, where resampling has already smoothed the maps. MNI-space residuals are therefore at least as defensible. They give k = 170–177 (ACF) or 86 (FWHM), against 46–64.
   - Outcomes that change under MNI ACF:
     - s2-activation, s2-somatotopy, right-hand-fissure-cluster and putamen-somatotopy become not reproduced.
     - putamen-contralateral, whole-brain-medulla-hands and paired-hands-whole-brain become partial.
     - insula-foot-only becomes not reproduced.
   - Under MNI FWHM, insula-foot-only becomes reproduced, and whole-brain-medulla-hands becomes partial with face neighbours.
   - If this counts as an open detail, these outcomes are not settled. They should at least be stated as conditional.

2. **[affects a conclusion] Undisclosed departure from M3, `bbr` and `subject`.**
   - The paper and M3 use `epi_reg` *with field map unwarping*. `bbr` is rigid only, and the notebook never says this step was dropped.
   - Cell 7 finds that the deposited images fit the anatomy best after a further -1 to -2 times the field-map shift (99th percentile about 3 voxels, 5 mm). Unwarping in the metadata direction (`j-`, which I confirmed in one sub-06 json) might supply part of that.
   - "As the paper did" (cell 8) is therefore not established for registration. Small-region results are most exposed: medulla, foot side, insula, thalamus.

3. **[affects a conclusion] T1-to-MNI registration is never checked in the output.** `subject` computes `t1_corr` and `t1_mni`, but no cell prints or plots them. ANTs replaces FNIRT (disclosed), and the paper inspected its registrations by eye.

4. **[affects a conclusion] Brainstem and cerebellum labels overlap, cell 46.**
   - I checked the atlases: 2715 voxels of the 50% brainstem also carry one of the tested SUIT lobule labels.
   - In cluster 6, 428 brainstem voxels plus 1311 lobule voxels exceed its size of 1463, so at least 276 are in both. All 428 could be.
   - All three clusters are centered in the cerebellum, which the criterion says to report apart. The literal outcome stands, but it may be cerebellar lobule I–IV activity. The "2 mm inside the edge" variant does not resolve this.

5. **[affects a conclusion] Proxy for "outside the cuneate nuclei", cell 44.** The front half of each mask slice is the author's own stand-in. It is anatomically reasonable but not labelled as an assumption. The left hand passes on 4 voxels.

6. **[does not affect a conclusion] brainstem-nuclei is blocked without explanation, cells 49–50.**
   - I checked the archive (1121 files). The only mask is the lower-medulla mask, with no nuclei, so the block is right as far as the dataset goes.
   - The notebook does not say which atlases were sought. The [Adil et al. atlas](https://scholars.duke.edu/publication/1481996) exists, but I could not confirm an openly downloadable MNI version.
   - Some evidence was available. The cell 48 figure puts most foot voxels at the front edge of the medulla (y about -35), whereas the gracile nucleus is at the back. The few right-sided foot voxels visible there lie beside the hand cluster.

7. **[affects a conclusion] Clusters are clipped to the mask, cell 67.** Significant voxels are intersected with the right half of the medulla mask before clustering. The sub-10 voxel (x = 2.1, t = 5.3) could belong to a larger cluster that leaves the mask under FDR reading (a). "No cluster" is therefore not fully shown.

8. **[does not affect a conclusion] thalamus-hands compares raw counts.** The pulvinar is almost six times larger than the VPL (4501 against 786 mm³). By share, the VPL is more active: about 40% against 15% for RH, and 53% against 12% for LH. The LH peak is also in the VPL. The criterion is met, but "more closely with the pulvinar" is weakly supported.

9. **[does not affect a conclusion] Few noise simulations.** There are 200 per seed, so k varies from 51 to 57. Five seeds agree on every claim judged with them.

10. **[does not affect a conclusion] `_mema1` is not validated against AFNI.** In my null simulation its false positive rate at p < 0.001 was 0.0013 without between-subject variance and 0.0022 with it. I cannot say whether 3dMEMA does the same.

11. **[does not affect a conclusion] Unsupported statement in cell 0.** The two "earlier full analyses", with counts moving up to 70% and m1-somatotopy changing outcome, are not in any output. That outcome should be treated as unstable.

12. **[does not affect a conclusion] subject-level-overlap uses only FDR reading (a).** The criterion names both, although (b) has no meaning outside the medulla. Because the group overlap is exactly 0, any overlap in the median subject passes.

**Checks that passed**
- `gls` gives 213 degrees of freedom, with null t SD 1.03.
- `randomise` had a family-wise error of 6 in 100 null runs.
- The Juelich OP1–OP4 and THOMAS VPL and pulvinar indices match their label files.
- The SPM and FSL response functions are equivalent.
- The task and motion regressors follow M2.
- I found no hard-coded results and no leakage. The clock check uses separate halves of each run.

**Claims file:** I found no misreading of the paper that changes an outcome. O4 omits the residual space (B1).

## C. What I could not check

- **Registration quality:** print `t1_corr` per subject and show T1 and functional overlays at the medulla.
- **Effect of the missing unwarping:** rerun the group maps with field map unwarping in the functional-to-T1 step.
- **Foot brainstem clusters:** count significant voxels in the brainstem that carry no SUIT label.
- **Right-sided foot voxels:** list MNI coordinates and t for all 24 significant voxels.
- **sub-10 foot voxel:** give the size of its cluster before masking.
- **Contralateral VIIIa/b:** give the largest cluster size among the 54 voxels above threshold.
- **Fragile claims:** list the size of each deciding cluster, to compare with k directly.
- **Agreement with AFNI, FSL and tedana:** no reference output was available. I did not rerun the notebook or download the dataset.
- **`docs/protocol.md` and `docs/archives/`:** neither was in the supplied materials, so I worked from your instructions.

## End of run

17 turns, 4 minutes, $1.94 at API prices, result: success.
