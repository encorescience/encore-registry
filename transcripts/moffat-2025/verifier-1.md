# moffat-2025 · verifier-1 · run 50729840143

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls -la; ls paper docs docs/archives 2>/dev/null
```

```
Exit code 2
total 252
drwxr-xr-x 6 runner runner    4096 Dec 21 05:32 .
drwxr-xr-x 8 runner runner    4096 Dec 21 05:32 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 21 04:41 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 21 04:41 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec 21 05:32 .claude
-rw-r--r-- 1 runner runner       0 Dec 21 05:32 .env
-rw-r--r-- 1 runner runner       0 Dec 21 05:32 .env.development
-rw-r--r-- 1 runner runner       0 Dec 21 05:32 .env.development.local
-rw-r--r-- 1 runner runner       0 Dec 21 05:32 .env.local
-rw-r--r-- 1 runner runner       0 Dec 21 05:32 .env.production
-rw-r--r-- 1 runner runner       0 Dec 21 05:32 .env.production.local
-rw-r--r-- 1 runner runner       0 Dec 21 05:32 .env.test
-rw-r--r-- 1 runner runner       0 Dec 21 05:32 .env.test.local
drwx------ 2 runner runner    4096 Dec 21 05:32 .git
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 21 04:41 .gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 21 04:41 .github
-rw-r--r-- 1 runner runner       0 Dec 21 05:32 .gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 21 04:41 .idea
[... 23 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "moffat-2025.yaml"
}
```

```
1	# Claims for Moffat & Cross (2025), "Individual abilities to estimate levels of movement synchrony
2	# predict action observation network activation", Imaging Neuroscience, doi:10.1162/imag.a.962,
3	# tested on OSF:wh2m3.
4	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-21,
5	# protocol pilot-20 (docs/protocol.md, Reader).
6	#
7	# Text read: the version of record as served by Europe PMC (PMC12556691, open access JATS,
8	# flattened), main text with Methods, figure legends and Table 1, and the supplement
9	# (IMAG.a.962_supp.pdf from PMC's open-data files: Supplementary Table 1, Supplementary Figures
10	# 1 to 6). The Table 1 bold and italic marks are lost in the text; "substantial" and "trend" are
11	# read from the HPD bounds and the table note. Figure 3A gives the per-condition slopes as bars
12	# only; no number for them is in the text.
13	#
14	# Code. The paper's Data and Code Availability names only OSF projects: the preregistration
15	# (osf.io/2jn73), the full original dataset of Moffat & Cross 2024a (osf.io/e7w4v) and the data
16	# analysed here (osf.io/wh2m3, the target). The stimulus pipeline adapts code from osf.io/6s73d
17	# (de Jonge-Hoekstra). No separate analysis repository is linked. The target's archive metadata
18	# lists a "Data and Code" folder (for example ROI_results_16s_TDDR.csv), so the analysis code
19	# appears to be part of the dataset; as a dataset file it was not read here. Where it settles a
20	# detail named below as open, the author reports which reading it uses, and runs every reading.
[... 507 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 -c "
import json
nb=json.load(open('reproduce_moffat_2025.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f'===== CELL {i} [{c[\"cell_type\"]}]')
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: print('--OUT--'); print(''.join(o['text'])[:6000])
        elif 'data' in o:
            d=o['data']
            if 'text/plain' in d: print('--OUT--'); print(''.join(d['text/plain'])[:6000])
        elif o.get('output_type')=='error': print('--ERR--', o['ename'], o['evalue'])
" > $TMPDIR/nb.txt; wc -l $TMPDIR/nb.txt
```

```
1728 /tmp/claude-1001/nb.txt
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt"
}
```

```
1	===== CELL 0 [markdown]
2	# Reproducing Moffat & Cross (2025) from OSF:wh2m3
3	
4	Paper. Moffat R, Cross ES (2025). Individual abilities to estimate levels of movement synchrony
5	predict action observation network activation. *Imaging Neuroscience*.
6	[doi:10.1162/imag.a.962](https://doi.org/10.1162/imag.a.962). The claims file
7	(`claims/moffat-2025.yaml`) was written from the version of record as served by Europe PMC
8	(PMC12556691) and its supplement (IMAG.a.962_supp.pdf).
9	
10	Dataset. [OSF:wh2m3](https://osf.io/wh2m3/), "Estimating movement synchrony with and without
11	embodied experience", a project with no DOI and no components. OSF does not version a project; each
12	file has its own versions. Every file of the project is at version 1 (the API's `current_version`,
13	checked below against the target list), so version 1 is the only published version of each file
14	and is the one pinned. The target list dates the project at `2025-08-06T06:48:58.707581`, its last
15	modification. The paper cites the project without a version. Files read, all at version 1:
16	
17	| File | SHA-256 |
18	|---|---|
19	| Data and Code/behavioural_data_long.csv | 82678496425fa2407ba004c162dda6c3b62ab3e344389f8593d1c395dc962d9b |
20	| Data and Code/objective_measures.csv | 3e642dd4d2d1978a17f6797f8c805a9ead7226122c91f402d8a3a1c6c8afeb91 |
[... 597 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 618,
 "limit": 560
}
```

```
618	sd_y means -> reproduced
619	
620	--OUT--
621	seed +0: -4.70 [-5.90, -3.53] -> reproduced
622	
623	--OUT--
624	seed +1000: -4.71 [-5.91, -3.54] -> reproduced
625	
626	--OUT--
627	seed +2000: -4.71 [-5.89, -3.52] -> reproduced
628	
629	--OUT--
630	seed +3000: -4.71 [-5.91, -3.56] -> reproduced
631	
632	--OUT--
633	seed +4000: -4.71 [-5.86, -3.53] -> reproduced
634	
635	===== CELL 24 [markdown]
636	## body-competence-empathy-negative
637	
[... 540 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 1178,
 "limit": 560
}
```

```
1178	print(tab.to_string(index=False))
1179	print("\noutcomes over the 48 combinations (trend rule a):", tab["rule a"].value_counts().to_dict())
1180	--OUT--
1181	   err scale   recog     rows   prior                   LIPL                    RIPL substantial ROIs        trend a               rule a               rule b               rule c
1182	  cond   raw   given opposite    code -0.089 [-0.187, 0.015] -0.107 [-0.213, -0.001]             RIPL           LIPL       not_reproduced       not_reproduced       not_reproduced
1183	  cond   raw   given opposite default -0.070 [-0.183, 0.045]  -0.106 [-0.223, 0.018]                -           RIPL partially_reproduced partially_reproduced partially_reproduced
1184	  cond   raw   given opposite    sd_y -0.074 [-0.183, 0.048]  -0.108 [-0.229, 0.009]                -           RIPL partially_reproduced partially_reproduced partially_reproduced
1185	  cond   raw   given      all    code -0.063 [-0.146, 0.023]  -0.080 [-0.163, 0.005]                -      RMFG,RIPL partially_reproduced partially_reproduced           reproduced
1186	  cond   raw   given      all default -0.060 [-0.148, 0.033] -0.085 [-0.176, -0.002]             RIPL              -       not_reproduced       not_reproduced       not_reproduced
1187	  cond   raw   given      all    sd_y -0.062 [-0.151, 0.026]  -0.087 [-0.174, 0.006]                -           RIPL partially_reproduced partially_reproduced           reproduced
1188	  cond   raw correct opposite    code -0.087 [-0.194, 0.014] -0.105 [-0.218, -0.000]             RIPL           LIPL       not_reproduced       not_reproduced       not_reproduced
1189	  cond   raw correct opposite default -0.071 [-0.181, 0.039]  -0.107 [-0.228, 0.015]                -           RIPL partially_reproduced partially_reproduced partially_reproduced
1190	  cond   raw correct opposite    sd_y -0.074 [-0.189, 0.043]  -0.108 [-0.239, 0.007]                -           RIPL partially_reproduced partially_reproduced partially_rep
[... 539 more lines not kept]
```

**Agent**

I've read the notebook. A few outputs were cut off by my dump's length cap, so next I'll read the full outputs and the helper module.

**Agent calls Bash**

```bash
cd  python3 -c "
import json
nb=json.load(open('reproduce_moffat_2025.ipynb'))
for i in [43,46,54]:
    c=nb['cells'][i]
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',''))
        if i==43: print(t[5500:])
        elif i==46: print(t[-300:]) if 'outcomes' in t else None
        else: print(t[5500:])
"
```

```
-              -       not_reproduced       not_reproduced partially_reproduced
pooled   raw correct opposite    code -0.088 [-0.199, 0.014]  -0.098 [-0.213, 0.011]                -      LIPL,RIPL           reproduced partially_reproduced           reproduced
pooled   raw correct opposite default -0.066 [-0.183, 0.050]  -0.103 [-0.222, 0.019]                -      LSTG,RIPL partially_reproduced partially_reproduced partially_reproduced
pooled   raw correct opposite    sd_y -0.075 [-0.193, 0.037]  -0.106 [-0.232, 0.008]                -      LSTG,RIPL partially_reproduced partially_reproduced           reproduced
pooled   raw correct      all    code -0.052 [-0.143, 0.036]  -0.065 [-0.159, 0.017]                -           RIPL partially_reproduced       not_reproduced partially_reproduced
pooled   raw correct      all default -0.044 [-0.142, 0.049]  -0.068 [-0.171, 0.023]                -              -       not_reproduced       not_reproduced partially_reproduced
pooled   raw correct      all    sd_y -0.046 [-0.137, 0.047]  -0.068 [-0.163, 0.023]                -              -       not_reproduced       not_reproduced partially_reproduced
pooled     z   given opposite    code -0.821 [-2.140, 0.469]  -1.229 [-2.534, 0.257]                -      LSTG,RIPL partially_reproduced partially_reproduced partially_reproduced
pooled     z   given opposite default -0.849 [-2.314, 0.597]  -1.310 [-2.847, 0.207]                -      LSTG,RIPL partially_reproduced partially_reproduced partially_reproduced
pooled     z   given opposite    sd_y -0.856 [-2.265, 0.698]  -1.312 [-2.783, 0.316]                -           LSTG       not_reproduced partially_reproduced partially_reproduced
pooled     z   given      all    code -0.586 [-1.713, 0.461]  -0.845 [-1.879, 0.175]                -           RIPL partially_reproduced partially_reproduced partially_reproduced
pooled     z   given      all default -0.537 [-1.728, 0.580]  -0.827 [-1.957, 0.375]                -              -    
[... 35 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "synchrony.py"
}
```

```
1	"""Loading and models for OSF:wh2m3, the data of Moffat & Cross (2025), Imaging Neuroscience,
2	doi:10.1162/imag.a.962, "Individual abilities to estimate levels of movement synchrony predict
3	action observation network activation".
4	
5	The project's folder "Data and Code" holds five tables (trials, per-video kinematic measures,
6	questionnaire scores, recognition rates, and per-ROI fNIRS GLM estimates) and the authors'
7	analysis script Analysis.Rmd. Each file is streamed from OSF at the version the target list
8	gives and checked against its SHA-256; nothing is written to disk.
9	
10	Where the parameters come from:
11	
12	- Data preparation follows Analysis.Rmd (OSF:wh2m3, "Data and Code/Analysis.Rmd", version 1,
13	  sha256 81d655dc...), which the paper's Data and Code Availability names as part of the data:
14	  measured synchrony x 100 minus estimated synchrony is `sim_dif` (Methods, "Estimation error");
15	  traits z-scored over the trial rows (`scale()` on behav3); the fNIRS table without the
16	  mirroring condition, HbO-HbR per participant, ROI and condition, kept only where HbO and HbR
17	  have opposite signs or one is 0 (`data.neg`), with the participant's mean estimation error
18	  (`sim_dif_M`) and mean enjoyment per condition and the recognition rate per condition from
19	  accuracy_rates.csv (`Accuracy_M`).
20	- Model formulas and priors are those of Analysis.Rmd (models rec_m1, enj_m1, pred_m1, beh_m1,
[... 434 more lines not kept]
```

**Agent**

The notebook and helper are read. Next I'll test the helper's HPD, trend-rule and emmeans-style functions on synthetic data.

**Agent calls Bash**

```bash
cd  timeout 900 python3 - <<'EOF' 2>&1 | grep -v Warning | tail -40
import numpy as np, pandas as pd
try:
    import synchrony as s
except Exception as e:
    print("import failed:", e); raise SystemExit
rng=np.random.default_rng(1)
x=rng.normal(0,1,200000)
print("hpd N(0,1):", s.hpd(x))
y=rng.normal(-0.09,0.05,100000)
print(s.summary(y))
# contrast_pairs order
D=np.column_stack([np.full(100,1.),np.full(100,3.)])
print(s.contrast_pairs(D,["P","U"])[["contrast","median"]])
# zscore
print(s.zscore([1,2,3,4]))
# small fit: y = 2 + 3*x - 1*(cond U) + 0.5*x*(U) + noise, random intercept
n=40; ids=np.repeat(np.arange(n),20)
cond=np.tile(["Performed","Unknown"],10*n)
xx=rng.normal(0,1,len(ids))
u=rng.normal(0,1,n)[ids]
yy=2+3*xx-1*(cond=="Unknown")+0.5*xx*(cond=="Unknown")+u+rng.normal(0,1,len(ids))
d=pd.DataFrame({"y":yy,"x":xx,"Condition":cond,"ID":ids.astype(str)})
f=s.Fit("y ~ x*C(Condition)", d, s.priors("default", d.y, "behaviour"), seed=1, draws=500, warmup=500)
print(f.emtrends("x",[])[0][["level","median"]])
tc,Dt=f.emtrends("x",["Condition"]); print(tc[["level","median"]]); print(s.contrast_pairs(Dt,list(tc.level))[["contrast","median"]])
em,_=f.emmeans(["Condition"]); print(em[["level","median"]], "mean x", d.x.mean())
EOF
```

```
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'numpy'
```

**Agent**

numpy isn't installed here, so I'll test the HPD and trend-rule logic with a plain-Python copy of the same code.

**Agent calls Bash**

```bash
python3 - <<'EOF'
import random, statistics
random.seed(1)
def hpd(x, prob=0.95):
    x=sorted(x); n=len(x); gap=max(1,min(n-1,int(round(n*prob))))
    w=[x[i+gap]-x[i] for i in range(n-gap)]; i=w.index(min(w)); return x[i],x[i+gap]
x=[random.gauss(0,1) for _ in range(100000)]
print(hpd(x))
# skewed: exponential, HPD should start near 0
e=[random.expovariate(1) for _ in range(100000)]; print("exp", hpd(e), "(expected ~[0, 3.0])")
def overlap(lo,hi): return abs(lo)/(abs(hi)+abs(lo))*100
for lo,hi in [(-0.19,0.01),(-0.21,0.00),(-0.44,3.99),(-0.83,3.98),(-0.23,0.02)]:
    o=overlap(lo,hi); print(lo,hi,round(o,1),"trend_a" if (o<10 or o>=90) else "-")
EOF
```

```
(-1.9286624281349511, 1.98750732068184)
exp (4.770479815583666e-05, 2.9827091377715202) (expected ~[0, 3.0])
-0.19 0.01 95.0 trend_a
-0.21 0.0 100.0 trend_a
-0.44 3.99 9.9 trend_a
-0.83 3.98 17.3 -
-0.23 0.02 92.0 trend_a
```

**Agent**

# Verifier report, round 1: Moffat & Cross (2025), OSF:wh2m3

The claims file lists 16 claims and the notebook marks all 16 as tested; none is blocked. I find 15 reproduced and 1 partially reproduced. Three of the 15 rest on readings that sit at the edge of the criterion: body-competence-empathy-negative, recognition-none and brain-aggregated-ipl-trends (see B1–B3).

I could not run the helper's model fits myself because numpy isn't installed here. I checked the HPD function and the Table 1 trend rule with a plain-Python copy of the code, and checked the rest against the notebook's outputs.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| sample-descriptives | reproduced | Cell 16: 43 participants. Means 67.9, 58.8, 85.0 (on trials or on videos), 0.0601 and 17.09; SD of estimation error 19.53. All are within tolerance. |
| underestimation-both-conditions | reproduced | Cells 20–21: performed 14.36 [12.05, 16.75], unknown 19.06 [16.74, 21.41], with the deposited fit's priors. It holds under every prior and row reading that converged. |
| less-underestimation-performed | reproduced | Cell 23: contrast −4.70 [−5.90, −3.53] against the paper's −4.72 [−5.93, −3.55]. The HPD is below 0 under every reading. |
| body-competence-empathy-negative | reproduced | Cell 25: −2.25 [−4.44, −0.10] and −2.26 [−4.39, −0.03] with the deposited fit's priors. It also holds with the script's behavioural priors (−4.23 and −4.09, HPDs well below 0). It fails under the claims file's own prior readings (brms defaults; normal(0, SD of the outcome)). With the deposited priors, empathy's upper bound sits at 0, and one seed of five gives +0.01. |
| self-esteem-autistic-trends | reproduced | Cell 27: 1.75 [−0.54, 3.94] and 1.63 [−0.69, 4.13]. It holds under the deposited, default and SD-of-outcome priors. The trend rule behaves as the claims file predicts (O2). |
| extraversion-body-perception-none | reproduced | Cell 29: with default priors, −4.60 to 4.66 and −2.71 to 5.87. Both HPDs include 0 under every reading. |
| trait-slopes-no-condition-difference | reproduced | Cell 31: with default priors on trials, all six contrast HPDs include 0 on every seed. The one exception is SD-of-outcome priors on means rows (−1.27 [−2.74, −0.00]), which is not the criterion's prior. |
| enjoyment-negative | reproduced | Cell 34: reading (a), the script's model: slope −0.404 [−0.445, −0.363], contrast 0.052 [−0.012, 0.113]. Under reading (b) the contrast excludes 0 (0.065 [0.004, 0.130]), so the result depends on the model reading. |
| complexity-negative | reproduced | Cell 36: script reading −35.70 [−54.65, −16.48], contrast 12.70 [−5.95, 31.02]. With raw entropy under the O1 priors the slope is −145 or −81, outside tolerance (partial). Every z-scored reading is reproduced. |
| recognition-none | reproduced (contested) | Cell 39: the script's test (per-condition rate, `sigma ~ Condition`, script priors) gives −2.89 [−10.45, 4.82] against −2.96 [−10.60, 4.77]. With default priors the same predictor gives −1.12 [−9.6, 7.7], also including 0. Under the criterion's literal rule the outcome would be not reproduced (see B1). |
| brain-aggregated-ipl-trends | reproduced | Cell 44: LIPL −0.085 [−0.189, 0.017], RIPL −0.104 [−0.210, 0.006], no ROI substantial; both are trends under readings a, b and c. The RIPL upper bound is 0.000 to 0.006 across seeds and exactly 0 at 4×1000 draws (cell 43 gives not_reproduced there). |
| brain-performed-negative | reproduced | Cell 46: LIFG, LSTG, RMC and RIPL HPDs are below 0 on all 5 seeds. The trend ROIs under rule a are exactly LPMC, LMC, LIPL and RMFG, as the paper says. |
| brain-unknown-none | reproduced | Cell 48: all 12 HPDs include 0 on all seeds, and in 47 of the 48 reading combinations. |
| brain-contrast-performed-unknown | reproduced | Cell 50: −0.212, −0.167, −0.210 and −0.145, all HPDs below 0 and the other eight including 0. This matches Table 1 to two decimals. |
| brain-inverted-responses | reproduced | Cell 52: predictions at the largest error are −4.2 to −4.9, all with HPDs below 0. At zero error they are −0.33 to 2.49, all with intervals including 0, in all four ROIs. The anchor points are the reader's choice, as the claims file says. |
| body-competence-moderation | partially_reproduced | Cells 54–55, script reading: +1 SD slopes are below 0 for LIFG, LSTG and RIPL, but RMC's +1 SD upper bound is +0.014 to 0.018. LIFG's slope at the mean also excludes 0 ([−0.28, −0.01]), so the pattern holds in only 2 of 4 ROIs. The other readings also give partial or not reproduced. |

## B. Problems

1. **[affects a conclusion]** Cell 38, the "nearest −2.96" selection for recognition-none. The criterion fixes brms default priors and picks the reading nearest −2.96. The notebook also searches over priors, and so picks the script priors.
   - Under default priors, the nearest reading is "said performed" per trial in model 2, at −3.96 [−6.80, −1.17] (distance 1.00). The script's rate predictor with default priors is further away, at −1.12 (distance 1.84). The nearest reading's HPD excludes 0, so the literal criterion gives not reproduced.
   - I report reproduced because the script settles the predictor, and that predictor includes 0 under both priors.
   - The absence holds only when recognition is aggregated to a per-participant rate; at the trial level, "said performed" is substantially associated with estimation error.
   - The 8000-draw seed check was run only with the script priors, not with the default priors the criterion names.

2. **[does not affect a conclusion]** Cells 13, 18 and 25: the trait results rest on the deposited fit's priors.
   - The deposited trait model used the fNIRS priors: normal(0, 2) on slopes, normal(0, 7) on the intercept and normal(0, 0.5) on sigma, for an outcome whose SD is about 20.
   - The refit agrees with the deposited fit: sigma 12.91 and performed-condition slopes −2.66, −2.12, 1.68, 1.70 in both.
   - The paper's slope sizes and its near-zero HPD bounds therefore come from the prior. With the script's intended behavioural priors the slopes roughly double, and self-esteem's HPD excludes 0 (0.63 to 6.22).
   - Outcomes stand under the "a reading" rule, but the notebook should say plainly that body-competence-empathy-negative fails under both of the claims file's O1 readings.

3. **[does not affect a conclusion]** Cells 25, 43 and 44: results sit on Monte Carlo boundaries.
   - Empathy's upper bound (main reading) is between −0.09 and +0.01 across the five seeds.
   - RIPL's aggregated upper bound is between −0.001 and 0.006 depending on the number of draws.
   - Outcomes on these claims can flip with the seed. The notebook prints each seed but never states how many of the five agree.

4. **[does not affect a conclusion]** Cell 41, `BRAIN_FORMULA`: the brain model formula.
   - The notebook uses only the script's formula, which interacts recognition and enjoyment with condition. The criterion's formula, from the paper's Results, has them as main effects, and the notebook never fits it.
   - The Table 1 contrasts are matched to two decimals, so the script formula is evidently what the paper used. The criterion's formula is still untested, and the body-competence readings (a) and (b) are built on the script formula too.

5. **[does not affect a conclusion]** Cell 36: the complexity slope.
   - The paper's −35.6 is a prior-shrunk value: a normal(0, 10) prior on a raw-entropy slope that is about −145 when unpenalised. The notebook shows this but never says it.
   - The claims file's argument that −35.6 must be in raw units is right. The value itself is prior-driven.

6. **[does not affect a conclusion]** Cells 10 and 12: two dataset findings are left unconnected.
   - The 11 participants with missing trials are probably the 11 whose `performed_rate` disagrees with the trial `Accuracy` column; the rates are multiples of 1/20, so they look as if they were computed over 20 trials. The notebook does not cross-check the two lists.
   - The data have no recorded reason for the missing trials.

7. **[does not affect a conclusion]** `synchrony.rds_priors`: it pulls prior strings out of the whole `.rds` file by regex, so it cannot tell which parameter each prior belongs to. The sigma and slope agreement in cell 14 confirms the assignment for the trait model only.

8. **[does not affect a conclusion]** `trait_fit`: the variable `kind` is assigned and never used.

On the helper itself:
- My plain-Python copy of `hpd` gives [−1.93, 1.99] for N(0,1) and [0, 2.98] for Exp(1), as coda's method should.
- The overlap rule (`summary.trend_a`) classifies the paper's Table 1 intervals as expected: LIPL and RIPL aggregated and LMC contrast are trends, and autistic traits (17%) is not.
- The emmeans reference grid, centred intercept, brms default priors and pairs order all match brms/emmeans conventions on reading.

## C. What I could not check

- **Analysis.Rmd.** It is not in my materials, so I cannot confirm the formulas, priors, the bcq z-scoring and four-ROI subset in `dif_bcq`, or the recognition variable in `rec_m1`.
  - Output that would settle it: print the script's model calls and prior blocks verbatim in the notebook.
- **Brain-model refits against the authors' fits.** The deposited-draw comparison in cell 14 covers only `beh_m1`.
  - Output that would settle it: the same comparison of posterior means for `dif_m1`, `dif_bcq`, `rec_m1`, `enj_m1` and `pred_m1`.
- **The brain model under the paper's printed formula.** This is the main-effects covariate version (B4).
  - Output that would settle it: one 8000-draw fit with that formula, with the aggregated, performed, unknown and contrast slopes.
- **recognition-none under the criterion's default priors.** There is no 8000-draw multi-seed run with default priors for the rate predictor or the "said performed" predictor.
  - Output that would settle it: the five-seed check for both.
- **Seed agreement on the boundary claims** (B3).
  - Output that would settle it: the share of seeds meeting the criterion for empathy and RIPL.
- **Blocked claims.** There are none, so I did not need to query the archive myself. Cell 3 shows the live OSF listing: 27 files, all at version 1, with SHA-256 hashes matching for every file read.
- **Chance levels.** The paper states none for any selection, so there was nothing to compare.

## End of run

11 turns, 3 minutes, $1.37 at API prices, result: success.
