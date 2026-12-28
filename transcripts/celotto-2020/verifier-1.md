# celotto-2020 · verifier-1 · run 49964264379

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls -la; ls paper docs 2>/dev/null; ls docs/archives 2>/dev/null
```

```
Exit code 2
total 1108
drwxr-xr-x 6 runner runner     4096 Dec 17 03:21 .
drwxr-xr-x 8 runner runner     4096 Dec 17 03:21 ..
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 17 02:49 .bash_profile
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 17 02:49 .bashrc
drwxr-xr-x 5 runner runner     4096 Dec 17 03:21 .claude
-rw-r--r-- 1 runner runner        0 Dec 17 03:21 .env
-rw-r--r-- 1 runner runner        0 Dec 17 03:21 .env.development
-rw-r--r-- 1 runner runner        0 Dec 17 03:21 .env.development.local
-rw-r--r-- 1 runner runner        0 Dec 17 03:21 .env.local
-rw-r--r-- 1 runner runner        0 Dec 17 03:21 .env.production
-rw-r--r-- 1 runner runner        0 Dec 17 03:21 .env.production.local
-rw-r--r-- 1 runner runner        0 Dec 17 03:21 .env.test
-rw-r--r-- 1 runner runner        0 Dec 17 03:21 .env.test.local
drwx------ 2 runner runner     4096 Dec 17 03:21 .git
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 17 02:49 .gitconfig
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 17 02:49 .github
-rw-r--r-- 1 runner runner        0 Dec 17 03:21 .gitmodules
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 17 02:49 .idea
[... 22 more lines not kept]
```

**Agent**

No docs/ directory present. Let me read the claims file.

**Agent calls Read**

```json
{
 "file_path": "celotto-2020.yaml"
}
```

```
1	# Claims for Celotto, De Luca, Muratore et al. (2020), "Analysis and Model of Cortical Slow
2	# Waves Acquired with Optical Techniques", Methods and Protocols 3(1) 14, doi:10.3390/mps3010014,
3	# tested on EBRAINS:QFZK-FXS.
4	#
5	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
6	# 2026-12-17, protocol as stated in docs/protocol.md (version pilot-20). The reader has not seen
7	# the dataset's data.
8	#
9	# Text read: the version of record, open access, as served by Europe PMC (PMC7189682, JATS
10	# flattened to paper/10.3390-mps3010014.txt). The paper has no supplement. No PDF was
11	# available. The flattened text lacks the displayed equations 4 to 6 (the lognormal response
12	# function, the rise-time condition on its mode, and the kernel with t_step); everything else,
13	# including Table 1, is legible. The paper links no code: CaImanSWAP is described as released but
14	# no repository is given, and WaveHunt is a MATLAB pipeline cited to its reference 29 without a
15	# link. So no code was read, and every method below comes from the text.
16	#
17	# Data the paper used (Section 2.1). Two Thy1-GCaMP6f mice (C57BL/6J-Tg(Thy1GCaMP6f)GP5.17Dkim/J),
18	# named Keta1 and Keta2, under ketamine (100 mg/kg) and xylazine (10 mg/kg), imaged by wide-field
19	# fluorescence through the skull over one hemisphere right after surgery. Each mouse has eight
20	# sets of 1000 frames of 100 x 100 pixels at 25 Hz (40 s per set, about 5 min per mouse); a pixel
[... 380 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "slowwaves.py"
}
```

```
1	"""Loading and measures for Celotto et al. (2020) on EBRAINS:QFZK-FXS (v2).
2	
3	The dataset holds, per mouse, eight RAR archives of 1000 16-bit TIFF frames
4	(100 x 100 pixels, 25 Hz). Each archive is streamed from the EBRAINS data proxy
5	into memory and decompressed there with libarchive; nothing is written to disk.
6	
7	Where each parameter comes from is said where it is defined:
8	"claim" (the claims file's criterion, which cites the paper), "paper" (a
9	passage of the paper, author step 1.6), "assumption" (a choice the paper leaves
10	open, said why), or "standard" (a detail that cannot change a result).
11	"""
12	import io
13	import re
14	
15	import fsspec
16	import libarchive
17	import numpy as np
18	import tifffile
19	from scipy import signal
20	from skimage import measure
[... 401 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 -c "
import json
nb=json.load(open('reproduce_celotto_2020.ipynb'))
for i,c in enumerate(nb['cells']):
    print('='*20,i,c['cell_type'])
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: print('--OUT--');print(''.join(o['text'])[:6000])
        elif 'data' in o:
            d=o['data']
            if 'text/plain' in d: print('--OUT--');print(''.join(d['text/plain'])[:4000])
            if 'image/png' in d: print('[image]')
        elif o.get('output_type')=='error': print('ERR',o['ename'],o['evalue'])
" > $TMPDIR/nb.txt; wc -l $TMPDIR/nb.txt
```

```
1846 /tmp/claude-1001/nb.txt
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "limit": 700
}
```

```
1	==================== 0 markdown
2	# Celotto et al. (2020), cortical slow waves from wide-field calcium imaging, on EBRAINS:QFZK-FXS
3	
4	Paper: Celotto, De Luca, Muratore et al. (2020), "Analysis and Model of Cortical Slow Waves Acquired with Optical
5	Techniques", Methods and Protocols 3(1) 14, doi:10.3390/mps3010014. The claims file
6	(`claims/celotto-2020.yaml`) was written from the version of record (Europe PMC, PMC7189682); the paper has no
7	supplement and links no code.
8	
9	Dataset: EBRAINS, "Study of Slow Waves (SWs) propagation through wide-field calcium imaging of the right cortical
10	hemisphere of GCaMP6f mice", version v2, doi:10.25493/QFZK-FXS (Knowledge Graph id
11	28e65cf1-ce13-4c12-92dc-743b0cb66862), read anonymously through the EBRAINS data proxy. Each RAR archive is
12	streamed into memory and decompressed there.
13	
14	Why v2. The paper cites no version. Two are published: v1 (doi:10.25493/3E6Y-E8G, 2020-04-01) holds three sets per
15	mouse (Ketamine I t1 to t3, Ketamine II t1, t2, t4); v2 (2021-11-25, the newest) holds eight per mouse. The paper
16	analysed eight sets of 1000 frames per mouse (Section 2.1), so v2 is both the newest and the one that matches the
17	claims file's description. The six archives v1 holds are byte-identical in v2 (same MD5 on the data proxy; shown
18	below), so every problem found in those six sets is in both versions.
19	
20	Claims and what this notebook does with them (all 18 are tested; none is blocked):
[... 680 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 700,
 "limit": 600
}
```

```
700	            for mode in MODES:
701	                n_w, ivals, frac, durs, per_set = 0, [], [], [], []
702	                for d, r in zip(P[m], R[m]):
703	                    tr, h = r["tr"][o], r["hunt"][(o, lag, mode)]
704	                    tw = np.sort([tr["t"][w].mean() for w in h["waves"]])
705	                    ivals += list(np.diff(tw)); n_w += len(tw); per_set.append(len(tw))
706	                    frac.append(sum(len(w) for w in h["waves"]) / len(tr["t"]))
707	                    durs += [np.ptp(tr["t"][w]) for w in h["waves"]]
708	                rows.append(dict(mouse=m, order=o, lag0=lag, lag_rule=mode, waves=n_w, per_set=per_set,
709	                                 median_interval_s=round(np.median(ivals), 3), frac_in_global=round(np.mean(frac), 3),
710	                                 duration_median_s=round(np.median(durs), 3), duration_iqr_s=(round(np.percentile(durs, 25), 3), round(np.percentile(durs, 75), 3))))
711	W = pd.DataFrame(rows)
712	print(W.to_string(index=False))
713	print("all readings: median interval between %.3f and %.3f s; fewest waves in a mouse %d" % (W.median_interval_s.min(), W.median_interval_s.max(), W.waves.min()))
714	--OUT--
715	mouse order   lag0 lag_rule  waves                          per_set  median_interval_s  frac_in_global  duration_median_s duration_iqr_s
716	Keta1     6 period   global    459 [49, 60, 62, 53, 60, 57, 52, 66]              0.663           0.832              0.137 (0.099, 0.189)
717	Keta1     6 period    local    466 [50, 63, 64, 54, 60, 57, 52, 66]              0.656           0.846              0.164 (0.116, 0.226)
718	Keta1     6    1.0   global    459 [49, 60, 62, 53, 60, 57, 52, 66]              0.663           0.832              0.136  (0.099, 0.19)
719	Keta1     6    1.0    local    466 [50, 63, 64, 54, 60, 57, 52, 66]              0.656           0.847              0.167 (0.116, 0.227)
[... 580 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 1299,
 "limit": 560
}
```

```
1299	for i, m in enumerate(P):
1300	    im = ax[i].imshow(EMAP[(m, 6, False, "all")], cmap="magma"); plt.colorbar(im, ax=ax[i]); ax[i].set_title(f"{m} mean excitability (F/Fmax s^-2)")
1301	plt.show()
1302	--OUT--
1303	mouse  order  norm_first minima  map_min  map_max  max_at  a_central top10_centroid  b_central    rows    cols
1304	Keta1      6       False    all    13.56    44.30 (0, 31)      False    (6.8, 40.6)      False (0, 38) (7, 50)
1305	Keta1      6       False global    14.39    49.51 (0, 30)      False    (6.4, 41.1)      False (0, 38) (7, 50)
1306	Keta1      6        True    all     8.22    26.56 (0, 31)      False    (8.7, 40.6)      False (0, 38) (7, 50)
1307	Keta1      6        True global     9.42    28.10 (0, 31)      False    (8.4, 42.2)      False (0, 38) (7, 50)
1308	Keta1      3       False    all    13.58    34.90 (0, 31)      False    (5.3, 36.0)      False (0, 38) (7, 50)
1309	Keta1      3       False global    14.64    35.57 (0, 31)      False    (9.8, 31.0)      False (0, 38) (7, 50)
1310	Keta1      3        True    all     7.72    21.31 (0, 31)      False    (8.2, 34.7)      False (0, 38) (7, 50)
1311	Keta1      3        True global     8.33    22.07  (7, 9)      False    (9.8, 26.2)      False (0, 38) (7, 50)
1312	Keta2      6       False    all    17.82    44.58 (0, 13)      False    (3.6, 31.2)      False (0, 40) (6, 50)
1313	Keta2      6       False global    19.24    48.67 (1, 11)      False    (3.9, 31.7)      False (0, 40) (6, 50)
1314	Keta2      6        True    all    12.80    31.11 (0, 34)      False    (2.9, 30.4)      False (0, 40) (6, 50)
1315	Keta2      6        True global    13.77    33.97 (0, 34)      False    (3.1, 30.9)      False (0, 40) (6, 50)
1316	Keta2      3       False    all    16.86    34.43  (9, 6)      False    (7.6, 28.8)      False (0, 40) (6, 50)
1317	Keta2      3       False global    16.91    35.77  (9, 6)      False   (11.8, 25.8)      False (0, 40) (6, 50)
1318	Keta2      3        True    all    11.91 
[... 529 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 -c "
import json
nb=json.load(open('reproduce_celotto_2020.ipynb'))
for i in (30,31):
    for o in nb['cells'][i]['outputs']:
        if 'text' in o: print(''.join(o['text'])[5500:])
print(len(nb['cells']))
"
```

```
2                           0.746
Keta1      6 period    local                0.575               0.671                     349                    14                      0.465                          2                           0.707
Keta1      6    1.0   global                0.572               0.670                     348                    16                      0.515                          1                           0.738
Keta1      6    1.0    local                0.574               0.671                     348                    14                      0.461                          2                           0.698
Keta1      6    2.0   global                0.575               0.671                     348                    14                      0.500                          2                           0.736
Keta1      6    2.0    local                0.575               0.671                     348                    15                      0.465                          2                           0.689
Keta1      3 period   global                0.505               0.625                     355                    15                      0.758                          1                           0.927
Keta1      3 period    local                0.508               0.627                     356                    15                      0.628                          1                           0.913
Keta1      3    1.0   global                0.505               0.625                     356                    12                      0.762                          1                           0.939
Keta1      3    1.0    local                0.507               0.627                     357                    13                      0.649                          1                           0.921
Keta1      3    2.0   global                0.505               0.626                     356                    13                      0.738      
[... 25 more lines not kept]
```

**Agent**

Notebook read. Now checking the paper on orientation, Figure 12, and excitability, and testing helpers.

**Agent calls Bash**

```bash
cd  grep -n -i -E "hemisphere|anterior|posterior|orient|figure 1[^0-9]|Figure 12|Figure 13|Figure 16|bregma|retrosplenial|prefrontal|unit|excitab" paper/*.txt | cut -c1-400
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n '39,41p;53,59p;63,93p;131p' paper/*.txt | cut -c1-2500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python3 -c "
import json,base64,os
nb=json.load(open('reproduce_celotto_2020.ipynb'))
d=os.environ['TMPDIR']
for i in (12,20,31,40):
    for o in nb['cells'][i]['outputs']:
        if 'data' in o and 'image/png' in o['data']:
            open(f'{d}/c{i}.png','wb').write(base64.b64decode(o['data']['image/png']))
print(os.listdir(d))
"
```

```
['c12.png', 'bash-edit-diff', 'c40.png', 'c31.png', '-home-runner-work--temp-work', '-home-runner-work--temp', 'nb.txt', 'c20.png']
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c12.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c31.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c40.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd  sed -n '95,130p' paper/*.txt | cut -c1-1800
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python3 -c "
import numpy as np, slowwaves as sw
# minima: parabola a=30 F/s^2 with vertex at 0.513 s
t=np.arange(50)*sw.DT
sig=(30*(t-0.513)**2)[:,None,None]*np.ones((1,2,2))
iy,ix,tt,a=sw.minima(sig,np.ones((2,2),bool))
print('minima', tt[:2], a[:2])
# planar wave speed 25 mm/s along x, d=0.1mm
ny,nx=10,12
Y,X=np.mgrid[0:ny,0:nx]
T=X*0.1/25.0+0.3
print('speed', sw.wave_speed(T.ravel(),Y.ravel(),X.ravel(),(ny,nx),0.1))
# diagonal
T=(X+Y)*0.1/np.sqrt(2)/25
print('speed diag', sw.wave_speed(T.ravel(),Y.ravel(),X.ravel(),(ny,nx),0.1))
# wavehunt: 3 waves over 100 pixels, each spread 0.2 s, period 0.7 s
rng=np.random.default_rng(0)
ts=[];ps=[]
for k in range(5):
    ts+=list(k*0.7+rng.uniform(0,0.2,100)); ps+=list(range(100))
ts=np.array(ts);ps=np.array(ps)
w,lag,ng=sw.wavehunt(ts,ps,100,2.0); print('waves',len(w),lag,ng)
w,ng=sw.wavehunt_local(ts,ps,100,2.0); print('waves local',len(w),ng)
k=sw.lognormal_kernel(); i=np.argmax(k); print('kernel mode step',i, 'half after peak at step', i+np.argmax(k[i:]<k[i]/2), 'k[25]/max',k[25]/k.max())
# bandpass group delay at 1.3 Hz for N=6 forward
from scipy import signal
sos=signal.butter(6,[0.5,3],btype='band',fs=25,output='sos')
b,a_=signal.sos2tf(sos); w_,gd=signal.group_delay((b,a_),w=[1.0,1.3,2.0],fs=25); print('group delay frames',gd)
"
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    import numpy as np, slowwaves as sw
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
cd  ls; which python3 uv pip 2>&1; ls /home/runner/work/_temp 2>&1 | head; python3 -m pip --version 2>&1
```

```
bunfig.toml
celotto-2020.yaml
node_modules
package-lock.json
package.json
paper
pnpm-lock.yaml
reproduce_celotto_2020.ipynb
scripts
slowwaves.py
yarn.lock
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
/opt/hostedtoolcache/Python/3.13.18/x64/bin/pip
18dd83bb-85dd-4d08-bfcd-def13fe94c06
2a97b565-cc57-4085-807b-d77f60e0dffe.sh
30b50ee6-1f4b-4a7b-9fb5-2ea95361f266.sh
3c0a24b8-9d10-4812-9c38-b4b47b70608d.sh
40c09072-abe8-42cc-9ce6-5c4cedf1b397.sh
561c2d3d-718d-40c4-90e1-d20dc03a2a27.sh
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q v && . v/bin/activate && uv pip install -q numpy scipy scikit-image fsspec tifffile 2>&1 | tail -3; python -c "import numpy, scipy, skimage; print('ok')"
```

```
ok
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd  . $TMPDIR/v/bin/activate; cat > $TMPDIR/t.py <<'EOF'
import sys, types
sys.modules['libarchive']=types.ModuleType('libarchive')
import numpy as np, slowwaves as sw
t=np.arange(50)*sw.DT
sig=(30*(t-0.513)**2)[:,None,None]*np.ones((1,2,2))
iy,ix,tt,a=sw.minima(sig,np.ones((2,2),bool))
print('minima', tt[:2], a[:2])
ny,nx=10,12
Y,X=np.mgrid[0:ny,0:nx]
T=X*0.1/25.0+0.3
print('speed', sw.wave_speed(T.ravel(),Y.ravel(),X.ravel(),(ny,nx),0.1))
T=(X+Y)*0.1/np.sqrt(2)/25
print('speed diag', sw.wave_speed(T.ravel(),Y.ravel(),X.ravel(),(ny,nx),0.1))
rng=np.random.default_rng(0)
ts=[];ps=[]
for k in range(5):
    ts+=list(k*0.7+rng.uniform(0,0.2,100)); ps+=list(range(100))
ts=np.array(ts);ps=np.array(ps)
w,lag,ng=sw.wavehunt(ts,ps,100,2.0); print('waves',len(w),lag,ng)
w,ng=sw.wavehunt_local(ts,ps,100,2.0); print('waves local',len(w),ng)
k=sw.lognormal_kernel(); i=np.argmax(k); print('kernel mode step',i, 'half after peak at step', i+np.argmax(k[i:]<k[i]/2), 'k[25]/max',k[25]/k.max())
from scipy import signal
for N in (6,3):
    sos=signal.butter(N,[0.5,3],btype='band',fs=25,output='sos')
    b,a_=signal.sos2tf(sos); w_,gd=signal.group_delay((b,a_),w=[1.0,1.3,2.0],fs=25); print('N',N,'group delay ms at 1,1.3,2 Hz',gd*40)
# normalize: max vs abs max on filtered
x=np.random.default_rng(1).standard_normal((1000,5))
x=signal.sosfilt(signal.butter(6,[0.5,3],btype='band',fs=25,output='sos'),x,axis=0)
print('frac pixels where |min|>max:', np.mean(-x.min(0)>x.max(0)))
EOF
python $TMPDIR/t.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/t.py", line 3, in <module>
    import numpy as np, slowwaves as sw
ModuleNotFoundError: No module named 'slowwaves'
```

**Agent calls Bash**

```bash
cd  . $TMPDIR/v/bin/activate; PYTHONPATH=. python $TMPDIR/t.py
```

```
minima [0.513 0.513] [30. 30.]
speed (np.float64(25.00000000000001), 80, 0)
speed diag (np.float64(25.000000000000004), 80, 0)
waves 5 0.474609375 5
waves local 5 5
kernel mode step 4 half after peak at step 12 k[25]/max 0.12750473225984077
N 6 group delay ms at 1,1.3,2 Hz [614.06213967 457.1578276  375.96465762]
N 3 group delay ms at 1,1.3,2 Hz [320.18900359 236.69662185 203.56742716]
frac pixels where |min|>max: 0.6
```

**Agent calls Bash**

```bash
cd  grep -o -i "absolute max[^\"]\{0,80\}" reproduce_celotto_2020.ipynb | head; grep -c "nanmax(np.abs" reproduce_celotto_2020.ipynb
```

```
0
```

**Agent**

**Verifier report, round 1: Celotto et al. 2020 (doi:10.3390/mps3010014) on EBRAINS:QFZK-FXS v2**

The claims file has 18 claims. The notebook tests all 18 and treats none as blocked. I did not have the attempt record, so all counts here come from the claims file and the notebook's outputs. The paper states no chance levels.

### A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| fig5-mask-counts | reproduced | Cell 16: 9 of 16 sets pass under O4 (a) and 5 of 16 under O4 (b). Keta2 t6 has 5564 pixels and 1441/1338 macro-pixels (any/all), both within tolerance. The mask level (Otsu) is the author's assumption. Cell 17 shows the counts move about ±5% when the level changes by ±10%. |
| fig12a-keta1-peak | reproduced | Cell 21: one set out of eight, Keta1 t8, peaks at 1.725 Hz under every O2/O3 reading. That passes the criterion's reading (a), "any single set". The other sets peak at 0.55–1.4 Hz, and the eight-set average peaks at 1.0–1.225 Hz, which fails reading (b). Figure 17's legend says Figure 12b is a single set, which supports reading (a). |
| fig12b-keta2-peak | not_reproduced | Cell 21: no Keta2 set reaches [1.71, 2.09] Hz under any reading. The highest is 1.5 Hz (t4) and the average is 1.3 Hz. |
| fig12-spectra-similar | reproduced | Cell 23: under every reading both peaks lie in 0.5–4 Hz. They differ by 0.075–0.30 Hz (averages) and 0.15 Hz (medians), all under the 0.56 Hz threshold. |
| sec31-low-frequency-band | reproduced | Cell 25: readings (a) and (b) both hold for every set and for the averages of both mice. The 3–12.5 Hz maximum is at most 0.37 of the peak, and the power ratio is at most 0.137. |
| fig10-collective-waves | reproduced | Cell 27: each mouse has 422–487 global waves under every O1/O5/lag-rule reading. The median interval is 0.654–0.702 s, inside 0.3–2 s. |
| fig13-origin-frontal | reproduced, but it depends on orientation | Cell 30, "mirrored" orientation (anterior on the left, which follows from the paper calling the imaged hemisphere "left", with medial up): the anterior third holds 0.57/0.65 of origins and the anterior half 0.67/0.81. 12 of 12 readings pass, and Keta1 has a posterior-medial local maximum. Under the descriptor's literal "left = caudal", 0 of 12 pass (0.27/0.11). See problem 1. |
| fig14a-keta1-speed | reproduced | Cell 34: Keta1 means are 19.7–27.0 mm/s across all 72 readings, all within 26 ± 8. The main reading gives 27.0 ± 11.6, so the SD is larger than the paper's 8. |
| fig14b-keta2-speed | reproduced | Cell 34: Keta2 means are 24.2–30.6 mm/s, all within 30 ± 8. The main reading gives 30.6 ± 9.8. |
| fig14-speeds-consistent | reproduced | Cell 34: the difference between mice is 1.2–5.0 mm/s, below the smaller SD in 72 of 72 readings. |
| fig15-excitability-means | not_reproduced | Cell 36: no reading matches as printed or on a shared power of ten (0 of 24). Means are about 17–37 s⁻² (0.03–0.06 per frame²). The ratio Keta2/Keta1 is 1.00–1.26, so "compatible" holds, but the values themselves fail. |
| fig15-excitability-skewed | not_reproduced | Cell 38: no reading has positive skew with median below mean in both mice. Skew runs from −0.35 to 0.19, and the median is above the mean in 15 of 16 rows. |
| fig16-excitability-map-central | not_reproduced | Cell 40: readings (a) and (b) fail for every mouse and reading. The maxima sit on the top edge (row 0), and a variant without a two-pixel border also fails. The maps show gradients toward the top/right, not a central peak. |
| fig17-simulated-spectrum | reproduced | Cell 44: reading (a) holds for 6 of 8 Keta2 sets (t2 and t9 fail) under every seed and both Down rates. Reading (b) holds for 3–5 of 8. The match is close to built in, because the simulation is driven by the set's own minima. |
| fig18-simulated-signal | not_reproduced | Cell 47: 0 runs fall within 2.93 ± 0.293 ms. Median absolute lags are 5–519 ms; the closest set is t6 at 5.4 ms. |
| fig19b-simulated-speed | not_reproduced | Cell 49: pooled simulated speeds are 2.96–8.16 mm/s; 0 of 24 readings pass for every seed. Per set (cell 50) the range is 3.8–8.7 mm/s. See problem 2. |
| fig19a-simulated-excitability-gaussian | not_reproduced | Cell 52: reading (a), against Keta2's Figure 15b distribution (skew −0.037), passes 0 of 8 sets under all seeds, because simulated \|skew\| is about 0.2–0.5. Reading (b) passes 3–4 of 8 sets, which is no better than a coin flip across sets. |
| sim-excitability-map-random | partially_reproduced | Cell 54: under Down rate 1 (O9 a), 4–6 of 8 sets show no significant structure. Under Down rate 5 (O9 b), only 1 of 8 does. Simulated Moran's I is at most 0.32, against 0.83–0.95 for Keta2. |

### B. Problems

1. **[affects a conclusion: fig13]** `origin_stats`, cells 29–30: orientation decides the outcome. The data descriptor says both "left = caudal, up = medial" and "specular". The paper calls the imaged hemisphere the left one, which puts anterior on the left. The notebook runs both orientations but states no choice. I chose "mirrored" based on the paper's own wording, not the data. Two further issues in the same cell:
   - The posterior-spot test (any raw 3×3 local maximum in the posterior-medial third) cannot separate the mice. Keta2, which the paper says has no spot, has 20–34 such maxima. The statistic that does separate them is the posterior-medial peak relative to the map maximum: 0.46–0.76 for Keta1 against 0.14–0.30 for Keta2. This is a weakness in the claims file's criterion.
   - Origins concentrate on the edge of the illumination mask (cell 31 figure).
2. **[affects a conclusion: fig19b, also fig19a and sim-excitability-map-random]** `toy_model`, cells 42 and 49: simulated speed doubles when the Down rate goes from 1 to 5 spikes/s (about 4 to 8 mm/s), because with about 10 neurons per pixel Poisson noise dominates the transition times. The paper does not give the rate. The claims file's O9 allows only 1 and 5, and speed was still rising at 5. The not_reproduced outcome therefore rests on a range of readings that may not include the paper's value. I am reporting this as a limit of the claims file, not an error in the notebook.
3. **[does not affect a conclusion]** `normalize`: it divides by the maximum, while Section 3.1 says "absolute maximum". The docstring says the notebook reports both; it reports neither. This changes excitability only by a factor of up to about 2, far short of the roughly 30× gap in fig15. It does not change transition times.
4. **[does not affect a conclusion]** `lags_for`, cell 47: the cross-correlation peak search is clipped to ±10 frames. Peaks that hit the boundary (t9 reaches 400 ms, the cap) are reported as if they were real lags. This does not change the outcome.
5. **[does not affect a conclusion]** Cell 52: reading (a) uses only one Keta2 distribution (N = 6, O2 a, all minima), although fig15 spans O1/O2/O7 readings. Keta2's \|skew\| under the other readings (at most 0.35, cell 38) is still mostly below the simulated values, but kurtosis for those readings is not shown.
6. **[does not affect a conclusion]** Cells 4 and 11: the archive metadata disagree with the paper: strain GP5.5 vs GP5.17, "3 subjects", TissueSample "Ketamine II t3" vs file t4, and "field of view of 5,2 mm2". These are printed but not discussed. If 5.2 mm² were an area, pixels would be about 23 µm and every speed would scale by about 0.46, moving fig14 out of tolerance. The notebook uses the paper's 50 µm. That is the right choice for testing the paper, and the visible anatomy is consistent with it.
7. **[does not affect a conclusion]** fig12a passes on one set out of eight. The criterion allows this, but the result is fragile: the eight-set average is 1.0–1.225 Hz.

I re-tested `minima`, `wave_speed`, `wavehunt`/`wavehunt_local` and `lognormal_kernel` on synthetic inputs, and all behave correctly:
- `minima` recovers the vertex and the coefficient a exactly.
- `wave_speed` returns 25 mm/s for a planar wave, including a diagonal one.
- Both WaveHunt variants split 5 synthetic waves correctly.
- The kernel's mode is at 4 steps, and it falls to half its peak by about 480 ms, consistent with the paper's t_half of 0.5 s.

Reusing global-wave indices from the normalize-after run for the normalize-first excitability (cell 36) is valid, because both are positive rescalings of the same filtered signal and so have the same minima.

### C. What I could not check

- **The true image orientation (fig13).** I would need the descriptor's orientation figure or the paper's Figure 1 atlas overlay set against a mean image. Missing output: a mean image with the vasculature annotated, or the descriptor figure placed next to the mask.
- **Whether WaveHunt stopped at `min_lag` without reaching unicity.** `final_lag` is computed but never printed. Missing output: final lag per set and reading.
- **The absolute-maximum normalization variant**, promised in the helper docstring and not in the notebook.
- **Keta2 excess kurtosis under the other O1/O2/O7 readings (fig19a).** Missing output: kurtosis columns in cell 38.
- **Simulated speed at Down rates above 5 spikes/s (fig19b).** A sweep would show whether the paper's 18 mm/s can be reached at all.
- **Item 4 (blocked claims):** there are none, so I did not query the archive. The notebook's v2 file list (cell 3: 8 + 8 RAR sets, plus descriptor and metadata) matches the claims file's data description.

## End of run

22 turns, 5 minutes, $1.82 at API prices, result: success.
