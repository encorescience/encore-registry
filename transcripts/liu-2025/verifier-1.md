# liu-2025 · verifier-1 · run 49213529112

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls -la; ls paper docs 2>/dev/null; find . -maxdepth 3 -type f | head -50
```

```
total 2012
drwxr-xr-x 6 runner runner     4096 Dec 14 04:49 .
drwxr-xr-x 8 runner runner     4096 Dec 14 04:49 ..
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 14 04:31 .bash_profile
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 14 04:31 .bashrc
drwxr-xr-x 5 runner runner     4096 Dec 14 04:49 .claude
-rw-r--r-- 1 runner runner        0 Dec 14 04:49 .env
-rw-r--r-- 1 runner runner        0 Dec 14 04:49 .env.development
-rw-r--r-- 1 runner runner        0 Dec 14 04:49 .env.development.local
-rw-r--r-- 1 runner runner        0 Dec 14 04:49 .env.local
-rw-r--r-- 1 runner runner        0 Dec 14 04:49 .env.production
-rw-r--r-- 1 runner runner        0 Dec 14 04:49 .env.production.local
-rw-r--r-- 1 runner runner        0 Dec 14 04:49 .env.test
-rw-r--r-- 1 runner runner        0 Dec 14 04:49 .env.test.local
drwx------ 2 runner runner     4096 Dec 14 04:49 .git
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 14 04:31 .gitconfig
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 14 04:31 .github
-rw-r--r-- 1 runner runner        0 Dec 14 04:49 .gitmodules
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 14 04:31 .idea
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 14 04:31 .mcp.json
[... 54 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "liu-2025.yaml"
}
```

```
1	# Claims for Liu et al. (2025), "Mapping of blood flow and slow speckle tissue dynamics using
2	# laser speckle contrast imaging", Biomedical Optics Express, doi:10.1364/boe.570754, tested on
3	# DANDI:001541.
4	#
5	# Provenance: written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub
6	# Actions"), 2026-12-08, protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
7	#
8	# Text read: the version of record, open access, as served by Europe PMC (PMC12684006, JATS XML
9	# flattened; paper/10.1364-boe.570754.txt): main text, Materials and methods, figure legends,
10	# Discussion. The paper has no supplement. No PDF was supplied. The flattened text drops the
11	# three display equations; they were read from the same record's JATS XML on Europe PMC
12	# (fullTextXML for PMC12684006) and are, as transcribed there (to be checked against the
13	# version of record before use):
14	#   Eq. 1  K(T) = std(I(T)) / <I(T)>
15	#   Eq. 2  K_FSD(T) = beta^0.5 { rho1^2 [e^(-2 sqrt(x1)) (4 x1 + 6 sqrt(x1) + 3) - 3 + 2 x1] / (2 x1^2)
16	#            + 8 rho1 (1 - rho1) [e^(-sqrt(x1)) (2 x1 + 6 sqrt(x1) + 6) - 6 + x1] / x1^2
17	#            + (1 - rho1)^2 }^0.5,  x1 = T / tau_c1  (multiple scattering, unordered motion)
18	#   Eq. 3  K_SSD(T) = beta'^0.5 { rho'^2 [e^(-2 x2) - 1 + 2 x2] / (2 x2^2)
19	#            + 4 rho' (1 - rho') [e^(-x2) - 1 + x2] / x2^2 + (1 - rho')^2 }^0.5,  x2 = T / tau_c2
20	#   with beta' = beta (1 - rho1)^2 and rho' = rho2 / (1 - rho1), so rho2 = rho' (1 - rho1).
[... 370 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "lsci.py"
}
```

```
1	"""Loading and measures for the laser speckle data of dandiset 001541.
2	
3	Liu et al. (2025), "Mapping of blood flow and slow speckle tissue dynamics using laser speckle
4	contrast imaging", Biomedical Optics Express, doi:10.1364/boe.570754.
5	
6	The dandiset holds, per mouse and per kind of recording (FSD, 4.4 ms frames; SSD, 100 ms
7	frames), two NWB files written by matnwb: a `Contrast` file with the spatial contrast K at each
8	synthetic exposure time (`processing/contrast/K`, time point x exposure x 1440 x 1080, and
9	`Texp` in ms) and a `Fitting` file with the fitted maps (`processing/fitting_results/Beta`,
10	`Rho`, `Tau`, `R`, time point x 1440 x 1080). The time points are stored as `timestamps` that
11	say "seconds" and hold hours after the occlusion (0 is the pre-stroke baseline). Files are
12	streamed from the archive at the pinned version; nothing is written to disk.
13	
14	Where the parameters come from:
15	
16	- The models are Eqs. 2 and 3 of the paper (Materials and methods, "Theory and model fitting
17	  for fast and slow dynamics"), as transcribed in the claims file's header. FSD is fit over
18	  T from 4.4 to 440 ms with beta fixed, SSD over T from 1 to 40 s with beta' fixed to K^2 at
19	  the first fitting time point, rho in [0, 1] (same passage, paragraph 5). `fit_pixel` is used
20	  only to check the deposited maps against the deposited contrast; the claims use the
[... 239 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'EOF'
import json
nb=json.load(open('reproduce_liu_2025.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n======== CELL {i} [{c['cell_type']}] ========")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: print('--OUT--\n'+''.join(o['text'])[:6000])
        elif 'data' in o:
            d=o['data']
            if 'text/plain' in d: print('--OUT(data)--\n'+''.join(d['text/plain'])[:6000])
            if 'image/png' in d: print('[image]')
        elif o.get('output_type')=='error': print('ERROR', o.get('ename'), o.get('evalue'))
EOF
```

```
<persisted-output>
Output too large (68.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/49c41ffc-6836-430c-9093-28f8a85067dc/tool-results/bunydzch6.txt

Preview (first 2KB):
======== CELL 0 [markdown] ========
# Liu et al. (2025) on DANDI:001541: blood flow and slow speckle dynamics

Paper: Liu et al. (2025), "Mapping of blood flow and slow speckle tissue dynamics using laser
speckle contrast imaging", Biomedical Optics Express, doi:10.1364/boe.570754. The claims file
`claims/liu-2025.yaml` was written from the version of record (Europe PMC, PMC12684006); the
paper has no supplement and links no code.

Dataset: DANDI:001541, version 0.260921.1805 (doi:10.48324/dandi.001541/0.260921.1805). The
paper names the dandiset without a version. This is the only published version, and the draft
has the same 12 assets and size and was last modified when it was published, so it is pinned.

The dandiset holds, for three mice, the spatial contrast K(T) at synthetic exposure times and
the fitted maps (beta, rho, tau_c, R) of the FSD (4.4 ms frames) and SSD (100 ms frames)
recordings at each time point of the stroke experiment. It holds no oblique-illumination
recordings, no phantom recording, no OCT and no code.
[... 20 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/49c41ffc-6836-430c-9093-28f8a85067dc/tool-results/bunydzch6.txt"
}
```

```
1	
2	======== CELL 0 [markdown] ========
3	# Liu et al. (2025) on DANDI:001541: blood flow and slow speckle dynamics
4	
5	Paper: Liu et al. (2025), "Mapping of blood flow and slow speckle tissue dynamics using laser
6	speckle contrast imaging", Biomedical Optics Express, doi:10.1364/boe.570754. The claims file
7	`claims/liu-2025.yaml` was written from the version of record (Europe PMC, PMC12684006); the
8	paper has no supplement and links no code.
9	
10	Dataset: DANDI:001541, version 0.260921.1805 (doi:10.48324/dandi.001541/0.260921.1805). The
11	paper names the dandiset without a version. This is the only published version, and the draft
12	has the same 12 assets and size and was last modified when it was published, so it is pinned.
13	
14	The dandiset holds, for three mice, the spatial contrast K(T) at synthetic exposure times and
15	the fitted maps (beta, rho, tau_c, R) of the FSD (4.4 ms frames) and SSD (100 ms frames)
16	recordings at each time point of the stroke experiment. It holds no oblique-illumination
17	recordings, no phantom recording, no OCT and no code.
18	
19	| Claim | Tested here |
20	|---|---|
[... 585 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/49c41ffc-6836-430c-9093-28f8a85067dc/tool-results/bunydzch6.txt",
 "offset": 606,
 "limit": 500
}
```

```
606	    ax[k].set_title(f'sub-{sub}, mask b ({100 * out:.2f}% above 0.12)'); ax[k].set_xlabel('rho2'); ax[k].legend()
607	plt.tight_layout(); plt.show()
608	--OUT--
609	sub-001 mask a: mean rho2 vessel 0.0187 (0.028 +/- 0.0028: False), parenchyma 0.0355 (0.038 +/- 0.0038: True); both: False
610	sub-001 mask b: mean rho2 vessel 0.0215 (0.028 +/- 0.0028: False), parenchyma 0.0360 (0.038 +/- 0.0038: True); both: False
611	sub-002 mask a: mean rho2 vessel 0.0129 (0.028 +/- 0.0028: False), parenchyma 0.0252 (0.038 +/- 0.0038: False); both: False
612	sub-002 mask b: mean rho2 vessel 0.0144 (0.028 +/- 0.0028: False), parenchyma 0.0253 (0.038 +/- 0.0038: False); both: False
613	sub-003 mask a: mean rho2 vessel 0.0251 (0.028 +/- 0.0028: False), parenchyma 0.0386 (0.038 +/- 0.0038: True); both: False
614	sub-003 mask b: mean rho2 vessel 0.0260 (0.028 +/- 0.0028: True), parenchyma 0.0386 (0.038 +/- 0.0038: True); both: True
615	
616	--OUT(data)--
617	<Figure size 1300x300 with 3 Axes>
618	[image]
619	
620	======== CELL 33 [markdown] ========
621	> fig2c-rho2-not-zero-in-vessels: for most vessel pixels rho2 does not approach zero (criterion: more than half above 0.0028).
622	
623	======== CELL 34 [code] ========
624	for (sub, rd), r in F2.items():
625	    print(f'sub-{sub} mask {rd}: fraction of vessel pixels with rho2 > 0.0028: {r["nz"]:.4f}; '
[... 461 more lines not kept]
```

**Agent**

Notebook, helper module and claims file are read. Next I'm testing the helper functions on synthetic inputs and checking the archive and the paper.

**Agent calls Bash**

```bash
cd  python3 - <<'EOF'
import numpy as np, lsci
from scipy import ndimage
# models: limits
T=np.array([1e-6,1e6]); print('fsd limits', lsci.k_fsd(T,0.7,0.9,1.0)**2, 'expect ~0.7 and 0.7*(0.1)^2=',0.7*0.01)
print('ssd limits', lsci.k_ssd(T,0.7,0.9,1.0)**2)
# recover params
Tf=np.array([4.4*k for k in [1,2,3,4,5,6,8,10,12,15,20,25,30,40,50,60,70,80,90,100]])
k=lsci.k_fsd(Tf,0.6992,0.95,0.35); print('fit fsd', lsci.fit_pixel(Tf,k,'FSD',0.6992))
Ts=np.arange(1000,40001,1000.); k=lsci.k_ssd(Ts,0.002,0.6,2000.); print('fit ssd', lsci.fit_pixel(Ts,k,'SSD',0.002))
# registration sign test
rng=np.random.default_rng(0)
base=ndimage.gaussian_filter(rng.standard_normal((1440,1080)),4)+5
for dy,dx in [(10,-18),(-26,0),(44,-24)]:
    moved=np.full_like(base,5.0); 
    # moved[y,x] = base[y-dy, x-dx]  (content moved by +dy,+dx)
    moved=np.roll(np.roll(base,dy,0),dx,1)
    est=lsci.estimate_shift([moved],[base])
    back=lsci.shift_map(moved.astype(np.float32),est[0],est[1])
    ok=np.isfinite(back)
    print('true',dy,dx,'est',est[:2],'resid',np.nanmax(np.abs(back[ok]-base[ok])) if ok.any() else None, 'corr', np.corrcoef(back[ok],base[ok])[0,1])
EOF
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
cd  ls ~/.venv* .venv 2>/dev/null; which -a python python3 uv pip 2>/dev/null; python3 -m pip --version
```

```
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
/opt/hostedtoolcache/Python/3.13.18/x64/python
/usr/bin/python
/bin/python
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3
/usr/bin/python3
/bin/python3
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
/opt/hostedtoolcache/Python/3.13.18/x64/bin/pip
/usr/bin/pip
/bin/pip
pip 26.3 from /opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/pip (python 3.13)
```

**Agent calls Bash**

```bash
cd  /usr/bin/python3 -c "import numpy, scipy; print(numpy.__version__)" 2>&1; uv venv $TMPDIR/v -q && uv pip install -q --python $TMPDIR/v/bin/python numpy scipy h5py 2>&1 | tail -3; $TMPDIR/v/bin/python -c "import numpy,scipy;print('ok')"
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import numpy, scipy; print(numpy.__version__)
    ^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'numpy'
ok
```

**Agent calls Bash**

```bash
cd  $TMPDIR/v/bin/python - <<'EOF'
import sys, types
sys.modules['remfile']=types.ModuleType('remfile')
d=types.ModuleType('dandi'); da=types.ModuleType('dandi.dandiapi'); da.DandiAPIClient=object
sys.modules['dandi']=d; sys.modules['dandi.dandiapi']=da
import numpy as np, lsci
from scipy import ndimage
T=np.array([1e-6,1e6]); print('fsd limits', lsci.k_fsd(T,0.7,0.9,1.0)**2, 'expect 0.7,', 0.7*0.01)
print('ssd limits', lsci.k_ssd(T,0.7,0.9,1.0)**2)
Tf=np.array([4.4*k for k in [1,2,3,4,5,6,8,10,12,15,20,25,30,40,50,60,70,80,90,100]])
k=lsci.k_fsd(Tf,0.6992,0.95,0.35); print('fit fsd', lsci.fit_pixel(Tf,k,'FSD',0.6992))
Ts=np.arange(1000,40001,1000.); k=lsci.k_ssd(Ts,0.002,0.6,2000.); print('fit ssd', lsci.fit_pixel(Ts,k,'SSD',0.002))
rng=np.random.default_rng(0)
base=ndimage.gaussian_filter(rng.standard_normal((1440,1080)),4)+5
for dy,dx in [(10,-18),(-26,0),(44,-24),(0,-46)]:
    moved=np.roll(np.roll(base,dy,0),dx,1)
    est=lsci.estimate_shift([moved],[base])
    back=lsci.shift_map(moved.astype(np.float32),est[0],est[1]); ok=np.isfinite(back)
    print('true',dy,dx,'est',est[:2],'corr after', round(np.corrcoef(back[ok],base[ok])[0,1],3))
# core_box size
print('box px', lsci.core_box((500,500),75).sum(), lsci.core_box((500,500),150).sum())
EOF
```

```
fsd limits [0.69905859 0.00700107] expect 0.7, 0.006999999999999999
ssd limits [0.70000658 0.00700082]
fit fsd (0.9499999999999941, 0.349999999999981)
fit ssd (0.5999999999997271, 1999.9999999974134)
true 10 -18 est (np.int64(10), np.int64(-18)) corr after 1.0
true -26 0 est (np.int64(-26), np.int64(0)) corr after 1.0
true 44 -24 est (np.int64(44), np.int64(-24)) corr after 1.0
true 0 -46 est (np.int64(0), np.int64(-46)) corr after 1.0
box px 5476 22500
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s "https://api.dandiarchive.org/api/dandisets/001541/versions/0.260921.1805/" > ver.json; $TMPDIR/v/bin/python - <<'EOF'
import json
v=json.load(open('ver.json'))
for k in ['name','description','assetsSummary','about','keywords']:
    print(k, ':', json.dumps(v.get(k),indent=0)[:2500])
EOF
curl -s "https://api.dandiarchive.org/api/dandisets/001541/versions/0.260921.1805/assets/?page_size=100" > assets.json
$TMPDIR/v/bin/python -c "
import json;a=json.load(open('assets.json'));print(a['count'])
for r in a['results']: print(r['path'], r['size'])"
curl -s "https://api.dandiarchive.org/api/dandisets/001541/versions/" | head -c 1500
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; $TMPDIR/v/bin/python - <<'EOF'
import json, urllib.request
a=json.load(open('assets.json'))
for r in a['results']:
    m=json.load(urllib.request.urlopen(f"https://api.dandiarchive.org/api/assets/{r['asset_id']}/"))
    ws=m.get('wasGeneratedBy',[]); subj=[x for x in m.get('wasAttributedTo',[])]
    print(r['path'])
    print('  subj', [(s.get('identifier'),s.get('sex',{}).get('name'),s.get('age',{}).get('value'),s.get('genotype'),s.get('strain',{}).get('name') if s.get('strain') else None) for s in subj])
    for w in ws: print('  gen', w.get('name'), '|', (w.get('description') or '')[:300])
    print('  measured', m.get('variableMeasured'))
EOF
```

```
sub-001/sub-001_ses-20240709_obj-z6i7uy_image.nwb
  subj [('001', 'Female', 'P31W', None, None)]
  gen Acquisition session | LSCI FSD imaging of headfixed mouse
  gen Metadata generation | Metadata generated by DANDI cli
  measured [{'value': 'ProcessingModule', 'schemaKey': 'PropertyValue'}]
sub-001/sub-001_ses-20240709_obj-139yriy_image.nwb
  subj [('001', 'Female', 'P31W', None, None)]
  gen Acquisition session | LSCI SSD imaging of headfixed mouse
  gen Metadata generation | Metadata generated by DANDI cli
  measured [{'value': 'ProcessingModule', 'schemaKey': 'PropertyValue'}]
sub-001/sub-001_ses-20240709_obj-1wcj2w_image.nwb
  subj [('001', 'Female', 'P31W', None, None)]
  gen Acquisition session | LSCI FSD imaging of headfixed mouse
  gen Metadata generation | Metadata generated by DANDI cli
  measured [{'value': 'ProcessingModule', 'schemaKey': 'PropertyValue'}]
sub-002/sub-002_ses-20240722_obj-2cjgio_image.nwb
  subj [('002', 'Female', 'P32W', None, None)]
  gen Acquisition session | LSCI FSD imaging of headfixed mouse
  gen Metadata generation | Metadata generated by DANDI cli
  measured [{'value': 'ProcessingModule', 'schemaKey': 'PropertyValue'}]
[... 41 more lines not kept]
```

**Agent calls Grep**

```json
{
 "pattern": "week|ROI|region in|1.5 h|90 min|reperfusion|0\\.72|three mice|two mice|widespread|first fitting|registered|aligned",
 "path": "paper/10.1364-boe.570754.txt",
 "output_mode": "content"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  $TMPDIR/v/bin/python - <<'EOF'
import re
L=open('paper/10.1364-boe.570754.txt').read().split('\n')
pat=re.compile(r'week|ROI|region in|1\.5 h|90 min|reperfusion|0\.72|mice|widespread|first fitting|regist|align|box|Fig\. 1|Figure 1|Fig\. 2|Fig\. 3|Fig\. 4|Data avail',re.I)
for i in [21,49,55,59,69,81,83,85,89,91,93]:
    s=L[i-1]
    for m in pat.finditer(s):
        a=max(0,m.start()-250); print(f'[{i}] ...{s[a:m.end()+250]}...\n')
EOF
```

Result: not kept, because it reads the paper's text.

**Agent**

**A. Outcomes** (all 21 claims in `liu-2025.yaml`)

| Claim | Outcome | Reason |
|---|---|---|
| fig1b-oblique-vessel-contamination | blocked (data_missing) | The archive's 12 assets are only FSD/SSD Contrast and Fitting files (API asset list, cell 19). There is no oblique-illumination recording. |
| fig1c-tau-c1-means | blocked (data_missing) | Oblique data are absent. The epi value of 0.36 ± 0.036 ms is matched only by sub-001 (0.373 ms over all pixels). sub-002 (0.264) and sub-003 (0.445) do not match (cell 24). |
| fig1c-tau-c2-epi-vs-oblique | blocked (data_missing) | Oblique data are absent. The epi part can be computed, and it fails in every mouse: mean tau_c2 is 2.25, 2.98 and 2.92 s against 1.8 ± 0.18 (cell 24). This only counts if Figure 1 uses one of these baselines. |
| fig1d-fit-accuracy | blocked (data_missing) | Oblique data are absent. The epi part holds: median R is 0.98 to 0.999, and the median correlation is higher still (cells 15, 24). |
| fig1d-epi-higher-kssd | blocked (data_missing) | There is no oblique recording. |
| beta-calibration | blocked (data_missing) | There is no phantom recording in the archive. The stored FSD beta is 0.6992 (cell 9), but that is a fitting constant, not the phantom measurement. |
| fig2a-fsd-highest-in-vessels | reproduced | For 3 mice × 2 masks, vessel medians exceed parenchyma medians for both rho1 and 1/tau_c1 (cell 28). The 1/tau_c1 half is true by construction (problem 3). |
| fig2b-rho2-lower-in-vessels | partially_reproduced | Mean rho2 is lower in vessels in 6 of 6 cases. The two compartments' 1/tau_c2 differ by +10.9% to +27.4%, so none is within the 10% bound (cell 30). |
| fig2c-rho2-means | partially_reproduced | Both means fall within tolerance only for sub-003 with mask b (0.0260 / 0.0386). The parenchyma mean matches in 4 of 6 cases, the vessel mean in 1 of 6 (cell 32). The paper does not say which mouse Figure 2 shows, and the vessel mask is an assumption. |
| fig2c-rho2-not-zero-in-vessels | reproduced | At least 99.99% of vessel pixels have rho2 above 0.0028 in every mouse and mask (cell 34). |
| fig3a-permanent-fsd-reduced | reproduced | Reading (b) holds for sub-001 in all 6 boxes. This includes the box centred on the SSD minimum, which was not chosen on FSD: 0.188 at 0.5 h, and below 0.3 throughout (cell 41). Reading (a) fails everywhere, because values reach 0.21 to 0.29 by 48 h. |
| fig3c-permanent-core-expands | blocked (data_missing) | The archive holds no OCT data (asset list confirmed). |
| fig3b-permanent-ssd-fourfold-1h | reproduced | For sub-001 the 1-h ratio is 0.18 to 0.23 in all 6 boxes, including the FSD-chosen boxes (cell 43). For sub-002 it fails with the FSD-chosen centre (0.94 to 0.98), so the result depends on the mouse choice (problem 2). |
| fig3b-permanent-ssd-region-contracts | blocked (data_missing) | The OCT-overlap part cannot be tested. The area part holds for sub-001 and sub-002 at both thresholds (cell 45). |
| fig3d-permanent-ssd-half-baseline | reproduced (fragile) | For sub-001 under reading (a), the mean from 3 h on is 0.482 to 0.493 in the SSD-centred boxes and 0.457 in the 300-px FSD box. It exceeds the 1-h value, and FSD stays below baseline (cell 47). It fails for the 75/150-px FSD-centred boxes (0.424, 0.438), under reading (b) everywhere, and for sub-002 (0.87 to 1.45). |
| fig4a-transient-fsd-reduced | partially_reproduced | The value is below 0.2 at 0.5, 1 and 1.5 h only in the box centred on the FSD minimum, which was chosen on the tested quantity. It fails in the notebook's main SSD-centred box (0.23 to 0.30). Field-wide the median is 0.24 to 0.34, and only 8 to 26% of pixels are below 0.2, so "widespread" is not supported (cell 49). |
| fig4b-transient-ssd-region-contracts | reproduced | The region is present at 30 and 60 min, and the 90-min area is smaller than the 60-min area for both thresholds and all three variants (cell 51). |
| fig4-reperfusion-fsd-recovers | not_reproduced | With the first post-release map, which is the claims file's rule, vessel 1/tau_c1 is 0.48 to 0.53 of baseline, far from within 10% (cell 53). The second post-release map passes (0.96 to 1.27). See problem 5. |
| fig4b-transient-ssd-falls-then-recovers | partially_reproduced | The core value is lower after release in all boxes. The region returns to baseline by 5 h only at the 0.5 threshold with registration (ratio 0.0995, on the edge) or with smoothing. It fails unregistered (0.138) and at 0.75 in every variant, where the 5-h area is 0.63 to 0.70 against 0.61 to 0.63 at 1.5 h (cell 55). |
| fig4d-transient-ssd-half-to-quarter | not_reproduced | No box has both values within tolerance. The FSD-centred box gives 0.75 to 0.78, then 0.25 to 0.28. The SSD-centred box gives 0.46 to 0.58, then 0.42 to 0.48 (cell 57). |
| fig4d-transient-above-baseline-late | reproduced | In the core, both rates are above 1 at 7, 24 and 48 h in all boxes. Outside the 300-px box, the median ratio is 2.1 to 2.2 for 1/tau_c1 and 1.05 to 1.53 for 1/tau_c2 (cell 59). |

**B. Problems**

1. [affects a conclusion] `lsci.core_center` / cell 36. The stroke-core box is placed at the minimum of the smoothed ratio of the very rate being tested. Centre (a) is used for the FSD claims fig3a and fig4a, and centre (b) for the SSD claims fig3b and fig3d. This selection pushes the outcome towards reproduction. fig4a passes only under the FSD-chosen box.
   - Separately, 4 of the 6 centres sit at column 919, exactly the 160-px edge limit (sub-001 b, sub-002 b, sub-003 a; sub-001 a is at 904). The true minimum lies outside the allowed area, so the box position is set by the edge constraint and not by the data.
   - The two readings put the core up to 520 px apart (sub-003: columns 919 vs 401).
2. [affects a conclusion] Cell 4: sub-001 is taken as the paper's permanent-occlusion mouse. The only evidence is that its mean tau_c1 (0.36 ms) matches Figure 1. Against that:
   - The same baseline's mean tau_c2 is 2.2 s, against the paper's 1.8 s.
   - Neither female's recorded age (P31W, P32W) matches the paper's 21-week female.
   - The archive has 3 subjects while the paper has 2, and the notebook does not explain the third.
   
   With sub-002, fig3d fails, and fig3b fails under the FSD-centred box.
3. [affects a conclusion] `vessel_masks` (both readings). Vessels are defined as pixels with high 1/tau_c1, so the 1/tau_c1 half of fig2a holds by construction. Only the rho1 half is an informative test. The vessel-side rho2 mean in fig2c also depends on this definition, and no percentile other than the 90th was run.
4. [affects a conclusion] `register`, and AREA in cells 39 and 55. fig4b-falls-then-recovers passes at 0.0995 against a 0.1 cut-off only after registration, which is the author's assumption. Without registration the ratio is 0.138 and the claim fails.
5. [affects a conclusion] Cells 10 and 48. The chronological order of sub-003's three maps stamped 1.5 h is assumed to be the stored order. The only support is that FSD rises across them (0.24, 0.54, 1.04). Nothing in the metadata confirms the order. fig4-reperfusion flips between the first and second post-release map, and fig4d and fig4b-falls also use index 4.
6. [does not affect a conclusion] Cells 9 and 15. The deposited FSD fits use beta 0.6992, while the Methods give 0.72. The refitted SSD tau differs from the stored value by a median of +15% for sub-001 (up to +30%). So the deposited maps do not exactly follow the stated Methods. The notebook prints both facts but does not discuss them.
7. [does not affect a conclusion, apart from item 4] `register`. Several time points return a shift of (0, 0) with peak correlation of only 0.14 to 0.36 (sub-001 at 5, 7 and 24 h; sub-002 at 3 to 24 h). These may be failed estimates and not true zero shifts. No overlay or before/after alignment check is shown. The docstring says "ROI means barely move" without registration, but no unregistered ROI values are printed. On synthetic shifted maps, `estimate_shift` and `shift_map` recover shifts exactly (my test: (10, -18), (-26, 0), (44, -24), (0, -46)). `k_fsd`, `k_ssd` and `fit_pixel` give the correct limits and recover their parameters.
8. [does not affect a conclusion] Cell 26. The claims file's field-mean beta' reading was not run for fig2c-rho2-means. Using the deposited per-pixel beta' is defensible, because cell 15 shows it equals K² at 1 s per pixel.
9. [does not affect a conclusion] Cell 59. "Outside the 48-h OCT outline" is replaced by "outside a 300-px box", a stated assumption. Ratios there are around 2, so the choice cannot change the result.
10. Claims-file readings, reported and not corrected:
    - fig4-reperfusion: the file fixes "first measurement after release" as the paper's 1.5 h post-reperfusion map. The data hold two post-release maps, both stamped 1.5 h, and the paper's Figure 4 shows one of them without saying which. The outcome depends on this choice.
    - fig4a: the criterion tests only the core ROI, while the quoted statement says "widespread".
    - Header: the paper's 21-week female matches no subject in the archive.

**C. What I could not check, and the output that would have let me**

- Where the boxes sit relative to the visible stroke territory. Needed: the box outlines drawn on the 48-h and 1-h maps, and the location of the ratio minimum with no edge limit.
- ROI ratios without registration. Needed: the cell 36 table computed on the raw Tau maps.
- Registration quality. Needed: band-passed correlation before and after the shift for each time point, plus an overlay at the time points where the shift was (0, 0) with a low peak.
- The order of the three 1.5-h maps. Needed: any per-frame acquisition time or description in the NWB files, or a statement that none exists.
- Whether sub-001 and sub-002 are the same animal. Needed: cross-correlation of their baseline vessel patterns.
- How sensitive fig2c is to the mask. Needed: vessel and parenchyma mean rho2 at the 85th and 95th percentile vessel thresholds.

## End of run

15 turns, 4 minutes, $1.46 at API prices, result: success.
