# anjum-2024 · verifier-2 · run 52625743018

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -laR . | grep -v null | head -60; cat round-1-report.md
```

```
.:
total 552
drwxr-xr-x 6 runner runner    4096 Dec 29 23:41 .
drwxr-xr-x 8 runner runner    4096 Dec 29 23:41 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 29 22:15 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 29 22:15 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec 29 23:41 .claude
-rw-r--r-- 1 runner runner       0 Dec 29 23:41 .env
-rw-r--r-- 1 runner runner       0 Dec 29 23:41 .env.development
-rw-r--r-- 1 runner runner       0 Dec 29 23:41 .env.development.local
-rw-r--r-- 1 runner runner       0 Dec 29 23:41 .env.local
-rw-r--r-- 1 runner runner       0 Dec 29 23:41 .env.production
-rw-r--r-- 1 runner runner       0 Dec 29 23:41 .env.production.local
-rw-r--r-- 1 runner runner       0 Dec 29 23:41 .env.test
-rw-r--r-- 1 runner runner       0 Dec 29 23:41 .env.test.local
drwx------ 2 runner runner    4096 Dec 29 23:41 .git
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 29 22:15 .gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 29 22:15 .github
-rw-r--r-- 1 runner runner       0 Dec 29 23:41 .gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 29 22:15 .idea
[... 139 more lines not kept]
```

**Agent calls Bash**

```bash
ls; cat README* 2>/dev/null; cat *.y*ml *.json 2>/dev/null | head -c 60000
```

```
<persisted-output>
Output too large (63.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/c4232773-14f5-4988-8a22-086973cec573/tool-results/b1e1grf3c.txt

Preview (first 2KB):
README.md
anjum-2024-01.yaml
anjum-2024.yaml
bunfig.toml
filter_checks.ipynb
leapd.py
node_modules
package-lock.json
package.json
paper
pnpm-lock.yaml
reproduce_anjum_2024.ipynb
round-1-report.md
scripts
yarn.lock
# Anjum et al. (2024) from OpenNeuro ds004584
[... 35 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "README.md"
}
```

```
1	# Anjum et al. (2024) from OpenNeuro ds004584
2	
3	Tests the findings of [Anjum et al. (2024)](https://doi.org/10.1038/s41531-023-00602-0) on
4	[OPENNEURO:ds004584](https://openneuro.org/datasets/ds004584/versions/1.0.0) (snapshot 1.0.0), which holds
5	eyes-open resting EEG of 100 participants with Parkinson's disease and 49 controls, with MoCA and UPDRS scores.
6	
7	| Claim | Outcome |
8	|---|---|
9	| methods-impairment-counts | Reproduced |
10	| table1-moca-lower-in-pd | Reproduced |
11	| table1-nih-lower-in-pd | Blocked: data missing |
12	| fig2a-beta-power | Partially reproduced (rests on an assumption) |
13	| fig2a-alpha-power | Reproduced |
14	| fig2a-gamma-power | Reproduced |
15	| fig2a-delta-power | Reproduced |
16	| fig2a-theta-power | Not reproduced (rests on an assumption) |
17	| fig2b-alpha-theta-ratio | Reproduced |
18	| fig2c-single-electrode-leapd | Partially reproduced |
19	| fig2d-frequency-ranges | Partially reproduced (rests on an assumption, depends on the seed) |
20	| fig2e-spectral-differences | Reproduced |
[... 57 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "anjum-2024-01.yaml",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: anjum-2024-01
3	datasets:
4	- archive: openneuro
5	  id: ds004584
6	  version: 1.0.0
7	  doi: 10.18112/openneuro.ds004584.v1.0.0
8	  relation: primary
9	paper: doi:10.1038/s41531-023-00602-0
10	date: '2026-12-29'
11	entry: anjum-2024
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 846 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "anjum-2024.yaml",
 "allow_large": true
}
```

```
1	# Claims for Anjum et al. (2024), "Resting-state EEG
2	# measures cognitive impairment in Parkinson's disease", npj Parkinson's Disease,
3	# doi:10.1038/s41531-023-00602-0, tested on OpenNeuro ds004584.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
5	# protocol as stated in docs/protocol.md (version pilot-20, Reader).
6	#
7	# Text read. The version of record as served by PubMed Central (PMC10764756, open access JATS), main
8	# text, Methods, legends and tables, in paper/10.1038-s41531-023-00602-0.txt; and the supplement
9	# (Supplementary Tables 1 and 2, Supplementary Figures 1 to 3, legend and one frame of Supplementary
10	# Video 1) in the PDF beside it. No PDF of the main text was supplied, so the images of Figures 2 and
11	# 3 were read from PMC's open access bucket (pmc-oa-opendata, PMC10764756.1). The Reporting Summary was
12	# read there by the checker; it repeats the Methods and adds that no data were excluded. The video
13	# itself was not read; no claim rests on it. The reference list is empty in the text.
14	#
15	# Code. The paper's Code availability names https://github.com/MDFahimAnjum and
16	# http://narayanan.lab.uiowa.edu. On 2026-12-29 neither gave the code of this paper. None of the
17	# GitHub account's repositories holds LEAPD code, and the lab site's link for this paper
18	# (bit.ly/CogPDEEG, a Dropbox zip) says the file was deleted. The same lab page links the code of the
19	# group's 2020 LEAPD paper ("Linear predictive coding distinguishes spectral EEG features of
20	# Parkinson's disease"; bit.ly/2QD3N7j, "Data and Code.zip", folder "sharable code", MATLAB files dated
[... 1270 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/d.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
code=sys.argv[2]=='1'
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    print(f"=== [{i}] {c['cell_type']}")
    if c['cell_type']=='markdown' or code: print(s)
    for o in c.get('outputs',[]):
        if 'text' in o: print('OUT>',''.join(o['text']))
        elif 'data' in o: print('OUT>',''.join(o['data'].get('text/plain','')) , list(o['data']))
        else: print('ERR',o)
E
python3 -I $TMPDIR/d.py reproduce_anjum_2024.ipynb 1 > $TMPDIR/main.txt; python3 -I $TMPDIR/d.py filter_checks.ipynb 1 > $TMPDIR/fc.txt; wc $TMPDIR/*.txt; echo $TMPDIR; ls paper
```

```
167   2468  18058 /tmp/claude-1001/fc.txt
  1561  17297 131088 /tmp/claude-1001/main.txt
  1728  19765 149146 total
/tmp/claude-1001
10.1038-s41531-023-00602-0.supp-41531_2023_602_MOESM1_ESM.pdf
10.1038-s41531-023-00602-0.txt
```

**Agent calls Bash**

```bash
head -c 28000 $TMPDIR/main.txt
```

```
=== [0] markdown
# Reproducing Anjum et al. (2024) from OpenNeuro ds004584

**Paper.** Anjum MF and colleagues (2024). Resting-state EEG measures cognitive impairment in Parkinson's disease. *npj Parkinson's Disease*. [doi:10.1038/s41531-023-00602-0](https://doi.org/10.1038/s41531-023-00602-0). The claims file was written from the version of record (PubMed Central, PMC10764756) with its supplement.

**Dataset.** [OPENNEURO:ds004584](https://openneuro.org/datasets/ds004584/versions/1.0.0), "Rest eyes open", snapshot 1.0.0, doi:10.18112/openneuro.ds004584.v1.0.0. The paper names the dataset without a version. Snapshot 1.0.0 is the only published one, so it is pinned. Files are read into memory at the addresses the archive gives for that snapshot; the cell after the loading cell prints their identifiers.

**What the dataset holds.** Resting EEG with eyes open of 149 participants (100 with Parkinson's disease, PD, and 49 controls), with age, sex, MoCA and UPDRS. It lacks the NIH-Toolbox scores, disease duration, levodopa dose and depression scores, and the 32 out-of-sample participants.

**Method.** The letters (E, S, R, L, H, G, V, D, Q, X) are those of the header of the claims file, which gives the source of each choice. Where the paper is silent, the claims file follows the code of the group's 2020 LEAPD paper; its code files were read for the details named in `leapd.py`, and none of its data. Where a detail has several readings, all are shown and the one the claims file marks as best supported decides (S-a, H-a, V-a).

**A second notebook.** `filter_checks.ipynb` repeats the search on the paper's eight electrodes with a filter of lower order, narrower bands and Yule-Walker LPC. It decides no outcome.

**Random numbers.** Every generator is seeded from its claim, and each result that draws random numbers is shown for the claim's seed and four more. For claims on the combined index the five seeds also change the split of the parameter search.

| Claim | Status |
|---|
[... 363 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 $TMPDIR/main.txt | head -c 28000
```

```
in controls, rank-sum p = 0.00023.
=== [24] markdown
## Spectral power (Figure 2a and 2b)

Band power is computed at the 60 electrodes. S-a is power of the energy-normalized series, the reading the claims file marks as best
supported; S-b divides each spectrum by its total area first. A variant removes each electrode's mean before the energy
normalization, since an offset enters the total energy.
=== [25] code
BN = list(L.CANON)
POW = {"S-a": L.band_power(FREQ, PSD), "S-b": L.band_power(FREQ, PSD, True), "S-a, mean removed": L.band_power(FREQ, PSD_DM), "S-b, mean removed": L.band_power(FREQ, PSD_DM, True)}
def rho_map(X, m=slice(None)): return np.array([L.partial_spearman(X[m][:, c], MOCA[m], [AGE[m]]) for c in range(len(CH))])
MAPS = {(r, b): rho_map(POW[r][..., j]) for r in POW for j, b in enumerate(BN)}
def spectral(band, el, target, tol, pmax, sign):
    rows = []
    for r in POW:
        M = MAPS[r, band]; rho, p = M[CI[el]]; top = np.argmax(sign * M[:, 0])
        o = "reproduced" if within(rho, target, tol) and p < pmax else "partially_reproduced" if sign * rho > 0 and p < .05 else "not_reproduced"
        j = BN.index(band); g = {n: L.partial_spearman(POW[r][m][:, CI[el], j], MOCA[m], [AGE[m]])[0] for n, m in GROUPS.items() if n != "all"}
        rows.append(dict(reading=r, rho=rho, p=p, paper=target, outcome=o, highest=CH[top], rho_highest=M[top, 0], electrodes_p05=int(((M[:, 1] < .05) & (sign * M[:, 0] > 0)).sum()), rho_PD=g["PD"], rho_control=g["control"]))
    verdicts(rows)
[... 321 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +56001 $TMPDIR/main.txt | head -c 28000
```

```
s without a mode in the band are left out.
=== [56] markdown
### fig2f-beta-amplitude

> The amplitude of the beta (13 to 25 Hz) oscillation captured by LPC at P8 rises with MoCA score (slope 10.64).
=== [57] code
PKB, POB = modes(13, 25); rows = []
for name, x in (("(a) peak height, unit noise", PKB[:, 1]), ("(a) peak height, fitted noise", PKB[:, 1] * VARN), ("(a) root of the height, unit noise", np.sqrt(PKB[:, 1])), ("(a) root of the height, fitted noise", np.sqrt(PKB[:, 1] * VARN)),
                ("(b) residue, unit noise", POB[:, 1]), ("(b) residue, fitted noise", POB[:, 1] * np.sqrt(VARN))):
    for g, m in GROUPS.items():
        d = slope(x, m); rho = L.partial_spearman(x[m][np.isfinite(x[m])], MOCA[m][np.isfinite(x[m])], [AGE[m][np.isfinite(x[m])]]) if d["n"] > 10 else (np.nan, np.nan)
        rows.append(dict(reading=name, group=g, **d, slope_per_sd=d["slope"] * np.nanstd(x[m]), age_adjusted_rho=rho[0], outcome="" if g != "all" else "reproduced" if d["slope"] > 0 and d["p"] < .05 else "not_reproduced"))
verdicts(rows)
OUT>                              reading   group   n  left_out     slope         p       r     x_min     x_max  slope_per_sd  age_adjusted_rho    outcome
         (a) peak height, unit noise     all 149         0  7.73e-12  0.002529  0.2457 9.292e+10 8.307e+11        0.8896            0.2332 reproduced
         (a) peak height, unit noise      PD 100         0  9.13e-12   0.02278  0.2276 9.292e+10 7.728e+11        0.9112            0.1487           
         (a) peak height, unit noise control  49         0 2.515e-12    0.2054  0.1841 1.015e+11 8.307e+11        0.3397            0.2205           
       (a) peak height, fitted noise     all 149         0    0.2358   0.01612  0.1969   0.01604     17.85        0.7128            0.2296 reproduced
       (a) peak height, fitted noise      PD 100         0    0.3279   0.04951   0.197   0.01604     11.83        0.7887            0.1977           
       (a) peak height, fitted noise control  49 
[... 301 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +84001 $TMPDIR/main.txt | head -c 26000
```

**Agent calls Bash**

```bash
tail -c +110001 $TMPDIR/main.txt
```

```
0.3021 partially_reproduced
    0 H-b V-b  0.331  0.3837       True  0.3007       0.3021   0.3523        0.3021 partially_reproduced
    1 H-a V-a  0.319  0.3942       True  0.2897       0.3501   0.3614        0.3662 partially_reproduced
    1 H-a V-b 0.3193  0.3946       True  0.2897       0.3501   0.3614        0.3662 partially_reproduced
    1 H-b V-a 0.3282  0.3815       True   0.302       0.3514   0.3427        0.3618 partially_reproduced
    1 H-b V-b 0.3285   0.382       True   0.302       0.3514   0.3427        0.3618 partially_reproduced
    2 H-a V-a 0.3769  0.4353       True  0.3401       0.3846   0.3995        0.3872 partially_reproduced
    2 H-a V-b 0.3772  0.4358       True  0.3401       0.3846   0.3995        0.3872 partially_reproduced
    2 H-b V-a 0.3354  0.3692       True  0.3272       0.1762   0.3708        0.1772 partially_reproduced
    2 H-b V-b 0.3356  0.3696       True  0.3272       0.1762   0.3708        0.1772 partially_reproduced
    3 H-a V-a   0.37  0.4151       True  0.3596       0.2443   0.4137        0.2453           reproduced
    3 H-a V-b 0.3703  0.4156       True  0.3596       0.2443   0.4137        0.2453           reproduced
    3 H-b V-a 0.3406  0.3913       True  0.3586       0.2681    0.409        0.2761 partially_reproduced
    3 H-b V-b 0.3409  0.3917       True  0.3586       0.2681    0.409        0.2761 partially_reproduced
    4 H-a V-a 0.3298  0.4248       True  0.3419       0.3163    0.462        0.3169 partially_reproduced
    4 H-a V-b 0.3304  0.4259       True  0.3419       0.3163    0.462        0.3169 partially_reproduced
    4 H-b V-a 0.3678  0.4241       True  0.3298       0.4155   0.3787        0.4155 partially_reproduced
    4 H-b V-b  0.368  0.4245       True  0.3298       0.4155   0.3787        0.4155 partially_reproduced

OUT> <Figure size 500x360 with 1 Axes> ['image/png', 'text/plain']
[... 267 more lines not kept]
```

```
within 0.8157 72.4  84.8    60   2.797       not_reproduced
    2 H-a (a) after LOOCV on all 0.8652 80.9  88.8    73   1.524 partially_reproduced
    2 H-a       (b) LOOCV within 0.8574 77.4    88  66.8   2.836 partially_reproduced
    2 H-b (a) after LOOCV on all  0.835 75.7  82.8  68.6   1.567 partially_reproduced
    2 H-b       (b) LOOCV within 0.8266 73.9  80.2  67.6   2.998 partially_reproduced
    3 H-a (a) after LOOCV on all 0.8543 78.1  88.2    68   2.183 partially_reproduced
    3 H-a       (b) LOOCV within 0.8455 75.7  86.4    65   3.234 partially_reproduced
    3 H-b (a) after LOOCV on all 0.8592 76.2  89.4    63   1.751 partially_reproduced
    3 H-b       (b) LOOCV within 0.8523   75    89    61   2.211 partially_reproduced
    4 H-a (a) after LOOCV on all 0.8739 79.8  95.8  63.8   3.048 partially_reproduced
    4 H-a       (b) LOOCV within 0.8387 72.8  90.8  54.8   2.936 partially_reproduced
    4 H-b (a) after LOOCV on all 0.8609 76.6  84.8  68.4   2.319 partially_reproduced
    4 H-b       (b) LOOCV within 0.8533 74.3  86.2  62.4   3.433 partially_reproduced

=== [99] markdown
**Result: partially reproduced.** With balanced groups AUC (0.829) and accuracy (77.3%) are within tolerance
and close to those of all participants, and specificity (69.8%) is below it. Both readings and all seeds with
H-a agree. The parameters are still those chosen on all participants.
=== [100] markdown
## Robustness (Figure 3e)
[... 215 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/fc.txt
```

```
=== [0] markdown
# Anjum et al. (2024): does the LEAPD search depend on the filter, the narrowest band and the LPC estimator?

A check beside `reproduce_anjum_2024.ipynb`, added after the first verification round. It decides no outcome.

**Paper and dataset.** [doi:10.1038/s41531-023-00602-0](https://doi.org/10.1038/s41531-023-00602-0), tested on [OPENNEURO:ds004584](https://openneuro.org/datasets/ds004584/versions/1.0.0), snapshot 1.0.0. The claims file was written from the version of record.

**What is open.** The paper says "6th order" Butterworth and gives neither the narrowest band nor the LPC estimator. The main notebook follows the group's 2020 code: `butter(6, band)`, which has 12 poles, bands wider than 4 Hz, and Burg's method. Here the search is repeated with `butter(3, band)`, which has 6 poles, with bands down to 2 Hz wide, and with the Yule-Walker estimator.

**Limits.** To keep the run short, only the eight electrodes named in the paper are encoded. fig2c-single-electrode-leapd can be judged in part (how many named electrodes reach 0.369, not their rank) and fig2d-frequency-ranges in full. The combined index is that of the paper's eight electrodes, not of the best eight found here.
=== [1] code
import time, zlib
import leapd as L
import numpy as np, pandas as pd
from scipy import signal
pd.set_option("display.width", 190); pd.set_option("display.max_columns", 30)
CLOCK = time.time()
FILES = L.list_files(); P = L.participants(FILES)
INFO, CH, RAW = L.load_all(FILES, P.participant_id)
NAMED = ["P8", "PO7", "CP1", "CP2", "P6", "O2", "P4", "F4"]
[... 147 more lines not kept]
```

**Agent calls Bash**

```bash
cat leapd.py
```

```
"""Loading OpenNeuro ds004584 (snapshot 1.0.0) and the measures of Anjum et al. (2024).

Where each choice comes from. The letters are those of the header of claims/anjum-2024.yaml. "The
2020 code" is the MATLAB code of the group's 2020 LEAPD paper (bit.ly/2QD3N7j, folder "sharable
code"), used where this paper is silent, as the claims file says.

- 60 electrodes, energy normalization, FFT line-noise removal: E. The replacement of the bins of 57 to
  63, 177 to 183 and 197 to 203 Hz by their neighbours follows lpf_smooth_x4.m.
- Welch spectrum (600-sample Hamming window, 300 overlap, 600-point FFT, no detrending, as MATLAB's
  pwelch) and trapezoidal band power: S.
- Butterworth bandpass, butter(6, band) as second-order sections run forward and backward, and Burg's LPC: L.
  create_filter.m has "Order=6; ... [z,p,k] = butter(Order,Ws); [sos,g] = zp2sos(z,p,k);" and
  FilterDataNewGeneralized.m "M1=filtfilt(sos,g,double(M1));", so the code uses sections, not the transfer
  function, and a filter of 12 poles applied twice. The paper says "6th order"; butter(3, band), which has
  6 poles, is run in filter_checks.ipynb.
- Class subspaces, distances and index: L, equations 2 to 6 of the paper, read as the text has them.
- Folds are stratified by class: V. How participants are dealt to folds is a standard choice.
- Spearman partial correlation given age, two-sided p from t with N - 3 degrees of freedom: R.

Rounding. LPC of order 7 to 10 in a narrow band is close to rounding precision, so for some combinations of
[... 674 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/c.py <<'E'
import json,re,collections
for fn in("reproduce_anjum_2024.ipynb","filter_checks.ipynb"):
    nb=json.load(open(fn)); print(fn, nb['metadata'].keys())
    for i,c in enumerate(nb['cells']):
        m={k:v for k,v in c['metadata'].items() if k not in('execution',)}
        if c['cell_type']=='code': print(i,c.get('id'),m,c.get('execution_count'),[o.get('metadata') for o in c['outputs'] if o.get('metadata')], 'ERR' if any(o['output_type']=='error' for o in c['outputs']) else '')
try:
    import yaml
except ImportError: yaml=None
t=open('anjum-2024-01.yaml').read()
oc=t.split('findings:\n')[0]
print(collections.Counter(re.findall(r'^  outcome: (\w+)',oc,re.M)), len(re.findall(r'^- claim:',oc,re.M)), len(re.findall(r'^- id:',open('anjum-2024.yaml').read(),re.M)))
print('severity',re.findall(r'severity: \w+',t),'versions' in t,'fixed_in' in t)
A=re.findall(r'^- claim: (\S+)\n  outcome: (\w+)((?:\n  .*)*)',oc,re.M)
d={a:(o,'assumed: true' in r,'seed_sensitive: true' in r) for a,o,r in A}
s=open('README.md').read()
nbt=''.join(json.load(open('reproduce_anjum_2024.ipynb'))['cells'][111]['source'])
def tab(s): return dict(re.findall(r'^\| ([\w-]+) \| ((?:Rep|Part|Not|Block).*?) \|',s,re.M))
print(tab(s)==tab(nbt),len(tab(s)))
for k,v in d.items(): print(k,v,'|',tab(s).get(k))
E
python3 -I $TMPDIR/c.py
grep -n -i -E "cost function|numerator|high values|equation|energy|6th order|out-of-sample|Data avail|openneuro" paper/*.txt | cut -c1-900 | head -40
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
for d in ds008875 ds007020 ds008768; do echo "== $d"; curl -s -m 60 https://openneuro.org/crn/graphql -H 'content-type: application/json' -d "{\"query\":\"{ dataset(id: \\\"$d\\\") { latestSnapshot { tag description { Name } readme files { filename size urls } } } }\"}" | head -c 3500; echo; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -s -m 60 "https://s3.amazonaws.com/openneuro.org/ds008875/participants.tsv?versionId=oIbmlguSq3lfEYEuc0VXD.7D9mGogRoi" | head -4; curl -s -m 60 "https://s3.amazonaws.com/openneuro.org/ds008875/participants.json?versionId=.Vb7mMMmYsaYwpcf14k2XJ6akaBnwNSJ"
grep -n -o -i -E ".{300}(cost function|exhaustive|overfitting).{300}" paper/*.txt | cut -c1-900
```

Result: the fetched text is not kept.

**Agent**

# Verifier report, round 2: anjum-2024-01

I read both executed notebooks, `leapd.py`, the claims file, the attempt record, the README and the paper text. I did not re-run anything or download EEG. I also queried OpenNeuro metadata for the datasets named in the blocked notes.

## 1. Outcomes

**I agree with all 38 outcomes.** Counted from the attempt record, 17 are reproduced, 9 partially reproduced, 3 not reproduced and 9 blocked. The Summary table, the README table and the record agree on every outcome and flag.

**Assumptions.** Four outcomes carry `assumed: true`. Each assumption is stated.

| Outcome | Assumption | Reasonable? |
|---|---|---|
| fig2a-beta-power, fig2a-theta-power | S-a | Acceptable only because it was fixed beforehand. The outputs favour S-b (cells 27, 30, 33, 36, 39, 89), and the entry says so. |
| fig2d-frequency-ranges, table2-moca-pd-and-controls | H-a | Defensible but debatable. The Methods twice word the maximized quantity as "Spearman's rho correlation" without age. The Summary now gives both arguments. |

- No other outcome needs the flag. Where S or H readings apply elsewhere, they agree at the deciding seed.
- The five `seed_sensitive` flags outside fig2d and table2-moca-pd-and-controls, and those two, match the H-a rows of cells 48, 66, 74, 77, 92 and 101. That makes six flags in all: fig2d, moca-pd-and-controls, regression-fit, quadratic-better, detection-pd-and-controls and number-of-electrodes.

**Blocked claims.** All nine are justified.
- ds008875 has only `participant_id` and `group` in participants.tsv.
- ds007020 says it holds no clinical data beyond mortality.
- ds008768 refuses access.
- I did not check the deleted lab link.

**Claims file.** I found no misreading of the paper that changes an outcome. The S-a and H-a labels remain debatable.

## 2. Sentences against outputs

The numbers in the "**Result:" conclusions, the Summary, the README and the notes match the printed outputs, except for the points below. None changes an outcome.

**Overstated or not supported**

1. **filter_checks cell 9:** "the size of the correlations does not depend on these choices". The main notebook's Summary (cell 111) repeats it: "The size of the correlations stays".
   - filter_checks cells 7 and 8 contradict this for Yule-Walker. Its LOOCV rho under H-a is 0.554 to 0.601, against 0.621 to 0.707 with the main setting. The ranges do not overlap.
   - The first-seed value, 0.597, is below the LOOCV tolerance of table2-leapd-moca (0.63).
   - The record prints 0.597 without saying it misses the tolerance. The claims file calls Yule-Walker "the usual meaning of LPC", so this should be said.
   - The sentence holds for `butter(3)` and for the narrower bands.

2. **filter_checks cell 9:** "fig2d-frequency-ranges would therefore not be reproduced with `butter(3)`".
   - This holds for H-a. Under H-b at the first seed, `butter(3)` over 4 Hz puts 7 electrodes on their side, which is partially reproduced (cell 7).
   - The record's note states the H-a limit correctly.

3. **README:** "no sign of a recording deposited twice, in whole or in part".
   - Cell 5 tests one planted 30 s copy in one pair (0.173, against an observed maximum of 0.13). Shorter copies could be missed.
   - Cell 6 states the 30 s limit. The README should too.

4. **Cell 17:** the statement that two runs of the first-round code gave different numbers at the second seed is not shown in any output. The text admits "not run here". The record's "two full runs of the revised entry agree in every result" is also not shown.

5. **Record, fig2e note:** "Means of linear values and either scale of the LPC spectrum give the same".
   - The outcome is the same. The peaks are not: 8.35 to 8.40 and 10.00 to 10.15 Hz with linear means, against 9.55 and 10.75 Hz (cell 51).

6. **Record, fig2a-delta note:** it gives 0.221 for S-b with the mean removed, but not that this variant is only partially reproduced (cell 36).

7. **Cell 64 and the record:** "more than the 0.33 of the true scores in every one of 60 shuffles" is correct (cell 63).
   - Shuffling also removes beta power's real correlation, which widens the null difference, so p = 1.00 is not a fair test of the difference.
   - The conclusion still stands, because the LEAPD rho itself is no better than its null.

**My round-1 reasons.** They are in my words and faithful, but shortened. Three omissions are worth restoring:
- **Problem 1:** the nested accuracy of 53.7% was "below the 57% from calling everyone normal".
- **Problem 2:** the claims file takes its Welch settings from `display_psdB.m` but not the normalization that function calls.
- **Shuffled claims:** "it cannot detect this" no longer has anything for "this" to refer to. It meant overfitting from the parameter search.

The cell numbers in those reasons (15, 17, 49) refer to the first notebook. The same cells are now 19, 22 and 69.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Search-matched null | **Resolved.** 60 full searches give p = 0.61 for rho and 0.49 for AUC. Three nested splits give rho 0.20 to 0.23 (cells 45, 60, 86). The conclusions, Summary and README say the result is not evidence that the index measures cognition. |
| 2. S-a against S-b | **Resolved.** The outcomes are kept, and the text says the paper probably used S-b. |
| 3. Seed dependence | **Resolved.** It is flagged and counted. |
| 4. H-a debatable | **Resolved** by disclosure. |
| 5. The 0.671 correlation | **Resolved.** It is line noise between sub-121 and sub-133: -0.03 at 1 to 45 Hz and -0.78 at 55 to 65 Hz (cell 5). |
| 6. Filter form and order | **Resolved for the eight named electrodes.** The 2020 code lines are quoted, and 53 of 406 bands are unstable as a transfer function. |
| 7. Averaged and pooled p-values | **Resolved.** They are no longer printed. |
| 8. sub-087 | **Resolved.** LOOCV rho is 0.638 without it, and the spectral values move by at most 0.004 (cell 16). |

**What remains that bears on a conclusion**

- **Estimator.** With Yule-Walker, the combined correlation on the paper's electrodes falls below tolerance (section 2, item 1). It was not run on all 60 electrodes, so the effect on table2-leapd-moca is unknown.
- **Filter order.** `butter(3)` was not run on all 60 electrodes. It lifts all eight named electrodes above 0.369, so fig2c-single-electrode-leapd could change. The record says this.
- **Rounding.** The last-digit test covers one perturbation at the first seed. The first-round discrepancy was at the second seed. There, table2-detection-all passes on accuracy by only 0.1 point (72.50 against a bound of 72.40, cell 86). "All seeds agree" is therefore fragile at that seed. The deciding seed is not affected.
- **Evidence for a weaker real relation.** The single-electrode p of 0.016 is the smallest that 60 shuffles can give. The nested p-values (0.004 to 0.013) come from a standard t formula, not a shuffled null, and the three splits reuse the same participants. "Do point to a real relation" is fair as a hint, not as a test.
- **Unavailable from the archive.** The authors' code, the 32 out-of-sample participants and the NIH-Toolbox scores. The values read by eye from Figures 2 and 3 are still unchecked by me.

## 4. Critical findings

**No finding is rated `critical`.** The six findings about the data are two `major` and four `minor`. The four about the paper have no severity. None gives `versions` or `fixed_in`.

I would not raise any to `critical`. The outputs show no duplicated recording within the 30 s limit, and no mislabelled one. File names match participants.tsv, and the group demographics and recording lengths match Table 1 (cell 4). The sub-087 amplitude is evident from the values, so `minor` is right.

Two small points on the minor findings that name `finding-channel-metadata` (cell 9):
- That cell reads the ground and the electrode coordinates from sub-001 only, while the finding speaks of "the JSON files" in general.
- The microvolt-sized amplitudes and the 2.0 to 5.7 minute durations are shown in cell 4, not in cell 9.

## End of run

17 turns, 2 minutes, $1.80 at API prices, result: success.
