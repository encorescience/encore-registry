# novak-2019 · verifier-1 · run 46483827204

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la; ls paper docs 2>/dev/null
```

```
Exit code 2
total 180
drwxr-xr-x 6 runner runner    4096 Nov 30 18:31 .
drwxr-xr-x 8 runner runner    4096 Nov 30 18:31 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Nov 30 18:23 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Nov 30 18:23 .bashrc
drwxr-xr-x 5 runner runner    4096 Nov 30 18:31 .claude
-rw-r--r-- 1 runner runner       0 Nov 30 18:31 .env
-rw-r--r-- 1 runner runner       0 Nov 30 18:31 .env.development
-rw-r--r-- 1 runner runner       0 Nov 30 18:31 .env.development.local
-rw-r--r-- 1 runner runner       0 Nov 30 18:31 .env.local
-rw-r--r-- 1 runner runner       0 Nov 30 18:31 .env.production
-rw-r--r-- 1 runner runner       0 Nov 30 18:31 .env.production.local
-rw-r--r-- 1 runner runner       0 Nov 30 18:31 .env.test
-rw-r--r-- 1 runner runner       0 Nov 30 18:31 .env.test.local
drwx------ 2 runner runner    4096 Nov 30 18:31 .git
crw-rw-rw- 1 nobody nogroup   1, 3 Nov 30 18:23 .gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Nov 30 18:23 .github
-rw-r--r-- 1 runner runner       0 Nov 30 18:31 .gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Nov 30 18:23 .idea
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
cat novak-2019.yaml
```

```
<persisted-output>
Output too large (37.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/b43de3c9-982a-4ff0-a880-de4d798c4ec9/tool-results/b32xj988m.txt

Preview (first 2KB):
# Claims for Novak, Pimentel Maldonado, Novak (2019), PLoS ONE, on PhysioNet inipdmsa.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-11-30, protocol pilot-20 (docs/protocol.md, Reader).
#
# Text read: the version of record, open access, as JATS from Europe PMC (PMC6483338),
# flattened to paper/10.1371-journal.pone.0214364.txt. It holds the main text, the Methods,
# Table 1 and Table 2. The supplement is a CONSORT checklist (S1) and the study protocol
# (Protocol.docx); neither holds results, and neither was in the text read. The paper links
# no analysis code. The analyses were run in JMP 13 (Methods, Statistical analysis).
#
# The data the paper used. A single-center, double-blinded, placebo-controlled parallel pilot
# trial of 40 IU intranasal insulin (INI, Novolin R) or sterile saline, once daily for four
# weeks, in patients with Parkinson disease (PD), one of them also with probable multiple
# system atrophy (MSA). 21 patients contacted, 16 consented, 15 randomized (9 INI, 6 placebo),
# one INI subject excluded for an unrelated adverse event, 14 analysed (8 INI with two women,
# 6 placebo with three women). Two assessment sessions per subject, baseline and post-treatment
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat inipd.py
```

```
"""Loading and tests for PhysioNet inipdmsa version 1.0, the data of Novak, Pimentel Maldonado and
Novak (2019), PLoS ONE 14(4) e0214364, doi:10.1371/journal.pone.0214364.

The project holds two tables, one row per subject: PD-Table1.csv (group, demographics, vital signs,
glucose, the four meter walk, MoCA, BDI, Hoehn and Yahr, verbal fluency) and PD-Table2.csv (UPDRS
parts I to III and the bradykinesia score, baseline and post-treatment), with Data_Dictionary.csv.
They are read whole from https://physionet.org/files/inipdmsa/1.0/ into memory and each is checked
against the SHA-256 of the version's SHA256SUMS.txt. Nothing is written to disk.

PD-Table1.csv repeats column names (SBP, DBP and HR twice), and its columns fall in three blocks,
which the dictionary does not describe. `TABLE1_COLUMNS` names them by position:

- `pre1_*`, columns 15 to 22: SBP, DBP, HR, the walk, MoCA and glucose, after the first
  "Pre-Post" column (all "Pre").
- `pre2_*`, columns 23 to 38: SBP, DBP, HR, BMI, the walk with gait speed, Hoehn and Yahr (`HnH`),
  PGI-I, BDI, MoCA and the F, A, S words and FAS total.
- `post_*`, columns 40 to 52, after the second "Pre-Post" column (all "Post"): glucose, MoCA, the
  walk with gait speed, Hoehn and Yahr, PGI-I, BDI and verbal fluency. There are no post-treatment
  SBP, DBP, HR or weight.

[... 190 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/b43de3c9-982a-4ff0-a880-de4d798c4ec9/tool-results/b32xj988m.txt"
}
```

```
1	# Claims for Novak, Pimentel Maldonado, Novak (2019), PLoS ONE, on PhysioNet inipdmsa.
2	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
3	# 2026-11-30, protocol pilot-20 (docs/protocol.md, Reader).
4	#
5	# Text read: the version of record, open access, as JATS from Europe PMC (PMC6483338),
6	# flattened to paper/10.1371-journal.pone.0214364.txt. It holds the main text, the Methods,
7	# Table 1 and Table 2. The supplement is a CONSORT checklist (S1) and the study protocol
8	# (Protocol.docx); neither holds results, and neither was in the text read. The paper links
9	# no analysis code. The analyses were run in JMP 13 (Methods, Statistical analysis).
10	#
11	# The data the paper used. A single-center, double-blinded, placebo-controlled parallel pilot
12	# trial of 40 IU intranasal insulin (INI, Novolin R) or sterile saline, once daily for four
13	# weeks, in patients with Parkinson disease (PD), one of them also with probable multiple
14	# system atrophy (MSA). 21 patients contacted, 16 consented, 15 randomized (9 INI, 6 placebo),
15	# one INI subject excluded for an unrelated adverse event, 14 analysed (8 INI with two women,
16	# 6 placebo with three women). Two assessment sessions per subject, baseline and post-treatment
17	# (end of the four weeks), on usual medications. Measured variables: verbal fluency (F, A, S
18	# word counts and FAS total), MoCA, BDI, modified Hoehn and Yahr (HY), MDS-UPDRS parts I, II
19	# and III, a bradykinesia score, a four meter walk (walk duration, number of steps, average
20	# stride length in inches, gait speed), fasting plasma glucose, heart rate, systolic and
[... 830 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json
nb=json.load(open('reproduce_novak_2019.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f'=== [{i}] {c[\"cell_type\"]}')
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: print('--OUT--'); print(''.join(o['text']))
        elif 'data' in o:
            d=o['data']; print('--OUT--'); print(''.join(d.get('text/plain','')))
        elif o.get('output_type')=='error': print('--ERR--', o['ename'], o['evalue'])
" > $TMPDIR/nb.txt; wc -l $TMPDIR/nb.txt
```

```
1133 /tmp/claude-1001/nb.txt
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt"
}
```

```
1	=== [0] markdown
2	# Reproducing Novak, Pimentel Maldonado and Novak (2019) from PhysioNet inipdmsa 1.0
3	
4	**Paper.** Novak P, Pimentel Maldonado DA, Novak V (2019). Safety and preliminary efficacy of
5	intranasal insulin for cognitive impairment in Parkinson disease and multiple system atrophy: A
6	double-blinded placebo-controlled pilot study. *PLoS ONE* 14(4): e0214364.
7	[doi:10.1371/journal.pone.0214364](https://doi.org/10.1371/journal.pone.0214364). The claims file
8	(`claims/novak-2019.yaml`) was written from the version of record, open access (PMC6483338), with
9	Table 1 and Table 2; the supplement holds the CONSORT checklist and the study protocol, no results.
10	The paper links no analysis code (JMP 13).
11	
12	**Dataset.** [PhysioNet inipdmsa](https://physionet.org/content/inipdmsa/1.0/), version 1.0,
13	[doi:10.13026/bn1x-my19](https://doi.org/10.13026/bn1x-my19), open access. Version 1.0 is pinned
14	because it is the only published version, and the one the paper's data statement points to
15	(`alpha.physionet.org/content/inipdmsa/1/`). The files are read whole from
16	`https://physionet.org/files/inipdmsa/1.0/` into memory and checked against the version's
17	`SHA256SUMS.txt`:
18	
19	| File | SHA-256 |
20	|---|---|
[... 732 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 753
}
```

```
753	for name in ("M1", "M2", "M3"):
754	    ok = table2.loc["S words", f"{name} p"] < 0.05 and (table2.loc[["F words", "A words"], f"{name} p"] >= 0.05).all()
755	    print(f"{name}: S p < 0.05 and F, A p >= 0.05: {bool(ok)}")
756	print("\nDirection of change (post minus baseline mean):", {m: (round(table2.loc[m, 'INI post'] - table2.loc[m, 'INI base'], 2),
757	      round(table2.loc[m, 'pla post'] - table2.loc[m, 'pla base'], 2)) for m in letters}, "(INI, placebo)")
758	--OUT--
759	                            quantity  measured  paper  tolerance verdict
760	          S words baseline, INI mean    14.125   14.1       1.41  within
761	    S words post-treatment, INI mean    15.375   15.4       1.54  within
762	      S words baseline, placebo mean    11.333   11.3       1.13  within
763	S words post-treatment, placebo mean    12.000   12.0       1.20  within
764	          F words baseline, INI mean    13.250   13.3       1.33  within
765	    F words post-treatment, INI mean    13.625   13.6       1.36  within
766	      F words baseline, placebo mean    11.667   11.7       1.17  within
767	F words post-treatment, placebo mean    10.333   10.3       1.03  within
768	          A words baseline, INI mean    11.375   11.4       1.14  within
769	    A words post-treatment, INI mean    12.000   12.0       1.20  within
770	      A words baseline, placebo mean     9.833    9.8       0.98  within
771	A words post-treatment, placebo mean     8.500    8.5       0.85  within
772	
[... 362 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; wc -c *.txt; grep -n -i -E "SBP|systolic|heart rate|HR|weight|glucose" *.txt | head -50
```

```
29426 10.1371-journal.pone.0214364.txt
11:Parkinson disease (PD) is associated with cognitive impairment. We aimed to determine the effects of intranasal insulin (INI) on cognition and motor performance in PD. This was a proof of concept, randomized, double-blinded, placebo-controlled trial evaluating the effects of 40 international units (IU) of insulin or saline once daily for four weeks on cognitive and functional performance. Of 16 subjects enrolled, eight in the INI group and six in the placebo group completed verbal fluency (FAS), Unified Parkinson Disease Scale (UPDRS), and modified Hoehn and Yahr scale (HY, PD severity) at baseline and post-treatment and were included in the analyses. After treatment, the INI group had a better total FAS score (p = 0.02) (41 ± 8.2 vs. 30.8 ± 7.1, mean ±SD, p = 0.02) compared to the placebo group. The INI group also had improved HY (p = 0.04) and UPDRS-Motor (Part III) (p = 0.02) scores when compared to baseline. One INI treated patient with multiple system atrophy (MSA) remained stable and did not show disease progression. The placebo group had no change. INI administration was well tolerated and there were no hypoglycemic episodes or serious study related adverse events or medications interactions. INI is safe in PD and MSA patients and may provide clinically relevant functional improvement. Larger studies are warranted to determine the INI effect in treatment of cognitive and motor impairment in Parkinson disease.
21:Insulin plays a key role in glucose metabolism in the brain where it exerts important neuromodulatory, neurotrophic, and neuroprotective effects [ 17 ]. Intranasal insulin (INI) administration acutely increased resting-state functional connectivity between hippocampal and DMN regions in patients with type 2 diabetes without affecting serum glucose [ 18 ]. INI improved verbal and visuospatial memory in older diabetic and healthy adults, likely via regional vasodilatation in the anterior cerebral circulation [ 1
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 230,506p paper/10.1371-journal.pone.0214364.txt | grep -v '^$' | paste -sd'|' | sed 's/|/ | /g' | fold -w 4000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 100,232p paper/10.1371-journal.pone.0214364.txt | grep -v '^$' | paste -sd'|' | sed 's/|/ | /g'; grep -n -i -E "power|effect size|Cohen|MANOVA|JMP|Kolmogorov|gait speed|four meter|stride" paper/10.1371-journal.pone.0214364.txt | cut -c1-600
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -s https://physionet.org/files/inipdmsa/1.0/SHA256SUMS.txt; echo ---; curl -s "https://physionet.org/api/v1/project/published/inipdmsa/1.0/" | head -c 3000
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd  && python3 -c "
import numpy as np, pandas as pd, inipd
from scipy import stats
import statsmodels.formula.api as smf
rng=np.random.default_rng(0)
n=14
df=pd.DataFrame({'group':[1]*8+[0]*6,'age':rng.normal(60,8,n)})
df['b']=rng.normal(30,5,n)+3*df.group; df['p']=df.b+rng.normal(0,3,n)+2*df.group
r=inipd.between_group_readings(df,'b','p')
# M1 cross-check via long-format OLS with subject-level sum
s=(df.b+df.p); f=smf.ols('s~group+age',df.assign(s=s)).fit(); print(r['M1']['p'], f.pvalues['group'])
d=df.p-df.b; print(r['M2']['p'], smf.ols('d~group+age',df.assign(d=d)).fit().pvalues['group'])
x=df.p[df.group==1].values; y=df.p[df.group==0].values
print(inipd.cohens_d(x,y))
sp=np.sqrt(((7)*x.var(ddof=1)+5*y.var(ddof=1))/12); print((x.mean()-y.mean())/sp)
print(inipd.chi2_readings(np.array([[6,2],[3,3]])))
"
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    import numpy as np, pandas as pd, inipd
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
cd  && (which uv pip3; ls ~/.venv* 2>/dev/null; python3 -m pip --version) 2>&1 | head
```

```
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
/opt/hostedtoolcache/Python/3.13.18/x64/bin/pip3
pip 26.3 from /opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/pip (python 3.13)
```

**Agent calls Bash**

```bash
uv run --no-project -q --with numpy,pandas,scipy,statsmodels,fsspec python -c "
import numpy as np, pandas as pd, inipd
import statsmodels.formula.api as smf
rng=np.random.default_rng(0)
n=14
df=pd.DataFrame({'group':[1]*8+[0]*6,'age':rng.normal(60,8,n)})
df['b']=rng.normal(30,5,n)+3*df.group; df['p']=df.b+rng.normal(0,3,n)+2*df.group
r=inipd.between_group_readings(df,'b','p')
s=(df.b+df.p); print(r['M1']['p'], smf.ols('s~group+age',df.assign(s=s)).fit().pvalues['group'])
d=df.p-df.b; print(r['M2']['p'], smf.ols('d~group+age',df.assign(d=d)).fit().pvalues['group'])
x=df.p[df.group==1].values; y=df.p[df.group==0].values
print(inipd.cohens_d(x,y))
sp=np.sqrt((7*x.var(ddof=1)+5*y.var(ddof=1))/12); print((x.mean()-y.mean())/sp, (x.mean()-y.mean())/y.std(ddof=1))
print(inipd.chi2_readings(np.array([[6,2],[3,3]])))
print(inipd.ks_readings([1,2,3,np.nan],[4,5,6]))
"
```

```
0.6865606208290818 0.6865606208290818
0.24903947099343668 0.24903947099343668
{'a_pooled_df': np.float64(0.8358433518379812), 'b_mean_of_sds': np.float64(0.8350540635086192), 'c_placebo_sd': np.float64(0.8302694170989876)}
0.8358433518379812 0.8302694170989876
{'pearson': np.float64(0.3339982558219952), 'pearson_corrected': np.float64(0.687287949348002), 'likelihood_ratio': np.float64(0.33381138781118136), 'likelihood_ratio_corrected': np.float64(0.6877952411731274)}
{'exact': np.float64(0.09999999999999999), 'asymptotic': np.float64(0.0)}
```

**Agent**

**A. Outcomes**

| Claim | Outcome | Reason |
|---|---|---|
| participant-flow | reproduced | Cell 19: 9 randomized to INI, 6 to placebo and 14 analysed, all exact. The 16 dataset rows match the 16 who consented; the 21 contacted cannot be tested. |
| medications | blocked (data_missing) | The archive (SHA256SUMS.txt) holds only PD-Table1/2, the data dictionary, LICENSE and 15 reference PDFs. No column in either table records medication. |
| table1-demographics | not_reproduced | Cell 21: 13 of 14 values are within tolerance. Placebo disease duration is 5.17 against 4.6 (tolerance 0.46; SD 2.0 against 1.7). The claims file removed partial-reproduction rules. Levodopa equivalent dose is not in the dataset. |
| table1-groups-similar | reproduced | Cell 23: the smallest p across every KS and chi-squared reading is 0.278. Sex (0.334) and race (likelihood-ratio 0.278) match the printed p. The KS p values (0.46–0.66) do not match the printed 0.59/0.67/0.72. Levodopa equivalent dose cannot be tested. |
| baseline-outcomes-similar | not_reproduced | Cell 29: all eight means are within tolerance. FAS fails on both readings the criterion allows: M1 p = 0.021, and baseline alone with age p = 0.041 (0.037 without age, Welch 0.026). Only M2 gives p ≥ 0.05 for all four, and M2 tests change, not baseline. |
| fas-total-ini-better-than-placebo | reproduced | Cell 31: under the adopted M1, p = 0.0214 (printed 0.02). The four means are within tolerance, INI rises by 2.25 and placebo falls by 2.0. Under M2, p = 0.27, which would make it partial (see B1). |
| fas-percent-change | reproduced | Cell 33, reading (a): INI 5.81% (5.6 ± 0.56) and placebo −6.09%, within tolerance of both −6.5 and −6.4. |
| fas-letters | reproduced | Cells 25/35: under M1, S p = 0.025, F 0.090, A 0.083, and all 12 means are within tolerance. In the data the placebo F and A means fall, against the paper's sentence; the criterion does not judge that. |
| fas-within-group-unchanged | reproduced | Cell 37: paired p = 0.370 (INI) and 0.491 (placebo), identical to the printed values. |
| fas-effect-size | reproduced | Cell 39: d = 1.306 (pooled SD) and 1.325 (mean of SDs), both within 1.33 ± 0.133. |
| fas-within-normal-range | reproduced | Cell 41: all four group means lie in 24.8–52.2 (reading a); 27 of 28 subject scores do (reading b). |
| hy-decreased-ini | reproduced | Cell 43: 2.625 to 2.000, paired p = 0.0383. |
| hy-placebo-unchanged | reproduced | Cell 45: means equal, p = 1.000. |
| hy-between-groups-no-difference | reproduced | Cell 47: M1 0.673, M2 0.114, M3 0.215, all ≥ 0.05. No reading reproduces the printed 0.91. |
| updrs3-decreased-ini | reproduced | Cell 49: 31.5 to 25.625, p = 0.022. |
| updrs3-placebo-unchanged | reproduced | Cell 51: means within tolerance, p = 0.824 ≥ 0.05. The printed p is 0.27 (see B3). |
| updrs1-trend-ini | reproduced | Cell 53: 9.625 to 8.125, p = 0.072 (printed 0.07). |
| bradykinesia-trend-ini | reproduced | Cell 55: 13.125 to 10.25 from the recorded score (reading a), p = 0.087 (printed 0.08). |
| updrs-between-groups-no-difference | reproduced | Cell 57: M1 gives 0.183, 0.890 and 0.755, matching the printed values; every reading is ≥ 0.05. |
| moca-bdi-no-difference | reproduced | Cell 59: M1 MoCA 0.205 and BDI 0.200, all readings ≥ 0.05, and the four post-treatment means are within tolerance. |
| gait-unchanged | reproduced | Cell 61: the smallest p over the six paired tests and M1–M3 is 0.105, and the baseline means are within tolerance under gait-speed reading (a). "Within normal limits" is not judged, as the criterion says. |
| vitals-unchanged | blocked (data_missing) | The archive has no post-treatment SBP, DBP or HR (cells 3/11; checked against the file list and the column list). Glucose, 2 of the 8 tests, can be tested and holds (cell 63): p = 0.055 (INI) and 0.446 (placebo), with the means within tolerance. |
| msa-case-stable | reproduced | Cell 65: 16 of 16 values match exactly for the INI subject with MSA. The dataset codes this subject as a man, while the paper says female (cell 16). |
| safety-no-hypoglycemia | blocked (data_missing) | The archive holds no adverse event records, only the label "Excluded Adverse event". The glucose listing (minimum 63 mg/dL) is shown, and the criterion sets no threshold for it. |

**B. Problems**

1. [affects a conclusion] Cells 25/31, `between_group_readings`. The adopted reading M1 is stated as an assumption, and it is the best-supported one: it reproduces the printed p within 0.01 for 10 of 16 measures. But M1 tests the groups' average over both visits. For FAS, the groups already differ at baseline (cell 29: baseline p = 0.041), while the group-by-time test (M2) gives p = 0.27. The "reproduced" verdict for fas-total, and the S-word part of fas-letters, therefore reproduce the printed statistic and not a treatment effect. The notebook prints both numbers but never sets them side by side. Under M2, fas-total would be partially_reproduced and fas-letters not_reproduced.
2. [affects a conclusion] Cell 21. The placebo disease-duration mean is outside tolerance (5.17 against 4.6). The values [3, 3, 5, 5, 7, 8] differ from what the paper's mean and SD imply. This is a difference between the data and the paper, not a code error, but it decides table1-demographics.
3. [does not affect a conclusion] Cell 25. The placebo paired-t p values for UPDRS I/II/III (0.844, 0.082, 0.824) differ from the printed 1.0, 0.18 and 0.27, although the means match. HY M1 (0.673 against 0.91), MoCA M1 (0.205 against 0.15) and stride M1 (0.372 against 0.19) also differ. Every claim of absence still holds.
4. [does not affect a conclusion] Cell 61. The claims criterion defines stride as 4 m over the number of steps. The notebook uses the dataset column instead, which is 144 in (3.66 m) over steps, and gait speed is 5 m over duration (cell 13). A 4 m stride is a near-constant rescaling (step × stride is 144–147), so the p values would hardly change, but this variant was not run.
5. [does not affect a conclusion] Cell 23 / `ks_readings`. Neither exact nor asymptotic KS reproduces the printed p. On synthetic n = 3 versus 3 inputs, `method="asymp"` returns 0.0 while exact returns 0.10. This is harmless at the study's sample sizes.
6. [does not affect a conclusion] Cell 0 marks vitals-unchanged as blocked, but its glucose half was tested and holds. The status could have said partial testing.
7. [does not affect a conclusion] Claims-file reading: no misreadings found. The cited values (Table 2 p values, Table 1 values, the FAS SDs 8.2/7.1) match `paper/`. Not covered by any claim: the paper's post-treatment gait speeds (INI 1.1, placebo 1.3) look swapped relative to the data (1.29, 1.11).

Helper functions checked on synthetic data: M1 and M2 match independent OLS fits on the subject sum and on the change; Cohen's d readings (a) and (c) match hand calculations; the chi-squared readings run correctly.

**C. Not checked**

- Which JMP model gives HY 0.91 and the placebo UPDRS paired p values. An output listing per-subject placebo UPDRS I/II/III, or a JMP-style RM-MANOVA (Wilks' test on both visits with age) for HY, would have let me check this.
- Whether `pre1_*` is the screening visit. A dated visit field, if any exists, would settle it. It only matters for MoCA and the walk, and cell 27 shows no conclusion changes.
- The source of the placebo disease-duration difference. Printing each subject's duration from PD-Table2 `Disease_Dur` beside PD-Table1 was covered by the agreement check in cell 7, so the two tables agree with each other; the difference is between the data and the paper.
- What the printed 95% intervals bound. The claims file does not judge them.

## End of run

15 turns, 2 minutes, $1.07 at API prices, result: success.
