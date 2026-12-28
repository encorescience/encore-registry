# racz-2025 · verifier-1 · run 52100922057

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f | grep -v '^./\.' | xargs ls -la; wc -c paper/*
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "racz-2025.yaml",
 "allow_large": true
}
```

**Agent calls Read**

```json
{
 "file_path": "ei_slopes.py"
}
```

```
1	# Claims for Racz et al. (2025), "Reduced temporal variability of cortical excitation/inhibition ratio
2	# in schizophrenia", Schizophrenia 11, 20, doi:10.1038/s41537-025-00568-3, tested on Zenodo 14808296.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
4	# protocol as stated in docs/protocol.md (version pilot-20, Reader).
5	#
6	# Text read. The published open access article as served by Europe PMC (PMC11836122, JATS XML
7	# flattened), with main text, Table 1, legends and Methods, and its supplement
8	# (41537_2025_568_MOESM1_ESM.docx, the IRASA theory and Figure S1). There is no PDF under paper/.
9	# Figures 1, 3, 4 and S1 were viewed as the image files of those figures in the paper's own code
10	# repository (figures/). A value or count read from an image is marked as such.
11	#
12	# Seen of the dataset: its title and its description on the archive. No file list, file or data.
13	#
14	# Dataset. The Data availability statement cites https://zenodo.org/records/14808296
15	# (10.5281/zenodo.14808295), raw EEG with demographic and clinical information.
16	#
17	# Data the paper used. 38 patients with schizophrenia (SZ) and 39 healthy controls (HC) enrolled; 8 of
18	# each excluded for low data quality, leaving 30 SZ and 31 HC. One resting-state recording each, eyes
19	# closed, two minutes, 64-channel Neuroscan at 1000 Hz, 10-10 locations, linked mastoid reference.
20	# Also age, sex, years in education, and for SZ illness duration, chlorpromazine (CPZ) equivalent dose
[... 503 more lines not kept]
```

```
1	"""Time-resolved spectral slopes of resting EEG, after Racz et al. (2025), from Zenodo 14808296.
2	
3	Where the parameters come from. "Claims (P)", "(I)" and so on are the shared methods at the top of
4	claims/racz-2025.yaml, which cite the paper and its code. "Code" is
5	github.com/samuelracz/schizophrenia_EI_variability at CODE_COMMIT.
6	
7	- Participants and epochs: miscellaneous/fnames_times_ec.mat of the code (claims S).
8	- 55 channels, 256 Hz, 0.5 to 100 Hz Butterworth, notches, extended Infomax ICA, MARA, common average:
9	  claims (P). Filter order is open, so `preprocess` takes it: reading (a) is butter(4) run forward and
10	  backward, reading (b) is butter(2) run forward and backward (order 4 in total).
11	- IRASA and the slope fits: claims (I), from amri_sig_fractal.m, amri_sig_filtfft.m, amri_sig_plawfit.m.
12	- Networks: claims (N), from func_map_to_RSN.m.
13	- Resampling filter to 256 Hz, FIR notch length and edge padding: the defaults of EEGLAB's pop_resample
14	  (Kaiser FIR, cutoff 0.9 and transition 0.2 of the new Nyquist limit) and pop_eegfiltnew (Hamming FIR,
15	  order 3.3 / transition width), the functions script_00_preproc_ec_mara.m calls.
16	- Infomax constants: the defaults of EEGLAB's runica (learning rate 0.00065/log(channels), block
17	  5*log(frames), annealing 0.98 above 60 degrees, stop at 1e-7, at most 512 steps).
18	- MARA: features and linear discriminant written after MARA.m at MARA_COMMIT, trained on the plugin's own
19	  files fv_training_MARA.mat and inv_matrix_icbm152.mat, which are read from its repository. The curve
20	  fit uses SciPy's least squares in place of MATLAB's lsqcurvefit.
[... 582 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41537-025-00568-3.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 -I - <<'E'
import json
nb=json.load(open('reproduce_racz_2025.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f'\n=== {i} {c["cell_type"]}');print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[])) or str(o.get('evalue',''))
        print('--- out',list(o.get('data',{}).keys()));print(t[:9000])
E
```

```
<persisted-output>
Output too large (94KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/37917f2d-6690-4898-8c28-98b9140a2a46/tool-results/b39qdlaxa.txt

Preview (first 2KB):
=== 0 markdown
# Reproducing Racz et al. (2025) from Zenodo 14808296

**Paper.** Racz FS, Farkas K, Becske M, Molnar H, Fodor Z, Mukli P, Csukly G (2025). Reduced temporal
variability of cortical excitation/inhibition ratio in schizophrenia. *Schizophrenia* 11, 20.
[doi:10.1038/s41537-025-00568-3](https://doi.org/10.1038/s41537-025-00568-3). The claims file was written from the
published open access article (Europe PMC, PMC11836122) with its supplement.

**Dataset.** [Zenodo 14808296](https://zenodo.org/records/14808296), doi:10.5281/zenodo.14808296, pinned because the
paper's Data availability statement cites this record. It is also the only version of the deposit. Files read:
`schizophrenia_EI_dynamics_table.xlsx` (MD5 c50c01d570bf969c3fc2f7760de7ba5d, checked below) and
`sch_resting_64ch_ec.zip` (MD5 in the record 72ee823927bf2de20faa298664e9d160), which is read in place and only in
part, so its MD5 is not checked. Recordings read whole are checked against the CRC-32 the zip stores.

**Outside inputs.** From the paper's code repository, `samuelracz/schizophrenia_EI_variability` at commit c8acc84:
the list of the 61 participants and their 30 s epochs, the authors' preprocessed EEG, and their demographics table.
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
F=$(ls /home/runner/.claude/projects/*/*/tool-results/b39qdlaxa.txt); cp $F $TMPDIR/n.txt; head -c 34000 $TMPDIR/n.txt | tail -c +1900
```

```
<persisted-output>
Output too large (31.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/37917f2d-6690-4898-8c28-98b9140a2a46/tool-results/b1qeumd4w.txt

Preview (first 2KB):
 share one ICA per participant and filter, so its
seed is taken from the claim about the ICA, `racz-2025/methods-rejected-components`, with four more seeds (plus 1000 to 4000).

SZ is schizophrenia, HC healthy control. beta_lo, beta_hi and beta_bb are the slopes over 1 to 4, 20 to 45 and 1 to 45 Hz,
mu their mean and sigma their standard deviation over 12 windows. Networks: VN visual, SM somatomotor, DA dorsal attention,
VAL ventral attention and limbic, FP frontoparietal, DMN default mode.

| Claim | Data | Status |
|---|---|---|
| table1-groups-matched | dataset | tested |
| table1-clinical-characteristics | dataset | tested |
| methods-rejected-components | dataset | tested |
| fig1-representative-slopes | dataset | tested |
| fig3-bimodality-hc | dataset | tested |
| fig3-bimodality-sz | dataset | tested |
| fig3-bimodality-topography | dataset | tested |
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +33900 $TMPDIR/n.txt | head -c 32000
```

```
<persisted-output>
Output too large (31.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/37917f2d-6690-4898-8c28-98b9140a2a46/tool-results/b2rw2a6tr.txt

Preview (first 2KB):
 0.828
authors' preprocessed (55 - rank)     0 27.590 26.677 28.533  7.665       0.349           1.000
                            paper     0 26.550 24.940 28.370 10.160       0.180             NaN
Tolerances: all 26.55 +- 2.66, HC 24.94 +- 2.49, SZ 28.37 +- 2.84
ICA runs that reached the 512-step limit, of 61 per seed: {'a': [4, 4, 4, 4, 4], 'b': [7, 6, 6, 6, 5], 'fir': [33]}
sch_002 and sch_021, one recording with epochs 1 s apart, authors' counts: 22 and 24


=== 33 markdown
## fig3-bimodality-hc

> In HC, the time-averaged spectral slope is steeper in the high range (20 to 45 Hz) than in the low range (1 to 4 Hz) at 36 of the 55 channels.

## fig3-bimodality-sz

> In SZ, the time-averaged spectral slope is steeper in the high range than in the low range at 35 of the 55 channels.
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +65800 $TMPDIR/n.txt
```

```
<persisted-output>
Output too large (29.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/37917f2d-6690-4898-8c28-98b9140a2a46/tool-results/b3lm0wyvi.txt

Preview (first 2KB):
86   0.1010 1.8249 0.0680 0.2040        True        True
          raw, filter (a), seed + 2000  MWU   0.1284   0.1023 1.6662 0.0957 0.2207        True        True
          raw, filter (a), seed + 3000  MWU   0.1302   0.1006 2.0846 0.0371 0.1113        True        True
          raw, filter (a), seed + 4000    t   0.1274   0.1005 2.0234 0.0476 0.1427        True        True
                       raw, filter (b)    t   0.1287   0.1010 2.2173 0.0305 0.0914        True        True
          raw, filter (b), seed + 1000    t   0.1279   0.1006 2.1486 0.0358 0.1073        True        True
          raw, filter (b), seed + 2000  MWU   0.1275   0.1027 1.5797 0.1142 0.2284        True        True
          raw, filter (b), seed + 3000    t   0.1259   0.1002 2.0060 0.0494 0.1483        True        True
          raw, filter (b), seed + 4000    t   0.1257   0.1001 2.0171 0.0482 0.1480        True        True
                 authors' preprocessed    t   0.1264   0.0955 2.7353 0.0082 0.0493        True        True
         raw, filter (a), authors' ICA  MWU   0.1307   0.0952 2.6328 0.0085 0.0261        True        True
          raw, authors' filter and ICA    t   0.1271   0.0959 2.7483 0.0079 0.0476        True        True
         raw, authors' filter, own ICA  MWU   0.1186   0.0957 2.1567 0.0310 0.0931        True        True
      raw, filter (a), without sch_021    t   0.1300   0.0990 2.4130 0.0190 0.0795        True        True
      raw, filter (a), without sch_002    t   0.1300   0.0990 2.4113 0.0191 0.0736        True        True
      raw, filter (b), without sch_021    t   0.1287   0.0983 2.4477 0.0174 0.0523        True        True
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
wc -l $TMPDIR/n.txt; cp $TMPDIR/n.txt ./_n.txt; grep -n "^=== " _n.txt | tr '\n' ' '
```

```
1535 /tmp/claude-1001/n.txt
2:=== 0 markdown 51:=== 1 code 81:=== 2 markdown 86:=== 3 code 134:=== 4 markdown 140:=== 5 markdown 143:=== 6 code 196:=== 7 markdown 203:=== 8 markdown 206:=== 9 code 223:=== 10 markdown 227:=== 11 markdown 230:=== 12 code 250:=== 13 code 272:=== 14 markdown 277:=== 15 markdown 283:=== 16 code 318:=== 17 code 332:=== 18 markdown 336:=== 19 markdown 339:=== 20 code 393:=== 21 markdown 402:=== 22 markdown 405:=== 23 code 453:=== 24 markdown 458:=== 25 code 484:=== 26 markdown 489:=== 27 code 505:=== 28 markdown 508:=== 29 code 539:=== 30 markdown 544:=== 31 markdown 549:=== 32 code 582:=== 33 markdown 591:=== 34 code 657:=== 35 markdown 662:=== 36 code 714:=== 37 markdown 719:=== 38 code 774:=== 39 markdown 779:=== 40 code 886:=== 41 markdown 891:=== 42 code 996:=== 43 markdown 1001:=== 44 code 1136:=== 45 markdown 1141:=== 46 code 1171:=== 47 markdown 1176:=== 48 code 1221:=== 49 markdown 1226:=== 50 code 1304:=== 51 markdown 1309:=== 52 code 1369:=== 53 markdown 1374:=== 54 code 1447:=== 55 markdown 1452:=== 56 code
```

**Agent calls Read**

```json
{
 "file_path": "_n.txt",
 "offset": 40,
 "limit": 420
}
```

**Agent calls Read**

```json
{
 "file_path": "_n.txt",
 "offset": 460,
 "limit": 350
}
```

```
460	D["age"], D["edu"] = D.age.astype(float), D.edu_years.astype(float)
461	f = np.array([[(D.sex[sz] == "f").sum(), (D.sex[sz] == "m").sum()], [(D.sex[hc] == "f").sum(), (D.sex[hc] == "m").sum()]])
462	c = ss.chi2_contingency(f, correction=False)
463	print(f"Sex: SZ {f[0, 0]} F / {f[0, 1]} M, HC {f[1, 0]} F / {f[1, 1]} M; chi2 = {c.statistic:.4f}, p = {c.pvalue:.4f}  (paper 11/19, 13/18, 0.1773, 0.6737)")
464	t = ei.group_test(D.age[hc].values, D.age[sz].values)
465	print(f"Age: SZ {D.age[sz].mean():.2f} +- {D.age[sz].std():.2f}, HC {D.age[hc].mean():.2f} +- {D.age[hc].std():.2f}; test {t[0]}, statistic {t[3]:.4f}, p = {t[4]:.4f}  (paper 33.07, 33.06, t = -0.0008, p = 0.9993)")
466	e1, e0 = D.edu[sz].dropna(), D.edu[hc].dropna()
467	t = ei.group_test(e0.values, e1.values)
468	print(f"Education: SZ median {e1.median():.1f} [{e1.min():.0f}; {e1.max():.0f}] (n {len(e1)}), HC {e0.median():.1f} [{e0.min():.0f}; {e0.max():.0f}] (n {len(e0)}); test {t[0]}, statistic {t[3]:.4f}, p = {t[4]:.4f}  (paper 16, 16, z = 1.0439, p = 0.2965)")
469	own = pd.read_excel(ei.CODE + "miscellaneous/demographics_table.xlsx", sheet_name=None)
470	o1 = own["SZ"].set_index("code").edu_years.astype(float)
471	t = ei.group_test(e0.values, o1.values)
472	print(f"With the authors' own table, which has {o1['sch_046']} years for sch_046: test {t[0]}, statistic {t[3]:.4f}, p = {t[4]:.4f}, n {len(o1)}")
473	--- out []
474	Sex: SZ 11 F / 19 M, HC 13 F / 18 M; chi2 = 0.1773, p = 0.6737  (paper 11/19, 13/18, 0.1773, 0.6737)
475	
476	--- out []
477	Age: SZ 33.07 +- 9.73, HC 33.06 +- 10.31; test t, statistic -0.0008, p = 0.9993  (paper 33.07, 33.06, t = -0.0008, p = 0.9993)
478	Education: SZ median 16.0 [8; 18] (n 29), HC 16.0 [12; 18] (n 31); test MWU, statistic 1.1163, p = 0.2643  (paper 16, 16, z = 1.0439, p = 0.2965)
479	
[... 330 more lines not kept]
```

```
40	| fig3-bimodality-topography | dataset | tested |
41	| mean-slopes-no-group-difference | dataset | tested |
42	| broadband-no-group-difference | dataset | tested |
43	| fig4-da-variability-reduced | dataset | tested |
44	| fig4-vn-tendency | dataset | tested |
45	| fig4-sm-tendency | dataset | tested |
46	| fig4-val-fp-dmn-not-significant | dataset | tested |
47	| fig4-topography | dataset | tested |
48	| figs1-low-range-variability-no-difference | dataset | tested |
49	| fig5-da-variability-panss-positive | dataset | tested |
50	
51	=== 1 code
52	import os
53	
54	# one thread per process, set before NumPy loads: the helper runs four processes
55	os.environ.update(OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1")
56	
57	import re
58	import time
59	import warnings
[... 400 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "_n.txt",
 "offset": 810
}
```

```
810	DMN  MWU  0.5986  0.6353  0.3390  0.7346  0.7346
811	
812	mu(beta_lo), authors' preprocessed
813	    test      HC      SZ    stat       p   p_FDR
814	net                                             
815	VN     t  0.9673  0.8414  1.6353  0.1073  0.2389
816	SM     t  1.0172  0.9467  0.9262  0.3581  0.4297
817	DA     t  0.9739  0.8804  1.2291  0.2239  0.3359
818	VAL    t  1.0672  0.9517  1.5799  0.1195  0.2389
819	FP     t  1.0469  0.9249  1.5860  0.1181  0.2389
820	DMN  MWU  1.1348  1.0415  0.6564  0.5116  0.5116
821	
822	mu(beta_hi), raw, filter (a)
823	    test      HC      SZ    stat       p   p_FDR
824	net                                             
825	VN     t  1.8574  1.7321  0.8692  0.3883  0.3883
826	SM     t  1.8232  1.6730  1.0143  0.3146  0.3775
827	DA     t  1.9759  1.7972  1.1310  0.2626  0.3775
828	VAL    t  1.7304  1.5835  1.0340  0.3054  0.3775
829	FP     t  1.8496  1.6519  1.3075  0.1961  0.3775
[... 707 more lines not kept]
```

**Agent calls Bash**

```bash
rm -f _n.txt; curl -s https://zenodo.org/api/records/14808296 | python3 -c "
import json,sys;d=json.load(sys.stdin);print(d['metadata']['title'],d['metadata'].get('version'),d.get('revision'),d['conceptdoi'],d['doi']);print(d['metadata']['description'][:3000]);[print(f['key'],f['size'],f['checksum']) for f in d['files']]"
curl -s "https://zenodo.org/api/records/14808296/versions" | python3 -c "import json,sys;d=json.load(sys.stdin);print(d['hits']['total'])"
cat > $TMPDIR/t.py <<'E'
import sys;sys.path.insert(0,'
import numpy as np, ei_slopes as ei
from scipy.signal import butter,sosfiltfilt,sosfreqz
import scipy.stats as ss
rng=np.random.default_rng(0)
def pl(beta,n,fs,c=55):
    f=np.fft.rfftfreq(n,1/fs);f[0]=f[1]
    X=(rng.standard_normal((c,len(f)))+1j*rng.standard_normal((c,len(f))))*f**(-beta/2)
    x=np.fft.irfft(X,n,axis=1);return x/x.std(1,keepdims=True)
for beta in (1.,2.):
    x=pl(beta,60000,1000)[:,15000:45000]
    y0=ei._pad_fir(x,ei._resample_fir(32,125),32,125);print('shape',y0.shape)
    def rep(n,y):
        o=ei.window_slopes(y);print(beta,n,{k:round(float(o[k].mean()),3) for k in('lo','hi','bb','hi_noint')},'sd hi',round(float(o['hi'].std(1,ddof=1).mean()),3))
    rep('nofilt',y0)
    for r in 'a','b','fir': rep(r,ei.filter_epoch(x,r))
    y=sosfiltfilt(butter(1,[.5,100],'band',fs=256,output='sos'),y0,axis=1,padlen=6)
    for f in(50,100): y=ei._pad_fir(y,ei._notch_fir(f-.5,f+.5,256))
    rep('butter1',y)
    # alpha robustness
    t=np.arange(30000)/1000; rep('a+alpha',ei.filter_epoch(x+1.0*np.sin(2*np.pi*10*t),'a'))
# resample phase
t=np.arange(30000)/1000;s=np.sin(2*np.pi*7*t)[None]
y=ei._pad_fir(s,ei._resample_fir(32,125),32,125);tt=np.arange(7680)/256
print('resample err',abs(y[0,300:-300]-np.sin(2*np.pi*7*tt)[300:-300]).max())
# ICA
S=rng.laplace(size=(8,7680));S[0]=np.sign(np.sin(np.arange(7680)*.05))+.1*rng.standard_normal(7680)
A=rng.standard_normal((8,8));W,st=ei.runica(A@S,1);G=abs(W@A);print('amari',np.sort((G/G.max(1,keepdims=True)),1)[:,-2].max(),st)
from statsmodels.stats.multitest import multipletests
p=rng.random(55)**3;print('fdr',np.allclose(ei.fdr(p),multipletests(p,method='fdr_bh')[1]))
h,s=rng.normal(.5,1,31),rng.normal(0,1,30);print(ei.group_test(h,s),ei.group_test(h,s,'MWU'))
E
python3 $TMPDIR/t.py
```

Result: the fetched text is not kept.

**Agent**

The archive metadata matches the notebook: two files and a single version. NumPy isn't installed here, so I'll set up a temporary environment to test the helper functions on synthetic data.

**Agent calls Bash**

```bash
cd $TMPDIR && python3 -m venv v && v/bin/pip -q install numpy scipy pandas numba statsmodels fsspec aiohttp 2>&1 | tail -3; v/bin/python t.py
```

```
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
shape (55, 7680)
1.0 nofilt {'lo': 1.058, 'hi': 1.012, 'bb': 1.012, 'hi_noint': 1.018} sd hi 0.11
1.0 a {'lo': 0.699, 'hi': 1.184, 'bb': 0.964, 'hi_noint': 1.221} sd hi 0.116
1.0 b {'lo': 0.613, 'hi': 1.278, 'bb': 0.947, 'hi_noint': 1.319} sd hi 0.117
1.0 fir {'lo': 1.059, 'hi': 1.032, 'bb': 1.016, 'hi_noint': 1.044} sd hi 0.11
1.0 butter1 {'lo': 0.545, 'hi': 1.418, 'bb': 0.92, 'hi_noint': 1.456} sd hi 0.116
1.0 a+alpha {'lo': 0.679, 'hi': 1.314, 'bb': 0.955, 'hi_noint': 1.341} sd hi 0.111
shape (55, 7680)
2.0 nofilt {'lo': 2.104, 'hi': 2.032, 'bb': 2.032, 'hi_noint': 2.038} sd hi 0.111
2.0 a {'lo': 1.634, 'hi': 2.204, 'bb': 1.965, 'hi_noint': 2.241} sd hi 0.114
2.0 b {'lo': 1.559, 'hi': 2.297, 'bb': 1.949, 'hi_noint': 2.338} sd hi 0.114
2.0 fir {'lo': 2.104, 'hi': 2.051, 'bb': 2.036, 'hi_noint': 2.063} sd hi 0.111
2.0 butter1 {'lo': 1.517, 'hi': 2.437, 'bb': 1.927, 'hi_noint': 2.474} sd hi 0.114
2.0 a+alpha {'lo': 1.601, 'hi': 2.462, 'bb': 1.946, 'hi_noint': 2.479} sd hi 0.105
resample err 0.0003282322721762654
amari 0.03734011614222495 181
fdr True
('t', np.float64(0.5769052914350813), np.float64(-0.021400238237867134), np.float64(2.809670772504831), np.float64(0.006717117798260781)) ('MWU', np.float64(0.626194680024514), np.float64(-0.0284200729491201), np.float64(2.6472159604594285), np.float64(0.008115750591985415))
[... 1 more lines not kept]
```

**Agent**

**A. Outcomes**

Main basis: the dataset's raw EEG, filter readings (a) and (b), seed 0, with the other four seeds as a check. "Authors' EEG" means their preprocessed files, shown in the notebook as a variant.

| Claim | Outcome | Reason |
|---|---|---|
| table1-groups-matched | reproduced | Cell 25: sex counts are exact (chi2 0.1773, p 0.6737). Age is 33.07 vs 33.06 (p 0.9993). Education medians are 16 and 16 (p 0.2643, SZ n = 29). With the authors' value for sch_046 the paper's z = 1.0439 is recovered. |
| table1-clinical-characteristics | reproduced | Cell 27: all six means are within 10%. CPZ is 410.5 against 394.16 (n = 29); the others match to rounding. |
| methods-rejected-components | partially_reproduced | Cell 32: there is no group difference (p 0.51 to 0.77 over ten runs). The means are about 18.8 (all), 19.6/19.2 (HC, a/b) and 18.0/18.3 (SZ), all below tolerance. |
| fig1-representative-slopes | not_reproduced | Cell 36: beta_hi is significantly above beta_lo at F5 in both groups under every seed and both filters, so the pattern fails. 0 of 8 slopes are within tolerance. |
| fig3-bimodality-hc | not_reproduced | Cell 34: 55 channels against 36 ± 3.6, under both filters and all seeds. |
| fig3-bimodality-sz | not_reproduced | Cell 34: 55 channels against 35 ± 3.5, under both filters and all seeds. |
| fig3-bimodality-topography | not_reproduced | Cell 38: the significant fraction is 1.00 in every region, so it is not higher in parieto-occipital or central. The average difference does follow the paper's order (HC, filter a: 1.36 and 1.33 against 1.11/1.16). |
| mean-slopes-no-group-difference | reproduced | Cell 40: the smallest adjusted p at seed 0 is 0.377 (a) and 0.396 (b). No channel is significant after FDR. |
| broadband-no-group-difference | reproduced | Cell 42: the smallest adjusted p at seed 0 is 0.925 (a) and 0.823 (b). Unadjusted p is also never below 0.05. |
| fig4-da-variability-reduced | partially_reproduced | Cell 44: SZ is lower and both means are in tolerance (a: 0.1300 vs 0.1008; b: 0.1287 vs 0.1010). Unadjusted p is 0.026/0.031, but adjusted p is 0.087/0.091. Three of ten filter-seed runs have unadjusted p above 0.05. |
| fig4-vn-tendency | reproduced | Cell 46: p is 0.029/0.022 and adjusted p 0.087/0.091, with means in tolerance. One of ten runs (a, seed + 2000) gives p = 0.077. |
| fig4-sm-tendency | not_reproduced | Cell 48: SZ is lower, but p is 0.096 (a) and 0.168 (b), and above 0.05 in all ten runs. The SZ median is always out of tolerance. |
| fig4-val-fp-dmn-not-significant | partially_reproduced | Cell 50: SZ is lower and not significant in all three networks. The DMN SZ mean is out of tolerance in all ten runs (0.134/0.128 against 0.1134 ± 0.0113). |
| fig4-topography | partially_reproduced (rests on an assumption) | Cell 52: HC is above SZ at 51 (a) and 50 (b) of 55 channels, and parieto-occipital stands out in every run. The left frontal cluster passes in only 5 of 10 runs: seed 0 is partial under (a) and reproduced under (b). |
| figs1-low-range-variability-no-difference | reproduced | Cell 54: the smallest adjusted p at seed 0 is 0.563 (a) and 0.903 (b). No channel is significant after FDR. |
| fig5-da-variability-panss-positive | not_reproduced | Cell 56: Spearman r is -0.24 (p 0.19) under (a) and -0.19 (p 0.31) under (b). No raw-EEG run with the Methods' filter and the notebook's own ICA is significant. |

No claim is treated as blocked. The Zenodo API lists one version with two files, the raw EEG zip and the workbook. Their checksums match those the notebook quotes.

**B. Problems**

1. **[affects a conclusion] The Methods' filter itself produces bimodality (cells 20, 34, 36, 38).**
   - I passed synthetic single-slope noise through the helper's own filters and IRASA. A true slope of 1.0 came out as follows:

     | Filter | beta_lo | beta_hi |
     |---|---|---|
     | None | 1.06 | 1.01 |
     | (a) | 0.70 | 1.18 |
     | (b) | 0.61 | 1.28 |
     | Authors' FIR | 1.06 | 1.03 |

   - So 55 of 55 channels is at least partly a filter artifact, not evidence about the brain signal. Cell 21 says the filter reaches both ranges but never measures the bias.
   - The not_reproduced outcomes for Figures 1 and 3 should be described as failures of the described preprocessing. They do not contradict the paper's finding.

2. **[affects a conclusion] The paper's stated filter does not match the authors' files (cell 20).**
   - Their EEG has no 0.5 Hz high-pass and is flat to 99 Hz.
   - On that EEG the notebook recovers the paper's results: 36 and 35 channels, 8 of 8 Figure 1 slopes, and DA t = 2.7353 with p = 0.0082. With the authors' confounder table, Spearman r is -0.3989 (p = 0.0290; the paper prints 0.0298).
   - This validates the IRASA, network and statistics code. It places the differences in preprocessing, and any conclusion must say so.

3. **[affects a conclusion] Results depend on which components are removed (cells 34, 44, 56).** With the authors' filter but the notebook's own ICA and MARA:
   - Significant bimodal channels fall to 0 and 0.
   - The PANSS correlation is 0.006.
   - DA has adjusted p = 0.093.

   This variant has one seed, and 33 of its 61 ICA runs hit the 512-step limit, so it is weak evidence about the cause.

4. **[affects a conclusion] Seed dependence (cells 44, 46, 52).** DA, VN and especially fig4-topography change outcome with the ICA seed. They should not be reported from seed 0 alone.

5. **[does not affect a conclusion] One recording is counted as two patients (cell 6).**
   - sch_002 and sch_021 hold identical bytes, and both are in the final sample. The SZ group therefore has 29 independent recordings.
   - Dropping either leaves the DA, VN and SM outcomes unchanged. On the authors' EEG, the SZ bimodality count falls from 35 to 29, outside tolerance.

6. **[does not affect a conclusion] Cell 7 overstates the duplicate check.**
   - It says the claims are tested again without sch_021 and without sch_002. Dropping sch_002 is run only for the Figure 4 network tests.
   - Neither exclusion is run for Table 1, the component counts, Figure 1 or either topography claim.

7. **[does not affect a conclusion] Log interpolation (cell 44).** Without it, DA has unadjusted p = 0.085 (a) and 0.058 (b), which would lower that claim to not reproduced. The claims file makes interpolation the main method, so the outcome stands but is fragile. This variant is not shown for the other networks.

8. **[does not affect a conclusion] Missing confounders in Figure 5 (cell 56).** One education value and one CPZ dose are filled with the mean, a choice not stated in prose as an assumption. Complete cases and the authors' table give the same outcome.

9. **[does not affect a conclusion] The authors' CPZ table is shifted by one row for some patients (cell 29).** This is well supported by the output and is a finding about the paper's inputs. Table 1 stays within tolerance.

10. **[does not affect a conclusion] MARA and Infomax are Python rewrites, not the original toolboxes (`Mara`, `_infomax`).**
    - Indirect support is good. Counts correlate 0.83 to 0.89 with the authors', and the mean is 28.1 against their 27.6 when their filter is used.
    - The paper's printed mean of 26.55 also differs slightly from the 27.59 implied by the rank of the authors' own files.

Helper checks on synthetic inputs passed:
- Resampling has no phase error.
- IRASA recovers known slopes without filtering.
- Infomax separates mixed sources.
- `fdr` matches statsmodels.

I found no hard-coded results, unit errors or departures from the claims file's channels, windows or tests. I also found no place where the claims file misreads the paper's text.

**C. What I could not check**

- **MARA and ICA against the MATLAB originals.** A per-component comparison with EEGLAB/MARA output for a few participants would settle it.
- **How much of the 55/55 bimodality is filter bias in the real data.** A synthetic single-slope control run through each filter, or slopes corrected for the filter's known gain, would show it.
- **Whether filtering the full recording before cutting the epoch changes sigma.** The claims file fixes epoch-first, so edge effects fall in the first and last windows. A run without those windows, or with full-recording filtering, would show the effect.
- **Statements about the authors' repository.** This covers the `script_00` comments, the epoch list and the tables, which I know only through the notebook and the claims file. Printing the cited lines would help.
- **Values the claims file read from figure images.** The images are not in my materials, though the authors'-EEG results agree with them.
- **The author's conclusions.** They were removed, so I could not check whether they reflect problems 1 to 4.

## End of run

15 turns, 3 minutes, $1.24 at API prices, result: success.
