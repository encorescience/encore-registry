# tiroshi-2019 · verifier-1 · run 49229254495

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls -la; ls paper docs docs/archives 2>/dev/null
```

```
Exit code 2
total 344
drwxr-xr-x 6 runner runner    4096 Dec 14 07:01 .
drwxr-xr-x 8 runner runner    4096 Dec 14 07:01 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 14 06:42 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 14 06:42 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec 14 07:01 .claude
-rw-r--r-- 1 runner runner       0 Dec 14 07:01 .env
-rw-r--r-- 1 runner runner       0 Dec 14 07:01 .env.development
-rw-r--r-- 1 runner runner       0 Dec 14 07:01 .env.development.local
-rw-r--r-- 1 runner runner       0 Dec 14 07:01 .env.local
-rw-r--r-- 1 runner runner       0 Dec 14 07:01 .env.production
-rw-r--r-- 1 runner runner       0 Dec 14 07:01 .env.production.local
-rw-r--r-- 1 runner runner       0 Dec 14 07:01 .env.test
-rw-r--r-- 1 runner runner       0 Dec 14 07:01 .env.test.local
drwx------ 2 runner runner    4096 Dec 14 07:01 .git
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 14 06:42 .gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 14 06:42 .github
-rw-r--r-- 1 runner runner       0 Dec 14 07:01 .gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 14 06:42 .idea
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat tiroshi-2019.yaml
```

```
<persisted-output>
Output too large (36.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/ebd2b191-557c-4a40-afbe-603d7fb6a63b/tool-results/bq2l7wcss.txt

Preview (first 2KB):
# Claims for Tiroshi & Goldberg (2019), PLoS Computational Biology, "Population dynamics and
# entrainment of basal ganglia pacemakers are shaped by their dendritic arbors",
# doi:10.1371/journal.pcbi.1006782, on CRCNS snr-1.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-14,
# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The version of record, open access (PMC6382172), from the Europe PMC JATS full text:
# main text, Materials and methods, figure legends, Table 1 and the legends of S1 to S3 Figs. The
# supplement S1 Appendix (pcbi.1006782.s004.docx, the XPPAUT code of the phase model) was read in
# full. S1 to S3 Figs are figures (EPS) whose legends are in the text. No PDF was supplied and no
# figure page was opened; no number below is read from a figure.
# Missing from the text read. The display equations (Eq 1 to Eq 9) are dropped by the JATS
# extraction. Their content is described in words, and Eq 5 is given in code form in S1 Appendix,
# but the closed forms of Eq 2 (the band-illumination phase shift fitted in Fig 2E and Table 1),
# Eq 3 and Eq 4 (the iterative map and perturbed period), Eq 6 and Eq 7 (Fourier series of the
# triangular PRC), Eq 8 (the Fokker-Planck PSTH model fitted in Fig 4C) and Eq 9 (the double
[... 11 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "tiroshi-2019.yaml"
}
```

```
1	# Claims for Tiroshi & Goldberg (2019), PLoS Computational Biology, "Population dynamics and
2	# entrainment of basal ganglia pacemakers are shaped by their dendritic arbors",
3	# doi:10.1371/journal.pcbi.1006782, on CRCNS snr-1.
4	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-14,
5	# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
6	#
7	# Text read. The version of record, open access (PMC6382172), from the Europe PMC JATS full text:
8	# main text, Materials and methods, figure legends, Table 1 and the legends of S1 to S3 Figs. The
9	# supplement S1 Appendix (pcbi.1006782.s004.docx, the XPPAUT code of the phase model) was read in
10	# full. S1 to S3 Figs are figures (EPS) whose legends are in the text. No PDF was supplied and no
11	# figure page was opened; no number below is read from a figure.
12	# Missing from the text read. The display equations (Eq 1 to Eq 9) are dropped by the JATS
13	# extraction. Their content is described in words, and Eq 5 is given in code form in S1 Appendix,
14	# but the closed forms of Eq 2 (the band-illumination phase shift fitted in Fig 2E and Table 1),
15	# Eq 3 and Eq 4 (the iterative map and perturbed period), Eq 6 and Eq 7 (Fourier series of the
16	# triangular PRC), Eq 8 (the Fokker-Planck PSTH model fitted in Fig 4C) and Eq 9 (the double
17	# exponential) are not in it. The claims that need them say so; the author takes them from the
18	# version of record's typeset article.
19	#
20	# Code read. None is linked for the analysis. The Methods say data were analysed with custom
[... 549 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 -c "
import json
nb=json.load(open('reproduce_tiroshi_2019.ipynb'))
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
1483 /tmp/claude-1001/nb.txt
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt"
}
```

```
1	==================== 0 markdown
2	# Reproducing Tiroshi & Goldberg (2019) from CRCNS snr-1
3	
4	Paper. Tiroshi L, Goldberg JA (2019). Population dynamics and entrainment of basal ganglia
5	pacemakers are shaped by their dendritic arbors. PLoS Comput Biol 15(2): e1006782,
6	doi:10.1371/journal.pcbi.1006782.
7	
8	Dataset. CRCNS snr-1 (doi:10.6080/K0S75DH3), read from the public S3 bucket `crcnsarchive` at
9	`snr-1/live/data.tar.gz`. CRCNS data sets are not versioned, so the version is recorded as
10	`unversioned` (docs/archives/crcns.md). The only published copy is the `live/` folder; there is no
11	`old/` folder, so there is no other version to choose, and the paper cites none. The data
12	description is version 0.62 (February 11, 2019). MD5 sums from the data set's `checksums.md5`:
13	`data.tar.gz` 3a2d9f5d980510a8c328ee75d511e0df, `docs/crcns_snr-1_data_description.pdf`
14	f9b22371da3479c2df305598e706a004. The archive is streamed once (`snr.stream_reduced`): each of its
15	four MATLAB 7.3 files is opened in memory with h5py and reduced to what the analyses need; nothing
16	is written to disk.
17	
18	Text. The claims file (`claims/tiroshi-2019.yaml`) was written from the version of record
19	(PMC6382172 JATS full text and S1 Appendix). Its display equations were lost in extraction; Eq 2, 3,
20	4, 5, 7, 8 and 9 used here were read from the version of record's JATS XML on journals.plos.org
[... 717 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 738,
 "limit": 750
}
```

```
738	--OUT--
739	  hold      cond         reading weights  tau_ms  tau_d_ms       rho       sse
740	-70 mV  Proximal       a one tau    none   8.937       NaN 5.932e-11 7.141e-05
741	-70 mV  Proximal       a one tau     sem   8.983       NaN 6.545e-11     1.361
742	-70 mV  Proximal b separate taus    none   5.212       500    0.1081 3.157e-05
743	-70 mV  Proximal b separate taus     sem   4.987       500    0.1155    0.5537
744	-70 mV FullField       a one tau    none   11.51       NaN    0.3152 2.937e-05
745	-70 mV FullField       a one tau     sem   11.56       NaN    0.3044    0.5913
746	-70 mV FullField b separate taus    none    11.7      1.49     3.865  2.93e-05
747	-70 mV FullField b separate taus     sem   11.51     13.41    0.2764    0.5913
748	
749	Main reading (a, least squares): tau proximal 8.94 ms, full-field 11.51 ms; rho proximal 0.0000, full-field 0.3152
750	lambda = 65 um / rho_proximal = 1.1e+09 mm; extent = rho_full-field * lambda = 3.45e+11 um
751	proximal, rho fixed at 0.00: best tau 8.94 ms, SSE 7.14e-05
752	proximal, rho fixed at 0.05: best tau 8.79 ms, SSE 7.41e-05
753	proximal, rho fixed at 0.20: best tau 8.38 ms, SSE 8.31e-05
754	full-field, rho fixed at 0.315: best tau 11.51 ms, SSE 2.94e-05
755	full-field, rho fixed at 0.440: best tau 11.07 ms, SSE 3.2e-05
756	
757	==================== 26 markdown
[... 727 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "snr.py"
}
```

```
1	"""Loading and measures for CRCNS snr-1 (Tiroshi & Goldberg 2019, PLoS Comput Biol 15:e1006782).
2	
3	The data set is one file, ``snr-1/live/data.tar.gz`` (MD5 3a2d9f5d980510a8c328ee75d511e0df in the
4	data set's checksums.md5), streamed from the public S3 bucket ``crcnsarchive``. It holds four MATLAB
5	7.3 (HDF5) files. ``stream_reduced`` reads the archive once, in order, opens each member in memory
6	with h5py and reduces it to what the analyses use, so that no file is written to disk and only one
7	member is held at a time.
8	
9	Data set: crcns:snr-1/unversioned, doi:10.6080/K0S75DH3.
10	
11	Where each parameter comes from is said where it is defined:
12	  [paper] a passage of the paper (Methods unless said), quoted in the notebook;
13	  [claim] the criterion of the claim in claims/tiroshi-2019.yaml;
14	  [std]   a standard choice for a detail that cannot change a result, said to be one;
15	  [assumption] a choice the paper leaves open that could matter; run under each reading in the notebook.
16	"""
17	import io
18	import tarfile
19	
20	import fsspec
[... 719 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat paper/snr-1.data-description.txt | head -150; wc paper/*
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n -i -E "PRC estimation|regress|50 equally|grand mean|triangular PRC|PSTH estimation|ms -1/2|sigma|σ|bootstrap|circular variance|0\.175|double exponential|rise time|Eq 9|steady|natural|cross-correlation|ANCOVA|rise stage|jitter|negative" paper/10.1371-journal.pcbi.1006782.txt | cut -c1-600
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n '137,170p;323,352p' paper/10.1371-journal.pcbi.1006782.txt | cut -c1-2500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s "https://crcnsarchive.s3-us-west-2.amazonaws.com/?list-type=2&prefix=snr-1/" | head -c 3000; echo; ls .claude 2>/dev/null
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s https://crcnsarchive.s3-us-west-2.amazonaws.com/snr-1/live/filelist.txt; echo; curl -s https://crcnsarchive.s3-us-west-2.amazonaws.com/snr-1/live/checksums.md5
```

Result: the fetched text is not kept.

**Agent**

Archive listing confirms only `data.tar.gz` plus docs; no images. Now testing helper functions on synthetic inputs.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/t.py <<'EOF'
import numpy as np, snr
from scipy import integrate
# 1 ccf_phase: response lagging by 0.1 cycle, inward (negative)
fs=2000; f=5; t=np.arange(0,3,1/fs)
s=np.sin(2*np.pi*f*t); r=-np.sin(2*np.pi*f*(t-0.1/f))
print("ccf lag", snr.ccf_phase(s,r,fs,f)[0])
# 2 zhat vs numeric Fourier coefficients
th=0.8; x=np.linspace(0,1,200001)[:-1]; tri=snr.tri_zero(x,th)
for k in [0,1,2,-1]:
    print(k, np.mean(tri*np.exp(-2j*np.pi*k*x)), snr.zhat(np.array([k]),th)[0])
# psth model with tiny sigma: peak at (1-theta)T0
tt=np.arange(0,0.2,0.0005); m=snr.psth_model(tt,8.0,12.0,0.05,0.9)
print("psth peak", tt[m.argmax()], "expected", 0.1/8)
# 3 PRC regression synthetic: pacemaker with triangular PRC, poisson pulses
rng=np.random.default_rng(1)
T=0.1; theta=0.75; A=0.02
sp_all=[];pu_all=[]
for rep in range(25):
    pu=np.cumsum(rng.exponential(0.006,3000)); pu=pu[pu<5]
    spikes=[0.0]; ph=0.0; tcur=0.0; i=0
    # event-driven: phase advances; each pulse advances phase by A*tri
    for p in pu:
        # advance phase to p
        ph+= (p-tcur)/T*(1+rng.normal(0,0.0))
        while ph>=1:
            # spike time
            tsp=p-(ph-1)*T; spikes.append(tsp); ph-=1
        tcur=p
        ph+=A*snr.tri_zero(ph,theta)
        if ph>=1: spikes.append(p); ph=0
    sp_all.append(np.array(spikes)); pu_all.append(pu)
coef,ic,n=snr.prc_regression(sp_all,pu_all)
isi=np.concatenate([np.diff(s) for s in sp_all])
prc=-coef/isi.mean(); phi=(np.arange(50)+.5)/50
print("synthetic PRC fit (theta,A,C):", snr.fit_triangle(phi,prc), "true", theta, A, 0)
# 4 model map quick
ps,tp,nx=snr.model_map(0.9, npsi=100, method="euler", dt=0.001)
print("model fp", snr.stable_fixed_points(ps,nx))
# 5 cable phase limits
print("cable rho->0", snr.cable_phase(np.array([10.]),0.01,0.0), np.arctan(2*np.pi*10*0.01)/2/np.pi)
w=2*np.pi*10*0.01; z=np.sqrt(1+1j*w); rho=0.4
direct=(-np.angle((1-np.exp(-rho*z))/z)+np.arctan(w))/2/np.pi
print("cable direct", direct, snr.cable_phase(np.array([10.]),0.01,rho))
# 6 bootstrap null calibration
rng=np.random.default_rng(0); ph=rng.uniform(0.4,0.8,30); amp=rng.uniform(0.2,0.9,30)
ps_=[]
for i in range(200):
    obs=rng.choice(ph,size=20,p=amp/amp.sum()).mean()
    ps_.append(snr.bootstrap_mean_phase(ph,amp,20,obs,rng,2000)[1])
print("two-sided null p<0.05 frac", np.mean(np.array(ps_)<0.05))
EOF
python3 $TMPDIR/t.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/t.py", line 1, in <module>
    import numpy as np, snr
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
cd  ls -d /usr/bin/python3* ~/.venv* /opt/* 2>/dev/null; pip install --user -q numpy scipy fsspec h5py 2>&1 | tail -2
```

```
/opt/actionarchivecache
/opt/az
/opt/containerd
/opt/google
/opt/hca
/opt/hostedtoolcache
/opt/microsoft
/opt/pipx
/opt/pipx_bin
/opt/post-generation
/opt/primer
/opt/runner-cache
/opt/volume-initializer
/usr/bin/python3
/usr/bin/python3-config
/usr/bin/python3.14
/usr/bin/python3.14-config
[notice] A new release of pip is available: 26.3 -> 26.3.1
[notice] To update, run: pip install --upgrade pip
```

**Agent calls Bash**

```bash
cd  timeout 900 python3 $TMPDIR/t.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/t.py", line 1, in <module>
    import numpy as np, snr
ModuleNotFoundError: No module named 'snr'
```

**Agent calls Bash**

```bash
cd  PYTHONPATH=. timeout 1800 python3 $TMPDIR/t.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/t.py", line 1, in <module>
    import numpy as np, snr
  File "snr.py", line 20, in <module>
    import fsspec
ModuleNotFoundError: No module named 'fsspec'
```

**Agent calls Bash**

```bash
cd  pip install --user -q fsspec h5py 2>&1 | grep -v notice; PYTHONPATH=. timeout 1800 python3 $TMPDIR/t.py
```

```
Exit code 1

Traceback (most recent call last):
  File "/tmp/claude-1001/t.py", line 1, in <module>
    import numpy as np, snr
  File "snr.py", line 23, in <module>
    from scipy import optimize, signal, stats
ModuleNotFoundError: No module named 'scipy'
```

**Agent calls Bash**

```bash
cd  pip install --user scipy 2>&1 | tail -3; PYTHONPATH=. timeout 1800 python3 $TMPDIR/t.py
```

```
[notice] A new release of pip is available: 26.3 -> 26.3.1
[notice] To update, run: pip install --upgrade pip
ccf lag 0.1
0 (0.5+0j) (0.5+0j)
1 (-0.10939252501941978+0.15056589367141993j) (-0.10939252501042265+0.1505658936590364j)
2 (-0.07159833717166976+0.02326370996460015j) (-0.07159833714811485+0.023263709956946675j)
-1 (-0.10939252501941978-0.15056589367141993j) (-0.10939252501042265-0.1505658936590364j)
psth peak 0.013000000000000001 expected 0.0125
synthetic PRC fit (theta,A,C): [7.63357784e-01 1.98290720e-02 5.92149461e-04] true 0.75 0.02 0
model fp [np.float64(0.5359441010069241)]
cable rho->0 [0.08928308] 0.08928307676483904
cable direct 0.09819422722890489 [0.09819423]
two-sided null p<0.05 frac 0.03
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/t2.py <<'EOF'
import numpy as np, snr
rng=np.random.default_rng(2)
T=0.1; theta=0.75; A=0.02
def sim(noise):
    sp_all=[];pu_all=[]
    for rep in range(25):
        pu=np.cumsum(rng.exponential(0.006,3000)); pu=pu[pu<5]
        spikes=[0.0]; ph=0.0; tcur=0.0
        for p in pu:
            ph+=(p-tcur)/T + rng.normal(0,noise*np.sqrt(p-tcur))
            while ph>=1:
                spikes.append(p-(ph-1)*T); ph-=1
            tcur=p; ph+=A*snr.tri_zero(ph,theta)
            if ph>=1: spikes.append(p); ph=0
        sp_all.append(np.array(spikes)); pu_all.append(pu)
    return sp_all,pu_all
phi=(np.arange(50)+.5)/50
for noise in [0.0,0.3]:
  sp,pu=sim(noise)
  for drop in [0,0.05,0.15]:
    sp2=[s[rng.random(len(s))>drop] for s in sp]
    coef,ic,n=snr.prc_regression(sp2,pu)
    isi=np.concatenate([np.diff(s) for s in sp2])
    print(noise,drop,np.round(snr.fit_triangle(phi,-coef/isi.mean()),4))
EOF
PYTHONPATH=. timeout 1800 python3 $TMPDIR/t2.py
```

```
0.0 0 [7.647e-01 1.990e-02 6.000e-04]
0.0 0.05 [ 0.87    0.0086 -0.0315]
0.0 0.15 [ 0.77    0.0119 -0.047 ]
0.3 0 [ 0.8202  0.0179 -0.0087]
0.3 0.05 [ 0.87    0.0173 -0.0387]
0.3 0.15 [ 0.29    0.0082 -0.0477]
```

**Agent**

**Verifier report, round 1: Tiroshi & Goldberg 2019 on CRCNS snr-1**

The claims file has 17 claims. I checked the notebook's outputs against each criterion, read `snr.py`, and ran the helpers on synthetic inputs in `$TMPDIR`. The CCF lag, the Fourier coefficients of Eq 6/7, the PSTH peak at (1−θ)·T0, PRC recovery from a simulated pacemaker, the model fixed point (0.536), Eq 2 against a direct complex computation, and the null calibration of the bootstrap all behave correctly. I also listed the archive's S3 bucket.

### A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| soma-diameter | blocked (data_missing) | The bucket's `filelist.txt` lists only `data.tar.gz` and the docs. The archive holds four .mat files of electrophysiology (cell 15) and no images, so no part can be tested. |
| fig2e-phase-shift-full-field-larger | reproduced | Every ANCOVA reading gives p ≤ 4e-7 (paper 1.2e-6). Full-field phase is above proximal at 20 of 21 frequencies, and both slopes are positive (0.0080 and 0.0095 cycles/Hz) (cell 19). |
| fig2f-amplitude-comparable | partially_reproduced | Per-cell RST finds no difference (p = 0.34 and 0.26, n = 6), but full-field medians are about 1.7× proximal (7.8 vs 4.5 pA) and the per-cell-frequency RST gives p = 5e-8. Spearman amplitude–phase is significant at 1.5 Hz (p = 0.005, one of 19 testable frequencies). That is about what chance predicts, but it breaks "no significant correlation" as the criterion is written (cell 21). |
| figs1-voltage-independence | reproduced | At −60 and −50 mV every ANCOVA reading gives p < 1e-6 with full-field larger, and per-cell amplitude RSTs are not significant (cell 23). The variant ANCOVA, which the criterion does not require, finds a holding-potential effect at p = 8e-20. That contradicts the claim's clause "do not depend on voltage". |
| table1-cable-fit | not_reproduced | Both τ are within tolerance (8.94 and 11.51 ms), but ρ_proximal is about 0 (6e-11) and ρ_full-field is 0.315 (target 0.44 ± 0.044). So λ and the extent are undefined. Proximal ρ is not identifiable: the error barely changes between ρ = 0 and 0.05 (cell 25). The partial outcome needs both ρ in tolerance, so it does not apply. |
| figs1-rho-minus60 | not_reproduced | Full-field ρ is 0.321 at −60 mV (target 0.22 ± 0.022) and 0.720 at −50 mV (range 0.396–0.484). No reading lands in range (cell 27). |
| fig3c-rise-time-larger-full-field | reproduced | τ rise is 1.48 vs 3.64 ms, both within tolerance, with RST p = 7e-5. All four method × window readings agree (cell 31). |
| figs2-decay-not-different | reproduced | τ decay is 4.95 vs 4.85 ms, RST p = 0.49, and the other readings give p = 0.53–0.87 (cell 33). Caveat: problem 3. |
| fig3d-prc-distinct-earlier-peak | reproduced | Under reading a (triangle fitted to the mean PRC), θ is 0.818 vs 0.733, both within tolerance, and the full-field peak is earlier. The rise-stage ANCOVA gives p ≤ 2e-15 (cell 37). This rests on one reading: the per-cell fits reverse the order (0.650 vs 0.691), and A and C are far from the paper's values (problem 1). |
| fig3d-prc-type-one | not_reproduced | By the criterion, the mean PRC sits below zero by more than its SEM at 40 of 40 proximal and 25 of 40 full-field bins in 0.1–0.9 (cell 39). The "after removing C" variant is not in the criterion. See problem 8 on the criterion itself. |
| fig4b-barrage-raises-rate | partially_reproduced | Both signed-rank tests give p = 3.8e-6, with all 19 cells increasing in each condition. The increases are 42.3% and 30.1% under reading a, and no reading reaches 33 ± 3.3 or 19 ± 1.9 (cell 43). |
| fig4b-rates-similar-across-conditions | reproduced | RST p is 0.919 for baseline and 0.965 / 0.919 for the two steady-state windows (cell 45). |
| fig4c-psth-peak-delayed | reproduced | With onset at 3.0 s, the empirical delay is 12 ms and the fitted θ are 0.920 and 0.765, both within tolerance, with a gap of 0.155 (> 0.068) (cell 47). Aligning on the first pulse instead gives a delay of 8 ms and a full-field θ out of tolerance. σ is pinned at its bound in all 8 fits (problem 4). |
| fig5-current-entrainment | partially_reproduced | The mean locking phase of locked trials is 0.559 / 0.563, inside 0.45–0.66. But all 17 current-injection trials pass the 0.175 threshold, including f/f0 = 1.4–2.4, so the locked-vs-unlocked detuning test cannot run. The "unlocked away from f0" half is not supported (cell 51). |
| fig6-model-locking-phases | reproduced | Stable fixed points are 0.5363 (θ 0.9) and 0.5986 (θ 0.75), and the Euler variants agree (cell 53). I independently got 0.5359. |
| fig6i-full-field-locks-later | reproduced | Under the amplitude-weighted circular mean (both vector readings), the means are 0.557, 0.577 and 0.668, all within tolerance. The shifts are 0.090 and 0.111, inside 0.0648–0.1144. One-sided p is about 1e-4 for full-field vs proximal and about 1e-5 for full-field vs current. The result is stable across 5 seeds and holds with only 2.5–21 Hz trials (cell 55). Under the other two averaging readings the shifts fall out of range. |
| fig6i-entrainment-efficacy | reproduced | Fraction locked is 1.00 for current, 0.97 for full-field and 0.53 for proximal. RST on amplitudes gives p = 4e-7 (current vs proximal) and 2e-8 (full-field vs proximal). The ordering holds when restricted to detuning < 0.3 (cell 57). |

### B. Problems

1. **[affects a conclusion]** Spike detection is never validated (`spikes_from_candidates`; cells 34–35).
   - The docstring says "the notebook shows the threshold's effect", but no cell does.
   - Several barrage cells have 18% of ISIs longer than 1.5× the median and CV up to 1.19, which points to missed spikes.
   - In my simulation, dropping 5% of spikes turns a clean triangle (C ≈ 0, A = 0.02) into one with C ≈ −0.03, A about halved and θ shifted. That matches the notebook's C = −0.023 and A = 0.005.
   - This bears on fig3d θ, fig3d-prc-type-one (the uniform negative offset) and the fig4b percentages.
2. **[affects a conclusion]** fig3d-prc-distinct-earlier-peak passes only when the triangle is fitted to the mean PRC; the per-cell fits reverse the peak order (cell 37). Together with problem 1, the in-tolerance θ is fragile.
3. **[affects a conclusion]** In `fit_double_exp` (cell 29), 26 of 96 fits have τ rise within 5% of τ decay. In the main reading this covers 7 of 11 full-field cells (e.g. Cell10 4.61/4.64, Cell2 2.70/2.71). For those cells the fit has collapsed to an alpha function, so the full-field "decay" constants that figs2 compares are not separable from rise. The rise-time result still holds via peak times (full-field 2.2–5.1 ms vs proximal 1.7–3.4 ms).
4. **[does not affect a conclusion]** `fit_psth` puts σ at its lower bound (0.05) in all 8 fits (cell 47), so θ reduces to 1 − t_peak·F_base, read from one noisy 4 ms bin. The σ unit in the paper (ms^-1/2) is unresolved; σ is not required.
5. **[affects a conclusion]** For fig5, f0 reading (b) is the median rate over the stimulated trials, which entrainment pulls toward f, so the estimate is circular (cell 49). Cells 4 and 5 get f0 = 1.5 and 1.9 Hz. Locking at integer multiples, which the paper allows, is not separated, so "unlocked away from f0" cannot be judged.
6. **[does not affect a conclusion]** The ANCOVAs in cells 19, 23 and 37 and the amplitude tests in cell 21 treat cell-frequency or cell-bin values as independent, which inflates p (e.g. 1e-14 against the paper's 1.2e-6). The means layouts agree in direction. The voltage variant also pools the same cells across −60 and −50 mV (cell 13 shows they are the same cells).
7. **[does not affect a conclusion]** `bootstrap_mean_phase` builds its null from arithmetic means of resampled phases, centred on the weighted arithmetic mean, but compares it with whichever statistic the reading uses (e.g. the weighted circular mean). p reaches the floor of 1e-5. Phases are far from the wrap, so the effect is small.
8. **[affects a conclusion; claims file]** The fig3d-prc-type-one criterion is stricter than the paper. The paper's own fit (A = 0.0103, C = −0.0041, θ = 0.831) is below zero for phases under about 0.33, inside the 0.1–0.9 band the criterion tests. The paper also says negative values are "inconsequential". The not_reproduced outcome partly reflects this reading.
9. **[does not affect a conclusion]** In fig2f, the Spearman correlation pools both conditions within each frequency, so condition confounds amplitude with phase. ρ is NaN at 0.5 and 1.25 Hz because of missing phases (cell 21).
10. **[does not affect a conclusion]** The main fig6i analysis includes 6 trials below 2.5 Hz; the 2.5–21 Hz variant gives the same outcome.

**Chance level.** The paper's 0.175 matches √(3/N) for N = 100 uniform phases. The notebook applies it to trials with 68 to several hundred spikes (median 457). For N = 68 the 95% chance level is about 0.21, so trials near the threshold could be at chance. It cannot change the efficacy ordering, but no per-trial check is shown.

### C. What I could not check, and what would settle it

- **Spike detection:** example raw traces with detected spikes, ISI histograms for the high-CV cells, and the PRC fit, rates and percentages under 2–3 thresholds.
- **ChR2 fits:** the fitted A values and whether they hit the ±1e4 bound, plus a fit with τ rise constrained below τ decay, or the peak and half-decay times as model-free alternatives.
- **Equation forms:** I could not see Eq 2, 3, 8 or 9 in the version of record. I verified only that `cable_phase` matches a semi-infinite cable illuminated over a band from the soma, and that Eq 8 behaves as described. Printing the MathML-derived equations in the notebook would allow a check.
- **PSTH fit:** the θ fit with σ fixed at plausible converted values, and θ uncertainty from resampling cells.
- **Entrainment thresholds:** spike counts and amplitudes for each locked trial against a chance threshold for that trial's N.
- **Harmonic locking:** spikes per stimulus cycle for each current-injection trial.
- **Cell grouping:** whether the time-gap grouping of entrainment trials into 6 cells is right; the files carry no cell identifier.

## End of run

20 turns, 4 minutes, $1.86 at API prices, result: success.
