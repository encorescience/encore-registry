# long-2026 · verifier-1 · run 48508330851

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls -la; ls paper docs 2>/dev/null; ls docs/archives 2>/dev/null
```

```
Exit code 2
total 340
drwxr-xr-x 6 runner runner    4096 Dec 10 09:16 .
drwxr-xr-x 8 runner runner    4096 Dec 10 09:16 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 10 08:49 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 10 08:49 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec 10 09:16 .claude
-rw-r--r-- 1 runner runner       0 Dec 10 09:16 .env
-rw-r--r-- 1 runner runner       0 Dec 10 09:16 .env.development
-rw-r--r-- 1 runner runner       0 Dec 10 09:16 .env.development.local
-rw-r--r-- 1 runner runner       0 Dec 10 09:16 .env.local
-rw-r--r-- 1 runner runner       0 Dec 10 09:16 .env.production
-rw-r--r-- 1 runner runner       0 Dec 10 09:16 .env.production.local
-rw-r--r-- 1 runner runner       0 Dec 10 09:16 .env.test
-rw-r--r-- 1 runner runner       0 Dec 10 09:16 .env.test.local
drwx------ 2 runner runner    4096 Dec 10 09:16 .git
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 10 08:49 .gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 10 08:49 .github
-rw-r--r-- 1 runner runner       0 Dec 10 09:16 .gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 10 08:49 .idea
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat long-2026.yaml
```

```
<persisted-output>
Output too large (75.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/dcdd0ee9-bad2-4c71-a2b0-5a3733d7809e/tool-results/blzqnclcg.txt

Preview (first 2KB):
# Claims for Long, Hughes, Kumar et al. (2026), Nature Communications, "Loss of oxytocin receptor
# function disrupts neural signatures of pair bonding and fidelity in the nucleus accumbens",
# doi:10.1038/s41467-026-76876-8, tested on DANDI:001700.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-08,
# protocol as stated in docs/protocol.md (version pilot-20, Reader).
#
# Text read. The version of record as open access JATS from Europe PMC (PMC13661945), flattened
# to paper/10.1038-s41467-026-76876-8.txt: main text, Table 1, figure legends of Figures 1 to 5,
# Methods, Data and Code availability. No PDF was supplied. Not under paper/ and not read: the
# Supplementary Information (Supplementary Figures 1 to 12), Supplementary Data 1 / Supplementary
# File 1 (the detailed statistics, the behavioral outliers and the transformation applied to each
# behavioral data set), the behavior workbook Long_NatComms_BehaviorData.xlsx and the Source
# Data. The main findings (Figures 1 to 4) rest on the main text and its legends, which give
# their tests. Claims whose only support is a Supplementary Figure are quoted from the Results
# sentence that states them and carry no statistics, since those are in the missing supplement;
# their criteria use the Methods and code only.
[... 10 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/dcdd0ee9-bad2-4c71-a2b0-5a3733d7809e/tool-results/blzqnclcg.txt"
}
```

```
1	# Claims for Long, Hughes, Kumar et al. (2026), Nature Communications, "Loss of oxytocin receptor
2	# function disrupts neural signatures of pair bonding and fidelity in the nucleus accumbens",
3	# doi:10.1038/s41467-026-76876-8, tested on DANDI:001700.
4	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-08,
5	# protocol as stated in docs/protocol.md (version pilot-20, Reader).
6	#
7	# Text read. The version of record as open access JATS from Europe PMC (PMC13661945), flattened
8	# to paper/10.1038-s41467-026-76876-8.txt: main text, Table 1, figure legends of Figures 1 to 5,
9	# Methods, Data and Code availability. No PDF was supplied. Not under paper/ and not read: the
10	# Supplementary Information (Supplementary Figures 1 to 12), Supplementary Data 1 / Supplementary
11	# File 1 (the detailed statistics, the behavioral outliers and the transformation applied to each
12	# behavioral data set), the behavior workbook Long_NatComms_BehaviorData.xlsx and the Source
13	# Data. The main findings (Figures 1 to 4) rest on the main text and its legends, which give
14	# their tests. Claims whose only support is a Supplementary Figure are quoted from the Results
15	# sentence that states them and carry no statistics, since those are in the missing supplement;
16	# their criteria use the Methods and code only.
17	#
18	# Code read. github.com/manolilab/Long_et_al_NatComms2026 (named in Code availability), commit
19	# b011f342c34af63369fa1fa9395b61f26fcecf2b (2026-07-28). It holds MATLAB scripts for the neural
20	# panels of Figures 1 to 4 (code/figure_1.m to figure_4.m) and of several Extended Data figures,
[... 742 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/dcdd0ee9-bad2-4c71-a2b0-5a3733d7809e/tool-results/blzqnclcg.txt",
 "offset": 763,
 "limit": 400
}
```

```
763	  criterion: Per male, the AUC difference of fig3i-spref-smaller-difference-trend against the
764	    percent of PPT time in social interaction with partner and with stranger; Pearson correlation
765	    per genotype. The legend does not give the MU n, but the printed p values fit 9 MU males,
766	    the no-preference male V3975 included (r = 0.91 gives p = 0.0007 with n = 9 and 0.0017 with
767	    n = 8; r = -0.96 gives p < 0.0001 with n = 9 and 0.00016 with n = 8), so the reading is all 9
768	    MU males; the 8 without V3975 are run as a variant. Reproduced when both MU r are within
769	    tolerance with p < 0.05 and both WT correlations have p >= 0.05.
770	- id: supp11-male-chemoinvestigation-trajectories
771	  statement: WT and Oxtr 1-/- males do not differ in how chemosensory investigation changes from
772	    the introduction to the reunion or stranger rejection; all males increase side-by-side contact
773	    with the partner at reunion, and NAc activity during non-AG sniffs of the partner is greater
774	    at reunion than at the introduction regardless of genotype.
775	  source: Results, Loss of Oxtr regulates behavioral and neural trajectories of pair bonding,
776	    paragraph 1; Supplementary Fig. 11a to 11n
777	  quote: found no differences between WT and Oxtr 1−/− males (Supplementary Fig. 11a–d ). All males
778	    displayed increased side-by-side contact with the familiar partner upon reunion compared to the
779	    naïve partner during the introduction ... Regardless of Oxtr function, activity in the NAc was
780	    greater during non-anogenital sniffs of female partners upon reunion compared to the
781	    introduction
782	  criterion: Behavior as in supp5-female-reunion-ag-investigation and
[... 351 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -c '^- id:' long-2026.yaml; python3 -c "
import json
nb=json.load(open('reproduce_long_2026.ipynb'))
print(len(nb['cells']))
for i,c in enumerate(nb['cells']):
    src=''.join(c['source'])
    print(f'=== [{i}] {c[\"cell_type\"]} ===')
    print(src)
    if c['cell_type']=='code':
        for o in c.get('outputs',[]):
            if 'text' in o: print('--OUT--'); print(''.join(o['text']))
            elif 'data' in o:
                d=o['data']
                if 'text/plain' in d: print('--OUT--'); print(''.join(d['text/plain'])[:3000])
            elif o.get('output_type')=='error': print('--ERR--', o.get('ename'), o.get('evalue'))
" > $TMPDIR/nb.txt; wc -l $TMPDIR/nb.txt
```

```
50
2689 /tmp/claude-1001/nb.txt
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "limit": 700
}
```

```
1	121
2	=== [0] markdown ===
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
15	A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.
16	
17	
18	| Claim | Outcome |
19	|---|---|
20	| `dataset-groups-link` | Reproduced |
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
700	--OUT--
701	      peak          auc       
702	     count median count median
703	cell                          
704	FMU    276   2.43   276  65.13
705	FWT    393   2.62   393  77.71
706	MMU    437   2.34   437  97.78
707	MWT    361   2.25   361  76.72
708	--- peak_bc
709	      term      F  df1  df2      p
710	       sex 0.3932    1 1463 0.5307
711	      geno 0.1769    1 1463 0.6741
712	sex x geno 0.2199    1 1463 0.6392
713	  a   b  n_a  n_b  med_a  med_b      p  p_sidak
714	FWT FMU  393  276 1.6206 1.5958 0.5666   0.9647
715	MWT MMU  361  437 1.5702 1.5838 0.9696   1.0000
716	FWT MWT  393  361 1.6206 1.5702 0.4264   0.8918
717	FMU MMU  276  437 1.5958 1.5838 0.9155   0.9999
718	
719	--OUT--
[... 680 more lines not kept]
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
1400	--OUT--
1401	seed +0: EMD = 0.0949, permutation p = 0.4434
1402	
1403	--OUT--
1404	seed +1000: EMD = 0.0949, permutation p = 0.4365
1405	
1406	--OUT--
1407	seed +2000: EMD = 0.0949, permutation p = 0.4409
1408	
1409	--OUT--
1410	seed +3000: EMD = 0.0949, permutation p = 0.4387
1411	
1412	--OUT--
1413	seed +4000: EMD = 0.0949, permutation p = 0.4409
1414	
1415	=== [61] markdown ===
1416	### `fig2d-e-female-stranger-chamber-entries`
1417	
1418	> Oxtr 1-/- females enter the stranger's chamber less often than the partner's, and their chamber entry preference index differs from that of WT females, which enter both chambers equally.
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
2049	    res = {}
2050	    for y in ["peak_bc", "auc_bc"]:
2051	        t, _ = V.lme(d, y, ["grp"])
2052	        ph = pd.DataFrame([V.pair_lme(d, y, "grp", a, b) for a, b in [("WT","PPref"), ("WT","SPref"), ("PPref","SPref")]]); ph["p_sidak"] = V.sidak(ph.p, 3)
2053	        print(f"--- {y}: group F({t.df1[0]},{t.df2[0]}) = {t.F[0]:.3f}, p = {t.p[0]:.4g}; medians", d.groupby("grp")[y].median().round(3).to_dict())
2054	        print(ph[["a","b","n_a","n_b","p","p_sidak"]].round(4).to_string(index=False))
2055	        res[y] = (t, ph)
2056	    return res, d
2057	--OUT--
2058	males with introduction and PPT: {'PPref': 3, 'SPref': 3, 'WT': 10, 'none': 1}
2059	males in the Figure 4 neural analyses: {'WT': 10, 'PPref': 3, 'SPref': 3}
2060	
2061	=== [91] markdown ===
2062	### `fig4b-mutant-males-more-social-at-intro`
2063	
2064	> At the introduction, Oxtr 1-/- males engage in more social interaction with the new female than WT males, with no difference between future partner- and stranger-preferring Oxtr 1-/- males.
2065	
2066	Source: Figure 4b; Results, Loss of Oxtr regulates behavioral and neural trajectories of pair bonding, paragraph 2.
2067	
2068	
[... 622 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "voles.py"
}
```

```
1	"""Loading and measures for DANDI:001700 (Long, Hughes, Kumar et al. 2026, Nature Communications).
2	
3	Each NWB file is one assay of one focal prairie vole: the processed Delta F/F of the NAc
4	(`processing/ophys/dFF`, 95.37 Hz), the hand-scored behavior (`intervals/
5	raw_manual_behavior_annotations`) on the same clock, and the assay metadata
6	(`general/vole_metadata`). Files are streamed with remfile and h5py; nothing is written to disk.
7	
8	Where each parameter comes from:
9	- The neural method (events, -2 to 5 s traces z-scored to -2 to 0 s, peak and AUC over 0 to 2 s,
10	  AUC as trapz over samples, Box-Cox after adding |min| + 1, removal of traces that are 3 scaled
11	  MAD outliers in both peak and AUC, LME with vole as random intercept, effects coding, F tests,
12	  pairwise LMEs with Sidak correction): the claims file's opening comment ("the neural method"),
13	  which cites the Methods (Photometry Analysis; Photometry data) and the paper's code.
14	- The 2 s rule for social bouts and for the onsets of social touch: Table 1 and Methods
15	  (Photometry Analysis, "For social touch behaviors, we excluded bouts in which social behavior
16	  ... occurred within the 2 s prior").
17	- Which animals enter each assay's analysis: Supplementary File 1, sheet "Voles utilized" (Table 2
18	  of the paper's supplement), taken from the paper (protocol, author step 1.6).
19	- The male preference groups named in the paper's code (makeLfData.m, figure_3.m), as the claims
20	  file quotes them.
[... 662 more lines not kept]
```

**Agent**

Notebook, helper and claims file are read. Next I'm checking the helper statistics on synthetic data and querying the archive's asset list.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/t1.py <<'EOF'
import numpy as np, pandas as pd, warnings
warnings.filterwarnings("ignore")
import voles as V
import statsmodels.formula.api as smf
rng=np.random.default_rng(1)
# LME vs statsmodels MixedLM (ML)
rows=[]
for v in range(30):
    g=rng.choice(["A","B"]); s=rng.choice(["x","y"]); u=rng.normal(0,1)
    for k in range(rng.integers(5,40)):
        rows.append(dict(vole=f"v{v}",g=g,s=s if False else rng.choice(["x","y"]),y=u+rng.normal()+(0.3 if g=="A" else 0)))
d=pd.DataFrame(rows)
t,fit=V.lme(d,"y",["g","s"])
print(t)
m=smf.mixedlm("y~C(g,Sum)*C(s,Sum)",d,groups=d.vole).fit(reml=False)
print(m.params, m.bse)
print(fit["beta"])
# rm_anova_2x2 vs AnovaRM-equivalent via pingouin? use statsmodels OLS on long with subject
w=pd.DataFrame(dict(vole=[f"s{i}" for i in range(14)],geno=["WT"]*6+["MU"]*8,a=rng.normal(5,2,14),b=rng.normal(4,2,14)))
w.loc[w.geno=="MU","b"]+=2
print(V.rm_anova_2x2(w,"geno","a","b"))
try:
    import pingouin as pg
    L=w.melt(id_vars=["vole","geno"],value_vars=["a","b"])
    print(pg.mixed_anova(L,dv="value",within="variable",between="geno",subject="vole"))
except Exception as e: print("no pingouin",e)
# MAD outlier
x=np.r_[np.zeros(10),1,100.]; print(V.mad_outlier(np.r_[rng.normal(size=50),10]).sum())
# media_to_clock
vts=np.arange(100)*0.0504+1.0; print(V.media_to_clock([0,0.05,1.0],vts))
# genpoisson false positive rate on overdispersed nulls, n 8 vs 10 and 11 vs 12
for n1,n2 in [(8,10),(12,11)]:
    fp=0;N=300
    for i in range(N):
        y=rng.negative_binomial(3,3/(3+100),n1+n2)
        dd=pd.DataFrame(dict(y=y,mu=[0]*n1+[1]*n2))
        try: p=V.genpoisson(dd,"y ~ mu").pvalues["mu"]
        except Exception: p=np.nan
        fp+= p<0.05
    print("GP false positive rate",n1,n2,fp/N)
EOF
python3 $TMPDIR/t1.py 2>&1 | tail -60
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/t1.py", line 1, in <module>
    import numpy as np, pandas as pd, warnings
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
ls .claude; which -a python3 python uv pip 2>/dev/null; ls ~/.venv* /opt 2>/dev/null | head
```

```
agents
commands
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3
/usr/bin/python3
/bin/python3
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
/opt/hostedtoolcache/Python/3.13.18/x64/python
/usr/bin/python
/bin/python
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
/opt/hostedtoolcache/Python/3.13.18/x64/bin/pip
/usr/bin/pip
/bin/pip
/opt:
actionarchivecache
az
containerd
google
hca
hostedtoolcache
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q v && . v/bin/activate && uv pip install -q numpy pandas scipy statsmodels patsy h5py remfile pingouin 2>&1 | tail -3; python -c "import statsmodels; print(statsmodels.__version__)"
```

```
0.15.0
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd  $TMPDIR/v/bin/python $TMPDIR/t1.py 2>&1 | tail -70
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/t1.py", line 3, in <module>
    import voles as V
ModuleNotFoundError: No module named 'voles'
```

**Agent calls Bash**

```bash
cd  PYTHONPATH=. $TMPDIR/v/bin/python $TMPDIR/t1.py 2>&1 | tail -70
```

```
term         F  df1  df2         p
0      g  0.368508    1  696  0.544017
1      s  0.238290    1  696  0.625598
2  g x s  0.059894    1  696  0.806736
Intercept                       -0.335191
C(g, Sum)[S.A]                  -0.108894
C(s, Sum)[S.x]                  -0.019067
C(g, Sum)[S.A]:C(s, Sum)[S.x]   -0.009559
Group Var                        0.901686
dtype: float64 Intercept                        0.179389
C(g, Sum)[S.A]                   0.179383
C(s, Sum)[S.x]                   0.039066
C(g, Sum)[S.A]:C(s, Sum)[S.x]    0.039071
Group Var                        0.250710
dtype: float64
Intercept                       -0.335191
C(g, Sum)[S.A]                  -0.108894
C(s, Sum)[S.x]                  -0.019067
C(g, Sum)[S.A]:C(s, Sum)[S.x]   -0.009559
dtype: float64
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s "https://api.dandiarchive.org/api/dandisets/001700/versions/0.260729.2330/assets/?page_size=1000" -o a1.json; $TMPDIR/v/bin/python -c "
import json,collections
d=json.load(open('a1.json')); print(d['count'], d['next'])
ps=[a['path'] for a in d['results']]
print(collections.Counter(p.rsplit('.',1)[-1] for p in ps))
print(ps[:5])
"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; id=$($TMPDIR/v/bin/python -c "
import json; d=json.load(open('a1.json')); print([a['asset_id'] for a in d['results'] if a['path'].endswith('.nwb')][0])"); curl -s "https://api.dandiarchive.org/api/dandisets/001700/versions/0.260729.2330/assets/$id/" | $TMPDIR/v/bin/python -m json.tool | head -80
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > meta.py <<'EOF'
import json, urllib.request, concurrent.futures as cf
d=json.load(open('a1.json'))
nwb=[a for a in d['results'] if a['path'].endswith('.nwb')]
def get(a):
    u=f"https://api.dandiarchive.org/api/dandisets/001700/versions/0.260729.2330/assets/{a['asset_id']}/"
    m=json.load(urllib.request.urlopen(u))
    desc=m['wasGeneratedBy'][0]['description'].split('type: ')[-1].rstrip('.')
    s=m['wasAttributedTo'][0]
    return a['path'], desc, s.get('sex',{}).get('name'), s.get('genotype')
with cf.ThreadPoolExecutor(16) as ex: R=list(ex.map(get,nwb))
json.dump(R,open('meta.json','w'))
EOF
$TMPDIR/v/bin/python meta.py && $TMPDIR/v/bin/python -c "
import json,collections
R=json.load(open('$TMPDIR/meta.json'))
print(collections.Counter(r[1] for r in R))
intro=sorted(set(r[0].split('/')[0][4:] for r in R if r[1]=='introduction'))
print(len(intro)); 
ex={'V1618','B1669','V3974','V4112','V3582','V4485','V4064','V8546'}
print('excluded present in intro:', sorted(ex & set(intro)))
print(R[0])
"
```

```
Counter({'PPT': 44, 'TCT': 43, 'introduction': 41, 'timed_mating': 41, 'separation_reun': 41, 'aggression': 40})
41
excluded present in intro: ['B1669', 'V3974', 'V4064', 'V8546']
['sub-B1627/sub-B1627_ses-20210601T104925_image.nwb', 'introduction', 'Male', 'MU']
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd paper; grep -n -i -E "quiet rest|chamber transition|coxme|survival|isoutlier|Benjamini|0\.0237|73\.8" 10.1038-s41467-026-76876-8.txt | cut -c1-600
```

```
15:A key site of oxytocin action in the brain is the nucleus accumbens (NAc). The NAc has long been implicated in the reinforcement of behaviors ranging from addiction to innate displays associated with social interactions, including mating, aggression, and reciprocal interactions that mediate enduring attachments between mates 12 – 18 . The NAc integrates input from regions including the prefrontal cortex, thalamus, and amygdala as well as dopaminergic input from the ventral tegmental area to regulate diverse functions associated with reward- and survival-related behaviors 12 , 19 – 22 . Neur
89:To test whether neural activity during anogenital investigation predicted subsequent patterns of social behavior, we conducted a mixed effects survival regression to determine the relationship between either normalized peak activity or AUC during a social bout initiated by sniffing (sniff bout) and the latency to subsequent bouts 17 . We found a significant sex by genotype by AUC interaction (see Supplementary Data 1 "Statistics"). Post hoc analyses revealed that increased AUC of NAc calcium activity significantly predicted longer latencies in WT, but not Oxtr 1−/− , males. No relationship 
139:In rodents, social interactions are typically initiated by chemosensory investigations that inform animals of each other’s identity ( e.g ., species, sex, health, reproductive status, etc.) 45 , 46 . We analyzed the dynamics of and the relationship between prosocial side-by-side contact, activity within the NAc, and future preference for partners or strangers. The majority (73.8%) of side-by-side events during introductions were preceded by sniff investigations. We observed that stranger-preferring Oxtr 1−/− males spent significantly more time in side-by-side contact and in longer bouts of
227:We extracted a photometry ΔF/F trace surrounding each behavioral timestamp of interest. For social bouts or individual behavior timestamps, we extracted photometry data from −2 to 5 s relative 
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; sed -n '227,231p;265,275p;710,720p' 10.1038-s41467-026-76876-8.txt | cut -c1-2500
```

```
We extracted a photometry ΔF/F trace surrounding each behavioral timestamp of interest. For social bouts or individual behavior timestamps, we extracted photometry data from −2 to 5 s relative to each timestamp. Timestamps of behaviors occurring during periods of experimenter intervention were excluded from analyses. For each ΔF/F trace, we Z-scored the trace to the mean and standard deviation of the ΔF/F values immediately prior to the timestamp (−2 to 0 s for social bouts). This method was chosen, in part, because we observed that NAc activity decreased below baseline during prolonged periods of quiet restfulness (Supplementary Fig. 12a–e ). In addition, across all assays, we observed a notable increase in calcium signal that often preceded the introduction of the stimulus animal or removal of barriers, which may reflect a novelty, arousal, or fear response 90 , 91 (Supplementary Fig. 12f–m ). This signal decayed to pre-assay levels within roughly 100 s (Supplementary Fig. 12g ). This prolonged increase in signal upon initiation of assays of social behavior was not observed when a vole was water restricted for 3 h and given access to a 10% sucrose solution (Supplementary Fig. 12n ; see “Sucrose reward and social assay” methods below). For social touch behaviors, we excluded bouts in which social behavior (such as a strike or sniffing) occurred within the 2 s prior to the timestamp of interest. For strikes and chamber transitions, we excluded timestamps in which a strike or chamber transition occurred within the 2 s baseline period.

To quantify calcium activity traces, we calculated peak ΔF/F and area under the curve (AUC) of each trace from 0 to 2 s after each timestamp. AUC was calculated using Matlab’s “trapz” function. To confirm that the fluctuations and differences we observed in our ΔF/F traces were not due to motion artifacts, we used the same trace extraction and z-scoring method on the tdTomato control fluorescence. This demonstrated there was little eff
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; grep -n -i -E "Supplementary Figure 12|huddle|rest" 10.1038-s41467-026-76876-8.txt | cut -c1-300 | sed -n '1,60p'; wc -l 10.1038-s41467-026-76876-8.txt
```

```
31:We virally expressed the fluorescent calcium indicator GCaMP6m under the synapsin promoter in the medial NAc core and shell and implanted an optic fiber over the site of injection (Fig. 1b , and Supplementary Figs. 1 , 2 ). We examined calcium activity within the NAc as WT or Oxtr 1−/− voles of e
75:A highly aggressive rolling fight in which both voles are biting and/or wrestling.
155:Following cohabitation sufficient for partner preference formation, females huddle with partners significantly more than strangers. Consistent with our prior work, we find that this display of partner preference, a component of pair bonding, does not require Oxtr function 10 , 11 . However, loss
177:All animal care and procedures were approved by the University of California, San Francisco, Institutional Animal Care and Use Committee. A total of 76 adult (55–78 days at the start of behavior assays), sexually naive prairie voles ( Microtus ochrogaster ) were used in this study. Of these, 31 
193:Photometry procedures and habituation: All procedures were carried out during the light cycle. Introductions occurred between 08H00 and 12H00, and all other assays occurred between 12H00 and 20H00. To habituate animals to fiber tethering prior to testing, implanted voles were connected to a patc
227:We extracted a photometry ΔF/F trace surrounding each behavioral timestamp of interest. For social bouts or individual behavior timestamps, we extracted photometry data from −2 to 5 s relative to each timestamp. Timestamps of behaviors occurring during periods of experimenter intervention were e
261:To examine the probability of the occurrence of different behaviors surrounding timestamps of interest, we constructed peri-event time histograms (PETHs) of probability (e.g., Supplementary Fig. 4g ). For each timestamp and each time point along the PETH, a given behavior was marked as occurring
269:To test whether NAc calcium activity changed as an animal engaged in prolonged rest (Supplementary Fig. 
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; sed -n '355,365p' 10.1038-s41467-026-76876-8.txt | cut -c1-300; echo ----; sed -n '700,730p' 10.1038-s41467-026-76876-8.txt
```

```
##### Supplement: 41467_2026_76876_MOESM1_ESM.pdf (Supplementary Information; from the publisher's site, static-content.springer.com), extracted with PyMuPDF (dehyphenated, NFKC)

=== page 1 ===
Loss of oxytocin receptor function disrupts neural signatures of pair bonding and fidelity 
in the nucleus accumbens  
 
Supplementary Information 
 
 
Kimberly L. P. Long1,2,3,4, Nerissa E. G. Hoglen1,2,3,4,5, Alex J. Keip1,2,3,4,5, Robert M. Klinkel1,2,3,4, 
DéJenaé L. See1,2,3,4, Joseph Maa6, Jenna C. Wong6, Michael Sherman1,2,3,4, and Devanand S. 
----

=== page 24 ===
Supplementary Figure 12: Dynamics of NAc calcium activity during periods of rest and at 
assay start. a, GCaMP6m ΔF/F traces were extracted surrounding bouts of side-by-side contact 
lasting 30 seconds or more (prolonged huddling), during which time most animals rested or slept. 
Plotted is the mean of GCaMP6m ΔF/F traces (n=560 traces from 37 animals). We compared 
area under the curve (AUC) and median ΔF/F values from the pre-huddle period (blue, -30 to 0 
seconds) to the post-huddle period (purple, 0 to 30 seconds). b, GCaMP6m ΔF/F AUC from the 
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; sed -n '730,745p' 10.1038-s41467-026-76876-8.txt; grep -n "=== page" 10.1038-s41467-026-76876-8.txt | head -40
```

```
voles, Oxtr1-/- n=25 traces/3 voles). Notably, there was a consistent increase in tdTomato signal 
immediately prior to strikes in females but no fluctuations following strike onset. Detailed statistics 
are presented in Extended Data File 1. ****p<0.0001. AUC, area under the curve; AG, anogenital; 
WT, 
wild-type. 
Vole 
images 
were 
created 
in 
BioRender. 
Manoli, 
D. 
(2026) 
https://BioRender.com/00l1i4c. Source data are provided as a Source Data file. 
 
357:=== page 1 ===
387:=== page 2 ===
395:=== page 3 ===
404:=== page 4 ===
[... 22 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-026-76876-8.txt",
 "offset": 404,
 "limit": 300
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd paper; grep -n -E "^Fig(ure)?\.? ?1|Fig. 1 \||Figure 1:" 10.1038-s41467-026-76876-8.txt | head; grep -n -o -E ".{300}F 1,901.{400}" 10.1038-s41467-026-76876-8.txt
```

```
391:Supplementary Figure 1: Fiber locations in the prairie vole nucleus accumbens. M, male; 
23: ± SEM. Box plot shows the median (center line) of durations of the initiating AG sniffs, interquartile range (box), and whiskers adjusted for skewed data (see “Methods”); outliers are plotted as individual points. o Swarm plot of peak z-scored ΔF/F values following AG sniffs (LME, Sex by Genotype, F 1,901 = 7.14, p = 0.0077, Sidak-corrected post hoc LMEs). p Area under the curve (AUC) values from z-scored ΔF/F traces following AG sniffs (LME, Sex by Genotype, F 1,901 = 7.14, p = 0.0077, Sidak-corrected post hoc LMEs). q Mean PETH by sex and genotype aligned to non-AG sniffs. The red line indicates time points at which mean z-scored ΔF/F differ between WT and Oxtr 1−/− females (WT Female n = 269 tr
25: ± SEM. Box plot shows the median (center line) of durations of the initiating AG sniffs, interquartile range (box), and whiskers adjusted for skewed data (see “Methods”); outliers are plotted as individual points. o Swarm plot of peak z-scored ΔF/F values following AG sniffs (LME, Sex by Genotype, F 1,901 = 7.14, p = 0.0077, Sidak-corrected post hoc LMEs). p Area under the curve (AUC) values from z-scored ΔF/F traces following AG sniffs (LME, Sex by Genotype, F 1,901 = 7.14, p = 0.0077, Sidak-corrected post hoc LMEs). q Mean PETH by sex and genotype aligned to non-AG sniffs. The red line indicates time points at which mean z-scored ΔF/F differ between WT and Oxtr 1−/− females (WT Female n = 269 tr
29: ± SEM. Box plot shows the median (center line) of durations of the initiating AG sniffs, interquartile range (box), and whiskers adjusted for skewed data (see “Methods”); outliers are plotted as individual points. o Swarm plot of peak z-scored ΔF/F values following AG sniffs (LME, Sex by Genotype, F 1,901 = 7.14, p = 0.0077, Sidak-corrected post hoc LMEs). p Area under the curve (AUC) values from z-scored ΔF/F traces following AG sniffs (LME, Sex by Genotype, F 1,901 = 7.14, p
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; $TMPDIR/v/bin/pip -q install openpyxl 2>/dev/null || uv pip install -q --python $TMPDIR/v/bin/python openpyxl; $TMPDIR/v/bin/python -c "
import pandas as pd
x=pd.ExcelFile('10.1038-s41467-026-76876-8.supp-41467_2026_76876_MOESM4_ESM.xlsx'); print(x.sheet_names)
"
```

```
['Figure 1', 'Text Results Section', 'Figure 2', 'Figure 3', 'Figure 4', 'Figure S4', 'Figure S5', 'Figure S6', 'Figure S7', 'Figure S8', 'Figure S9', 'Figure S11', 'Figure S12', 'Voles utilized']
```

**Agent calls Bash**

```bash
cd paper; $TMPDIR/v/bin/python -c "
import pandas as pd
pd.set_option('display.width',250); pd.set_option('display.max_colwidth',120); pd.set_option('display.max_rows',500)
x=pd.ExcelFile('10.1038-s41467-026-76876-8.supp-41467_2026_76876_MOESM4_ESM.xlsx')
for s in ['Figure 1','Text Results Section','Figure S12']:
    d=x.parse(s,header=None).dropna(how='all')
    print('=====',s, d.shape)
    for r in d.itertuples(index=False):
        print(' | '.join(str(v)[:70] for v in r if pd.notna(v)))
" > $TMPDIR/xl.txt; wc -l $TMPDIR/xl.txt
```

```
<string>:6: Pandas4Warning: ExcelFile.parse is deprecated. Use pd.read_excel instead.
<string>:6: Pandas4Warning: ExcelFile.parse is deprecated. Use pd.read_excel instead.
<string>:6: Pandas4Warning: ExcelFile.parse is deprecated. Use pd.read_excel instead.
90 /tmp/claude-1001/xl.txt
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/xl.txt"
}
```

```
1	===== Figure 1 (58, 25)
2	Figure | Panel | Dependent Variable | Transformation applied | Test | Independent variable(s) | Random effect(s) | Test Statistic (degrees of freedom) | p value | Notes | Multiple Comparisons | Median Female WT | Median female Oxtr-/- | Median Male WT | Median Male Oxtr-/- | 95% Confidence intervals
3	Comparison group 1 | Comparison group 2 | Unadjusted p value | Sidak corrected p
4	1 | f | % of time engaged in social bouts | 2 way ANOVA | Sex x Genotype | F (1, 33) = 40.42 | P<0.0001 | Female | WT | Female | OxtR-/- | 0.0003 | 30.42046765 | 9.316666667 | 12.95 | 28.61962535 | Female | WT | Female | OxtR-/- | 7.962 to 30.81
5	Sex | F (1, 33) = 0.9379 | P=0.3399 | Female | WT | Male | WT | 0.0021 | Female | WT | Male | WT | 4.994 to 26.84
6	Genotype | F (1, 33) = 0.04213 | P=0.8386 | Female | OxtR-/- | Male | OxtR-/- | <0.0001 | Female | OxtR-/- | Male | OxtR-/- | -32.72 to -10.56
7	Male | WT | Male | OxtR-/- | 0.0003 | Male | WT | Male | OxtR-/- | -28.74 to -7.606
8	g | % of time engaged in non-AG sniff | Log(y) | 2 way ANOVA | Sex x Genotype | F (1, 33) = 13.62 | P=0.0008 | Transformation applied due to failure of the assumption of normality o | Female | WT | Female | OxtR-/- | 0.0259 | 7.378300675 | 2.41983333 | 3.20433333 | 5.17777778 | Female | WT | Female | OxtR-/- | Transformed values: 0.03910 to 0.8065
9	Sex | F (1, 33) = 0.9550 | P=0.3355 | Female | WT | Male | WT | 0.0087 | Female | WT | Male | WT | Transformed values: 0.09615 to 0.8300
10	Genotype | F (1, 33) = 0.3265 | P=0.5716 | Female | OxtR-/- | Male | OxtR-/- | 0.2376 | Female | OxtR-/- | Male | OxtR-/- | Transformed values: -0.6414 to 0.1031
11	Male | WT | Male | OxtR-/- | 0.1079 | Male | WT | Male | OxtR-/- | Transformed values: -0.6644 to 0.04549
12	h | % of time engaged in AG sniff | Rank transform | 2 way ANOVA | Sex x Genotype | F (1, 33) = 28.05 | P<0.0001 | Transformation applied due to failure of the assumption of normality o | Female | WT | Female | OxtR-/- | 0.00
[... 79 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; $TMPDIR/v/bin/python -W ignore -c "
import pandas as pd
x=pd.ExcelFile('10.1038-s41467-026-76876-8.supp-41467_2026_76876_MOESM4_ESM.xlsx')
for s in ['Voles utilized','Figure S6']:
    d=pd.read_excel(x,s,header=None).dropna(how='all')
    print('=====',s)
    for r in d.itertuples(index=False):
        print(' | '.join(str(v)[:60] for v in r if pd.notna(v)))
" | head -120
```

```
===== Voles utilized
Table 2: Voles utilized in this study
Animal | Sex | Genotype | Intro | Timed Mating | PPT | Separation/Reunification | Stranger Exposure
V1259 | M | WT | Included | Included | Excluded. Experimental failure. Inccorect behavior timeline. | Excluded. Experimental failure. Inccorect behavior timeline. | Excluded. Experimental failure. Inccorect behavior timeline.
V1618 | M | WT | Excluded. Equipment failure. Camera was not centered over th | Included | Excluded. Experimental failure. Inccorect behavior timeline. | Excluded. Experimental failure. Inccorect behavior timeline. | Excluded. Experimental failure. Inccorect behavior timeline.
V2210 | M | WT | Included | Included | Included | Excluded. Data lost. | Included
V2211 | M | WT | Included | Included | Included | Excluded. Data lost. | Included
V3950 | M | WT | Included | Included | Included | Included | Included
V5473 | M | WT | Included | Included | Included | Included | Included
V6074 | M | WT | Included | Included | Included | Included | Included
V6077 | M | WT | Included | Included | Included | Included | Included
V6078 | M | WT | Included | Included | Included | Included | Included
V6080 | M | WT | Included | Included | Included | Included | Included
V9935 | M | WT | Included | Included | Included | Included | Included
V9936 | M | WT | Included | Included | Included | Included | Included
B1627 | M | MU | Included | Included | Included | Included | Included
B1664 | M | MU | Included | Included | Included | Included | Included
B1669 | M | MU | Excluded. Behavioral outlier. 3.45 scaled median absolute de | Included | Included | Included | Included
V3974 | M | MU | Excluded. Behavioral outlier. 3.27 scaled median absolute de | Included | Excluded. Experimental equipment failure. Rotary joint place | Included | Included
V3975 | M | MU | Included | Included | Included | Included | Included
[... 53 more lines not kept]
```

**Agent**

**A. Outcomes** (50 claims in `long-2026.yaml`; the notebook tests 49 and treats 1 as blocked)

| Claim | My outcome | Reason |
|---|---|---|
| dataset-groups-link | reproduced | All Fig. 1f animals are present (cell 16). AG sniff traces are 268/160/259/219 against 269/160/257/219, each within 1%. |
| fig1f-social-time-sex-by-genotype | reproduced | Interaction F(1,33)=37.85 raw and 32.89 log, both p<1e-5. MU<WT in females and MU>WT in males, Sidak p≤0.01 under every reading (cell 18). |
| fig1g-i-behaviors-sex-by-genotype | reproduced | All three interactions p≤0.0011 under every transform, with MU females below WT females. The AG rank F of 28.05 equals the paper's (cell 20). |
| fig1j-contact-breakdown | reproduced | Three-way p=0.0044 raw (paper 0.0045) and 0.0012 Box-Cox (cell 22). |
| fig1k-bout-initiation-no-interaction | reproduced | Three-way p=0.637 (paper 0.65). |
| fig1m-markov-ag-to-side-by-side | reproduced | F=14.20, Sidak-corrected permutation p 0.0096 to 0.0155 over five seeds. Female post hoc Sidak p=0.0043 with MU lower (cell 26). |
| fig1n-p-ag-sniff-female-activity-lower | partially_reproduced | AUC passes every condition. Peak has interaction p=0.017, but FWT vs FMU Sidak p=0.081 (cell 28). |
| fig1q-s-non-ag-sniff-no-difference | reproduced | Interaction p=0.64 for peak and for AUC (cell 30). |
| fig1-side-by-side-bouts-no-difference | reproduced | Interaction p≥0.80 and every post hoc ≥0.74 (cell 32). Counts 92/33/172/173 match Supp. Fig. 4q (94/33/172/172). |
| supp4e-k-mutant-males-no-strikes | reproduced | 0 of 9 MU males strike, against 6 of 11 WT. Binomial p=0.0008, Fisher p=0.014. The generalized Poisson GLM is degenerate (problem 7). |
| survival-auc-predicts-latency-wt-males | blocked (other: mixed-effects Cox not run) | The data are complete; only the model was not available. The notebook's vole-stratified Cox gives three-way p=0.46 to 0.80 under all four readings, against the paper's z=−3.03, p=0.0024 (Supplementary File 1, "Text Results Section"). |
| supp5-female-reunion-ag-investigation | reproduced | WT intro > reunion, Sidak p=0.0006. MU p=1.0. WT vs MU at reunion p=1.0 (cell 40). |
| supp5d-female-side-by-side-reunion | reproduced | Reunion is higher in WT (p=0.0075) and in MU (p=0.0039). |
| supp5c-female-stranger-ag-investigation | reproduced | WT lower at stranger, Sidak p=0.030; MU p=1.0. |
| supp5e-g-female-non-ag-activity-reunion | partially_reproduced | MU reunion > intro holds in both models. WT fails in both: AUC Sidak p=0.12 in the two-assay model and 0.21 in the three-assay model. |
| supp5h-q-female-activity-similar-after-bonding | reproduced | No WT vs MU comparison at reunion or stranger has corrected p<0.05 in either reading's model. The single p=0.048 comes from an extra two-assay variant that is outside the criterion. |
| supp6-female-mating-no-genotype-difference | not_reproduced | Under the criterion, side-by-side count GLM p=0.040 (cell 50). This is fragile: the paper did not test that count, and the GLM appears anti-conservative (problems 5 and 7). |
| supp6g-l-mounting-activity-decrease | partially_reproduced | Mean z is below 0 for both kinds of mount. The "deeper for intromission" result rests on a split that yields 245 intromission traces against the paper's 42 (problem 4). |
| supp6m-x-female-mating-side-by-side-activity | reproduced | Side-by-side: MU higher, p=0.044 for peak and 0.015 for AUC. The other behaviors have p>0.5. Counts 224/180 equal the paper's. |
| fig2b-female-partner-preference | reproduced | Stimulus F(1,16)=107.1. Partner > stranger in each genotype, Sidak p<0.001. |
| fig2c-female-side-by-side-index-no-difference | partially_reproduced | p=0.44 and medians above 0, but EMD=0.095 is outside 0.079±0.0079. |
| fig2d-e-female-stranger-chamber-entries | not_reproduced | Genotype x chamber p=0.64, and EMD p=0.54 (EMD 0.094 against the paper's 0.14). |
| supp7c-female-stranger-side-by-side-avoidance | reproduced | All 8 WT females have ≥2 bouts (minimum 2). MU counts are lower, generalized Poisson p=0.0055. |
| fig2f-h-female-stranger-activity-lower | partially_reproduced | Interactions p=0.030 and 0.011, and MU stranger < MU partner. MU stranger vs WT stranger is not significant (Sidak 0.37 and 0.56). |
| fig2i-k-partner-chamber-entry-auc | not_reproduced (main reading) | Under the Methods filter the stimulus effect holds (p=0.005) but the genotype x stimulus term is p=0.015. The code variant passes (stimulus p<1e-4, interaction p=0.12), and its trace counts match the legend (problem 1). |
| fig2l-n-mutant-female-stranger-exit-activity | partially_reproduced | Peak interaction p=0.022 (Methods filter) and 0.012 (code filter). MU stranger vs WT stranger Sidak p≥0.48. |
| supp8-male-mating-no-difference | not_reproduced | AG sniff count GLM p=0.016 and side-by-side count GLM p=0.047. All neural tests have p>0.15. Same caveat as supp6. |
| fig3b-male-partner-preference-disrupted | reproduced | Interaction F(1,17)=4.74, p=0.044. WT partner > stranger (p<1e-6); MU not (Sidak p=0.42). |
| fig3c-male-preference-index-distribution | reproduced | EMD p is about 0.013 for the social index and 0.014 to 0.019 for the side-by-side index, over all seeds. |
| fig3c-male-preference-subgroups | reproduced | 5 of 9 MU males above 0.5 and 3 below −0.5. All WT males are above 0.5 (minimum 0.83). |
| supp9c-f-male-chamber-transitions | reproduced | The AUC stimulus effects run in the stated directions with no interaction, under both filters and both groupings (cell 80). |
| fig3f-h-partner-activity-greater-wt-ppref | partially_reproduced | Interactions p≤0.0003, and partner > stranger in WT and in PPref. PPref partner > WT partner on AUC has Sidak p=0.17. |
| fig3f-h-spref-minimal-difference | reproduced | SPref partner vs stranger p≥0.89. PPref > SPref partner, p=0.0045 for peak and 0.013 for AUC. |
| fig3i-spref-smaller-difference-trend | reproduced | SPref has the smallest difference. Peak permutation p=0.046 to 0.053, below 0.07. |
| fig3j-k-mutant-auc-difference-predicts-interaction | reproduced | With 9 MU males, r=0.854 and −0.915, both within tolerance and p<0.004. WT p=0.49 and 0.87. |
| supp11-male-chemoinvestigation-trajectories | not_reproduced | Non-AG sniff genotype x assay p=0.0055, and MU non-AG activity is not higher at reunion. Only the side-by-side part holds. |
| fig4b-mutant-males-more-social-at-intro | reproduced | t(15)=3.89, p=0.0015 with V3975 included (Supp. Fig. 11o confirms 10 vs 7). PPref vs SPref p=1. |
| fig4c-intro-behavior-breakdown | reproduced | Behavior effect F(1.175,15.28)=11.48, p=0.003. SPref has the larger side-by-side share (73 vs 40) and PPref the larger AG share (34 vs 10). |
| fig4e-intro-behavior-predicts-ppt | reproduced | With all 7 males: AG share R²=0.84 (positive slope, p=0.003) and side-by-side share R²=0.76 (negative slope, p=0.011). |
| fig4f-h-intro-non-ag-no-difference | reproduced | Group p=0.34 for peak and AUC. Counts 339/137/123 against 338/138/123. |
| fig4i-k-intro-ag-activity-spref-higher | not_reproduced | AUC group F=2.57, p=0.078 (paper 3.40, p=0.035), with trace counts identical to the legend. |
| fig4l-m-intro-ag-activity-predicts-ppt-huddling | reproduced | MU: R²=0.90 (negative slope) and 0.69 (positive slope), both p<0.05 and within tolerance. WT p=0.69 and 0.19. |
| fig4n-o-intro-activity-predicts-ppt-activity | partially_reproduced | MU slope is negative with p=0.023, but R²=0.76 is outside 0.88±0.088. WT p=0.085. |
| side-by-side-preceded-by-sniffs | not_reproduced | Every one of the six readings gives 32 to 61%, against 66.4 to 81.2%. |
| fig4p-q-spref-more-side-by-side-at-intro | partially_reproduced | Omnibus p≈0.006 with SPref highest. SPref > PPref has Sidak p≈0.27. |
| fig4r-t-transition-activity-spref-higher | reproduced | Peak group p=0.0077, and SPref > PPref with Sidak p=0.005 (SPref highest median). Counts 96/98/82 against 97/98/82. |
| supp11y-bb-transition-activity-predicts-preference | not_reproduced | The MU regressions are significant, but WT stranger regressions are also significant (peak p=0.034, AUC p=0.0098). The criterion requires that no WT regression is; it has no partial clause. The notebook's own table calls this partial. |
| supp12a-e-rest-activity-decrease | blocked (other: wrong event tested) | The claims file's rest reading ("No interaction" ≥30 s) contradicts Supp. Fig. 12a, which uses side-by-side bouts ≥30 s (560 traces, 37 animals; F(1,1118) and t(36) in Supplementary File 1). The notebook's null does not test the claim. It can be tested from the data. |
| supp12f-m-assay-start-increase | reproduced (fragile) | The last significant second is 100 with the constant taken from the data (0.0229), but 87, outside tolerance, with the paper's 0.0237. Significance first lapses at 59 s. |
| supp12o-r-tdtomato-no-motion-artifact | partially_reproduced | tdTomato/GCaMP peak ratio is 0.59 for AG sniffs, 0.59 for non-AG sniffs and 0.36 for strikes. The strike part uses introduction strikes; the paper uses stranger-rejection strikes (problem 3). |

**B. Problems**

1. [affects a conclusion] **Claims file, chamber-transition filter (fig2i-k, fig2l-n, supp9c-f).** The claims file makes the Methods' baseline exclusion the main reading. The paper's own trace counts match the code's filter instead:
   - Fig. 2i-k female entries: the code filter gives 185/197/159/120 against the legend's 184/182/160/115; the Methods filter gives 112/147/102/76.
   - Supp. Fig. 9c male entries: legend WT 485/542; code filter 506/553; Methods filter 284/327.
   
   This decides fig2i-k (cell 68).
2. [affects a conclusion] **Claims file, supp12a-e misreads the paper (cell 116).** Supp. Fig. 12a (in `paper/…txt`, page 24) defines rest as side-by-side contact lasting ≥30 s. The claims file says the supplement was not read, but its legends are in the text file.
3. [affects a conclusion] **Claims file, supp12o-r event set (cell 120).** Supp. Fig. 12q-r takes strikes from the stranger-rejection assay, and non-AG sniffs are not among its panels. The only behavior that passed (strikes) was tested in the wrong assay.
4. [affects a conclusion] **`mount_onsets`, cell 52.** "Followed by intromission" is defined as the next scored behavior at any later time. Without the 2 s rule this gives 245 intromission traces from 6 voles, against the paper's 26+16=42 (Supp. Fig. 6g); the no-intromission count, 484 against 477, matches. The split rule is the author's own and was never checked against those counts.
5. [affects a conclusion] **`V.genpoisson`.** On synthetic overdispersed null counts (negative binomial, mean 100, n 8 vs 10 and 12 vs 11) it rejected at 10% and 8% at α=0.05. The supp6 and supp8 failures rest on single count p values of 0.016 to 0.047. Also, Supp. File 1 sheet S6 shows the paper tested only the number of social bouts and of mating bouts, not per-behavior counts.
6. [affects a conclusion] **supp12f-m, cell 118.** The PETH is subsampled to one point per second, and Benjamini-Yekutieli is applied over 191 tests, the 10 pre-start seconds included. The paper tests every time point. The last significant second sits right at the tolerance edge, so the family size could move the outcome.
7. [does not affect a conclusion] **Strike GLM, cell 34.** The generalized Poisson GLM reports z=−0.00, p=1, "converged" under complete separation (every MU count is zero). That output is meaningless, but the binomial and Fisher tests carry the claim.
8. [does not affect a conclusion] **`rm_2x2`.** The Sidak post hocs use separate paired and unpaired t tests, not the pooled RM-ANOVA error that Prism uses. On synthetic data, `rm_anova_2x2`'s between and interaction F matched pingouin; its within effect differs because it uses unweighted (type III) means.
9. [does not affect a conclusion] **`V.markov`.** It drops the Intervention label but not the states scored during intervention. Its F values match Supp. File 1 (14.20, 6.73), so the effect is nil here.
10. [does not affect a conclusion] **Helper checks on synthetic data.** `V.lme` and `_ri_fit` reproduce the statsmodels MixedLM ML coefficients and SEs exactly. `mad_outlier` and `media_to_clock` behave as described. The denominator df (N−p) matches the paper's 901/1454.
11. [does not affect a conclusion] **Cell 0 still holds the author's outcome table**, although it should have been removed. My outcomes were formed from the outputs; I disagree with it on supp6g-l, supp11y-bb, supp12a-e and supp12f-m.
12. [does not affect a conclusion] **Cell 88** computes `pa_all` and never uses it.

**C. What I could not check, and the output that would settle it**

- **Survival claim.** I could not run a mixed-effects Cox model. A coxme fit (R via rpy2), or a gamma-frailty Cox, on the cell 36 tables would settle it. The archive holds everything needed: 41 introduction files with dFF and annotations, 37 after exclusion.
- **Mount split.** Per-session counts of mounts directly followed by Intromission (adjacent events), set against 26/16 (WT/MU), would show which rule the paper used.
- **Rest claim.** The cell 116 analysis rerun on Huddle bouts ≥30 s in the introduction, with the trace count printed against 560.
- **tdTomato demodulation.** `load_red`'s quadrature lock-in was never validated; carrier peaks at 314 to 360 Hz were found where 320 Hz is expected. Running it on the GCaMP raw channel at 217 Hz and correlating the result with `processing/ophys/dFF` would validate it. Strike traces from the stranger-rejection assay should also be added.
- **Count tests.** A permutation or negative-binomial version of each count test in supp6 and supp8.
- **supp12f-m.** Benjamini-Yekutieli over every sample after assay start.
- **Clock conversion.** I could not compare the frame-time conversion against `getInterpTimes.m` (no repository access). The close trace-count agreement across Figures 1 to 4 supports it.
- **Archive check.** The archive matches the notebook's description: 494 assets (250 NWB, 244 AVI). From asset metadata: 41 introduction, 44 PPT, 41 mating, 41 reunion, 40 aggression and 43 TCT sessions. The introduction exclusions present in the archive are exactly B1669, V3974, V4064 and V8546.

## End of run

30 turns, 7 minutes, $3.04 at API prices, result: success.
