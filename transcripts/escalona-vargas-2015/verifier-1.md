# escalona-vargas-2015 · verifier-1 · run 47028007426

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls -la; ls paper docs 2>/dev/null; wc -c *
```

```
Exit code 1
total 260
drwxr-xr-x 6 runner runner    4096 Dec  3 03:54 .
drwxr-xr-x 8 runner runner    4096 Dec  3 03:54 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec  3 03:29 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec  3 03:29 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec  3 03:54 .claude
-rw-r--r-- 1 runner runner       0 Dec  3 03:54 .env
-rw-r--r-- 1 runner runner       0 Dec  3 03:54 .env.development
-rw-r--r-- 1 runner runner       0 Dec  3 03:54 .env.development.local
-rw-r--r-- 1 runner runner       0 Dec  3 03:54 .env.local
-rw-r--r-- 1 runner runner       0 Dec  3 03:54 .env.production
-rw-r--r-- 1 runner runner       0 Dec  3 03:54 .env.production.local
-rw-r--r-- 1 runner runner       0 Dec  3 03:54 .env.test
-rw-r--r-- 1 runner runner       0 Dec  3 03:54 .env.test.local
drwx------ 2 runner runner    4096 Dec  3 03:54 .git
crw-rw-rw- 1 nobody nogroup   1, 3 Dec  3 03:29 .gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec  3 03:29 .github
-rw-r--r-- 1 runner runner       0 Dec  3 03:54 .gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec  3 03:29 .idea
[... 36 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "escalona-vargas-2015.yaml"
}
```

```
1	# Claims for Escalona-Vargas, Govindan, Furdea, Murphy, Lowery & Eswaran (2015), PLoS ONE
2	# 10(10):e0140894, on PhysioNet mmgdb (1.0.0).
3	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
4	# 2026-12-03, protocol pilot-20 as stated in docs/protocol.md.
5	#
6	# Text read: the version of record, open access, as served by Europe PMC (PMC4624716, JATS
7	# flattened to paper/10.1371-journal.pone.0140894.txt). Main text, Methods, Table 1, the
8	# figure legends and the Discussion. The paper has no supplement. No PDF was supplied, so
9	# Figures 1 to 6 were not seen, only their legends and the sentences that cite them. The
10	# table of average delays and speeds for subject 202 (Fig 3c) is printed only in the figure
11	# and its values are not in the text; no claim rests on them.
12	#
13	# Code read: none. The paper links no code and names no software. The box plot legends
14	# ("whiskers extensions are the most extreme data points", "+" markers for outliers) and the
15	# phrase "Tukey's least significant difference correction" read like MATLAB's boxplot and
16	# multcompare, but the paper does not say so.
17	#
18	# Data the paper used: 36 women at term (37 to 40 weeks) presenting at the Labor and
19	# Delivery triage unit of UAMS, each recorded once for about 20 minutes, seated and leaning
20	# forward into the 151 channel SARA magnetometer array, at 250 Hz. 25 recordings were
[... 327 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "mmg.py"
}
```

```
1	"""Loading and measures for the uterine MMG recordings of PhysioNet mmgdb, version 1.0.0.
2	
3	Escalona-Vargas, Govindan, Furdea, Murphy, Lowery & Eswaran (2015), PLoS ONE 10(10):e0140894,
4	doi:10.1371/journal.pone.0140894.
5	
6	The project holds 25 WFDB records (`<id>_<GA>`), each 147 or 148 SARA channels at 32 Hz in pT,
7	already downsampled, band-pass and notch filtered, with movement segments cut out (the project's
8	Data Description), and a record `sensorpositions` with the x, y, z (cm) of 149 channels. Files
9	are streamed from https://physionet.org/files/mmgdb/1.0.0/ and checked against SHA256SUMS.txt;
10	nothing is written to disk.
11	
12	Where the parameters come from. "Paper" is the Methods, Recordings, paragraphs 1 to 3; ref 24 is
13	Furdea et al. 2011 (Conf Proc IEEE EMBC 6025-6028, PMC3428146); ref 26 is Furdea et al. 2009
14	(Physiol Meas 30:1051, PMC2965828); ref 27 is Govindan et al. 2008 (NeuroImage 43:521,
15	PMC2597186). The paper gives these three only by citation, and says it follows them.
16	
17	- 30 s non-overlapping windows; a window is active in a quadrant when more than 20% of its
18	  sensors show a contractile pattern; pair windows need this in both quadrants: paper, and the
19	  claims file's opening comment. A remainder shorter than 30 s at the end is dropped (ref 26,
20	  section 2).
[... 513 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 -c "
import json
nb=json.load(open('reproduce_escalona_vargas_2015.ipynb'))
for i,c in enumerate(nb['cells']):
    print('='*20,i,c['cell_type'])
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: print('--out--');print(''.join(o['text']))
        elif 'data' in o:
            d=o['data']
            if 'text/plain' in d: print('--out--');print(''.join(d['text/plain']))
            else: print('--out--', list(d))
        elif o.get('output_type')=='error': print('ERROR',o['ename'],o['evalue'])
"
```

```
<persisted-output>
Output too large (73.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/d3704ab4-131a-434a-a50c-547dcdf21831/tool-results/br2a0u9pt.txt

Preview (first 2KB):
==================== 0 markdown
# Reproducing Escalona-Vargas et al. (2015) from PhysioNet mmgdb 1.0.0

**Paper.** Escalona-Vargas D, Govindan RB, Furdea A, Murphy P, Lowery CL, Eswaran H (2015).
Characterizing the propagation of uterine electrophysiological signals recorded with a multi-sensor
abdominal array in term pregnancies. *PLoS ONE* 10(10):e0140894.
[doi:10.1371/journal.pone.0140894](https://doi.org/10.1371/journal.pone.0140894). The claims file was
written from the version of record (open access, PMC4624716); the paper has no supplement and links no code.

**Dataset.** [PhysioNet mmgdb](https://physionet.org/content/mmgdb/1.0.0/), version 1.0.0,
doi:10.13026/c2zw95. It is the only published version, and the paper cites no version (its data statement
points to the authors). The project page asks users to cite this paper. Every file read is checked against
the version's `SHA256SUMS.txt`, whose own SHA-256 is checked against the registry's target list; the
SHA-256 of each file read is printed in the data check.

**Methods taken from cited papers.** The paper gives the contraction detection, the CoG cross-correlation
[... 21 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/d3704ab4-131a-434a-a50c-547dcdf21831/tool-results/br2a0u9pt.txt"
}
```

```
1	==================== 0 markdown
2	# Reproducing Escalona-Vargas et al. (2015) from PhysioNet mmgdb 1.0.0
3	
4	**Paper.** Escalona-Vargas D, Govindan RB, Furdea A, Murphy P, Lowery CL, Eswaran H (2015).
5	Characterizing the propagation of uterine electrophysiological signals recorded with a multi-sensor
6	abdominal array in term pregnancies. *PLoS ONE* 10(10):e0140894.
7	[doi:10.1371/journal.pone.0140894](https://doi.org/10.1371/journal.pone.0140894). The claims file was
8	written from the version of record (open access, PMC4624716); the paper has no supplement and links no code.
9	
10	**Dataset.** [PhysioNet mmgdb](https://physionet.org/content/mmgdb/1.0.0/), version 1.0.0,
11	doi:10.13026/c2zw95. It is the only published version, and the paper cites no version (its data statement
12	points to the authors). The project page asks users to cite this paper. Every file read is checked against
13	the version's `SHA256SUMS.txt`, whose own SHA-256 is checked against the registry's target list; the
14	SHA-256 of each file read is printed in the data check.
15	
16	**Methods taken from cited papers.** The paper gives the contraction detection, the CoG cross-correlation
17	and the bootstrap only by citation (refs 26, 24 and 27). Their author manuscripts in PMC (PMC2965828,
18	PMC3428146, PMC2597186) were read, and `mmg.py` says which passage each parameter comes from.
19	
20	| Claim | Tested |
[... 638 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/d3704ab4-131a-434a-a50c-547dcdf21831/tool-results/br2a0u9pt.txt",
 "offset": 659
}
```

```
659	--out--
660	<Figure size 800x300 with 1 Axes>
661	--out--
662	plotted means 2.73 to 6.95 cm/s; error bars reach -2.34 to 16.14 (all inside the axes)
663	
664	==================== 30 markdown
665	## fig4b-median-speeds
666	
667	> The medians across subjects of the average speed per quadrant pair are 4.03 (Q1-Q2), 4.44 (Q1-Q3), 2.36
668	> (Q1-Q4), 3.30 (Q2-Q3), 4.06 (Q2-Q4) and 2.36 (Q3-Q4) cm/s.
669	==================== 31 code
670	EXPECTED_MED = dict(zip(mmg.PAIRS, [4.03, 4.44, 2.36, 3.30, 4.06, 2.36]))
671	
672	def eval_4b(boot, cfg, lr, dist, tb):
673	    ps = mmg.pair_speeds(mmg.segments(tb, cfg, lr, boot, dist))
674	    med = ps.median()
675	    n_in = sum(abs(med[p] - v) <= 0.1 * v for p, v in EXPECTED_MED.items())
676	    return {"boot": boot, "config": cfg, "lr": lr, "dist": dist, **{p: med[p] for p in mmg.PAIRS},
677	            "subjects_min": int(ps.notna().sum().min()), "n_within": n_in, "ok": n_in == 6}
678	
[... 449 more lines not kept]
```

**Agent**

Read the claims, helper module and notebook. Now checking the paper text and testing the detection helper on synthetic input.

**Agent calls Bash**

```bash
cd  grep -n -i -E "quadrant|cross-corr|bootstrap|20%|threshold|wavelet|Hilbert|center of gravity|speed|Tukey|Kruskal|excluded|Fig 3|Fig 6|0\.5 s" paper/*.txt | cut -c1-600
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 33,36p paper/*.txt; sed -n 329p paper/*.txt; sed -n 341p paper/*.txt; sed -n 367p paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python3 -c "
import numpy as np, mmg
rng=np.random.default_rng(0)
# pure noise, 34 windows
for trial in range(3):
    y=1+0.2*rng.random(34)
    print('noise SNR',round(y.max()/y.min(),2),'frac marked',mmg.ap_threshold_marker(y).mean())
# noise + 3 burst windows of amplitude k
for k in [2,3,5,8,10,20]:
    y=1+0.2*rng.random(34); y[[5,6,20]]*=k
    m=mmg.ap_threshold_marker(y)
    print('burst x',k,'SNR',round(y.max()/y.min(),2),'T',round(1.179*np.exp(-0.273*y.max()/y.min()),3),'marked',m.sum(),'idx',np.flatnonzero(m)[:10])
# realistic: signal on full record
fs=32; n=32*60*17; t=np.arange(n)/fs
sig=rng.normal(size=(n,3))
env=np.zeros(n); 
for c0 in [200,500,800]: env+= 3*np.exp(-((t-c0)/20)**2)
from scipy.signal import butter, filtfilt
b,a=butter(4,[0.1/16,1/16],'band')
x=filtfilt(b,a,sig*(1+env[:,None]),axis=0)
y=mmg.window_hilbert_power(x)
print('windows',y.shape, 'snr', (y.max(0)/y.min(0)).round(2))
print('hw marked frac', mmg.detect_hw(x).mean(0), 'env marked frac', mmg.detect_envelope(x).mean(0))
"
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    import numpy as np, mmg
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
cd  ls ~/.venv* /opt 2>/dev/null; which -a python3 python uv pip 2>/dev/null; python3 -c "import sys;print(sys.version)"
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
pipx_bin
post-generation
primer
runner-cache
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3
/usr/bin/python3
/bin/python3
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
/opt/hostedtoolcache/Python/3.13.18/x64/python
/usr/bin/python
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd  uv venv -q $TMPDIR/v && VIRTUAL_ENV=$TMPDIR/v uv pip install -q numpy scipy pandas pywavelets scikit-learn fsspec wfdb 2>&1 | tail -3; $TMPDIR/v/bin/python -c "import numpy, sklearn, pywt, wfdb; print('ok')"
```

```
ok
```

**Agent calls Bash**

```bash
cd  $TMPDIR/v/bin/python -W ignore -c "
import numpy as np, mmg
rng=np.random.default_rng(0)
for trial in range(3):
    y=1+0.2*rng.random(34)
    print('noise SNR',round(y.max()/y.min(),2),'frac marked',mmg.ap_threshold_marker(y).mean())
for k in [2,3,5,8,10,20]:
    y=1+0.2*rng.random(34); y[[5,6,20]]*=k
    m=mmg.ap_threshold_marker(y)
    print('burst x',k,'SNR',round(y.max()/y.min(),2),'T',round(1.179*np.exp(-0.273*y.max()/y.min()),3),'marked',m.sum(),'idx',np.flatnonzero(m)[:10])
fs=32; n=32*60*17; t=np.arange(n)/fs
sig=rng.normal(size=(n,3))
env=np.zeros(n)
for c0 in [200,500,800]: env+= 3*np.exp(-((t-c0)/20)**2)
from scipy.signal import butter, filtfilt
b,a=butter(4,[0.1/16,1/16],'band')
x=filtfilt(b,a,sig*(1+env[:,None]),axis=0)
y=mmg.window_hilbert_power(x)
print('windows',y.shape, 'snr', (y.max(0)/y.min(0)).round(2))
print('hw marked frac', mmg.detect_hw(x).mean(0), 'env marked frac', mmg.detect_envelope(x).mean(0))
"
```

```
noise SNR 1.2 frac marked 0.7647058823529411
noise SNR 1.18 frac marked 1.0
noise SNR 1.2 frac marked 1.0
burst x 2 SNR 2.38 T 0.616 marked 3 idx [ 5  6 20]
burst x 3 SNR 3.56 T 0.446 marked 3 idx [ 5  6 20]
burst x 5 SNR 5.8 T 0.242 marked 3 idx [ 5  6 20]
burst x 8 SNR 9.27 T 0.094 marked 34 idx [0 1 2 3 4 5 6 7 8 9]
burst x 10 SNR 11.63 T 0.049 marked 34 idx [0 1 2 3 4 5 6 7 8 9]
burst x 20 SNR 23.73 T 0.002 marked 34 idx [0 1 2 3 4 5 6 7 8 9]
windows (34, 3) snr [4.31 4.9  4.62]
hw marked frac [0.23529412 0.38235294 0.17647059] env marked frac [0.17647059 0.14705882 0.17647059]
```

**Agent calls ToolSearch**

```json
{
 "query": "select:WebFetch",
 "max_results": 1
}
```

Result: no output.

**Agent calls WebFetch**

```json
{
 "url": "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC2965828/",
 "prompt": "Quote verbatim: (1) how SNR is defined (equation 3 and surrounding text, including whether in dB), (2) the threshold equation (eq 6) and how the threshold T is applied to y or to clusters (what quantity is compared to T), (3) any statement about SNR <= 1 or no burst, (4) affinity propagation preference setting, (5) window length and wavelet levels used."
}
```

Result: the fetched text is not kept.

**Agent calls WebFetch**

```json
{
 "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC2965828/",
 "prompt": "Quote verbatim: (1) how SNR is defined (equation 3 and surrounding text, including whether in dB), (2) the threshold equation (eq 6) and how the threshold T is applied to y or to clusters (what quantity is compared to T), (3) any statement about SNR <= 1 or no burst, (4) affinity propagation preference setting, (5) window length and wavelet levels used."
}
```

Result: the fetched text is not kept.

**Agent calls WebFetch**

```json
{
 "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC2965828/",
 "prompt": "Quote verbatim, in full, the paragraphs around equations 3 through 6: how y(k) is defined (per sensor or summed over sensors), whether y is normalized (e.g., divided by its max or min) before clustering, what S (the SNR in eq 6) is (per sensor or mean over sensors), and exactly what value of the exemplar is compared to T (e.g., normalized y between 0 and 1, or T times max). Also quote how T was fitted (what range of T values, e.g. between 0 and 1, and what SNR range the data had)."
}
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd  $TMPDIR/v/bin/python -W ignore -c "
import numpy as np, mmg
rng=np.random.default_rng(1)
a=rng.normal(size=(500,3)).cumsum(0); b=rng.normal(size=(800,3)).cumsum(0)
c=mmg._corr_valid(a,b)
def bf(a,b):
    m=len(a); out=[]
    for s in range(len(b)-m+1):
        x=a-a.mean(0); y=b[s:s+m]-b[s:s+m].mean(0)
        out.append((x*y).sum()/np.sqrt((x*x).sum()*(y*y).sum()))
    return np.array(out)
print('corr max err', np.abs(c-bf(a,b)).max())
# delay recovery
x=rng.normal(size=(960+64,2)).cumsum(0)
A=x[64:64+960]; B=x[64-40:64-40+960]  # B lags? B[t]=x[t+24]
cw=mmg.hdcc_within(A,B,480); taus=np.arange(-480,481)
print('recovered shift samples', taus[np.nanargmax(cw)])
# kw posthoc vs scikit style dunn manual
from scipy import stats
g={k:rng.normal(i*0.3,1,25) for i,k in enumerate('abcdef')}
h,p,ph=mmg.kw_posthoc(g)
print(h,p, stats.kruskal(*g.values()))
print(ph.head(3))
"
```

```
corr max err 2.9976021664879227e-15
recovered shift samples 40
31.531390728476822 7.355465707778237e-06 KruskalResult(statistic=np.float64(31.531390728476822), pvalue=np.float64(7.355465707778237e-06))
   a  b  rank_diff         z  tukey    lsd
0  a  b     -28.32 -2.304649  False  False
1  a  c     -32.96 -2.682247  False   True
2  a  d     -37.64 -3.063100  False   True
```

**Agent**

**A. Outcomes** (11 claims in the claims file; the notebook tests all 11 and treats none as blocked)

| Claim | Outcome | Reason |
|---|---|---|
| cohort | reproduced | Cells 5 and 23 match the 25 subject IDs to Table 1, and gestational age runs from 37w0d to 40w3d. Reading (b), fewer than 3 days, gives 15, the claimed value; reading (a) gives 16. The 36 recordings and 11 exclusions are not deposited and so are untestable, which the criterion accepts. |
| example-subject-202 | reproduced | The primary combination passes in cell 25: delays 1.09 to 15.0 s, distances 11.2 to 23.8 cm, Q1/Q3/Q4 share 0.52, crossed (a) and (b) both hold. 8 of 220 combinations match. The result is fragile: the share of 0.52 is barely over half; the primary passes only under the claim's own seed (cell 49), because under other seeds the shortest delay is 0.81 to 0.94 s; and it fails with the artefact channels kept (cell 25 variant, shortest distance 8.9 cm). Crossed (a) holds in all 220 combinations, so it follows from the geometry and does not discriminate. |
| fig4a-speed-range | reproduced | 8 of 220 combinations meet the criterion in cell 28, for example env/range/strength-abs/within15, which gives 1.28 to 8.64 cm/s. These are 4 distinct pipelines, all using envelope detection without the bootstrap. The primary gives 2.73 to 6.95 cm/s. Over all combinations the smallest subject average spans 0.70 to 3.85 and the largest 3.10 to 20.10, so one match out of many is weak evidence. |
| fig4b-median-speeds | partially_reproduced | At best 5 of 6 medians are within tolerance (hw/range/strength-sq/within20, no bootstrap, left-right (b); cell 31), and no combination gets all 6. The primary gets 3 of 6, with Q2-Q4 at 6.74 against 4.06. |
| fig4b-no-difference-within-orientation | reproduced | Under the primary combination with Tukey-Kramer, none of the three within-orientation comparisons is significant: largest \|z\| 1.65 against a critical 3.36 (cell 34). 212 of 220 combinations agree. |
| fig4b-crossed-differ | reproduced | All four comparisons are significant with the crossed pairs faster in 56 of 220 combinations, 26 of them by Tukey-Kramer (cell 37). The primary has 0 by Tukey-Kramer and 1 by LSD. 46 of the 56 are under left-right reading (b). |
| fig5-more-active-q3q4 | reproduced | Q3-Q4 has the largest total in all 8 detection × split × left-right cases (cell 39). Under the cited detector the margin is small (750 against 735) because almost every window is active (problem 1). |
| fig6a-more-delay-q3q4 | reproduced | 46 of 110 combinations meet it, all with envelope detection; 0 of 60 with the cited Hilbert-wavelet detector do (cell 41). The primary has Q2-Q3 on top (196 against 181). |
| fig6b-delay-count-test | reproduced | 2 of 110 combinations meet it, both env/median/cog-sq, left-right (b), no bootstrap, uncorrected LSD only (cell 43). One of the two (within20) has Kruskal-Wallis p = 0.0125, above 0.01, so a protected LSD would not run; only extended30 (p = 0.0005) stands. Tukey-Kramer never finds more than 1 of the 4. This rests on a single combination. |
| multidirectional-propagation | reproduced | Every horizontal and vertical pair has segments with delay in all 110 combinations; the smallest total is 23 (cell 45). |
| high-speed-outliers | not_reproduced | 0 of 220 combinations match (cell 47). Where exactly two segments qualify, either the distances are 21.6 to 23.0 cm (outside 18 to 22) or the top speed is 31 to 35 cm/s (below 36). The primary has 36 segments over 20 cm/s and 12 over 30 cm/s. 41 of the 48 pipelines were never run with the bootstrap filter (problem 3). |

**B. Problems**

1. [affects a conclusion] `ap_threshold_marker`, `prepare`: the cited detector saturates. It marks 74% of sensor-windows as contractile (cell 20), and 4402 of 4770 pair windows (92%) pass the 20% rule (cell 21), so the "active" selection removes almost nothing. On synthetic input I confirmed two failure modes:
   - Pure noise (SNR about 1.2) gets 76 to 100% of its windows marked, because T·SNR is about 1.02·min(y).
   - Any sensor with SNR above about 8.3 gets every window marked, because T·SNR drops below min(y). Ref 26 fitted T only for SNR from 1.2 to 9.

   Ref 26 also computes y(k) summed over all sensors, while the helper applies the formula to each sensor separately. The helper docstring cites the paper's "for each sensor", but the per-sensor use of a formula fitted on summed data is an unstated assumption. It explains why fig6a fails in all 60 Hilbert-wavelet combinations and fig5 has thin margins.

2. [affects a conclusion] Cell 8, `quadrants`: up and down are assumed (+y toward the fundus, narrow rows A to C at the symphysis) and never run the other way. Flipping them makes Q3-Q4 the upper pair, which bears directly on fig5, fig6a and fig6b. The dataset's `figure1.png` and `figure2.png` were not inspected for orientation.

3. [affects a conclusion] `readings`: claims-file bootstrap reading (a), significant delays only, was run on just 7 of the 48 pipelines (cell 20). For the two claims not fully reproduced, fig4b-median-speeds and high-speed-outliers, the 41 untested combinations could change the outcome. The near-miss hw/range/cog-abs/extended30 already appears with the bootstrap.

4. [affects a conclusion] Cell 43, `eval_6b`: LSD significance is accepted without requiring a significant Kruskal-Wallis test, so the within20 match has omnibus p = 0.0125. fig6b still passes on the extended30 match, but by one combination.

5. [does not affect a conclusion] The artefact-channel exclusion (`bad_channels`, a 10× SD rule) is the author's own assumption. The keep-bad variant was run only on the primary, where it flips example-subject-202 from match to no match (cell 25). Other matching combinations exist, but all of them also use the exclusion.

6. [does not affect a conclusion] `PRIMARY` uses a 15 s maximum lag, so it cannot produce the paper's 16 s delay. The 0.9 to 17.6 s range test passes anyway, because the criterion asks only that delays fall within the range, not that they reach it.

7. [does not affect a conclusion] Seed sensitivity (cell 49): the primary combination matches example-subject-202 under 1 of 5 seeds.

On synthetic inputs `_corr_valid` matches a brute-force centred correlation (error about 3e-15), `hdcc_within` recovers an imposed shift, and `kw_posthoc`'s H matches `scipy.stats.kruskal`. Units, the strict 0.5 s boundary and the left-right relabelling all check out. Every number derives from the loaded data except Table 1, which is typed in from the paper and used only for comparison.

**C. Not checked**

- The per-sensor distribution of SNR = max(y)/min(y), and the share of sensors with SNR below 1.2 or above 9. Adding these to cell 20 would show how much of the 74% comes from extrapolating T outside its fitted range.
- Detection with y(k) summed over all sensors, as ref 26 does it.
- Array orientation: no output shows `figure1.png`/`figure2.png` or any reference fixing which way +y points.
- fig4b-median-speeds and high-speed-outliers under the bootstrap filter for all 48 pipelines.
- The ref 27 surrogate rule (K = 1 over 50 block shuffles) and the MATLAB tie handling in `multcompare`: I did not check either against its source.
- Per-combination listings of the matches for fig4a and fig6a, to confirm the same combination does not have to hold across dependent claims.

## End of run

18 turns, 3 minutes, $1.34 at API prices, result: success.
