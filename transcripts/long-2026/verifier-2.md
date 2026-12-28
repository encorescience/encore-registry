# long-2026 · verifier-2 · run 48534114085

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls -la; ls paper docs 2>/dev/null; cat round-1-report.md
```

```
total 476
drwxr-xr-x 6 runner runner    4096 Dec 10 11:49 .
drwxr-xr-x 8 runner runner    4096 Dec 10 11:49 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 10 11:15 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 10 11:15 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec 10 11:49 .claude
-rw-r--r-- 1 runner runner       0 Dec 10 11:49 .env
-rw-r--r-- 1 runner runner       0 Dec 10 11:49 .env.development
-rw-r--r-- 1 runner runner       0 Dec 10 11:49 .env.development.local
-rw-r--r-- 1 runner runner       0 Dec 10 11:49 .env.local
-rw-r--r-- 1 runner runner       0 Dec 10 11:49 .env.production
-rw-r--r-- 1 runner runner       0 Dec 10 11:49 .env.production.local
-rw-r--r-- 1 runner runner       0 Dec 10 11:49 .env.test
-rw-r--r-- 1 runner runner       0 Dec 10 11:49 .env.test.local
drwx------ 2 runner runner    4096 Dec 10 11:49 .git
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 10 11:15 .gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 10 11:15 .github
-rw-r--r-- 1 runner runner       0 Dec 10 11:49 .gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 10 11:15 .idea
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 10 11:15 .mcp.json
[... 111 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat README.md; echo ======; diff <(cat long-2026-01.yaml) <(cat long-2026.yaml) | head -50; head -c 3000 long-2026-01.yaml; echo; grep -n "^[a-z_]*:" long-2026-01.yaml | head -40
```

```
# Long, Hughes, Kumar et al. (2026) from dandiset 001700

Tests the findings of [Long, Hughes, Kumar et al. (2026)](https://doi.org/10.1038/s41467-026-76876-8)
on [DANDI:001700](https://dandiarchive.org/dandiset/001700/0.260729.2330), which holds the NAc fiber
photometry, hand-scored behavior and behavior videos of 45 wild-type and Oxtr 1-/- prairie voles in
the introduction, mating, partner preference test, reunion and stranger assays.

Of 50 claims, 30 are reproduced, 9 partially reproduced, 10 not reproduced and 1 blocked (quiet
rest, where the claims file's reading of rest is not the paper's). The outcomes and the numbers
behind them are in the attempt record,
[`attempts/long-2026-01.yaml`](../../attempts/long-2026-01.yaml), and in the notebook's summary.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning
and the differences from the paper's method.

The behavior annotations in the files are BORIS media times, not times on the photometry clock;
the notebook converts them to the timestamps of their video frames, as the paper's code does.
Without this the behavior and the Delta F/F drift apart by up to two minutes within a session.
Six sessions are deposited twice and one partner preference test is split over two files. The
animals the paper excluded are listed only in its Supplementary File 1, which the helper copies.
[... 135 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "long-2026-01.yaml"
}
```

```
1	schema_version: 3
2	id: long-2026-01
3	datasets:
4	- archive: dandi
5	  id: '001700'
6	  version: 0.260729.2330
7	  doi: 10.48324/dandi.001700/0.260729.2330
8	  relation: primary
9	paper: doi:10.1038/s41467-026-76876-8
10	date: '2026-12-10'
11	entry: long-2026
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-20
20	  runner:
[... 751 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -c "^- id:" long-2026.yaml; grep -n "^- id:" long-2026.yaml | head -60; grep -c "^- claim:" long-2026-01.yaml; grep "^  outcome:" long-2026-01.yaml | sort | uniq -c
```

```
50
93:- id: dataset-groups-link
112:- id: fig1f-social-time-sex-by-genotype
136:- id: fig1g-i-behaviors-sex-by-genotype
163:- id: fig1j-contact-breakdown
178:- id: fig1k-bout-initiation-no-interaction
191:- id: fig1m-markov-ag-to-side-by-side
216:- id: fig1n-p-ag-sniff-female-activity-lower
241:- id: fig1q-s-non-ag-sniff-no-difference
263:- id: fig1-side-by-side-bouts-no-difference
277:- id: supp4e-k-mutant-males-no-strikes
291:- id: survival-auc-predicts-latency-wt-males
313:- id: supp5-female-reunion-ag-investigation
329:- id: supp5d-female-side-by-side-reunion
341:- id: supp5e-g-female-non-ag-activity-reunion
356:- id: supp5h-q-female-activity-similar-after-bonding
370:- id: supp5c-female-stranger-ag-investigation
382:- id: supp6-female-mating-no-genotype-difference
394:- id: supp6g-l-mounting-activity-decrease
409:- id: supp6m-x-female-mating-side-by-side-activity
[... 36 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "long-2026-01.yaml",
 "offset": 772
}
```

```
772	      gives three-way p=0.46 to 0.80 under all four readings, against the paper's z=−3.03, p=0.0024 (Supplementary
773	      File 1, "Text Results Section").
774	    response: 'Added the output asked for: the helper now fits the mixed-effects Cox model as coxme does
775	      (normal random intercept per vole, Laplace approximation, Breslow ties), checked on simulated data.
776	      The three-way term has p = 0.20 to 0.89 under all four readings, so the outcome changes from blocked
777	      to not reproduced.'
778	  - claim: supp5-female-reunion-ag-investigation
779	    agrees: true
780	    outcome: reproduced
781	    reason: WT intro > reunion, Sidak p=0.0006. MU p=1.0. WT vs MU at reunion p=1.0 (cell 40).
782	  - claim: supp5d-female-side-by-side-reunion
783	    agrees: true
784	    outcome: reproduced
785	    reason: Reunion is higher in WT (p=0.0075) and in MU (p=0.0039).
786	  - claim: supp5c-female-stranger-ag-investigation
787	    agrees: true
788	    outcome: reproduced
789	    reason: WT lower at stranger, Sidak p=0.030; MU p=1.0.
790	  - claim: supp5e-g-female-non-ag-activity-reunion
791	    agrees: true
[... 199 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'EOF'
import json
nb=json.load(open('reproduce_long_2026.ipynb'))
cells=nb['cells']
print(len(cells))
out=[]
for i,c in enumerate(cells):
    src=''.join(c['source'])
    out.append(f"\n##### CELL {i} [{c['cell_type']}] tags={c.get('metadata',{}).get('tags')}\n{src}")
    if c['cell_type']=='code':
        for o in c.get('outputs',[]):
            if 'text' in o: out.append('---OUT---\n'+''.join(o['text']))
            elif 'data' in o:
                d=o['data']
                if 'text/plain' in d: out.append('---OUT(data)---\n'+''.join(d['text/plain']))
            elif o.get('output_type')=='error': out.append('---ERR---\n'+o.get('ename','')+o.get('evalue',''))
open('/tmp/claude/nb.txt','w').write('\n'.join(out)) if False else None
import os
p=os.environ.get('TMPDIR','/tmp/claude')+'/nb.txt'
open(p,'w').write('\n'.join(out)); print(p)
EOF
wc -l $TMPDIR/nb.txt
```

```
172
/tmp/claude-1001/nb.txt
3270 /tmp/claude-1001/nb.txt
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "limit": 700
}
```

```
1	
2	##### CELL 0 [markdown] tags=None
3	# Long, Hughes, Kumar et al. (2026) on DANDI:001700
4	
5	Paper: Long, Hughes, Kumar et al. (2026), "Loss of oxytocin receptor function disrupts neural signatures of pair bonding and fidelity in the nucleus accumbens", Nature Communications, doi:10.1038/s41467-026-76876-8.
6	
7	Dataset: DANDI:001700, version 0.260729.2330 (doi:10.48324/dandi.001700/0.260729.2330). The paper cites the dandiset without a version; 0.260729.2330 is its only published version, and the draft has the same 494 assets, so it is pinned.
8	
9	Text: the claims file was written from the version of record (Europe PMC JATS) and its Methods, without the supplement. This attempt also read Supplementary File 1 (the workbook `MOESM4`, with the per-test statistics and the table of animals used, "Voles utilized"), which is under `paper/`, and took method details from it where the claims file left them open; each is cited where it is used.
10	
11	Each NWB file is one assay of one focal vole: the processed Delta F/F (`processing/ophys/dFF`), the raw photoreceiver channels, the behavior video timestamps, the hand-scored behavior (`intervals/raw_manual_behavior_annotations`) and the assay metadata. The analysis uses the processed Delta F/F, the annotations, the video timestamps and, for one claim, the raw tdTomato channel.
12	
13	One correction is applied to all analyses: the annotations are BORIS media times at an assumed 20 frames/s, not times on the photometry clock; they are converted to the timestamp of their video frame as the paper's code does (`getInterpTimes.m`). Without it the behavior and the neural signal drift apart by 9 to 121 s by the end of a session (finding-clock).
14	
15	| Claim | Tested or blocked |
16	|---|---|
17	| `dataset-groups-link` | Tested |
18	| `fig1f-social-time-sex-by-genotype` | Tested |
19	| `fig1g-i-behaviors-sex-by-genotype` | Tested |
20	| `fig1j-contact-breakdown` | Tested |
[... 680 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 700,
 "limit": 700
}
```

```
700	FMU    160   1.85 -1.57  16.55   160  -14.14 -1097.89  1484.60
701	FWT    268   2.94 -1.86  15.52   268  156.00  -953.61  1820.22
702	MMU    259   2.39 -1.85  16.58   259  107.61  -844.89  2050.53
703	MWT    219   2.50 -1.24  13.22   219  115.06 -1023.10  1294.30
704	--- peak_bc
705	      term      F  df1  df2      p
706	       sex 0.9280    1  902 0.3356
707	      geno 1.6526    1  902 0.1989
708	sex x geno 5.7619    1  902 0.0166
709	  a   b  n_a  n_b  med_a  med_b      p  p_sidak
710	FWT FMU  268  160 1.6422 1.4582 0.0210   0.0813
711	MWT MMU  219  259 1.5727 1.5548 0.3841   0.8561
712	FWT MWT  268  219 1.6422 1.5727 0.2291   0.6469
713	FMU MMU  160  259 1.4582 1.5548 0.0366   0.1386
714	--- auc_bc
715	      term      F  df1  df2      p
716	       sex 0.7952    1  902 0.3728
717	      geno 1.3310    1  902 0.2489
718	sex x geno 7.7532    1  902 0.0055
719	  a   b  n_a  n_b   med_a   med_b      p  p_sidak
[... 680 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 291,312p long-2026.yaml; sed -n 382,420p long-2026.yaml; sed -n 1055,1130p long-2026.yaml
```

```
- id: survival-auc-predicts-latency-wt-males
  statement: In a mixed effects survival regression, NAc AUC during a sniff-initiated bout
    interacts with sex and genotype in predicting the latency to the next bout; higher AUC
    predicts longer latencies in WT but not Oxtr 1-/- males, and no relationship is found in
    females.
  source: Results, Loss of Oxtr sex-specifically alters NAc neural responses, paragraph 5
  quote: We found a significant sex by genotype by AUC interaction (see Supplementary Data 1
    "Statistics"). Post hoc analyses revealed that increased AUC of NAc calcium activity
    significantly predicted longer latencies in WT, but not Oxtr 1−/− , males. No relationship
    between activity and latency to next behavior was identified in females.
  criterion: As the Methods (Survival regressions) state. Per sniff-initiated bout of the
    introduction, the Box-Cox transformed AUC (outliers removed as in the neural method) and the
    latency to the next social bout; a mixed effects Cox regression of latency on sex x genotype
    x AUC with vole as random effect; when the three-way term has p < 0.05, a model per sex of
    genotype x AUC, and when that term is significant, a model per genotype of AUC, Sidak
    corrected. Reproduced when the three-way term has p < 0.05, the WT male AUC term has
    corrected p < 0.05 with longer latency (hazard ratio below 1) and the MU male term does not.
    The R code is not released and Supplementary Data 1 is missing, so open are which bouts are
    "initiated by sniffing" (readings (a) AG sniff onsets, the traces of Figure 1n; (b) AG and
    non-AG sniff onsets) and how latency is measured (readings (i) from bout onset to the next
[... 117 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 1400,
 "limit": 650
}
```

```
1400	         Mount_n  64.0000  21.5000    NaN      NaN    NaN 0.1384 0.7183  0.5288      0.5227      0.5337
1401	  Intromission_n   0.0000   0.0000    NaN      NaN    NaN 0.5666 0.7720  0.6359      0.6359      0.6507
1402	   Investigate_n 130.0000 104.0000    NaN      NaN    NaN 0.7067 0.5963  0.6283      0.6192      0.6283
1403	         Sniff_n  61.0000  41.0000    NaN      NaN    NaN 0.9003 0.2005  0.2996      0.2996      0.3125
1404	        Huddle_n 120.5000  79.5000    NaN      NaN    NaN 0.0397 0.0306  0.0826      0.0774      0.0852
1405	         n_bouts  81.0000  63.5000    NaN      NaN    NaN 0.1634 0.3543  0.3510      0.3510      0.3670
1406	
1407	
1408	##### CELL 67 [markdown] tags=None
1409	**Result: not reproduced.** No percent-time measure differs (t test p = 0.38 to 0.82), but the generalized Poisson GLM, the criterion's test for counts, finds fewer side-by-side events in MU females (median 79.5 against 120.5, p = 0.040); the other counts have p = 0.14 to 0.90. The variants agree in part: the negative binomial GLM gives p = 0.031 for that count, the permutation test p = 0.083 (0.077 to 0.085 over five seeds). Supplementary File 1 tests only the numbers of social bouts and of mating bouts, not this count.
1410	
1411	##### CELL 68 [markdown] tags=None
1412	### `supp6g-l-mounting-activity-decrease`
1413	
1414	> During mounting attempts, female NAc activity gradually falls below baseline, more so in attempts that proceed to intromission than in those that do not.
1415	
1416	Source: Results, Loss of Oxtr modulates neural and behavioral responses to novel males, paragraph 3; Supplementary Fig. 6g to 6l.
1417	
1418	Mount onsets are run with and without the 2 s clear baseline; a mount is followed by intromission when the next scored behavior is an intromission.
1419	
[... 630 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 2049,
 "limit": 650
}
```

```
2049	             50%    0.800   0.951
2050	             75%    0.983   0.984
2051	             max    0.998   0.999
2052	
2053	---OUT---
2054	social_index seed +0: EMD = 0.6602, p = 0.0131
2055	
2056	---OUT---
2057	social_index seed +1000: EMD = 0.6602, p = 0.0132
2058	
2059	---OUT---
2060	social_index seed +2000: EMD = 0.6602, p = 0.0124
2061	
2062	---OUT---
2063	social_index seed +3000: EMD = 0.6602, p = 0.0130
2064	
2065	---OUT---
2066	social_index seed +4000: EMD = 0.6602, p = 0.0127
2067	
2068	---OUT---
[... 630 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 2699,
 "limit": 600
}
```

```
2699	---OUT---
2700	      Huddle_pct        Huddle_n        sbs_bout_p95       
2701	            mean median     mean median         mean median
2702	grp                                                        
2703	PPref       8.74   8.96    66.67   78.0         6.79   6.09
2704	SPref      19.67  22.15    79.67   89.0        18.99  18.67
2705	WT          6.19   6.48    42.80   36.0         9.46   7.99
2706	
2707	---OUT---
2708	seed +0: permutation F = 8.633, p = 0.0059; WT-PPref p 0.4592 Sidak 0.8418; WT-SPref p 0.0057 Sidak 0.0170; PPref-SPref p 0.1015 Sidak 0.2746
2709	
2710	---OUT---
2711	seed +1000: permutation F = 8.633, p = 0.0063; WT-PPref p 0.4555 Sidak 0.8386; WT-SPref p 0.0059 Sidak 0.0176; PPref-SPref p 0.1038 Sidak 0.2802
2712	
2713	---OUT---
2714	seed +2000: permutation F = 8.633, p = 0.0059; WT-PPref p 0.4535 Sidak 0.8368; WT-SPref p 0.0065 Sidak 0.0194; PPref-SPref p 0.0957 Sidak 0.2605
2715	
2716	---OUT---
2717	seed +3000: permutation F = 8.633, p = 0.0066; WT-PPref p 0.4500 Sidak 0.8336; WT-SPref p 0.0061 Sidak 0.0182; PPref-SPref p 0.0992 Sidak 0.2691
2718	
[... 553 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "assumed" long-2026-01.yaml; grep -n "pa_all" reproduce_long_2026.ipynb | head; grep -n "def coxme" -A60 voles.py | head -120
```

```
267:  assumed: true
641:    clock. They equal the BORIS scoring times, media time at an assumed 20 frames/s, while the video frames,
688:def coxme(X, time, event, group, theta=None):
689-    """Cox regression with a normal random intercept per group (frailty b_g ~ N(0, theta)), fit as
690-    R's coxme does: the penalized partial likelihood is maximized over the fixed and random
691-    effects for a given theta, and theta maximizes its Laplace approximation of the integrated
692-    partial likelihood, PPL - log det(I + theta H_bb) / 2. Ties by Breslow's method (coxme uses
693-    Efron's; the latencies here are times in seconds and rarely tie). Wald z for the fixed
694-    effects from the inverse of the penalized information. An implementation of the paper's
695-    model (Methods, Survival regressions: mixed effects Cox regression, R coxme), written here
696-    because R is not in the entry's environment."""
697-    from scipy.optimize import minimize_scalar
698-    X = np.asarray(X, float)
699-    levels, gi = np.unique(np.asarray(group), return_inverse=True)
700-    Z = np.zeros((len(gi), len(levels)))
701-    Z[np.arange(len(gi)), gi] = 1.0
702-    W = np.hstack([X, Z])
703-    p, q = X.shape[1], Z.shape[1]
704-    time, event = np.asarray(time, float), np.asarray(event, int)
705-
[... 43 more lines not kept]
```

**Agent**

**Round-2 verification: Long, Hughes, Kumar et al. (2026) on DANDI:001700 (0.260729.2330)**

The claims file has 50 claims. The attempt record has 50 outcomes: 30 reproduced, 9 partially reproduced, 10 not reproduced and 1 blocked. One outcome is marked `assumed: true` (supp6g-l). The README and the notebook's summary table give the same counts.

**1. Outcomes**

I agree with all 50 outcomes as each claim's criterion defines them. The ones that changed since round 1, or still need a caveat:

- **survival-auc-predicts-latency-wt-males, not_reproduced: agree.** This was blocked in round 1. The helper's `coxme` gives a three-way z of −1.28 to −0.14 (p 0.20 to 0.89) under all four readings. The vole-stratified Cox model gives p 0.46 to 0.80 (cell 46). The paper reports z = −3.03. Caveats: the helper is validated only against PHReg with the variance fixed near 0 and by recovering a known variance (0.413 against a sample variance of 0.435), not against R, and it uses Breslow ties where coxme uses Efron. The gap from −3.03 is too large for either caveat to close.
- **supp6g-l, reproduced (assumed): agree. The assumption is stated and reasonable.** Reading (A) gives exactly the legend's 26/3 and 16/3 traces/voles with intromission, and 237/247 against 233/244 without (cell 69). Reading (B) gives the same outcome. Only the 2 s rule at 0 to 2 s fails (p = 0.30), and the trace counts argue against that rule.
- **supp11y-bb, not_reproduced: agree.** The criterion has no partial clause, and the WT stranger regressions have p = 0.034 and 0.0098 (cell 157).
- **supp12a-e, blocked: agree.** The criterion's own clause blocks the claim, and a reader has been asked.
- **supp12f-m, not_reproduced: agree under the criterion.** The last significant point is 73.0 s with the constant taken from the data, and 87.8 s with the paper's 0.0237 (cell 166). It is close to the edge: 87.8 s is about 2 s short of 90. See item 3 for a reading question in the claims file.
- **supp6 and supp8, not_reproduced: agree under the criterion's generalized Poisson GLM, but both are fragile.**
  - supp8 rests only on that GLM. The negative binomial GLM gives p = 0.81 and 0.29, and the permutation test 0.80 and 0.25 (cell 98).
  - In supp6 the negative binomial GLM agrees (p = 0.031), but the permutation test does not (p = 0.083) (cell 66).
- **fig2i-k, fig2l-n and supp9c-f: agree under the Methods filter.** This depends on the reader's answer about the filter (item 3).

**2. Sentences the printed outputs do not support**

- **Cell 84 (fig2d-e Result). Most of the numbers do not match cell 83's output:**
  - "genotype by chamber term … p = 0.70": the output is z = −0.471, p = 0.6378.
  - "mean 13.8 against 14.7": the output is MU stranger 15.2, MU partner 16.2.
  - "Sidak p = 0.999": the output is 0.998.
  - "EMD is 0.092 with permutation p = 0.525 (0.525 to 0.534…)": the output is EMD 0.0939, p 0.5372 to 0.5416.
  - "The supplement's test … gives p = 0.17": the output is 0.1865.
  
  The attempt record's fig2d-e notes repeat these numbers ("MU 14.7, 13.8", "z = -0.38, p = 0.70", "EMD 0.092, p = 0.525 to 0.534", "p = 0.17"). They also give MU's median index as 0.071, where the output is 0.067. The outcome does not change.
- **Cell 87 (supp7c Result).** "the generalized Poisson GLM gives fewer in MU (p = 0.0022)": cell 86 prints p = 0.0055. The attempt record's supp7c notes also say "GLM p = 0.0022".
- **Finding 1's statement.** "by 9 to 42 s at the end of an introduction": cell 9 prints 13.87 to 42.24 s for the introduction. 9 s is the minimum in reunion and sociability.
- **Cells 3 and 8.** These say the frames were taken "at about 19.85 frames/s". Cell 4 prints 19.43 to 19.85.
- **README.** It says the per-sample assay-start tests take "about 6 minutes"; cell 166 prints 479 s.
- **Summary (cell 171).** "rebuilds the paper's trace counts to within a few traces" overstates the match. Fig. 3f-h is 946/1210 against 1193 and 932, and the Fig. 2i-k code filter is 197 against 182.

I checked every other Result sentence, the Summary, the README and the attempt record's notes against the outputs, and they agree. The record's `verifications` block gives my round-1 reasons verbatim, and each `agrees` flag matches my round-1 outcomes.

**3. Round-1 points**

- **Resolved:**
  - 2: rest, now blocked, with the legend's reading run as a variant.
  - 3: tdTomato. The paper's demodulation is used; rebuilt AG peaks correlate with the stored dFF at r = 0.993. Strikes from the stranger-rejection assay were added (ratio 0.455).
  - 4: mount split.
  - 6: every sample is now tested.
  - 7: the degenerate strike GLM is now printed as such.
  - 11: cell 0.
  - 12: `pa_all` has been removed.
  - Section C items now run: survival model, count-test variants, demodulation check.
- **Unchanged and noted:** 8 (Sidak post hoc tests use separate t tests; the deviation says so) and 9 (Markov intervention states). Neither bears on a conclusion.
- **Still bearing on a conclusion:**
  - **Problem 1, chamber-transition filter.** The paper's counts fit the code's filter, under which fig2i-k reproduces. This is with a reader.
  - **Problem 5, generalized Poisson GLM.** supp6 and supp8 rest on a test that rejected at 8 to 10% under a simulated null. Also, Supplementary File 1 tests only bout numbers. The claims file's criteria add per-behavior counts the paper did not test, which I report as a place where it goes beyond the paper.
  - **Problems 2 and 3.** Resolved in the attempt, but the claims-file misreadings themselves are still open with the reader.
  - **New: supp12f-m.** The claims file turns "decayed to pre-assay levels within roughly 100 s" into "last significant point within 100 ± 10 s". A decay by 73 s is arguably "within" 100 s, so this reading decides the outcome.
  - **New: demodulation check.** The rebuilt whole-session dFF has r as low as −0.89 for one session; only 18 of 37 are above 0.99 (cell 169). The peak-level check holds, and the tdTomato channel does not depend on that fit, so the outcome stands.

**4. Critical findings**

- **Finding 1 (clock), cell 9.**
  - What the output shows: the annotation-to-frame offset grows to 42 s in introductions and 121 s in PPTs, and the WT-female AG response is 0.075 z with the stored times against 1.375 z with frame times. Cell 6 confirms the conversion: true onsets beat shifted ones in 32 of 37 sessions.
  - What it does not show: the frame rate and first-frame times are printed in cell 4, not cell 9. No output shows that the annotations "equal the BORIS scoring times", because the BORIS files are never loaded. The 9 s lower bound is wrong (item 2).
  - Version: shown in 0.260729.2330, the only version named; no `fixed_in`.
  - Rating: `critical` is right (signals on different clocks).
- **Finding 2 (duplicates), cell 11.**
  - What the output shows: six `obj-` pairs, five identical, and V9936 with dFF lengths of 120793 and 69630.
  - Rating: `critical` is right (one session deposited as two). Only the three PPT pairs enter the paper's analyses.
  - Version: shown in 0.260729.2330; no `fixed_in`.
- **Finding 3 (V6413 split PPT), cell 13, rated `minor`.** I would rate it `critical`. One session is deposited as two files, and each file's metadata gives a 10800 s duration when the parts cover 6315 s and 2909 s. Per-file percent-time measures come out wrong, and nothing links the two files.

## End of run

14 turns, 3 minutes, $1.93 at API prices, result: success.
