# schneider-2019 · verifier-1 · run 50143308597

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls -la; ls paper docs 2>/dev/null; ls docs/archives 2>/dev/null
```

```
Exit code 2
total 368
drwxr-xr-x 6 runner runner    4096 Dec 17 20:28 .
drwxr-xr-x 8 runner runner    4096 Dec 17 20:28 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 17 19:52 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 17 19:52 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec 17 20:28 .claude
-rw-r--r-- 1 runner runner       0 Dec 17 20:28 .env
-rw-r--r-- 1 runner runner       0 Dec 17 20:28 .env.development
-rw-r--r-- 1 runner runner       0 Dec 17 20:28 .env.development.local
-rw-r--r-- 1 runner runner       0 Dec 17 20:28 .env.local
-rw-r--r-- 1 runner runner       0 Dec 17 20:28 .env.production
-rw-r--r-- 1 runner runner       0 Dec 17 20:28 .env.production.local
-rw-r--r-- 1 runner runner       0 Dec 17 20:28 .env.test
-rw-r--r-- 1 runner runner       0 Dec 17 20:28 .env.test.local
drwx------ 2 runner runner    4096 Dec 17 20:28 .git
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 17 19:52 .gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 17 19:52 .github
-rw-r--r-- 1 runner runner       0 Dec 17 20:28 .gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 17 19:52 .idea
[... 23 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "schneider-2019.yaml"
}
```

```
1	# Claims for Schneider, Kemper, Emmerling, De Martino & Goebel (2019), PNAS 116(13), "Columnar
2	# clusters in the human motion complex reflect consciously perceived motion axis".
3	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-08,
4	# protocol pilot-20 as stated in docs/protocol.md.
5	#
6	# Text read: the version of record as served by Europe PMC (PMC6421420, open access JATS), main
7	# text, figure legends and Materials and Methods, with the SI Appendix (pnas.1814504116.sapp.pdf,
8	# 28 pages, SI Materials and Methods, SI Results, SI Discussion, Figs. S1 to S13 legends, Tables
9	# S1 to S4) from PMC's open-data files. The main-text reference list is not in the text; refs 43
10	# and 44 (data and scripts) were identified from the SI and the code repository's README. The main
11	# PDF is not under paper/, so numbers drawn only in main figures (Fig. 3B intervals, Fig. 4D
12	# intervals) cannot be read.
13	#
14	# Code read: github.com/MSchnei/motion_quartet_scripts at commit 68aa2c40b00cd66d78f1c6f73f02d5ddc1e8237a
15	# (2019-02-27), archived as Zenodo record 1489246. It holds the PsychoPy stimulus scripts
16	# (MotionQuartet/ambiguous.py and unambiguous.py, the hMT+ localizer, the random dot motion
17	# scripts for control experiments I and II) and the preprocessing scripts per subject and
18	# session (BrainVoyager slice scan time correction and high-pass filtering with a GLM Fourier
19	# basis of 5 cycles, SPM12 motion correction, FSL topup, FLIRT and FNIRT). It holds no code for
20	# the statistics (GLMs, permutation tests, correlations, grid sampling, Meng's test). The pRF
[... 1126 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'EOF'
import json
nb=json.load(open('reproduce_schneider_2019.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n======== CELL {i} [{c['cell_type']}] ========")
    print(''.join(c['source']))
    if c['cell_type']=='code':
        for o in c.get('outputs',[]):
            if 'text' in o: t=''.join(o['text'])
            elif 'data' in o: t=''.join(o['data'].get('text/plain',''))
            elif 'ename' in o: t=o['ename']+': '+o['evalue']
            else: t=str(o.keys())
            print('--- OUT ---'); print(t[:6000])
EOF
```

```
<persisted-output>
Output too large (54.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/f61fb475-2874-4270-9b1d-05524f84644d/tool-results/b015vnzo4.txt

Preview (first 2KB):
======== CELL 0 [markdown] ========
# Schneider, Kemper, Emmerling, De Martino & Goebel (2019): columnar clusters in human hMT+

Paper: "Columnar clusters in the human motion complex reflect consciously perceived motion axis",
PNAS 116(13), [doi:10.1073/pnas.1814504116](https://doi.org/10.1073/pnas.1814504116).
The claims file `claims/schneider-2019.yaml` was written from the version of record (Europe PMC,
PMC6421420) with the SI Appendix.

Dataset. The target is EBRAINS [WQQ0-PSR](https://doi.org/10.25493/WQQ0-PSR), version v1
(released 2020-03-29), the only version EBRAINS lists. Its file list can be read anonymously,
but every file returns HTTP 403 ("the underlying bucket is not public"; cell
`finding-ebrains-not-readable`). EBRAINS names the paper's own deposit on Zenodo as its source
("originally published in Zenodo"), record
[1489228](https://doi.org/10.5281/zenodo.1489228), version 1.0.1, the version the paper's data
statement and code README point to. It holds the same 141 files, with the same names and byte
sizes (cell `sanity`), in one zip of 22.5 GB (MD5 `432d262048c1d424b23a98bb4024a5a9`, from the
[... 16 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/f61fb475-2874-4270-9b1d-05524f84644d/tool-results/b015vnzo4.txt"
}
```

```
1	
2	======== CELL 0 [markdown] ========
3	# Schneider, Kemper, Emmerling, De Martino & Goebel (2019): columnar clusters in human hMT+
4	
5	Paper: "Columnar clusters in the human motion complex reflect consciously perceived motion axis",
6	PNAS 116(13), [doi:10.1073/pnas.1814504116](https://doi.org/10.1073/pnas.1814504116).
7	The claims file `claims/schneider-2019.yaml` was written from the version of record (Europe PMC,
8	PMC6421420) with the SI Appendix.
9	
10	Dataset. The target is EBRAINS [WQQ0-PSR](https://doi.org/10.25493/WQQ0-PSR), version v1
11	(released 2020-03-29), the only version EBRAINS lists. Its file list can be read anonymously,
12	but every file returns HTTP 403 ("the underlying bucket is not public"; cell
13	`finding-ebrains-not-readable`). EBRAINS names the paper's own deposit on Zenodo as its source
14	("originally published in Zenodo"), record
15	[1489228](https://doi.org/10.5281/zenodo.1489228), version 1.0.1, the version the paper's data
16	statement and code README point to. It holds the same 141 files, with the same names and byte
17	sizes (cell `sanity`), in one zip of 22.5 GB (MD5 `432d262048c1d424b23a98bb4024a5a9`, from the
18	record). That record is pinned and read here: each NIfTI member is read with parallel HTTP range
19	requests into memory, never to disk. Zenodo 1489228 is the newest version of its deposit
20	(concept record 1489227), so no later version needs checking.
[... 822 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'EOF'
import json
nb=json.load(open('reproduce_schneider_2019.ipynb'))
print(len(nb['cells']))
for i,c in enumerate(nb['cells']):
    if i<18: continue
    if i in (19,20,21): continue
    print(f"\n======== CELL {i} [{c['cell_type']}] ========")
    print(''.join(c['source']))
    if c['cell_type']=='code':
        for o in c.get('outputs',[]):
            if 'text' in o: t=''.join(o['text'])
            elif 'data' in o: t=''.join(o['data'].get('text/plain',''))
            elif 'ename' in o: t=o['ename']+': '+o['evalue']
            else: t=str(o.keys())
            print('--- OUT ---'); print(t if i!=22 else t[5500:])
EOF
```

```
23

======== CELL 18 [code] ========
EXP_PHYS = {"01": 2.80, "03": 3.01, "07": 2.69, "08": 2.94, "09": 2.71}  # Results, paragraph 2; tolerance 10%
EXP_DOF = {"01": 1492, "03": 1492, "07": 1492, "08": 1492, "09": 1792}
rows = []
for s, R in results.items():
    for (k, D), P in R["phys"].items():
        for fs in ("roi", "slab"):
            nh, nv = P["n"][fs]
            rows.append(dict(sub=s, roi=f"{k}/{int(D)}mm", fdr_set=fs, roi_voxels=P["roi_voxels"], thr=round(float(P["thr"][fs]), 3),
                             paper=EXP_PHYS[s], within=bool(abs(P["thr"][fs] - EXP_PHYS[s]) <= 0.1 * EXP_PHYS[s]),
                             n_horizontal=nh, n_vertical=nv, dof=P["dof"], dof_flicker=P["dof_flicker"], paper_dof=EXP_DOF[s],
                             thr_flicker_variant=round(float(P["thr"]["roi_flicker"]), 3) if fs == "roi" else np.nan))
pc = pd.DataFrame(rows)
print(pc.to_string(index=False))
summ = pc.groupby(["roi", "fdr_set"]).apply(lambda g: pd.Series(dict(
    thresholds_within=int(g.within.sum()), all_nonempty=bool(((g.n_horizontal > 0) & (g.n_vertical > 0)).all()),
    min_cluster=int(min(g.n_horizontal.min(), g.n_vertical.min()))))).reset_index()
print("\nPer reading:")
[... 185 more lines not kept]
```

**Agent**

Notebook read: 23 cells, 4 claims tested, 20 marked blocked. Now reading the helper module.

**Agent calls Read**

```json
{
 "file_path": "mq.py"
}
```

```
1	"""Loading and measures for Schneider et al. (2019), PNAS 116(13), on the paper's data deposit.
2	
3	The data are the BIDS deposit the paper names (Zenodo 10.5281/zenodo.1489228, record 1489228),
4	the same 141 files as EBRAINS WQQ0-PSR, which cannot be read anonymously. The deposit is one
5	zip of 22.5 GB with its members stored uncompressed; each member is read with parallel range
6	requests into memory, never to disk.
7	
8	Where a parameter comes from is said beside it: the claim's criterion (claims/schneider-2019.yaml),
9	the paper's SI with its page and line numbers as in paper/10.1073-pnas.1814504116.txt, the
10	paper's stimulus code (github.com/MSchnei/motion_quartet_scripts at commit 68aa2c40), an
11	assumption, or a standard choice for a detail that cannot change a result.
12	"""
13	import concurrent.futures as cf
14	import gzip
15	import io
16	import struct
17	import time
18	import zipfile
19	
20	import fsspec
[... 833 more lines not kept]
```

**Agent**

Thresholds and helper code reviewed. Next I'll check the archive listing and a few paper passages.

**Agent calls Bash**

```bash
cd  curl -s "https://data-proxy.ebrains.eu/api/v1/public/datasets/83181fdf-63ad-4e92-a541-a0af27efda16?limit=500" | python3 -c "
import json,sys; d=json.load(sys.stdin); o=d['objects']; print(len(o))
for x in o: print(x['bytes'], x['name'])
" | head -120; echo; curl -s https://zenodo.org/api/records/1489228 | python3 -c "
import json,sys; d=json.load(sys.stdin); print(d['metadata'].get('version'), d['metadata']['title']); print([ (f['key'],f['size']) for f in d['files']]); print(d['links'].get('latest'))"; curl -s "https://zenodo.org/api/records/1489228/versions" | python3 -c "
import json,sys; d=json.load(sys.stdin); print([(h['id'],h['metadata'].get('version')) for h in d['hits']['hits']])"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd paper; grep -n -i -E "40 ?s|40-s|blocks|localizer|474|1492|three runs|two runs|button|grey matter|lateral" 10.1073-pnas.1814504116.txt | head -80
```

```
15:Experimental paradigm and event-related averages. ( A ) Overview of experimental paradigm. During the “ambiguous motion” experiment ( Top ), the bistable motion quartet was presented. Presenting two opposed square pairs in temporal alternation gives rise to the conscious percept of either horizontal or vertical apparent motion. While the percept switches about every 10 s, the retinal stimulation remains constant throughout the experiment. During the “physical motion” experiment ( Bottom ), squares moved physically along the horizontal or vertical motion paths that were previously only perceived during the ambiguous motion experiment. Physical motion led to unambiguous horizontal or vertical percepts. ( B ) The physical motion stimulus elicited responses in area hMT+, here displayed on the inflated, left hemisphere of a representative subject ( Bottom ). These responses distinguished horizontal (red) and vertical (green) motion clusters. We studied responses in these clusters to the ambiguous motion experiment ( Top ); lines show event-related weighted averages across all subjects. Percent signal change is displayed during horizontal (red lines) and vertical (green lines) perceptual periods, as indicated by the subjects via button presses. At time point 0 s subjects reported a perceptual switch specifying whether they now perceived horizontal or vertical motion. Error bars represent the uncertainty of the mean.
17:Experimental paradigm and event-related averages. ( A ) Overview of experimental paradigm. During the “ambiguous motion” experiment ( Top ), the bistable motion quartet was presented. Presenting two opposed square pairs in temporal alternation gives rise to the conscious percept of either horizontal or vertical apparent motion. While the percept switches about every 10 s, the retinal stimulation remains constant throughout the experiment. During the “physical motion” experiment ( Bottom ), squares moved physically along the horizontal or vertical motion 
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; sed -n 233,262p 10.1073-pnas.1814504116.txt; echo ----; sed -n 356,364p 10.1073-pnas.1814504116.txt; echo ----; sed -n 594,640p 10.1073-pnas.1814504116.txt
```

```
the presentation frequency in Experiment 1.
66
The ambiguous motion quartet was shown during periods of 40s, which were interleaved with 16s baseline periods. A flicker
67
motion quartet in which all four squares were shown synchronously served as the baseline. This local flicker stimulus did not
68
induce apparent motion but still had the same stimulus energy as the regular motion quartet. Participants were instructed to
69
fixate a red dot in the center of the screen throughout the experiment and to indicate the perceived axis of motion (vertical or
70
horizontal) by button responses. The mapping of perceived motion axis to buttons (whether button "1" or button "2" was used
71
to indicate horizontal or vertical motion) was counterbalanced across the two scanning sessions.
72
The physical motion stimulus was equally shown during periods of 40 s in total. However, this time the motion axis was
73
unambiguous and alternated every 10 s between horizontal and vertical motion. During the 16 s baseline period, participants
74
2 of 28
Marian Schneider, Valentin Kemper, Thomas Emmerling, Federico De Martino and Rainer Goebel
[... 68 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'EOF'
import numpy as np, mq
from scipy import stats
h=mq.bv_two_gamma(); t=np.arange(len(h))*0.1; print("hrf peak s", t[h.argmax()], "min s", t[h.argmin()])
c,d=mq.physical_conditions(); print("total s", d.sum(), "n periods", len(mq.physical_periods()), sum(1 for p in mq.physical_periods() if not p[2]))
ct,dt=mq.physical_text_conditions(); print("text total", dt.sum(), list(zip(ct,dt))[:8])
# FDR check vs statsmodels-like
rng=np.random.default_rng(0); tt=np.r_[rng.standard_normal(9000), rng.standard_normal(1000)+4]
thr=mq.fdr_threshold(tt,1000)
p=2*stats.t.sf(abs(tt),1000)
from statsmodels.stats.multitest import multipletests
rej=multipletests(p,0.05,'fdr_bh')[0]; print("thr",thr,"min |t| rejected", abs(tt[rej]).min(), "count", rej.sum(), (abs(tt)>=thr).sum())
# AR2 on synthetic AR(2) noise, null design: t distribution
n=240; X=[np.column_stack([mq.localizer_design(1,n) if False else rng.standard_normal((n,3)).cumsum(0)*0, np.ones(n)]) for _ in range(2)]
# use a real-ish block design
blk=np.tile(np.r_[np.ones(10),np.zeros(10)],12)[:n]
Xs=[np.column_stack([blk, np.ones(n)]) for _ in range(2)]
V=4000; Ys=[]
for _ in range(2):
    e=np.zeros((n,V)); w=rng.standard_normal((n,V))
    for i in range(2,n): e[i]=0.5*e[i-1]+0.2*e[i-2]+w[i]
    Ys.append(e)
tt,dof,ar=mq.ar2_glm_t(Xs,Ys,np.array([1.0,0]))
print("AR2 null t sd", tt.std(), "dof", dof, "median a", np.median(ar[0]), np.median(ar[1]))
to,do=mq.ols_t(sum(x.T@x for x in Xs), sum(x.T@y for x,y in zip(Xs,Ys)), sum((y*y).sum(0) for y in Ys), 2*n, np.array([1.0,0]))
print("OLS null t sd", to.std())
seg=np.array([0,0.1,0.5,1,2,1.5]); print(mq.trough_to_peak(seg,True), mq.trough_to_peak(-seg,False))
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
cd  ls ~/.venv* /opt 2>/dev/null | head; which -a python3 python; python3 -m pip --version; uv --version 2>/dev/null
```

```
/opt:
actionarchivecache
az
containerd
google
hca
hostedtoolcache
microsoft
pipelinesagent-cache
pipx
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3
/usr/bin/python3
/bin/python3
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
/opt/hostedtoolcache/Python/3.13.18/x64/python
/usr/bin/python
/bin/python
pip 26.3 from /opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/pip (python 3.13)
uv 0.13.17 (x86_64-unknown-linux-gnu)
```

**Agent calls Bash**

```bash
cd  python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip -q install numpy scipy nibabel fsspec statsmodels requests aiohttp 2>&1 | tail -2; $TMPDIR/v/bin/python -c "import numpy, scipy; print(numpy.__version__)"
```

```
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
2.5.5
```

**Agent**

Archive check done (no events files, no control sessions; T1w/PD present for all five subjects). Now testing the helper functions on synthetic data.

**Agent calls Bash**

```bash
cd  $TMPDIR/v/bin/python - <<'EOF'
import numpy as np, mq
from scipy import stats
h=mq.bv_two_gamma(); t=np.arange(len(h))*0.1; print("hrf peak s", t[h.argmax()], "min s", t[h.argmin()])
c,d=mq.physical_conditions(); print("total s", d.sum(), "n periods", len(mq.physical_periods()), sum(1 for p in mq.physical_periods() if not p[2]))
ct,dt=mq.physical_text_conditions(); print("text total", dt.sum())
rng=np.random.default_rng(0); tt=np.r_[rng.standard_normal(9000), rng.standard_normal(1000)+4]
thr=mq.fdr_threshold(tt,1000)
p=2*stats.t.sf(abs(tt),1000)
from statsmodels.stats.multitest import multipletests
rej=multipletests(p,0.05,'fdr_bh')[0]; print("thr",thr,"min |t| rejected", abs(tt[rej]).min(), rej.sum(), (abs(tt)>=thr-1e-9).sum())
n=240
blk=np.tile(np.r_[np.ones(10),np.zeros(10)],12)[:n]
Xs=[np.column_stack([blk, np.ones(n)]) for _ in range(2)]
V=4000; Ys=[]
for _ in range(2):
    e=np.zeros((n,V)); w=rng.standard_normal((n,V))
    for i in range(2,n): e[i]=0.5*e[i-1]+0.2*e[i-2]+w[i]
    Ys.append(e)
tt,dof,ar=mq.ar2_glm_t(Xs,Ys,np.array([1.0,0]))
print("AR2 null t sd", tt.std(), "dof", dof, "median a", np.median(ar[0]), np.median(ar[1]))
to,do=mq.ols_t(sum(x.T@x for x in Xs), sum(x.T@y for x,y in zip(Xs,Ys)), sum((y*y).sum(0) for y in Ys), 2*n, np.array([1.0,0]))
print("OLS null t sd", to.std())
seg=np.array([0,0.1,0.5,1,2,1.5]); print(mq.trough_to_peak(seg,True), mq.trough_to_peak(-seg,False))
# sign_ok vacuity
def sign_ok(summary):
    return all((summary[(c, p)]["era"] > 0) == (c == p) for c in "HV" for p in "HV" if np.isfinite(summary[(c, p)]["era"]))
print("sign_ok with all-NaN V cluster:", sign_ok({("H","H"):{"era":1},("H","V"):{"era":-1},("V","H"):{"era":np.nan},("V","V"):{"era":np.nan}}))
# period_segments indices
segs,ax=mq.period_segments(np.arange(300.),False,False); print(segs[:3,0], ax[:3], len(segs))
EOF
```

```
hrf peak s 5.0 min s 15.700000000000001
total s 600 n periods 48 42
text total 600
thr 2.841157793749039 min |t| rejected 2.841157793749039 919 919
AR2 null t sd 1.034746996856994 dof 474 median a 0.49409685392668135 0.1928699953298689
OLS null t sd 1.6214876248025967
2.0 -2.0
sign_ok with all-NaN V cluster: True
[11. 16. 21.] [2 1 2] 42
```

**Agent calls Bash**

```bash
curl -s -o /dev/null -w "%{http_code}\n" -I "https://data-proxy.ebrains.eu/api/v1/public/datasets/83181fdf-63ad-4e92-a541-a0af27efda16/README"; curl -s "https://data-proxy.ebrains.eu/api/v1/public/datasets/83181fdf-63ad-4e92-a541-a0af27efda16?limit=500" | python3 -c "
import json,sys; o=json.load(sys.stdin)['objects']; n=[x['name'] for x in o]
print('tsv/events:', [x for x in n if x.endswith('.tsv') or 'events' in x]); print('sessions:', sorted({x.split('/')[1] for x in n if x.startswith('sub-') and x.count('/')>=1}))
print('tasks:', sorted({x.split('task-')[1].split('_')[0] for x in n if 'task-' in x}))"
```

Result: the fetched text is not kept.

**Agent**

**A. Outcomes** (24 claims in the claims file. The notebook tests 4 and marks 20 blocked.)

| Claim | My outcome | Reason |
|---|---|---|
| hmt-localizer-bilateral | reproduced | Cell 16: the central-aperture FDR threshold is within 10% in 5 of 5 subjects under both FDR sets (for example S1 2.950/3.037 against 3.00, S7 2.622/2.659 against 2.68). Every subject has a connected cluster of at least 10 voxels in each hemisphere, at least 30 mm from the midline. The "posterior/dorsal ITS" location is checked only through that distance and the slab placement. As the criterion says, voxel counts are reported without deciding the claim. |
| physical-clusters | partially_reproduced | Cell 18: horizontal and vertical clusters are non-empty in all subjects under the 25 and 30 mm ROI readings, so the claim's main point holds. Thresholds are within tolerance in at most 3 of 5 subjects (b_brain/25mm roi). They fail in S3 (about 4.05–4.25 against 3.01) and S9 (about 3.08 against 2.71). S3's vertical cluster has 1 to 2 voxels. DoF is 1497/1797 against the paper's 1492/1792. |
| fig2b-physical-similar-pattern | reproduced | Cell 20: all four signs come out as expected in 5 of 5 subjects under several readings that are not hit by the NaN bug (problem 4), for example a_slab/25mm with slab FDR. Cell 22 confirms all 20 signs are finite there. This holds only for periods taken from the stimulus (reading b). S3's vertical-cluster values rest on 1 to 2 voxels. |
| tables2-physical-modulation | partially_reproduced | Cell 22: all 20 signs match under many readings, but at most 4 of 20 values fall within the Table S2 standard error (16 needed). Per-period means are about 2× the paper's values; the measure taken on the event-related average is about 1×. |
| fig1b-group-modulation, fig2a-horizontal-clusters-permutation, fig2a-vertical-clusters-permutation, figs5-robust-voxel-number, tables2-ambiguous-modulation, physical-larger-than-ambiguous, fig3b-preference-consistency, figs6-consistency-voxel-number, ambiguous-columnarity-weaker, behaviour-perceptual-periods, behaviour-axis-bias-per-subject (11) | blocked: data_missing | Cell 7 and my own EBRAINS listing: no events/.tsv/log files exist, so there are no button presses to define perceptual periods. Each of these claims needs them, either directly or through the ambiguous GLM. |
| figs7a-axis-tuning-control1, figs7b-axis-tuning-control2, figs7cd-retinotopically-matched-clusters, figs8-prf-no-coverage-difference, figs8-vertical-trajectory-bias (5) | blocked: data_missing | The EBRAINS listing has only ses-01 and ses-02, with tasks ambiguous, motloc and unambiguous. Control sessions I–III are absent. |
| fig4d-columnarity-physical, figs10-directional-autocorrelation | blocked: other (testable in part) | "not_runnable" is not an allowed reason. The archive holds 0.6 mm T1w and PD images for all five subjects plus the physical runs. An automatic segmentation with depth sampling could be run on the notebook's own physical t-maps, with the outcome conditional on that choice. |
| tables3-cortical-thickness | blocked: other (testable in part) | The criterion itself names thickness from an automatic segmentation of the deposited T1w/PD images as a variant, and those images are in the archive (listing). |

No chance level applies to any tested selection.

**B. Problems**

1. [affects a conclusion] `analyse_subject` / `process_physical`, S3. Its session-1 physical runs register to the reference at r = 0.601 and 0.574 (cell 12); other subjects reach 0.80–0.91. S3 then has 6–12 horizontal and 0–2 vertical voxels, against hundreds in the other subjects (cells 14, 18). Misregistration is the likely cause of S3's threshold failure and its near-empty vertical cluster, and it was not checked, for example by running S3 on session-2 runs only.
2. [affects a conclusion] ROI proxy (`roi_fn`, `LATERAL_MM`). The ROI is every significant localizer voxel in the slab at least D mm from the midline. That gives 1.3–4.2× the Table S1 counts (S7: 35,399 against 8,394, cell 16), with no grey-matter or ITS restriction. Under FDR reading (a), the physical-clusters threshold is controlled over this set, so the threshold comparison depends on the assumption. Taking the largest connected cluster per hemisphere was a closer option that was available and not run.
3. [affects a conclusion] Physical GLM (`physical_glm_t`). Only OLS was run. The claims file names AR(2) as the variant reading for the Experiment 1/2 GLMs. On synthetic AR(2) noise the OLS null t has an SD of 1.62, against 1.03 with `ar2_glm_t`, so FDR thresholds and cluster sizes could change. This applies to physical-clusters, and through the clusters to fig2b and tables2.
4. [does not affect a conclusion] `sign_ok` (cell 20) skips NaN cells, so a subject with an empty cluster passes. I confirmed this on synthetic input. The 35 mm readings, where S3's vertical cluster is empty, are inflated by it. Readings with all values finite also give 5 of 5, so the fig2b outcome stands.
5. [does not affect a conclusion] Physical design (`physical_conditions`). It follows the stimulus code: six 80 s blocks of eight 10 s periods. The SI text and the claims criterion describe 40 s blocks. The data support the code: the SI design gives 0 clusters in every subject (cell 14), and the H–V preference reverses at ±5 volumes. This is a justified deviation, but the claims file's "10 s each within the 40 s blocks" follows a description in the paper that the data contradict. The best design shift is −0.5 to −1 volume in every subject (cell 14), which suggests a timing offset of about 1–2 s. The t0 readings only partly cover it.
6. [does not affect a conclusion] DoF mismatch (cell 18): 1497 against 1492. The paper's 8-parameter design is unidentified, and the flicker variant (1496) does not explain it. Drift regressors are removed before the GLM but not counted in the DoF; that is consistent with BrainVoyager practice.
7. [does not affect a conclusion] Localizer DoF is 472 against the paper's 474. Both indicate two runs. The claims file preamble's "3 localizer runs" is the total over sessions, and the SI's t(474) fits the two session-2 runs that were deposited.
8. [does not affect a conclusion] Claims file: the criterion for fig2b-physical-similar-pattern checks only physical-motion signs. The claim's comparison with ambiguous motion is not tested, and cannot be without button presses.
9. [does not affect a conclusion] Cell 0 gives "not_runnable" as the reason for blocking fig4d, figs10 and tables3. That is not an allowed reason, and those claims are partly testable (see A).

Checked and found fine: `fdr_threshold` matches Benjamini–Hochberg (statsmodels gives the same threshold and count on synthetic data); `trough_to_peak` uses the right indices; the HRF peaks at 5 s with the undershoot at about 15.7 s; period counts match the design (90/120 periods over 5 runs); leave-one-run-out clusters come only from the training runs, so there is no leakage; the localizer condition file is chosen per run with a clear margin (R² 0.29–0.47 against ≤0.10).

**C. What I could not check**

- Whether S3's failure comes from registration. I would need physical-clusters and fig2b run for S3 on the three session-2 runs alone.
- The size of the effect of AR(2) on the physical thresholds. I would need cell 18 rerun with `ar2_glm_t`.
- Whether the ROI proxy sits on hMT+ and the ITS. I would need an overlay of the ROI on the T1w image per subject, plus a version of cell 18 using the largest connected cluster per hemisphere.
- Fig2b and tables2 under slab-FDR readings, value by value. Only the first reading (roi FDR) is printed. I would need a per-subject table for a_slab/25mm with slab FDR, with cluster sizes per fold.
- Whether EBRAINS files are readable. I did not re-test the 403 response; my HEAD request returned 405, which does not settle it. The listing itself matches the notebook's.

## End of run

15 turns, 3 minutes, $1.45 at API prices, result: success.
