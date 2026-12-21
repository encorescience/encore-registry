# nardo-2022 · verifier-2 · run 50748778388

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls -la; ls paper docs 2>/dev/null; cat round-1-report.md
```

```
total 668
drwxr-xr-x 6 runner runner    4096 Dec 21 07:28 .
drwxr-xr-x 8 runner runner    4096 Dec 21 07:28 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 21 07:02 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 21 07:02 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec 21 07:28 .claude
-rw-r--r-- 1 runner runner       0 Dec 21 07:28 .env
-rw-r--r-- 1 runner runner       0 Dec 21 07:28 .env.development
-rw-r--r-- 1 runner runner       0 Dec 21 07:28 .env.development.local
-rw-r--r-- 1 runner runner       0 Dec 21 07:28 .env.local
-rw-r--r-- 1 runner runner       0 Dec 21 07:28 .env.production
-rw-r--r-- 1 runner runner       0 Dec 21 07:28 .env.production.local
-rw-r--r-- 1 runner runner       0 Dec 21 07:28 .env.test
-rw-r--r-- 1 runner runner       0 Dec 21 07:28 .env.test.local
drwx------ 2 runner runner    4096 Dec 21 07:28 .git
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 21 07:02 .gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 21 07:02 .github
-rw-r--r-- 1 runner runner       0 Dec 21 07:28 .gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 21 07:02 .idea
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 21 07:02 .mcp.json
[... 79 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat README.md; cat nardo-2022-01.yaml
```

```
<persisted-output>
Output too large (42.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/1cf57128-9620-422e-81be-edc1e760af5a/tool-results/bnkunw24p.txt

Preview (first 2KB):
# Di Nardo, Morbidoni, Fioretti & Strazza (2022) from PhysioNet semg

Tests the findings of [Di Nardo et al. (2022)](https://doi.org/10.3390/s22134886) on
[PhysioNet semg 1.0.1](https://physionet.org/content/semg/1.0.1/), the walking sEMG and footswitch
recordings the paper used, and repeats the paper's simulation study on signals generated as its Methods
describe.

| Claim | Outcome |
|---|---|
| Simulation: every co-contraction detected, no false ones | Not reproduced |
| Simulation: larger error at 5 dB than at 10, 15 and 20 dB | Reproduced |
| Simulation: error falls as SNR rises | Reproduced |
| Simulation: no change in error above 5 dB | Not reproduced |
| Simulation: mean and median time delay within 5 ms | Partially reproduced |
| Simulation: Table 1 time delays | Not reproduced |
| Denoising raises the SNR of every signal | Reproduced |
[... 20 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/1cf57128-9620-422e-81be-edc1e760af5a/tool-results/bnkunw24p.txt"
}
```

```
1	# Di Nardo, Morbidoni, Fioretti & Strazza (2022) from PhysioNet semg
2	
3	Tests the findings of [Di Nardo et al. (2022)](https://doi.org/10.3390/s22134886) on
4	[PhysioNet semg 1.0.1](https://physionet.org/content/semg/1.0.1/), the walking sEMG and footswitch
5	recordings the paper used, and repeats the paper's simulation study on signals generated as its Methods
6	describe.
7	
8	| Claim | Outcome |
9	|---|---|
10	| Simulation: every co-contraction detected, no false ones | Not reproduced |
11	| Simulation: larger error at 5 dB than at 10, 15 and 20 dB | Reproduced |
12	| Simulation: error falls as SNR rises | Reproduced |
13	| Simulation: no change in error above 5 dB | Not reproduced |
14	| Simulation: mean and median time delay within 5 ms | Partially reproduced |
15	| Simulation: Table 1 time delays | Not reproduced |
16	| Denoising raises the SNR of every signal | Reproduced |
17	| Table 2 SNR summary | Not reproduced |
18	| Table 2 SNR per subject | Not reproduced |
19	| 16,315 strides, at least 100 co-contractions per subject | Not reproduced |
20	| CWT and DT find the same number of co-contractions | Not reproduced |
[... 619 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'EOF' > $TMPDIR/nb.txt
import json
nb=json.load(open('reproduce_nardo_2022.ipynb'))
for i,c in enumerate(nb['cells']):
    src=''.join(c['source'])
    print(f"=== CELL {i} [{c['cell_type']}] id={c.get('id')} tags={c.get('metadata',{}).get('tags')}")
    if c['cell_type']=='markdown': print(src)
    else:
        print(src[:600] + ('...' if len(src)>600 else ''))
        for o in c.get('outputs',[]):
            if o['output_type']=='stream': print('--OUT:', ''.join(o['text']))
            elif 'data' in o:
                d=o['data']
                if 'text/plain' in d: print('--OUT:', ''.join(d['text/plain'])[:6000])
                elif 'image/png' in d: print('--IMG')
            elif o['output_type']=='error': print('--ERR', o['ename'], o['evalue'])
EOF
wc -l $TMPDIR/nb.txt; grep -n "=== CELL" $TMPDIR/nb.txt | head -100
```

```
1976 /tmp/claude-1001/nb.txt
1:=== CELL 0 [markdown] id=490310da tags=None
53:=== CELL 1 [code] id=5b5e3253 tags=None
73:=== CELL 2 [markdown] id=1c039b59 tags=None
79:=== CELL 3 [code] id=5fab6412 tags=['sanity', 'finding-records-s01']
172:=== CELL 4 [markdown] id=93dd2e8c tags=None
177:=== CELL 5 [code] id=8ee89c6c tags=['sanity']
191:=== CELL 6 [code] id=a770aeba tags=['finding-duplicate-s13-s28']
208:=== CELL 7 [markdown] id=aff75968 tags=None
213:=== CELL 8 [code] id=6b0dd44e tags=['finding-s21-labels']
230:=== CELL 9 [markdown] id=87fe4ee3 tags=None
238:=== CELL 10 [code] id=f640ecd4 tags=['finding-units']
262:=== CELL 11 [code] id=6f3862d3 tags=['finding-s1-header-1.0.0']
290:=== CELL 12 [markdown] id=66751969 tags=None
294:=== CELL 13 [code] id=9ed9259b tags=['sanity']
309:=== CELL 14 [markdown] id=9aa924a4 tags=None
314:=== CELL 15 [markdown] id=3940f59a tags=None
322:=== CELL 16 [code] id=1c42f062 tags=['sanity']
353:=== CELL 17 [code] id=1c6caf75 tags=['sanity']
377:=== CELL 18 [markdown] id=5b133429 tags=None
[... 58 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "limit": 530
}
```

```
1	=== CELL 0 [markdown] id=490310da tags=None
2	# Reproducing Di Nardo et al. (2022) from PhysioNet semg
3	
4	**Paper.** Di Nardo F, Morbidoni C, Fioretti S, Strazza A (2022). Muscle co-contraction detection in the
5	time-frequency domain. *Sensors* 22(13), 4886. [doi:10.3390/s22134886](https://doi.org/10.3390/s22134886).
6	The claims file was written from the version of record (open access, PMC9269699), with no supplement; the
7	paper links no code.
8	
9	**Dataset.** [PHYSIONET:semg](https://physionet.org/content/semg/1.0.1/), "Surface electromyographic signals
10	collected during long-lasting ground walking of young able-bodied subjects", version 1.0.1, DOI
11	10.13026/grdj-qx06, read anonymously with `wfdb` (`pn_dir="semg/1.0.1"`) from PhysioNet's public bucket
12	`https://physionet-open.s3.amazonaws.com/semg/1.0.1/`, where `https://physionet.org/files/semg/1.0.1/`
13	redirects (physionet.org did not answer from the runner during the revision). The paper cites version 1.0.0 (accessed 30 May 2022). Version 1.0.1 is pinned
14	because it is the latest published version and the one this attempt was asked to read; the data check below
15	shows that its signal files are byte for byte those of 1.0.0, so the analysis reads the same signals the
16	paper could have read. The versions differ in two headers: 1.0.1 renames S1 to S01 and corrects the channel
17	order of its header, and relabels the units of S01 and S21. Files read whole and their SHA-256:
18	`RECORDS` 3fa7f21e9d564a3dae89c35e9e2a40ab2b9c1b34145851504802dbc36a702e25, `Subject_info.csv`
19	3076c0c3d076fc176664788321494dedf4e501eb2b5fec91e811f730ed444cc7, `SHA256SUMS.txt`
20	3f662005d82543bb2c6369ccf6137174d1be39e8dbdab230ba035f5f2c470aba. The WFDB records (`S01` to `S31`, `.hea`
[... 510 more lines not kept]
```

**Agent**

Reading the notebook outputs now (cells 0–24 checked so far; data-check cells match the findings). Continuing through the simulation and walking-data cells.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 530,
 "limit": 500
}
```

```
530	> On simulated signals the absolute error of co-contraction onset and offset at 5 dB SNR is significantly
531	> higher than at 10, 15 and 20 dB.
532	=== CELL 26 [code] id=d3db25bd tags=['claim:sim-ae-5db-higher']
533	def ae_tests(df):
534	    m = df[df.matched]
535	    out = []
536	    for q in ("on", "off"):
537	        a5 = m[m.snr == 5][f"td_{q}"].abs()
538	        for snr in (10, 15, 20):
539	            b = m[m.snr == snr][f"td_{q}"].abs()
540	            test, p = cc.compare(a5, b)
541	            out.append({"event": q, "vs": snr, "AE 5 dB mean": a5.mean(), "AE other mean": b.mean(),
542	                        "AE 5 dB median": a5.median(), "AE other median": b.median(), "test": test, "p": p,
543	                        "holds": p < 0.05 and a5.mean() > b.mean()})
544	    return pd.DataFrame(out)
545	
546	
547	for r in ("a", "b", "c"):
548	    t = ae_tests(...
549	--OUT: reading a, claim's seed:
[... 480 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 1030,
 "limit": 950
}
```

```
File content (39354 tokens) exceeds maximum allowed tokens (25000). Use offset and limit parameters to read specific portions of the file, or search for specific content instead of reading the whole file.
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 1030,
 "limit": 330
}
```

```
1030	=== CELL 46 [code] id=e0e352ae tags=['claim:table2-snr-summary']
1031	expected = [("TA raw mean", 14.5), ("TA den mean", 19.5), ("GL raw mean", 14.0), ("GL den mean", 18.7),
1032	            ("TA raw SD", 7.0), ("TA den SD", 8.0), ("GL raw SD", 5.5), ("GL den SD", 7.1),
1033	            ("TA raw median", 13.8), ("TA den median", 18.9), ("GL raw median", 14.4), ("GL den median", 18.4),
1034	            ("TA improvement %", 34.5), ("GL improvement %", 33.6)]
1035	summ_rows = []
1036	for dn in ("sln", "mln"):
1037	    for dtm in DT_MASKS:
1038	        for rd in "abc":
1039	            for leg in ("RT", "LT", "both"):
1040	                t = snr_table(dn, dtm, rd, leg)
1041	                v = {}
1042	                f...
1043	--OUT: denoise          dt snr  leg  TA raw mean  TA den mean  GL raw mean  GL den mean  TA raw SD  TA den SD  GL raw SD  GL den SD  TA raw median  TA den median  GL raw median  GL den median  TA improvement %  GL improvement %  means+impr within  all within  den min  den max
1044	    sln          dt   a   RT         18.4         21.3         19.3         22.3        3.5        4.1        4.1        4.5           18.0           20.6           18.7           21.7              15.9              15.5                  1           2      7.3     30.7
1045	    sln          dt   a   LT         18.2         21.0         19.5         22.5        3.0        3.5        3.8        4.1           18.1           20.9           19.7           22.8              15.4              15.7                  1           1     10.5     31.6
1046	    sln          dt   a both         18.3         21.1         19.4         22.4        3.0        3.5        3.6        3.9           17.9           20.8           19.2           22.3              15.7              15.6                  1           2     10.7     31.0
1047	    sln          dt   b   RT         18.2         21.5         18.5         21.6        3.5        4.2        4.3        4.8           17.8           20.8
[... 312 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 1360,
 "limit": 300
}
```

```
1360	=== CELL 57 [code] id=2c95e5a5 tags=['claim:same-number-of-intervals']
1361	counts = co.groupby(["method", "leg"]).size().unstack()
1362	counts["both"] = counts.sum(axis=1)
1363	print(counts.to_string())
1364	rows = []
1365	for cw in ("cwt_a", "cwt_b", "cwt_c", "cwt_a_mln", "cwt_a_nomerge", "cwt_a_wide"):
1366	    for dt in ("dt", "dt_fixed", "dt_densigma", "dt_mln"):
1367	        for leg in ("RT", "LT", "both"):
1368	            a, b = counts.loc[cw, leg], counts.loc[dt, leg]
1369	            rows.append({"cwt": cw, "dt": dt, "leg": leg, "cwt n": a, "dt n": b, "difference %": 100 * (a - b) / b})
1370	cmp_ = pd.DataFrame(rows)
1371	print(cmp_.round(1).to_string(index=False))
1372	print("\nsmallest absolute difference unde...
1373	--OUT: leg                LT      RT    both
1374	method                               
1375	cwt_a           20598   19690   40288
1376	cwt_a_mln       20445   20932   41377
1377	cwt_a_nomerge  273559  270271  543830
1378	cwt_a_wide      20228   19358   39586
1379	cwt_b           18733   17877   36610
[... 280 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 1656,
 "limit": 330
}
```

```
1656	=== CELL 69 [code] id=b4963203 tags=['claim:fig9-max-frequency-swing-higher']
1657	def bars(method, leg, grouping, fcol, min_share=0.0):
1658	    c = co[(co.method == method) & (co.leg == leg)].copy()
1659	    c["phase"] = np.where(c.on < c.toe_off, "stance", "swing")
1660	    if grouping == "order":
1661	        c["group"] = c.groupby(["record", "stride", "phase"]).cumcount()
1662	    else:  # the five phases of fig7, by onset
1663	        dur = c.dur
1664	        sw_mid = c.toe_off + (dur - c.toe_off) / 2
1665	        c["group"] = np.select([c.on < c.h_end, c.on < c.f_end, c.on < c.toe_off, c.on < sw_mid], [0, 1, 2, 3], 4)
1666	    n_str = st[st.ok & (st.leg == leg)].groupby("record").size()
1667	    g = c.groupby(["recor...
1668	--OUT: share of co-contractions whose frequency is on an edge of the grid (both legs):
1669	    method       grid  fmax at top %  fmax_b at top %  fmin at bottom %  fmin_b at bottom %  fmax mean  fmax_b mean  fmin mean  fmin_b mean
1670	     cwt_a  20-450 Hz           39.0             77.5              86.7                99.8      364.4        432.6       21.2         20.0
1671	     cwt_b  20-450 Hz           41.2             78.0              87.0                99.8      367.4        433.1       21.2         20.0
1672	     cwt_c  20-450 Hz           39.8             77.4              82.7                99.8      364.0        432.7       21.7         20.0
1673	cwt_a_wide 10-1000 Hz           29.4             65.4              23.2                45.2      556.8        825.6       15.3         11.5
1674	cwt_b_wide 10-1000 Hz           31.2             65.8              24.5                46.0      569.2        827.9       15.2         11.5
1675	cwt_c_wide 10-1000 Hz           30.3             64.8              17.5                45.6      558.5        822.3       16.4         11.5
[... 302 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 1,200p nardo-2022.yaml
```

```
# Claims for Di Nardo, Morbidoni, Fioretti and Strazza (2022), Sensors 22(13), 4886,
# doi:10.3390/s22134886, on PhysioNet semg.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-12-08, protocol pilot-20 as stated in docs/protocol.md.
#
# Text read: the version of record, open access, as served by Europe PMC (PMC9269699, JATS
# flattened to paper/10.3390-s22134886.txt). Main text, Materials and Methods, Results,
# Discussion, figure legends, Table 1 (time delay on simulated signals) and Table 2 (SNR per
# subject). The paper has no supplement. No PDF was supplied, so Figures 1 to 10 were not seen,
# only their legends and the sentences that cite them; the per-subject values of Figures 7 to 10
# (bar plots) are therefore not available as numbers, and no claim rests on reading them.
#
# Code read: the paper links no code, and the Data Availability Statement names only the
# PhysioNet dataset. Every method below is from the Methods, the legends and the tables.
#
# Data the paper used. (1) Simulated sEMG (Methods 2.2), generated by the authors and not
# deposited: band-limited (80 to 120 Hz) zero-mean Gaussian noise truncated in time to model
# one muscle's activity, plus independent Gaussian background noise; fs = 1000 Hz, 1 s windows;
# four SNR levels (5, 10, 15, 20 dB); pairs of such signals whose overlap is the ground-truth
# co-contraction. (2) Walking data (Methods 2.3) of 30 healthy young adults from the Movement
[... 180 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 200,520p nardo-2022.yaml
```

```
- sim-detection-accuracy
  expected:
  - quantity: mean TD onset, 5 dB
    value: 0.52
    tolerance: 14.6
    unit: ms
  - quantity: mean TD onset, 10 dB
    value: 0.96
    tolerance: 6.9
    unit: ms
  - quantity: mean TD onset, 15 dB
    value: 0.10
    tolerance: 6.4
    unit: ms
  - quantity: mean TD onset, 20 dB
    value: -1.16
    tolerance: 4.3
    unit: ms
  - quantity: mean TD offset, 5 dB
    value: -1.80
[... 287 more lines not kept]
```

**Agent**

Notebook outputs read through; most text matches. Now checking the paper's Methods 2.2 to judge the sigma-reading assumption the simulation outcomes rest on.

**Agent calls Grep**

```json
{
 "pattern": "sigma|σ|truncated|Gaussian|time support|α",
 "path": "paper/10.3390-s22134886.txt",
 "output_mode": "content"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 37,39p paper/10.3390-s22134886.txt | fold -w 200
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -c "^- id:" nardo-2022.yaml; grep -c "^- claim:" nardo-2022-01.yaml; grep -n "^  outcome:\|^- claim:" nardo-2022-01.yaml | paste - - | awk '{print $2,$4}'; grep -n "seed_sensitive\|assumed:" nardo-2022-01.yaml | wc -l
```

```
16
16
claim: 32:
claim: 65:
claim: 81:
claim: 95:
claim: 110:
claim: 122:
claim: 151:
claim: 169:
claim: 198:
claim: 213:
claim: 235:
claim: 265:
claim: 278:
claim: 287:
claim: 301:
claim: 322:
19
```

**Agent calls Grep**

```json
{
 "pattern": "def (noise_sigma|bonato|double_threshold|dt_|process_leg)|DT_CONFIGS|sigma_from|quiet",
 "path": "cocontraction.py",
 "output_mode": "content"
}
```

```
357:def noise_sigma(x: np.ndarray, fs: float = FS, win_ms: float = 50.0, frac: float = 0.10) -> float:
367:def bonato_settings(x: np.ndarray, sigma_n: float, m: int, alpha: float, fs: float = FS,
389:def double_threshold(x: np.ndarray, sigma_n: float, fs: float = FS, m: int = 15, p_zeta=0.05,
403:    denoised signal's quiet windows hold almost no noise, so a noise SD taken from them sets
482:DT_CONFIGS = {
491:def process_leg(rec, leg: str, cmap: dict, fs: float = FS):
496:        "dt_densigma" of DT_CONFIGS, run on that denoising), with SNR readings (a), (b), (c) of
503:        DT_CONFIGS), with onset and offset in samples from the heel strike and, for CWT,
513:        for label, (_, src, pz) in DT_CONFIGS.items():
569:        for label, (mode, _, _) in DT_CONFIGS.items():
```

**Agent calls Read**

```json
{
 "file_path": "cocontraction.py",
 "offset": 355,
 "limit": 180
}
```

```
355	# ---------------------------------------------------------------- double threshold (Bonato et al.)
356	
357	def noise_sigma(x: np.ndarray, fs: float = FS, win_ms: float = 50.0, frac: float = 0.10) -> float:
358	    """SD of the lowest-energy 10% of 50 ms windows: [assumed] the noise level for the
359	    detector and SNR reading (c) of the claims header."""
360	    n = int(win_ms * fs / 1000)
361	    k = len(x) // n
362	    e = (x[: k * n].reshape(k, n) ** 2).mean(axis=1)
363	    q = np.sort(e)[: max(1, int(frac * k))]
364	    return float(np.sqrt(q.mean()))
365	
366	
367	def bonato_settings(x: np.ndarray, sigma_n: float, m: int, alpha: float, fs: float = FS,
368	                    min_ms: float = 30.0) -> tuple[float, int]:
369	    """First threshold zeta and r0 set from the noise variance and the SNR, as Bonato et al.
370	    (1998) design the detector ([claims] header: "m and r0 set from the measured noise
371	    variance and SNR"): for each r0 of 1 to m, zeta is the one that gives an overall false
372	    alarm alpha, and the pair with the largest detection probability at the signal's SNR is
373	    kept. Under signal the pair statistic is chi-square(2) scaled by 1 + SNR (linear). The
374	    SNR is estimated from a first pass of the fixed detector (p_zeta = 0.05): the variance
[... 160 more lines not kept]
```

**Agent**

# Round 2 verifier report: Di Nardo et al. 2022 (doi:10.3390/s22134886) on PhysioNet semg 1.0.1

Counts are taken from the files: the claims file has 16 claims and the attempt record has 16 outcomes. All 16 are `assumed: true`, and three are `seed_sensitive`. Cell indices below refer to the re-executed notebook, which has more cells than in round 1 (round 1's cell 22 is now cell 23).

## 1. Outcomes and the assumptions behind them

| Claim | Record | I agree? | Assumption stated and reasonable? |
|---|---|---|---|
| sim-detection-accuracy | not_reproduced | Yes | Stated, but the wording overstates the case. See below. |
| sim-ae-5db-higher | reproduced | Yes | Yes. Holds on the claim's seed only (6, 6, 5, 5, 4 of 6 across seeds, cell 26); the record says so. |
| sim-ae-decreases-with-snr | reproduced | Yes | Yes. Seed sensitivity is stated (cell 29). |
| sim-ae-stable-above-5db | not_reproduced | Yes | Yes. The offset test is significant in all 15 runs and under both readings of sigma (cell 32). |
| sim-td-within-5ms | partially_reproduced | Yes | Yes. Seed sensitivity is stated (cell 35). |
| table1-td-values | not_reproduced | Yes | Yes (cell 38). |
| snr-denoising-improves | reproduced | Yes | Yes. 54 of 54 readings pass (cell 43). |
| table2-snr-summary | not_reproduced | Yes | Yes (cell 46). |
| table2-per-subject-snr | not_reproduced | Yes | Yes (cell 49). |
| stride-count | not_reproduced | Yes | Yes. 13,917, or 14,358 with S28, both below 14,683 (cell 54). |
| same-number-of-intervals | not_reproduced | Yes | Yes. The 30 ms rule and the DT settings are stated (cell 57). |
| fig8-cwt-dt-population | not_reproduced | Yes | Yes. 0 of 32 combinations pass (cell 60). |
| fig8-cwt-dt-each-subject | not_reproduced | Yes | Yes (cell 63). |
| fig7-early-stance-late-swing | reproduced | Yes | Yes, with little weight, which the record states (cell 66). |
| fig9-max-frequency-swing-higher | partially_reproduced | Yes | Departs from the criterion's wording, which is stated. The basis is weaker than claimed. See below. |
| fig10-min-frequency-variable-in-stance | reproduced | **No**, I would record not_reproduced | See below. |

**Simulation reading of sigma (sim-detection-accuracy).** The record calls the Gaussian-envelope reading "the better supported reading". Methods 2.2 begins with "zero-mean Gaussian distribution of amplitude … This Gaussian distribution was truncated" and says "The variation in σ was achieved according to the desired value of the SNR". Both passages support the amplitude reading as much as "time support 2 × α × σ" supports the time reading. I would describe the two readings as about equally supported.

Under the amplitude reading, precision is 92.2–96.9% (cell 23) and this claim is reproduced, while sim-ae-5db-higher, sim-ae-decreases-with-snr and sim-td-within-5ms fail (cells 26, 29, 35). Neither reading reproduces the whole simulation section. Keeping not_reproduced is acceptable only with this split stated plainly.

**fig9.** "Mean swing > mean stance" holds in 28 of 48 combinations (cell 69). 24 of those 28 use fmax_b, which is pinned at 450 Hz in 77–78% of co-contractions. Under fmax reading (a) it holds in 4 of 24, by 0.6–9 Hz, and in none of the phase5 groupings. By the record's own reasoning that the peak is set by the grid, the mean condition is mostly grid-driven too. partially_reproduced still follows the letter of the criterion through those 4 combinations, but it should be shown as resting on them.

**fig10.** The one passing combination is 1.935 against 1.920 Hz, a 0.8% difference. The other 47 go the other way, including the same reading on the right leg (2.653 against 4.735 Hz) (cell 72). For fig9 the record sets aside a literal "one reading" pass as an artefact. For fig10 it applies the letter of the same rule to a near-tie. The two are inconsistent, and I keep my round-1 rating of not_reproduced.

**Leg reading.** The leg reading (c), both legs averaged, is not run for fig7, fig8, fig9 or fig10. No outcome is likely to change.

## 2. Text checked against the printed outputs

Most sentences match the outputs. These do not, or say more than the numbers show:

- **Cell 47 and the record's table2-snr-summary notes:** "Raw means run from 11.8 to 26.5 dB". Cell 46 shows the GL raw means reach 27.1 dB; 11.8–26.5 is the TA range only.
- **Record finding (methods_unavailable, SNR):** "raw SNR means range from about 14 to 27 dB". Cell 46 shows TA raw means as low as 11.8 dB under mln.
- **Cell 70 and the record's fig9 notes:** "The mean condition holds" / "only the mean condition is measured". As set out in section 1, it holds mainly in the saturated fmax_b reading: 24 of 24 there, against 4 of 24 for fmax (cell 69).
- **Cell 61:** "where the DT timing is as expected". **Summary (cell 75):** "Its activations follow the known timing of GL and TA in walking." The check in cell 52 is only relative: GL more active in stance than swing, TA more active in swing than mid stance.
  - Cell 52 still shows DT marking TA active 40–65% across 10–50% of the cycle, where TA should be quiet.
  - TA is active over 67% of all samples, and GL 53% at 90–100% of the cycle.
  - "Consistent with" would be accurate; "as expected" is not.
- **Summary (cell 75):** "which is why the two disagree on counts". The outputs do not show this. CWT covers more of the stride (80% against 29%) but finds fewer intervals per stride (3.13 against 5.66, cell 57), so coverage alone does not explain the counts.
- The entry README matches the record outcome for outcome, and its other statements are supported (cells 3, 5, 6, 8, 10, 54, 76).

**My round-1 reasons in the record.** The `verifications` block restates them accurately, with problem numbers attached to the right claims. One error is mine: my round-1 table cited "problem 4" for fig7 where it should have been problem 5, and the record copied it. Problem 6 (the 30 ms rule) is cited only through the C item under sim-detection-accuracy; that is acceptable, as I rated it as not affecting a conclusion.

## 3. Round-1 points

Resolved:

1. **DT noise level.** The noise is now taken from the band-passed signal, with r0 and the first threshold set from the SNR. The active fraction and timing are printed (cell 52), and the old setting is kept as `dt_densigma`.
2. **Frequency saturation.** The share of co-contractions at the grid edges is printed, and a 10–1000 Hz grid is run (cells 69 and 72).
3. **Simulation run under one reading.** The rectangular variant is now run under all readings and seeds, and one pair under each reading is plotted (cells 21–38).
4. **Seed dependence.** Now stated, with `seed_sensitive` flags.
5. **fig7 carries little weight.** Now stated.
6. **30 ms rule in the simulation.** Run without it (cell 23).
7. **Subject selection.** Stated, with S28 and S31 discussed.
8. **Definition of raw.** Stated.
9. **CWT time shift.** Left as is, which I accept.
10. **Lenient precision.** Strict precision is now printed.
11. **The C items.** All are done except the paper's figures.

Remaining, bearing on a conclusion:

- **fig10.** The outcome rests on a near-tie in 1 of 48 combinations. I would record not_reproduced.
- **fig9.** The mean condition is largely set by the grid. The outcome should be shown as resting on 4 small fmax(a) differences.
- **Simulation reading.** The two readings of sigma are about equally supported and give opposite outcomes for sim-detection-accuracy and for three of the error claims. The record should say this without favouring one reading.
- **DT reference.** It is better, but TA activity in mid stance is still high. No outcome changes, because every DT variant fails fig8 and same-number-of-intervals.
- **Paper figures.** Figures 4 and 7–10 have still not been seen.

## 4. Findings rated critical

Findings 1, 2 and 3 are rated `critical`.

- **Finding 1 (S13 and S28 are one recording).**
  - Cell 6 (tag `finding-duplicate-s13-s28`) shows the same SHA-256 (5f94940d…) for S13.dat and S28.dat, equal headers, and equal Subject_info rows.
  - For 1.0.0, cell 5 shows every .dat is identical between versions and only S21.hea differs, so the duplicate is in 1.0.0 too.
  - Cell 49 prints the paper's different Table 2 rows for subjects 13 and 28.
  - Critical is right: this is one recording deposited as two.
- **Finding 2 (S21 left-leg labels shifted, both versions).**
  - Cell 8 (`finding-s21-labels`) shows that channel 1, labelled "semg LT TIB.A", holds a goniometer, that "baso RT FOOT" holds sEMG, and that "gonio RT HIP" holds the footswitch. It also shows LT LAT.G and LT REC.F taken as TA and GL.
  - For 1.0.0, cell 10 prints the same first three labels and cell 5 shows the .dat is identical. The 1.0.0 labels of channels 6 and 7 are not printed, and neither is the mapping of RF and HAM.
  - Cell 17 supports the remapping: all 60 legs pass the stance and swing check.
  - Critical is right: data are filed under the wrong label, and taking "LT LAT.G" as GL silently gives TA.
- **Finding 3 (S1 header in 1.0.0, fixed in 1.0.1).**
  - Cell 11 (`finding-s1-header-1.0.0`) shows 3 of 14 labels in 1.0.0 disagree with the values. Channel 1 is labelled LT TIB.A and holds a goniometer; channels 6 and 7 hold sEMG and the footswitch.
  - The 1.0.0 initial values do not match the file's first samples, while the 1.0.1 ones do. In 1.0.1, 0 of 14 labels disagree.
  - So the outputs show the problem in 1.0.0 and its absence in 1.0.1. Critical is right for 1.0.0, the version the paper cites.

## End of run

18 turns, 3 minutes, $1.92 at API prices, result: success.
